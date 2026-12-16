// Exact Boolean comparative strings, cut ranks, quadratic signed sums.
const check=(v,m)=>{if(!v)throw Error(m)};
const parity=x=>{let p=0;while(x){p^=1;x&=x-1n}return p};
const bit=i=>1n<<BigInt(i);
const pop=x=>{let n=0;while(x){n++;x&=x-1n}return n};
const graph=(n,edges)=>{let a=Array(n).fill(0n);for(let [i,j] of edges){a[i]^=bit(j);a[j]^=bit(i)}return a};
const q=(a,x,l=0n,c=0)=>{let r=c^parity(l&x);for(let i=0;i<a.length;i++)if(x&bit(i))r^=parity(a[i]&x&(bit(i)-1n));return r};
function rank(rows){let piv=new Map();for(let r of rows){while(r){let p=r&-r;if(piv.has(p))r^=piv.get(p);else{piv.set(p,r);break}}}return piv.size}
function cutrank(a,k){let m=bit(k)-1n;return rank(a.slice(0,k).map(x=>x&~m))}
function sum(a,l=0n,c=0){a=a.slice();let n=a.length,live=bit(n)-1n,factor=1n,pivots=0;for(;;){let i=-1,j=-1;for(let k=0;k<n;k++)if((live&bit(k))&&(a[k]&live)){i=k;let m=a[k]&live;j=0;while(!(m&bit(j)))j++;break}
if(i<0){let val=(l&live)?0n:(c?-1n:1n)*factor*bit(pop(live));return {val,pivots}}
let li=Number((l>>BigInt(i))&1n),lj=Number((l>>BigInt(j))&1n);live&=~(bit(i)|bit(j));let A=a[i]&live,B=a[j]&live;
c^=li&lj;if(li)l^=B;if(lj)l^=A;l^=A&B;
for(let u=0;u<n;u++)if(live&bit(u))for(let v=u+1;v<n;v++)if(live&bit(v)){let t=Number(((A>>BigInt(u))&(B>>BigInt(v))&1n)^((B>>BigInt(u))&(A>>BigInt(v))&1n));if(t){a[u]^=bit(v);a[v]^=bit(u)}}
factor*=2n;pivots++}}
const brute=(a,l=0n,c=0)=>{let v=0n;for(let x=0n;x<bit(a.length);x++)v+=q(a,x,l,c)?-1n:1n;return v};
function all(){
let graphs=0,sums=0,cuts=0,derivs=0,pauli=0;
for(let n=1;n<=5;n++){let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);for(let g=0;g<2**edges.length;g++){let a=graph(n,edges.filter((_,i)=>g>>i&1));graphs++;for(let l=0n;l<bit(n);l++){check(sum(a,l).val===brute(a,l),"sum");sums++}
for(let k=0;k<=n;k++){let rows=new Set();for(let x=0n;x<bit(k);x++){let r="";for(let y=0n;y<bit(n-k);y++)r+=q(a,x|(y<<BigInt(k)))^q(a,x);rows.add(r)}check(rows.size===2**cutrank(a,k),"cut");cuts++}
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let x=BigInt((g*13+7)%2**n);check((q(a,x)^q(a,x^bit(i))^q(a,x^bit(j))^q(a,x^bit(i)^bit(j)))===Number((a[i]>>BigInt(j))&1n),"second derivative");derivs++}
if(n<=4){for(let u=0n;u<bit(n);u++){let Au=0n;for(let i=0;i<n;i++)if(u&bit(i))Au^=a[i];for(let v=0n;v<bit(n);v++){let total=0;for(let x=0n;x<bit(n);x++)total+=(q(a,x)^q(a,x^u)^parity(v&x))?-1:1;check(total===(v===Au?(q(a,u)?-1:1)*2**n:0),"Pauli");pauli++}}}
}}
return {graphs,sums,cuts,derivs,pauli}}
function large(){let out=[];for(let n of [16,32,64,128]){let chain=graph(n,Array.from({length:n-1},(_,i)=>[i,i+1])),split=graph(n,Array.from({length:n/2},(_,i)=>[i,i+n/2])),inter=graph(n,Array.from({length:n/2},(_,i)=>[2*i,2*i+1]));let max=a=>Math.max(...Array.from({length:n+1},(_,k)=>cutrank(a,k)));let sr=sum(split),zr=sum(split.map((x,i)=>i===0?0n:i===n/2?0n:x),1n);check(sr.val===bit(n/2)&&zr.val===0n,"large known sum");out.push({n,chainRank:max(chain),splitRank:max(split),interleavedRank:max(inter),matchingSum:sr.val.toString(),pivots:sr.pivots,zeroControl:zr.val.toString()})}return out}
console.log(JSON.stringify({small:all(),large:large()},null,2));