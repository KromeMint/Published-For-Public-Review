// Independent exact fixed-grid reproduction of the historical fixture.
function verify010(){
const X=[[[-1,1],[-1,0]],[[-1,0],[0,0]],[[1,0],[-1,-1]],[[0,-1],[0,0]],[[1,-1],[1,0]],[[0,1],[-1,1]],[[-1,0],[-1,-1]],[[-1,1],[1,-1]]].map(r=>r.flat().map(BigInt));
const B=X.flatMap(([a,b,c,d])=>[[a,b,c,d],[b,a+b,d,c+d]]);
const target=[[1n,1n,0n,1n],[-1n,2n,1n,0n]];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),chk=(v,m)=>{if(!v)throw Error(m)};
const gram=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>B.reduce((s,r)=>s+r[i]*r[j],0n)));
function det(A){if(!A.length)return 1n;return A[0].reduce((s,x,i)=>s+(i%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,j)=>j!==i))),0n);}
const minors=[1,2,3,4].map(n=>det(gram.slice(0,n).map(r=>r.slice(0,n))));chk(minors.every(x=>x>0n),"full rank");
function rnd(n,d){let s=n<0n?-1n:1n;n*=s;let q=n/d,r=n%d;if(2n*r>d||(2n*r===d&&q%2n===1n))q++;return s*q;}
function train(bits,steps,reverse=false){const D=1n<<BigInt(bits),T=target.map(w=>w.map(x=>x*D));let w=T.map(t=>t.map(()=>0n)),zero=null,maxden=1n,maxnum=0n,losses=[];const rows=reverse?[...B].reverse():B;for(let k=0;k<steps;k++){let loss=0n;const g=w.map((v,i)=>{const err=v.map((x,j)=>x-T[i][j]);const grad=[0n,0n,0n,0n];for(const r of rows){const z=dot(r,err);loss+=z*z;for(let j=0;j<4;j++)grad[j]+=2n*z*r[j];}return grad;});losses.push(String(loss));if(loss===0n&&zero===null)zero=k;w=w.map((v,i)=>v.map((x,j)=>rnd(40n*x-g[i][j],40n)));for(let x of w.flat()){const a=x<0n?-x:x;if(a>maxnum)maxnum=a;let d=D;while(d>1n&&x%2n===0n){x/=2n;d/=2n;}if(d>maxden)maxden=d;}}return {bits,zero,matched:w.every((v,i)=>v.every((x,j)=>x===T[i][j])),maxden:String(maxden),maxGridNumerator:String(maxnum),losses};}
const expected=[null,null,28,35,41],rows=[8,12,16,20,24].map((b,i)=>{const a=train(b,120),r=train(b,120,true);chk(JSON.stringify(a)===JSON.stringify(r),"reduction order");chk(a.zero===expected[i],"milestone index");delete a.losses;return a;});return {gram:gram.map(r=>r.map(String)),leadingMinors:minors.map(String),rows,exactReverseOrder:"PASS all five grids",scope:"integer reference to recorded coefficient loss and deterministic dyadic rounding, not physical training"};
}
console.log(JSON.stringify(verify010(),null,2));
