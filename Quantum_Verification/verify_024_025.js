// Standard Node.js. All coordinate arithmetic uses small exact integer pairs.
function verify(){
 const Z=[0,0],I=[1,0],P=[0,1],M=[-1,1];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],scale=(a,n)=>a.map(x=>x*n),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),sum=a=>a.reduce(add,Z),dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),key=JSON.stringify;
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const div=(a,n)=>{assert(a.every(x=>x%n===0),"nonintegral divide");return scale(a,1/n)};
 const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]];
 const V=new Map();const put=q=>V.set(key(q),q);
 for(let i=0;i<4;i++)for(let s of [-1,1])put(Array.from({length:4},(_,j)=>j===i?[2*s,0]:Z));
 for(let n=0;n<16;n++)put(Array.from({length:4},(_,j)=>[(n>>j&1)?1:-1,0]));
 for(const p of perms([0,1,2,3])){
  if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2)continue;
  for(let n=0;n<8;n++){let a=[Z,...[I,P,M].map((x,j)=>scale(x,(n>>j&1)?1:-1))];put(p.map(i=>a[i]))}
 }
 const conj=q=>[q[0],...q.slice(1).map(neg)],minus=q=>q.map(neg);
 function qm(a,b){let [w,x,y,z]=a,[t,u,v,s]=b;return [dot([w,neg(x),neg(y),neg(z)],b),dot([w,x,y,neg(z)],[u,t,s,v]),dot([w,neg(x),y,z],[v,s,t,u]),dot([w,x,neg(y),z],[s,v,u,t])].map(x=>div(x,2))}
 const g=[neg(P),Z,I,M],h=[I,I,I,I],T=q=>qm(qm(g,q),h);
 const A=[Z,Z,scale(I,2),scale(M,2)],B=[Z,scale(I,2),scale(I,2),scale(I,2)];
 const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
 function O(q){let v=qm(qm(conj(q),A),q),c=cross(v.slice(1),B.slice(1)),n=dot(c,c);
  let factor=eq(n,[64,0])?I:eq(n,[128,-64])?P:null;
  assert(factor!==null,"cross norm "+key(n));let u=[Z,...c.map(x=>div(mul(x,factor),4))];assert(eq(dot(u,u),[4,0]),"u norm");return qm(q,u)}
 assert(V.size===120,"carrier");
 for(const q of V.values()){let o=O(q);assert(V.has(key(o))&&eq(O(o),q)&&eq(dot(q,o),Z),"orth involution");assert(eq(O(T(q)),T(o))&&eq(O(minus(q)),minus(o)),"commutation")}
 const a0=[[-2,0],Z,Z,Z],a1=[Z,Z,[-2,0],Z];let labels=new Map();
 for(let p=0;p<2;p++)for(let b=0;b<2;b++){let q=[a0,a1][p];if(b)q=O(q);let anchor=q;
  for(let n=0;n<30;n++){assert(!labels.has(key(q)),"duplicate address");labels.set(key(q),[p,b,n%5,n%3,n%2]);q=T(q)}
  assert(eq(q,anchor),"clock closure")
 }
 assert(labels.size===120,"coverage");function power(q,k){for(let i=0;i<k;i++)q=T(q);return q}
 for(let q of V.values()){let [p,b,f,t,e]=labels.get(key(q));for(let [v,l] of [[O(q),[p,b^1,f,t,e]],[power(q,6),[p,b,(f+1)%5,t,e]],[power(q,10),[p,b,f,(t+1)%3,e]],[power(q,15),[p,b,f,t,e^1]]])assert(eq(labels.get(key(v)),l),"digit action")}
 const tau=[2,-1],state=[I,tau,tau,neg(I)],norm=dot(state,state),X=(v,b)=>v.map((_,i)=>v[i^(b?1:2)]),D=(v,b)=>v.map((a,i)=>i&(b?1:2)?neg(a):a);
 let checks=0;for(let i=0;i<4;i++){let u=Array.from({length:4},(_,j)=>i===j?I:Z);
  for(let A of [X,D])for(let B of [X,D]){assert(eq(A(B(u,1),0),B(A(u,0),1)),"cross commute");checks++}
  for(let b=0;b<2;b++)assert(eq(X(D(u,b),b),D(X(u,b),b).map(neg)),"anticommute")}
 const vals=[dot(state,D(D(state,1),0)),dot(state,D(X(state,1),0)),dot(state,X(D(state,1),0)),dot(state,X(X(state,1),0))];let num=sub(sum(vals.slice(0,3)),vals[3]);
 assert(eq(scale(num,3),mul([2,4],norm)),"CHSH ratio");
 let marg=0;for(let F of [X,D])for(let G of [X,D]){let weights=[];
  for(let a of [-1,1])for(let b of [-1,1]){let v=state.map((x,i)=>sum([x,scale(F(state,0)[i],a),scale(G(state,1)[i],b),scale(F(G(state,1),0)[i],a*b)]));weights.push(dot(v,v))}
  assert(eq(sum(weights),scale(norm,16)),"normalization");
  for(let a=0;a<2;a++){let v=state.map((x,i)=>add(x,scale(F(state,0)[i],a?1:-1)));assert(eq(add(weights[2*a],weights[2*a+1]),scale(dot(v,v),4)),"first marginal");marg++}
  for(let b=0;b<2;b++){let v=state.map((x,i)=>add(x,scale(G(state,1)[i],b?1:-1)));assert(eq(add(weights[b],weights[2+b]),scale(dot(v,v),4)),"second marginal");marg++}
 }
 return {vertices:V.size,addresses:labels.size,digitChecks:480,crossCommutations:checks,marginalChecks:marg,norm,numerator:num,correlatorNumerators:vals,CHSH:(2+4*(1+Math.sqrt(5))/2)/3};
}
console.log(JSON.stringify(verify(),null,2));
