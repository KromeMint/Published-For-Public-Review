// Node.js exact integer certificate for 046–047.
const N=240,ix=(b,p,d,n)=>120*b+60*p+30*d+n,labels=Array.from({length:N},(_,i)=>[Math.floor(i/120),Math.floor(i/60)%2,Math.floor(i/30)%2,i%30]),c=(p,d)=>d?(p?1:2):0,zero=()=>Array(N).fill(0),eq=(a,b)=>a.every((x,i)=>x===b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),check=(x,m)=>{if(!x)throw Error(m)},enc=v=>labels.map(([b,p])=>v[2*p+b]),read=v=>Array.from({length:4},(_,k)=>v.reduce((s,x,i)=>2*labels[i][1]+labels[i][0]===k?s+x:s,0)),shift=(v,a,b)=>{let w=zero();for(let i=0;i<N;i++){let [k,p,d,n]=labels[i];w[ix(k,p,d,(n+(k?b:a))%30)]=v[i]}return w},rot=(v,j)=>{let w=v.slice();for(let p=0;p<2;p++)for(let d=0;d<2;d++)for(let n=0;n<30;n++)if((n+j)%5===c(p,d)){let a=ix(0,p,d,n),b=ix(1,p,d,n),s=p?-1:1;w[a]=-s*v[b];w[b]=s*v[a]}return w},logical=v=>[-v[1],v[0],v[3],-v[2]],seeds=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?1:0));
let sweep=0,leak=[],post=0,forward=0,had=0;
for(let v of [...seeds,[3,-2,5,7]]){let w=enc(v);let norm=dot(w,w);for(let j=0;j<5;j++){w=rot(w,j);let sums=read(w),k=j+1;check(eq(sums,v.map((x,i)=>12*((5-k)*x+k*logical(v)[i]))),"sweep compression");check(dot(w,w)===norm,"norm");check(60*norm-dot(sums,sums)===norm*60*2*k*(5-k)/25,"leakage");sweep++;if(v===seeds[0])leak.push(2*k*(5-k)/25)}
check(eq(w,enc(logical(v))),"end");
let t=rot(enc(v),0),s=read(t);check(eq(s,v.map((x,i)=>12*(4*x+logical(v)[i]))),"postselect");check(dot(s,s)===144*17*dot(v,v),"success");post++;
let phys=enc(v);for(let j=0;j<5;j++)phys=shift(rot(phys,0),1,1);check(eq(phys,enc(logical(v))),"moving schedule");forward++;
let a=enc(v),h=a.map((x,i)=>{let [b,p,d,n]=labels[i];return (p?-x:x)+a[ix(b,p^1,d,n)]});check(eq(h,enc([v[0]+v[2],v[1]+v[3],v[0]-v[2],v[1]-v[3]]))&&dot(h,h)===2*dot(a,a),"Hadamard");had++;
}
const rbar=v=>labels.map(([b,p,d,n])=>(p?-1:1)*(b?1:-1)*v[ix(b^1,p,d,n)]);
let sumChecks=0,gramChecks=0;
for(let i=0;i<N;i++){let v=zero();v[i]=1;let s=zero();for(let j=0;j<5;j++){let w=rot(v,j);s=s.map((x,k)=>x+w[k])}let r=rbar(v);check(eq(s,v.map((x,k)=>4*x+r[k])),"five-mask sum");sumChecks++;let rs=rbar(s);check(eq(s.map((x,k)=>4*x-rs[k]),v.map(x=>17*x)),"scaled Gram");gramChecks++}
let v=enc([1,0,0,0]);let w=rot(v,0);w=shift(w,0,1);for(let j=1;j<5;j++)w=rot(w,j);const ideal=enc([0,1,0,0]);let sums=read(w);check(!eq(w,ideal)&&eq(sums,[-12,48,0,0])&&dot(w,w)===60,"slip negative");
console.log(JSON.stringify({sweep,leak,post,forward,had,sumChecks,gramChecks,slipExample:{norm:dot(w,w),overlap:dot(w,ideal),orbitSums:sums,invariantSquaredNumerator:dot(sums,sums),denominator:60*dot(w,w)}},null,2));
