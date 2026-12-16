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

const orbit=Array(N);vc.forEach((c,i)=>c.forEach(v=>orbit[v]=i));
const arcs=ec.map(c=>{let [i,j]=edges[c[0]];return {a:orbit[i],b:orbit[j],s:(n[j]-n[i]+30)%30}});
const L=30,zero=()=>Array(L).fill(0n),plus=(a,b)=>a.map((x,i)=>x+b[i]),minus=(a,b)=>a.map((x,i)=>x-b[i]),shift=(a,k)=>a.map((_,i)=>a[(i+k+L*10)%L]),unit=()=>Array(L).fill(1n),scale=(a,k)=>a.map(x=>x*k),same=(a,b)=>a.every((x,i)=>x===b[i]),sum=a=>a.reduce((x,y)=>x+y,0n);
const treeArcs=[2,4,12],pivot=1,anchor=25,step=7;
const offsets=[0,arcs[12].s-arcs[4].s,-arcs[4].s,-arcs[2].s];
const free=arcs.map((_,i)=>i).filter(i=>!treeArcs.includes(i)&&i!==pivot);
const regular=free.filter(i=>i!==anchor);
check(regular.length===43&&arcs[pivot].a===0&&arcs[pivot].b===0&&arcs[pivot].s===7,"chart");
function treeGauge(x){let H=Array.from({length:4},zero);H[3]=shift(x[2],-arcs[2].s);H[2]=shift(x[4],-arcs[4].s);H[1]=minus(shift(H[2],arcs[12].s),x[12]);return x.map((v,k)=>minus(v,minus(shift(H[arcs[k].b],arcs[k].s),H[arcs[k].a])))}
function sumShift(a,k,s=1){let out=zero();for(let j=0;j<k;j++)out=plus(out,shift(a,j*s));return out}
const rel=arcs.map(a=>13*((a.s+offsets[a.b]-offsets[a.a]+300)%30)%30);
function first(x){let t=treeGauge(x).map((v,i)=>shift(v,-offsets[arcs[i].a]));for(let i of free)t[i]=minus(t[i],sumShift(t[pivot],rel[i],step));return t}
const constants=first(Array.from({length:48},unit)).map(v=>v[0]);check(constants[anchor]===1n&&constants[pivot]===1n,"constant unit");
function compress(x){let t=first(x),z=t[anchor];return {p:sum(minus(t[pivot],z)),a:minus(z,scale(unit(),z[29])).slice(0,29),r:regular.map(i=>minus(t[i],scale(z,constants[i])))}}
function expand(y){let t=Array.from({length:48},zero);let z=[...y.a,0n];t[anchor]=z;t[pivot]=plus([y.p,...Array(29).fill(0n)],z);regular.forEach((i,k)=>t[i]=plus(y.r[k],scale(z,constants[i])));for(let i of free)t[i]=plus(t[i],sumShift(t[pivot],rel[i],step));return t.map((v,i)=>shift(v,offsets[arcs[i].a]))}
function flat(y){return [y.p,...y.a,...y.r.flat()]}
function shiftY(y,k){let a=shift([...y.a,0n],k);return {p:y.p,a:minus(a,scale(unit(),a[29])).slice(0,29),r:y.r.map(v=>shift(v,k))}}
function gradient(H){return arcs.map(a=>minus(shift(H[a.b],a.s),H[a.a]))}
function field(x){let z=Array(1440);ec.forEach((c,k)=>{let u=edges[c[0]][0];c.forEach((e,j)=>z[e]=x[k][(n[u]+j)%30])});return z}
function read(x,r){return [...r].reduce((s,[i,v])=>s+BigInt(v)*x[i],0n)}
let seed=0x600ce11;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return BigInt(seed)}
let cases=0,reads=0,phaseChecks=0,modChecks=0,gaugeChecks=0;
for(let bits of [1,8,32,128,512])for(let j=0;j<2;j++){let R=()=>{let x=0n;for(let k=0;k<bits;k+=32)x=(x<<32n)|rand();return (x&((1n<<BigInt(bits))-1n))*(rand()&1n?1n:-1n)};
let x=Array.from({length:48},()=>Array.from({length:30},R)),y=compress(x),z=expand(y),xx=field(x),zz=field(z);check(same(flat(compress(z)),flat(y)),"roundtrip");for(let row of rows){check(read(xx,row)===read(zz,row),"reads");reads++}
let h=gradient(Array.from({length:4},()=>Array.from({length:30},R))),c=R();check(same(flat(compress(x.map((a,i)=>plus(plus(a,h[i]),scale(unit(),c))))),flat(y)),"gauge");gaugeChecks++;
for(let k=0;k<30;k++){check(same(flat(compress(x.map(a=>shift(a,k)))),flat(shiftY(y,k))),"phase");phaseChecks++}
for(let m of [2n,3n,5n,7n,30n,256n]){let mod=a=>(a%m+m)%m;check(same(flat(compress(x.map(a=>a.map(mod)))).map(mod),flat(y).map(mod)),"mod");modChecks++}cases++}
console.log(JSON.stringify({cases,reads,phaseChecks,modChecks,gaugeChecks,regular:regular.length,coordinates:flat(compress(Array.from({length:48},zero))).length,anchor,pivot,treeArcs,constants:constants.map(String)},null,2));
