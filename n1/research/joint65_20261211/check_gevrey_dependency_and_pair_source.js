// Exact finite algebra fixtures; not physical Haar integration or an analytic review.
const test = function(){
"use strict";
let count=0;const ok=(v,m)=>{if(!v)throw Error(m+" at "+count);count++};
const abs=x=>x<0n?-x:x;
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const bit=x=>31-Math.clz32(x&-x);
const N=24,full=(1<<N)-1,PM=(1<<12)-1;
const pc=Array.from({length:1<<12},(_,p)=>{let m=0;for(let i=0;i<12;i++)if(p&(1<<i))m|=3<<(2*i);return m});
function pfFactory(A){const cache=new Map([[0,1n]]);function pf(m){if(cache.has(m))return cache.get(m);const i=bit(m),r=m^(1<<i);let s=0n,sign=1n;for(let p=r;p;p&=p-1){let j=bit(p);if(A[i][j])s+=sign*A[i][j]*pf(r^(1<<j));sign=-sign}cache.set(m,s);return s}return pf}
const chir=i=>((i>>1)%6)<3?1n:-1n;
function fixture(singular,seed){
 const D=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?48n:0n));
 function same(p,q,a){for(let i=0;i<2;i++)D[2*p+i][2*q+i]=D[2*q+i][2*p+i]=a}
 function opposite(p,q,a){for(let i=0;i<2;i++){let v=i?-a:a;D[2*p+i][2*q+i]=v;D[2*q+i][2*p+i]=-v}}
 if(singular){for(const p of [0,6])for(let i=0;i<2;i++)D[2*p+i][2*p+i]=12n;same(0,6,-12n)}
 else same(0,6,BigInt(4+seed));
 same(1,7,-7n);same(2,8,4n);same(3,9,-6n);same(4,10,3n);
 opposite(1,3,2n);opposite(7,10,-4n);opposite(2,11,3n);return D
}
const cover=J=>{let p=0;for(let i=0;i<12;i++)if(J&(3<<(2*i)))p|=1<<i;return p};
for(let seed=1;seed<=3;seed++)for(const singular of [false,true]){
 const D=fixture(singular,seed), A=D.map((_,i)=>D[i^1].map(v=>i%2?-v:v));
 for(let i=0;i<N;i++){let row=0n,col=0n;for(let j=0;j<N;j++){ok(A[i][j]===-A[j][i],"charge");ok(D[j][i]===chir(i)*chir(j)*D[i][j],"chirality");row+=abs((i===j?48n:0n)-D[i][j]);col+=abs((i===j?48n:0n)-D[j][i])}ok(row<=48n&&col<=48n,"disk certificate")}
 const pf=pfFactory(A),shift=q=>pfFactory(A.map((row,i)=>row.map((v,j)=>v+(j===(i^1)?(i%2?-q:q):0n)))),plus=shift(1n),minus=shift(-1n);
 ok(singular?pf(full)===0n:pf(full)>0n,"vacuum");
 for(let P=0;P<=PM;P++)ok(pf(full^pc[P])>=0n&&plus(full^pc[P])>=0n,"pair positivity");
 let Js=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)Js.push((1<<i)|(1<<j));
 for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)for(let k=j+1;k<N;k++)for(let l=k+1;l<N;l++)if((i+3*j+5*k+7*l)%17===seed)Js.push((1<<i)|(1<<j)|(1<<k)|(1<<l));
 for(let p=0;p<=PM;p+=17)Js.push(pc[p]);
 for(const J of Js){
 const k=pop(J)/2,T=cover(J),t=pop(T),sat=plus(full^pc[T]),price=97n**BigInt(t-k)*sat;
 ok(abs(plus(full^J))<=price,"positive pair support cofactor");
 ok(abs(minus(full^J))<=price,"negative pair support cofactor");
 // Check complete expansion and its noncancelling majorant on a representative subset.
 if(pop(J)<=4&&J%31===seed){
 let valid=0;for(let p=0;p<12;p++)if(!(J&pc[1<<p]))valid|=1<<p;
 let neg=0n,pos=0n,major=0n;
 for(let P=valid;;P=(P-1)&valid){
 const z=pf(full^(J|pc[P]));const u=pop(P&T);
 ok(abs(z)<=96n**BigInt(t-u-k)*pf(full^pc[T|P]),"exact coefficient Schur comparison");
 pos+=z;neg+=(pop(P)%2?-z:z);major+=abs(z);if(P===0)break;
 }
 ok(pos===plus(full^J)&&neg===minus(full^J),"full signed mass expansion");
 ok(major<=price,"noncancelling pair bound");
 }
 }
}
function choose(n,k){let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r}
for(let k=1;k<=12;k++)for(let t=k;t<=Math.min(12,2*k);t++)for(let a=0;a<=6;a++){let b=t-a;if(b<0||b>6)continue;
 ok(choose(6,a)*choose(6,b)<=6n**BigInt(t),"pair to scalar coefficient");
 // Physical q=1/12: (8+q)^(t-k) 6^t/(1+q)^t <=
 // (8+q)^k 6^(2k)/(1+q)^(2k).
 ok(97n**BigInt(t-k)*6n**BigInt(t)*13n**BigInt(2*k-t)<=97n**BigInt(k)*6n**BigInt(2*k),"uniform source-degree price")
}
function det(A){if(!A.length)return 1n;let v=0n;for(let j=0;j<A.length;j++)v+=(j%2?-1n:1n)*A[0][j]*det(A.slice(1).map(r=>r.filter((_,l)=>l!==j)));return v}
for(let f=0;f<16;f++){let A=Array.from({length:4},(_,i)=>Array.from({length:8},(_,j)=>BigInt((i*11+j*7+f*(i+j+1))%13-6)));let sum=0n;for(let m=0;m<256;m++)if(pop(m)===4)sum+=abs(det(A.map(r=>r.filter((_,i)=>m&(1<<i)))));let prod=A.reduce((p,r)=>p*r.reduce((s,v)=>s+abs(v),0n),1n);ok(sum<=prod,"row envelope exterior sum")}
for(let den=2;den<=40;den++)for(let u=-den;u<=den;u++)for(let v=-den;v<=den;v++)if(4*(u*u+v*v)<=den*den)ok(9*den*(den+u)>=2*((den+u)**2+v*v),"Cauchy circle real reciprocal bound");
for(let n=0;n<=80;n++){let sum=0n,f=1n;for(let j=1;j<=n;j++)f*=BigInt(j);for(let k=0;k<=n;k++){let c=choose(n,k);ok(c>=1n,"Gevrey Leibniz coefficient");sum+=f*f/c;}ok(sum<=(BigInt(n)+1n)*f*f,"Gevrey product bound")}
for(let a=-8;a<=8;a++)for(let b=-8;b<=8;b++)for(let n=0;n<=12;n++){let s=0n;for(let j=0;j<=n;j++)s+=choose(n,j)*BigInt(a)**BigInt(j)*BigInt(b)**BigInt(n-j);ok(s===BigInt(a+b)**BigInt(n),"phase regrouping formal coefficients")}
return count
};
console.log(test() + ' exact assertions passed');
