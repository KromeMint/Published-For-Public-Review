const check=(x,m)=>{if(!x)throw Error(m)},Z=[0,0],I=[1,0],P=[0,1],M=[-1,1],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],neg=a=>a.map(x=>-x),eq=(a,b)=>a.every((x,i)=>x===b[i]),key=JSON.stringify,perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(y=>[x,...y])):[[]];
const vs=new Map(),put=q=>vs.set(key(q),q);
for(let i=0;i<4;i++)for(let s of [-2,2])put(Array.from({length:4},(_,j)=>i===j?[s,0]:Z));
for(let n=0;n<16;n++)put(Array.from({length:4},(_,i)=>[n>>i&1?1:-1,0]));
for(let p of perms([0,1,2,3])){if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2)continue;for(let n=0;n<8;n++){let a=[Z,...[I,P,M].map((x,i)=>n>>i&1?x:neg(x))];put(p.map(i=>a[i]))}}
const V=[...vs.values()],N=V.length,adj=V.map(q=>V.map((r,j)=>eq(q.reduce((s,x,k)=>add(s,mul(x,r[k])),Z),[0,2])?j:-1).filter(j=>j>=0));check(N===120&&adj.every(a=>a.length===12),"geometry");
const div=(x,d)=>{check(x.every(a=>a%d===0),"quaternion divide");return x.map(a=>a/d)},dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),Z);
function qm(a,b){let [w,x,y,z]=a,[t,u,v,s]=b;return [dot([w,neg(x),neg(y),neg(z)],b),dot([w,x,y,neg(z)],[u,t,s,v]),dot([w,neg(x),y,z],[v,s,t,u]),dot([w,x,neg(y),z],[s,v,u,t])].map(x=>div(x,2))}

const lookup=new Map(V.map((q,i)=>[key(q),i])),one=lookup.get(key([[2,0],Z,Z,Z]));
const product=(i,j)=>{let k=lookup.get(key(qm(V[i],V[j])));check(k!==undefined,"closure");return k};
const inverse=i=>lookup.get(key(V[i].map((x,k)=>k?neg(x):x)));

const edges=[], ei=new Map();
for(let a=0;a<N;a++) for(let b of adj[a]) {ei.set(a+","+b,edges.length);edges.push([a,b])}
let rows=[], ri=new Map(), touches=edges.map(()=>[]);
for(let a=0;a<N;a++)for(let b=0;b<N;b++){
 if(a===b||adj[a].includes(b))continue;
 let mids=adj[a].filter(m=>adj[m].includes(b));
 if(mids.length!==3)continue;
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
   let m=mids[i],n=mids[j],p=[ei.get(a+","+m),ei.get(m+","+b),ei.get(a+","+n),ei.get(n+","+b)];
   let k=rows.length;rows.push({a,b,m,n,p});ri.set([a,b,m,n].join(","),k);p.forEach((e,j)=>touches[e].push([k,j]));
 }
}
function rowPush(r,P){let m=P[r.m],n=P[r.n];return [ri.get([P[r.a],P[r.b],Math.min(m,n),Math.max(m,n)].join(",")),m<n?1:-1]}
const L=V.map((_,g)=>V.map((q,i)=>product(g,i))), R=V.map((_,g)=>V.map((q,i)=>product(i,g)));
const orbits=[], unseen=new Set(rows.map((_,i)=>i));
while(unseen.size){let k=unseen.values().next().value,r=rows[k],o=new Set();
 for(let l of L)for(let rr of R){let m=l[rr[r.m]],n=l[rr[r.n]],j=ri.get([l[rr[r.a]],l[rr[r.b]],Math.min(m,n),Math.max(m,n)].join(","));check(j!==undefined,"orbit");o.add(j)}
 o.forEach(j=>unseen.delete(j));orbits.push([...o]);
}
check(edges.length===1440&&rows.length===7200&&touches.every(a=>a.length===20)&&orbits.length===1,"atlas census");
const contactSets=touches.map((ts,e)=>ts.map(([k,j])=>[k,j,rows[k].p.filter(x=>x!==e)]));
function findDisjoint(ts,n,used=new Set(),chosen=[],i=0){if(chosen.length===n)return chosen;for(let k=i;k<=ts.length-(n-chosen.length);k++){let t=ts[k];if(t[2].some(e=>used.has(e)))continue;let next=new Set([...used,...t[2]]),ans=findDisjoint(ts,n,next,[...chosen,t],k+1);if(ans)return ans}return null}


const baseRows=rows.map((r,k)=>r.a===one?k:-1).filter(k=>k>=0), bi=new Map(baseRows.map((k,i)=>[k,i]));
const template=rows.map(r=>{let inv=inverse(r.a),[j]=rowPush(r,L[inv]);return bi.get(j)});
check(template.every(x=>x!==undefined),"template");
const rootEdges=edges.map(([a,b],i)=>a===one?i:-1).filter(x=>x>=0);
const rh=[I,[0,-1],Z,[1,-1]],h=lookup.get(key(rh)),lg=[[0,-1],[-1,0],[1,-1],Z];
const conjH=V.map((_,u)=>product(product(inverse(h),u),h));
const orbitH=baseRows.map(k=>bi.get(rowPush(rows[k],conjH)[0]));
const counts=rootEdges.map(e=>baseRows.map((k,j)=>touches[e].filter(([k])=>template[k]===j).length));
const conflicts=[];
for(let e of rootEdges){let ts=contactSets[e];for(let i=0;i<ts.length;i++)for(let j=i+1;j<ts.length;j++)if(ts[i][2].some(x=>ts[j][2].includes(x)))conflicts.push([template[ts[i][0]],template[ts[j][0]]])}

// Twelve left-translation templates found by a finite constraint search:
const tierTemplates=[[1,6,16,21,40,43],[1,6,12,17,23,26,39,43,53],[0,7,11,13,17,23,25,34,39,44,51,56]];
const tierResults=tierTemplates.map((arr,i)=>{
 const n=i+2,S=new Set(arr);
 check(arr.every(j=>S.has(orbitH[j])),"H6 chart closure");
 check(counts.every(v=>arr.reduce((s,j)=>s+v[j],0)===n),"uniform degree");
 check(conflicts.every(([a,b])=>!(S.has(a)&&S.has(b))),"disjoint root witnesses");
 const retained=rows.map((_,k)=>k).filter(k=>S.has(template[k])),C=new Set(retained);
 for(let e=0;e<edges.length;e++){
  const ts=touches[e].filter(([k])=>C.has(k));check(ts.length===n,"tier degree");
  check(new Set(ts.flatMap(([k])=>rows[k].p.filter(x=>x!==e))).size===3*n,"tier disjoint");
 }
 return {contacts:n,templates:arr,comparativeSymbols:retained.length,readFootprint:1+4*n,minDistance:n+1,correctable:Math.floor(n/2)};
});
const selectedTemplates=new Set(tierTemplates[2]);
const retained=rows.map((_,k)=>k).filter(k=>selectedTemplates.has(template[k]));
const ci=new Map(retained.map((k,i)=>[k,i]));
const contacts=touches.map((ts,e)=>ts.filter(([k])=>ci.has(k)).map(([k,j])=>[ci.get(k),j]));
const signs=[1,1,-1,-1];
check(retained.length===1440,"retained check count");
for(let e=0;e<edges.length;e++){
 check(contacts[e].length===4,"four contacts");
 const others=contacts[e].flatMap(([k,j])=>rows[retained[k]].p.filter(x=>x!==e));
 check(others.length===12&&new Set(others).size===12,"pairwise disjoint witnesses");
 check(findDisjoint(contactSets[e],10),"ten full atlas witnesses");
 // The two other routes for each fixed endpoint share the same companion edge;
 // group by companion, which limits disjoint witnesses to ten.
 const companions=touches[e].map(([k,j])=>rows[k].p[j^1]);
 check(new Set(companions).size===10&&companions.every(x=>companions.filter(y=>y===x).length===2),"ten witness upper bound");
}
// Covariance of the selected chart under all left translations and the particular right H6.
let leftChecks=0;
for(let p of L)for(let k of retained){check(ci.has(rowPush(rows[k],p)[0]),"left covariance");leftChecks++}
const T=V.map(q=>lookup.get(key(qm(qm(lg,q),rh))));
const ep=edges.map(([a,b])=>ei.get(T[a]+","+T[b]));
const cp=retained.map(k=>{let [j,s]=rowPush(rows[k],T);check(ci.has(j),"clock chart closure");return [ci.get(j),s]});
check(new Set(ep).size===1440&&new Set(cp.map(x=>x[0])).size===1440,"clock permutations");
function periods(p){let seen=new Set(),out={};for(let i=0;i<p.length;i++)if(!seen.has(i)){let j=i,n=0;do{seen.add(j);j=p[j];n++}while(j!==i);out[n]=(out[n]||0)+1;}return out}
const rootPeriods=periods(T),edgePeriods=periods(ep),checkPeriods=periods(cp.map(x=>x[0]));
// Exact golden coefficient pairs, no residue reduction or imported alphabet.
const gadd=(x,y)=>[x[0]+y[0],x[1]+y[1]], gneg=x=>[-x[0],-x[1]], gscale=(x,s)=>s===1?x:gneg(x), geq=(x,y)=>x[0]===y[0]&&x[1]===y[1], gz=[0n,0n];
const val=(state,k)=>rows[retained[k]].p.reduce((s,e,j)=>gadd(s,gscale(state[e],signs[j])),gz);
const encode=state=>[...state,...retained.map((_,k)=>val(state,k))];
const NE=edges.length;
function read(w,e){
 let votes=[w[e]];
 for(let [k,j] of contacts[e]){
  let r=rows[retained[k]], v=w[NE+k];
  for(let z=0;z<4;z++)if(z!==j)v=gadd(v,gscale(w[r.p[z]],-signs[z]));
  votes.push(gscale(v,signs[j]));
 }
 return votes.find(a=>votes.filter(b=>geq(a,b)).length>=3)||null;
}
function readFootprint(e){return [e,...contacts[e].flatMap(([k,j])=>[NE+k,...rows[retained[k]].p.filter(x=>x!==e)])]}
function repairOnAccess(w,e,delta=gz){
 // Establish every observed value against the SAME pre-transaction state.
 let participants=[e,...contacts[e].flatMap(([k])=>rows[retained[k]].p.filter(x=>x!==e))], recovered=new Map(participants.map(i=>[i,read(w,i)]));
 check([...recovered.values()].every(x=>x!==null),"access decoding");
 let value=gadd(recovered.get(e),delta);recovered.set(e,value);
 // Repair the requested registration and its four comparative words; leave other registrations unchanged.
 let edits=contacts[e].map(([k])=>[NE+k,rows[retained[k]].p.reduce((s,i,j)=>gadd(s,gscale(recovered.get(i),signs[j])),gz)]);
 w[e]=value;for(let [k,x] of edits)w[k]=x;return value;
}
let rng=0x3fa182b9;function rnd(){rng^=rng<<13;rng^=rng>>>17;rng^=rng<<5;return rng>>>0}
function randomGolden(){return [BigInt(rnd()%2001)-1000n,BigInt(rnd()%2001)-1000n]}
const nonzero=()=>{let x;do{x=randomGolden()}while(geq(x,gz));return x};
const pristine=encode(edges.map(randomGolden));
let exhaustivePairs=0, fullAtlasDisjoint=0, oneFault=0, maxRepairFootprint=0;
const err=[ [1n,0n],[0n,1n],[1n,-1n],[-7n,19n] ];
// Exhaust every one/two faulty location pair within each requested edge's 17-symbol footprint.
// The proof is independent of nonzero error magnitude; representative exact pairs here.
for(let e=0;e<NE;e++){
 let f=readFootprint(e);check(new Set(f).size===17,"17 independent symbols");fullAtlasDisjoint++;
 let union=new Set([e,...contacts[e].flatMap(([k])=>rows[retained[k]].p).flatMap(readFootprint)]);
 maxRepairFootprint=Math.max(maxRepairFootprint,union.size);
 for(let i=0;i<f.length;i++){
  let a=f[i],x=pristine[a];pristine[a]=gadd(x,err[i%4]);check(geq(read(pristine,e),pristineValue(e,a,x)),"single contact");oneFault++;
  for(let j=i+1;j<f.length;j++){
   let b=f[j],y=pristine[b];pristine[b]=gadd(y,err[j%4]);
   let expected=e===a?x:e===b?y:pristine[e];
   check(geq(read(pristine,e),expected),"double contact");exhaustivePairs++;
   pristine[b]=y;
  }pristine[a]=x;
 }
}
function pristineValue(e,a,x){return e===a?x:pristine[e]}
let w=pristine.slice(),ref=w.slice(0,NE),ticks=0,writes=0,observed=0,liveFaultPairs=0,liveRepairs=0,unrelatedFaults=0;
for(let t=1;t<=180;t++){
 let n=Array(2*NE),r=Array(NE);
 for(let e=0;e<NE;e++){n[ep[e]]=w[e];r[ep[e]]=ref[e]}
 for(let k=0;k<NE;k++){let [j,s]=cp[k];n[NE+j]=gscale(w[NE+k],s)}
 w=n;ref=r;
 // Persistent legal writes; local access healing/commit uses no original-state oracle.
 for(let z=0;z<12;z++){let e=rnd()%NE,d=nonzero();ref[e]=gadd(ref[e],d);check(geq(repairOnAccess(w,e,d),ref[e]),"legal write");writes++}
 // Inject faults in a *copy* of the live state; keep the next tick's clean control independent.
 // Every request uses the local decoder; neither fault positions nor ref is supplied to it.
 for(let z=0;z<8;z++){
  let e=rnd()%NE,f=readFootprint(e),x=w.slice(),a,b;
  if(z%2){a=f[rnd()%f.length];do{b=f[rnd()%f.length]}while(a===b)}
  else {a=rnd()%(2*NE);do{b=rnd()%(2*NE)}while(a===b);unrelatedFaults+=+(!f.includes(a)&&!f.includes(b))}
  x[a]=gadd(x[a],nonzero());x[b]=gadd(x[b],nonzero());
  check(geq(read(x,e),ref[e]),"live fault read");liveFaultPairs++;
  let d=nonzero();check(geq(repairOnAccess(x,e,d),gadd(ref[e],d)),"live repair and write");liveRepairs++;
  // Independent test oracle for just committed target and four comparative words.
  let old=ref[e];ref[e]=gadd(old,d);for(let [k] of contacts[e])check(geq(x[NE+k],val(ref,k)),"comparative repaired");ref[e]=old;
 }
 // Control audit only; not an operational patrol.
 for(let e=0;e<NE;e++){check(geq(w[e],ref[e])&&geq(w[NE+e],val(ref,e)),"control transport/write audit");observed++}
 ticks++;
}
// A separate real persistent-fault experiment (not fault overlays): carry two
// faults through a full 30-tick return before their owning contacts are demanded.
let resident=encode(ref),residentRef=ref.slice(),coldTicks=0,coldDemandReads=0,coldWrites=0,coldRepairs=0;
for(let trial=0;trial<12;trial++){
 let badEdge=rnd()%NE,badCheck=rnd()%NE;
 resident[badEdge]=gadd(resident[badEdge],nonzero());
 resident[NE+badCheck]=gadd(resident[NE+badCheck],nonzero());
 for(let t=0;t<30;t++){
  let next=Array(2*NE),nextRef=Array(NE);
  for(let e=0;e<NE;e++){next[ep[e]]=resident[e];nextRef[ep[e]]=residentRef[e]}
  for(let k=0;k<NE;k++){let [j,s]=cp[k];next[NE+j]=gscale(resident[NE+k],s)}
  resident=next;residentRef=nextRef;badEdge=ep[badEdge];badCheck=cp[badCheck][0];
  // Normal demand reads, not targeted by the injector.
  for(let z=0;z<12;z++){let e=rnd()%NE;check(geq(read(resident,e),residentRef[e]),"persistent fault read");coldDemandReads++}
  // Deliberately leave the two damaged words untouched for this cold-retention test.
  for(let z=0;z<2;z++){
   let e;do{e=rnd()%NE}while(e===badEdge||contacts[e].some(([k])=>k===badCheck));
   let d=nonzero();residentRef[e]=gadd(residentRef[e],d);check(geq(repairOnAccess(resident,e,d),residentRef[e]),"cold fault unrelated write");coldWrites++;
  }
  check(!geq(resident[badEdge],residentRef[badEdge])&&!geq(resident[NE+badCheck],val(residentRef,badCheck)),"faults persisted");
  coldTicks++;
 }
 // Requests to the affected contacts after the full return, no fault locations passed to decoder.
 check(geq(repairOnAccess(resident,badEdge),residentRef[badEdge]),"cold edge repair");
 let e=rows[retained[badCheck]].p[0];check(geq(repairOnAccess(resident,e),residentRef[e]),"cold comparison repair");coldRepairs+=2;
 check(resident.every((v,i)=>geq(v,i<NE?residentRef[i]:val(residentRef,i-NE))),"persistent fault full post-test audit");
}
// Negative control: if all reference comparisons are recomputed from the corrupted edge values,
// a corrupt registration becomes a perfectly consistent alternative legal state.
let altered=ref.slice(),old=altered[0];altered[0]=gadd(old,[1n,0n]);
check(geq(read(encode(altered),0),altered[0])&&!geq(old,altered[0]),"independence negative control");
// Distance exactly five: any nonzero edge change alters that edge and its four contrasts;
// for <=4 symbols of difference, disjoint votes would contradict unique decoding of <=2 errors each.
console.log(JSON.stringify({vertices:N,directedEdges:NE,comparisonsInAtlas:rows.length,contactsPerEdge:20,fullAtlasDisjointVotesPerEdge:10,atlasDisjointVerified:fullAtlasDisjoint,tiers:tierResults,selectedTemplates:[...selectedTemplates],retainedComparativeSymbols:retained.length,independentPayloadSymbols:NE,contactsRetainedPerEdge:4,readFootprint:17,maxRepairFootprint,leftChecks,rootPeriods,edgePeriods,checkPeriods,oneFault,exhaustivePairs,ticks,writes,observed,liveFaultPairs,liveRepairs,unrelatedFaults,coldTicks,coldDemandReads,coldWrites,coldRepairs,minDistance:5,negativeControls:1,scope:"Exact Z[phi] ordered pairs; independent comparative retention required; software fault domains, selected clock chart; fault trials on copies plus separately persistent 30-tick faults; audit not operational sweep."},null,2));
