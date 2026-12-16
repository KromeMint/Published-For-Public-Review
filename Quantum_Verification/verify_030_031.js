// Run with Node.js. Exact BigInt golden-pair arithmetic.
function verify(){
const z=[0n,0n],o=[1n,0n],phi=[0n,1n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>a.map(x=>-x),mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]],eq=(a,b)=>JSON.stringify(a,(_,x)=>typeof x==="bigint"?x.toString():x)===JSON.stringify(b,(_,x)=>typeof x==="bigint"?x.toString():x),sum=a=>a.reduce(add,z),check=(a,m)=>{if(!a)throw Error(m)};
const M=f=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>f(i,j))),I=M((i,j)=>i===j?o:z),X=M((i,j)=>i===(j^2)?o:z),Z=M((i,j)=>i===j?(j&2?neg(o):o):z),J=M((i,j)=>i===(j^1)?(j&1?neg(o):o):z),mm=(a,b)=>M((i,j)=>sum(a[i].map((x,k)=>mul(x,b[k][j])))),tr=a=>M((i,j)=>a[j][i]),plus=(...a)=>M((i,j)=>sum(a.map(x=>x[i][j]))),scm=(a,c)=>M((i,j)=>mul(a[i][j],c)),Y=mm(J,mm(X,Z));
const G=plus(scm(I,neg(phi)),mm(J,Y),scm(mm(J,X),[-1n,1n]));
const S=M((i,j)=>j&2?J[i][j]:I[i][j]);
check(eq(mm(tr(G),G),scm(I,[4n,0n])),"norm");let gp=I;for(let i=0;i<5;i++)gp=mm(G,gp);check(eq(gp,scm(I,[32n,0n])),"order");
check(eq(mm(tr(S),S),I),"S norm");const W=mm(G,S);
const re=add(W[0][0],W[2][2]),im=add(W[1][0],W[3][2]);check(eq(re,neg(phi))&&eq(im,neg(phi)),"trace");
const norm=a=>a[0]*a[0]+a[0]*a[1]-a[1]*a[1];check(norm(mul(phi,phi))===1n,"field norm");
let cases=0;for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)for(let c=-4;c<=4;c++)for(let d=-4;d<=4;d++){let x=[BigInt(a),BigInt(b)],y=[BigInt(c),BigInt(d)],n=add(mul(x,x),mul(y,y));for(let k=0;k<=3;k++)if(eq(n,[4n**BigInt(k),0n])){check(b===0&&d===0&&((a===0&&Math.abs(c)===2**k)||(c===0&&Math.abs(a)===2**k)),"dyadic phase");cases++}}
return {G_order:5,traceNumerators:[re,im].map(a=>a.map(String)),traceDenominator:2,projectiveInvariant:"phi^2/2",fieldNorm:"1/4",dyadicScalarSolutionsInBox:cases}
}
console.log(JSON.stringify(verify(),null,2));
