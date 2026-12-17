// AI-009 exact host reference; see preprint for premises and limits.
function verify009(){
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
const mk=(d,q)=>d?{g:mk(d-1,E),l:mk(d-1,q),r:mk(d-1,q)}:{q,p:0};
const leaves=t=>t.q?[t]:[...leaves(t.g),...leaves(t.l),...leaves(t.r)],read=t=>C(t.q,-t.p);
const branch=(t,c,i)=>sign(dot(ev(t.g,c,i+1),c[i]))>=0?"l":"r";
function ev(t,c,i=0){return t.q?read(t):ev(t[branch(t,c,i)],c,i+1);}
function learn(t,c,y,i=0){if(eq(ev(t,c,i),y))return 0;if(t.q){t.q=C(y,t.p);return 1;}const k=branch(t,c,i),j=k==="l"?"r":"l";return eq(ev(t[j],c,i+1),y)?learn(t.g,c,j==="l"?c[i]:neg(c[i]),i+1):learn(t[k],c,y,i+1);}
function rng(seed){return n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;};}
const N=180,K=3,lag=8,rand=rng(91),input=Array.from({length:N},()=>G[rand(120)]);
function run(window,schedule,moving){
const queues=Array.from({length:K},()=>[]),stages=Array.from({length:K},()=>({q:E,p:0})),slots=[null,null],pending=[],out=[],states=[],r=rng(schedule+71);
let admitted=0,emitted=0,tick=0,gen=0,peak=0,peakPending=0,checks=0,writes=0,drops=0,births=0,stale=0,phaseOps=0,correct=0;
function birth(parent){const slot=slots.indexOf(null);check(slot>=0,"capacity");const t=parent?clone(slots[parent.slot].t):mk(K,E);const h={slot,g:++gen};slots[slot]={g:h.g,t};births++;return h;}
const root=birth(null);let child=null;const live=h=>slots[h.slot]?.g===h.g;
function retire(n){while(pending.length&&pending[0].due<=n){const f=pending.shift();if(!live(f.h)){stale++;continue;}const t=slots[f.h.slot].t;writes+=learn(t,f.c,f.y);check(eq(ev(t,f.c),f.y),"due correction");}}
function move(){if(!moving)return;for(let j=0;j<K;j++){let s=stages[j],p=(tick*(j+1)+j)%30;s.q=C(s.q,p-s.p);s.p=p;phaseOps++;}for(const s of slots)if(s)leaves(s.t).forEach((l,i)=>{const p=(tick*(i%7+1)+i)%30;l.q=C(l.q,p-l.p);l.p=p;phaseOps++;});}
function emit(packet){const n=packet.n;check(n===emitted,"output order");retire(n);if(n===40)child=birth(root);if(n===80){check(live(child),"child live");slots[child.slot]=null;drops++;const old=child;child=birth(root);check(!live(old)&&old.slot===child.slot,"generation reuse");}
const h=child&&n%2===1?child:root,c=packet.f;const y=mul(c[0],c[2]);const t=slots[h.slot].t,p=ev(t,c);correct+=eq(p,y);out.push({n,p,h});pending.push({due:n+lag,h,c,y});peakPending=Math.max(peakPending,pending.length);states.push(slots.map(s=>s?{g:s.g,w:leaves(s.t).map(read)}:null));emitted++;check(pending.length<=lag,"feedback bound");}
while(emitted<N){tick++;move();const choices=[];if(admitted<N&&admitted-emitted<window)choices.push(-1);for(let j=0;j<K;j++)if(queues[j].length)choices.push(j);check(choices.length,"progress");const j=schedule===0?choices[0]:schedule===1?choices[choices.length-1]:choices[r(choices.length)];
if(j===-1){queues[0].push({n:admitted,g:input[admitted],old:E,next:E,f:[]});admitted++;}
else{const p=queues[j].shift(),s=stages[j],old=read(s),next=mul(p.old,p.g),x=mul(next,inv(p.next));check(eq(x,p.n>=j?input[p.n-j]:E),"context comparative");checks++;s.q=C(next,s.p);const q={n:p.n,g:p.g,old,next,f:[...p.f,x]};if(j===K-1)emit(q);else queues[j+1].push(q);}
peak=Math.max(peak,admitted-emitted);check(admitted-emitted===queues.reduce((s,q)=>s+q.length,0),"credit conservation");check(peak<=window,"window");
}
retire(N+lag);check(!pending.length,"drain");const final=slots.map(s=>s?{g:s.g,w:leaves(s.t).map(read)}:null);
return {out,states,final,stats:{window,schedule,moving,tick,peak,peakPending,checks,writes,drops,births,stale,phaseOps,correct}};
}
const configs=[[1,0,false],[8,0,true],[8,1,true],[8,2,true],[16,3,true]],results=configs.map(c=>run(...c));const ref=results[0];let stateChecks=0;for(const s of results.slice(1)){check(eq(s.out,ref.out)&&eq(s.states,ref.states)&&eq(s.final,ref.final),"schedule equivalence");check(s.stats.writes===ref.stats.writes&&s.stats.stale===ref.stats.stale,"feedback equivalence");for(const snap of s.states)for(const slot of snap)if(slot)stateChecks+=slot.w.length;}
return {N,K,lag,profiles:results.map(x=>x.stats),crossSchedulePredictions:4*N,logicalLeafStateComparisons:stateChecks,scope:"new exact host reference: FIFO context + nested weight + generation-tagged delayed feedback; not M2 or RTL"};
}
console.log(JSON.stringify(verify009(),null,2));
