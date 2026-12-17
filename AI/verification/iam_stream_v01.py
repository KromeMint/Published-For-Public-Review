"""Independent streaming 2I prefix prototype; no group-product LUT or RNG.
Virtual event time is a scheduling model, not the IAM physical clock.
"""
from itertools import product, permutations
from collections import deque
from heapq import heappush, heappop
from time import perf_counter
Z=(0,0); ONE=(1,0); PHI=(0,1); R=(-1,1)
E=((2,0),Z,Z,Z); NEG=((-2,0),Z,Z,Z)
def add(x,y): return x[0]+y[0],x[1]+y[1]
def scale(x,s): return x[0]*s,x[1]*s
def mul(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c+b*d
def qmul(x,y):
    out=[Z]*4
    for i,j in product(range(4),repeat=2):
        if i==0:k,s=j,1
        elif j==0:k,s=i,1
        elif i==j:k,s=0,-1
        else:k,s=6-i-j,1 if (i,j) in ((1,2),(2,3),(3,1)) else -1
        out[k]=add(out[k],scale(mul(x[i],y[j]),s))
    assert all(a%2==b%2==0 for a,b in out)
    return tuple((a//2,b//2) for a,b in out)

def vertices():
    v=set()
    for i,s in product(range(4),(-1,1)):
        q=[Z]*4;q[i]=(2*s,0);v.add(tuple(q))
    for signs in product((-1,1),repeat=4):v.add(tuple(scale(ONE,s) for s in signs))
    for p in permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
        for signs in product((-1,1),repeat=3):
            q=(Z,scale(ONE,signs[0]),scale(PHI,signs[1]),scale(R,signs[2]))
            v.add(tuple(q[i] for i in p))
    assert len(v)==120
    return sorted(v)
def order(q):
    x=E
    for k in range(1,121):
        x=qmul(x,q)
        if x==E:return k
    raise AssertionError('closure')
V=vertices(); A=[q for q in V if order(q)==5]; B=[q for q in V if order(q)==6]
assert len(A)==24 and len(B)==20

def token(i,fixed=False):
    # deterministic changing noncommuting generators, not a learned token encoder
    return (A[0],B[0]) if fixed else (A[(7*i+i//7)%24], B[(11*i+i//3)%20])
def delays(i,profile):
    # Virtual event service durations, independently varied by side.
    if profile==0:return 1+(7*i%5),1+((3*i+2)%5)
    if profile==1:return 1+(i%2)*5,1+((i+1)%2)*5
    if profile==2:return 1,5
    raise ValueError(profile)

def reference(n,seed=E,fixed=False):
    q=seed; out=[]
    for i in range(n):
        a,b=token(i,fixed);q=qmul(qmul(a,q),b);out.append(q)
    return out

def stream(n,window=8,profile=0,seed=E,fixed=False,tie=0):
    assert n>0 and window>0
    # Origin occurs at virtual time 1. Only input event is initially enabled.
    # Each side has a FIFO dependency chain. Joins use version-matched prefixes.
    queues=[deque(),deque()]; busy=[False,False]; state=[E,E]
    pending={}; heap=[]; admitted=emitted=0; outputs=[]; last_admit=1
    first_output=None; peak=0; blocked=0; latest=[0,0]; next_input=1
    def schedule(t,kind,side=-1,i=-1):
        priority=(0 if kind=='done' else 1) if tie==0 else (1 if kind=='done' else 0)
        heappush(heap,(t,priority,side if tie==0 else -side,kind,side,i))
    def launch(t,s):
        if queues[s] and not busy[s]:
            i,g=queues[s].popleft();busy[s]=True
            schedule(t+delays(i,profile)[s],'done',s,i)
            active[s]=g
    active=[None,None];schedule(2,'input')
    while heap:
        t,_,_,kind,s,i=heappop(heap)
        if kind=='input':
            if admitted==n:continue
            if admitted-emitted>=window:
                blocked+=1;next_input=t+1;schedule(next_input,'input');continue
            i=admitted;admitted+=1;last_admit=t;pending[i]=[None,None]
            a,b=token(i,fixed)
            for s,g in enumerate((a,b)):queues[s].append((i,g));launch(t,s)
            peak=max(peak,admitted-emitted)
            if admitted<n:next_input=t+1;schedule(next_input,'input')
        else:
            assert busy[s] and i==latest[s]
            g=active[s];state[s]=qmul(g,state[s]) if s==0 else qmul(state[s],g)
            latest[s]+=1;busy[s]=False;pending[i][s]=state[s]
            # Side-local work can proceed before matching output is ready.
            launch(t,s)
            while emitted in pending and all(x is not None for x in pending[emitted]):
                l,r=pending.pop(emitted);q=qmul(qmul(l,seed),r)
                outputs.append((t,q));emitted+=1
                if first_output is None:first_output=t
    assert admitted==emitted==n and not pending
    return dict(outputs=outputs, elapsed=outputs[-1][0]-1,first=first_output-1,
                peak=peak,blocked=blocked,overlap=sum(t<last_admit for t,q in outputs),
                last_input=last_admit-1,final=outputs[-1][1])

def main():
    n=10000; start=perf_counter();expected=reference(n)
    for p in range(3):
        serial=stream(n,1,p)
        for w in (2,8,32):
            s=stream(n,w,p);assert [q for _,q in s['outputs']]==expected
            print(f'profile={p} window={w} serial={serial["elapsed"]} elapsed={s["elapsed"]} ratio={serial["elapsed"]/s["elapsed"]:.6f} first={s["first"]} peak={s["peak"]} overlap={s["overlap"]} backpressure={s["blocked"]}')
        assert [q for _,q in serial['outputs']]==expected
    # Opposite event tie-break policies, including nonidentity seed.
    for seed in (E,V[17]):
        a=stream(1000,8,1,seed,tie=0);b=stream(1000,8,1,seed,tie=1)
        assert [q for _,q in a['outputs']]==[q for _,q in b['outputs']]==reference(1000,seed)
    for seed in (E,V[17]):
        s=stream(60,8,1,seed,True);out=[q for _,q in s['outputs']]
        assert out[14]==qmul(NEG,seed) and out[29]==seed and out[59]==seed
    print('All checks passed; host test seconds',round(perf_counter()-start,3))
if __name__=='__main__':main()
