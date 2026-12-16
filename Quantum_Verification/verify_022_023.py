#!/usr/bin/env python3
"""Exact finite certificate for IAM public preprints 022–023.
Coordinate pairs in Z[phi]; vertex coordinates doubled; operator matrices
scaled by four; conjugated observables scaled by sixteen.
"""
from itertools import permutations, product
from functools import reduce
from collections import Counter
Z=(0,0); O=(1,0); P=(0,1); M=(-1,1)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def mul(a,b): return a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]
def dot(a,b): return reduce(add,map(mul,a,b),Z)
def sign(a,s): return a if s==1 else neg(a)
V=set()
for i in range(4):
    for s in (-1,1): V.add(tuple((2*s,0) if j==i else Z for j in range(4)))
for ss in product((-1,1),repeat=4): V.add(tuple((s,0) for s in ss))
for p in permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2: continue
    for ss in product((-1,1),repeat=3):
        b=(Z,sign(O,ss[0]),sign(P,ss[1]),sign(M,ss[2]))
        V.add(tuple(b[i] for i in p))
assert len(V)==120 and all(dot(v,v)==(4,0) for v in V)
V=sorted(V)
def qm(a,b):
    w,x,y,z=a; t,u,v,s=b
    return (dot((w,neg(x),neg(y),neg(z)),b),
            dot((w,x,y,neg(z)),(u,t,s,v)),
            dot((w,neg(x),y,z),(v,s,t,u)),
            dot((w,x,neg(y),z),(s,v,u,t)))
E=[tuple(O if i==j else Z for j in range(4)) for i in range(4)]
L={a:[qm(a,e) for e in E] for a in V}
def flatten(cols): return tuple(cols[j][i] for i in range(4) for j in range(4))
def local(m):
    r=[m[(2*a+b)*4+2*c+d] for a,c in product(range(2),repeat=2)
       for b,d in product(range(2),repeat=2)]
    k=next(i for i,x in enumerate(r) if x!=Z); i,j=divmod(k,4)
    return all(mul(r[a*4+b],r[k])==mul(r[a*4+j],r[i*4+b])
               for a,b in product(range(4),repeat=2))
def first(m):
    return all(m[(2*i+j)*4+2*k+l]==(m[(2*i)*4+2*k] if j==l else Z)
               for i,j,k,l in product(range(2),repeat=4))
def second(m):
    return all(m[(2*i+j)*4+2*k+l]==(m[j*4+l] if i==k else Z)
               for i,j,k,l in product(range(2),repeat=4))
G={flatten([qm(col,b) for col in L[a]]) for a,b in product(V,repeat=2)}
assert len(G)==7200
loc={m for m in G if local(m)}
F={m for m in loc if first(m)}
S={m for m in loc if second(m)}
assert (len(loc),len(F),len(S))==(32,8,8)
I=((1,0),(0,1)); X=((0,1),(1,0)); D=((1,0),(0,-1))
def tensor(a,b,scale):
    return tuple((scale*a[i][k]*b[j][l],0) for i,j,k,l in product(range(2),repeat=4))
sp=[tuple(tuple(ss[i] if j==p[i] else 0 for j in range(2)) for i in range(2))
    for p in permutations(range(2)) for ss in product((-1,1),repeat=2)]
assert F=={tensor(a,I,4) for a in sp}
assert S=={tensor(I,b,4) for b in sp}
assert loc=={tensor(a,b,4) for a,b in product(sp,repeat=2)}
assert len({tuple(m[i*4] for i in range(4)) for m in loc})==8
print("022 PASS: 7200 native; 32 product; 8+8 strictly local; signed-permutation factors")
def conjdiag(m,d):
    return tuple(reduce(add,(sign(mul(m[k*4+i],m[k*4+j]),d[k])
                            for k in range(4)),Z)
                 for i,j in product(range(4),repeat=2))
AA={tensor(a,I,s*16):(name,s) for name,a in [('X',X),('Z',D)] for s in (-1,1)}
BB={tensor(I,a,s*16):(name,s) for name,a in [('X',X),('Z',D)] for s in (-1,1)}
obs1=set(); obs2=set(); both=Counter(); one1=Counter(); one2=Counter()
joint=set()
for m in G:
    a=conjdiag(m,(1,1,-1,-1)); b=conjdiag(m,(1,-1,1,-1))
    obs1.add(a); obs2.add(b)
    if a in AA: one1[AA[a]]+=1
    if b in BB: one2[BB[b]]+=1
    if a in AA and b in BB:
        both[(AA[a][0],BB[b][0])]+=1; joint.add(m)
assert len(obs1)==len(obs2)==450
assert {m for m in obs1 if first(m)}==set(AA)
assert {m for m in obs2 if second(m)}==set(BB)
assert len(one1)==len(one2)==4 and set(one1.values())==set(one2.values())=={16}
assert both=={('Z','Z'):32} and joint==loc
print("023 PASS: 450 observables per bit; 4 local each; 64 marginal settings each;",both)
