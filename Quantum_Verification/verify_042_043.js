// Node.js: integer certificate for three signed reference syndromes.
function audit(){
const N=32,zero=()=>Array(N).fill(0),add=(a,b,s=1)=>a.map((x,i)=>x+s*b[i]),mul=(v,k)=>v.map(x=>k*x),eq=(a,b)=>a.every((x,i)=>x===b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),check=(x,m)=>{if(!x)throw Error(m)};
const X=(v,k)=>v.map((_,i)=>v[i^k]),Z=(v,k)=>v.map((x,i)=>i&k?-x:x),J=v=>Z(X(v,1),1).map(x=>-x),K=v=>Z(v,1),Y=(v,k)=>J(X(Z(v,k),k));
const refs=[8,4,2],seed=u=>{let v=zero();for(let i=0;i<4;i++)v[(i>>1)*16+(i&1)]=u[i];return v},enc=u=>refs.reduce((v,k)=>add(v,J(X(v,k))),seed(u)),proj=(v,s)=>refs.reduce((w,k,i)=>add(w,Y(w,k),s>>i&1?-1:1),v),weight=n=>n.toString(2).replace(/0/g,"").length;
const decode=s=>{let b=weight(s)>=2?1:0;let r=s^(b?7:0);check(weight(r)<=1,"decode");return [b,r]};
let errors=[{name:"I",fn:v=>v,r:0}];for(let i=0;i<3;i++){let k=refs[i];errors.push({name:"X"+i,fn:v=>X(v,k),r:1<<i},{name:"Y"+i,fn:v=>Y(v,k),r:0},{name:"Z"+i,fn:v=>Z(v,k),r:1<<i})}
let vectors=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[3,-2,5,7],[-4,9,0,3]],cases=0,project=0;
for(let u of vectors){let v=enc(u);check(dot(v,v)===8*dot(u,u),"norm");for(let b=0;b<2;b++)for(let m=0;m<4;m++)for(let err of errors){let w=b?K(v):v;for(let j=0;j<m;j++)w=J(w);w=err.fn(w);let s=(b?7:0)^err.r;for(let t=0;t<8;t++){check(eq(proj(w,t),t===s?mul(w,8):zero()),"syndrome");project++}let [bb,r]=decode(s);let rec=bb?K(w):w;if(r)rec=X(rec,refs[Math.log2(r)]);let q=v,ok=false;for(let j=0;j<4;j++){if(eq(rec,q))ok=true;q=J(q)}check(ok,"recover");cases++}}
let cols=[];for(let s=0;s<8;s++)for(let i=0;i<4;i++){let v=enc(vectors[i]);for(let j=0;j<3;j++)if(s>>j&1)v=X(v,refs[j]);cols.push(v)}let gram=0;for(let i=0;i<32;i++)for(let j=0;j<32;j++){check(dot(cols[i],cols[j])===(i===j?8:0),"Gram");gram++}
let mixed=0;for(let u of vectors){let v=enc(u),w=add(add(v,K(v),2),X(v,8),3);w=add(w,X(K(v),4),-4);for(let s=0;s<8;s++){let a=proj(w,s),[b,r]=decode(s);if(b)a=K(a);if(r)a=X(a,refs[Math.log2(r)]);let expect=({0:8,1:24,5:-32,7:16}[s]??0);check(eq(a,mul(v,expect)),"mixed");mixed++}}
const support=new Set();for(let n=0;n<30;n++)for(let d=0;d<2;d++)for(let p=0;p<2;p++)support.add(60*p+2*n+d);
check(support.size===120,"regular orbit packing");
return {cases,project,gram,mixed,regularOrbitCoordinates:support.size,syndromes:Array.from({length:8},(_,s)=>({s:s.toString(2).padStart(3,"0"),decode:decode(s)}))}
}
console.log(JSON.stringify(audit(),null,2));
