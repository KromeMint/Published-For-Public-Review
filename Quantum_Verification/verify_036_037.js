// Node.js: native golden geometry and exact five-qubit code certificate.
function verify(){
const Z=[0,0],I=[1,0],P=[0,1],M=[-1,1],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>a.map(x=>-x),mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],sc=(a,n)=>a.map(x=>x*n),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),sum=a=>a.reduce(add,Z),dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),key=JSON.stringify,check=(x,m)=>{if(!x)throw Error(m)},div=(a,n)=>{check(a.every(x=>x%n===0),"division");return sc(a,1/n)};
const qm=(a,b)=>{let [w,x,y,z]=a,[t,u,v,s]=b;return [dot([w,neg(x),neg(y),neg(z)],b),dot([w,x,y,neg(z)],[u,t,s,v]),dot([w,neg(x),y,z],[v,s,t,u]),dot([w,x,neg(y),z],[s,v,u,t])].map(x=>div(x,2))};
const conj=q=>[q[0],...q.slice(1).map(neg)],cross=(a,b)=>[add(mul(a[1],b[2]),neg(mul(a[2],b[1]))),add(mul(a[2],b[0]),neg(mul(a[0],b[2]))),add(mul(a[0],b[1]),neg(mul(a[1],b[0])))];
const g=[neg(P),Z,I,M],h=[I,I,I,I],T=q=>qm(qm(g,q),h),A=[Z,Z,sc(I,2),sc(M,2)],B=[Z,sc(I,2),sc(I,2),sc(I,2)];
function O(q){let v=qm(qm(conj(q),A),q),c=cross(v.slice(1),B.slice(1)),n=dot(c,c);let factor=eq(n,[64,0])?I:eq(n,[128,-64])?P:null;check(factor,"cross");return qm(q,[Z,...c.map(x=>div(mul(x,factor),4))])}
let anchors=[[[-2,0],Z,Z,Z],[Z,Z,[-2,0],Z]],labs=new Map();for(let p=0;p<2;p++)for(let d=0;d<2;d++){let q=d?O(anchors[p]):anchors[p];for(let n=0;n<30;n++){labs.set(key([p,d,n%5,n%3,n%2]),q);q=T(q)}}
check(labs.size===120&&new Set([...labs.values()].map(key)).size===120,"label");
let shifts=0,crosses=0;const one=[[2,0],Z,Z,Z];function pow(a,n){let b=one;for(let i=0;i<n;i++)b=qm(a,b);return b}
let rotors=[];for(let d=0;d<2;d++)for(let p=0;p<2;p++){let a=d?O(anchors[p]):anchors[p],b=d?O(anchors[p^1]):anchors[p^1];rotors.push({d,p,rotor:qm(b,conj(a))})}
for(const [k,q] of labs){let [p,d,f,t,e]=JSON.parse(k);let a=rotors.find(x=>x.d===d&&x.p===p).rotor,gn=pow(g,f);let rotor=qm(qm(gn,a),conj(gn));check(eq(qm(rotor,q),labs.get(key([p^1,d,f,t,e]))),"cross component");crosses++;if(f===4||t===2)continue;for(let [i,k] of [[2,1],[2,2],[3,1]]){let l=[p,d,f,t,e],old=l[i];l[i]^=k;let stride=i===2?6*((l[i]-old+5)%5):10*((l[i]-old+3)%3);let out=q;for(let j=0;j<stride;j++)out=T(out);check(eq(out,labs.get(key(l))),"clock bit");shifts++}}
const gens=["XZZXI","IXZZX","XIXZZ","ZXIXZ"];const pauli=(word,v)=>{let out=Array(64).fill(0);for(let j=0;j<32;j++){let k=j,s=1,im=0;for(let i=0;i<5;i++){let b=1<<(4-i),bit=!!(j&b),c=word[i];if((c==="Z"||c==="Y")&&bit)s=-s;if(c==="X"||c==="Y")k^=b;if(c==="Y")im++}for(let e=0;e<2;e++){let phase=(im+e)%4,sign=phase>=2?-s:s;out[2*k+phase%2]+=sign*v[2*j+e]}}return out};
const plus=(a,b,s=1)=>a.map((x,i)=>x+s*b[i]),inner=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),basis=(j,e=0)=>Array.from({length:64},(_,i)=>i===2*j+e?1:0),project=(v,syn)=>gens.reduce((a,g,i)=>plus(a,pauli(g,a),syn[i]==="1"?-1:1),v);
const synd=w=>gens.map(g=>[...w].reduce((s,c,i)=>s^(c!=="I"&&g[i]!=="I"&&c!==g[i]?1:0),0)).join("");
const errors=["IIIII"];for(let i=0;i<5;i++)for(let c of "XYZ")errors.push("IIIII".slice(0,i)+c+"IIIII".slice(i+1));let table=errors.map(w=>[w,synd(w)]);check(new Set(table.map(a=>a[1])).size===16,"syndrome");
let c0=project(basis(0),"0000"),c1=project(basis(31),"0000");check(inner(c0,c0)===16&&inner(c1,c1)===16&&inner(c0,c1)===0,"code norm");check(eq(pauli("XXXXX",c0),c1),"logical X");
const vectors=errors.flatMap(w=>[pauli(w,c0),pauli(w,c1)]);let gram=0;for(let i=0;i<32;i++)for(let j=0;j<32;j++){check(inner(vectors[i],vectors[j])===(i===j?16:0),"error Gram");check(inner(vectors[i],vectors[j].map((_,k)=>k%2?vectors[j][k-1]:-vectors[j][k+1]))===0,"imag Gram");gram++}
let recover=0;const even=new Map();for(let m=0;m<32;m++){let w=Array.from({length:5},(_,i)=>m&(1<<(4-i))?"Z":"I").join("");if([...w].filter(x=>x==="Z").length%2===0)even.set(synd(w),w)}
check(even.size===16,"even masks");
for(let [w,syn] of table){for(let v of [c0,c1,plus(c0,c1),plus(c0,c1.map((_,k)=>k%2?c1[k-1]:-c1[k+1]))]){let e=pauli(w,v),meas=project(e,syn),rec=pauli(w,meas);check(eq(rec,v.map(x=>16*x)),"recovery");recover++}for(let v of [basis(0),basis(31),plus(basis(0),basis(31,1))])check(eq(pauli(even.get(syn),project(v,syn)),project(v,"0000")),"encoding")}
return {crosses,shifts,rotors,active:64,spectators:56,table,codeSupport:c0.filter(x=>x!==0).length,gram,recover,encodingChecks:48}
}
console.log(JSON.stringify(verify(),null,2));
