// Publication-stage recursive-weight reference, not native RTL.
function verify008(){
const check=(v,m)=>{if(!v)throw Error(m)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), neg=q=>q.map(([a,b])=>[-a||0,-b||0]), add=(a,b)=>[a[0]+b[0],a[1]+b[1]], pm=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]], sn=(a,s)=>a.map(v=>v*s||0);
const E=[[2,0],[0,0],[0,0],[0,0]], I=[[0,0],[2,0],[0,0],[0,0]];
const table=[[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]];
function mul(x,y){const z=Array.from({length:4},()=>[0,0]);for(let i=0;i<4;i++)for(let j=0;j<4;j++){const t=table[i][j],k=Math.abs(t)-1;z[k]=add(z[k],sn(pm(x[i],y[j]),Math.sign(t)));}return z.map(a=>a.map(v=>{check(v%2===0,"nonintegral");return v/2||0}));}
function perms(a){return a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]));}
const G=[];for(let k=0;k<4;k++)for(const s of [-1,1])G.push(E.map((_,j)=>[j===k?2*s:0,0]));
for(let m=0;m<16;m++)G.push(Array.from({length:4},(_,j)=>[m>>j&1?1:-1,0]));
const base=[[0,0],[1,0],[0,1],[-1,1]];
for(const p of perms([0,1,2,3])){let inv=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)inv+=Number(p[i]>p[j]);if(inv%2)continue;for(let m=0;m<8;m++)G.push(p.map(k=>sn(base[k],k===0||m>>(k-1)&1?1:-1)));}
const keys=new Set(G.map(q=>JSON.stringify(q)));check(keys.size===120,"carrier census");
let closure=0;for(const x of G)for(const y of G){check(keys.has(JSON.stringify(mul(x,y))),"group closure");closure++;}
function order(q){let x=E;for(let k=1;k<=120;k++){x=mul(x,q);if(eq(x,E))return k;}throw Error("order");}
const a=G.find(q=>order(q)===5), b=G.find(q=>order(q)===6);
const powers=(q,n)=>{const r=[E];for(let i=1;i<n;i++)r.push(mul(r[i-1],q));return r};
const A=powers(a,5),B=powers(b,6), mod=(v,n)=>(v%n+n)%n;
function C(q,p){return mul(mul(A[mod(p,5)],q),B[mod(p,6)]);}
function sign([a,b]){const u=2*a+b,v=b;if(!u)return Math.sign(v);if(!v||Math.sign(u)===Math.sign(v))return Math.sign(u);return Math.sign(u)*Math.sign(u*u-5*v*v);}
const dot=(x,y)=>x.reduce((s,v,i)=>add(s,pm(v,y[i])),[0,0]);
let phaseChecks=0;for(const q of G){check(eq(C(q,15),neg(q))&&eq(C(q,30),q),"tick closure");for(const p of [0,1,7,15,29]){check(eq(C(C(q,p),-p),q),"phase inverse");phaseChecks++;}}
let seed=123456789;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function make(d){return d===0?{q:G[rand(120)],p:0}:{g:make(d-1),l:make(d-1),r:make(d-1)};}
function constant(d,q){return d===0?{q,p:0}:{g:constant(d-1,E),l:constant(d-1,q),r:constant(d-1,q)};}
function leaves(t){return t.q?[t]:[...leaves(t.g),...leaves(t.l),...leaves(t.r)];}
function read(t){return C(t.q,-t.p);}
function branch(t,c,i){return sign(dot(evalW(t.g,c,i+1),c[i]))>=0?"l":"r";}
function evalW(t,c,i=0){if(t.q)return read(t);return evalW(t[branch(t,c,i)],c,i+1);}
function learn(t,c,target,i=0){if(eq(evalW(t,c,i),target))return {writes:0,gate:0};if(t.q){t.q=C(target,t.p);return {writes:1,gate:0};}
const k=branch(t,c,i),other=k==="l"?"r":"l";if(eq(evalW(t[other],c,i+1),target)){const v=learn(t.g,c,other==="l"?c[i]:neg(c[i]),i+1);return {writes:v.writes,gate:v.gate+1};}
return learn(t[k],c,target,i+1);}
function move(t,v){leaves(t).forEach((l,i)=>{const p=(v*(1+i%7)+i*3)%30;l.q=C(l.q,p-l.p);l.p=p;});}
const rows=[];for(let d=1;d<=5;d++){const t=make(d),m=JSON.parse(JSON.stringify(t));let mistakes=0,writes=0,gate=0,phaseStateChecks=0;
for(let v=1;v<=200;v++){move(m,v);const c=Array.from({length:d},()=>G[rand(120)]),target=G[rand(120)];const before=evalW(t,c);check(eq(before,evalW(m,c)),"prediction phase");mistakes+=!eq(before,target);const x=learn(t,c,target),y=learn(m,c,target);check(eq(x,y),"update phase");check(eq(evalW(t,c),target)&&eq(evalW(m,c),target),"one-example correction");const l=leaves(t),r=leaves(m);for(let j=0;j<l.length;j++){check(eq(read(l[j]),read(r[j])),"logical state");phaseStateChecks++;}writes+=x.writes;gate+=x.gate;check(x.writes<=1,"write locality");}
rows.push({depth:d,leaves:3**d,predictions:200,mistakes,writes,gateRedirects:gate,phaseStateChecks});}
const t=constant(2,E);t.g.l=constant(0,E);t.g.r=constant(0,neg(E));t.l=constant(1,E);t.r=constant(1,neg(E));
const truth=[];for(const x of [E,neg(E)])for(const y of [E,neg(E)]){const out=evalW(t,[x,y]);check(eq(out,eq(x,y)?E:neg(E)),"nonadditive sign parity");truth.push(eq(out,E)?1:-1);}
const g=constant(2,E);g.r=constant(1,neg(E));const change=learn(g,[E,E],neg(E));check(change.gate>=1&&change.writes===1&&eq(evalW(g,[E,E]),neg(E)),"recursive gate adaptation");
const h=constant(1,E);check(eq(evalW(h,[I]),E),"interference pre");learn(h,[E],neg(E));check(eq(evalW(h,[I]),neg(E)),"interference negative control");
return {closure,phaseChecks,rows,truth,recursiveGateChange:change,interference:"PASS: different context changed after local correction",scope:"new reference only, decoded phase model; not M2 or historical nested implementation"};
}
console.log(JSON.stringify(verify008(),null,2));
