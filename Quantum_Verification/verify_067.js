// Native temporal comparative strings; exact Gaussian integer arithmetic.
const Z=[0n,0n],I=[1n,0n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],sc=(a,k)=>a.map(x=>x*k),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],check=(v,m)=>{if(!v)throw Error(m)},bits=x=>(x<0n?-x:x).toString(2).length;
let seed=0x600ce11;function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
function matrix(g){let a=[17n**BigInt(g),0n],b=I;for(let j=0;j<g;j++)b=mul(b,[15n,-8n]);let k=[1n,1n];return {a:[mul(a,k),mul(a,k),mul(b,k),sc(mul(b,k),-1n)],d:2n*a[0]}}
function make(n,L){return Uint8Array.from({length:n*L},()=>rnd()%4)}
function matAt(w,L,i,t){return matrix(w[i*L+t])}
function observable(n,i,kind){return kind===0?0:kind===1?(i===Math.floor(n/2)?1:0):i%3===0?1:i%3===1?2:0}
function weight(w,n,L,i,kind){let D=1<<L,ms=Array.from({length:L},(_,t)=>matAt(w,L,i,t)),q=observable(n,i,kind),arr=[];
for(let k=0;k<D*D;k++){let a=k&(D-1),b=k>>L,z=I;
 for(let t=0;t<L-1;t++){let A=ms[t].a,ax=a>>t&1,bx=b>>t&1,ay=a>>(t+1)&1,by=b>>(t+1)&1;z=mul(z,mul(cj(A[2*ay+ax]),A[2*by+bx]))}
 let A=ms[L-1].a,ax=a>>(L-1)&1,bx=b>>(L-1)&1,s=Z;
 for(let c=0;c<2;c++){let d=q===1?1-c:c;s=add(s,sc(mul(cj(A[2*c+ax]),A[2*d+bx]),q===2&&c?-1n:1n))}
 arr.push(mul(z,s))}
return arr}
function walsh(a){for(let h=1;h<a.length;h*=2)for(let i=0;i<a.length;i+=2*h)for(let j=i;j<i+h;j++){let x=a[j],y=a[j+h];a[j]=add(x,y);a[j+h]=sub(x,y)}}
function read(w,n,L,kind){let a=weight(w,n,L,0,kind),peakBits=0,peakPacked=0,peakNZ=0,ops=0;function measure(v){peakBits=Math.max(peakBits,...v.flat().map(bits));peakPacked=Math.max(peakPacked,v.reduce((s,z)=>s+z.reduce((s,x)=>s+Math.ceil((bits(x)+1)/8),0),0));peakNZ=Math.max(peakNZ,v.filter(z=>!eq(z,Z)).length)}measure(a);
for(let i=1;i<n;i++){walsh(a);ops+=a.length*2*L;measure(a);let b=weight(w,n,L,i,kind);a=a.map((z,j)=>mul(z,b[j]));measure(a)}
return {v:a.reduce(add,Z),peakBits,peakPacked,peakNZ,ops}}
function denom(w,n,L){let d=2n**BigInt(n);for(let g of w)d*=matrix(g).d**2n;return d}
function direct(w,n,L,kind){let N=2**n,v=Array.from({length:N},()=>I);
for(let t=0;t<L;t++){v=v.map((z,x)=>{let s=0;for(let i=0;i<n-1;i++)s^=(x>>i&1)*(x>>(i+1)&1);return sc(z,s?-1n:1n)});
for(let i=0;i<n;i++){let b=1<<i,A=matAt(w,L,i,t).a;v=v.map((_,x)=>{let r=x&b?2:0;return add(mul(A[r],v[x&~b]),mul(A[r+1],v[x|b]))})}}
let out=Z;for(let x=0;x<N;x++){let y=x,s=1n;for(let i=0;i<n;i++){let q=observable(n,i,kind);if(q===1)y^=1<<i;if(q===2&&(x>>i&1))s=-s}out=add(out,sc(mul(cj(v[y]),v[x]),s))}return out}
let checks=0,small=0,coneChecks=0;
for(let n=2;n<=7;n++)for(let L=1;L<=4;L++)for(let r=0;r<2;r++){let w=make(n,L);for(let k=0;k<3;k++){let a=read(w,n,L,k);check(eq(a.v,direct(w,n,L,k)),"dense");if(!k)check(eq(a.v,[denom(w,n,L),0n]),"norm");checks++}small++}
let large=[];for(let n of [16,32,64,128])for(let L of [2,3,4,5]){let w=make(n,L),d=denom(w,n,L),a=read(w,n,L,0),b=read(w,n,L,1),c=read(w,n,L,2);check(eq(a.v,[d,0n]),"large norm");check(b.v[1]===0n&&c.v[1]===0n&&b.v[0]<=d&&b.v[0]>=-d&&c.v[0]<=d&&c.v[0]>=-d,"observable");
let m=Math.floor(n/2),lo=m-L,hi=m+L+1,subword=w.slice(lo*L,hi*L),dn=denom(subword,hi-lo,L),v=direct(subword,hi-lo,L,1);check(eq(sc(v,d),sc(b.v,dn)),"cone");coneChecks++;
large.push({n,L,bytes:w.byteLength,gateApplications:L*(2*n-1)+w.reduce((s,g)=>s+g,0),messageEntries:4**L,peakNonzero:Math.max(a.peakNZ,b.peakNZ,c.peakNZ),peakComponentBits:Math.max(a.peakBits,b.peakBits,c.peakBits),peakPackedMessageBytes:Math.max(a.peakPacked,b.peakPacked,c.peakPacked),read1:Number(b.v[0]*10n**12n/d)/1e12,read2:Number(c.v[0]*10n**12n/d)/1e12})}
console.log(JSON.stringify({small,checks,coneChecks,large},null,2));