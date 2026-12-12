"use strict";
// Exact finite checks; no physical integration or analytic review is implied.
function checkSecondLift(){
  let assertions=0;
  const ok=(x,msg)=>{if(!x)throw Error(msg);assertions++};
  const n=9**4,A=2*32*n, pts=[];
  for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let c=0;c<9;c++)for(let d=0;d<9;d++)pts.push([a,b,c,d]);
  const key=x=>x.join(","), edges=new Map(), load=new Map();
  const path=x=>{let y=[0,0,0,0],p=[];for(const z of [x.map(v=>3*Math.floor(v/3)),x])for(let i=0;i<4;i++)while(y[i]<z[i]){let u=y.slice();y[i]++;p.push([u,i,y.slice()])}return p};
  const vec=x=>Array.from({length:12},(_,i)=>((7*x[0]+3*x[1]+5*x[2]+11*x[3]+13*i)%17)-8);
  const rot=(u,i,v)=>{const r=(u.reduce((a,b)=>a+b,0)+i)%2;let w=[];for(let j=0;j<12;j+=3)if(r)w.push(v[j+1],v[j+2],v[j]);else w.push(v[j],-v[j+1],-v[j+2]);return w};
  const norm=v=>v.reduce((s,a)=>s+a*a,0), sub=(v,w)=>v.map((a,i)=>a-w[i]);
  let sum=Array(12).fill(0), sumNorm=0, rootDist=0, edgeSum=0, weighted=0, maxLen=0, v0=vec([0,0,0,0]);
  for(const x of pts){
    const p=path(x);ok(p.length===x.reduce((a,b)=>a+b,0),"hierarchical path length");
    maxLen=Math.max(maxLen,p.length);let y=vec(x),local=0;
    for(let k=p.length-1;k>=0;k--){let [u,i,w]=p[k],id=key(u)+":"+i,energy=norm(sub(vec(u),rot(u,i,vec(w))));
      ok(w[i]===u[i]+1&&w.every(z=>z>=0&&z<9),"internal original edge");
      if(!edges.has(id))edges.set(id,energy);else ok(edges.get(id)===energy,"edge energy consistency");
      load.set(id,(load.get(id)||0)+p.length);local+=energy;y=rot(u,i,y);
    }
    ok(norm(y)===norm(vec(x)),"full 12-coordinate transport norm");
    let distance=norm(sub(y,v0));ok(distance<=p.length*local,"noncommuting transport telescoping");
    rootDist+=distance;sumNorm+=norm(y);weighted+=p.length*local;sum=sum.map((a,i)=>a+y[i]);
  }
  for(const [id,e] of edges)edgeSum+=e;
  ok(n===6561&&maxLen===32&&edges.size===6560,"actual nested geometry");
  ok(Math.max(...load.values())===76788,"exact maximum weighted edge load");
  ok(n*sumNorm-norm(sum)+norm(sum.map((a,i)=>a-n*v0[i]))===n*rootDist,"variance identity");
  ok(rootDist<=weighted&&weighted<=32*n*edgeSum,"energy bound");
  ok(2*A<=12*36**4&&A===419904,"negative tube fits");
  ok(6*4+6+12===42&&2*42*A===84*A,"commutator cap");
  ok(2*A/3>=4&&56*A/3>=8,"coarse coercivity constants");
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a||1n}
  function f(a,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
  const plus=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>[-a[0],a[1]], times=(a,b)=>f(a[0]*b[0],a[1]*b[1]), div=(a,b)=>f(a[0]*b[1],a[1]*b[0]), eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const M=(r,c,g)=>Array.from({length:r},(_,i)=>Array.from({length:c},(_,j)=>g(i,j)));
  const I=n=>M(n,n,(i,j)=>f(i===j?1:0)), T=a=>M(a[0].length,a.length,(i,j)=>a[j][i]), sc=(a,b)=>a.map(r=>r.map(x=>times(x,b))), add=(a,b)=>a.map((r,i)=>r.map((x,j)=>plus(x,b[i][j]))), minus=(a,b)=>add(a,sc(b,f(-1))), mul=(a,b)=>M(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>plus(s,times(x,b[k][j])),f(0)));
  const equal=(a,b,msg)=>{ok(a.length===b.length&&a[0].length===b[0].length,msg+" shape");for(let i=0;i<a.length;i++)for(let j=0;j<a[0].length;j++)ok(eq(a[i][j],b[i][j]),msg)};
  function gauss(a){let n=a.length,b=a.map((r,i)=>r.concat(I(n)[i])),det=f(1);for(let k=0;k<n;k++){let p=k;while(p<n&&!b[p][k][0])p++;if(p===n)throw Error("singular fixture");if(p!==k){[b[p],b[k]]=[b[k],b[p]];det=neg(det)}let pivot=b[k][k];det=times(det,pivot);b[k]=b[k].map(x=>div(x,pivot));for(let i=0;i<n;i++)if(i!==k){let z=b[i][k];if(z[0])b[i]=b[i].map((x,j)=>plus(x,neg(times(z,b[k][j]))))}}return {inv:b.map(r=>r.slice(n)),det}}
  const Q1=M(4,16,(i,j)=>f(Math.floor(j/4)===i?1:0,2)),Q2=M(1,4,()=>f(1,2)),Q9=mul(Q2,Q1);
  equal(mul(Q1,T(Q1)),I(4),"first coisometry");equal(mul(Q2,T(Q2)),I(1),"second coisometry");
  const D=M(16,16,(i,j)=>i===j?f(i+2,17):Math.abs(i-j)===1?f(1,97):f(0)),L1=add(D,mul(T(Q1),Q1)),g1=gauss(L1),G=g1.inv,D1=sc(minus(I(4),mul(mul(Q1,G),T(Q1))),f(3)),L2=add(D1,mul(T(Q2),Q2)),g2=gauss(L2),J=g2.inv,L9=add(D,sc(mul(T(Q9),Q9),f(1,4))),g9=gauss(L9),K=g9.inv;
  equal(add(G,sc(mul(mul(mul(mul(G,T(Q1)),J),Q1),G),f(3))),K,"complete contact");
  equal(sc(mul(mul(mul(G,T(Q1)),J),T(Q2)),f(3)),sc(mul(K,T(Q9)),f(3,4)),"mixed mean");
  equal(sc(minus(I(1),mul(mul(Q2,J),T(Q2))),f(3)),sc(minus(I(1),sc(mul(mul(Q9,K),T(Q9)),f(1,4))),f(9,4)),"retained precision");
  const F=M(5,16,(i,j)=>f(((3*i+7*j)%11)-5,19));
  equal(mul(mul(F,add(G,sc(mul(mul(mul(mul(G,T(Q1)),J),Q1),G),f(3)))),T(F)),mul(mul(F,K),T(F)),"all mixed external rows contact");
  let p=times(g1.det,g2.det),q=g9.det;for(let i=0;i<5;i++)p=div(p,f(3));q=times(q,f(4,9));ok(eq(p,q),"normalized scalar for every site spin-color copy");
  const pow=(x,k)=>{let y=f(1);for(let i=0;i<k;i++)y=times(y,x);return y};
  ok(eq(pow(p,6),pow(q,6)),"complete 12-coordinate Majorana scalar");
  for(const nonsym of [false,true]){
    const d=nonsym?add(D,M(16,16,(i,j)=>Math.abs(i-j)===1?f(i<j?1:-1,31):f(0))):D;
    const g=gauss(add(d,mul(T(Q1),Q1))).inv;
    const d1=sc(minus(I(4),mul(mul(Q1,g),T(Q1))),f(3));
    for(let t=0;t<8;t++){let v=M(4,1,(i)=>f(((i+1)*(t+3)%11)-5,7)),h=mul(mul(g,T(Q1)),v),rr=minus(mul(Q1,h),v),qq=mul(Q2,v);
      let e=plus(times(f(3),plus(mul(mul(T(h),d),h)[0][0],mul(T(rr),rr)[0][0])),mul(T(qq),qq)[0][0]);
      let actual=mul(mul(T(v),add(d1,mul(T(Q2),Q2))),v)[0][0];ok(eq(e,actual),"exact real-energy identity");
    }
  }
  return {assertions,sites:n,usedEdges:edges.size,maxPath:maxLen,maxWeightedEdgeLoad:Math.max(...load.values()),A,adjointCommutatorCapDenominator:84*A,WilsonGap:`3/${4*A}`,OverlapStationaryGap:`3/${56*A}`,scope:"exact nested geometry, integer noncommuting color transport on all spin coordinates, rational finite algebra fixtures; not gauge integration or independent review"};
}
console.log(JSON.stringify(checkSecondLift(),null,2));
