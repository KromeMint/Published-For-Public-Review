"""Bounded phase-equivariant weight rotations; independent replay, not RTL."""
from itertools import islice
import numpy as np
import iam_stream_bounded_v14 as prev
from iam_stream_interaction_v09 import sign

STEPS=(0,6,-6,5,-5) # pure left and pure right steps, plus identity
M=np.stack([prev.MATS[k%30] for k in STEPS])
Base=prev.Learner

def improve(w,x,direction):
    if not np.any(w):return direction*x
    v=w.reshape(8)@M
    assert np.all(v%2==0)
    v=(v//2).reshape(-1,4,2)
    a,b=x.T;c,d=v[:,:,0],v[:,:,1]
    u=c@a+d@b;z=c@b+d@(a+b)
    best=0
    for k in range(1,len(STEPS)):
        if direction*sign(u[k]-u[best],z[k]-z[best])>0:best=k
    return v[best]

class Rotating(Base):
    def learn(self,x,y,z):
        if y==z:return
        x=prev.move(x,self.p)
        a=np.stack([improve(w,f,1) for w,f in zip(self.w[y],x)])
        b=np.stack([improve(w,f,-1) for w,f in zip(self.w[z],x)])
        changed=not(np.array_equal(a,self.w[y]) and np.array_equal(b,self.w[z]))
        self.w[y]=a;self.w[z]=b;self.accept+=int(changed);self.reject+=int(not changed)
        self.maxcoef=max(self.maxcoef,int(np.max(np.abs(self.w))))
        assert self.maxcoef<=2 # zero or unit icosian

class Hybrid(Base):
    def learn(self,x,y,z):
        if y==z:return
        x=prev.move(x,self.p);a=self.w[y]+x;b=self.w[z]-x
        if not all(prev.bounded(v) for v in (*a,*b)):
            a=np.stack([improve(w,f,1) for w,f in zip(self.w[y],x)])
            b=np.stack([improve(w,f,-1) for w,f in zip(self.w[z],x)])
        changed=not(np.array_equal(a,self.w[y]) and np.array_equal(b,self.w[z]))
        assert all(prev.bounded(v) for v in (*a,*b))
        self.w[y]=a;self.w[z]=b;self.accept+=int(changed);self.reject+=int(not changed)
        self.maxcoef=max(self.maxcoef,int(np.max(np.abs(self.w))))
        assert self.maxcoef<=2*prev.RADIUS

def main():
    for seed in (101,103,107):
        data=list(islice(prev.stimuli(seed,True),1024))
        for name,cls in [('additive',Base),('rotation',Rotating),('hybrid',Hybrid)]:
            prev.Learner=cls
            s,sig,_=prev.run(data,1,'periodic',True)
            r,ref,_=prev.run(data,1,'periodic',False)
            assert sig==ref and s[:6]==r[:6] and s[7:]==r[7:]
            print(seed,name,s,'phase PASS',flush=True)
    prev.Learner=Base
if __name__=='__main__':main()
