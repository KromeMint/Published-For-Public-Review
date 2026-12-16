// Native what=where moments: exact event-separated forward advancement.
const check=(x,m)=>{if(!x)throw Error(m)},L=[[0n,0n,-1n,-1n],[0n,0n,-1n,-2n],[1n,1n,0n,1n],[1n,2n,1n,1n]],V=[[2n,1n,0n,0n,1n],[0n,0n,0n,0n,-1n],[1n,0n,0n,0n,0n],[1n,-1n,-1n,-1n,-1n],[0n,1n,1n,2n,2n]];
const mu=[-1n,-1n,0n,1n,1n],shapes=[[-1n,0n,1n,1n,0n],[2n,-1n,1n,-1n,-1n],[1n,-1n,0n,0n,0n]],dual=[[-1n,-1n,0n,0n,-1n],[0n,0n,0n,0n,-1n],[0n,-1n,0n,0n,1n]],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),eq=(a,b)=>a.every((x,i)=>x===b[i]),id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))),tr=a=>a[0].map((_,j)=>a.map(r=>r[j]));
check(eq(tr(V).map(r=>dot(r,mu)),mu),"mass type fixed");for(let i=0;i<3;i++)for(let j=0;j<3;j++)check(dot(dual[i],shapes[j])===BigInt(i===j),"chain dual");
let seed=20261216n;function rnd(){seed=(seed*6364136223846793005n+1442695040888963407n)&((1n<<64n)-1n);return seed}
function word(){return (rnd()<<192n)|(rnd()<<128n)|(rnd()<<64n)|rnd()}
const out=[];
for(let modulus of [2n,3n,5n,1n<<64n,(1n<<256n)-189n]){
 const red=x=>(x%modulus+modulus)%modulus,rv=()=>Array.from({length:4},()=>red(word())),mm=(a,b)=>{let c=tr(b);return a.map(r=>c.map(v=>red(dot(r,v))))},mv=(a,v)=>a.map(r=>red(dot(r,v))),same=(a,b)=>a.every((v,i)=>eq(v,b[i])),sum=(...vs)=>vs[0].map((_,j)=>red(vs.reduce((s,v)=>s+v[j],0n))),scale=(v,k)=>v.map(x=>red(x*k));
 const choose2=n=>n*(n-1n)/2n,choose3=n=>n*(n-1n)*(n-2n)/6n;
 let matrixProducts=0,matrixVectorProducts=0;
 function power(n){let P=id(4),Q=L;while(n){if(n&1n){P=mm(P,Q);matrixProducts++}n>>=1n;if(n){Q=mm(Q,Q);matrixProducts++}}return P}
 function jump(s,n){if(!n)return s.map(v=>v.slice());let [m,a,b,c]=s,P=power(n);let y=[m,sum(a,scale(m,n)),sum(b,scale(a,n),scale(m,choose2(n+1n))),sum(c,scale(b,n),scale(a,choose2(n)),scale(m,choose3(n+1n)))];matrixVectorProducts+=4;return y.map(v=>mv(P,v))}
 function step(s,x){let [m,a,b,c]=s,u=sum(m,x),v=sum(a,u);return [u,v,sum(b,v),sum(c,b)].map(r=>mv(L,r))}
 function inject(s,x){let [m,a,b,c]=s;return [sum(m,x),a,b,c]}
 function readShape(s){let X=Array.from({length:4},(_,i)=>Array.from({length:5},(_,j)=>red(shapes.reduce((z,v,k)=>z+v[j]*s[k+1][i],0n)))),F=s[0].map(x=>[0n,0n,0n,0n,x]);return [F.map(r=>red(dot(r,mu))),...dual.map(d=>X.map(r=>red(dot(r,d))))]}
 let s=Array.from({length:4},rv),ref=s.map(v=>v.slice()),t=0,events=0,checks=0,shapeChecks=0;
 const limit=500000,z=[0n,0n,0n,0n];while(t<limit){let gap=Math.min(limit-t,1+Number(rnd()%8191n));let x=rv();ref=step(ref,x);for(let j=1;j<gap;j++)ref=step(ref,z);s=jump(inject(s,x),BigInt(gap));check(same(s,ref),"event jump");check(same(readShape(s),s),"intrinsic type read");checks+=16;shapeChecks+=16;events++;t+=gap}
 const eventMatrixProducts=matrixProducts,eventMatrixVectorProducts=matrixVectorProducts;
 const B=[[1n,0n,0n,0n],[1n,1n,0n,0n],[1n,1n,1n,0n],[0n,0n,1n,1n]],full=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>B[i>>2][j>>2]*L[i%4][j%4]));
 function fp(n){let P=id(16),Q=full;while(n){if(n&1n)P=mm(P,Q);n>>=1n;if(n)Q=mm(Q,Q)}return P}
 let longChecks=0;for(let n of [0n,1n,2n,3n,30n,1080n,500000n,1000000000000n,(1n<<63n)-1n]){let v=jump(s,n).flat(),u=mv(fp(n),s.flat());check(eq(v,u),"full operator");longChecks+=16}
 let pulseChecks=0;for(let k=0;k<64;k++){let target=Array.from({length:4},rv),[m,a,b,c]=target;
 let u=sum(a,scale(m,-1n)),v=sum(b,scale(m,-1n)),p4=sum(c,scale(u,3n),scale(v,-2n)),p3=sum(v,scale(u,-2n),scale(p4,-3n)),p2=sum(u,scale(p3,-2n),scale(p4,-3n)),p1=sum(m,scale(p2,-1n),scale(p3,-1n),scale(p4,-1n));
 let got=[sum(p1,p2,p3,p4),sum(p1,scale(p2,2n),scale(p3,3n),scale(p4,4n)),sum(p1,scale(p2,3n),scale(p3,6n),scale(p4,10n)),sum(p2,scale(p3,4n),scale(p4,10n))];check(same(got,target),"pulse target");pulseChecks+=16}
 out.push({modulus:String(modulus),explicitTicks:limit,events,checks,shapeChecks,longChecks,pulseChecks,eventMatrixProducts,eventMatrixVectorProducts,retainedMomentScalars:16});
}
console.log(JSON.stringify(out,null,2));