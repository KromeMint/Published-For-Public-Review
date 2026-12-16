#!/usr/bin/env python3
"""Exact golden-pair checks for public preprints 020 and 021."""
from itertools import permutations, product, combinations
from collections import Counter
from functools import reduce
from math import sqrt
Z=(0,0); O=(1,0); P=(0,1); M=(-1,1)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def mul(a,b): return a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]
def dot(a,b): return reduce(add,map(mul,a,b),Z)
def sign(a,s): return a if s==1 else neg(a)
V=set()
for i in range(4):
    for s in (-1,1):
        V.add(tuple((2*s,0) if j==i else Z for j in range(4)))
for ss in product((-1,1),repeat=4):
    V.add(tuple((s,0) for s in ss))
for p in permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2: continue
    for ss in product((-1,1),repeat=3):
        b=(Z,sign(O,ss[0]),sign(P,ss[1]),sign(M,ss[2]))
        V.add(tuple(b[i] for i in p))
assert len(V)==120 and all(dot(v,v)==(4,0) for v in V)
R=sorted({min(v,tuple(map(neg,v))) for v in V})
n=len(R); assert n==60
N=[{j for j in range(n) if j!=i and dot(R[i],R[j])==Z} for i in range(n)]
assert all(len(x)==15 for x in N)
T=[(i,j,k,l) for i in range(n) for j in sorted(N[i]) if j>i
   for k in sorted(N[i]&N[j]) if k>j
   for l in sorted(N[i]&N[j]&N[k]) if l>k]
assert len(T)==75
assert Counter(Counter(i for t in T for i in t).values())=={5:60}
assert Counter(Counter(p for t in T for p in combinations(t,2)).values())=={1:450}
W=[(0,46,50,54),(0,48,52,56),(1,4,18,19),(1,31,43,49),
   (2,24,40,53),(2,32,43,48),(3,23,37,50),(3,31,44,47),
   (4,32,44,46),(5,8,10,19),(5,31,40,56),(6,7,11,18),
   (6,31,38,54),(7,26,44,53),(8,25,44,52),(9,24,42,47),
   (9,25,37,45),(10,26,38,45),(11,23,42,49)]
assert len(set(W))==19 and set(W)<=set(T)
degrees=Counter(i for t in W for i in t)
assert len(degrees)==36 and Counter(degrees.values())=={2:34,4:2}
assert {i for i,d in degrees.items() if d==4}=={31,44}
assert all(d%2==0 for d in degrees.values()) and len(W)%2==1
# Negative control: delete one context, parity certificate fails.
assert any(d%2 for d in Counter(i for t in W[:-1] for i in t).values())
print("020 PASS: 120 vertices, 60 rays, 75 contexts, 450 pairs; 19-context parity witness")
def det(v):
    w,x,y,z=v
    return add(mul(w,z),neg(mul(x,y)))
# Coordinates are doubled, so concurrence is absolute(det(v))/2.
C=Counter(min(det(v),neg(det(v))) for v in V)
assert C=={Z:16, M:32,neg(O):32,neg(P):32,(-2,0):8}
a=(O,O,O,neg(O))
assert a in V and det(a)==(-2,0)
D=[]
for v in sorted(V):
    w=v[1:]
    if all(a==Z for a in w): continue
    if not any(all(add(mul(w[i],u[j]),neg(mul(w[j],u[i])))==Z
                   for i,j in combinations(range(3),2)) for u in D):
        D.append(w)
assert len(D)==31
Waxes=[(M,neg(P),Z),(P,O,Z),(P,neg(O),Z),(neg(M),neg(P),Z)]
assert all(any(v[1:]==w for v in V) for w in Waxes)
assert [dot(w,w) for w in Waxes]==[(3,0),(2,1),(2,1),(3,0)]
# Exact numerator dot products for the four signed CHSH terms.
a0,a1,b0,b1=Waxes
assert dot(a0,b0)==(1,1) and dot(a1,b0)==P
assert dot(a0,b1)==(-1,2) and dot(a1,b1)==(-1,-1)
phi=(1+sqrt(5))/2
S=2*phi**2/sqrt(3*(phi+2))+phi/(phi+2)+sqrt(5)/3
assert 2<S<2*sqrt(2)
print("021 PASS: exact concurrence census", C, "; 31 axes; CHSH witness", S)
