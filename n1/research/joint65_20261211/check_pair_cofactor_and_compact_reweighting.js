// Exact integer fixtures; no physical Haar integration.
const test = function(){
"use strict";
let nchecks=0;
function ok(x,m){if(!x)throw Error(m);++nchecks;}
function abs(x){return x<0n?-x:x;}
function pop(x){let n=0;for(;x;x&=x-1)++n;return n;}
function bit(x){return 31-Math.clz32(x&-x);}
function pfFactory(A){
 const cache=new Map([[0,1n]]);
 function pf(mask){if(cache.has(mask))return cache.get(mask);
 const i=bit(mask),rem=mask^(1<<i);let s=0n,sign=1n;
 for(let m=rem;m;m&=m-1){const j=bit(m);if(A[i][j])s+=sign*A[i][j]*pf(rem^(1<<j));sign=-sign;}cache.set(mask,s);return s;}
 return pf;
}
const N=24,full=(1<<N)-1,pairMask=(1<<12)-1;
const pc=Array.from({length:1<<12},(_,p)=>{let m=0;for(let i=0;i<12;i++)if(p&(1<<i))m|=3<<(2*i);return m;});
const siteMasks=[(1<<12)-1,((1<<12)-1)<<12];
const chir=i=>((i>>1)%6)<3?1n:-1n;
function chargeTimes(D){return D.map((_,i)=>D[i^1].map(v=>i%2?-v:v));}
function fixture(singular){
 const D=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?48n:0n));
 function same(p,q,a){for(let i=0;i<2;i++)D[2*p+i][2*q+i]=D[2*q+i][2*p+i]=a;}
 function opposite(p,q,a){for(let i=0;i<2;i++){let v=i?-a:a;D[2*p+i][2*q+i]=v;D[2*q+i][2*p+i]=-v;}}
 if(singular){for(const p of [0,6])for(let i=0;i<2;i++)D[2*p+i][2*p+i]=12n;same(0,6,-12n);}
 else same(0,6,5n);
 same(1,7,-7n);same(2,8,4n);same(3,9,-6n);same(4,10,3n);
 opposite(1,3,2n);opposite(7,10,-4n);opposite(2,11,3n);return D;
}
for(const singular of [false,true]){
 const D=fixture(singular),A=chargeTimes(D);
 for(let i=0;i<N;i++){let row=0n,col=0n;
 for(let j=0;j<N;j++){
 ok(A[i][j]===-A[j][i],"charge");ok(D[j][i]===chir(i)*chir(j)*D[i][j],"chirality");
 row+=abs((i===j?48n:0n)-D[i][j]);col+=abs((i===j?48n:0n)-D[j][i]);}
 ok(row<=48n&&col<=48n,"disk certificate");}
 const pf=pfFactory(A);
 const shift=q=>pfFactory(A.map((row,i)=>row.map((v,j)=>v+(j===(i^1)?(i%2?-q:q):0n))));
 const plus=shift(1n),minus=shift(-1n);
 for(let p=0;p<=pairMask;p++)ok(pf(full^pc[p])>=0n,"every independent pair coefficient");
 ok(singular?pf(full)===0n:pf(full)>0n,"singularity fixture");
 for(const S of siteMasks){
 const sat=plus(full^S);ok(sat>0n,"local saturation");
 for(let J=S;;J=(J-1)&S){const d=pop(J);
 if(d%2===0){
 let valid=0;for(let p=0;p<12;p++)if(!(J&pc[1<<p]))valid|=1<<p;
 let pos=0n,neg=0n,major=0n;
 for(let P=valid;;P=(P-1)&valid){const z=pf(full^(J|pc[P]));pos+=z;neg+=(pop(P)%2?-z:z);major+=abs(z);if(P===0)break;}
 ok(pos===plus(full^J),"positive shift full coefficient expansion");
 ok(neg===minus(full^J),"negative shift full coefficient expansion");
 ok(abs(neg)<=major,"absolute polynomial majorant");
 ok(major<=97n**BigInt(6-d/2)*sat,"support-local signed cofactor bound");}
 if(J===0)break;}
 }
}
// Four integrated, four original exterior and four independent probe coordinates.
const one=()=>new Map([[0,1n]]);
function mon(mask,c=1n){return new Map([[mask,c]]);}
function add(a,b){const z=new Map(a);for(const [m,c]of b){let d=(z.get(m)||0n)+c;if(d)z.set(m,d);else z.delete(m);}return z;}
function scale(a,k){return new Map([...a].filter(([m,c])=>c*k).map(([m,c])=>[m,c*k]));}
function mul(a,b){const z=new Map();for(const [i,c]of a)for(const [j,d]of b){if(i&j)continue;let parity=0;for(let p=i;p;p&=p-1){let b0=bit(p);parity^=pop(j&((1<<b0)-1))%2;}const m=i|j,v=(z.get(m)||0n)+(parity?-c*d:c*d);if(v)z.set(m,v);else z.delete(m);}return z;}
function eq(a,b){return a.size===b.size&&[...a].every(([m,c])=>b.get(m)===c);}
function exp(terms){let z=one();for(const [m,c]of terms){ok(m!==0&&pop(m)%2===0,"even nilpotent vertex");z=mul(z,add(one(),mon(m,c)));}return z;}
function integ(a){const z=new Map();for(const [m,c]of a)if((m&15)===15)z.set(m^15,c);return z;}
function extract(a,P){const z=new Map();for(const [m,c]of a)if((m&0xf00)===(P<<8))z.set(m^(P<<8),c);return z;}
for(let f=1;f<=8;f++){
 const b=BigInt(f);
 const A=[[3,2n],[12,3n],[5,b],[10,1n],[17,-2n],[34,1n],[68,b],[136,-1n],[48,2n],[192,1n],[15,20n+b],[51,2n],[165,1n]];
 const B=[[3,-b],[12,-2n],[15,1n],[85,2n],[240,b]];
 const probes=Array.from({length:4},(_,i)=>[(1<<i)|(1<<(8+i)),-1n]);
 const base=exp(A),ins=exp(B),qp=integ(mul(base,exp(probes)));
 const bare=integ(base);ok((bare.get(0)||0n)!==0n,"nonzero base scalar");
 for(let J=0;J<16;J++){let p=pop(J),sg=((p*(p+1)/2)%2)?-1n:1n;
 ok(eq(extract(qp,J),scale(integ(mul(base,mon(J))),sg)),"complete probe coefficient orientation");}
 let reconstructed=new Map();
 for(const [m,c]of ins){const J=m&15,p=pop(J),sg=((p*(p+1)/2)%2)?-1n:1n;
 reconstructed=add(reconstructed,scale(mul(extract(qp,J),mon(m^J)),sg*c));}
 ok(eq(reconstructed,integ(mul(base,ins))),"complete compensator from independent probes");
 ok(eq(integ(exp([...A,...B])),reconstructed),"exact compensated Gaussian+interaction");
}
ok(66n*6n<20n*20n,"charge coefficient price");
return nchecks;
};
console.log(test() + ' exact assertions passed');
