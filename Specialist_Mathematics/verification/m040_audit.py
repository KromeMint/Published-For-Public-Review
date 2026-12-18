#!/usr/bin/env python3
"""M040: weighted forest + residue-rank formula for higher comparatives.
Standard library exact audit; --sympy adds direct integer Smith checks.
"""
from collections import Counter,defaultdict
from itertools import permutations,combinations_with_replacement,product
from math import comb,lcm
import argparse,json,random

def compose(a,b):return tuple(a[i] for i in b)
def identity(n):return tuple(range(n))
def perm_power(a,k):
    x=identity(len(a))
    while k:
        if k&1:x=compose(x,a)
        a=compose(a,a);k//=2
    return x
def perm_inv(a):
    x=[0]*len(a)
    for i,j in enumerate(a):x[j]=i
    return tuple(x)
def ord_perm(a):
    done=set();m=1
    for i in range(len(a)):
        if i in done:continue
        j=i;k=0
        while j not in done:
            done.add(j);j=a[j];k+=1
        m=lcm(m,k)
    return m
def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            a=0
            while n%p==0:n//=p;a+=1
            yield p,a
        p+=1
    if n>1:yield n,1
def vp(x,p):
    if not x:return None
    e=0
    while x%p==0:x//=p;e+=1
    return e

class DSU:
    def __init__(self,n):self.p=list(range(n))
    def root(self,i):
        while self.p[i]!=i:
            self.p[i]=self.p[self.p[i]];i=self.p[i]
        return i
    def union(self,i,j):
        i,j=self.root(i),self.root(j)
        if i==j:return False
        self.p[j]=i;return True
    def labels(self):
        lab={};return [lab.setdefault(self.root(i),len(lab)) for i in range(len(self.p))]

def split_perm(g,p):
    """Prime and prime-to-p parts. Higher p powers outside weighted theorem."""
    o=ord_perm(g);a=vp(o,p) or 0
    if a>1:raise ValueError("p^2 divides permutation order")
    if a==0:return identity(len(g)),g
    m=o//p
    bad=perm_power(g,m*pow(m,-1,p))
    good=identity(len(g)) if m==1 else perm_power(g,p*pow(p,-1,m))
    assert compose(bad,good)==g and ord_perm(bad)==p and ord_perm(good)==m
    return bad,good

def modular_pivots(rows,p,n):
    A=[[x%p for x in row] for row in rows]
    r=0;piv=[]
    for j in range(n):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k]
        u=pow(A[r][j],-1,p)
        A[r]=[x*u%p for x in A[r]]
        for i in range(r+1,len(A)):
            t=A[i][j]
            if t:
                for z in range(j+1,n):A[i][z]=(A[i][z]-t*A[r][z])%p
                A[i][j]=0
        piv.append(j);r+=1
        if r==len(A):break
    return piv

def forecast(channels,p,details=False):
    n=len(channels[0][0]);D=DSU(n);bad=[]
    for g,r in channels:
        b,a=split_perm(g,p)
        for i,j in enumerate(a):D.union(i,j)
        if b!=identity(n):
            q,t=divmod(r-1,p-1)
            bad.append((b,q,t+1))
    lab=D.labels();m=max(lab)+1
    # Kruskal on quotient labels; all edges of channel have weight q.
    edges=sorted((q,lab[i],lab[j]) for b,q,t in bad for i,j in enumerate(b))
    U=DSU(m);tree=[];adj=[[] for _ in range(m)]
    for q,i,j in edges:
        if U.union(i,j):
            idx=len(tree);tree.append(q);adj[i].append((j,idx));adj[j].append((i,idx))
    k=len(tree);c=m-k
    # Coordinate of a row on an oriented tree edge is subtree sum.
    parent=[-2]*m;pe=[-1]*m;order=[]
    for i in range(m):
        if parent[i]!=-2:continue
        parent[i]=-1;todo=[i]
        while todo:
            v=todo.pop();order.append(v)
            for w,e in adj[v]:
                if parent[w]==-2:
                    parent[w]=v;pe[w]=e;todo.append(w)
    residue_rows=[]
    for b,q,r in bad:
        bi=perm_inv(b)
        for i in range(n):
            v=[0]*m;j=i
            for h in range(r+1):
                v[lab[j]]+=(-1)**(r-h)*comb(r,h)
                j=bi[j]
            row=[0]*k
            for j in reversed(order):
                if parent[j]>=0:
                    w=tree[pe[j]]
                    if w>q:assert v[j]==0
                    elif w==q:row[pe[j]]=v[j]%p
                    v[parent[j]]+=v[j]
                else:assert v[j]==0
            residue_rows.append(row)
    pivot=set(modular_pivots(residue_rows,p,k))
    e=sorted([0]*(n-m)+[w+(i not in pivot) for i,w in enumerate(tree)])
    ans=e+[None]*c
    if details:return ans,{"good_orbits":m,"joint_orbits":c,"forest_weights":dict(Counter(tree)),"residue_rank":len(pivot),"positive_exponents":dict(Counter(x for x in e if x))}
    return ans

def stack(channels):
    n=len(channels[0][0]);A=[]
    for g,r in channels:
        gi=perm_inv(g)
        for i in range(n):
            v=[0]*n;j=i
            for k in range(r+1):
                v[j]+=(-1)**(r-k)*comb(r,k);j=gi[j]
            A.append(v)
    return A

def local_smith(A,p,K):
    M=p**K;A=[[x%M for x in row] for row in A]
    nr=len(A);nc=len(A[0]);out=[]
    for k in range(min(nr,nc)):
        pos=None;minimum=K
        for i in range(k,nr):
            for j in range(k,nc):
                e=vp(A[i][j],p)
                if e is not None and e<minimum:
                    minimum=e;pos=i,j
                    if not e:break
            if minimum==0:break
        if pos is None:out.extend([None]*(min(nr,nc)-k));break
        i,j=pos;A[k],A[i]=A[i],A[k]
        for row in A:row[k],row[j]=row[j],row[k]
        d=p**minimum;modu=M//d;u=pow(A[k][k]//d,-1,modu)
        for i in range(k+1,nr):
            assert A[i][k]%d==0
            q=A[i][k]//d*u%modu
            if q:
                for j in range(k+1,nc):A[i][j]=(A[i][j]-q*A[k][j])%M
            A[i][k]=0
        out.append(minimum)
    return out

def integer_smith(A):
    from sympy import Matrix,ZZ
    from sympy.matrices.normalforms import smith_normal_form
    D=smith_normal_form(Matrix(A),domain=ZZ)
    return [abs(int(D[i,i])) for i in range(min(D.rows,D.cols))]

def all_invariants(channels):
    n=len(channels[0][0])
    ps=sorted({p for g,r in channels for p,a in prime_factors(ord_perm(g))})
    D=DSU(n)
    for g,r in channels:
        for i,j in enumerate(g):D.union(i,j)
    c=len(set(D.labels()));d=[1]*(n-c)
    for p in ps:
        e=forecast(channels,p)
        assert e[n-c:]==[None]*c
        d=[a*p**b for a,b in zip(d,e[:n-c])]
    return d+[0]*c

def A5_data():
    G=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
    ix={g:i for i,g in enumerate(G)}
    T=[[ix[compose(g,h)] for h in G] for g in G]
    inv=[row.index(0) for row in T]
    O=[ord_perm(a) for a in G]
    V=[i for i,g in enumerate(G) if g[4]==4 and O[i]<=2]
    def action(H):
        lab=[-1]*60;reps=[]
        for i in range(60):
            if lab[i]>=0:continue
            for j in H:lab[T[i][j]]=len(reps)
            reps.append(i)
        return [tuple(lab[T[g][i]] for i in reps) for g in range(60)]
    x=ix[(1,2,3,4,0)]
    X=sorted({T[T[i][x]][inv[i]] for i in range(60)})
    Y=[i for i in range(60) if O[i]==3]
    freq=Counter(T[T[inv[x]][inv[y]]][T[x][y]] for x in X for y in Y)
    assert Counter((O[k],v) for k,v in freq.items())=={(3,6):20,(5,10):12}
    return G,T,inv,O,freq,[action(h) for h in ([0,V[1]],V,[0])]

def test_local(channels,p):
    pred=forecast(channels,p)
    K=max([e for e in pred if e is not None]+[0])+2
    assert local_smith(stack(channels),p,K)==pred,(channels,p,pred)
    return pred

def run(use_sympy):
    G,T,inv,O,freq,actions=A5_data();counts=Counter()
    U=sorted(freq);C3=[u for u in U if O[u]==3];C5=[u for u in U if O[u]==5]
    base={}
    # Exhaustively certify every mixed effective pair's bounded residual rank.
    for P in actions:
        N=len(P[0]);base[str(N)]={}
        for p,bs,gs in [(3,C3,C5),(5,C5,C3)]:
            for r in range(1,p):
                ref=None
                for x,y in product(bs,gs):
                    channels=[(P[x],r),(P[y],1)]
                    predicted=forecast(channels,p)
                    rank=len(modular_pivots(stack(channels),p,N))
                    assert predicted.count(0)==rank
                    assert all(e in (0,1,None) for e in predicted)
                    assert predicted.count(None)==1
                    k=predicted.count(1)
                    if ref is None:ref=k
                    assert ref==k
                    counts["exhaustive_mixed_pair_residual_rank_checks"]+=1
                base[str(N)][f"p={p},b={r}"]=ref
    # Every unordered native effective pair, including repetition, at a
    # deterministic unequal-depth assignment. Validate every relevant prime.
    rng=random.Random(400231)
    for P in actions:
        for i,j in combinations_with_replacement(U,2):
            channels=[(P[i],rng.randint(1,15)),(P[j],rng.randint(1,15))]
            for p in set([O[i],O[j]]):
                test_local(channels,p)
                counts["higher_depth_native_pair_prime_components"]+=1
    # Multi-channel examples and general squarefree-order permutations:
    # includes composite order 6, where a good part and bad part coexist.
    for P in actions:
        for _ in range(45):
            channels=[(P[i],rng.randint(1,18)) for i in rng.choices(U,k=rng.randint(3,5))]
            for p in (2,3,5,7):
                test_local(channels,p)
                counts["native_multichannel_prime_components"]+=1
    seen=Counter()
    for _ in range(180):
        N=rng.randint(3,10);channels=[]
        while len(channels)<rng.randint(2,4):
            x=list(range(N));rng.shuffle(x);x=tuple(x);o=ord_perm(x)
            if any(a>1 for p,a in prime_factors(o)):continue
            channels.append((x,rng.randint(1,12)))
            seen[o]+=1
        for p in sorted({2,3,5,7}|{p for a,r in channels for p,e in prime_factors(ord_perm(a))}):
            test_local(channels,p)
            counts["general_squarefree_permutation_prime_components"]+=1
    assert seen[6]>0
    if use_sympy:
        # Independent integer Smith on much smaller matrices and special mixed
        # native pair powers, and compact quotient residual examples.
        for _ in range(90):
            N=rng.randint(3,10);channels=[]
            for j in range(3):
                while True:
                    a=list(range(N));rng.shuffle(a);a=tuple(a)
                    if all(e==1 for p,e in prime_factors(ord_perm(a))):break
                channels.append((a,rng.randint(1,6)))
            assert all_invariants(channels)==integer_smith(stack(channels))
            counts["independent_integer_smith_cases"]+=1
        for P in actions:
            for r,s in [(1,1),(2,3),(3,4)]:
                ch=[(P[C3[0]],r),(P[C5[0]],s)]
                assert all_invariants(ch)==integer_smith(stack(ch))
                counts["independent_integer_smith_cases"]+=1
    examples={}
    for P in actions:
        ch=[(P[C3[0]],7),(P[C5[0]],10)]
        examples[str(len(P[0]))]={"orders":[7,10],"smith_histogram":{str(x):v for x,v in Counter(all_invariants(ch)).items()},"local":{str(p):forecast(ch,p,True)[1] for p in (3,5)}}
    return {"counts":dict(counts),"mixed_pair_base_residue_defects":base,"general_permutation_order_census":dict(seen),"examples":examples,"scope":"Exact finite audit; weighted-forest theorem proves arbitrary depths for order-prime valuation at most one at the chosen prime."}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sympy",action="store_true")
    print(json.dumps(run(p.parse_args().sympy),indent=2,sort_keys=True))
