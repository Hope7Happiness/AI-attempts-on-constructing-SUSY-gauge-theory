// Exact integer fixtures; not a physical Haar integral or analytic review.
const checks=(function check(){
  "use strict";
  let count=0;
  function ok(x){if(!x)throw Error("failed at "+count);count++}
  const abs=x=>x<0n?-x:x;
  const mat=n=>Array.from({length:n},()=>Array(n).fill(0n));
  const transpose=a=>a[0].map((_,j)=>a.map(row=>row[j]));
  const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,x,i)=>s+x*b[i][j],0n)));
  const add=(a,b)=>a.map((row,i)=>row.map((x,j)=>x+b[i][j]));
  const scale=(a,s)=>a.map(row=>row.map(x=>s*x));
  const det2=a=>a[0][0]*a[1][1]-a[0][1]*a[1][0];
  const adj2=a=>[[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]];
  const psd2=a=>a[0][1]===a[1][0]&&a[0][0]>=0n&&a[1][1]>=0n&&det2(a)>=0n;
  function pop(x){let n=0;while(x){x&=x-1;n++}return n}
  function pfFactory(a){const memo=new Map([[0,1n]]);function pf(mask){
    if(memo.has(mask))return memo.get(mask);
    if(pop(mask)%2)return 0n;
    const l=mask&-mask,i=31-Math.clz32(l);let rem=mask^l, m=rem,sgn=1n,v=0n;
    while(m){const b=m&-m,j=31-Math.clz32(b);if(a[i][j]!==0n)v+=sgn*a[i][j]*pf(rem^b);sgn=-sgn;m^=b}
    memo.set(mask,v);return v;
  }return pf}
  const full=(1<<24)-1,K=32n,C=mat(24);
  for(let j=0;j<24;j+=2){C[j][j+1]=1n;C[j+1][j]=-1n}
  function fixture(seed,singular){
    const D=mat(24);for(let i=0;i<24;i++)D[i][i]=16n;
    // six complete charge pairs per site; nonnormal cross-pair blocks.
    function link(a,b,B){const J=[[0n,1n],[-1n,0n]],V=mul(scale(J,-1n),mul(transpose(B),J));
      for(let i=0;i<2;i++)for(let j=0;j<2;j++){D[a+i][b+j]=B[i][j];D[b+i][a+j]=V[i][j]}}
    for(let j=0;j<6;j++)if(!(singular&&j===0))link(2*j,12+2*j,[[2n+BigInt((j+seed)%3),1n],[BigInt(j%2),2n]]);
    link(2,4,[[1n,2n],[-1n,1n]]);link(14,16,[[1n,0n],[2n,1n]]);
    if(singular){D[0][0]=0n;D[1][1]=0n}
    const A=mul(C,D),E=D.map((row,i)=>row.map((x,j)=>(i===j?K:0n)-2n*x));
    for(let i=0;i<24;i++){ok(E[i].reduce((s,x)=>s+abs(x),0n)<=K);ok(E.reduce((s,row)=>s+abs(row[i]),0n)<=K);
      for(let j=0;j<24;j++)ok(A[i][j]===-A[j][i])}
    const pf=pfFactory(A);
    for(const S of [4095,4095<<12,full]){
      const n=pop(S),d=n/2,sat=pf(full^S);ok(sat>=0n);
      let vals=[];for(let t=0;t<=d;t++){const shifted=A.map((row,i)=>row.map((x,j)=>x+((S&(1<<i))?BigInt(t)*C[i][j]:0n)));vals.push(pfFactory(shifted)(full))}
      for(let j=0;j<d;j++)vals=vals.slice(1).map((v,i)=>v-vals[i]);
      let fac=1n;for(let j=1;j<=d;j++)fac*=BigInt(j);ok(vals[0]===fac*sat);
      if(n===12){for(let t=S;;t=(t-1)&S){if(pop(t)%2===0)ok(abs(pf(full^t))<=sat*K**BigInt(d-pop(t)/2));if(t===0)break}}
      else {for(let j=0;j<600;j++){let t=((j*2654435761)>>>0)&S;if(pop(t)%2)t^=1;ok(abs(pf(full^t))<=sat*K**BigInt(d-pop(t)/2))}}
    }
    if(singular){ok(pf(full)===0n);ok(pf(full^4095)>0n);ok(pf(full^(4095<<12))===0n)}
    // All source rows and every original coordinate in an exact bordered Pfaffian.
    const F=Array.from({length:4},(_,i)=>Array.from({length:24},(_,j)=>j<12?BigInt(((i+2)*(j+3)+seed)%5-2):0n));
    function det(a){if(!a.length)return 1n;return a[0].reduce((s,v,j)=>s+(j%2?-1n:1n)*v*det(a.slice(1).map(row=>row.filter((_,k)=>k!==j))),0n)}
    let sum=0n;for(let t=0;t<4096;t++)if(pop(t)===4){const idx=Array.from({length:12},(_,i)=>i).filter(i=>t&(1<<i));sum+=abs(det(F.map(row=>idx.map(i=>row[i]))))}
    const B=mat(28);for(let i=0;i<24;i++)for(let j=0;j<24;j++)B[i][j]=A[i][j];
    for(let i=0;i<4;i++)for(let j=0;j<24;j++){B[j][24+i]=F[i][j];B[24+i][j]=-F[i][j]}
    ok(abs(pfFactory(B)((1<<28)-1))<=pf(full^4095)*K**4n*sum);
  }
  for(let s=0;s<4;s++){fixture(s,false);fixture(s,true)}
  // Exact resolvent inequality R-(A+E)^(-1) <= R E R, noncommuting PSD E.
  for(let a=2;a<9;a++)for(let b=2;b<9;b++)for(let c=-1;c<=1;c++)for(let u=0;u<5;u++)for(let v=-2;v<=2;v++){
    const A=[[BigInt(a),BigInt(c)],[BigInt(c),BigInt(b)]],E=[[BigInt(u*u),BigInt(u*v)],[BigInt(u*v),BigInt(v*v)]],B=add(A,E),da=det2(A),db=det2(B),Ra=adj2(A),Rb=adj2(B);
    ok(da>0n&&db>0n);
    const diff=add(scale(Ra,db),scale(Rb,-da));
    ok(psd2(diff));ok(psd2(add(scale(mul(mul(Ra,E),Ra),db),scale(diff,-da))));
  }
  const A=419904n;ok(A===2n*32n*9n**4n);
  ok(28n*A>=12n);ok(28n*A>=6n);
  ok(2n*A>=12n);ok(A>=12n);ok(2n*A>=24n);
  // Algebra of the averaged-Wilson mismatch bound: E >= 3/(4A)||v||²-12/A||DeltaQ v||².
  for(let w=0;w<5;w++)for(let r=0;r<5;r++)for(let q=0;q<5;q++)for(let d=0;d<5;d++){
    const W=BigInt(w),R=BigInt(r),Q=BigInt(q),D=BigInt(d);
    const f=2n*R+12n*Q+12n*D+A*W;
    const v3=2n*(f+R); // 3 ||v||² upper bound
    const e2A=2n*A*(W+R+Q)-f; // 2A E lower
    ok(2n*e2A>=v3-48n*D); // multiply E >= v3/(4A)-12D/A by 4A
  }
  return count;
})();
console.log(`${checks} exact assertions passed`);
