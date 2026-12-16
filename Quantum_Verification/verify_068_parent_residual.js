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

const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a}
function primitive(a){let g=0n;outer:for(let z of a)for(let x of z){g=gcd(g,x);if(g===1n)break outer}if(!g)return 1n;if(g!==1n)for(let i=0;i<a.length;i++)a[i]=a[i].map(x=>x/g);return g}
function scaledRead(w,n,L,kind){let a=weight(w,n,L,0,kind),s=primitive(a),peak=0,peakBits=0,peakLedger=0;function measure(){peak=Math.max(peak,a.reduce((s,z)=>s+z.reduce((s,x)=>s+Math.ceil((bits(x)+1)/8),0),0));peakBits=Math.max(peakBits,...a.flat().map(bits));peakLedger=Math.max(peakLedger,bits(s))}measure();
for(let i=1;i<n;i++){walsh(a);s*=primitive(a);measure();let b=weight(w,n,L,i,kind);s*=primitive(b);for(let j=0;j<a.length;j++)a[j]=mul(a[j],b[j]);s*=primitive(a);measure()}return {v:sc(a.reduce(add,Z),s),peak,peakBits,peakLedger}}
function roundDiv(x,d){let a=abs(x);return (x<0n?-1n:1n)*((2n*a+d)/(2n*d))}
function fixedRead(w,n,L,kind,width){let D=4**L,H=2**L,S=width===16?16384:2**29,Sb=BigInt(S),v=width===16?new Int16Array(2*D):new Int32Array(2*D),limit=2**(width-1),peak=0;
function put(j,x){check(Number.isSafeInteger(x)&&x>=-limit&&x<limit,"fixed overflow");v[j]=x;peak=Math.max(peak,Math.abs(x))}
function half(x){return Math.sign(x)*Math.floor((Math.abs(x)+1)/2)}
function transform(){for(let h=1;h<D;h*=4)for(let i=0;i<D;i+=4*h)for(let j=i;j<i+h;j++)for(let k=0;k<2;k++){let a=2*j+k,b=a+2*h,c=b+2*h,d=c+2*h,x=v[a],y=v[b],z=v[c],u=v[d];put(a,half(x+y+z+u));put(b,half(x-y+z-u));put(c,half(x+y-z-u));put(d,half(x-y-z+u))}}
for(let i=0;i<n;i++){if(i)transform();let ms=Array.from({length:L},(_,t)=>matAt(w,L,i,t)),q=observable(n,i,kind),den=ms.reduce((s,m)=>s*m.d*m.d,1n),fac=BigInt(H/2);
for(let k=0;k<D;k++){let a=k&(H-1),b=k>>L,z=I;
for(let t=0;t<L-1;t++){let A=ms[t].a,ax=a>>t&1,bx=b>>t&1,ay=a>>(t+1)&1,by=b>>(t+1)&1;z=mul(z,mul(cj(A[2*ay+ax]),A[2*by+bx]))}
let A=ms[L-1].a,ax=a>>(L-1)&1,bx=b>>(L-1)&1,s=Z;for(let c=0;c<2;c++){let d=q===1?1-c:c;s=add(s,sc(mul(cj(A[2*c+ax]),A[2*d+bx]),q===2&&c?-1n:1n))}
z=sc(mul(z,s),fac);
let out=i?mul([BigInt(v[2*k]),BigInt(v[2*k+1])],z):sc(z,Sb);
let divisor=i?den:den*BigInt(H);
put(2*k,Number(roundDiv(out[0],divisor)));put(2*k+1,Number(roundDiv(out[1],divisor)))}}
let a=Z;for(let j=0;j<v.length;j+=2)a=add(a,[BigInt(v[j]),BigInt(v[j+1])]);return {v:a,S:Sb,bytes:v.byteLength,peak}}
function compare(a,b,d,n,L){let bound=BigInt(4**L*(1+(n-1)*(L+1))),err=a.v.map((x,i)=>abs(x*d-b[i]*a.S));check(err.every(x=>x<=bound*d),"certified error");return Math.max(...err.map(x=>Number(x*10n**18n/(d*a.S))/1e18))}

class Chart{
 constructor(D){this.v=new Int32Array(D);this.D=D;this.peak=0;this.writes=0}
 put(i,x){check(Number.isSafeInteger(x)&&x>=-2147483648&&x<2147483648,"chart overflow");this.v[i]=x;this.peak=Math.max(this.peak,Math.abs(x));this.writes++}
 get(i){let b=0,s=this.D,T=this.v[0];while(s>1){s/=4;let k=Math.floor((i-b)/s),a=this.v[b+s],d=this.v[b+2*s],e=this.v[b+3*s];T=k===0?a:k===1?a+d:k===2?a+e:T-3*a-d-e;b+=k*s}return T}
 set(i,x){let delta=x-this.get(i);if(!delta)return;let b=0,s=this.D;this.put(0,this.v[0]+delta);while(s>1){s/=4;let k=Math.floor((i-b)/s);if(k===0){this.put(b+s,this.v[b+s]+delta);this.put(b+2*s,this.v[b+2*s]-delta);this.put(b+3*s,this.v[b+3*s]-delta)}else if(k===1||k===2)this.put(b+(k+1)*s,this.v[b+(k+1)*s]+delta);b+=k*s}check(this.get(i)===x,"chart write")}
}
function compact(w,n,L,kind){
 let H=1<<L,D=H*H,S=2**29,Sb=BigInt(S),v=new Chart(D),zeros=0,roundedZeros=0,skipped=0,products=0,blocks=0;
 function get(a,b){if(a<b){let z=get(b,a);return [z[0],-z[1]]}let k=a*a+2*b;return [v.get(k),a===b?0:v.get(k+1)]}
 function put(a,b,z){check(a>=b,"triangle");let k=a*a+2*b;v.set(k,z[0]);if(a!==b)v.set(k+1,z[1]);else check(z[1]===0,"Hermitian diag")}
 function half(x){return Math.sign(x)*Math.floor((Math.abs(x)+1)/2)}
 function transform(){for(let h=1;h<H;h*=2)for(let a=0;a<H;a++)if(!(a&h))for(let b=0;b<=a;b++)if(!(b&h)){
 let x=get(a,b),y=get(a|h,b),z=get(a,b|h),u=get(a|h,b|h);
 let out=[x.map((q,k)=>half(q+y[k]+z[k]+u[k])),x.map((q,k)=>half(q-y[k]+z[k]-u[k])),x.map((q,k)=>half(q+y[k]-z[k]-u[k])),x.map((q,k)=>half(q-y[k]-z[k]+u[k]))];
 function write(a,b,z){if(a<b)put(b,a,[z[0],-z[1]]);else put(a,b,z)}
 write(a,b,out[0]);write(a|h,b,out[1]);if(a!==b)write(a,b|h,out[2]);else check(out[1][0]===out[2][0]&&out[1][1]===-out[2][1],"conjugates");write(a|h,b|h,out[3]);blocks++;
 }}
 for(let i=0;i<n;i++){if(i)transform();let ms=Array.from({length:L},(_,t)=>matAt(w,L,i,t)),q=observable(n,i,kind),den=ms.reduce((s,m)=>s*m.d*m.d,1n),fac=BigInt(H/2);
 for(let a=0;a<H;a++)for(let b=0;b<=a;b++){
 let z=I,A=ms[L-1].a,ax=a>>(L-1)&1,bx=b>>(L-1)&1,s=Z;
 for(let c=0;c<2;c++){let d=q===1?1-c:c;s=add(s,sc(mul(cj(A[2*c+ax]),A[2*d+bx]),q===2&&c?-1n:1n))}
 if(eq(s,Z)){put(a,b,[0,0]);zeros++;skipped+=L-1;continue}
 let prev=i?get(a,b):[S,0];if(prev[0]===0&&prev[1]===0){roundedZeros++;put(a,b,[0,0]);continue}
 for(let t=0;t<L-1;t++){let A=ms[t].a,ax=a>>t&1,bx=b>>t&1,ay=a>>(t+1)&1,by=b>>(t+1)&1;z=mul(z,mul(cj(A[2*ay+ax]),A[2*by+bx]));products++}
 z=sc(mul(z,s),fac);let out=mul(prev.map(BigInt),z),divisor=i?den:den*BigInt(H);
 put(a,b,out.map(x=>Number(roundDiv(x,divisor))))
 }}
 let a=0n;for(let j=0;j<H;j++)for(let k=0;k<=j;k++)a+=BigInt(get(j,k)[0])*(j===k?1n:2n);
 return {v:[a,0n],S:Sb,bytes:v.v.byteLength,peak:v.peak,writes:v.writes,zeros,roundedZeros,skipped,products,blocks}
}
let chartTests=0;for(let L=1;L<=5;L++){let D=4**L,c=new Chart(D),a=Array(D).fill(0);let s=123456789;for(let t=0;t<256;t++){s=(Math.imul(s,1664525)+1013904223)>>>0;let i=s%D;s=(Math.imul(s,1664525)+1013904223)>>>0;let x=(s%20001)-10000;c.set(i,x);a[i]=x;for(let j=0;j<D;j++){check(c.get(j)===a[j],"chart independent oracle");chartTests++}}}
let small=0,maxSmall=0;for(let n=2;n<=7;n++)for(let L=1;L<=4;L++)for(let r=0;r<2;r++){let w=make(n,L),d=denom(w,n,L);for(let k=0;k<3;k++){let a=compact(w,n,L,k);maxSmall=Math.max(maxSmall,compare(a,direct(w,n,L,k),d,n,L));small++}}
let results=[];for(let n of [16,32,64,128])for(let L of [2,3,4,5]){let w=make(n,L),d=denom(w,n,L),stats=[];for(let k=0;k<3;k++){let a=compact(w,n,L,k);let ref=read(w,n,L,k);let error=compare(a,ref.v,d,n,L);stats.push({...a,v:undefined,S:undefined,error})}results.push({n,L,wordBytes:w.byteLength,stats})}console.log(JSON.stringify({chartTests,small,maxSmall,results}));
