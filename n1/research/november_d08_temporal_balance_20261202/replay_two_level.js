"use strict";
const check=(x,s)=>{if(!x)throw Error(s)};
const pow=(n,k)=>n**BigInt(k);
const eq=([a,b],[c,d])=>a*d===b*c;
const mul=([a,b],[c,d])=>[a*c,b*d];
for(const N of [13,25,101]){
  const Z=[pow(2n,N)+1n,pow(2n,N)];
  const norm=([p,q])=>[p*Z[1],q*Z[0]];
  for(const d of [0,2])for(const r of [1,3])for(const u of [1,4]){
    const e=N-2*d-r-u;
    check(e>=0,"window");
    // B = |0><1|, B* = |1><0|. T has eigenvalues 1 and 1/2.
    const neg=norm([1n,pow(2n,N-2*d-r)]);
    const adj=norm([1n,pow(2n,u)]);
    check(eq(neg,mul(adj,[1n,pow(2n,e)])),"sharp detailed balance");
    const grow=norm([1n,pow(2n,N-2*d-r-1)]);
    check(grow[0]*neg[1]>neg[0]*grow[1],"finite thermal growth allowed");
  }
}
