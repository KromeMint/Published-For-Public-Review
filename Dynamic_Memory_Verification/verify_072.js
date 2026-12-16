// Dynamic Memory IV: forward-only lazy moment evolution in the native 5x3x2 chart.
const check=(b,m)=>{if(!b)throw Error(m)},L=[[0,0,-1,-1],[0,0,-1,-2],[1,1,0,1],[1,2,1,1]],D=16,len=d=>(30**(d+1)-1)/29;
let seed=20261216;function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
function run(mod,depth,T,dense){
 const n=len(depth),inner=len(depth-1),red=x=>(x%mod+mod)%mod,zero=()=>Array(D).fill(0),eq=(a,b)=>a.every((x,i)=>x===b[i]),sum=(a,b,s=1)=>a.map((x,i)=>red(x+s*b[i])),vec=()=>Array.from({length:D},()=>rnd()%mod);
 let count={jumpCalls:0,zeroGaps:0,oneGaps:0,matrixProducts:0,matrixVectorProducts:0,momentScales:0,chartWrites:0,chartReads:0,observationCorrections:0,observationAdvances:0};
 const id=()=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>+(i===j)));
 function mm(a,b){count.matrixProducts++;return a.map(r=>r.map((_,j)=>red(r.reduce((s,x,k)=>s+x*b[k][j],0))))}
 function mv(P,v){count.matrixVectorProducts++;return P.map(r=>red(r.reduce((s,x,k)=>s+x*v[k],0)))}
 function step(s){let out=[];for(let i=0;i<4;i++){let v=Array.from({length:4},(_,j)=>i===0?s[j]:i===1?red(s[j]+s[4+j]):i===2?red(s[j]+s[4+j]+s[8+j]):red(s[8+j]+s[12+j]));let [a,b,c,d]=v;out.push(red(-c-d),red(-c-2*d),red(a+b+d),red(a+2*b+c+d))}return out}
 function jump(s,k){count.jumpCalls++;if(!k){count.zeroGaps++;return s}if(k===1){count.oneGaps++;return step(s)}
  let P=id(),Q=L,b=k;while(b){if(b%2)P=mm(P,Q);b=Math.floor(b/2);if(b)Q=mm(Q,Q)}
  let a=BigInt(k),c2=Number(a*(a+1n)/2n%BigInt(mod)),d2=Number(a*(a-1n)/2n%BigInt(mod)),c3=Number((a+1n)*a*(a-1n)/6n%BigInt(mod)),r=k%mod;
  count.momentScales+=6*4;
  let y=[s.slice(0,4),[],[],[]];for(let j=0;j<4;j++){let m=s[j],u=s[4+j],v=s[8+j],w=s[12+j];y[1].push(red(u+r*m));y[2].push(red(v+r*u+c2*m));y[3].push(red(w+r*v+d2*u+c3*m))}
  return y.flatMap(v=>mv(P,v))}
 let ref=Array.from({length:n},vec),chart=new Uint16Array(D*n),stamp=new Uint32Array(n);
 function store(i,v,t){chart.set(v,i*D);stamp[i]=t}
 function read(i,t){count.chartReads++;check(t>=stamp[i],"forward only");return jump(Array.from(chart.subarray(i*D,(i+1)*D)),t-stamp[i])}
 function delta(i,v,s,t){store(i,sum(read(i,t),v,s),t);count.chartWrites++}
 store(0,ref[0],0);
 for(let p=0;p<inner;p++){let o=1+30*p,child=ref.slice(o,o+30),total=child.reduce((a,v)=>sum(a,v),zero());store(o,sum(ref[p],total,-1),0);
 for(let f=0;f<5;f++){if(f<4)store(o+1+f,child.slice(6*f,6*f+6).reduce((a,v)=>sum(a,v),zero()),0);
 for(let a=0;a<3;a++){if(a<2)store(o+5+2*f+a,sum(child[6*f+2*a],child[6*f+2*a+1]),0);store(o+15+3*f+a,child[6*f+2*a],0)}}}
 function get(i,t){let path=[];while(i){path.push((i-1)%30);i=Math.floor((i-1)/30)}let p=0,v=read(0,t);
 for(let j of path.reverse()){let o=1+30*p,f=Math.floor(j/6),a=Math.floor(j%6/2),sign=j%2;
 let S=read(o+15+3*f+a,t);if(!sign)v=S;else{let A;if(a<2)A=read(o+5+2*f+a,t);else{let F;if(f<4)F=read(o+1+f,t);else{F=sum(v,read(o,t),-1);for(let k=0;k<4;k++)F=sum(F,read(o+1+k,t),-1)}A=sum(sum(F,read(o+5+2*f,t),-1),read(o+6+2*f,t),-1)}v=sum(A,S,-1)}p=o+j}return v}
 function write(i,v,t){if(!i)delta(0,v,1,t);else{let p=Math.floor((i-1)/30),j=(i-1)%30,o=1+30*p,f=Math.floor(j/6),a=Math.floor(j%6/2);delta(o,v,-1,t);if(f<4)delta(o+1+f,v,1,t);if(a<2)delta(o+5+2*f+a,v,1,t);if(!(j%2))delta(o+15+3*f+a,v,1,t)}if(i<inner)delta(1+30*i,v,1,t)}
 // An independently acquired payload or immediate-child total is a linear observation.
 // Advance lazily using the same common process; only known affected writes are applied.
 let obs=[];for(let i=0;i<Math.min(n,32);i++)obs.push({node:i,child:false,take:1+Math.floor(i*(T-1)/32),v:null,t:0});for(let i=0;i<Math.min(inner,8);i++)obs.push({node:i,child:true,take:1+Math.floor(i*(T-1)/8),v:null,t:0});
 function observe(o,t){return o.child?sum(get(o.node,t),read(1+30*o.node,t),-1):get(o.node,t)}
 function refObs(o){return o.child?ref.slice(1+30*o.node,31+30*o.node).reduce((a,v)=>sum(a,v),zero()):ref[o.node]}
 function advanceObs(o,t){count.observationAdvances++;o.v=jump(o.v,t-o.t);o.t=t}
 let localChecks=0,writeEvents=0,refSteps=0;for(let t=1;t<=T;t++){ref=ref.map(step);refSteps+=n;
 for(let o of obs)if(t===o.take){o.v=observe(o,t);o.t=t;check(eq(o.v,refObs(o)),"acquisition");localChecks+=D}
 let targets=dense?Array.from({length:n},(_,i)=>i):t%8===0?[rnd()%n,0,rnd()%inner,rnd()%n]:[];
 for(let i of targets){let v=zero();for(let j=0;j<4;j++)v[j]=rnd()%mod;write(i,v,t);ref[i]=sum(ref[i],v);writeEvents++;
 for(let o of obs)if(o.v!==null&&(o.child?i>0&&Math.floor((i-1)/30)===o.node:i===o.node)){advanceObs(o,t);o.v=sum(o.v,v);count.observationCorrections++}}
 if(dense||t%16===0){let ids=dense?Array.from({length:n},(_,i)=>i):[0,rnd()%n,rnd()%inner,rnd()%n];for(let i of ids){check(eq(get(i,t),ref[i]),"live field");localChecks+=D}}
 }
 const beforeFinal={...count};let fullChecks=0;for(let i=0;i<n;i++){check(eq(get(i,T),ref[i]),"final field");fullChecks+=D}
 let obsChecks=0;for(let o of obs){check(o.v!==null,"sample");advanceObs(o,T);check(eq(o.v,refObs(o)),"live observation");obsChecks+=D}
 return {mod,depth,T,dense,n,refSteps,writeEvents,localChecks,fullChecks,obsChecks,payloadBytes:chart.byteLength,stampBytes:stamp.byteLength,observationSlots:obs.length,observationValueBytes:obs.length*D*2,observationStampBytes:obs.length*4,beforeFinal,counts:count}
}
let results=[];for(let m of [2,30,65521]){results.push(run(m,2,256,false));results.push(run(m,1,64,true))}
console.log(JSON.stringify(results,null,2));