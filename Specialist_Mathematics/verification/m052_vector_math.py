"""Exact companion audit for M052. Python 3 standard library, no floating point."""
from itertools import permutations, product, combinations
from collections import Counter
from random import Random
from math import comb

Z=(0,0); ONE=(1,0); PHI=(0,1); PSI=(1,-1); U=(-1,1); D=(-2,1)
checks=Counter()
def ck(b, label):
    assert b, label
    checks[label]+=1
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def sc(a,n): return (a[0]*n,a[1]*n)
def sm(xs):
    r=Z
    for x in xs: r=add(r,x)
    return r
def divexact(a,n):
    assert n and a[0]%n==0 and a[1]%n==0
    return (a[0]//n,a[1]//n)
def sigma(a): return (a[0]+a[1],-a[1])
def norm(a): return a[0]**2+a[0]*a[1]-a[1]**2
def va(a,b): return tuple(add(x,y) for x,y in zip(a,b))
def vn(a): return tuple(map(neg,a))
def vs(a,b): return va(a,vn(b))
def vm(a,t): return tuple(mul(x,t) for x in a)
def vi(a,n): return tuple(sc(x,n) for x in a)
def dot(a,b): return sm(mul(x,y) for x,y in zip(a,b))
def cross(a,b):
    x,y,z=a; X,Y,Z_=b
    return (sub(mul(y,Z_),mul(z,Y)),sub(mul(z,X),mul(x,Z_)),sub(mul(x,Y),mul(y,X)))
def wedge(a,b): return tuple(sub(mul(a[i],b[j]),mul(a[j],b[i])) for i,j in combinations(range(len(a)),2))
def qc(a): return (a[0],*vn(a[1:]))
def qm(a,b): # ordinary Hamilton coordinate product, arbitrary golden integers
    w,*v=a; W,*V=b
    return (sub(mul(w,W),dot(v,V)),*va(va(vm(V,w),vm(v,W)),cross(v,V)))
def half(a): return tuple(divexact(x,2) for x in a)
def qm2(a,b): return half(qm(a,b)) # product for doubled coordinates
def det(A):
    n=len(A); out=Z
    for t in permutations(range(n)):
        v=ONE
        for i,j in enumerate(t): v=mul(v,A[i][j])
        out=add(out,sc(v,(-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n))))
    return out
def minor(A,i,j): return [[A[r][c] for c in range(len(A)) if c!=j] for r in range(len(A)) if r!=i]
def matvec(A,x): return tuple(dot(row,x) for row in A)

# Exact signed 600-cell with the even-permutation convention of preprint 004.
G=[]
for i in range(4):
    for s in (-1,1): G.append(tuple((2*s,0) if i==j else Z for j in range(4)))
for s in product((-1,1),repeat=4): G.append(tuple((x,0) for x in s))
for t in permutations(range(4)):
    if sum(t[i]>t[j] for i in range(4) for j in range(i+1,4))%2: continue
    for a,b,c in product((-1,1),repeat=3):
        v=[Z,sc(ONE,a),sc(PHI,b),sc(U,c)]
        G.append(tuple(v[i] for i in t))
GS=set(G); E=((2,0),Z,Z,Z)
ck(len(G)==len(GS)==120,"carrier")
for q in G:
    ck(dot(q,q)==(4,0),"unit_norm")
    for r in G:
        ck(qm2(q,r) in GS,"hamilton_closure")
        d=vs(r,q)
        ck(dot(d,d)==sub((8,0),sc(dot(q,r),2)),"chord_norm")
        # doubled endpoint-relative identity: q*(qbar*r - 1) = r-q
        w=qm2(qc(q),r)
        ck(qm2(q,vs(w,E))==d,"relative_chord")
        ck(qm2(vs(qm2(r,qc(q)),E),q)==d,"left_relative_chord")
# Anchor nearest neighbors; in this convention Im(2r) is a cyclic permutation
# of (0,+/-1,+/-(phi-1)). At any q left translation carries these 12 neighbors.
N=[r for r in G if r[0]==PHI]
ck(len(N)==12,"nearest_count")
C=[vs(r,E) for r in N] # rows are doubled physical chord coordinates
unitpowers={}; f=ONE
for k in range(1,7):
    f=mul(f,U);unitpowers[sc(f,4)]=k;unitpowers[sc(f,-4)]=k
hist=Counter();norms=Counter();inverse_entries=Counter();type_hist=Counter()
def rowtype(r): return r[1:].index(Z)
for inds in combinations(range(12),4):
    A=[C[i] for i in inds]; detA=det(A)
    types=tuple(sorted(Counter(rowtype(N[i]) for i in inds).values(),reverse=True))
    if detA==Z: hist["singular"]+=1;type_hist[types,"singular"]+=1;continue
    k=unitpowers[detA];hist[f"phi^-{k}"]+=1;type_hist[types,f"phi^-{k}"]+=1;norms[norm(detA)]+=1
    # Inverse of actual chord matrix A/2 = 2 adj(A)/det(A).
    B=[]
    for i in range(4):
        row=[]
        for j in range(4):
            num=mul(sc(det(minor(A,j,i)),2*(-1)**(i+j)),sigma(detA))
            row.append(divexact(num,norm(detA)))
        B.append(row)
    # B(A/2)=I, so BA=2I. Every B entry is a golden integer.
    for i in range(4):
        for j in range(4):
            ck(dot(B[i],tuple(A[r][j] for r in range(4)))==((2,0) if i==j else Z),"golden_inverse")
            ck(dot(A[i],tuple(B[r][j] for r in range(4)))==((2,0) if i==j else Z),"golden_inverse")
    inverse_entries.update(v for row in B for v in row)
ck(hist=={"singular":75,"phi^-2":30,"phi^-3":180,"phi^-4":180,"phi^-5":30},"basis_census")
ck(norms=={16:210,-16:210},"det_norm_census")

# Explicit four-chord chart, used in the text. Inputs are local inner products
# with chords of actual size 1/2; here they are stored at twice their value.
def qr(a,b,c):return (PHI,a,b,c)
chosen=[qr(Z,neg(ONE),neg(U)),qr(Z,neg(ONE),U),qr(Z,ONE,neg(U)),qr(neg(ONE),neg(U),Z)]
ck(all(r in N for r in chosen),"explicit_chart")
def decode(m):
    m0,m1,m2,m3=m
    z=mul(PHI,sub(m1,m0))
    y=sub(m2,m0)
    t=neg(mul(mul(PHI,PHI),add(m1,m2)))
    x=sub(sub(add(m1,m2),mul(U,y)),sc(m3,2))
    return (t,x,y,z)
rng=Random(52020)
for q in G:
    local=[qm2(q,r) for r in N]
    actual={r for r in G if dot(q,r)==sc(PHI,2)}
    ck(set(local)==actual,"transported_neighborhood")
    # 12 nearest displacements; sum and second moments in local frame.
    # Tangent coordinates use Im(2r), whose raw second moments are 4(3-phi).
    rotated=[qm2(q,r) for r in chosen]
    chords=[vs(r,q) for r in rotated]
    for _ in range(20):
        x=tuple((rng.randint(-1000,1000),rng.randint(-1000,1000)) for _ in range(4))
        # global v=q*x, represented at scale 2, while x is unscaled.
        v=qm(q,x)
        # m4 = 4*m = inner product of doubled global chord and doubled v.
        m4=tuple(dot(c,v) for c in chords)
        ck(decode(m4)==vi(x,4),"local_chart_reconstruction")
        ck(qm(q,decode(m4))==vi(v,4),"world_chart_reconstruction")
for i in range(3):
    ck(sm(r[i+1] for r in N)==Z,"local_tangent_sum")
    for j in range(3):
        want=sc((3,-1),4) if i==j else Z
        ck(sm(mul(r[i+1],r[j+1]) for r in N)==want,"local_tangent_gram")
# Signed carrier tight frame in doubled coordinates: sum 4qq^T = 120 I.
for i in range(4):
    ck(sm(q[i] for q in G)==Z,"global_center")
    for j in range(4):
        ck(sm(mul(q[i],q[j]) for q in G)==((120,0) if i==j else Z),"global_tight_frame")

# String roots and reversible boundary propagation, plus bilinear comparisons.
def delta(X): return [vs(b,a) for a,b in zip(X,X[1:])]
def lineage(X):
    L=[X]
    while len(L[-1])>1: L.append(delta(L[-1]))
    return L
for _ in range(250):
    deg=rng.randrange(1,7); c=[tuple((rng.randint(-15,15),rng.randint(-15,15)) for _ in range(4)) for j in range(deg+1)]
    X=[tuple(sm(sc(c[j][i],comb(t,j)) for j in range(min(t,deg)+1)) for i in range(4)) for t in range(20)]
    L=lineage(X)
    ck(all(all(a==Z for a in v) for v in L[deg+1]),"terminator")
    state=tuple(c)
    for t in range(19-deg):
        ck(all(state[j]==L[j][t] for j in range(deg+1)),"vector_boundary")
        nxt=tuple(va(state[j],state[j+1]) if j<deg else state[j] for j in range(deg+1))
        back=[nxt[-1]]
        for j in reversed(range(deg)):back.append(vs(nxt[j],back[-1]))
        ck(tuple(reversed(back))==state,"vector_reversal")
        state=nxt
    for t in range(19):
        v,w=X[t],X[t+1]; y,z=X[19-t],X[18-t]
        ck(sub(dot(w,z),dot(v,y))==add(dot(vs(w,v),z),dot(v,vs(z,y))),"dot_leibniz")
        ck(vs(wedge(w,z),wedge(v,y))==va(wedge(vs(w,v),z),wedge(v,vs(z,y))),"wedge_leibniz")
        ck(dot(wedge(v,y),wedge(v,y))==sub(mul(dot(v,v),dot(y,y)),mul(dot(v,y),dot(v,y))),"gram_identity")
        ck(qm((Z,*v[1:]),(Z,*y[1:]))==(neg(dot(v[1:],y[1:])),*cross(v[1:],y[1:])),"pure_quaternion_product")

# Representative fixed H30 clock from 004; signed, projective and difference
# closure on every vertex. Doubling format is exact including chord vectors.
a=(neg(PHI),Z,ONE,U); b=(ONE,ONE,ONE,ONE)
ck(a in GS and b in GS,"clock_generators")
def T(v):return qm2(qm2(a,v),b)
# For carrier vectors and their differences, linearity ensures exact halves.
for q in G:
    path=[q]
    for t in range(30):path.append(T(path[-1]))
    ck(path[15]==vn(q) and path[30]==q and len(set(path[:30]))==30,"signed_clock")
    ck(all(path[t+15]==vn(path[t]) for t in range(15)),"antipodal_clock")
    ck(tuple(sm(q[i] for q in path[:30]) for i in range(4))==(Z,)*4,"periodic_sum")
    d=[vs(y,x) for x,y in zip(path,path[1:])]
    ck(all(T(d[t])==d[t+1] for t in range(29)),"clock_vector_comparative")
    for t in range(30):
        ck(dot(path[t],path[t])==dot(path[0],path[0]),"clock_norm")
        ck(dot(d[t],d[t])==dot(d[0],d[0]),"clock_chord_norm")
print("M052 exact audit")
print("nearest-neighbor chart choices at each vertex:",dict(sorted(hist.items())))
print("nonzero determinant norm of doubled row matrix:",dict(sorted(norms.items())))
print("chart census by multiplicity pattern:")
for (types,kind),n in sorted(type_hist.items()):print(types,kind,n)
print("valid charts across 120 signed anchors (by left transport):",420*120)
print("integer inverse entries certified:",sum(inverse_entries.values()))
for k,v in sorted(checks.items()):print(k,v)
print("total assertion calls:",sum(checks.values()))
