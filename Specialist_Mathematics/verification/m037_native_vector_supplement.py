#!/usr/bin/env python3
"""M037 direct-vector supplement: exact native golden-pair audit. Python standard library only."""
from fractions import Fraction as F
from dataclasses import dataclass
from itertools import product
from math import sqrt, acos, degrees

@dataclass(frozen=True)
class G:
    a: F = F(0)
    b: F = F(0)
    def __add__(self, other):
        other = asg(other)
        return G(self.a+other.a, self.b+other.b)
    __radd__ = __add__
    def __neg__(self): return G(-self.a,-self.b)
    def __sub__(self, other): return self+-asg(other)
    def __rsub__(self, other): return asg(other)+-self
    def __mul__(self, other):
        other = asg(other)
        a,b,c,d=self.a,self.b,other.a,other.b
        return G(a*c+b*d,a*d+b*c+b*d)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other=asg(other)
        conj=G(other.a+other.b,-other.b)
        n=(other*conj).a
        assert n
        return G(self.a/n,self.b/n)*conj
    def __float__(self): return float(self.a)+float(self.b)*(1+sqrt(5))/2
def asg(x): return x if isinstance(x,G) else G(F(x),F(0))
Z,O,P=G(),G(F(1)),G(F(0),F(1))
r=2*P-1
L=P+2
g=r/2
def eye(n): return tuple(tuple(O if i==j else Z for j in range(n)) for i in range(n))
def zero(n): return tuple(tuple(Z for _ in range(n)) for _ in range(n))
def tr(A): return sum(A[i][i] for i in range(len(A)))
def t(A): return tuple(zip(*A))
def mul(A,B): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in t(B)) for row in A)
def add(A,B): return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def scale(a,A): return tuple(tuple(a*x for x in row) for row in A)
def sub(A,B): return add(A,scale(-1,B))
def col(v): return tuple((a,) for a in v)
def vdot(v,w): return sum(x*y for x,y in zip(v,w))
def vec(A): return tuple(a[0] for a in A)
def boost(p):
    return ((g,)+tuple(x/2 for x in p),)+tuple(
        (p[i]/(2*L),)+tuple((O if i==j else Z)+(g-1)*p[i]*p[j]/L for j in range(3)) for i in range(3))
def neg(p): return tuple(-x for x in p)
def commute(p,q): return mul(mul(mul(boost(p),boost(q)),boost(neg(p))),boost(neg(q)))
def cross(p,q): return (p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0])
def metric_norm(v): return v[0]*v[0]-L*vdot(v[1:],v[1:])
def positive(x):
    # exact sign in Q(phi) by comparison of a+b*sqrt(5)
    a,b=x.a+x.b/2,x.b/2
    if b==0:return a>0
    if a>=0 and b>0:return True
    if a<=0 and b<0:return False
    return 5*b*b>a*a if b>0 else a*a>5*b*b
I=eye(4)
M=tuple(tuple((O if i==0 else -L) if i==j else Z for j in range(4)) for i in range(4))
E=col((O,Z,Z,Z))
D=[]
for a,b in product((-1,1),repeat=2):
    D.extend([(Z,a*O,b*P),(a*P,Z,b*O),(a*O,b*P,Z)])
assert len(set(D))==12
for p in D:
    assert vdot(p,p)==L
    B=boost(p)
    assert mul(mul(t(B),M),B)==M
    assert mul(B,boost(neg(p)))==I
z=(23+16*P)/25
assert 625*z*z-1550*z+641==Z
assert z.b and positive(2-z) and positive(z+2)
p=(Z,O,P); q=(Z,-O,P)
C=commute(p,q)
v=(3*P,Z,Z,O)
assert mul(C,col(v))==col(v)
assert metric_norm(v)==7+8*P and positive(metric_norm(v))
assert mul(C,E)!=E
# exact fixed plane and recurrence for every pair
parallel=nonparallel=0
norms=set()
for p,q in product(D,repeat=2):
    C=commute(p,q)
    assert mul(mul(t(C),M),C)==M
    if q in (p,neg(p)):
        assert C==I
        parallel+=1
        continue
    nonparallel+=1
    assert C!=I and tr(C)==2+z
    C2=mul(C,C)
    poly=add(sub(C2,scale(z,C)),I)
    assert mul(sub(C,I),poly)==zero(4)
    # Spectral projector onto the fixed plane
    Q=scale(O/(2-z),poly)
    assert mul(Q,Q)==Q and tr(Q)==2*O and mul(C,Q)==Q
    v=vec(mul(Q,E))
    assert positive(v[0]) and positive(metric_norm(v))
    norms.add(metric_norm(v))
    axis=col((Z,)+cross(p,q))
    assert mul(C,axis)==axis
    assert metric_norm(vec(axis))!=Z
# direct powers vs native three-term recurrence for one representative each
checks=0
for q in [(Z,-O,P),(Z,O,-P)]:
    C=commute((Z,O,P),q)
    A,B,D0=I,C,mul(C,C)
    direct=D0
    for k in range(3,41):
        next_=add(sub(scale(1+z,D0),scale(1+z,B)),A)
        direct=mul(direct,C)
        assert next_==direct
        A,B,D0=B,D0,next_
        checks+=1
print(f'generator metric/inverse checks: {len(D)}/12')
print(f'parallel/opposite commutators: {parallel} identity')
print(f'nonparallel commutators: {nonparallel} exact metric, trace, cubic, fixed-plane checks')
print(f'distinct fixed-projection timelike norms: {len(norms)}')
print(f'exact string recurrence checks: {checks}')
print('representative fixed vector: (3 phi, 0, 0, 1); norm squared = 7 + 8 phi')
print(f'vector rotation trace z={z.a}+({z.b})phi; angle={degrees(acos(float(z)/2)):.12f} deg')
print('PASS')
