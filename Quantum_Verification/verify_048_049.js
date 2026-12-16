// Node.js: exact small integer verification of 048–049.
const N=240,ix=(b,p,d,n)=>120*b+60*p+30*d+n,lab=Array.from({length:N},(_,i)=>[Math.floor(i/120),Math.floor(i/60)%2,Math.floor(i/30)%2,i%30]),c=(p,d)=>d?(p?1:2):0,enc=v=>lab.map(([b,p])=>v[2*p+b]),r=v=>[-v[1],v[0],v[3],-v[2]],add=(a,b,k=1)=>a.map((x,i)=>x+k*b[i]),sc=(a,k)=>a.map(x=>k*x),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),eq=(a,b)=>a.every((x,i)=>x===b[i]),check=(x,m)=>{if(!x)throw Error(m)},read=v=>Array.from({length:4},(_,k)=>v.reduce((s,x,i)=>2*lab[i][1]+lab[i][0]===k?s+x:s,0)),P=v=>enc(read(v)),Q=v=>add(sc(v,60),P(v),-1),S=(v,inv=false)=>lab.map(([b,p,d,n],i)=>n%5===c(p,d)?(inv?-1:1)*(p?-1:1)*(b?1:-1)*v[ix(b^1,p,d,n)]:v[i]),F=(v,j)=>lab.map(([b,p,d,n],i)=>((n+j)%5===c(p,d)?4:-1)*v[2*p+b]),Ft=(w,j)=>read(w.map((x,i)=>{let [b,p,d,n]=lab[i];return ((n+j)%5===c(p,d)?4:-1)*x})),shift=(w,a,b)=>{let o=Array(N).fill(0);for(let i=0;i<N;i++){let [k,p,d,n]=lab[i];o[ix(k,p,d,(n+(k?b:a))%30)]=w[i]}return o};
let tests=0,gram=0,slips=0,branches=0;
for(let v of [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[3,-2,5,7]]){let x=enc(v),a=add(sc(v,4),r(v)),f=F(add(r(v),v,-1),0);
check(eq(P(S(x)),sc(enc(a),12))&&eq(Q(S(x)),sc(f,12)),"first");
check(eq(P(S(f,true)),sc(x,96)),"reset");let g=Q(S(f,true));check(eq(P(S(g)),sc(enc(a),-1152)),"retry success");
check(eq(Q(S(g)),sc(f,2448)),"retry fail");tests+=5;
for(let k=0;k<5;k++)for(let j=0;j<5;j++){check(eq(Ft(F(v,k),j),sc(v,j===k?240:-60)),"pattern gram");gram++}
for(let n=0;n<30;n++){let w=shift(f,n,n);check(eq(w,F(add(r(v),v,-1),(5-n%5)%5)),"shift");slips++;for(let j=0;j<5;j++){let y=Ft(w,j);check(eq(y,sc(add(r(v),v,-1),j===(5-n%5)%5?240:-60)),"branch");branches++}}
}
let diag=Array.from({length:4},(_,i)=>{let v=Array.from({length:4},(_,j)=>i===j?1:0);return Ft(shift(F(v,0),0,1),0)[i]});check(eq(diag,[240,-60,240,-60]),"independent negative");
console.log(JSON.stringify({tests,gram,slips,branches,diag},null,2));
