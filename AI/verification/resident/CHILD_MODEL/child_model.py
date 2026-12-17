"""Host-allocated child neural models with resident weights and exact arithmetic."""
import sys,time
from pathlib import Path
from fractions import Fraction as F
from dataclasses import dataclass
WIDTH=24
SAMPLES=((0,0),(0,1),(1,0),(1,1))
INITIAL=(1,0,0,0,1,0,1,1,-1,0,0,1,F(-1,2))
LABELS={'AND':(0,0,0,1),'OR':(0,1,1,1),'XOR':(0,1,1,0),'NAND':(1,1,1,0)}
@dataclass(frozen=True)
class Model:
    base:int
    generation:int
class Fleet:
    def __init__(self,p):
        self.p=p;self.live={};self.serial=0;self.arithmetic=0;self.updates=0;self.copies=0;self.inherited=0
    def op(self,o,d,i,j=None):
        self.p.ok(f'{o} {d} {i}'+('' if j is None else f' {j}'))
        if o=='COPY':self.copies+=1
        else:self.arithmetic+=1
    def require(self,m):
        if self.live.get(m.base)!=m:raise ValueError('stale child handle')
    def spawn(self,parent=None):
        if parent is not None:self.require(parent)
        b=next(b for b in range(1152,1440,WIDTH) if b not in self.live)
        self.serial+=1;m=Model(b,self.serial)
        for i in range(WIDTH):self.p.set(b+i,(0,0))
        if parent is None:
            for i,x in enumerate(INITIAL):self.p.set(b+i,(x,0))
        else:
            for i in range(13):self.op('COPY',b+i,parent.base+i);self.inherited+=1
        self.p.set(b+21,(F(1,2),0));self.live[b]=m
        return m
    def sign(self,i,j):
        s=self.p.cmd(f'GCMP {i} {j}');assert s in ('SIGN -1','SIGN 0','SIGN 1');return int(s.split()[1])
    def predict(self,m,x,y):
        self.require(m);b=m.base
        self.p.set(b+13,(x,0));self.p.set(b+14,(y,0))
        for k in range(3):
            self.op('GMUL',b+15+k,b+3*k,b+13)
            self.op('GMUL',b+19,b+3*k+1,b+14)
            self.op('GADD',b+15+k,b+15+k,b+19)
            self.op('GADD',b+15+k,b+15+k,b+3*k+2)
            if self.sign(b+15+k,b+20)<0:self.op('COPY',b+15+k,b+20)
        self.op('COPY',b+18,b+12)
        for k in range(3):
            self.op('GMUL',b+19,b+9+k,b+15+k)
            self.op('GADD',b+18,b+18,b+19)
        return int(self.sign(b+18,b+20)>0)
    def train(self,m,labels,max_epochs=40):
        b=m.base;start=self.updates
        for epoch in range(1,max_epochs+1):
            errors=0
            for (x,y),target in zip(SAMPLES,labels):
                pred=self.predict(m,x,y)
                if pred==target:continue
                errors+=1;self.updates+=1;o='GADD' if target else 'GSUB'
                for k in range(3):
                    self.op('GMUL',b+19,b+15+k,b+21)
                    self.op(o,b+9+k,b+9+k,b+19)
                self.op(o,b+12,b+12,b+21)
            if not errors:return epoch,self.updates-start
        raise RuntimeError('training budget exhausted')
    def snapshot(self,m):
        self.require(m);return tuple(self.p.get(m.base+i) for i in range(13))
    def classify(self,m):return tuple(self.predict(m,*xy) for xy in SAMPLES)
    def destroy(self,m):
        self.require(m)
        for i in range(WIDTH):self.p.set(m.base+i,(0,0))
        del self.live[m.base]
# Independent scalar reference: verification only.
def oracle(initial,labels):
    w=list(initial);updates=0
    for epoch in range(1,41):
        errors=0
        for (x,y),t in zip(SAMPLES,labels):
            f=(x,y,max(0,x+y-1),1);p=int(sum(a*b for a,b in zip(w,f))>0)
            if p!=t:
                errors+=1;updates+=1;w=[a+F(t-p,2)*v for a,v in zip(w,f)]
        if not errors:return tuple(w),epoch,updates
    raise AssertionError('reference failed')
def main():
    base=Path(sys.argv[1]).resolve()
    for i in (1,3,4):sys.path.insert(0,str(base/f'R{i}'))
    from rational_control import RationalPort
    start=time.perf_counter();p=RationalPort(base/'R6/backend',base/'IAM_H3_V5_Milestone/build');f=Fleet(p);cursor=0;port_updates=0;checks=0
    def move(to):
        nonlocal cursor,port_updates
        r=p.cmd(f'{"STEP" if to>cursor else "BACK"} {abs(to-cursor)}').split();assert r[:3]==['CURSOR',str(to),'UPDATES'];port_updates+=int(r[3]);cursor=to
    def verify(m,task,weights):
        nonlocal checks
        expected=tuple((F(x),F(0)) for x in weights)
        assert f.snapshot(m)==expected;checks+=26
        assert f.classify(m)==LABELS[task];checks+=4
        for x,y in ((F(1,2),F(3,4)),(F(3,2),F(-1,4))):
            h=(max(0,x),max(0,y),max(0,x+y-1));score=sum(a*b for a,b in zip(weights[9:12],h))+weights[12]
            assert f.predict(m,x,y)==int(score>0)
            assert p.get(m.base+18)==(score,0);checks+=3
    def train(m,task,start_weights):
        head,e,u=oracle(start_weights[9:],LABELS[task]);assert f.train(m,LABELS[task])==(e,u)
        weights=start_weights[:9]+head;verify(m,task,weights)
        print(f'trained {task} base {m.base} generation {m.generation} cursor {cursor} epochs {e} updates {u} truth {LABELS[task]} PASS',flush=True)
        return weights
    try:
        assert p.cmd('IDENTITY')=='NONIDENTITY_BYTES 0'
        parent=f.spawn();verify(parent,'AND',INITIAL)
        move(5);child=f.spawn(parent);assert f.snapshot(child)==f.snapshot(parent);checks+=26
        ow=train(child,'OR',INITIAL);verify(parent,'AND',INITIAL)
        move(10);grand=f.spawn(child);assert f.snapshot(grand)==f.snapshot(child);checks+=26
        xw=train(grand,'XOR',ow);verify(child,'OR',ow);verify(parent,'AND',INITIAL)
        f.destroy(child);assert all(p.get(child.base+i)==(0,0) for i in range(WIDTH));checks+=2*WIDTH
        sibling=f.spawn(parent);assert sibling.base==child.base and sibling.generation!=child.generation
        try:f.predict(child,0,0)
        except ValueError:pass
        else:raise AssertionError('stale handle accepted')
        nw=train(sibling,'NAND',INITIAL);verify(grand,'XOR',xw);verify(parent,'AND',INITIAL)
        move(0);verify(parent,'AND',INITIAL);verify(grand,'XOR',xw);verify(sibling,'NAND',nw)
        print('three co-resident models AND XOR NAND; released OR slot reused; stale handle rejected PASS',flush=True)
        for m in (parent,grand,sibling):f.destroy(m)
        assert not f.live and p.cmd('IDENTITY')=='NONIDENTITY_BYTES 0'
        print('PASS models created',f.serial,'peak live 3','resident parameter copies',f.inherited,'comparisons',checks,'arithmetic commands',f.arithmetic,'copy commands',f.copies,'training updates',f.updates,'contact updates',port_updates,p.cmd('FRAME'),p.cmd('STATUS'),'commands',p.commands,'seconds',time.perf_counter()-start,flush=True)
    finally:p.close()
if __name__=='__main__':main()
