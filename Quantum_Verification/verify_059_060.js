// Exact native signed-comparative backward read.
const I=[1n,0n],Z=[0n,0n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sc=(a,k)=>a.map(x=>x*k),cj=a=>[a[0],-a[1]],eq=(a,b)=>a.every((x,i)=>x===b[i]),check=(x,m)=>{if(!x)throw Error(m)},bit=i=>1n<<BigInt(i),par=x=>{let s=0;while(x){s^=1;x&=x-1n}return s},key=(u,v)=>u+":"+v,ip=[I,[0n,1n],[-1n,0n],[0n,-1n]];
function graph(n,edges){let a=Array(n).fill(0n);for(let [i,j] of edges){a[i]^=bit(j);a[j]^=bit(i)}return a}
function ax(a,u){let v=0n;for(let i=0;i<a.length;i++)if(u&bit(i))v^=a[i];return v}
function q(a,u,l){let s=par(u&l);for(let i=0;i<a.length;i++)if(u&bit(i))s^=par(a[i]&u&(bit(i)-1n));return s}
function transport(p,g){let {u,v,c}=p;if(g.t==="H"){let b=bit(g.i),x=!!(u&b),z=!!(v&b);if(x!==z){u^=b;v^=b}if(x&&z)c=sc(c,-1n)}else{let a=bit(g.i),b=bit(g.j);if(u&a)u^=b;if(v&b)v^=a}return {u,v,c}}
function fixed(word,Q){let prefix=[],axes=[];function pull(p){for(let j=prefix.length-1;j>=0;j--)p=transport(p,prefix[j]);return p}
for(let g of word)if(g.t==="B")axes.push(pull({u:0n,v:g.s,c:I}));else prefix.push(g);
return {axes,Q:pull(Q)}}
function basis(xs){let m=new Map();for(let x of xs){while(x){let b=x&-x;if(m.has(b))x^=m.get(b);else{m.set(b,x);break}}}return m}
function member(x,m){while(x){let b=x&-x;if(!m.has(b))return false;x^=m.get(b)}return true}
let boundChecks=0;
function read(a,l,word,Q,prune=true){let f=fixed(word,Q),axes=f.axes.slice().reverse(),syn=p=>p.v^ax(a,p.u),mask=p=>p.u|(p.v<<BigInt(a.length)),remaining=Array.from({length:axes.length+1},(_,j)=>basis(axes.slice(j).map(syn))),t=new Map([[key(f.Q.u,f.Q.v),f.Q]]),peak=1,den=1n,visited=0,split=0,dropped=0,commuting=0;
for(let j=0;j<axes.length;j++){let p=axes[j],next=new Map();function put(u,v,c){if(prune&&!member(v^ax(a,u),remaining[j+1])){dropped++;return}let k=key(u,v),old=next.get(k);c=add(c,old?old.c:Z);if(eq(c,Z))next.delete(k);else next.set(k,{u,v,c})}
for(let r of t.values()){visited++;if(!(par(r.u&p.v)^par(r.v&p.u))){put(r.u,r.v,sc(r.c,17n));commuting++}else{split++;put(r.u,r.v,sc(r.c,15n));let k=mul(mul(r.c,p.c),ip[1]);put(r.u^p.u,r.v^p.v,sc(k,par(r.v&p.u)?-8n:8n))}}
t=next;peak=Math.max(peak,t.size);den*=17n;
if(prune){let lambda=basis(axes.slice(0,j+1).map(mask)).size+remaining[j+1].size-remaining[0].size;check(lambda>=0&&BigInt(t.size)<=bit(lambda),"live rank bound");boundChecks++}}
let out=Z;for(let r of t.values())if(syn(r)===0n)out=add(out,sc(r.c,q(a,r.u,l)?-1n:1n));
return {out,den,peak,visited,split,dropped,commuting,rank:basis(axes.map(mask)).size}}
function direct(a,l,word,Q){let n=a.length,N=2**n,v=Array.from({length:N},(_,x)=>[q(a,BigInt(x),l)?-1n:1n,0n]),D=BigInt(N);
for(let g of word){if(g.t==="B"){v=v.map((z,x)=>mul(z,[4n,par(BigInt(x)&g.s)?-1n:1n]));D*=17n}else if(g.t==="H"){let b=2**g.i;v=v.map((z,x)=>add(v[x&~b],sc(v[x|b],x&b?-1n:1n)));D*=2n}else{let b=2**g.i,c=2**g.j;v=v.map((z,x)=>v[x&b?x^c:x])}}
let out=Z;for(let x=0;x<N;x++){let z=mul(cj(v[x^Number(Q.u)]),v[x]);out=add(out,sc(z,par(BigInt(x)&Q.v)?-1n:1n))}return {out:mul(out,Q.c),den:D}}
function compare(a,b){check(eq(sc(a.out,b.den),sc(b.out,a.den)),"expectation")}
let seed=0x600ce11;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
let small=0,pruneChecks=0,peak=0;
for(let n=2;n<=5;n++)for(let k=0;k<12;k++){let a=graph(n,Array.from({length:n-1},(_,i)=>[i,i+1]).filter(()=>rand()>>>31)),l=BigInt(rand()%2**n),word=[];for(let j=0;j<18;j++){let t=rand()%3,i=rand()%n,h=(i+1+rand()%(n-1))%n;word.push(t===0?{t:"H",i}:t===1?{t:"CX",i,j:h}:{t:"B",s:BigInt(1+rand()%(2**n-1))})}for(let i=0;i<16;i++){let Q={u:BigInt(rand()%2**n),v:BigInt(rand()%2**n),c:ip[rand()%4]},a1=read(a,l,word,Q),a2=read(a,l,word,Q,false);compare(a1,direct(a,l,word,Q));compare(a1,a2);peak=Math.max(peak,a1.peak);small++;pruneChecks++}}
let large=[];for(let n of [16,32,64,128]){let a=graph(n,[[0,1],...Array.from({length:n-3},(_,i)=>[i+2,i+3])]),w=[];for(let k=0;k<4*n;k++){w.push({t:"H",i:k%2},{t:"B",s:BigInt(1+k%3)});if(k%4===0)w.push({t:"CX",i:k%2,j:1-k%2})}let Q={u:1n,v:2n,c:I},r=read(a,0n,w,Q),d=direct(graph(2,[[0,1]]),0n,w,Q);compare(r,d);check(r.rank<=4&&r.peak<=16,"rank");let wide=Array.from({length:n},(_,i)=>({t:"B",s:bit(i)})),b=read(graph(n,[]),0n,wide,{u:bit(n)-1n,v:0n,c:I});check(eq(b.out,[15n**BigInt(n),0n])&&b.den===17n**BigInt(n)&&b.peak===1,"wide prune");large.push({n,phaseCount:4*n,gates:w.length,rank:r.rank,peak:r.peak,visited:r.visited,wideRank:b.rank,widePeak:b.peak,wideDropped:b.dropped})}
console.log(JSON.stringify({small,pruneChecks,peak,boundChecks,large},null,2));