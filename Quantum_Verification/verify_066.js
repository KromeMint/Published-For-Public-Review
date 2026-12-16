// Native signed chain with local comparative transformations. Node.js; no dependencies.
const S=16384,check=(v,m)=>{if(!v)throw Error(m)},round=(x,d)=>Math.sign(x)*Math.floor((2*Math.abs(x)+d)/(2*d));
const Z=[0n,0n],I=[1n,0n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sc=(a,k)=>a.map(x=>x*k),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],norm=a=>a[0]*a[0]+a[1]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const eye=()=>[[1n,0n],Z.slice(),Z.slice(),[1n,0n]];
let seed=0x600ce11;function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
let peak=0,peakNumer=0,writes=0,stepChecks=0;
function put(a,i,x){check(Number.isInteger(x)&&x>=-32768&&x<=32767,"overflow");a[i]=x;writes++;peak=Math.max(peak,Math.abs(x))}
function packedGate(a,o,g){for(let j=0;j<2;j++){let p=o+2*j,q=p+4,x=a[p],y=a[p+1],u=a[q],v=a[q+1];if(g===0){let r=[x+u-y-v,x+u+y+v,x-u-y+v,x-u+y-v];peakNumer=Math.max(peakNumer,...r.map(Math.abs));put(a,p,round(r[0],2));put(a,p+1,round(r[1],2));put(a,q,round(r[2],2));put(a,q+1,round(r[3],2))}else{let r=15*u+8*v,s=15*v-8*u;peakNumer=Math.max(peakNumer,Math.abs(r),Math.abs(s));put(a,q,round(r,17));put(a,q+1,round(s,17))}}}
function exactGate(A,g){let B=A.slice();for(let j=0;j<2;j++){if(g===0){B[j]=mul(add(A[j],A[j+2]),[1n,1n]);B[j+2]=mul(add(A[j],sc(A[j+2],-1n)),[1n,1n])}else{B[j]=sc(A[j],17n);B[j+2]=mul(A[j+2],[15n,-8n])}}return B}
const decode=(a,o)=>Array.from({length:4},(_,j)=>[BigInt(a[o+2*j]),BigInt(a[o+2*j+1])]);
function weights(A,B){return Array.from({length:4},(_,k)=>{let x=k>>1,y=k&1;return add(mul(cj(A[x]),B[y]),mul(cj(A[x+2]),B[y+2]))})}
function inner(A,B){let m=weights(A[0],B[0]);for(let i=1;i<A.length;i++){let w=weights(A[i],B[i]);m=w.map((z,k)=>mul(z,m.reduce((s,v,j)=>add(s,sc(v,((j>>1)*(k>>1)+(j&1)*(k&1))%2?-1n:1n)),Z)))}return m.reduce(add,Z)}
function dense(A){let n=A.length,N=2**n,v=Array.from({length:N},(_,x)=>{let sign=0;for(let i=0;i<n-1;i++)sign^=(x>>i&1)*(x>>(i+1)&1);return [sign?-1n:1n,0n]});for(let i=0;i<n;i++){let b=1<<i;v=v.map((_,x)=>{let r=x&b?2:0;return add(mul(A[i][r],v[x&~b]),mul(A[i][r+1],v[x|b]))})}return v}
function denseInner(A,B){let a=dense(A),b=dense(B);return a.reduce((s,v,i)=>add(s,mul(cj(v),b[i])),Z)}
function run(n,depth){const packed=new Int16Array(n*8),A=[],B=[];let den=1n;
for(let i=0;i<n;i++){put(packed,8*i,S);put(packed,8*i+6,S);let a=eye(),d=1n;for(let t=0;t<depth;t++){let g=rand()&1;packedGate(packed,i*8,g);a=exactGate(a,g);d*=g?17n:2n;let b=decode(packed,8*i),err=a.reduce((s,x,j)=>s+norm(add(sc(b[j],d),sc(x,-BigInt(S)))),0n);check(err<=2n*BigInt(t+1)**2n*d*d,"Frobenius error");stepChecks++}
check(eq(add(mul(cj(a[0]),a[1]),mul(cj(a[2]),a[3])),Z),"orthogonal columns");check(norm(a[0])+norm(a[2])===d*d&&norm(a[1])+norm(a[3])===d*d,"column norm");A.push(a);B.push(decode(packed,8*i));den*=d}
let aa=inner(A,A),bb=inner(B,B),ab=inner(A,B);check(eq(aa,[2n**BigInt(n)*den*den,0n])&&bb[1]===0n&&bb[0]>0n,"norm");let num=norm(ab),div=aa[0]*bb[0];check(num<=div,"Cauchy");if(n<=8){check(eq(aa,denseInner(A,A))&&eq(bb,denseInner(B,B))&&eq(ab,denseInner(A,B)),"dense oracle")}
return {n,depth,payloadBytes:packed.byteLength,implicitAmplitudes: String(2n**BigInt(n)),infidelity:Number((div-num)*10n**22n/div)/1e22,fidelity:1-Number((div-num)*10n**22n/div)/1e22,overlapNumeratorBits:num.toString(2).length}}
let small=[];for(let n=2;n<=8;n++)for(let t=0;t<3;t++)small.push(run(n,12));
let large=[16,32,64,128,256].map(n=>run(n,32));
let bridgeChecks=0;for(let x=0;x<4;x++){let v=Array.from({length:4},(_,i)=>i===x?I:Z);function k(a,adj){return a.map((_,j)=>mul(add(a[j&1],sc(a[(j&1)|2],j&2?-1n:1n)),[1n,adj?-1n:1n]))}v=k(v,false);v=v.map((_,j)=>v[j&1?j^2:j]);v=k(v,true);for(let j=0;j<4;j++){check(eq(v[j],j===x?[x===3?-4n:4n,0n]:Z),"bridge");bridgeChecks++}}
console.log(JSON.stringify({smallCases:small.length,denseOracleComparisons:3*small.length,bridgeChecks,stepChecks,peak,peakNumer,writes,large},null,2));