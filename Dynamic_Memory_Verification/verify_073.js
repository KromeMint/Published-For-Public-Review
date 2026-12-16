// Native 600-cell integral transit quotient. Node.js, no dependencies.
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
let hist=[];let counts=Array(120).fill(0);counts[one]=1;for(let d=1;d<=3;d++){let c=Array(120).fill(0);for(let i=0;i<120;i++)for(let u of dirs)c[product(i,u)]+=counts[i];counts=c;let h={};for(let x of c)if(x)h[x]=(h[x]||0)+1;hist.push(h)}
let seed=20261216;function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
const len=d=>(30**(d+1)-1)/29,internal=d=>len(d-1);
class Field{
 constructor(d,m,initial){this.d=d;this.m=m;this.n=len(d);this.inner=internal(d);this.c=new Uint8Array(this.n);this.writes=0;this.maxWrites=0;this.red=x=>(x%m+m)%m;this.c[0]=initial[0];for(let p=0;p<this.inner;p++){let o=1+30*p,a=Array.from({length:30},(_,j)=>initial[30*p+1+j]);this.c[o]=this.red(initial[p]-a.reduce((s,x)=>s+x,0));for(let f=0;f<5;f++){if(f<4)this.c[o+1+f]=this.red(a.slice(6*f,6*f+6).reduce((s,x)=>s+x,0));for(let j=0;j<3;j++){if(j<2)this.c[o+5+2*f+j]=this.red(a[6*f+2*j]+a[6*f+2*j+1]);this.c[o+15+3*f+j]=a[6*f+2*j]}}}}
 child(p,v,j){let o=1+30*p,f=Math.floor(j/6),a=Math.floor(j%6/2),s=j%2,t=this.red(v-this.c[o]);let F=f<4?this.c[o+1+f]:this.red(t-this.c[o+1]-this.c[o+2]-this.c[o+3]-this.c[o+4]);let A=a<2?this.c[o+5+2*f+a]:this.red(F-this.c[o+5+2*f]-this.c[o+6+2*f]);let S=this.c[o+15+3*f+a];return s?this.red(A-S):S}
 get(i){let a=[];while(i){a.push((i-1)%30);i=Math.floor((i-1)/30)}let p=0,v=this.c[0];for(let j of a.reverse()){v=this.child(p,v,j);p=30*p+1+j}return v}
 add(i,d){d=this.red(d);if(!d)return;let n=0,put=(j,x)=>{this.c[j]=this.red(this.c[j]+x);n++};if(i===0)put(0,d);else{let p=Math.floor((i-1)/30),j=(i-1)%30,o=1+30*p,f=Math.floor(j/6),a=Math.floor(j%6/2);put(o,-d);if(f<4)put(o+1+f,d);if(a<2)put(o+5+2*f+a,d);if(j%2===0)put(o+15+3*f+a,d)}if(i<this.inner)put(1+30*i,d);this.writes+=n;this.maxWrites=Math.max(n,this.maxWrites)}
}
function permIndex(i,p){let a=[];while(i){a.push((i-1)%30);i=Math.floor((i-1)/30)}for(let j of a.reverse())i=30*i+1+p[j];return i}

const rational=dirs.map((u,j)=>V[u].every(x=>x[1]===0)?j:-1).filter(j=>j>=0);check(rational.length===6,"common rational directions");
const shared=[0];for(let level=0,start=0;level<2;level++){let end=shared.length;for(let i=start;i<end;i++)for(let j of rational)shared.push(30*shared[i]+1+j);start=end}check(shared.length===43,"shared histories");
const LM=[[0,0,-1,-1],[0,0,-1,-2],[1,1,0,1],[1,2,1,1]];
function run(mod){const n=len(2),D=16,red=x=>(x%mod+mod)%mod,z=()=>Array(D).fill(0),same=(a,b)=>a.every((x,i)=>x===b[i]),sum=(a,b,k=1)=>a.map((x,i)=>red(x+k*b[i])),vec=()=>Array.from({length:D},()=>rnd()%mod);
const rates=[1,2,3],banks=3,ref=rates.map(()=>Array.from({length:n},vec));
const stats={steps:0,reads:0,updates:0,jumps:0,products:0,contacts:0,couplings:0,writeEvents:0,checks:0,signFailures:0,clockFailures:0,conflictChecks:0};
function step(s){let y=[];for(let i=0;i<4;i++){let [a,b,c,d]=Array.from({length:4},(_,j)=>i===0?s[j]:i===1?red(s[j]+s[4+j]):i===2?red(s[j]+s[4+j]+s[8+j]):red(s[8+j]+s[12+j]));y.push(red(-c-d),red(-c-2*d),red(a+b+d),red(a+2*b+c+d))}return y}
function mm(a,b){stats.products++;return a.map(r=>r.map((_,j)=>red(r.reduce((s,x,k)=>s+x*b[k][j],0))))}
function jump(s,k){if(!k)return s;stats.jumps++;if(k===1)return step(s);let Q=LM,P=LM.map((r,i)=>r.map((_,j)=>+(i===j))),b=k;while(b){if(b%2)P=mm(P,Q);b=Math.floor(b/2);if(b)Q=mm(Q,Q)}let a=BigInt(k),r=k%mod,c2=Number(a*(a+1n)/2n%BigInt(mod)),d2=Number(a*(a-1n)/2n%BigInt(mod)),c3=Number(a*(a-1n)*(a+1n)/6n%BigInt(mod));let y=[s.slice(0,4),[],[],[]];for(let j=0;j<4;j++){let [m,u,v,w]=[s[j],s[4+j],s[8+j],s[12+j]];y[1].push(red(u+r*m));y[2].push(red(v+r*u+c2*m));y[3].push(red(w+r*v+d2*u+c3*m))}return y.flatMap(v=>P.map(r=>red(r.reduce((s,x,i)=>s+x*v[i],0))))}
class Resident{
 constructor(b){this.b=b;this.f=Array.from({length:D},(_,j)=>new Field(2,mod,Uint8Array.from(ref[b],v=>v[j])));this.stamp=new Uint32Array(n)}
 current(i,t){stats.reads++;check(t>=this.stamp[i],"forward time");return jump(this.f.map(f=>f.c[i]),rates[this.b]*(t-this.stamp[i]))}
 change(i,v,t,k){let w=sum(this.current(i,t),v,k);for(let j=0;j<D;j++)this.f[j].c[i]=w[j];this.stamp[i]=t;stats.updates++}
 get(i,t){let a=[];while(i){a.push((i-1)%30);i=Math.floor((i-1)/30)}let p=0,v=this.current(0,t);
 for(let j of a.reverse()){let o=1+30*p,f=Math.floor(j/6),a=Math.floor(j%6/2),sg=j%2,S=this.current(o+15+3*f+a,t);if(!sg)v=S;else{let A;if(a<2)A=this.current(o+5+2*f+a,t);else{let F;if(f<4)F=this.current(o+1+f,t);else{F=sum(v,this.current(o,t),-1);for(let k=0;k<4;k++)F=sum(F,this.current(o+1+k,t),-1)}A=sum(sum(F,this.current(o+5+2*f,t),-1),this.current(o+6+2*f,t),-1)}v=sum(A,S,-1)}p=o+j}return v}
 add(i,v,t){if(!i)this.change(0,v,t,1);else{let p=Math.floor((i-1)/30),j=(i-1)%30,o=1+30*p,f=Math.floor(j/6),a=Math.floor(j%6/2);this.change(o,v,t,-1);if(f<4)this.change(o+1+f,v,t,1);if(a<2)this.change(o+5+2*f+a,v,t,1);if(!(j%2))this.change(o+15+3*f+a,v,t,1)}if(i<len(1))this.change(1+30*i,v,t,1)}
}
const live=rates.map((_,b)=>new Resident(b));
function audit(t){for(let b=0;b<banks;b++)for(let i=0;i<n;i++){check(same(live[b].get(i,t),ref[b][i]),"full bank");stats.checks+=D}}
function write(b,i,d,t){live[b].add(i,d,t);ref[b][i]=sum(ref[b][i],d)}
function mapC(s,sg){let d=z();for(let j=0;j<4;j++)d[4+j]=red(sg*s[j]);return d}
function swap(b,c,i,t,sg){let a=live[b].get(i,t),v=live[c].get(i,t),ra=ref[b][i],rv=ref[c][i];check(same(a,ra)&&same(v,rv),"contact input");let da=sum(v.map(x=>red(sg*x)),a,-1),dv=sum(a.map(x=>red(sg*x)),v,-1);live[b].add(i,da,t);live[c].add(i,dv,t);ref[b][i]=rv.map(x=>red(sg*x));ref[c][i]=ra.map(x=>red(sg*x));if(sg<0&&!same(rv,rv.map(x=>red(-x))))stats.signFailures++;stats.contacts++}
audit(0);
for(let t=1;t<=990;t++){for(let b=0;b<banks;b++)for(let j=0;j<rates[b];j++){ref[b]=ref[b].map(step);stats.steps+=n}
 if(t%31===0){for(let b=0;b<banks;b++){let i=rnd()%n,d=z();for(let j=0;j<4;j++)d[j]=rnd()%mod;write(b,i,d,t);stats.writeEvents++}}
 if(t===495||t===990){let sg=t===495?-1:1;for(let i of shared)swap(0,1,i,t,sg);
 // Directed source-mass to destination A0: read both sources before changing the destination.
 for(let i of shared){let src=live[0].get(i,t),src2=live[1].get(i,t),dst=live[2].get(i,t);check(same(src,ref[0][i])&&same(src2,ref[1][i])&&same(dst,ref[2][i]),"coupling input");let d1=mapC(src,sg),d2=mapC(src2,1),expect=sum(sum(dst,d1),d2);live[2].add(i,sum(d1,d2),t);for(let j=0;j<4;j++)ref[2][i][4+j]=red(ref[2][i][4+j]+sg*ref[0][i][j]+ref[1][i][j]);check(same(live[2].get(i,t),expect)&&same(expect,ref[2][i]),"merged contact");check(same(sum(sum(dst,d2),d1),expect),"order independence");stats.conflictChecks+=D;stats.couplings+=2}
 audit(t)}
}
for(let k=0;k<120;k++){let v=vec(),a=jump(v,1),b=jump(v,2);if(!same(a,b))stats.clockFailures++}
return {mod,n,banks,rates,shared:shared.length,payloadBytes:banks*n*D,stampBytes:banks*n*4,...stats}}
console.log(JSON.stringify([2,3,5,30].map(run)));
