// Node.js: exact real-coefficient signed phase and H30 recovery certificate.
function audit(){
const N=120,ix=(p,d,f,t,e)=>((((p*2+d)*5+f)*3+t)*2+e),labs=Array.from({length:N},(_,i)=>[Math.floor(i/60),Math.floor(i/30)%2,Math.floor(i/6)%5,Math.floor(i/2)%3,i%2]),zero=()=>Array(N).fill(0),add=(a,b,s=1)=>a.map((x,i)=>x+s*b[i]),scale=(a,k)=>a.map(x=>k*x),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),eq=(a,b)=>a.every((x,i)=>x===b[i]),check=(v,m)=>{if(!v)throw Error(m)};
const V=u=>{let a=zero();for(let p=0;p<2;p++){a[ix(p,0,0,0,0)]=u[2*p];a[ix(p,0,0,0,1)]=u[2*p+1];a[ix(p,1,0,0,0)]=-u[2*p+1];a[ix(p,1,0,0,1)]=u[2*p]}return a};
const T=(v,n)=>{let a=zero();for(let i=0;i<N;i++){let [p,d,f,t,e]=labs[i];a[ix(p,d,(f+n)%5,(t+n)%3,(e+n)%2)]=v[i]}return a};
const J=v=>v.map((_,i)=>i%2?v[i-1]:-v[i+1]),K=v=>v.map((x,i)=>i%2?-x:x);
const D=v=>{let a=zero();for(let i=0;i<N;i++){let [p,d,f,t,e]=labs[i];a[ix(p,d^1,f,t,e)]=(d?-1:1)*v[i]}return a};
const Y=v=>J(D(v)),mask=(v,f,t)=>v.map((x,i)=>labs[i][2]===f&&labs[i][3]===t?x:0);
const branch=(v,n)=>{let f=n%5,t=n%3,b=mask(v,f,t);return add(b,Y(b),n%2?-1:1)};
const seeds=Array.from({length:4},(_,j)=>V(Array.from({length:4},(_,i)=>i===j?1:0)));
const cols=Array.from({length:30},(_,n)=>seeds.map(v=>T(v,n))).flat();let gram=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++){check(dot(cols[i],cols[j])===(i===j?2:0),"Gram");gram++}
let recovery=0,projectChecks=0;let vectors=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[3,-2,5,7],[-4,9,0,3]];for(let n=0;n<30;n++)for(let u of vectors){let v=V(u),w=T(v,n);for(let m=0;m<30;m++){let b=branch(w,m);check(eq(b,m===n?scale(w,2):zero()),"syndrome");projectChecks++}check(eq(T(branch(w,n),(30-n)%30),scale(v,2)),"restore");recovery++}
let s=zero();for(let n=0;n<30;n++)s=add(s,T(V([n-7,2*n+1,3-n,n%4]),n));for(let n=0;n<30;n++)check(eq(T(branch(s,n),(30-n)%30),scale(V([n-7,2*n+1,3-n,n%4]),2)),"all mixed");
let faultChecks=0;for(let u of vectors){let v=V(u);for(let m=0;m<4;m++)for(let b=0;b<2;b++){let w=b?K(v):v;for(let k=0;k<m;k++)w=J(w);check(eq(Y(w),scale(w,b?-1:1)),"phase tag");let rec=b?K(w):w;let exp=v;for(let k=0;k<(b?(4-m)%4:m);k++)exp=J(exp);check(eq(rec,exp),"phase restore");faultChecks++}}
return {gram,projectChecks,recovery,mixedBranches:30,faultChecks,dimensions:120,clockErrors:30}
}
console.log(JSON.stringify(audit(),null,2));
