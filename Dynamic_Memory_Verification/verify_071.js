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

const div=(x,d)=>{check(x.every(a=>a%d===0),"quaternion divide");return x.map(a=>a/d)},dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),Z);
function qm(a,b){let [w,x,y,z]=a,[t,u,v,s]=b;return [dot([w,neg(x),neg(y),neg(z)],b),dot([w,x,y,neg(z)],[u,t,s,v]),dot([w,neg(x),y,z],[v,s,t,u]),dot([w,x,neg(y),z],[s,v,u,t])].map(x=>div(x,2))}
const g=[neg(P),Z,I,M],h=[I,I,I,I],lookup=new Map(V.map((q,i)=>[key(q),i])),T=V.map(q=>lookup.get(key(qm(qm(g,q),h))));check(new Set(T).size===120&&!T.includes(undefined),"T");
const TE=edges.map(([i,j])=>E(T[i],T[j]));check(new Set(TE).size===1440&&!TE.includes(undefined),"edge T");
function cycles(p){let seen=new Set(),out=[];for(let i=0;i<p.length;i++)if(!seen.has(i)){let a=[],j=i;do{check(!seen.has(j),"cycle");seen.add(j);a.push(j);j=p[j]}while(j!==i);out.push(a)}return out}
const vc=cycles(T),ec=cycles(TE);check(vc.length===4&&ec.length===48&&[...vc,...ec].every(c=>c.length===30),"orbit census");
const n=Array(N);for(let c of vc)c.forEach((v,i)=>n[v]=i);


"use strict";
function nativePhase(ode){
 const g=ode(),{Z,O,PHI,INV,I,add,sub,mul,sg,le,assert}=g;
 const neg=x=>sub(Z,x),sum=x=>x.reduce(add,Z),eq=(a,b)=>sg(sub(a,b))===0,dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),norm2=x=>dot(x,x);
 const ROWS=[[[0,0,1],[1,1,-1],[2,2,-1],[3,3,-1]],[[0,1,1],[1,0,1],[2,3,1],[3,2,-1]],[[0,2,1],[1,3,-1],[2,0,1],[3,1,1]],[[0,3,1],[1,2,1],[2,1,-1],[3,0,1]]];
 const ham=(a,b)=>ROWS.map(row=>sum(row.map(([i,j,s])=>s===1?mul(a[i],b[j]):neg(mul(a[i],b[j])))));
 const conj=q=>q.map((v,i)=>i?neg(v):v),same=(a,b)=>a.every((x,i)=>eq(x,b[i]));
 const dp=(a,b)=>ham(a,b).map(v=>{assert(v[0]%2n===0n&&v[1]%2n===0n,'doubled parity');return [v[0]/2n,v[1]/2n]});
 const a=[Z,Z,O,INV],b=[Z,O,O,O],g5=[neg(PHI),Z,O,INV],g6=[O,O,O,O],id=[I(2),Z,Z,Z];
 const anchor=k=>Array.from({length:4},(_,i)=>i===k?I(-2):Z);
 const chi=q=>dot(q,ham(ham(a,q),b));
 function family(q){const c=chi(q);
  if(eq(c,mul(I(-4),PHI)))return 0;if(eq(c,mul(I(4),PHI)))return 1;
  if(eq(c,add(I(-8),mul(I(4),PHI))))return 2;if(eq(c,sub(I(8),mul(I(4),PHI))))return 3;
  throw Error('not a native clock invariant');
 }
 function pwr(q,n){let r=id;while(n){if(n&1)r=dp(r,q);n>>=1;if(n)q=dp(q,q)}return r}
 function phase(r,n){n=Number((BigInt(n)%30n+30n)%30n);return dp(dp(pwr(g5,n%5),r),pwr(g6,n%6))}
 function obs(q){return [ham(ham(q,b),conj(q)),ham(ham(conj(q),a),q)]}
 function compare(axis,u,v){let A=norm2(axis),B=sub(mul(A,norm2(u)),mul(dot(axis,u),dot(axis,u))),C=sub(mul(A,dot(u,v)),mul(dot(axis,u),dot(axis,v))),s=sg(dot(axis,ham(u,v)));
  assert(sg(B)>0,'degenerate phase observation');return {B,C,s}}
 function five({B,C,s}){if(eq(C,B)&&s===0)return 0;
  if(eq(mul(I(2),C),mul(INV,B))&&s!==0)return s<0?1:4;
  if(eq(mul(I(2),C),mul(neg(PHI),B))&&s!==0)return s<0?2:3;
  throw Error('not a fivefold phase')}
 function three({B,C,s}){if(eq(C,B)&&s===0)return 0;if(eq(mul(I(2),C),neg(B))&&s!==0)return s<0?1:2;throw Error('not a threefold phase')}
 function relative(r,q){
  assert(family(r)===family(q),'different clocks');let [u,v]=obs(r),[U,V]=obs(q);
  let f=five(compare(a,u,U)),t=three(compare(b,v,V)),n=(6*f+10*t)%15,p=phase(r,n),s=dot(p,q);
  assert(eq(s,I(4))||eq(s,I(-4)),'not an antipodal lift');
  let tick=n+(sg(s)<0?15:0);return {f,t,tick};
 }
 function decode(q){let clock=family(q),r=anchor(clock);return {clock,...relative(r,q)}}
 function vertices(){let V=[],perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(v=>[x,...v]));
  for(let i=0;i<4;i++)for(let s of [-2,2])V.push(Array.from({length:4},(_,j)=>i===j?I(s):Z));
  for(let m=0;m<16;m++)V.push(Array.from({length:4},(_,j)=>I(m>>j&1?1:-1)));
  for(let p of perm([0,1,2,3])){let k=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(p[i]>p[j])k++;if(k%2)continue;for(let m=0;m<8;m++){let a=[Z,O,PHI,INV].map((v,i)=>i&&!(m>>(i-1)&1)?neg(v):v);V.push(p.map(i=>a[i]))}}
  assert(V.length===120,'vertex census');return V}
 return {...g,neg,eq,dot,norm2,ham,conj,same,dp,anchor,chi,family,phase,relative,decode,vertices,obs,compare,a,b,g5,g6};
}


function ring(){const Z=[0n,0n],O=[1n,0n],PHI=[0n,1n],INV=[-1n,1n],I=n=>[BigInt(n),0n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]];
 function sg([a,b]){let x=2n*a+b,y=b;if(!y)return x>0n?1:x<0n?-1:0;if(!x)return y>0n?1:-1;if((x>0n)===(y>0n))return x>0n?1:-1;let d=x*x-5n*y*y;return d>0n?(x>0n?1:-1):(y>0n?1:-1)}
 return {Z,O,PHI,INV,I,add,sub,mul,sg,le:(a,b)=>sg(sub(a,b))<=0,assert:check}}
const phase=nativePhase(ring),qbig=q=>q.map(x=>x.map(BigInt)),anchorPose=qbig(V[root]);
const pe=[edges.map((_,i)=>i)];for(let k=1;k<30;k++)pe.push(pe[k-1].map(i=>TE[i]));
const inc=new Map(cols.map(i=>[i,[]]));for(let k=0;k<schedule.length;k++)for(let [i,v] of rs[schedule[k].index])inc.get(i).push([k,v]);
let seed=20261216;function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
const results=[];let geometryChecks=0;
for(let c of vc)for(let i=0;i<30;i++)for(let j=0;j<30;j++){check(phase.relative(qbig(V[c[i]]),qbig(V[c[j]])).tick===(j-i+30)%30,"native phase");geometryChecks++}
for(let mod of [2n,3n,5n,30n,1n<<64n]){
 const red=x=>(x%mod+mod)%mod,rv=()=>red((BigInt(rand())<<32n)|BigInt(rand()));
 let epochs=0,phaseChecks=0,samples=0,corrections=0,writeRequests=0,edgeUpdates=0,cancelledBatches=0,fullChecks=0,diamondChecks=0,negative=0,zeroGaugeChecks=0,maxFanout=0;
 for(let trial=0;trial<4;trial++){
 let raw=edges.map(()=>rv()),y=normalize(raw).map(red),live=y.slice(),witness=root,t=0,acq=Array(1320).fill(null),stale=Array(1320).fill(null);
 const seq=Array.from({length:1320},(_,i)=>i);for(let k=seq.length-1;k>0;k--){let j=rand()%(k+1);[seq[k],seq[j]]=[seq[j],seq[k]]}
 for(let block=0;block<30;block++){
  witness=T[witness];t=(t+1)%30;let moved=Array(1440);for(let i=0;i<1440;i++)moved[TE[i]]=live[i];live=moved;
  const k=phase.relative(anchorPose,qbig(V[witness])).tick;check(k===t,"selector");phaseChecks++;
  for(let z=0;z<44;z++){let j=seq[44*block+z],r=rows[schedule[j].index],v=red([...r].reduce((s,[i,c])=>s+BigInt(c)*live[pe[t][i]],0n));check(v===red(read(y,r)),"moving read");acq[j]=v;stale[j]=v;samples++}
  // Additive batch, including exact cancellation and overlapping targets. Atomicity not modeled.
  let batch=new Map(),put=(i,d)=>batch.set(i,red((batch.get(i)||0n)+d));
  let j=cols[rand()%cols.length],d=rv();put(j,d);put(j,-d);writeRequests+=2;
  for(let u=0;u<4;u++){let i=u===0?e2:cols[rand()%cols.length];put(i,rv());writeRequests++}
  let nn=0;for(let [i,d] of batch)if(d){nn++;y[i]=red(y[i]+d);live[pe[k][i]]=red(live[pe[k][i]]+d);edgeUpdates++;if(i===e2){y[e3]=red(y[e3]+d);live[pe[k][e3]]=red(live[pe[k][e3]]+d);edgeUpdates++}
   maxFanout=Math.max(maxFanout,inc.get(i).length);for(let [j,c] of inc.get(i))if(acq[j]!==null){acq[j]=red(acq[j]+BigInt(c)*d);corrections++}}
  if(nn<batch.size)cancelledBatches++;
  // Invisible gradient/common increment on independent reference field only, normalized state unchanged.
  if(block%5===0){let h=Array.from({length:120},rv),c=rv();for(let i=0;i<1440;i++){let [u,v]=edges[i];live[i]=red(live[i]+h[v]-h[u]+c)}
   let pulled=pe[k].map(i=>live[i]);check(normalize(pulled).map(red).every((x,i)=>x===y[i]),"gauge alias");zeroGaugeChecks++}
 }
 const recovered=decode(acq).map(red),old=decode(stale).map(red);check(recovered.every((x,i)=>x===y[i]),"corrected decode");if(old.some((x,i)=>x!==y[i]))negative++;
 const finalGauge=normalize(live).map(red);for(let i=0;i<1440;i++){check(recovered[i]===finalGauge[i],"final gauge");fullChecks++}
 for(let r of rows){check(red(read(recovered,r))===red(read(live,r)),"final diamond");diamondChecks++}epochs++;
 }
 results.push({modulus:String(mod),epochs,phaseChecks,samples,corrections,writeRequests,edgeUpdates,cancelledBatches,fullChecks,diamondChecks,negative,zeroGaugeChecks,maxFanout})
}
console.log(JSON.stringify({geometryChecks,results},null,2));
