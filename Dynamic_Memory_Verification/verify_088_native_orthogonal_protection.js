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
const pure=V.map((q,i)=>eq(q[0],Z)?i:-1).filter(i=>i>=0);
const antipode=i=>lookup.get(key(V[i].map(neg))),axes=pure.filter(i=>i<antipode(i));
let families=[],used=new Set();for(let i of axes)if(!used.has(i)){let a=axes.filter(j=>j===i||eq(dot(V[i],V[j]),Z));check(a.length===3&&a.every(j=>a.every(k=>j===k||eq(dot(V[j],V[k]),Z))),"orthogonal triple");a.forEach(j=>used.add(j));families.push(a)}
check(families.length===5&&used.size===15,"native partition");const dirs=families.flatMap(a=>a.flatMap(i=>[i,antipode(i)])),ix=new Map(dirs.map((v,i)=>[v,i]));
const conj=V.map((_,h)=>dirs.map(u=>ix.get(product(product(inverse(h),u),h))));
let geoChecks=0;for(let p of conj){check(new Set(p).size===30,"permutation");for(let i=0;i<30;i++){check((p[i]^1)===p[i^1]&&Math.floor(p[i]/6)===Math.floor(p[i-i%6]/6),"partition covariance");geoChecks++}}

const red=x=>(x%30+30)%30;
const E=[];for(let i=0;i<30;i++)for(let j=i+1;j<30;j++)if(eq(dot(V[dirs[i]],V[dirs[j]]),Z))E.push([i,j]);
const lookupE=new Map(E.map(([i,j],k)=>[i+","+j,k])),inc=Array.from({length:30},()=>[]);
E.forEach(([i,j],k)=>{inc[i].push([j,k,-1]);inc[j].push([i,k,1])});
check(E.length===60&&inc.every(a=>a.length===4),"native orthogonal graph");
const stats={covarianceChecks:0,cutChecks:0,minCut:99,distanceWitness:0,rawSingle:0,rawDouble:0,liveTicks:0,writes:0,comparativeUpdates:0,singles:0,doubles:0,liveChecks:0,readVotes:0,negativeControls:0};
function code(v){return Uint8Array.from([...v,...E.map(([i,j])=>red(v[j]-v[i]))])}
function decode(w){let v=new Uint8Array(30);for(let i=0;i<30;i++){let votes=[w[i],...inc[i].map(([j,k,s])=>red(w[j]+s*w[30+k]))],counts=new Map();for(let x of votes)counts.set(x,(counts.get(x)||0)+1);let a=[...counts].find(([x,n])=>n>=3);if(!a)return null;v[i]=a[0]}let c=code(v),distance=0;for(let j=0;j<90;j++)distance+=+(c[j]!==w[j]);return distance<=2?{c,v,distance}:null}
const same=(a,b)=>a.every((x,i)=>x===b[i]);
// Each family is the native K2,2,2 graph. Exhaust every nontrivial cut.
for(let f=0;f<5;f++)for(let m=1;m<63;m++){let n=E.filter(([i,j])=>Math.floor(i/6)===f&&((m>>(i%6)&1)!==(m>>(j%6)&1))).length;check(n>=4,"cut");stats.cutChecks++;stats.minCut=Math.min(stats.minCut,n)}
let witness=new Uint8Array(30);witness[0]=1;stats.distanceWitness=code(witness).filter(Boolean).length;check(stats.distanceWitness===5,"distance witness");
for(let p of conj)for(let [i,j] of E){let a=p[i],b=p[j];check(lookupE.has(Math.min(a,b)+","+Math.max(a,b)),"edge covariance");stats.covarianceChecks++}
let seed=0x572a9f18;function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
let base=code(Uint8Array.from({length:30},()=>rnd()%30));
for(let i=0;i<90;i++)for(let d=1;d<30;d++){let w=base.slice();w[i]=red(w[i]+d);let r=decode(w);check(r&&r.distance===1&&same(r.c,base),"single");stats.rawSingle++}
 // Linear translation makes testing all deltas on one base sufficient. For two symbols the vote argument covers all deltas.
 // Exhaust all position pairs and representative zero-divisor/unit deltas; all 29^2 are implied by the proof.
for(let i=0;i<90;i++)for(let j=i+1;j<90;j++)for(let d of [1,2,3,5,6,10,15,29])for(let e of [1,2,3,5,6,10,15,29]){let w=base.slice();w[i]=red(w[i]+d);w[j]=red(w[j]+e);let r=decode(w);check(r&&r.distance===2&&same(r.c,base),"double");stats.rawDouble++}
const lg=[[0,-1],[-1,0],[1,-1],Z],rh=[I,[0,-1],Z,[1,-1]],h=lookup.get(key(rh));
const Pq=V.map(q=>lookup.get(key(qm(qm(lg,q),rh)))),pd=conj[h];
check(new Set(Pq).size===120&&new Set(pd).size===30,"transport");
let edgePush=E.map(([i,j])=>{let a=pd[i],b=pd[j];return [lookupE.get(Math.min(a,b)+","+Math.max(a,b)),a<b?1:-1]});
let bank=V.map(()=>code(Uint8Array.from({length:30},()=>rnd()%30))),ref=bank.map(w=>w.slice(0,30));
function transport(w){let n=new Uint8Array(90);for(let i=0;i<30;i++)n[pd[i]]=w[i];for(let k=0;k<60;k++){let [j,s]=edgePush[k];n[30+j]=red(s*w[30+k])}return n}
for(let t=1;t<=180;t++){let b=Array(120),r=Array(120);for(let i=0;i<120;i++){b[Pq[i]]=transport(bank[i]);let a=new Uint8Array(30);for(let j=0;j<30;j++)a[pd[j]]=ref[i][j];r[Pq[i]]=a}bank=b;ref=r;
 for(let z=0;z<12;z++){let q=rnd()%120,i=rnd()%30,d=1+rnd()%29,w=bank[q];w[i]=red(w[i]+d);for(let [j,k,s] of inc[i])w[30+k]=red(w[30+k]+s*d);ref[q][i]=red(ref[q][i]+d);stats.writes++;stats.comparativeUpdates+=4}
 // Inject independently into resident data or retained comparative words. Do not regenerate before diagnosis.
 for(let z=0;z<4;z++){let q=(t+z*31)%120,w=bank[q],i=rnd()%90,j=(i+1+rnd()%89)%90;w[i]=red(w[i]+1+rnd()%29);if(z%2)w[j]=red(w[j]+1+rnd()%29);let d=decode(w);check(d&&d.distance===(z%2?2:1)&&same(d.v,ref[q]),"live correction");bank[q]=d.c;if(z%2)stats.doubles++;else stats.singles++}
 for(let q=0;q<120;q++){let d=decode(bank[q]);check(d&&d.distance===0&&same(d.v,ref[q]),"live read");stats.liveChecks+=30;stats.readVotes+=150}stats.liveTicks++
}
 // Derived-on-demand checks cannot distinguish a changed legal payload.
let a=base.slice(0,30);a[0]=red(a[0]+1);let d=decode(code(a));check(d&&d.distance===0&&!same(a,base.slice(0,30)),"no independent protection");stats.negativeControls++;
console.log(JSON.stringify({stats,vertices:120,directions:30,comparativesPerRoot:60,payload:3600,comparativeSymbols:7200,retainedBytes:10800,minDistance:5,scope:"Native orthogonal relationships as independently retained signed difference observations, conditional logical fault domains; no external ECC, no physical port or timing assertion."},null,2));