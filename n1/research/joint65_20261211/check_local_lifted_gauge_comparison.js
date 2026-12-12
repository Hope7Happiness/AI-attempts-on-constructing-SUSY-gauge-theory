// Exact finite checks for local_lifted_gauge_comparison.md.
const assert = x => { if (!x) throw Error("exact assertion failed"); count++; };
let count=0;
const mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(f(i,j))));
const tr=a=>a[0].map((_,j)=>a.map(r=>r[j]));
const mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0n)));
const add=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j]));
const neg=a=>a.map(r=>r.map(x=>-x));
const eq=(a,b)=>a.forEach((r,i)=>r.forEach((x,j)=>assert(x===b[i][j])));
for(let seed=0;seed<16;seed++){
  const n=12, I=mat(n,(i,j)=>i===j?1:0);
  const U=mat(n,(i,j)=>(i+seed+1)%n===j?((i+seed)%2?-1:1):0);
  const V=mat(n,(i,j)=>(n-1-i+seed)%n===j?((j+seed)%3?-1:1):0);
  const R=mat(n,(i,j)=>((i*13+j*7+seed)%9)-4);
  const T=mat(n,(i,j)=>((i*5+j*11+2*seed)%13)-6);
  const P=add(mul(tr(R),R),I), Q=add(mul(tr(T),T),I);
  eq(mul(tr(U),U),I); eq(mul(tr(V),V),I);
  const delta=add(mul(U,P),neg(mul(V,Q)));
  const X=add(I,neg(mul(tr(U),V)));
  eq(add(mul(tr(U),delta),neg(mul(tr(delta),V))),add(mul(P,X),mul(X,Q)));
}
for(let seed=0;seed<4;seed++){
  // Q_2 row has 81 weights +/-1/9; check the full scalar-site matrix,
  // valid separately on every one of the twelve unchanged coordinates.
  const w=Array.from({length:81},(_,i)=>BigInt((i*7+seed)%5<2?-1:1));
  // R=(3I+Q2^*Q2), R scaled by 81; R^{-1} scaled by 972.
  for(let i=0;i<81;i++)for(let j=0;j<81;j++){
    let s=0n;
    for(let k=0;k<81;k++){
      s+=(243n*BigInt(i===k)+w[i]*w[k])*(324n*BigInt(k===j)-w[k]*w[j]);
    }
    assert(s===81n*972n*BigInt(i===j));
    // I-3 R^{-1} = Q2^* Q2/4
    assert(972n*BigInt(i===j)-3n*(324n*BigInt(i===j)-w[i]*w[j])===3n*w[i]*w[j]);
  }
}
for(const b of [3,9]){
  const N=18, V=N**4, strides=[1,N,N*N,N*N*N];
  const at=(x,d,j=1)=>{const h=strides[d],c=Math.floor(x/h)%N;return x+(((c+j)%N+N)%N-c)*h;};
  const used=new Set(), solved=new Set(), owner=new Map();
  for(let x=0;x<V;x++){
    if(strides.some(h=>Math.floor(x/h)%N%b))continue;
    for(let d=0;d<4;d++){
      const path=Array.from({length:b},(_,j)=>4*at(x,d,j)+d);
      for(const e of path){assert(!used.has(e));used.add(e);owner.set(e,path[b-1]);}
      solved.add(path[b-1]);
      assert(at(x,d,b)!==x);
    }
  }
  assert(solved.size===4*(N/b)**4);
  const incidents=new Uint8Array(4*V);
  for(let x=0;x<V;x++)for(let d=0;d<4;d++)for(let e=d+1;e<4;e++){
    for(const l of [4*x+d,4*at(x,d)+e,4*at(x,e)+d,4*x+e])incidents[l]++;
  }
  for(let e=0;e<4*V;e++){
    assert(incidents[e]===6);
    if(!solved.has(e)&&owner.has(e))assert(solved.has(owner.get(e))&&owner.get(e)!==e);
  }
}
const A=419904n, G9=2n*A;
assert(A>=4n);assert(2592n*96n/2n===124416n);
assert(156n*96n/2n===7488n);
assert(G9*60n/2n===25194240n);
assert(28n*A>=8n);
assert(2n*960n*8n<=2n**24n); // generous inner collar radius budget
assert(12n*24n*960n**3n<2n**40n); // e^(8/3)<27 checked below with 27 instead
assert(27n*24n*960n**3n<2n**40n);
if(typeof console!=="undefined")console.log(count+" exact assertions");
