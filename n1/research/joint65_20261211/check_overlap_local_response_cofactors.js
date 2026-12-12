// Exact rational/integer fixtures; no physical Haar integration.
const test = function(){
"use strict";
let count=0;function ok(v,m){if(!v)throw Error(m);++count;}
function pop(x){let n=0;for(;x;x&=x-1)n++;return n;}
function bit(x){return 31-Math.clz32(x&-x);}
function pfFactory(A){let cache=new Map([[0,1n]]);function pf(mask){if(cache.has(mask))return cache.get(mask);const i=bit(mask),rem=mask^(1<<i);let v=0n,sg=1n;for(let t=rem;t;t&=t-1){const j=bit(t);if(A[i][j])v+=sg*A[i][j]*pf(rem^(1<<j));sg=-sg;}cache.set(mask,v);return v;}return pf;}
const N=24,full=(1<<24)-1,Q=360n,Q12=Q**12n;
const sites=[(1<<12)-1,((1<<12)-1)<<12],chir=i=>((i>>1)%6)<3?1n:-1n;
function charge(D){return D.map((r,i)=>D[i^1].map(x=>i%2?-x:x));}
const pc=Array.from({length:1<<12},(_,p)=>{let m=0;for(let i=0;i<12;i++)if(p&(1<<i))m|=3<<(2*i);return m;});
function fixture(sing){
 const D=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?Q:0n));
 function rotate(p,q){for(let i=0;i<2;i++){const a=2*p+i,b=2*q+i;D[a][a]=D[b][b]=4n*Q/5n;D[a][b]=(i?-1n:1n)*2n*Q/5n;D[b][a]=-D[a][b];}}
 if(sing){for(let i=0;i<2;i++){let a=i,b=12+i;D[a][a]=D[b][b]=Q/2n;D[a][b]=D[b][a]=Q/2n;}}
 else rotate(0,9);
 rotate(1,3);rotate(7,10);rotate(2,11);return D;
}
function choose(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a;}
function pow(x,k){return x**BigInt(k);}
const profiles=[{n:0n,d:1n,u:1n,v:1n},{n:3n,d:4n,u:1n,v:2n},{n:8n,d:9n,u:1n,v:3n},{n:1n,d:1n,u:0n,v:1n}];
function profileMatrix(D,p0,p1){
 const p=[p0,p1];return D.map((row,i)=>row.map((x,j)=>{
 const a=p[Math.floor(i/12)],b=p[Math.floor(j/12)];
 const num=x*a.u*b.u,den=a.v*b.v;ok(num%den===0n,"exact mass congruence");
 return num/den+(i===j?Q*a.n/a.d:0n);}));
}
function coefEval(c,a,b){
 let n=0n;const den=pow(a.d,6)*pow(b.d,6);
 for(let i=0;i<=6;i++)for(let j=0;j<=6;j++)n+=c[i][j]*pow(a.n,i)*pow(a.d,6-i)*pow(b.n,j)*pow(b.d,6-j);
 ok(n%den===0n,"exact polynomial evaluation");return n/den;
}
for(const sing of [false,true]){
 const D=fixture(sing),A=charge(D);
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
 ok(A[i][j]===-A[j][i],"charge");ok(D[j][i]===chir(i)*chir(j)*D[i][j],"chirality");
 let v=0n;for(let k=0;k<N;k++)v+=D[k][i]*D[k][j];
 ok(2n*v===Q*(D[i][j]+D[j][i]),"half-overlap disk equality");
 }
 const pf=pfFactory(A),p0=pf(full);ok(sing?p0===0n:p0>0n,"original massless scalar");
 const add=Array.from({length:7},()=>Array(7).fill(0n));
 for(let p=0;p<4096;p++){let k=pop(p&63),l=pop(p>>6),v=pf(full^pc[p]);ok(v>=0n,"additive pair coefficient");add[k][l]+=pow(Q,k+l)*v;}
 const c=Array.from({length:7},()=>Array(7).fill(0n));
 for(let k=0;k<=6;k++)for(let l=0;l<=6;l++)for(let i=k;i<=6;i++)for(let j=l;j<=6;j++)
 c[i][j]+=add[k][l]*choose(6-k,i-k)*choose(6-l,j-l)*((i+j-k-l)%2?-1n:1n);
 for(const row of c)for(const v of row)ok(v>=0n,"all physical local coefficients");
 ok(c.flat().reduce((a,b)=>a+b,0n)===Q12,"physical mass-one scalar");
 const masses=new Map();
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){const z=pfFactory(charge(profileMatrix(D,profiles[i],profiles[j])))(full);masses.set(4*i+j,z);ok(z===coefEval(c,profiles[i],profiles[j]),"full local mass polynomial");}
 function raw(J){let sg=1n;for(let t=J;t;t&=t-1)if(bit(t)%2)sg=-sg;return sg*pow(Q,pop(J)/2)*pf(full^J);}
 function doubled(J){let p=0;for(let i=0;i<12;i++)if((J&pc[1<<i])===pc[1<<i])p|=1<<i;let z=0n;for(let t=p;;t=(t-1)&p){z+=raw(J^pc[t]);if(t===0)break;}return z;}
 for(let s=0;s<2;s++)for(let mi=1;mi<=3;mi++){
 const m=profiles[mi],z=masses.get(s===0?4*mi:mi);
 ok(z>=p0,"actual positive local mass increment");
 for(let J=sites[s];;J=(J-1)&sites[s]){let d=pop(J);if(d%2===0){
 const ra=raw(J),ps=doubled(J);
 ok(ra*ra*pow(m.n,d)<=z*z*pow(m.d,d),"raw source at supported mass");
 if(d>0)ok(ps*ps*pow(m.n,d)<=(z*z-p0*p0)*pow(m.d,d),"doubled source response difference");}
 if(J===0)break;}
 }
 let seed=137;
 for(let it=0;it<800;it++){
 seed=(Math.imul(seed,1664525)+1013904223)>>>0;let J=seed&full;if(pop(J)%2)J^=1;if(!J)J=3;
 const ps=doubled(J),k=pop(J&sites[0]),l=pop(J&sites[1]),a=profiles[1],b=profiles[2],z=masses.get(6);
 ok(ps*ps*pow(a.n,k)*pow(b.n,l)<=(z*z-p0*p0)*pow(a.d,k)*pow(b.d,l),"nonuniform weighted doubled source response");
 }
 for(let i=1;i<4;i++)for(let j=i;j<4;j++)for(let k=0;k<4;k++){
 let a=profiles[i],b=profiles[j],lo=masses.get(4*i+k),hi=masses.get(4*j+k);
 ok(lo<=hi,"local monotone");ok(hi*pow(a.n*b.d,6)<=lo*pow(b.n*a.d,6),"local mass upper ratio");
 }
}
return count;
};
console.log(test()+' exact assertions passed');
