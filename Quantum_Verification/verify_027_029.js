// Exact integer golden-pair checks. Run with Node.js.
function verify(){
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),assert=(x,m)=>{if(!x)throw Error(m)};
const labels=[];for(let p=0;p<2;p++)for(let d=0;d<2;d++)for(let f=0;f<5;f++)for(let t=0;t<3;t++)for(let e=0;e<2;e++)labels.push([p,d,f,t,e]);
const xd=([p,d,f,t,e])=>[p,d^1,f,t,e], xe=([p,d,f,t,e])=>[p,d,f,t,e^1], xr=([p,d,f,t,e])=>[p,d,f===4?4:f^1,t,e], cd=([p,d,f,t,e])=>d?xr([p,d,f,t,e]):[p,d,f,t,e], cr=([p,d,f,t,e])=>f!==4&&(f%2)?xd([p,d,f,t,e]):[p,d,f,t,e];
let checks=0;for(const l of labels){const active=l[2]!==4;assert(eq(xr(xr(l)),l)&&eq(cd(cd(l)),l)&&eq(cr(cr(l)),l),"inverse");assert(eq(xr(xd(l)),xd(xr(l)))&&eq(xr(xe(l)),xe(xr(l))),"independent");if(active){assert(eq(cd(cr(cd(l))),[l[0],l[2]%2,l[2]-l[2]%2+l[1],l[3],l[4]]),"swap");checks++}else assert(eq(cd(l),l)&&eq(cr(l),l),"spectator")}
const z=[0,0],one=[1,0],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],sc=(a,n)=>a.map(x=>x*n),sum=a=>a.reduce(add,z);
const N=8, M=(f)=>Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>f(i,j))),I=M((i,j)=>i===j?one:z),tr=a=>M((i,j)=>a[j][i]),mm=(a,b)=>M((i,j)=>sum(a[i].map((x,k)=>mul(x,b[k][j])))),scale=(a,n)=>M((i,j)=>sc(a[i][j],n)),plus=(a,b)=>M((i,j)=>add(a[i][j],b[i][j]));
const X=bit=>M((i,j)=>i===(j^bit)?one:z),Z=bit=>M((i,j)=>i===j?(j&bit?[-1,0]:one):z),J=mm(X(1),Z(1));
const H=bit=>mm(plus(I,J),plus(X(bit),Z(bit)));
const P=bit=>M((i,j)=>j&bit?add(i===j?[-1,2]:z,sc(J[i][j],2)):i===j?[3,0]:z);
const cnot=M((i,j)=>i===(j&4?j^2:j)?one:z);
for(const bit of [2,4]){let h=H(bit),p=P(bit);assert(eq(mm(tr(h),h),scale(I,4)),"H norm");assert(eq(mm(h,h),scale(J,4)),"H square");assert(eq(mm(mm(h,Z(bit)),tr(h)),scale(X(bit),4)),"H conjugation");assert(eq(mm(tr(p),p),scale(I,9)),"phase norm");assert(eq(mm(p,J),mm(J,p)),"complex linear");}
assert(eq(mm(cnot,cnot),I)&&eq(mm(cnot,J),mm(J,cnot)),"CNOT");assert(eq(mm(mm(cnot,Z(2)),cnot),mm(Z(2),Z(4))),"ZZ conjugation");
const a=[1,1],tau=[2,-1],norm=add(mul(a,a),one),base=add(one,mul(tau,tau));
assert(eq(mul(norm,base),[9,0]),"golden normalization");
const phase=[add(a,[-1,0]),add(a,one)],st=[one,tau,tau,[-1,0]],v=st.flatMap(x=>phase.map(y=>mul(x,y)));
assert(eq(sum(v.map(x=>mul(x,x))),[36,0]),"prepared norm");
return {addressLabels:labels.length,active:checks,spectators:24,blocks:12,phase:[-1,2],phaseImaginary:2,denominator:3,preparedStateNumerators:v,preparedDenominator:6};
}
console.log(JSON.stringify(verify(),null,2));
