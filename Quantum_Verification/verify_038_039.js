// Node.js: exact integer certificate for 038–039.
const check=(x,m)=>{if(!x)throw Error(m)},gs=["XZZXI","IXZZX","XIXZZ","ZXIXZ"];
const pa=(w,v)=>{let o=Array(32).fill(0);for(let i=0;i<32;i++){let j=i,s=1;for(let k=0;k<5;k++){let b=1<<(4-k);if(w[k]==="X")j^=b;if(w[k]==="Z"&&(i&b))s=-s}o[j]+=s*v[i]}return o};
const c=k=>gs.reduce((v,w)=>{let a=pa(w,v);return v.map((x,i)=>x+a[i])},Array.from({length:32},(_,i)=>i===k?1:0));
const ix=(p,d,f,t)=>((p*2+d)*5+f)*3+t;
const ls=Array.from({length:60},(_,i)=>[i>=30?1:0,Math.floor(i/15)%2,Math.floor(i/3)%5,i%3]);
const vec=[c(0),c(31)].map(a=>{let u=Array(60).fill(0);for(let j=0;j<32;j++)u[ix(j>>4,j>>3&1,j>>1&3,j&1)]=a[j];return u});
const shift=(u,l)=>{let o=Array(60).fill(0);for(let i=0;i<60;i++){let [p,d,f,t]=ls[i];o[ix(p^l[0],d^l[1],(f+l[2])%5,(t+l[3])%3)]=u[i]}return o};
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),comp=l=>vec.flatMap(a=>vec.map(b=>dot(a,shift(b,l))));
const diff=(a,b)=>[a[0]^b[0],a[1]^b[1],(a[2]-b[2]+5)%5,(a[3]-b[3]+3)%3],ok=l=>{let [a,b,c,d]=comp(l);return a===d&&b===0&&c===0};
const census={};for(let l of ls){let k=comp(l).join(",");census[k]=(census[k]||0)+1}
check(census["16,0,0,16"]===1&&census["0,0,0,0"]===27&&ls.filter(ok).length===28,"compression");
check(comp([0,0,1,1]).join(",")==="0,-2,2,0","mixed shift");
const sets={all:ls,clock:ls.filter(l=>l[0]===0&&l[1]===0),clockOrth:ls.filter(l=>l[0]===0)};
let maxima={};for(let [name,arr] of Object.entries(sets)){
 let adj=arr.map(a=>new Set(arr.map((b,i)=>ok(diff(a,b))&&a!==b?i:-1).filter(i=>i>=0))),best=[0],nodes=0;
 function dfs(s,a){nodes++;if(s.length>best.length)best=s;if(s.length+a.length<=best.length)return;while(a.length&&s.length+a.length>best.length){let j=a.shift();dfs([...s,j],a.filter(k=>adj[j].has(k)))}}
 dfs([0],[...adj[0]]);maxima[name]={max:best.length,words:best.map(i=>arr[i]),nodes}
}
check(maxima.all.max===12&&maxima.clock.max===5&&maxima.clockOrth.max===6,"maxima");
const E=ls.filter(l=>l[2]===0),b=E.flatMap(l=>vec.map(v=>shift(v,l)));let grams=0;
for(let i=0;i<b.length;i++)for(let j=0;j<b.length;j++){check(dot(b[i],b[j])===(i===j?16:0),"Gram");grams++}
check(dot(vec[0],vec[1])===0&&vec.every(v=>dot(v,v)===16),"phase counterexample");
for(let v of vec)for(let t of [0,1])check(v.filter((x,i)=>x!==0&&ls[i][3]===t).length===8,"leakage");
const anti=(a,b)=>[...a].reduce((s,c,i)=>s^(c!=="I"&&b[i]!=="I"&&c!==b[i]?1:0),0),sy=w=>gs.map(g=>anti(w,g)).join("");
const prod=(a,b)=>[...a].map((c,i)=>c==="I"?b[i]:b[i]==="I"?c:c===b[i]?"I":[..."XYZ"].find(x=>x!==c&&x!==b[i])).join("");
const singles=["IIIII"];for(let i=0;i<5;i++)for(let c of "XYZ")singles.push("I".repeat(i)+c+"I".repeat(4-i));
const lookup=new Map(singles.map(w=>[sy(w),w]));let count={},logical={};
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let a of "XYZ")for(let b of "XYZ"){
 let w=Array(5).fill("I");w[i]=a;w[j]=b;w=w.join("");let s=sy(w),r=prod(lookup.get(s),w),l=["I","X","Z","Y"][anti(r,"ZZZZZ")+2*anti(r,"XXXXX")];
 count[s]=(count[s]||0)+1;logical[l]=(logical[l]||0)+1;
}
check(Object.keys(count).length===15&&!count["0000"]&&Object.values(count).every(x=>x===6),"weight two");
check(logical.X===30&&logical.Y===30&&logical.Z===30&&!logical.I,"residual");
console.log(JSON.stringify({census,maxima,grams,weightTwoSyndromes:count,logicalResiduals:logical},null,2));
