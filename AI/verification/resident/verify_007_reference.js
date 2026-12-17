// Independent mathematical reference for IAM-AI-007; no M2 backend or physical carrier simulation.
function verify007(){
  // Reference-only fixture. Integer head coefficients are scaled by two.
  const samples=[[0,0],[0,1],[1,0],[1,1]], labels={AND:[0,0,0,1],OR:[0,1,1,1],XOR:[0,1,1,0],NAND:[1,1,1,0]};
  const feat=([x,y])=>[x,y,Math.max(0,x+y-1),1];
  const pred=(w,xy)=>Number(w.reduce((s,v,i)=>s+v*feat(xy)[i],0)>0);
  const check=(b,s)=>{if(!b)throw Error(s)};
  const table=w=>samples.map(x=>pred(w,x));
  const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const train=(w,t)=>{let updates=0;for(let epoch=1;epoch<=40;epoch++){let errs=0;for(let i=0;i<4;i++){const d=t[i]-pred(w,samples[i]);if(d){errs++;updates++;w=w.map((v,j)=>v+d*feat(samples[i])[j]);}}if(!errs)return {w,epoch,updates};}throw Error("training cap");};
  const slots=Array(4).fill(null);let generation=0;
  const get=h=>{check(slots[h.slot]&&slots[h.slot].g===h.g,"stale");return slots[h.slot];};
  const birth=p=>{const w=p?get(p).w:[0,0,2,-1];const i=slots.indexOf(null);if(i<0)return null;const g=++generation;slots[i]={g,w:[...w]};return {slot:i,g};};
  const request=(p,t)=>eq(table(get(p).w),t)?p:birth(p);
  const fit=(h,t)=>{const r=train(get(h).w,t);get(h).w=r.w;return r;};
  const drop=h=>{get(h);slots[h.slot]=null;};
  const root=birth(null);check(eq(table(get(root).w),labels.AND),"AND");check(eq(request(root,labels.AND),root),"no birth");
  const c=request(root,labels.OR), or=fit(c,labels.OR);
  const d=request(c,labels.XOR), xor=fit(d,labels.XOR);
  drop(c);const s=request(root,labels.NAND), nand=fit(s,labels.NAND);
  check(c.slot===s.slot&&c.g!==s.g,"reuse");
  let stale=false;try{get(c)}catch{stale=true}check(stale,"stale");
  check(eq(table(get(root).w),labels.AND)&&eq(table(get(d).w),labels.XOR)&&eq(table(get(s).w),labels.NAND),"isolation");
  check(eq([or.epoch,or.updates,xor.epoch,xor.updates,nand.epoch,nand.updates],[3,3,10,20,6,12]),"training counts");
  const fourth=birth(root), snapshot=JSON.stringify(slots), g0=generation;
  check(birth(root)===null&&snapshot===JSON.stringify(slots)&&g0===generation,"full no mutation");
  drop(fourth);const retry=birth(root);check(retry&&retry.slot===fourth.slot&&retry.g!==fourth.g,"retry");
  for(const h of [root,d,s,retry])drop(h);
  check(slots.every(x=>x===null),"cleanup");
  return {OR:or,XOR:xor,NAND:nand,tests:"truth tables, inheritance, no-op, isolation, stale handle, exhaustion, retry, cleanup PASS",scope:"independent integer reference; not M2 backend"};
}
console.log(JSON.stringify(verify007(),null,2));
