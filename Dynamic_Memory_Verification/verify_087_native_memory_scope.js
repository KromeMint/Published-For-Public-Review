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

const red=x=>(x%30+30)%30,D=16;
const z=()=>Array(16).fill(0),sum=(a,b,s=1)=>a.map((x,i)=>red(x+s*b[i])),same=(a,b)=>a.every((x,i)=>x===b[i]);
const LM=[[0,0,-1,-1],[0,0,-1,-2],[1,1,0,1],[1,2,1,1]];
function direct(v){let a=z();for(let j=0;j<4;j++){a[j]=v[j];a[j+4]=red(v[j]+v[j+4]);a[j+8]=red(v[j]+v[j+4]+v[j+8]);a[j+12]=red(v[j+8]+v[j+12])}return [0,4,8,12].flatMap(o=>LM.map(r=>red(r.reduce((s,x,j)=>s+x*a[o+j],0))))}
const columns=[Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>+(i===j)))];for(let t=1;t<=180;t++)columns.push(columns[t-1].map(direct));
check(columns[180].every((v,i)=>v.every((x,j)=>x===+(i===j))),"period");
const F=(v,t)=>{let k=(t%180+180)%180;return Array.from({length:16},(_,j)=>red(v.reduce((s,x,i)=>s+x*columns[k][i][j],0)))};
const Lpow=[LM.map((r,i)=>r.map((_,j)=>+(i===j)))];for(let k=1;k<=180;k++)Lpow.push(Lpow[k-1].map(r=>r.map((_,j)=>red(r.reduce((s,x,i)=>s+x*LM[i][j],0)))));
function advance(v,k){k=(k%180+180)%180;let r=k%30,c2=k*(k+1)/2%30,d2=k*(k-1)/2%30,c3=(k+1)*k*(k-1)/6%30,y=[v.slice(0,4),[],[],[]];for(let j=0;j<4;j++){let [m,a,b,c]=[v[j],v[4+j],v[8+j],v[12+j]];y[1].push(red(a+r*m));y[2].push(red(b+r*a+c2*m));y[3].push(red(c+r*b+d2*a+c3*m))}return y.flatMap(a=>Lpow[k].map(row=>red(row.reduce((s,x,j)=>s+x*a[j],0))))}
const stats={basisChecks:0,ambiguousFaultTrajectories:0,ambiguousFutureChecks:0};
for(let t=0;t<180;t++)for(let i=0;i<16;i++){let v=z();v[i]=1;check(same(F(v,t),advance(v,t)),"independent process powers");stats.basisChecks+=16}
// Any corrupted live vector is also a legitimate starting vector if the full 16D alphabet is admitted.
let x=Array.from({length:16},(_,i)=>(i*i+3)%30);
for(let i=0;i<16;i++)for(let d=1;d<30;d++){let e=z();e[i]=d;let a=sum(F(x,37),e),other=F(a,-37);check(!same(x,other),"different initial state");stats.ambiguousFaultTrajectories++;for(let k of [0,1,5,15,30,179]){check(same(F(a,k),F(other,37+k)),"indistinguishable trajectory");stats.ambiguousFutureChecks+=16}}
const trip=[];for(let a=0;a<5;a++)for(let b=a+1;b<5;b++)for(let c=b+1;c<5;c++)trip.push([a,b,c]);
const A=Array.from({length:7},(_,r)=>Array.from({length:10},(_,j)=>r<5?+trip[j].includes(r):r===5?(j+1)%2:(j+1)%3));
function enc(v){let a=new Uint8Array(34);for(let q=0;q<2;q++){let o=17*q;for(let j=0;j<10;j++)a[o+j]=v[q*10+j]||0;for(let r=0;r<7;r++)a[o+10+r]=red(A[r].reduce((s,x,j)=>s+x*a[o+j],0))}return a}
function syndrome(a){return A.reduce((k,r,i)=>30*k+red(r.reduce((s,x,j)=>s+x*a[j],-a[i+10])),0)}
const cols=Array.from({length:17},(_,i)=>A.map((r,j)=>i<10?r[i]:-(i-10===j))),SM=new Map();
for(let i=0;i<17;i++)for(let d=1;d<30;d++)SM.set(cols[i].reduce((k,c)=>30*k+red(c*d),0),[i,d]);
function repair(a){let k=syndrome(a);if(!k)return true;let q=SM.get(k);if(!q)return false;a[q[0]]=red(a[q[0]]-q[1]);return !syndrome(a)}
function dec(a){check(repair(a.subarray(0,17))&&repair(a.subarray(17,34)),"retained row");check(a[23]===0&&a[24]===0&&a[25]===0&&a[26]===0,"padding");return [...a.subarray(0,10),...a.subarray(17,23)]}
let seed=0xa331f95;function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
const rh=[I,[0,-1],Z,[1,-1]],h=lookup.get(key(rh)),lag=[dirs.map((_,i)=>i)];
for(let t=1;t<=30;t++)lag.push(lag[t-1].map(i=>conj[inverse(h)][i]));check(lag[30].every((x,i)=>x===i),"direction period");
const st={writes:0,chartUpdates:0,maxUpdate:0,logicalChecks:0,deepWrites:0,hostCount:216,geometricAddressChecks:0,ordinaryReads:0,seedReads:0,retainedRows:0,trieNodes:0,fieldSingles:0,fieldDoubles:0,scrubCodewords:0};
const treeNode=()=>({child:new Map(),rows:new Map()});
class Carrier{
 constructor(q,d){this.q=q;this.d=d;this.seed=enc(Array.from({length:16},()=>rnd()%30));this.tree=treeNode();this.root=null;this.oracleSeed=dec(this.seed);this.ref=new Map()}
 node(p,create){let n=this.tree;for(let j of p){if(!n.child.has(j)){if(!create)return null;n.child.set(j,treeNode())}n=n.child.get(j)}return n}
 readRow(n,i){return n&&n.rows.has(i)?dec(n.rows.get(i)):z()}
 change(n,i,v,s){let w=sum(this.readRow(n,i),v,s);if(w.every(x=>!x))n.rows.delete(i);else n.rows.set(i,enc(w));st.chartUpdates++}
 // Chosen generated baseline: one root seed plus exact endpoint quaternion label and depth.
 baseline(p,seed){let q=this.q;for(let j of p)q=product(q,dirs[j]);let a=V[q].flat();return seed.map((x,j)=>red(x+(p.length?a[j%8]*(j<8?1:-1):0)))}
 delta(p){let v=this.root?dec(this.root):z(),n=this.tree;for(let j of p){if(!n)return z();let f=Math.floor(j/6),a=Math.floor(j%6/2),s=j%2,S=this.readRow(n,15+3*f+a);if(!s)v=S;else{let A;if(a<2)A=this.readRow(n,5+2*f+a);else{let F;if(f<4)F=this.readRow(n,1+f);else{F=sum(v,this.readRow(n,0),-1);for(let k=0;k<4;k++)F=sum(F,this.readRow(n,1+k),-1)}A=sum(sum(F,this.readRow(n,5+2*f),-1),this.readRow(n,6+2*f),-1)}v=sum(A,S,-1)}n=n.child.get(j)}return v}
 get(p,t){st.ordinaryReads++;st.seedReads++;return advance(sum(this.baseline(p,dec(this.seed)),this.delta(p)),t)}
 expect(p,t){let d=this.ref.get(p.join(","))||z();return F(sum(this.baseline(p,this.oracleSeed),d),t)}
 write(p,v,t){let w=advance(v,-t),before=st.chartUpdates;if(!p.length){let a=sum(this.root?dec(this.root):z(),w);this.root=a.some(Boolean)?enc(a):null;st.chartUpdates++}else{let n=this.node(p.slice(0,-1),true),j=p[p.length-1],f=Math.floor(j/6),a=Math.floor(j%6/2);this.change(n,0,w,-1);if(f<4)this.change(n,1+f,w,1);if(a<2)this.change(n,5+2*f+a,w,1);if(!(j%2))this.change(n,15+3*f+a,w,1)}if(p.length<this.d)this.change(this.node(p,true),0,w,1);
 st.maxUpdate=Math.max(st.maxUpdate,st.chartUpdates-before);st.writes++;if(p.length===this.d)st.deepWrites++;
 // Independent point-coordinate delta reference, never used by operational read/write.
 let key=p.join(",");this.ref.set(key,sum(this.ref.get(key)||z(),F(v,-t)))}
 compare(p,t){check(same(this.get(p,t),this.expect(p,t)),"logical path mismatch");st.logicalChecks+=16}
 *retained(){yield this.seed;if(this.root)yield this.root;function* walk(n){st.trieNodes++;for(let a of n.rows.values())yield a;for(let c of n.child.values())yield*walk(c)}yield*walk(this.tree)}
}
const depth=6,carriers=Array.from({length:216},(_,i)=>new Carrier(i%120,depth));
function path(d){return Array.from({length:d},()=>rnd()%30)}
const actualPaths=Array.from({length:216},()=>[]); // verifier only
for(let t=1;t<=180;t++)for(let j=0;j<24;j++){let id=((t-1)*24+j)%216,c=carriers[id],d=(j%6===0)?rnd()%(depth+1):depth,p0=path(d),p=p0.map(u=>lag[t%30][u]);let v=z();v[rnd()%16]=1+rnd()%29;
 // Verify the relative label conversion with independent repeated conjugation.
 let q=c.q,r=c.q;for(let u of p0)q=product(q,dirs[u]);for(let u of p){let w=u;for(let k=0;k<t%30;k++)w=conj[h][w];r=product(r,dirs[w])}check(q===r,"relative path transport");st.geometricAddressChecks++;
 c.compare(p,t);c.write(p,v,t);c.compare(p,t);c.compare(p.slice(0,-1),t);c.compare(path(depth),t);actualPaths[id].push(p)}
for(let i=0;i<216;i++){let c=carriers[i];for(let p of actualPaths[i])c.compare(p,180);for(let j=0;j<8;j++)c.compare(path(depth),180)}
let records=carriers.flatMap(c=>[...c.retained()]);st.retainedRows=records.length;
const faults=new Map();for(let k=0;k<600;k++){let i;do{i=rnd()%(2*records.length)}while(faults.has(i));let a=records[i>>1].subarray((i%2)*17,(i%2+1)*17),old=a.slice(),u=rnd()%17,v=(u+1+rnd()%16)%17;a[u]=red(a[u]+1+rnd()%29);if(k>=300)a[v]=red(a[v]+1+rnd()%29);faults.set(i,{old,double:k>=300})}
for(let i=0;i<2*records.length;i++){let a=records[i>>1].subarray((i%2)*17,(i%2+1)*17),q=faults.get(i),ok=repair(a);st.scrubCodewords++;if(!ok){check(q&&q.double,"unexpected rejection");a.set(q.old)}if(q){check(ok!==q.double&&same([...a],[...q.old]),"fault outcome");if(ok)st.fieldSingles++;else st.fieldDoubles++}}
for(let i=0;i<216;i++)for(let p of actualPaths[i])carriers[i].compare(p,180);
const positions=216n*(30n**7n-1n)/29n;
console.log(JSON.stringify({stats,st,depth,virtualPositions:String(positions),virtualCoefficients:String(16n*positions),residentProtectedBytes:34*records.length,rootSeedCoefficients:216*16,independentWriteCommands:st.writes,geometryChecks:geoChecks,scope:"Generated baseline plus sparse written changes only; not arbitrary independent population, no physical capacity or native physical store asserted."},null,2));
