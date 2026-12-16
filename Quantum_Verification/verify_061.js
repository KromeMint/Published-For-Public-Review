// Native 600-cell integral transit quotient. Node.js, no dependencies.
const check=(x,m)=>{if(!x)throw Error(m)},Z=[0,0],I=[1,0],P=[0,1],M=[-1,1],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],neg=a=>a.map(x=>-x),eq=(a,b)=>a.every((x,i)=>x===b[i]),key=JSON.stringify,perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(y=>[x,...y])):[[]];
const vs=new Map(),put=q=>vs.set(key(q),q);
for(let i=0;i<4;i++)for(let s of [-2,2])put(Array.from({length:4},(_,j)=>i===j?[s,0]:Z));
for(let n=0;n<16;n++)put(Array.from({length:4},(_,i)=>[n>>i&1?1:-1,0]));
for(let p of perms([0,1,2,3])){if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2)continue;for(let n=0;n<8;n++){let a=[Z,...[I,P,M].map((x,i)=>n>>i&1?x:neg(x))];put(p.map(i=>a[i]))}}
const V=[...vs.values()],N=V.length,adj=V.map(q=>V.map((r,j)=>eq(q.reduce((s,x,k)=>add(s,mul(x,r[k])),Z),[0,2])?j:-1).filter(j=>j>=0));check(N===120&&adj.every(a=>a.length===12),"geometry");
let edges=[],id=new Map();for(let i=0;i<N;i++)for(let j of adj[i]){id.set(i*N+j,edges.length);edges.push([i,j])}const E=(i,j)=>id.get(i*N+j);
let rows=[];for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(i!==j&&!adj[i].includes(j)){let k=adj[i].filter(x=>adj[j].includes(x));for(let x of k.slice(1))rows.push(new Map([[E(i,x),1],[E(x,j),1],[E(i,k[0]),-1],[E(k[0],j),-1]]))}
check(rows.length===4800,"two-step count");
const root=0,a=adj[root][0],b=adj[root].find(j=>adj[a].includes(j));let parent=Array(N).fill(-1),order=[root,a,b];parent[root]=root;parent[a]=root;parent[b]=a;for(let i of order)for(let j of adj[i])if(parent[j]===-1){parent[j]=i;order.push(j)}
check(order.length===N,"tree");let tree=new Set(order.slice(1).map(j=>E(parent[j],j))),e2=E(a,root),e3=E(b,root),omit=new Set([...tree,e3]),cols=edges.map((_,i)=>i).filter(i=>!omit.has(i));
let rs=rows.map(r=>{let m=new Map();for(let [i,v] of r){if(tree.has(i))continue;if(i===e3)i=e2;m.set(i,(m.get(i)||0)+v);if(!m.get(i))m.delete(i)}return m});
let piv=new Map(),schedule=[],nonunit=0,max=1;for(let index=0;index<rs.length;index++){let row=new Map(rs[index]),ops=[];while(row.size){let i=Math.min(...row.keys()),v=row.get(i);if(!piv.has(i)){if(Math.abs(v)!==1){nonunit++;break}if(v===-1)for(let [k,w] of row)row.set(k,-w);piv.set(i,row);schedule.push({index,i,sign:v,ops});break}ops.push([i,v]);for(let [k,w] of piv.get(i)){let u=(row.get(k)||0)-v*w;check(Number.isSafeInteger(u),"integer overflow");if(u){row.set(k,u);max=Math.max(max,Math.abs(u))}else row.delete(k)}}}
check(piv.size===1320&&cols.every(i=>piv.has(i)),"unimodular pivots");
const normalize=x=>{let s=Array(N).fill(0n),d=Array(N).fill(0n);for(let j of order.slice(1)){let i=parent[j];s[j]=s[i]+x[E(i,j)];d[j]=d[i]+1n}let c=s[b]+x[e3]-s[a]-x[e2],h=s.map((v,i)=>v-d[i]*c),y=edges.map(([i,j],k)=>x[k]-c-h[j]+h[i]);check([...tree].every(i=>y[i]===0n)&&y[e2]===y[e3],"gauge");return y};
const read=(x,r)=>[...r].reduce((s,[i,v])=>s+BigInt(v)*x[i],0n);
function decode(values){let rhs=new Map();for(let [k,r] of schedule.entries()){let v=values[k];for(let [j,f] of r.ops)v-=BigInt(f)*rhs.get(j);rhs.set(r.i,BigInt(r.sign)*v)}let x=Array(edges.length).fill(0n);for(let i of cols.slice().reverse()){let v=rhs.get(i);for(let [j,f] of piv.get(i))if(j!==i)v-=BigInt(f)*x[j];x[i]=v}x[e3]=x[e2];return x}
let trials=0,checks=0,seed=0x600ce11;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return BigInt(seed)};
for(let bits of [1,8,32,128,512])for(let t=0;t<4;t++){let x=edges.map(()=>{let v=0n;for(let j=0;j<bits;j+=32)v=(v<<32n)|rand();v&=(1n<<BigInt(bits))-1n;return rand()&1n?-v:v}),y=normalize(x),z=decode(schedule.map(r=>read(x,rows[r.index])));check(eq(y,z),"decode");for(let r of rows){check(read(x,r)===read(z,r),"all observations");checks++}trials++}
let incidences=Array(edges.length).fill(0);for(let r of schedule)for(let i of rows[r.index].keys())incidences[i]++;
const hist={};for(let i of cols){let n=incidences[i]+(i===e2?incidences[e3]:0);hist[n]=(hist[n]||0)+1}
let pivotEntries=[...piv.values()].reduce((s,r)=>s+r.size,0),eliminationOps=schedule.reduce((s,r)=>s+r.ops.length,0);
console.log(JSON.stringify({vertices:N,edges:edges.length,rows:rows.length,cols:cols.length,unitPivots:piv.size,nonunit,max,root,a,b,trials,checks,reconstructedCoordinates:trials*cols.length,pivotEntries,eliminationOps,writeReadIncidences:hist},null,2));