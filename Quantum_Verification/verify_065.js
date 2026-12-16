// 128 logical factors, 64 independently entangled pairs. One packed resident payload.
// Exact verification arrays are separate and are not part of the proposed resident store.
const B=64,S=16384,STEPS=32,store=new Int16Array(B*8);
const check=(v,m)=>{if(!v)throw Error(m)},round=(x,d)=>Math.sign(x)*Math.floor((2*Math.abs(x)+d)/(2*d));
let writes=0,peak=0,peakIntermediate=0;
function put(i,x){check(Number.isInteger(x)&&x>=-32768&&x<=32767,"overflow");store[i]=x;writes++;peak=Math.max(peak,Math.abs(x))}
function apply(p,t,b){let o=8*p,m=1<<b;
if(t==="K"){for(let j=0;j<4;j++)if(!(j&m)){let a=o+2*j,c=o+2*(j|m),x=store[a]+store[c],y=store[a+1]+store[c+1],u=store[a]-store[c],v=store[a+1]-store[c+1];let z=[x-y,x+y,u-v,u+v];peakIntermediate=Math.max(peakIntermediate,...z.map(Math.abs));put(a,round(z[0],2));put(a+1,round(z[1],2));put(c,round(z[2],2));put(c+1,round(z[3],2))}}
else if(t==="U"){for(let j=0;j<4;j++)if(j&m){let a=o+2*j,x=store[a],y=store[a+1],r=15*x+8*y,i=15*y-8*x;peakIntermediate=Math.max(peakIntermediate,Math.abs(r),Math.abs(i));put(a,round(r,17));put(a+1,round(i,17))}}
else{let a=o+2*m,c=o+6,x=store[a],y=store[a+1];put(a,store[c]);put(a+1,store[c+1]);put(c,x);put(c+1,y)}}
function ref(v,t,b){let m=1<<b,w=v.slice();if(t==="K"){for(let j=0;j<4;j++){let a=2*(j&~m),c=2*(j|m),s=j&m?-1n:1n,x=v[a]+s*v[c],y=v[a+1]+s*v[c+1];w[2*j]=x-y;w[2*j+1]=x+y}}
else if(t==="U"){for(let j=0;j<4;j++){let x=v[2*j],y=v[2*j+1];w[2*j]=j&m?15n*x+8n*y:17n*x;w[2*j+1]=j&m?15n*y-8n*x:17n*y}}
else{for(let j=0;j<4;j++){let k=j&m?j^(3^m):j;w[2*j]=v[2*k];w[2*j+1]=v[2*k+1]}}
return w}
const norm=v=>v.reduce((s,x)=>s+x*x,0n),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
let seed=0x600ce11;const rand=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0};
let steps=0,detChecks=0,globalN=1n,globalD=1n,maxError=0,maxPairInfidelity=0;
for(let p=0;p<B;p++){
put(8*p,S);let v=[1n,0n,0n,0n,0n,0n,0n,0n],d=1n;
let word=[["K",0],["CX",0],...Array.from({length:STEPS-2},()=>[rand()&1?"K":"U",rand()&1])];
for(let [t,b] of word){apply(p,t,b);v=ref(v,t,b);d*=t==="K"?2n:t==="U"?17n:1n;check(norm(v)===d*d,"reference norm");
let w=Array.from(store.subarray(8*p,8*p+8),BigInt),err=norm(w.map((x,j)=>x*d-BigInt(S)*v[j]));steps++;
let local=BigInt(steps-p*STEPS);check(err<=2n*local*local*d*d,"rounding bound");maxError=Math.max(maxError,Math.sqrt(Number(err*10n**22n/(BigInt(S)**2n*d*d))/1e22))}
let w=Array.from(store.subarray(8*p,8*p+8),BigInt),a=mul(v.slice(0,2),v.slice(6,8)),b=mul(v.slice(2,4),v.slice(4,6));check(4n*norm(a.map((x,j)=>x-b[j]))===d**4n,"exact Bell-pair entanglement");detChecks++;
let re=0n,im=0n;for(let j=0;j<8;j+=2){re+=v[j]*w[j]+v[j+1]*w[j+1];im+=v[j]*w[j+1]-v[j+1]*w[j]}let num=re*re+im*im,den=d*d*norm(w);check(num<=den&&num>0n,"fidelity");globalN*=num;globalD*=den;maxPairInfidelity=Math.max(maxPairInfidelity,Number((den-num)*10n**20n/den)/1e20)
}
let globalInfidelity=Number((globalD-globalN)*10n**20n/globalD)/1e20;
console.log(JSON.stringify({logicalFactors:2*B,pairs:B,gateCount:steps,packedPayloadBytes:store.byteLength,peakStoredMagnitude:peak,peakNumeratorMagnitude:peakIntermediate,exactEntanglementChecks:detChecks,roundedStepChecks:steps,writes,maxError,maxPairInfidelity,globalInfidelity,globalFidelity:1-globalInfidelity},null,2));