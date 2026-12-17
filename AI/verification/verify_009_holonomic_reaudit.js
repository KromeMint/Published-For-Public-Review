// AI-009 exact host reference; see preprint for premises and limits.
function verify009Holonomy(){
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

const pairs=[[0,1],[0,2],[1,0],[1,2],[2,0],[2,1]];
const mk=()=>pairs.map(([i,j])=>({i,j,q:E,p:0,seen:false,alive:true}));
const read=t=>C(t.q,-t.p);
const predict=(bank,c)=>{const s=bank.find(s=>s.alive);return s?mul(mul(c[s.i],read(s)),c[s.j]):E;};
function learn(bank,c,y){let writes=0,tests=0,eliminated=0;for(const s of bank){if(!s.alive)continue;const w=mul(mul(inv(c[s.i]),y),inv(c[s.j]));tests++;if(!s.seen){s.q=C(w,s.p);s.seen=true;writes++;}else if(!eq(read(s),w)){s.alive=false;eliminated++;}}return {writes,tests,eliminated};}
function move(bank,tick){bank.forEach((s,i)=>{const p=(tick*(1+i%7)+3*i)%30;s.q=C(s.q,p-s.p);s.p=p;});}
function rng(seed){return n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;};}
const N=180,K=3,lag=8,rand=rng(91),input=Array.from({length:N},()=>G[rand(120)]);
function run(window,schedule,moving){
const queues=Array.from({length:K},()=>[]),stages=Array.from({length:K},()=>({q:E,p:0})),slots=[null,null],pending=[],out=[],states=[],r=rng(schedule+71);
let admitted=0,emitted=0,tick=0,gen=0,peak=0,peakPending=0,checks=0,writes=0,tests=0,eliminated=0,drops=0,births=0,stale=0,phaseOps=0,correct=0,uniqueAt=null,correctBeforeDue=0,postUniqueCorrect=0,postUniqueN=0;
function birth(parent){const slot=slots.indexOf(null);check(slot>=0,"capacity");const t=parent?clone(slots[parent.slot].t):mk();const h={slot,g:++gen};slots[slot]={g:h.g,t};births++;return h;}
const root=birth(null);let child=null;const live=h=>slots[h.slot]?.g===h.g;
function retire(n){while(pending.length&&pending[0].due<=n){const f=pending.shift();if(!live(f.h)){stale++;continue;}const t=slots[f.h.slot].t;const z=learn(t,f.c,f.y);writes+=z.writes;tests+=z.tests;eliminated+=z.eliminated;check(t.some(s=>s.alive),"no compatible hypothesis");check(t.filter(s=>s.alive).every(s=>eq(mul(mul(f.c[s.i],read(s)),f.c[s.j]),f.y)),"closure");}}
function advance(){if(!moving)return;for(let j=0;j<K;j++){let s=stages[j],p=(tick*(j+1)+j)%30;s.q=C(s.q,p-s.p);s.p=p;phaseOps++;}for(const s of slots)if(s){move(s.t,tick);phaseOps+=s.t.length;}}
function snap(){return slots.map(s=>s?{g:s.g,w:s.t.map(t=>({i:t.i,j:t.j,q:read(t),seen:t.seen,alive:t.alive}))}:null);}
function emit(packet){const n=packet.n;check(n===emitted,"output order");retire(n);if(n===40)child=birth(root);if(n===80){check(live(child),"child live");slots[child.slot]=null;drops++;const old=child;child=birth(root);check(!live(old)&&old.slot===child.slot,"generation reuse");}
const h=child&&n%2===1?child:root,c=packet.f,y=mul(c[0],c[2]),t=slots[h.slot].t,p=predict(t,c);const hit=eq(p,y);correct+=hit;if(n<lag)correctBeforeDue+=hit;
const unique=t.filter(s=>s.alive).length===1&&t.some(s=>s.alive&&s.seen);if(unique){if(uniqueAt===null)uniqueAt=n;postUniqueN++;postUniqueCorrect+=hit;}
out.push({n,p,h,hit,unique});pending.push({due:n+lag,h,c,y});peakPending=Math.max(peakPending,pending.length);states.push(snap());emitted++;check(pending.length<=lag,"feedback bound");}
while(emitted<N){tick++;advance();const choices=[];if(admitted<N&&admitted-emitted<window)choices.push(-1);for(let j=0;j<K;j++)if(queues[j].length)choices.push(j);check(choices.length,"progress");const j=schedule===0?choices[0]:schedule===1?choices[choices.length-1]:choices[r(choices.length)];
if(j===-1){queues[0].push({n:admitted,g:input[admitted],old:E,next:E,f:[]});admitted++;}
else{const p=queues[j].shift(),s=stages[j],old=read(s),next=mul(p.old,p.g),x=mul(next,inv(p.next));check(eq(x,p.n>=j?input[p.n-j]:E),"context comparative");checks++;s.q=C(next,s.p);const q={n:p.n,g:p.g,old,next,f:[...p.f,x]};if(j===K-1)emit(q);else queues[j+1].push(q);}
peak=Math.max(peak,admitted-emitted);check(admitted-emitted===queues.reduce((s,q)=>s+q.length,0),"credit conservation");check(peak<=window,"window");}
retire(N+lag);check(!pending.length,"drain");return {out,states,final:snap(),stats:{window,schedule,moving,tick,peak,peakPending,checks,writes,tests,eliminated,drops,births,stale,phaseOps,correct,correctBeforeDue,uniqueAt,postUniqueN,postUniqueCorrect}};}
const configs=[[1,0,false],[8,0,true],[8,1,true],[8,2,true],[16,3,true]],results=configs.map(c=>run(...c));const ref=results[0];let stateChecks=0;for(const s of results.slice(1)){check(eq(s.out,ref.out)&&eq(s.states,ref.states)&&eq(s.final,ref.final),"schedule equivalence");for(const snap of s.states)for(const slot of snap)if(slot)stateChecks+=slot.w.length;}
// Exhaust the six ordered position choices and all 120 hidden intervening factors.
// Train each from a prefix of identical seeded contexts, then freeze and evaluate unseen contexts.
const rr=rng(81721), contexts=Array.from({length:40},()=>Array.from({length:3},()=>G[rr(120)]));
let cases=0,training=0,maxTrain=0,held=0,unique=0,signedChecks=0,wrongOrderRejected=0;const hist={};
for(const [i,j] of pairs)for(const w of G){const bank=mk();let k=0;while(k<8&&bank.filter(s=>s.alive).length>1){const c=contexts[k++],y=mul(mul(c[i],w),c[j]);learn(bank,c,y);}
check(bank.filter(s=>s.alive).length===1,"not unique within eight");const s=bank.find(s=>s.alive);check(s.i===i&&s.j===j&&eq(read(s),w),"wrong factor");unique++;cases++;training+=k;maxTrain=Math.max(maxTrain,k);hist[k]=(hist[k]||0)+1;
for(const c of contexts.slice(8)){const y=mul(mul(c[i],w),c[j]);check(eq(predict(bank,c),y),"held out");held++;const d=c.slice();d[i]=neg(d[i]);check(eq(predict(bank,d),neg(y)),"sign");signedChecks++;}
check(!bank.find(s=>s.i===j&&s.j===i).alive,"reversed survives");wrongOrderRejected++;}
return {N,K,lag,profiles:results.map(x=>x.stats),crossSchedulePredictions:4*N,candidateStateComparisons:stateChecks,finalSurvivors:ref.final.map(s=>s?.w.filter(w=>w.alive)),sameStreamHitIndices:ref.out.filter(x=>x.hit).map(x=>x.n),familyQualification:{cases,unique,training,maxTrain,hist,held,signedChecks,wrongOrderRejected,trainingContextPool:8,heldOutContextPool:32},scope:"exact ordered product residual identification, known hypothesis family, no full IAM holonomy connection or RTL claim"};
}

console.log(JSON.stringify(verify009Holonomy(),null,2));
