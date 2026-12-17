// Audit of preserved original machine_init.hex; not a learner.
function audit(hex){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>a.map(x=>-x||0),m=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),assert=(x,s)=>{if(!x)throw Error(s)},z=()=>[0,0],t=[[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]];
const G=hex.trim().split(/\n/).map(l=>{const a=l.trim().split(/\s+/).slice(0,8).map(v=>{const n=parseInt(v,16);return n>=32768?n-65536:n});return Array.from({length:4},(_,i)=>a.slice(2*i,2*i+2));});
const dot=(x,y)=>x.reduce((s,v,i)=>add(s,m(v,y[i])),z()),conj=q=>q.map((a,i)=>i?neg(a):a);
function raw(x,y){const r=Array.from({length:4},z);for(let i=0;i<4;i++)for(let j=0;j<4;j++){const k=t[i][j],v=m(x[i],y[j]);r[Math.abs(k)-1]=add(r[Math.abs(k)-1],k<0?neg(v):v);}return r;}
const mul=(x,y)=>raw(x,y).map(a=>a.map(v=>{assert(v%2===0,"not integral");return v/2||0;}));
const ids=new Set(G.map(JSON.stringify));assert(ids.size===120,"vertices");
const normCensus={};for(const q of G){const n=dot(q,q);normCensus[n]=(normCensus[n]||0)+1;}
let products=0,inverse=0,rawInverse=0,adjoints=0,nonEquiv=0;
for(const w of G)for(const x of G){const y=mul(w,x);assert(ids.has(JSON.stringify(y)),"closure");products++;assert(eq(mul(conj(w),y),x),"inverse");inverse++;assert(eq(raw(conj(w),raw(w,x)),x.map(a=>a.map(v=>4*v||0))),"raw scale");rawInverse++;const e=G[(products*17)%120];assert(eq(dot(y,e),dot(x,mul(conj(w),e))),"adjoint");adjoints++;}
const sigma=q=>q.map(([a,b])=>[a+b,-b||0]);for(const q of G)if(!eq(sigma(q),conj(q)))nonEquiv++;
return {vertices:G.length,normCensus,products,inverse,rawInverse,adjoints,fieldConjugationDiffersFromQuaternionConjugation:nonEquiv,scope:"exact audit of original doubled-coordinate table, not learning update or hardware"};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(require('path').join(__dirname,'machine_init.hex'),'utf8')),null,2));
