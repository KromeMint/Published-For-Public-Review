// Dynamic Memory VI: exact matched-block period and minimum phase-lift metadata.
const check=(v,m)=>{if(!v)throw Error(m)},L=[[0n,0n,-1n,-1n],[0n,0n,-1n,-2n],[1n,1n,0n,1n],[1n,2n,1n,1n]],B=[[1n,0n,0n,0n],[1n,1n,0n,0n],[1n,1n,1n,0n],[0n,0n,1n,1n]],id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))),eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j])),same=(a,b)=>a.every((x,i)=>x===b[i]),gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b,phase=990n;
const F=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>B[i>>2][j>>2]*L[i%4][j%4]));
function ctx(m){let red=x=>(x%m+m)%m,mm=(a,b)=>a.map(r=>r.map((_,j)=>red(r.reduce((s,x,i)=>s+x*b[i][j],0n)))),pow=(a,n)=>{let p=id(a.length);for(;n;n>>=1n,a=mm(a,a))if(n&1n)p=mm(p,a);return p},mv=(a,x)=>a.map(r=>red(r.reduce((s,v,i)=>s+v*x[i],0n)));return {red,mm,pow,mv}}
function orderCheck(A,n,m){const {pow}=ctx(m);check(eq(pow(A,n),id(A.length)),"return");for(let p of [2n,3n,5n])if(n%p===0n){check(!eq(pow(A,n/p),id(A.length)),"minimal");primeChecks++}}
let primeChecks=0,periods=[],aliasChecks=0,ageChecks=0,eventChecks=0;let seed=20261216n;function rand(){seed=(seed*6364136223846793005n+1442695040888963407n)&((1n<<64n)-1n);return seed}
for(let p of [2n,3n,5n])for(let k=1;k<=12;k++){let m=p**BigInt(k),lo=p===2n?15n*2n**BigInt(Math.max(0,k-2)):p===3n?20n*3n**BigInt(k-1):10n*5n**BigInt(k-1),bo=p===2n?2n*m:p===3n?3n*m:m,o=lcm(lo,bo);orderCheck(L,lo,m);orderCheck(B,bo,m);orderCheck(F,o,m);periods.push({p:String(p),k,mod:String(m),L:String(lo),B:String(bo),F:String(o),phaseLift:String(o/gcd(o,phase))})}
// Base lift certificates; exact matrix valuation conditions at the starting precision.
for(let [p,e,n] of [[2n,2,15n],[3n,1,20n],[5n,1,10n]]){let m=p**BigInt(e),A=ctx(m*p).pow(L,n);check(A.every((r,i)=>r.every((x,j)=>(x-BigInt(i===j))%m===0n))&&!eq(A,id(4)),"strict lift certificate")}
let cases=[];for(let [m,o] of [[2n,60n],[3n,180n],[5n,10n],[30n,180n],[256n,7680n],[59049n,20n*3n**11n],[4096n,122880n],[2n**64n,15n*2n**65n]]){
orderCheck(F,o,m);let {red,pow,mv}=ctx(m),r=o/gcd(o,phase),H=phase*r,bits=(r-1n).toString(2).length;if(r===1n)bits=0;
function stamp(t){return {phase:t%phase,carry:t/phase%r}}
function elapsed(a,b){return (b.phase+phase*b.carry-a.phase-phase*a.carry+H)%H%o}
let aliasWitness=-1;if(r>1n){let Q=pow(F,phase);for(let j=0;j<16;j++)if(Q.some((row,i)=>row[j]!==BigInt(i===j))){aliasWitness=j;break}check(aliasWitness>=0,"phase collision witness");aliasChecks++}
for(let i=0;i<64;i++){let a=(rand()<<64n)|rand(),gap=(rand()<<64n)|rand(),b=a+gap,d=elapsed(stamp(a),stamp(b)),v=Array.from({length:16},()=>red(rand()));check(d===gap%o,"age");check(same(mv(pow(F,d),v),mv(pow(F,gap),v)),"state age");ageChecks++}
// Independent direct-step event oracle with 32 randomly spaced writes to varying slots.
// Compact reference stores each value and a finite stamp, no absolute saved timestamp.
let slots=8,ref=Array.from({length:slots},()=>Array.from({length:16},()=>red(rand()))),held=ref.map(v=>v.slice()),saved=ref.map(()=>stamp(0n)),t=0n;
for(let event=0;event<32;event++){let gap=BigInt(1+Number(rand()%31n));for(let j=0n;j<gap;j++)ref=ref.map(v=>mv(F,v));t+=gap;let idx=Number(rand()%BigInt(slots)),delta=Array.from({length:16},()=>red(rand()));let v=mv(pow(F,elapsed(saved[idx],stamp(t))),held[idx]);held[idx]=v.map((x,j)=>red(x+delta[j]));saved[idx]=stamp(t);ref[idx]=ref[idx].map((x,j)=>red(x+delta[j]));
for(let j=0;j<slots;j++){check(same(mv(pow(F,elapsed(saved[j],stamp(t))),held[j]),ref[j]),"live finite stamp");eventChecks+=16}}
cases.push({mod:String(m),order:String(o),lift:String(r),combinedPeriod:String(H),extraBits:bits,aliasWitness,explicitBlocks:String(t)})}
console.log(JSON.stringify({periods,cases,primeChecks,aliasChecks,ageChecks,eventChecks},null,2));