// Finite Koszul/source-order controls, not a Wilson continuum proof.
// Odd external coordinates come before all internal Grassmann coordinates;
// even external coordinates commute and need no bit.
function wordSign(xs) {
 let s=1;
 for(let i=0;i<xs.length;i++)for(let j=i+1;j<xs.length;j++){
  if(xs[i]===xs[j]) return 0;
  if(xs[i]>xs[j]) s=-s;
 }
 return s;
}
function koszul(p,e) {
 let n=0;
 for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)
  if(p[i]>p[j])n+=e[p[i]]*e[p[j]];
 return n%2?-1:1;
}
function* perms(xs){
 if(!xs.length){yield [];return;}
 for(let i=0;i<xs.length;i++)for(const p of perms(xs.filter((_,j)=>j!==i)))yield [xs[i],...p]
}
let counts={external_internal:0,block_even:0,permutation:0,overlap:0};
function ok(v,k){if(!v)throw Error(k);counts[k]++}
for(let d=0;d<=6;d++){
 const ids=Array.from({length:d},(_,i)=>i);
 for(let m=0;m<(1<<d);m++){
  const e=ids.map(i=>(m>>i)&1);
  let ext=[],internal=[],q=0;
  for(let i=0;i<d;i++){
   ext.push(e[i]?[i]:[]);
   let n=e[i]?1:2;
   internal.push(Array.from({length:n},()=>d+q++));
  }
  let ne=e.reduce((a,b)=>a+b,0),central=(ne*(ne-1)/2)%2?-1:1;
  const flat=ids.flatMap(i=>[...ext[i],...internal[i]]);
  ok(wordSign(flat)===central,"external_internal");
  for(const p of perms(ids)){
   let full=wordSign(p.flatMap(i=>[...ext[i],...internal[i]]));
   let es=wordSign(p.flatMap(i=>ext[i])),is=wordSign(p.flatMap(i=>internal[i]));
   let k=koszul(p,e);
   ok(full===central,"block_even");
   ok(es===k && is===k && full===central*es*is,"permutation");
  }
  for(let j=0;j<(1<<d);j++){
   let chosen=ids.filter(i=>(j>>i)&1),n=chosen.reduce((a,i)=>a+e[i],0);
   let subsign=(n*(n-1)/2)%2?-1:1;
   // Source restriction: omit all blocks not in chosen. Restrict first
   // then canonical extract gives exactly the same ordered monomial sign.
   ok(wordSign(chosen.flatMap(i=>[...ext[i],...internal[i]]))===subsign,"overlap");
  }
 }
}
console.log(counts);
