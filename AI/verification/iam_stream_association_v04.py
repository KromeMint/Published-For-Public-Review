"""Exact streaming motif association in moving quaternion frames.
Independent model; not actual IAM RTL or a learned attention mechanism.
"""
from collections import Counter, deque
from heapq import heappush, heappop
from itertools import product
from iam_stream_v01 import E, qmul
from iam_stream_context_v03 import EDGE, Cell, transport, delay, gen

K=4
PATTERNS=((0,1,2,3),(3,2,1,0),(0,11,1,10),(1,10,0,11),
          (2,9,3,8),(3,8,2,9),(0,0,0,0),(1,2,3,4))
assert all(qmul(EDGE[i],EDGE[11-i])==E for i in range(12))
def suffixes(word):
    s=[E]
    for g in reversed(word):s.append(qmul(g,s[-1]))
    return s[1:]
QUERIES=[suffixes(tuple(EDGE[i] for i in w)) for w in PATTERNS]
ALL=(1<<len(PATTERNS))-1

def input_at(i):
    block,off=divmod(i,12)
    if off<4:return EDGE[PATTERNS[block%len(PATTERNS)][off]]
    return gen(i)

def census(n):
    count=Counter()
    for word in product(EDGE,repeat=n):count[suffixes(word)[-1]]+=1
    return len(count),sum(v for v in count.values() if v>1),max(count.values()),sum(v*(v-1) for v in count.values())

def stream(n,window,profile,reverse=False):
    cells=[Cell(j) for j in range(K)]; queues=[deque() for _ in cells];active=[None]*K
    done=[0]*K; heap=[]; admitted=emitted=0; false_positive=hits=checks=0;first=None;last=1;overlap=0
    oracle=deque(maxlen=K)
    def push(t,j):heappush(heap,(t,-j if reverse else j,j))
    def launch(t,j):
        if active[j] is None and queues[j]:
            active[j]=queues[j].popleft();i=active[j][0]
            push(max(t,cells[j].activation)+delay(j,i,profile),j)
    push(2,-1)
    while heap:
        t,_,j=heappop(heap)
        if j==-1:
            if admitted-emitted>=window:push(t+1,-1);continue
            i=admitted;admitted+=1;queues[0].append((i,input_at(i),E,ALL));launch(t,0)
            if admitted<n:push(t+1,-1)
        else:
            i,g,up_old,mask=active[j];assert i==done[j]
            cell=cells[j];old=cell.read(t);new=qmul(up_old,g);cell.write(new)
            local=0
            for m,query in enumerate(QUERIES):
                if cell.physical==transport(query[j],cell.phase):local|=1<<m
                checks+=1
            mask &= local
            done[j]+=1;active[j]=None;launch(t,j)
            if j+1<K:queues[j+1].append((i,g,old,mask));launch(t,j+1)
            else:
                assert i==emitted;emitted+=1;oracle.append(g)
                expected=sum(1<<m for m,w in enumerate(PATTERNS) if tuple(oracle)==tuple(EDGE[a] for a in w))
                assert mask==expected,(i,mask,expected)
                assert local&expected==expected
                hits+=expected.bit_count();false_positive+=(local&~expected).bit_count()
                if first is None:first=t
                last=t;overlap+=admitted<n
    assert emitted==n and done==[n]*K
    return dict(outputs=n,comparisons=checks,true_matches=hits,endpoint_false_positives=false_positive,elapsed=last-1,first=first-1,overlap=overlap)

def main():
    for n in (2,3,4):print('census',n,census(n),flush=True)
    for profile in range(3):
        for window in (1,8):print(profile,window,stream(384,window,profile),flush=True)
    print('reverse tie',stream(384,8,1,True),flush=True)
    print('All query masks matched the independent token oracle.')
if __name__=='__main__':main()
