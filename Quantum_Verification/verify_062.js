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

const div=(x,d)=>{check(x.every(a=>a%d===0),"quaternion divide");return x.map(a=>a/d)},dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),Z);
function qm(a,b){let [w,x,y,z]=a,[t,u,v,s]=b;return [dot([w,neg(x),neg(y),neg(z)],b),dot([w,x,y,neg(z)],[u,t,s,v]),dot([w,neg(x),y,z],[v,s,t,u]),dot([w,x,neg(y),z],[s,v,u,t])].map(x=>div(x,2))}
const g=[neg(P),Z,I,M],h=[I,I,I,I],lookup=new Map(V.map((q,i)=>[key(q),i])),T=V.map(q=>lookup.get(key(qm(qm(g,q),h))));check(new Set(T).size===120&&!T.includes(undefined),"T");
const TE=edges.map(([i,j])=>E(T[i],T[j]));check(new Set(TE).size===1440&&!TE.includes(undefined),"edge T");
function cycles(p){let seen=new Set(),out=[];for(let i=0;i<p.length;i++)if(!seen.has(i)){let a=[],j=i;do{check(!seen.has(j),"cycle");seen.add(j);a.push(j);j=p[j]}while(j!==i);out.push(a)}return out}
const vc=cycles(T),ec=cycles(TE);check(vc.length===4&&ec.length===48&&[...vc,...ec].every(c=>c.length===30),"orbit census");
const n=Array(N);for(let c of vc)c.forEach((v,i)=>n[v]=i);
const grad=h=>edges.map(([i,j])=>h[j]-h[i]),pull=(x,p)=>p.map(j=>x[j]),sub=(a,b)=>a.map((x,i)=>x-b[i]),scale=(a,k)=>a.map(x=>x*k),same=(a,b)=>a.every((x,i)=>x===b[i]);
const rho=edges.map(([i,j])=>(n[j]-n[i]+30)%30),w=edges.map(([i,j],k)=>(rho[k]-n[j]+n[i])/30),delta=n.map(x=>x===29?1:0);
check(same(sub(pull(w,TE),w),grad(delta)),"winding");check(same(pull(rho,TE),rho)&&same(sub(rho,scale(w,30)),grad(n)),"30 lift");
const read=(x,r)=>[...r].reduce((s,[i,v])=>s+v*x[i],0);const wr=rows.map(r=>read(w,r));check(wr.some(x=>x!==0),"nonzero winding");
let moved=w,reads=0;for(let t=0;t<30;t++){for(let i=0;i<rows.length;i++){check(read(moved,rows[i])===wr[i],"winding read");reads++}moved=pull(moved,TE)}check(same(moved,w),"clock closure");
let gaugeChecks=0,writeChecks=0,coordChecks=0,seed=12345;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%2001-1000};
function normalize(x,perm){let s=Array(N).fill(0),d=Array(N).fill(0);for(let j of order.slice(1)){let i=parent[j];s[j]=s[i]+x[perm[E(i,j)]];d[j]=d[i]+1}let c=s[b]+x[perm[e3]]-s[a]-x[perm[e2]],h=s.map((v,i)=>v-d[i]*c);return edges.map(([i,j],k)=>x[perm[k]]-c-h[j]+h[i])}
let baseX=edges.map(rand),y=normalize(baseX,edges.map((_,i)=>i)),p=edges.map((_,i)=>i),x=baseX.slice();for(let t=0;t<30;t++){let yy=normalize(x,p);
check(same(yy,y),"moving gauge");coordChecks+=1320;
let q=cols[(t*43)%cols.length],inc=t-15,expected=y.slice();expected[q]+=inc;if(q===e2)expected[e3]+=inc;
let z=x.slice();z[p[q]]+=inc;if(q===e2)z[p[e3]]+=inc;check(same(normalize(z,p),expected),"moving write");writeChecks++;
for(let k of tree)check(yy[k]===0,"gauge"),gaugeChecks++;
let next=Array(x.length);for(let i=0;i<x.length;i++)next[TE[i]]=x[i];x=next;p=p.map(i=>TE[i])}check(same(x,baseX),"roundtrip");
console.log(JSON.stringify({vertexOrbits:vc.length,edgeOrbits:ec.length,windingNonzero:wr.filter(x=>x!==0).length,windingReads:reads,coordChecks,writeChecks,gaugeChecks,windingSupport:w.filter(x=>x!==0).length,phaseRoots:vc.map(c=>c[0])},null,2));
