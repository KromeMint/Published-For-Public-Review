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
let out=[];for(let m of [2,3,5,30])for(let d of [2,3]){let n=len(d),a=Uint8Array.from({length:n},()=>rnd()%m),f=new Field(d,m,a),ref=a.slice(),root=one,refRoot=one,p=dirs.map((_,i)=>i),checks=0,writeEvents=0,transport=0,local=0,batches=0;
function full(){let inv=Array(30);p.forEach((x,i)=>inv[x]=i);for(let i=0;i<n;i++){check(f.get(permIndex(i,inv))===ref[i],"full current field");checks++}}
full();for(let t=0;t<256;t++){if(t%16===0){let g=rnd()%120,h=rnd()%120,q=conj[h],z=new Uint8Array(n);for(let i=0;i<n;i++)z[permIndex(i,q)]=ref[i];ref=z;p=p.map(x=>q[x]);root=product(product(g,root),h);refRoot=lookup.get(key(qm(qm(V[g],V[refRoot]),V[h])));check(root===refRoot,"root transport");transport++}
let inv=Array(30);p.forEach((x,i)=>inv[x]=i);let target=rnd()%n;let ids=[target];if(target)ids.push(Math.floor((target-1)/30));if(target<f.inner)ids.push(30*target+1+rnd()%30);ids.push(rnd()%n);for(let j=0;j<ids.length;j++){let i=ids[j],x=1+rnd()%(m-1);f.add(permIndex(i,inv),x);ref[i]=(ref[i]+x)%m;writeEvents++}batches++;
for(let i of ids){check(f.get(permIndex(i,inv))===ref[i],"target read");local++}for(let k=0;k<8;k++){let i=rnd()%n;check(f.get(permIndex(i,inv))===ref[i],"other read");local++}
if(t%64===63)full()}
out.push({modulus:m,depth:d,independentSymbols:n,chartBytes:f.c.byteLength,checks,local,writeEvents,batches,transport,scalarWrites:f.writes,maxFanout:f.maxWrites})}
// Same endpoint, same depth, different ordered history: all (u,-u) return to root.
let collisionChecks=0;for(let m of [2,3,5,30]){let n=len(3),f=new Field(3,m,new Uint8Array(n)),paths=dirs.map((u,j)=>{check(product(u,dirs[j^1])===one,"same endpoint");return 30*(j+1)+1+(j^1)});let ref=Array(30).fill(0);
for(let t=0;t<120;t++){let j=t%30,delta=1+t%(m-1);f.add(paths[j],delta);ref[j]=(ref[j]+delta)%m;for(let k=0;k<30;k++){check(f.get(paths[k])===ref[k],"collision isolation");collisionChecks++}}
for(let h=0;h<120;h++){let q=conj[h],inv=Array(30);q.forEach((x,i)=>inv[x]=i);for(let j=0;j<30;j++){let x=permIndex(paths[j],q);check(f.get(permIndex(x,inv))===ref[j],"collision transport");collisionChecks++}}}
console.log(JSON.stringify({geoChecks,hist,collisionChecks,results:out},null,2));
