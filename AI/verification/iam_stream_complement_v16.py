"""Complementary bounded weights, independent replay; not physical carrier RTL."""
from itertools import islice
import numpy as np
import iam_stream_bounded_v14 as prev
from iam_stream_interaction_v09 import predict
BASE=prev.Learner
class Complement(BASE):
    def __init__(self,k):
        self.banks=np.zeros((2,12,2 if k in (4,7) else 1,4,2),dtype=np.int64)
        self.p=0; self.p1=0; self.accept=0; self.reject=0; self.maxcoef=0
    @property
    def w(self):
        return self.banks[0]+prev.move(self.banks[1],self.p-self.p1)
    def advance(self,p):
        p1=2*p
        self.banks[0]=prev.move(self.banks[0],p-self.p)
        self.banks[1]=prev.move(self.banks[1],p1-self.p1)
        self.p=p;self.p1=p1;self.audit()
    def audit(self):
        self.maxcoef=max(self.maxcoef,int(np.max(np.abs(self.banks))))
        assert self.maxcoef<=2*prev.RADIUS
    def predict(self,x):
        return predict(self.w.reshape(12,-1,2),prev.move(x,self.p).reshape(-1,2))
    def learn(self,x,y,z):
        if y==z:return
        candidates=[]
        for cls,sign in ((y,1),(z,-1)):
            for bank,p in enumerate((self.p,self.p1)):
                v=self.banks[bank,cls]+sign*prev.move(x,p)
                if all(prev.bounded(q) for q in v):
                    candidates.append((bank,cls,v));break
            else:
                self.reject+=1;return
        for bank,cls,v in candidates:self.banks[bank,cls]=v
        self.accept+=1;self.audit()
def main():
    for seed in (101,103,107):
        data=list(islice(prev.stimuli(seed,True),512))
        for name,cls,r in [('single8',BASE,8),('single16',BASE,16),('single1023',BASE,1023),('two8',Complement,8)]:
            prev.Learner=cls;prev.RADIUS=r
            s,sig,_=prev.run(data,1,'periodic',True)
            t,ref,_=prev.run(data,1,'periodic',False)
            assert sig==ref and s[:6]==t[:6] and s[7:]==t[7:]
            print(seed,name,s,'phase PASS',flush=True)
    prev.Learner=BASE;prev.RADIUS=8
if __name__=='__main__':main()
