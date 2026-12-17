// AI-009 exact host reference; see preprint for premises and limits.
function verifyKernel(){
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


const S=G.filter(q=>eq(q[0],[0,1]));check(S.length===12,"valence");
const adj=G.map(x=>G.map(y=>Number(eq(mul(inv(x),y)[0],[0,1]))));
const P=G.map(x=>G.map(y=>{const t=mul(inv(x),y)[0],t2=pm(t,t),t4=pm(t2,t2),z=add(add(t4,sn(t2,-3)),[1,0]);check(z[1]===0,"rational character");return z[0];})); // P=24 times the character projector (t is doubled scalar)
let ap=0,pp=0,trace=0,sym=0,anti=0;for(let i=0;i<120;i++){trace+=P[i][i];for(let j=0;j<120;j++){check(P[i][j]===P[j][i],"symmetry");sym++;let a=0,b=0;for(let k=0;k<120;k++){a+=adj[i][k]*P[k][j];b+=P[i][k]*P[k][j];}check(a===0,"annihilation");ap++;check(b===24*P[i][j],"projector");pp++;check(P[i][j]===P[i][G.findIndex(q=>eq(q,neg(G[j])))],"antipodal");anti++;}}
check(trace===600,"trace");
const prime=101,modp=x=>(x%prime+prime)%prime;function rank(A){const B=A.map(r=>r.map(modp));let n=0;for(let j=0;j<B[0].length;j++){let k=B.findIndex((r,i)=>i>=n&&r[j]!==0);if(k<0)continue;[B[n],B[k]]=[B[k],B[n]];let inv=1;while(modp(inv*B[n][j])!==1)inv++;for(let l=j;l<B[n].length;l++)B[n][l]=modp(B[n][l]*inv);for(let i=n+1;i<B.length;i++){const f=B[i][j];for(let l=j;l<B[i].length;l++)B[i][l]=modp(B[i][l]-f*B[n][l]);}n++;}return n;}
const rankA=rank(adj),rankP=rank(P);check(rankA===95&&rankP===25,"rank witnesses");
const index=new Map(G.map((q,i)=>[JSON.stringify(q),i]));let equiv=0;for(let p=0;p<30;p++){const map=G.map(q=>index.get(JSON.stringify(C(q,p))));for(let i=0;i<120;i++)for(let j=0;j<120;j++){check(P[map[i]][map[j]]===P[i][j]&&adj[map[i]][map[j]]===adj[i][j],"phase covariance");equiv++;}}
return {vertices:120,valence:12,projectorDenominator:24,trace:trace/24,modularPrime:101,adjacencyRankLowerBound:rankA,projectorRankLowerBound:rankP,annihilationEntries:ap,projectorEntries:pp,symmetryEntries:sym,antipodalEntries:anti,phasePairComparisons:equiv,scope:"original kernel identity and signed phase invariance; no adaptive update tested"};
}

console.log(JSON.stringify(verifyKernel(),null,2));
