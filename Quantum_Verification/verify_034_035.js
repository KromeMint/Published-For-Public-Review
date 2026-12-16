// Node.js exact small integer golden-pair geometry.
function audit(){
const Z=[0,0],I=[1,0],P=[0,1],M=[-1,1],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],sc=(a,n)=>a.map(x=>x*n),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),sum=a=>a.reduce(add,Z),dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),sig=a=>[a[0]+a[1],-a[1]],check=(x,m)=>{if(!x)throw Error(m)},key=JSON.stringify,div=(a,n)=>{check(a.every(x=>x%n===0),"division");return sc(a,1/n)},perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]];
const V=new Map(),put=q=>V.set(key(q),q);for(let i=0;i<4;i++)for(let s of [-1,1])put(Array.from({length:4},(_,j)=>i===j?[2*s,0]:Z));for(let n=0;n<16;n++)put(Array.from({length:4},(_,j)=>[(n>>j&1)?1:-1,0]));for(const p of perms([0,1,2,3])){if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2)continue;for(let n=0;n<8;n++){let a=[Z,...[I,P,M].map((x,j)=>sc(x,(n>>j&1)?1:-1))];put(p.map(i=>a[i]))}}
const conj=q=>[q[0],...q.slice(1).map(neg)],plus=(a,b)=>a.map((x,i)=>add(x,b[i])),minus=(a,b)=>plus(a,b.map(neg)),one=[[2,0],Z,Z,Z],qm=(a,b)=>{let [w,x,y,z]=a,[t,u,v,s]=b;return [dot([w,neg(x),neg(y),neg(z)],b),dot([w,x,y,neg(z)],[u,t,s,v]),dot([w,neg(x),y,z],[v,s,t,u]),dot([w,x,neg(y),z],[s,v,u,t])].map(x=>div(x,2))};
check(V.size===120,"size");const order=new Map(),power=new Map();let oc={};for(const w of V.values()){let v=one,ls=[one];for(let n=1;n<=10;n++){v=qm(w,v);ls.push(v);if(eq(v,one)){order.set(key(w),n);oc[n]=(oc[n]||0)+1;break}}check(order.has(key(w)),"order");power.set(key(w),ls)}
let native={},paired={},local=0,reuse=0,eraser=0;const inc=(m,k)=>m[k]=(m[k]||0)+1;
for(const q of V.values())for(const r of V.values()){
let d=dot(q,r),pd=add(d,sig(d));inc(native,key(d));inc(paired,key(pd));let u=plus(q,r),v=minus(q,r);check(eq(dot(u,v),Z),"orthogonal record comparatives");check(eq(dot(u,u),add([8,0],sc(d,2)))&&eq(dot(v,v),add([8,0],sc(d,-2))),"sum difference norms");
for(let eps of [1,-1]){let t=eps===1?r:r.map(neg);let a=plus(q,t),b=minus(q,t);check(eq(add(dot(a,a),dot(b,b)),[16,0]),"fringe norm");check(eq(dot(a,a),add([8,0],sc(d,2*eps))),"fringe sign");eraser++}
let w=qm(r,conj(q));check(eq(qm(w,q),r),"marker prep");let ls=power.get(key(w)),n=order.get(key(w));for(let k=0;k<=n;k++){let a=qm(ls[k],q);check(eq(dot(q,a),sc(ls[k][0],2)),"reuse scalar");reuse++}check(eq(qm(ls[n],q),q),"revival");local++;
}
return {nativeDotNumeratorsOver4:native,pairedDotNumeratorsOver8:paired,relativeOrderCounts:oc,pairs:local,eraserChecks:eraser,reuseChecks:reuse}
}
console.log(JSON.stringify(audit(),null,2));
