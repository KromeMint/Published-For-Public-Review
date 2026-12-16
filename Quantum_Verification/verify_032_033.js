// Node.js: exact integer-golden numerator and instrument certificate.
function audit(){
const Z=[0n,0n],O=[1n,0n],P=[0n,1n],tau=[2n,-1n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>a.map(x=>-x),mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],sc=(a,k)=>a.map(x=>x*BigInt(k)),eq=(a,b)=>JSON.stringify(a,(_,x)=>typeof x==="bigint"?x.toString():x)===JSON.stringify(b,(_,x)=>typeof x==="bigint"?x.toString():x),sum=a=>a.reduce(add,Z),dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),norm=a=>dot(a,a),plus=(a,b)=>a.map((x,i)=>add(x,b[i])),scale=(a,b)=>a.map(x=>mul(x,b)),check=(x,m)=>{if(!x)throw Error(m)};
const X=(v,k)=>v.map((_,i)=>v[i^k]),D=(v,k)=>v.map((x,i)=>i&k?neg(x):x),J=v=>v.map((_,i)=>i&1?v[i^1]:neg(v[i^1])),H=(v,k)=>plus(X(v,k),D(v,k)),G=(v,k)=>plus(plus(scale(v,neg(P)),negvec(X(D(v,k),k))),scale(J(X(v,k)),[-1n,1n])),negvec=v=>v.map(neg),S=(v,k)=>{let j=J(v);return v.map((x,i)=>i&k?j[i]:x)},CX=v=>v.map((_,i)=>v[i&4?i^2:i]),B=(v,k)=>plus(D(v,k),scale(X(v,k),tau));
const seed=Array.from({length:8},(_,i)=>i===0?O:Z),target=B(CX(H(seed,4)),4);check(eq(target,[O,Z,tau,Z,tau,Z,neg(O),Z]),"target");check(eq(norm(target),[12n,-6n]),"target norm");
const ops=[["H_d",v=>H(v,4),[2n,0n]],["H_r",v=>H(v,2),[2n,0n]],["G_d",v=>G(v,4),[4n,0n]],["G_r",v=>G(v,2),[4n,0n]],["S_d",v=>S(v,4),O],["S_r",v=>S(v,2),O],["CX",CX,O],["B_tau",v=>B(v,4),[6n,-3n]]];
let count=0;for(const [name,fn,c] of ops)for(let a=0;a<8;a++)for(let b=0;b<8;b++){let v=seed.map((_,i)=>i===a?O:Z),w=seed.map((_,i)=>i===b?O:Z);check(eq(dot(fn(v),fn(w)),a===b?c:Z),name+" Gram");count++}
let prng=12648430;const rand=()=>{prng=(Math.imul(prng,1664525)+1013904223)>>>0;return prng};let steps=0,maxBits=0;for(let run=0;run<64;run++){let v=seed.map(()=>[BigInt(rand()%17)-8n,BigInt(rand()%17)-8n]),N=norm(v);for(let step=0;step<128;step++){const [name,fn,c]=ops[rand()%ops.length];v=fn(v);N=mul(N,c);check(eq(norm(v),N),"ledger");steps++;for(const a of v)for(const b of a)maxBits=Math.max(maxBits,(b<0n?-b:b).toString(2).length)}}
const settings=[D,X],rows=[];let marg=0,zero=0;for(let a=0;a<2;a++)for(let b=0;b<2;b++){const A=v=>settings[a](v,4),C=v=>settings[b](v,2),weights=[];for(let s of [1,-1])for(let t of [1,-1]){const p=v=>plus(v,scale(A(v),[BigInt(s),0n])),q=v=>plus(v,scale(C(v),[BigInt(t),0n]));let w=p(q(target));check(eq(w,q(p(target))),"joint order");check(eq(p(w),scale(w,[2n,0n]))&&eq(q(w),scale(w,[2n,0n])),"repeat");weights.push(norm(w));if(eq(norm(w),Z))zero++}
check(eq(sum(weights),sc(norm(target),16)),"joint norm");
for(let s=0;s<2;s++){let w=plus(target,scale(A(target),[BigInt(s?-1:1),0n]));check(eq(add(weights[2*s],weights[2*s+1]),sc(norm(w),4)),"margin");marg++}
for(let t=0;t<2;t++){let w=plus(target,scale(C(target),[BigInt(t?-1:1),0n]));check(eq(add(weights[t],weights[2+t]),sc(norm(w),4)),"margin");marg++}
rows.push(weights)}
const obs=rows.map(w=>add(add(w[0],w[3]),neg(add(w[1],w[2]))));const total=add(add(obs[0],obs[1]),add(obs[2],neg(obs[3])));check(eq(sc(total,3),mul([2n,4n],sc(norm(target),16))),"CHSH");
return {gramChecks:count,ledgerSteps:steps,maxMagnitudeBits:maxBits,targetNorm:norm(target),jointCases:16,marginalChecks:marg,zero,weights:rows,commonWeightDenominator:sc(norm(target),16),CHSHNumerator:total}
}
console.log(JSON.stringify(audit(),(_,x)=>typeof x==="bigint"?x.toString():x,2));
