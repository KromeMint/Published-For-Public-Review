// Exact integer numerator certificate. Run with Node.js.
const I=[[1,0],[0,1]],X=[[0,1],[1,0]],Z=[[1,0],[0,-1]],J=[[0,-1],[1,0]],B=[[1,1],[1,-1]],C=[[1,-1],[1,1]];
const tr=m=>m[0].map((_,i)=>m.map(r=>r[i]));
const mm=(a,b)=>a.map(r=>tr(b).map(c=>r.reduce((s,x,i)=>s+x*c[i],0)));
const kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>x*y))));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),scale=(a,k)=>a.map(r=>r.map(x=>x*k));
const A=kron(B,C),I4=kron(I,I),J4=kron(I,J),Xd=kron(X,I),Zd=kron(Z,I);
function check(x){if(!x)throw Error("certificate failure")}
check(eq(mm(tr(A),A),scale(I4,4)));
check(eq(mm(A,A),scale(J4,4)));
check(eq(mm(A,J4),mm(J4,A)));
check(eq(mm(mm(A,Zd),tr(A)),scale(Xd,4)));
check(eq(mm(mm(A,Xd),tr(A)),scale(Zd,4)));
let n=0;for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){let s=a+b,d=a-b;check(s*s+d*d===2*(a*a+b*b)&&(s+d)/2===a&&(s-d)/2===b);n++}
let m=0;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){let v=[a,b,c,d],out=A.map(r=>r.reduce((s,x,i)=>s+x*v[i],0));check(out.reduce((s,x)=>s+x*x,0)===4*v.reduce((s,x)=>s+x*x,0));m++}
console.log(JSON.stringify({status:"PASS",numerator:A,integerPairCases:n,fourLabelCases:m},null,2));
