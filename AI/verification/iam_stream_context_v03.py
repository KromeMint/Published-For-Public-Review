"""Exact asynchronous rolling context control, not IAM RTL."""
from collections import deque
from heapq import heappush, heappop
from itertools import product
from iam_stream_v01 import E, NEG, V, A, B, qmul, scale
EDGE=tuple(q for q in V if q[0]==(0,1)); assert len(EDGE)==12
def inv(q): return (q[0],)+tuple(scale(x,-1) for x in q[1:])
def powers(g,n):
    r=[E]
    for _ in range(n-1):r.append(qmul(r[-1],g))
    return r
# Fixed tick factors, not a product or history lookup table.
L,R=powers(A[0],5),powers(B[0],6)
def transport(q,p):return qmul(qmul(L[p%5],q),R[p%6])
class Cell:
    def __init__(self,j):
        self.physical=E;self.phase=0;self.activation=1+j;self.period=1+j%3
    def read(self,t):
        p=max(0,(t-self.activation)//self.period);assert p>=self.phase
        self.physical=transport(self.physical,p-self.phase);self.phase=p
        return transport(self.physical,-p)
    def write(self,q):self.physical=transport(q,self.phase)
def gen(i):
    if i%11==1:return inv(EDGE[((i-1)*7+(i-1)//9)%12])
    return EDGE[(i*7+i//9)%12]
def delay(j,i,profile):
    if profile==0:return 1+(j*3+i*7)%5
    if profile==1:return 1+5*((j+i)%2)
    return 1+j%3
def stream(n,k,window,profile,check,reverse=False):
    cells=[Cell(j) for j in range(k)];qs=[deque() for _ in cells]
    active=[None]*k;done=[0]*k;heap=[];admitted=emitted=0
    first=None;last=1;peak=blocked=overlap=0
    def push(t,j):heappush(heap,(t,-j if reverse else j,j))
    def launch(t,j):
        if active[j] is None and qs[j]:
            active[j]=qs[j].popleft();i=active[j][0]
            push(max(t,cells[j].activation)+delay(j,i,profile),j)
    push(2,-1) # center event at 1; later activation offsets are illustrative
    while heap:
        t,_,j=heappop(heap)
        if j==-1:
            if admitted-emitted>=window:
                blocked+=1;push(t+1,-1);continue
            i=admitted;admitted+=1;qs[0].append((i,gen(i),E,E));launch(t,0)
            peak=max(peak,admitted-emitted)
            if admitted<n:push(t+1,-1)
        else:
            i,g,up_old,up_new=active[j];assert i==done[j]
            old=cells[j].read(t);new=qmul(up_old,g);cells[j].write(new)
            assert cells[j].read(t)==new
            oldest=qmul(new,inv(up_new));check(i,j,old,new,oldest)
            done[j]+=1;active[j]=None;launch(t,j)
            if j+1<k:
                qs[j+1].append((i,g,old,new));launch(t,j+1)
            else:
                assert i==emitted;emitted+=1;last=t
                if first is None:first=t
                if admitted<n:overlap+=1
    assert emitted==admitted==n and done==[n]*k
    return dict(elapsed=last-1,first=first-1,peak=peak,blocked=blocked,overlap=overlap)
def verify(n,k,window,profile,reverse=False):
    def oracle(i,length):
        q=E
        for h in range(max(0,i-length+1),i+1):q=qmul(q,gen(h))
        return q
    def check(i,j,old,new,oldest):
        assert old==oracle(i-1,j+1) and new==oracle(i,j+1)
        assert oldest==(gen(i-j) if i>=j else E)
    return stream(n,k,window,profile,check,reverse)
def main():
    for q in V:
        p=q
        for t in range(1,31):
            p=qmul(qmul(A[0],p),B[0]);assert p==transport(q,t)
            assert transport(p,-t)==q
        assert transport(q,15)==qmul(NEG,q) and p==q
    print('3600 moving-frame transport comparisons and inverse checks passed',flush=True)
    n=512;k=8
    for profile,window in product(range(3),(1,4,16)):
        print(profile,window,verify(n,k,window,profile),flush=True)
    print('opposite tie policy',verify(n,k,16,1,True),flush=True)
    print('All 40960 stage events passed old state, suffix, oldest-letter and moving-frame checks',flush=True)
if __name__=='__main__':main()
