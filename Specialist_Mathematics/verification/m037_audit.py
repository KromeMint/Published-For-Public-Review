#!/usr/bin/env python3
"""M037 exact audit; Python 3 standard library only.

Direct 4x4 matrices over Q(phi) are evaluated independently of the
2x2 spin trace and Lie-algebra arguments in the preprint.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
import json

@dataclass(frozen=True)
class G:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    def __add__(self, other):
        other = g(other)
        return G(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-g(other))

    def __rsub__(self, other):
        return g(other) - self

    def __mul__(self, other):
        other = g(other)
        a, b, c, d = self.a, self.b, other.a, other.b
        return G(a*c+b*d, a*d+b*c+b*d)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = g(other)
        conjugate = G(other.a + other.b, -other.b)
        norm = other * conjugate
        assert norm.b == 0 and norm.a != 0
        q = self * conjugate
        return G(q.a / norm.a, q.b / norm.a)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        result, x = ONE, self
        while n:
            if n & 1:
                result = result * x
            x = x * x
            n >>= 1
        return result

    def pair(self):
        return [str(self.a), str(self.b)]

    def denominator(self):
        return lcm(self.a.denominator, self.b.denominator)

def g(x):
    return x if isinstance(x, G) else G(x)

ZERO, ONE, PHI = G(), G(1), G(0, 1)
ROOT5 = 2*PHI - 1
L = PHI + 2
GAMMA = ROOT5 / 2

def dot(a, b):
    return sum((x*y for x, y in zip(a,b)), ZERO)

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def neg(a):
    return tuple(-x for x in a)

def eye(n):
    return [[g(i == j) for j in range(n)] for i in range(n)]

def matmul(a,b):
    return [[dot(row,col) for col in zip(*b)] for row in a]

def transpose(a):
    return [list(col) for col in zip(*a)]

def trace(a):
    return sum((a[i][i] for i in range(len(a))), ZERO)

def scale(a,s):
    return [[x*s for x in row] for row in a]

def add(a,b):
    return [[x+y for x,y in zip(row1,row2)] for row1,row2 in zip(a,b)]

def sub(a,b):
    return add(a,scale(b,-1))

def commutator(a,b,ai,bi):
    return matmul(matmul(matmul(a,b),ai),bi)

def bracket(a,b):
    return sub(matmul(a,b),matmul(b,a))

def charpoly(a):
    # Faddeev-LeVerrier: det(t I - A) in descending coefficient order.
    n = len(a)
    b = eye(n)
    coeff = [ONE]
    for k in range(1,n+1):
        ab = matmul(a,b)
        c = -trace(ab)/k
        coeff.append(c)
        b = add(ab,scale(eye(n),c))
    assert b == scale(eye(n),0)
    return coeff

def rank(rows):
    rows = [list(map(g,r)) for r in rows]
    if not rows:
        return 0
    pivot = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(pivot,len(rows)) if rows[i][j] != ZERO),None)
        if i is None:
            continue
        rows[pivot],rows[i]=rows[i],rows[pivot]
        lead=rows[pivot][j]
        rows[pivot]=[v/lead for v in rows[pivot]]
        for i in range(pivot+1,len(rows)):
            lead=rows[i][j]
            if lead != ZERO:
                rows[i]=[u-lead*v for u,v in zip(rows[i],rows[pivot])]
        pivot+=1
        if pivot==len(rows):
            break
    return pivot

def flatten(a):
    return [x for row in a for x in row]

def boost(p):
    b = eye(4)
    b[0][0] = GAMMA
    for i in range(3):
        b[0][i+1] = p[i]/2
        b[i+1][0] = p[i]/(2*L)
        for j in range(3):
            b[i+1][j+1] = g(i==j)+(GAMMA-1)*p[i]*p[j]/L
    return b

def boost_generator(p):
    k=scale(eye(4),0)
    for i in range(3):
        k[0][i+1]=p[i]
        k[i+1][0]=p[i]/L
    return k

def vmodpi(a):
    # Z[phi]/(sqrt(5)) = F_5, phi -> 3.
    assert a.denominator()==1
    return (int(a.a)+3*int(a.b))%5

def run():
    dirs=[]
    for s,t in product((-1,1),repeat=2):
        dirs += [(ZERO,g(s),t*PHI),(t*PHI,ZERO,g(s)),(g(s),t*PHI,ZERO)]
    assert len(set(dirs))==12
    assert all(dot(p,p)==L and neg(p) in dirs for p in dirs)
    matrices={p:boost(p) for p in dirs}
    metric=scale(eye(4),-L)
    metric[0][0]=ONE
    for p,b in matrices.items():
        assert matmul(matmul(transpose(b),metric),b)==metric
        assert matmul(b,matrices[neg(p)])==eye(4)
        assert charpoly(b)[-1] == ONE
    # Independent hand-derived spin and vector traces.
    z=(1+4*ROOT5)/5
    w=(31+8*ROOT5)/25
    assert 25*z*z-10*z-79==ZERO
    assert z*z-2==w
    assert 625*w*w-1550*w+641==ZERO
    assert z.denominator()==5 and w.denominator()==25
    census=Counter()
    nontrivial=[]
    poly_checks=0
    normal_checks=0
    identity=eye(4)
    direction_values={ONE:"1",-ONE:"-1",ROOT5/5:"+sqrt(5)/5",-ROOT5/5:"-sqrt(5)/5"}
    cp=[ONE,-(w+2),2*w+2,-(w+2),ONE]
    for p,q in product(dirs,repeat=2):
        d=dot(p,q)/L
        census[direction_values[d]]+=1
        A,B=matrices[p],matrices[q]
        C=commutator(A,B,matrices[neg(p)],matrices[neg(q)])
        assert matmul(matmul(transpose(C),metric),C)==metric
        if d in (ONE,-ONE):
            assert C==identity
            continue
        # Direct 4x4 word agrees with spin trace prediction.
        assert trace(C)==z*z
        assert charpoly(C)==cp
        poly_checks+=1
        normal=[ZERO,*cross(p,q)]
        assert [dot(row,normal) for row in C]==normal
        normal_checks+=1
        nontrivial.append(C)
    assert census==Counter({"1":12,"-1":12,"+sqrt(5)/5":60,"-sqrt(5)/5":60})
    # Any 3 different unoriented axes give a basis; test the full six-
    # dimensional Lie-algebra certificate, not just its boost part.
    triple=Counter()
    for p,q,r in combinations(dirs,3):
        det=dot(p,cross(q,r))
        if any(x==neg(y) for x,y in combinations((p,q,r),2)):
            assert det==ZERO
            triple["opposite_pair"]+=1
        else:
            assert det!=ZERO
            ks=[boost_generator(x) for x in (p,q,r)]
            rs=[bracket(a,b) for a,b in combinations(ks,2)]
            basis=ks+rs
            assert rank([flatten(b) for b in basis])==6
            for b in basis:
                assert add(matmul(transpose(b),metric),matmul(metric,b))==scale(eye(4),0)
            triple["independent_lie_rank_six"]+=1
    assert triple==Counter({"opposite_pair":60,"independent_lie_rank_six":160})
    # Every pair: direct powers against scalar recurrence and the exact
    # unavoidable integer denominator of the trace in the {1,phi} basis.
    power_checks=0
    depths=12
    for C in nontrivial:
        P=identity
        previous,current=G(2),w
        for k in range(1,depths+1):
            P=matmul(P,C)
            assert trace(P)==2+current
            assert trace(P).denominator()==25**k
            assert vmodpi(trace(P)*(25**k))==pow(vmodpi(25*w),k,5)
            assert vmodpi(trace(P)*(25**k))!=0
            previous,current=current,w*current-previous
            power_checks+=1
    return {
        "arithmetic":"Exact rational coefficient pairs in Q(phi); phi^2=phi+1",
        "directions":len(dirs),
        "generator_metric_inverse_determinant_checks":len(dirs),
        "ordered_dot_census":dict(census),
        "direct_commutator_metric_checks":len(dirs)**2,
        "nontrivial_commutator_characteristic_polynomials":poly_checks,
        "fixed_spatial_normal_checks":normal_checks,
        "spin_trace_in_1_phi_basis":z.pair(),
        "vector_nontrivial_eigenvalue_sum_in_1_phi_basis":w.pair(),
        "unordered_direction_triples":dict(triple),
        "exact_commutator_power_checks":power_checks,
        "max_power_audited":depths,
        "trace_denominator_at_max_power":str(25**depths),
        "scope":"Finite exact audit of algebraic certificates. Topological density and all-power denominator growth follow from the proofs, not extrapolation."
    }

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
