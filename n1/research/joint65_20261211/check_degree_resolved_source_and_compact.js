// Exact integer checks for degree-resolved doubled sources and onsite invoices.
// Synthetic complete charge-pair fixtures; no physical Haar integral.
"use strict";
let checks=0;
function ok(v){if(!v)throw Error("assertion "+checks);checks++}
const z=(a,b=0n)=>[BigInt(a),BigInt(b)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const sq=a=>a[0]*a[0]+a[1]*a[1];
function bin(n,k){if(k<0||k>n)return 0n;let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n-i+1)/BigInt(i);return b}
function pop(m){let n=0;while(m){m&=m-1;n++}return n}
function fixture(pairs){
 // [b, inverse height]; null b is an exact zero-mode charge pair.
 // Common denominator per pair: inverseHeight*(1+b*b), or inverseHeight for zero.
 let factors=pairs.map(([b,h])=>b===null?[z(0),z(1)]:[z(h,-h*b),z(b*b,b)]);
 let p=[z(1)];
 for(let [a,b] of factors){let q=Array.from({length:p.length+1},()=>z(0));for(let k=0;k<p.length;k++){q[k]=add(q[k],mul(p[k],a));q[k+1]=add(q[k+1],mul(p[k],b))}p=q}
 let d=p.findIndex(a=>sq(a)!==0n);
 for(let k=0;k<p.length;k++){ok(p[k][1]===0n);ok(p[k][0]>=0n);if((k-d)%2!==0)ok(sq(p[k])===0n)}
 let at=k=>k<0||k>=p.length?0n:p[k][0];
 for(let mask=0;mask<1<<pairs.length;mask++){
   let k=pop(mask),v=z(1);
   for(let i=0;i<factors.length;i++)v=mul(v,factors[i][(mask>>i)&1]);
   let bound=(k-d)%2===0?at(k)**2n:at(k-1)*at(k+1);
   ok(sq(v)<=bound);
   let c=0n;for(let i=0;i<=2*k;i++)c+=at(i)*at(2*k-i);
   ok(sq(v)<=c);
 }
}
for(let d=0;d<=6;d++){
 let a=Array.from({length:d},()=>[null,2]);
 while(a.length+2<=6){let b=a.length+1;a.push([b,2],[-b,2])}
 while(a.length<6)a.push([0,3]);
 fixture(a);
}
for(let d=0;d<=4;d++){
 let a=Array.from({length:d},(_,i)=>[null,2+i%2]);
 while(a.length+2<=12){let b=a.length+1,h=2+a.length%3;a.push([b,h],[-b,h])}
 while(a.length<12)a.push([0,3]);
 fixture(a);
}
function pfFixture(v){
 const n=v.reduce((s,x)=>s+x*x,0n),den=n*n;
 const O=v.map((x,i)=>v.map((y,j)=>(i===j?n:0n)-2n*x*y));
 const C=O.map(a=>O.map(b=>{let s=0n;for(let i=0;i<12;i+=2)s+=a[i]*b[i+1]-a[i+1]*b[i];return s}));
 for(let i=0;i<12;i++)for(let j=0;j<12;j++){
  ok(C[i][j]===-C[j][i]);
  let a=0n;for(let k=0;k<12;k++)a+=C[i][k]*C[j][k];ok(a===(i===j?den*den:0n));
 }
 const memo=new Map([[0,1n]]);
 function pf(mask){if(memo.has(mask))return memo.get(mask);let i=0;while(!(mask&(1<<i)))i++;let rest=mask^(1<<i),s=0n,sign=1n;for(let j=i+1;j<12;j++)if(rest&(1<<j)){s+=sign*C[i][j]*pf(rest^(1<<j));sign=-sign}memo.set(mask,s);return s}
 for(let j=0;j<=6;j++){
  let s=0n,l=0n;
  for(let mask=0;mask<4096;mask++)if(pop(mask)===2*j){let a=pf(mask);s+=a*a;l+=a<0n?-a:a}
  ok(s===bin(6,j)*den**BigInt(2*j));
  ok(l*l<=bin(12,2*j)*s);
  ok(l<=4n**BigInt(j)*bin(6,j)*den**BigInt(j));
 }
}
for(let i=0;i<10;i++)pfFixture(Array.from({length:12},(_,j)=>BigInt(((i+2)*(j+3)+j*j)%17-8)));
for(let j=0;j<=6;j++)ok(bin(12,2*j)<=11n**BigInt(j)*bin(6,j));
for(let cap=1n;cap<=9n;cap++)for(let a=0n;a<=cap;a++)for(let c=1n;c<=6n;c++){
 let f=(1n+c*a)**6n,F=(1n+c*cap)**6n;
 ok(cap*(f-1n)<=a*(F-1n));
}
console.log(checks+" exact assertions passed");
