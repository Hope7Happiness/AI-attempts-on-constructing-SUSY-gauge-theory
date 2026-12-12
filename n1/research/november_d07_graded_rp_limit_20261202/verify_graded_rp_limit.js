// Exact integer complex Gram and finite sign controls.
// These are finite algebra fixtures, not a Wilson path-integral calculation.
const c=(r,i=0)=>[BigInt(r),BigInt(i)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[0],-a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const conj=a=>[a[0],-a[1]];
const norm2=a=>a[0]*a[0]+a[1]*a[1];
const abs=x=>x<0n?-x:x;
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const sum=xs=>xs.reduce(add,c(0));
let counts={gram:0,entry_error:0,hermitian:0,block:0,anchor:0,negative:0};
function ok(v,k){if(!v)throw Error(k);counts[k]++}
function form(A,v){return sum(v.flatMap((vi,i)=>v.map((vj,j)=>mul(conj(vi),mul(A[i][j],vj)))))}
let seed=123456789;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const rv=()=>c(rand(5)-2,rand(5)-2);
const err=[c(0),c(1),c(-1),c(0,1),c(0,-1)];
for(let d=1;d<=6;d++)for(let f=0;f<1000;f++){
 let x=Array.from({length:d},()=>Array.from({length:4},rv));
 let H=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>sum(x[i].map((a,k)=>mul(conj(a),x[j][k])))));
 let E=Array.from({length:d},()=>Array.from({length:d},()=>err[rand(5)]));
 let G=H.map((row,i)=>row.map((a,j)=>add(a,E[i][j])));
 let v=Array.from({length:d},rv),h=form(H,v),g=form(G,v),q=d*1;
 let n2=v.map(norm2).reduce((a,b)=>a+b,0n);
 ok(h[1]===0n&&h[0]>=0n,"gram");
 let bound=BigInt(q)*n2;
 let dif=sub(g,h);
 ok(norm2(dif)<=bound*bound&&g[0]>=-bound&&abs(g[1])<=bound,"entry_error");
 let anti=G.map((row,i)=>row.map((a,j)=>sub(a,conj(G[j][i]))));
 let a=form(anti,v);ok(a[0]===0n&&abs(a[1])<=2n*bound,"hermitian");
}
for(let f=0;f<1000;f++){
 let v=Array.from({length:4},rv);
 let E=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>((i<2)!==(j<2))?err[rand(5)]:c(0)));
 let q=form(E,v),n2=v.map(norm2).reduce((a,b)=>a+b,0n);
 ok(norm2(q)<=4n*n2*n2,"block")
}
for(let p of [0,1])for(let q of [0,1])for(let a of [0,1]){
 let reverse=(p*a)%2?-1:1,cross=(a*q)%2?-1:1;
 if(p===q)ok(reverse*cross===1,"anchor");
}
let Bad=[[c(4),c(-3),c(-3)],[c(-3),c(4),c(-3)],[c(-3),c(-3),c(4)]];
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
 ok(Bad[i][i][0]>0n&&Bad[j][j][0]>0n&&Bad[i][i][0]*Bad[j][j][0]-norm2(Bad[i][j])===7n,"negative");
}
ok(eq(form(Bad,[c(1),c(1),c(1)]),c(-6)),"negative");
ok(eq(form([[c(1),c(2)],[c(2),c(1)]],[c(1),c(-1)]),c(-2)),"negative");
ok(eq(form([[c(1,1)]],[c(1)]),c(1,1)),"negative");
ok(eq(form([[c(1),c(0)],[c(0),c(-1)]],[c(0),c(1)]),c(-1)),"negative");
// Raw denominator and odd anchor exact cross-multiplication: with
// Z=1/n or c=1/n, the raw error is 1/n but divided error is 1.
// Check the nonunit rational parameters without floating division.
let n=17n, Znum=1n, Inum=-1n, Enum=1n;
ok(Inum===-Znum && Enum===Znum && n>1n,"negative");
let cnum=1n,cden=23n; // physical negative entry −1, doubled raw −1/23
let doubledNum=-1n,doubledDen=23n;
ok(doubledNum*cden===-cnum*doubledDen,"negative");
console.log(counts);
