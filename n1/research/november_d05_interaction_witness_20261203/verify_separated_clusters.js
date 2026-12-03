"use strict";
const ck=(b,msg)=>{if(!b)throw Error(msg)};
const conv=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
const scl=(a,k)=>a.map(x=>x*k);
function pfpoly(B,g,ids){
 if(ids.length===0)return [1n];if(ids.length%2)return [0n];
 let p=[0n];
 for(let j=1;j<ids.length;j++){
  const u=ids[0],v=ids[j],r=ids.filter((_,i)=>i!==0&&i!==j),s=BigInt(j%2?1:-1);
  const coeff=B[u][v]*s,q=g[u]===g[v]?[coeff]:[0n,coeff];
  p=add(p,conv(q,pfpoly(B,g,r)));
 }
 return p;
}
function fixture(sz,seed){
 let g=sz.flatMap((n,i)=>Array(n).fill(i)),n=g.length;
 let B=Array.from({length:n},()=>Array(n).fill(0n));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){B[i][j]=BigInt((seed*(i+3)*(j+2)+i*i+7*j)%17-8);B[j][i]=-B[i][j];}
 return {g,B};
}
let pf=0,cum=0,skew=0,ratio=0;
for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++)if(a+b+c<=10)
for(let seed=1;seed<=7;seed++){
 let sizes=[a,b,c],{g,B}=fixture(sizes,seed),ids=g.map((_,i)=>i),p=pfpoly(B,g,ids);
 let noCross=1n;
 for(let i=0;i<3;i++)noCross*=pfpoly(B,g,ids.filter(j=>g[j]===i))[0];
 ck(p[0]===noCross,"complete internal Wick");
 if(sizes.every(n=>n%2===0))ck((p[1]||0n)===0n,"even crossed group needs two edges");
 else ck(p[0]===0n,"odd group no-cross zero");
 pf++;
}
for(let a of [0,2,4])for(let b of [0,2,4])for(let c of [0,2,4])if(a+b+c<=10)
for(let seed=1;seed<=9;seed++){
 const sizes=[a,b,c],S=[fixture(sizes,seed),fixture(sizes,seed+17)];
 let W=Array.from({length:2},(_,s)=>Array.from({length:3},(_,i)=>BigInt((seed+s+2*i)%5-2)));
 function M(mask){let p=[0n];for(let s=0;s<2;s++){
  let {g,B}=S[s],ids=g.map((_,i)=>i).filter(j=>mask>>g[j]&1),w=1n;
  for(let i=0;i<3;i++)if(mask>>i&1)w*=W[s][i];
  p=add(p,scl(pfpoly(B,g,ids),w));
 }return p;}
 function R(mask){let p=0n;for(let s=0;s<2;s++){
  let {g,B}=S[s],z=1n;
  for(let i=0;i<3;i++)if(mask>>i&1)z*=W[s][i]*pfpoly(B,g,g.map((_,j)=>j).filter(j=>g[j]===i))[0];
  p+=z;
 }return p;}
 let p=scl(M(7),4n);
 for(let i=0;i<3;i++)p=add(p,scl(conv(M(1<<i),M(7^(1<<i))),-2n));
 p=add(p,scl(conv(conv(M(1),M(2)),M(4)),2n));
 let r=4n*R(7)-2n*(R(1)*R(6)+R(2)*R(5)+R(4)*R(3))+2n*R(1)*R(2)*R(4);
 ck(p[0]===r&&(p[1]||0n)===0n,"connected cumulant replacement");
 cum++;
}
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0n)));
const neg=A=>A.map(r=>r.map(x=>-x));
const zero=n=>Array.from({length:n},()=>Array(n).fill(0n));
for(let n of [2,4,6])for(let sd=1;sd<=17;sd++){
 let C=zero(n),K=zero(n),I=zero(n);
 for(let j=0;j<n;j+=2){C[j][j+1]=1n;C[j+1][j]=-1n;}
 for(let i=0;i<n;i++){I[i][i]=1n;for(let j=i+1;j<n;j++){K[i][j]=BigInt((sd*(i+1)*(j+3)+j)%9-4);K[j][i]=-K[i][j];}}
 let CI=neg(C),H=mul(CI,K),Q=I;
 for(let l=0;l<=6;l++){let B=mul(Q,CI);for(let i=0;i<n;i++)for(let j=0;j<n;j++)ck(B[i][j]===-B[j][i],"truncated skew covariance term");Q=mul(Q,H);skew++;}
}
for(let c=1n;c<=5n;c++)for(let j=-2n;j<=5n;j++)for(let w=-4n;w<=7n;w++){
 ck(c*(j-w)===c*(c-w)+c*(j-c),"matched Wick ratio numerator");ratio++;
}
console.log("PASS Wick="+pf+" cumulant="+cum+" skew="+skew+" ratio="+ratio+" total="+(pf+cum+skew+ratio));
