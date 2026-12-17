// Checkpoint 086: exact physical-symbol representation and bandwidth envelope.
// Run: node verify_086_packed_protection.js
const check=(v,m)=>{if(!v)throw Error(m)},red=v=>(v%30+30)%30;
const trip=[];for(let a=0;a<5;a++)for(let b=a+1;b<5;b++)for(let c=b+1;c<5;c++)trip.push([a,b,c]);
const A=Array.from({length:7},(_,r)=>Array.from({length:10},(_,j)=>r<5?+trip[j].includes(r):r===5?(j+1)%2:(j+1)%3));
const cols=Array.from({length:17},(_,i)=>A.map((r,j)=>i<10?r[i]:-(i-10===j)));
const syn=w=>A.reduce((k,r,i)=>30*k+red(r.reduce((s,c,j)=>s+c*w[j],-w[10+i])),0);
const key=(i,d,j=-1,e=0)=>cols[i].reduce((k,c,r)=>30*k+red(c*d+(j<0?0:cols[j][r]*e)),0);
const M=new Map(),stat={singleSyndromes:0,doubleSyndromes:0,boundedReductionChecks:0,packedRoundtripSymbols:0,packedIsolationChecks:0,oneBitCorrected:0,twoBitsSameSymbolCorrected:0,twoBitsDifferentSymbolsRejected:0,invalidReceivedCases:0,rawSingleSymbolCases:0,rawDoubleSymbolCases:0,legacyInvalidZeroWitnesses:0};
for(let i=0;i<17;i++)for(let d=1;d<30;d++){let k=key(i,d);check(k&&!M.has(k),"single syndrome");M.set(k,[i,d]);stat.singleSyndromes++}
for(let i=0;i<17;i++)for(let j=i+1;j<17;j++)for(let d=1;d<30;d++)for(let e=1;e<30;e++){let k=key(i,d,j,e);check(k&&!M.has(k),"double syndrome");stat.doubleSyndromes++}
function reduceBounded(v){if(v>=240)v-=240;if(v>=120)v-=120;if(v>=60)v-=60;if(v>=30)v-=30;return v}
const maxRawSum=Math.max(...A.map(r=>31*r.reduce((s,x)=>s+x,0)));
for(let x=0;x<=maxRawSum;x++){check(reduceBounded(x)===x%30,"bounded reducer");stat.boundedReductionChecks++}
function encode(v){let a=new Uint8Array(17);a.set(v);for(let r=0;r<7;r++)a[10+r]=reduceBounded(A[r].reduce((s,x,j)=>s+x*v[j],0));return a}
function fastClean(w){for(let i=0;i<17;i++)if(w[i]>=30)return false;for(let r=0;r<7;r++)if(reduceBounded(A[r].reduce((s,x,j)=>s+x*w[j],0))!==w[10+r])return false;return true}
function decode(input){
 let w=input.slice(),invalid=-1;
 for(let i=0;i<17;i++)if(w[i]>=30){if(invalid!==-1)return {status:"reject"};invalid=i;w[i]=0}
 let k=syn(w),q=M.get(k);
 if(invalid!==-1){
  // A known erasure is repaired only when it alone explains the syndrome.
  if(k&&(!q||q[0]!==invalid))return {status:"reject"};
  if(k)w[invalid]=red(-q[1]);
  check(fastClean(w),"invalid repair");
  return {status:"correct",word:w};
 }
 if(!k)return {status:"clean",word:w};
 if(!q)return {status:"reject"};
 w[q[0]]=red(w[q[0]]-q[1]);check(fastClean(w),"valid repair");
 return {status:"correct",word:w}
}
function same(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i])}
let z=encode(Array(10).fill(0));for(let j=0;j<10;j++){let a=z.slice();a[j]=30;check(syn(a)===0&&!fastClean(a),"raw 30 aliases zero");check(same(decode(a).word,z),"invalid zero repair");stat.legacyInvalidZeroWitnesses++}
// Exact 85-bit stream: codeword i starts at bit 85i; symbol j occupies five little-endian bits.
// Read/write crosses byte boundaries without changing neighbouring bits.
function put(a,i,j,x){let b=85*i+5*j,o=Math.floor(b/8),s=b%8,m=31<<s,v=(a[o]|((a[o+1]||0)<<8));v=(v&~m)|(x<<s);a[o]=v&255;if(s>3)a[o+1]=v>>>8}
function get(a,i,j){let b=85*i+5*j,o=Math.floor(b/8),s=b%8;return ((a[o]|((a[o+1]||0)<<8))>>>s)&31}
function pack(a,i,w){for(let j=0;j<17;j++)put(a,i,j,w[j])}
function unpack(a,i){return Uint8Array.from({length:17},(_,j)=>get(a,i,j))}
let seed=0xc6b1a8f9;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
const n=4096,buf=new Uint8Array(Math.ceil(n*85/8)),words=[];
for(let i=0;i<n;i++){let w=encode(Uint8Array.from({length:10},()=>rng()%30));words.push(w);pack(buf,i,w)}
for(let i=0;i<n;i++){check(same(words[i],unpack(buf,i)),"packed round trip");stat.packedRoundtripSymbols+=17}
for(let i=0;i<n;i++){let w=words[i].slice();w[i%17]=(w[i%17]+1)%32;pack(buf,i,w);check(same(unpack(buf,i),w),"update");if(i){check(same(unpack(buf,i-1),words[i-1]),"left neighbour");stat.packedIsolationChecks++}if(i+1<n){check(same(unpack(buf,i+1),words[i+1]),"right neighbour");stat.packedIsolationChecks++}pack(buf,i,words[i])}
// Exhaust all one/two raw symbol replacements on two base words, including invalid values.
// Distinct symbol positions are the same distance contract as original code.
for(let base of [words[0],words[1]]){for(let i=0;i<17;i++)for(let x=0;x<32;x++)if(x!==base[i]){let w=base.slice();w[i]=x;let d=decode(w);check(d.status==="correct"&&same(d.word,base),"raw single");stat.rawSingleSymbolCases++}
for(let i=0;i<17;i++)for(let j=i+1;j<17;j++)for(let x=0;x<32;x++)if(x!==base[i])for(let y=0;y<32;y++)if(y!==base[j]){let w=base.slice();w[i]=x;w[j]=y;check(decode(w).status==="reject","raw double");stat.rawDoubleSymbolCases++}}
// Enumerate one and two actual packed-bit toggles at all eight alignment phases over 64 words.
function flip(a,b){a[b>>3]^=1<<(b&7)}
for(let i=0;i<64;i++){let base=words[i],start=85*i;for(let j=0;j<85;j++){flip(buf,start+j);let w=unpack(buf,i),d=decode(w);if(w.some(x=>x>=30))stat.invalidReceivedCases++;check(d.status==="correct"&&same(d.word,base),"single physical bit");stat.oneBitCorrected++;flip(buf,start+j)}
for(let j=0;j<85;j++)for(let k=j+1;k<85;k++){flip(buf,start+j);flip(buf,start+k);let w=unpack(buf,i),d=decode(w);if(w.some(x=>x>=30))stat.invalidReceivedCases++;if(Math.floor(j/5)===Math.floor(k/5)){check(d.status==="correct"&&same(d.word,base),"two bits same symbol");stat.twoBitsSameSymbolCorrected++}else{check(d.status==="reject","two bits distinct");stat.twoBitsDifferentSymbolsRejected++}flip(buf,start+k);flip(buf,start+j)}}
for(let i=0;i<n;i++)check(same(unpack(buf,i),words[i]),"final packed state");
// Full 085 population: 216 two-codeword moment banks, plus R/T/H/odd banks.
const bankWords=[...Array(216).fill(27931*2),2592,2592,77760,108000],N=bankWords.reduce((s,x)=>s+x,0),raw=N*17,packed=Math.ceil(N*85/8),bankPacked=bankWords.reduce((s,x)=>s+Math.ceil(x*85/8),0),aligned96=N*12,aligned128=N*16;
check(N===12257136&&raw===208371312,"085 resident accounting");
const peak=19.2e9,rate=250000,interval=30,layouts=[["byte symbols",raw],["85-bit continuous",packed],["85-bit per-bank",bankPacked],["96-bit aligned",aligned96],["128-bit aligned",aligned128]].map(([name,bytes])=>({name,bytes,scanGBpsAt250k:bytes*rate/interval/1e9,idealMaxTicksAt30:peak*interval/bytes,minimumIntervalTicksAt250k:Math.ceil(bytes*rate/peak),idealScanMs:bytes/peak*1000}));
const targetRates=[1000,4000,10000,250000].map(ticks=>({ticks,packedScanGBps:packed*ticks/30/1e9,byteScanGBps:raw*ticks/30/1e9}));
const lanes=[100e6,200e6,250e6].map(f=>({clockHz:f,idealPackedWordsPerSecond:peak/(85/8),lanesNeededAt250k:Math.ceil(N*rate/30/f),idealLanesFedByDDR:peak/(85/8)/f}));
console.log(JSON.stringify({stat,rows:A,rowMaxRawSums:A.map(r=>31*r.reduce((s,x)=>s+x,0)),samplePackedBytes:buf.length,bankCount:bankWords.length,N,raw,packed,bankPacked,aligned96,aligned128,peakDDRBytesPerSecond:peak,targetTicksPerSecond:rate,interval,layouts,targetRates,lanes},null,2));