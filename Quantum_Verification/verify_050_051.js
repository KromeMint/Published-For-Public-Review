// Node.js exact verification: cover, equivariant lift, and rational refinement.
const check=(x,m)=>{if(!x)throw Error(m)},eq=(a,b)=>a.every((x,i)=>x===b[i]);
function cover(){
const N=240,M=60,ix=(b,p,g)=>120*b+60*p+g,lab=Array.from({length:N},(_,i)=>[Math.floor(i/120),Math.floor(i/60)%2,i%60]),ga=(a,b)=>2*((Math.floor(a/2)+Math.floor(b/2))%30)+((a^b)&1),contact=(p,g)=>Math.floor(g/2)%5===((g&1)?(p?1:2):0),C=v=>lab.map(([b,p])=>v[2*p+b]),Ct=x=>Array.from({length:4},(_,k)=>x.reduce((s,v,i)=>2*lab[i][1]+lab[i][0]===k?s+v:s,0)),R=v=>[-v[1],v[0],v[3],-v[2]],D=(u,inv=false)=>[0,0,-u[2]+(inv?-4:4)*u[3],-u[3]+(inv?4:-4)*u[2]];
let count=[new Int16Array(M*M),new Int16Array(M*M)],deg=new Int16Array(N),mat=Array.from({length:N},()=>new Int16Array(N));let masks=0,edges=0;
for(let r=0;r<M;r++)for(let j=0;j<5;j++){let n=0;for(let p=0;p<2;p++)for(let g=0;g<M;g++)if(contact(p,ga(g,2*j))){let h=ga(g,r);count[p][g*M+h]++;let i=ix(0,p,g),k=ix(1,p,h);deg[i]++;deg[k]++;mat[i][k]-=p?-1:1;mat[k][i]+=p?-1:1;n++;edges++}check(n===24,"mask size");masks++}
check(count.every(a=>a.every(x=>x===1))&&deg.every(x=>x===60),"exact cover");
const L=(v,inv=false)=>{let w=C(D(Ct(v),inv));return v.map((x,i)=>510*x+w[i])},U=(v,a,b)=>{let o=Array(N).fill(0);for(let i=0;i<N;i++){let [bank,p,g]=lab[i];o[ix(bank,p,ga(g,bank?b:a))]=v[i]}return o};
let coverEntries=0,liftChecks=0,commChecks=0;
for(let i=0;i<N;i++){let e=Array(N).fill(0);e[i]=1;check(eq(mat.map(row=>row[i]),C(R(Ct(e)))),"generator");coverEntries+=N;check(eq(L(L(e),true),e.map(x=>510*510*x)),"Gram");liftChecks++;for(let [a,b] of [[2,0],[1,0],[0,2],[0,1]]){check(eq(L(U(e,a,b)),U(L(e),a,b)),"commute");commChecks++}}
for(let v of [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[3,-2,5,7]])check(eq(L(C(v)),C([510*v[0],510*v[1],450*v[2]+240*v[3],450*v[3]-240*v[2]])),"logical target");
return {masks,edges,coverEntries,liftChecks,commChecks,logicalChecks:5}
}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],pow=(a,n)=>{let w=[1n,0n];for(let i=0;i<n;i++)w=mul(w,a);return w},norm=a=>a[0]**2n+a[1]**2n,gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a},red=(a,d)=>{let g=gcd(gcd(a[0],a[1]),d);return {n:a.map(x=>x/g),d:d/g}},rot=(j,D)=>red([D*D-j*j,2n*D*j],D*D+j*j);
let comparisons=0;
function plan(m,count=false){let D=100n*BigInt(m)**2n,lo=0n,hi=25n*BigInt(m);while(lo<hi){let k=(lo+hi+1n)/2n,p=pow(rot(k,D).n,m);if(count)comparisons++;if(15n*p[1]<=8n*p[0])lo=k;else hi=k-1n}let u=rot(lo,D),w=pow(u.n,m-1),v=red(mul([15n,8n],conj(w)),17n*u.d**BigInt(m-1));return {j:lo,u,v,seq:Array.from({length:m},(_,j)=>j===m-1?v:u)}}
function refine(){
let results=[],leakChecks=0,full=0;
for(let m of [1,2,4,8,16,32,64,128]){
let {j,u,v,seq}=plan(m,true),up=pow(u.n,m-1);
check(norm(u.n)===u.d**2n&&norm(v.n)===v.d**2n,"unit");check(eq(mul(up,v.n).map(x=>17n*x),[15n,8n].map(x=>x*u.d**BigInt(m-1)*v.d)),"target");
let max=0;
for(const z of [u,v]){check(z.n[0]>0n&&z.n[1]>=0n,"positive");for(let k=0;k<=5;k++){let L=2n*BigInt(k*(5-k))*(z.d-z.n[0]),den=25n*z.d;check(L*2500n*BigInt(m)**2n<=169n*den,"leak bound");leakChecks++;if(k===2)max=Math.max(max,Number(L*1000000000000n/den)/1e12)}}
let w=[1n,0n],wd=1n;for(let z of seq){let a=w,b=mul(w,z.n);for(let k=0;k<=5;k++){let sum=add(a.map(x=>x*z.d*BigInt(5-k)),b.map(x=>x*BigInt(k)));let total=25n*wd**2n*z.d**2n;check(total-norm(sum)===2n*BigInt(k*(5-k))*wd**2n*z.d*(z.d-z.n[0]),"five-window norm");full++}w=b;wd*=z.d}
check(eq(w.map(x=>x*17n),[15n,8n].map(x=>x*wd)),"full");results.push({m,j:String(j),maxLeakage:max,residualBits:v.d.toString(2).length});
}
return {results,comparisons,leakChecks,full}
}
function faults(){
const N=240,lab=Array.from({length:N},(_,i)=>[Math.floor(i/120),Math.floor(i/60)%2,Math.floor(i/30)%2,i%30]),ix=(b,p,d,n)=>120*b+60*p+30*d+n,C=v=>lab.map(([b,p])=>v[2*p+b]),c=(p,d)=>d?(p?1:2):0,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
function window(w,j,z){let [a,b]=z.n;return lab.map(([k,p,d,n],i)=>p===1&&(n+j)%5===c(p,d)?a*w[i]+(k?-b:b)*w[ix(k^1,p,d,n)]:z.d*w[i])}
function slip(w,bank,tick,orth){let o=Array(N).fill(0n);for(let i=0;i<N;i++){let [k,p,d,n]=lab[i];o[ix(k,p,k===bank?d^orth:d,k===bank?(n+tick)%30:n)]=w[i]}return o}
let stats=[],cases=0;
for(let m of [1,2,4,8,16,32])for(let v of [[0n,0n,1n,0n],[3n,-2n,5n,7n]]){let x=C(v),target=C([17n*v[0],17n*v[1],15n*v[2]+8n*v[3],15n*v[3]-8n*v[2]]),w=x,clean=x,D=1n;let {seq}=plan(m);for(let k=0;k<m;k++)for(let j=0;j<5;j++){w=window(w,j,seq[k]);clean=window(clean,j,seq[k]);D*=seq[k].d;if(k===0&&j===1)w=slip(w,1,1,0);if(k===m-1&&j===3)w=slip(w,0,0,1)}
check(eq(clean.map(a=>17n*a),target.map(a=>a*D)),"exact target");let diff=w.map((a,i)=>17n*a-D*target[i]),num=dot(diff,diff),den=289n*D*D*dot(x,x);check(dot(w,w)===D*D*dot(x,x),"norm");check(num*625n*BigInt(m)**2n<=676n*den,"fault bound");if(v[0]===0n)stats.push({m,error:Math.sqrt(Number(num*1000000000000000n/den)/1e15),bound:1.04/m});cases++}
return {cases,stats}
}
console.log(JSON.stringify({cover:cover(),refinement:refine(),faults:faults()},null,2));
