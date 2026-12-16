// Node.js: exact coefficient-space verification of 052–054.
function audit(){
const check=(x,m)=>{if(!x)throw Error(m)},eq=(a,b)=>a.every((x,i)=>x===b[i]),add=(a,b)=>a.map((x,i)=>x+b[i]),sc=(a,k)=>a.map(x=>x*k);
function gather(){
const N=60,idx=(f,t,e,d)=>(((f*3+t)*2+e)*2+d),ls=Array.from({length:N},(_,i)=>[Math.floor(i/12),Math.floor(i/4)%3,Math.floor(i/2)%2,i%2]);
const shift=(v,a,b,c,d)=>{let w=Array(N).fill(0);for(let i=0;i<N;i++){let [f,t,e,o]=ls[i];w[idx((f+a)%5,(t+b)%3,e^c,o^d)]=v[i]}return w};
function stages(v){let a=add(v,shift(v,1,0,0,0)),b=add(a,shift(a,2,0,0,0)),c=add(b,shift(v,4,0,0,0)),d=add(c,shift(c,0,1,0,0)),e=add(d,shift(c,0,2,0,0)),f=add(e,shift(e,0,0,1,0)),g=add(f,shift(f,0,0,0,1));return [a,b,c,d,e,f,g]}
let basis=0,comm=0,uniform=0;
for(let j=0;j<N;j++){let v=ls.map((_,i)=>i===j?1:0),ss=stages(v);check(ss[6].every(x=>x===1),"sum");basis+=N;for(let k of [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]){let tt=stages(shift(v,...k));for(let i=0;i<7;i++){check(eq(tt[i],shift(ss[i],...k)),"equivariance");comm++}}}
for(let a of [-11,0,1,17]){let v=ls.map(()=>a),ss=stages(v);for(let i=0;i<7;i++){check(ss[i].every(x=>x===a*[2,4,5,10,15,30,60][i]),"uniform");uniform++}}
return {basis,comm,uniform}
}
function scaleout(){
let checks=0,counts=[];
for(let n=1;n<=4;n++){
const B=2**n,D=2*B,N=D*60,enc=v=>Array.from({length:N},(_,i)=>v[Math.floor(i/60)]),read=x=>Array.from({length:D},(_,i)=>x.slice(i*60,i*60+60).reduce((a,b)=>a+b,0));
const shifts=(x,s)=>Array.from({length:N},(_,i)=>{let o=Math.floor(i/60),g=i%60,bank=Math.floor(o/2),h=s[bank];return x[60*o+2*((Math.floor(g/2)-Math.floor(h/2)+30)%30)+((g^h)&1)]});
const K=(v,k)=>{let a=Array(D).fill(0);for(let j=0;j<B;j++)for(let e=0;e<2;e++){let z=(j&k)?-1:1;for(let q of [0,1]){let dest=j&~k|q*k,s=q?z:1;a[2*dest+e]+=s*v[2*j+e];a[2*dest+(e^1)]+=s*(e?-1:1)*v[2*j+e]}}return a};
const CX=(v,k,l)=>v.map((_,i)=>{let j=i>>1;return v[2*(j&k?j^l:j)+(i&1)]});
let v=Array(D).fill(0);v[0]=1;v=K(v,B>>1);for(let k=B>>2;k;k>>=1)v=CX(v,B>>1,k);check(v.every((x,i)=>x===(i===0||i===1||i===D-2||i===D-1?1:0)),"GHZ");
let w=enc(v);for(let step=0;step<100;step++){let s=Array.from({length:B},(_,i)=>(step*17+i*23)%60);check(eq(shifts(w,s),w),"independent shifts");checks++}
check(eq(read(w),sc(v,60)),"gather");
counts.push({n,banks:B,realLabels:N,protectedReal:D,ghzNorm:v.reduce((s,x)=>s+x*x,0)})
}
return {checks,counts}
}
function width(){
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],norm=a=>a[0]*a[0]+a[1]*a[1],abs=x=>x<0n?-x:x,round=(x,d)=>x<0n?-round(-x,d):(2n*x+d)/(2n*d),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),gate=(v,k)=>k===0?[17n*v[0],17n*v[1],15n*v[2]+8n*v[3],15n*v[3]-8n*v[2]]:[v[0]-v[1]+v[2]-v[3],v[0]+v[1]+v[2]+v[3],v[0]-v[1]-v[2]+v[3],v[0]+v[1]-v[2]-v[3]];
let a=[1n,0n],b=[1n,0n],growth=[];for(let n=1;n<=1024;n++){a=mul(a,[4n,1n]);b=mul(b,[4n,-1n]);check(norm(a)===norm(b),"norm");if([1,8,32,128,512,1024].includes(n)){check(norm(a)===17n**BigInt(n),"height");growth.push({n,bits:a.map(x=>abs(x).toString(2).length).reduce((a,b)=>Math.max(a,b)),normBits:norm(a).toString(2).length})}}
let tests=0,report=[];for(let bits of [12,16,20,24,32]){let S=1n<<BigInt(bits),x=[S,0n,0n,0n],v=[1n,0n,0n,0n],D=1n,peak=0,peakIntermediate=0,last;
let prng=0xc0ffee;for(let n=1;n<=1024;n++){prng=(Math.imul(prng,1664525)+1013904223)>>>0;let k=(prng>>>30)&1,d=k?2n:17n,y=gate(x,k);for(let a of y)peakIntermediate=Math.max(peakIntermediate,abs(a).toString(2).length);x=y.map(a=>round(a,d));v=gate(v,k);D*=d;check(dot(v,v)===D*D,"exact unit");let diff=x.map((a,i)=>a*D-S*v[i]),err=dot(diff,diff),den=S*S*D*D;check(err*S*S<=BigInt(n)**2n*den,"error bound");for(let a of x)peak=Math.max(peak,abs(a).toString(2).length);last=Math.sqrt(Number(err*10n**24n/den)/1e24);tests++}report.push({bits,error:last,bound:1024/Number(S),peakMagnitudeBits:peak,peakIntermediateMagnitudeBits:peakIntermediate})}
return {growth,tests,report}
}
return {gather:gather(),scaleout:scaleout(),width:width()}
}console.log(JSON.stringify(audit(),null,2));