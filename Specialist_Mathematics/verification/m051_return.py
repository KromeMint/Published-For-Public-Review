#!/usr/bin/env python3
"""M051: Native integer-pair exhaustive short-word construction; no external dependencies."""
from itertools import product
from collections import defaultdict, Counter
from math import acos, degrees, sqrt
Z=(0,0); O=(1,0); P=(0,1)
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def neg(x):return(-x[0],-x[1])
def mul(x,y):
 a,b=x;c,d=y;return(a*c+b*d,a*d+b*c+b*d)
def s(k,x):return(k*x[0],k*x[1])
def sm(xs):
 a=b=0
 for x,y in xs:a+=x;b+=y
 return(a,b)
def dot(x,y):return sm(mul(a,b) for a,b in zip(x,y))
def mv(A,v):return tuple(dot(row,v) for row in A)
def mm(A,B):return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)
I=tuple(tuple(O if i==j else Z for j in range(4)) for i in range(4))
E=(O,Z,Z,Z)
D=[]
for a,b in product((-1,1),repeat=2):
 D.extend([(Z,s(a,O),s(b,P)),(s(a,P),Z,s(b,O)),(s(a,O),s(b,P),Z)])
inv=[D.index(tuple(map(neg,p))) for p in D]
def tick(p):
 # matrix is 10 B_p, calculated in Z[phi]
 return ((s(5,(-1,2)),)+tuple(s(5,x) for x in p),)+tuple(
  (mul((3,-1),p[i]),)+tuple(add((10,0) if i==j else Z,
     mul(mul((-3,2),(3,-1)),mul(p[i],p[j]))) for j in range(3)) for i in range(3))
B=list(map(tick,D))
def inverse(w):return tuple(inv[i] for i in w[::-1])
def matword(w):
 A=I
 for i in w:A=mm(B[i],A)
 return A
def trace(A):return sm(A[i][i] for i in range(4))
def scale(k,v):return tuple(s(k,x) for x in v)
groups=defaultdict(list)
current=[(E,())]
for k in range(4):
 assert len(current)==(1 if k==0 else 12*11**(k-1))
 print('depth',k,'words',len(current),'distinct endpoints',len({v for v,w in current}))
 for v,w in current:groups[scale(10**(3-k),v)].append(w)
 if k<3:
  current=[(mv(B[i],v),w+(i,)) for v,w in current for i in range(12) if not w or i!=inv[w[-1]]]
assert Counter(map(len,groups.values()))=={1:1537,3:20}
triples={v:ws for v,ws in groups.items() if len(ws)>1}
assert all(len(w)==3 and w[0]==w[1] for ws in triples.values() for w in ws)
# endpoint directions: 2 phi y equals dodecahedral coordinates
V=set()
for a,b,c in product((-1,1),repeat=3):V.add((s(a,O),s(b,O),s(c,O)))
for a,b in product((-1,1),repeat=2):
 V.update([(Z,s(a,P),s(b,(-1,1))),(s(a,(-1,1)),Z,s(b,P)),(s(a,P),s(b,(-1,1)),Z)])
assert len(V)==20
assert {tuple(mul((0,2),x) for x in v[1:]) for v in triples}=={scale(1000,v) for v in V}
assert all(v[0]==(-1000,1500) for v in triples)
z=(-16,39)
assert add(add(mul(z,z),s(-7,z)),(-1889,0))==Z # equivalent polynomial in 25*z
count=0
for v,ws in triples.items():
 for i,A in enumerate(ws):
  for B0 in ws[i+1:]:
   C=matword(A+inverse(B0))
   assert mv(C,E)==scale(10**6,E)
   assert trace(C)==s(40000,(34,39))
   assert C!=tuple(scale(10**6,row) for row in I)
   count+=1
assert count==60
A=(1,1,7); B0=(0,0,5)
C=matword(A+inverse(B0))
R=(((4,27),(-35,20),(3,-11)),((-21,16),(25,15),(28,-13)),((-23,23),(0,-5),(-11,36)))
assert tuple(tuple(C[i][j] for j in range(1,4)) for i in range(1,4))==tuple(scale(20000,row) for row in R)
print('20 triple-walk endpoints; 60 distinct unordered path pairings, all nonidentity rest-return')
print('velocity endpoints match 20 dodecahedral directions exactly')
print('minimum nonidentity rest-return length: six (all reduced split paths through length three enumerated)')
print('rotation magnitude =',degrees(acos((-16+39*(1+sqrt(5))/2)/50)),'degrees')
print('PASS')
