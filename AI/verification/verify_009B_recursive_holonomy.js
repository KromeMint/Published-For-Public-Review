// AI-009 exact host reference; see preprint for premises and limits.
function verify009B(){
const check=(b,m)=>{if(!b)throw Error(m)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),clone=x=>JSON.parse(JSON.stringify(x)),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],pm=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],sn=(a,s)=>a.map(v=>v*s||0);
const E=[[2,0],[0,0],[0,0],[0,0]],neg=q=>q.map(a=>sn(a,-1)),inv=q=>q.map((a,i)=>sn(a,i?-1:1)),tab=[[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]];
function mul(x,y){const z=Array.from({length:4},()=>[0,0]);for(let i=0;i<4;i++)for(let j=0;j<4;j++){const t=tab[i][j],k=Math.abs(t)-1;z[k]=add(z[k],sn(pm(x[i],y[j]),Math.sign(t)));}return z.map(a=>a.map(v=>{check(v%2===0,"integer product");return v/2||0}));}
function perms(a){return a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]));}
const G=[];for(let k=0;k<4;k++)for(const s of [-1,1])G.push(E.map((_,j)=>[j===k?2*s:0,0]));
for(let m=0;m<16;m++)G.push(Array.from({length:4},(_,j)=>[m>>j&1?1:-1,0]));
const base=[[0,0],[1,0],[0,1],[-1,1]];for(const p of perms([0,1,2,3])){let n=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)n+=Number(p[i]>p[j]);if(n%2)continue;for(let m=0;m<8;m++)G.push(p.map(k=>sn(base[k],k===0||m>>(k-1)&1?1:-1)));}
check(new Set(G.map(JSON.stringify)).size===120,"group");
function order(q){let x=E;for(let k=1;k<=120;k++){x=mul(x,q);if(eq(x,E))return k;}throw Error("order");}
const a=G.find(q=>order(q)===5),b=G.find(q=>order(q)===6),powers=(q,n)=>{const r=[E];for(let i=1;i<n;i++)r.push(mul(r[i-1],q));return r},A=powers(a,5),B=powers(b,6),mod=(v,n)=>(v%n+n)%n;
const C=(q,p)=>mul(mul(A[mod(p,5)],q),B[mod(p,6)]);
function sign([a,b]){const u=2*a+b,v=b;if(!u)return Math.sign(v);if(!v||Math.sign(u)===Math.sign(v))return Math.sign(u);return Math.sign(u)*Math.sign(u*u-5*v*v);}
const dot=(x,y)=>x.reduce((s,v,i)=>add(s,pm(v,y[i])),[0,0]);


const idx=new Map(G.map((q,i)=>[JSON.stringify(q),i])), id=q=>{const n=idx.get(JSON.stringify(q));check(n!==undefined,"outside group");return n;};
const one=id(E), minus=id(neg(E)), M=G.map(x=>G.map(y=>id(mul(x,y)))), I=G.map(q=>id(inv(q))), P=(x,y)=>M[x][y], Ad=(g,x)=>P(P(g,x),I[g]), N=G.map(q=>id(neg(q)));
const pure=G.map((q,i)=>i).filter(i=>eq(G[i][0],[0,0]));
const ax=x=>Math.min(x,N[x]), axes=[...new Set(pure.map(ax))], root=ax(id([[0,0],[2,0],[0,0],[0,0]])), H=G.map((q,i)=>i).filter(i=>ax(Ad(i,root))===root);
check(axes.length===15&&H.length===8,"axis stabilizer");
const gen=[...new Set([id(a),id(b)].flatMap(g=>G.map((q,i)=>Ad(i,g))))];check(gen.length===32&&gen.every(g=>gen.includes(I[g])),"wide alphabet");
const section=new Map([[root,one]]),paths=new Map([[root,[]]]),todo=[root];
for(let k=0;k<todo.length;k++){const x=todo[k];for(const g of gen){const y=ax(Ad(g,x));if(!section.has(y)){section.set(y,P(g,section.get(x)));paths.set(y,[...paths.get(x),g]);todo.push(y);}}}
check(section.size===15,"section");
const step=(g,x)=>ax(Ad(g,x)), residual=(g,x)=>P(P(I[section.get(step(g,x))],g),section.get(x));
const fold=word=>word.reduce((r,g)=>P(g,r),one);
const corpus=new Map(H.map(h=>[h,[]]));let edgeChecks=0,reverseChecks=0,gaugeChecks=0,loopChecks=0;
const gauge=new Map(axes.map((x,i)=>[x,x===root?one:H[(3*i+1)%8]]));
for(const x of axes)for(const g of gen){const y=step(g,x),c=residual(g,x);check(H.includes(c)&&P(P(section.get(y),c),I[section.get(x)])===g,"edge");edgeChecks++;
check(residual(I[g],y)===I[c],"reverse");reverseChecks++;
const sx=P(section.get(x),gauge.get(x)),sy=P(section.get(y),gauge.get(y));check(P(P(I[sy],g),sx)===P(P(I[gauge.get(y)],c),gauge.get(x)),"gauge");gaugeChecks++;
const w=[...paths.get(x),g,...paths.get(y).slice().reverse().map(k=>I[k])];let loc=root,h=one;for(const k of w){h=P(residual(k,loc),h);loc=step(k,loc);}check(loc===root&&h===c&&fold(w)===c,"closed path");loopChecks++;corpus.get(c).push(w);}
check([...corpus.values()].every(v=>v.length),"all residuals present");
const u=H.find(h=>pure.includes(h)),v=H.find(h=>pure.includes(h)&&P(u,h)!==P(h,u));check(P(P(P(u,v),I[u]),I[v])===minus,"orthogonal central commutator");
const w1=corpus.get(u)[0],w2=corpus.get(v)[0];check(fold([...w1,...w2])===N[fold([...w2,...w1])],"loop order sign");
function rng(seed){return n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;};}
const choose=(r,arr)=>arr[r(arr.length)], word=(r,h)=>choose(r,corpus.get(h));
function pathResidual(w){let x=root,h=one;for(const g of w){h=P(residual(g,x),h);x=step(g,x);}check(x===root,"not closed");return h;}
const score=(a,b)=>sign(dot(G[a],G[b]));
const make=(d,r)=>d?{g:make(d-1,r),l:make(d-1,r),r:make(d-1,r)}:{h:choose(r,H)};
const constant=(d)=>d?{g:constant(d-1),l:constant(d-1),r:constant(d-1)}:{h:one};
const branch=(t,c,i)=>score(evalW(t.g,c,i+1),c[i])>=0?"l":"r";
function evalW(t,c,i=0){return t.h!==undefined?t.h:evalW(t[branch(t,c,i)],c,i+1);}
function learn(t,c,y,i=0){if(evalW(t,c,i)===y)return {writes:0,redirects:0};if(t.h!==undefined){t.h=y;return {writes:1,redirects:0};}const k=branch(t,c,i),j=k==="l"?"r":"l";if(evalW(t[j],c,i+1)===y){const z=learn(t.g,c,j==="l"?c[i]:N[c[i]],i+1);return {writes:z.writes,redirects:z.redirects+1};}return learn(t[k],c,y,i+1);}
const leaves=t=>t.h!==undefined?[t.h]:[...leaves(t.g),...leaves(t.l),...leaves(t.r)];
const alphabet=[u,N[u],v,N[v]], combos=d=>d?combos(d-1).flatMap(c=>alphabet.map(h=>[h,...c])):[[]];
let rows=[],heldPathChecks=0;
for(const d of [1,2,3,4])for(const seed of [101,103,107]){
const r=rng(seed+100*d),teacher=make(d,r),op=constant(d),value=constant(d),all=combos(d),train=all.filter((_,i)=>i%4!==3),held=all.filter((_,i)=>i%4===3);
let writes=0,redirects=0,valueWrites=0,trainN=0,trainOp=0,trainValue=0;
// Use varied nonidentity operand returns in calibration. Identical supervision for both learners.
const trainOperands=H.filter((_,i)=>i%2===0),testOperands=H.filter((_,i)=>i%2===1);
for(let epoch=0;epoch<8;epoch++)for(const c0 of train){const c=c0.map(h=>pathResidual(word(r,h))),z=pathResidual(word(r,choose(r,trainOperands))),y=P(evalW(teacher,c),z);
trainN++;trainOp+=P(evalW(op,c),z)===y;trainValue+=evalW(value,c)===y;
const a=learn(op,c,P(y,I[z])),b=learn(value,c,y);check(a.writes<=1&&b.writes<=1&&P(evalW(op,c),z)===y&&evalW(value,c)===y,"local correction");writes+=a.writes;redirects+=a.redirects;valueWrites+=b.writes;}
const frozen=JSON.stringify([op,value]);
function test(contexts){let n=0,correct=0,base=0;for(const c0 of contexts)for(const z0 of testOperands){const c=c0.map(h=>pathResidual(word(r,h))),z=pathResidual(word(r,z0));const y=P(evalW(teacher,c),z);correct+=P(evalW(op,c),z)===y;base+=evalW(value,c)===y;n++;heldPathChecks+=d+1;}return {n,correct,base};}
const seen=test(train),unseen=test(held);check(JSON.stringify([op,value])===frozen,"held out mutation");
rows.push({d,seed,trainN,trainOp,trainValue,writes,redirects,valueWrites,seen,unseen,leafCount:leaves(op).length});
}
// Explicit depth-two selector-in-selector adaptation, with distinct payload operators.
const t=constant(2);t.r=constant(1);t.r.l.h=v;t.r.r.h=v;const c=[u,u],z=v,y=P(v,z);
const before=evalW(t,c),update=learn(t,c,P(y,I[z]));check(before===one&&update.writes===1&&update.redirects>=1&&P(evalW(t,c),z)===y,"nested operator redirect");
// Check all group elements and all eight closed-return factors for full H30 common-frame product transport.
let frameChecks=0;for(const h of H)for(const z0 of H)for(let p=0;p<30;p++){const ap=A[mod(p,5)],bp=B[mod(p,6)],J=mul(inv(bp),inv(ap));check(eq(mul(mul(C(G[h],p),J),C(G[z0],p)),C(G[P(h,z0)],p)),"frame product");frameChecks++;}
return {carrier:120,axes:axes.length,stabilizer:H.length,generators:gen.length,edgeChecks,reverseChecks,gaugeChecks,loopChecks,loopCensus:[...corpus].map(([h,w])=>({q:G[h],paths:w.length})),orderSign:"PASS",frameChecks,rows,heldPathChecks,nestedRedirect:update,scope:"exact labelled quotient connection, recursive operator-valued selector, host reference; not physical IAM clock schedule"};
}

console.log(JSON.stringify(verify009B(),null,2));
