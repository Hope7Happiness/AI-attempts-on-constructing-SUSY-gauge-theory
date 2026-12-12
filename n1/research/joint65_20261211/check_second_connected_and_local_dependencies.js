// Exact finite algebra replay; not a physical Haar integral or independent analytic review.
function main(){
let checks={treeWeights:0,incidence:0,slotBudget:0,majoranaMass:0,chunkIdentity:0};
function ok(b,k){if(!b)throw Error("failed "+k);checks[k]++}
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a<0n?-a:a};
function add(x,y){let a=x[0]*y[1]+y[0]*x[1],b=x[1]*y[1],g=gcd(a,b);return[a/g,b/g]}
function fact(n){let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return p}
function choose(n,k){if(k<0||k>n)return 0n;return fact(n)/(fact(k)*fact(n-k))}
function combos(n,k,cb,start=0,a=[]){if(k===0){cb(a);return}for(let j=start;j<=n-k;j++)combos(n,k-1,cb,j+1,a.concat(j))}
function perms(a,cb,p=[]){if(!a.length){cb(p);return}for(let j=0;j<a.length;j++)perms(a.slice(0,j).concat(a.slice(j+1)),cb,p.concat(a[j]))}
function treeData(n,edges,ids){let adj=Array.from({length:n},()=>[]);for(let k=0;k<ids.length;k++){let [u,v]=edges[ids[k]];adj[u].push([v,k]);adj[v].push([u,k])}let visited=new Set([0]),todo=[0];while(todo.length){let u=todo.pop();for(let [v] of adj[u])if(!visited.has(v)){visited.add(v);todo.push(v)}}if(visited.size!==n)return null;return adj}
function path(adj,u,v,p=-1){if(u===v)return[];for(let [w,e] of adj[u])if(w!==p){let r=path(adj,w,v,u);if(r!==null)return[e,...r]}return null}
for(let n=2;n<=4;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let code=0;code<3**pairs.length;code++){
  let edges=[],x=code;for(let e of pairs){let m=x%3;x=Math.floor(x/3);for(let l=0;l<m;l++)edges.push(e)}
  if(edges.length<n-1)continue;
  let total=[0n,1n],nt=0;
  combos(edges.length,n-1,ids=>{
    let adj=treeData(n,edges,ids);if(!adj)return;nt++;
    let non=edges.map((_,i)=>i).filter(i=>!ids.includes(i)).map(i=>path(adj,...edges[i]));
    perms(ids.map((_,i)=>i),ord=>{
      let rank=Array(n-1);ord.forEach((e,j)=>rank[e]=j);
      let powers=Array(n-1).fill(0);for(let p of non)powers[Math.min(...p.map(e=>rank[e]))]++;
      let d=1n,cum=0;for(let j=0;j<n-1;j++){cum+=powers[j]+1;d*=BigInt(cum)}
      total=add(total,[1n,d]);
    })
  });
  if(nt)ok(total[0]===total[1],"treeWeights");
 }
}
for(let n=2;n<=7;n++){
 let sum=0n,number=n**(n-2);
 for(let code=0;code<number;code++){
  let deg=Array(n).fill(1),x=code;for(let j=0;j<n-2;j++){deg[x%n]++;x=Math.floor(x/n)}
  sum+=deg.reduce((p,d)=>p*fact(d),1n)
 }
 ok(sum===fact(n-2)*choose(3*n-3,n-2),"incidence");
 ok(choose(3*n-3,n-2)<=8n**BigInt(n-1),"incidence")
}
for(let d=0;d<=64;d++){
 for(let k=0;k<=d;k++)ok(fact(d)/fact(d-k)<=fact(k)*2n**BigInt(d),"slotBudget");
 if(d)ok(BigInt(d)<=2n**BigInt(d-1),"slotBudget")
}
// All 12 Majorana coordinates plus four external tags. The mass terms
// are six signed adjacent charge pairs. Full Pfaffian coefficients are
// compared to the exact expansion in every elementary pair subset.
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function pfFactory(A){const cache=new Map([[0,1n]]);return function pf(mask){if(cache.has(mask))return cache.get(mask);if(pop(mask)%2)return 0n;let first=mask&-mask,i=31-Math.clz32(first),rest=mask^first,sum=0n,k=0;for(let t=rest;t;t&=t-1){let bit=t&-t,j=31-Math.clz32(bit);sum+=(k%2?-1n:1n)*A[i][j]*pf(rest^bit);k++}cache.set(mask,sum);return sum}}
for(let fixture=0;fixture<3;fixture++){
 let A=Array.from({length:16},()=>Array(16).fill(0n));
 for(let i=0;i<16;i++)for(let j=i+1;j<16;j++){let val=(i>=12?0:((17*i+13*j+7*i*j+5*fixture)%11)-5);A[i][j]=BigInt(val);A[j][i]=-A[i][j]}
 // Include a singular zero-body fixture, while allowing nonzero source
 // saturation. No field or source coefficient is removed.
 if(fixture===2)for(let i=0;i<12;i++){A[i][10]=A[10][i]=0n;A[i][11]=A[11][i]=0n}
 let base=pfFactory(A);
 for(let m of [-3n,-1n,0n,1n,2n]){
  let B=A.map(row=>row.slice()),pairSigns=Array.from({length:6},(_,j)=>j%2?-1n:1n);
  for(let j=0;j<6;j++){let i=2*j;B[i][i+1]+=m*pairSigns[j];B[i+1][i]=-B[i][i+1]}
  let direct=pfFactory(B);
  for(let ext=0;ext<16;ext++){
   let mask=4095|(ext<<12),sum=0n;
   for(let set=0;set<64;set++){
    let coeff=1n,reduced=mask;
    for(let j=0;j<6;j++)if(set&(1<<j)){coeff*=m*pairSigns[j];reduced^=3<<(2*j)}
    sum+=coeff*base(reduced);
   }
   ok(sum===direct(mask),"majoranaMass")
  }
 }
}
// A finite-range matrix with distinct, nonconstant entries. Check the
// exact chunk polynomial at every matrix entry, including the identity
// term and all short factors. No floating arithmetic.
const N=5,Id=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1n:0n));
const M=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>Math.abs(i-j)<=1?BigInt((i+2*j+1)%5-2):0n));
function mul(A,B){return A.map((row,i)=>B[0].map((_,j)=>row.reduce((s,a,k)=>s+a*B[k][j],0n)))}
function plus(A,B){return A.map((row,i)=>row.map((x,j)=>x+B[i][j]))}
function zero(){return Id.map(row=>row.map(()=>0n))}
let powers=[Id];for(let i=1;i<=30;i++)powers.push(mul(powers[i-1],M));
for(let q=1;q<=5;q++)for(let l=1;l<=6;l++){
 let short=zero(),long=zero(),full=zero();
 for(let j=0;j<q;j++)short=plus(short,powers[j]);
 for(let j=0;j<l;j++)long=plus(long,powers[q*j]);
 for(let j=0;j<q*l;j++)full=plus(full,powers[j]);
 let chunk=mul(short,long);for(let i=0;i<N;i++)for(let j=0;j<N;j++)ok(chunk[i][j]===full[i][j],"chunkIdentity");
}
return checks
}
console.log(JSON.stringify(main()));
