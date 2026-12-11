// Exact finite geometry and constant checks; not physical Haar integration.
function check(){
 let n=0; function ok(x){if(!x)throw Error("failed at "+n);n++}
 const N=18, nc=N/3;
 const mod=(x,m)=>(x%m+m)%m;
 const add=(x,mu,k=1)=>x.map((a,i)=>i===mu?mod(a+k,N):a);
 const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]];
 const conj=a=>[a[0],-a[1],-a[2],-a[3]];
 const d2=(a,b)=>2*(1-mul(conj(a),b)[0]);
 const units=[[1,0,0,0],[-1,0,0,0],[0,1,0,0],[0,-1,0,0],[0,0,1,0],[0,0,-1,0],[0,0,0,1],[0,0,0,-1]];
 const link=(x,mu)=>units[mod(x[0]*3+x[1]*5+x[2]*7+x[3]*11+mu*3+x[(mu+1)%4]*x[(mu+2)%4],8)];
 const path=(x,word)=>{let q=units[0],y=x;for(const mu of word){q=mul(q,link(y,mu));y=add(y,mu)}return [q,y]};
 const cell=(x)=>x.map(v=>Math.floor(v/3)).join(",");
 const same=(a,b)=>a.join(",")===b.join(",");
 const offsets=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)offsets.push([a,b,c,d]);
 let maxSwaps=0;
 for(const x of [[0,0,0,0],[15,15,15,15],[3,6,9,12],[15,0,6,12]])for(let mu=0;mu<4;mu++)for(const off of offsets){
   const R=off.flatMap((v,nu)=>Array(v).fill(nu));
   const h=[mu,mu,mu], word=R.concat(h), target=h.concat(R);
   const [original,end]=path(x,word),[desired,end2]=path(x,target);
   ok(same(end,end2));let w=word.slice(), count=0, sum=0;
   // Mark the three appended mu steps; bubble them to the front, preserving all other steps.
   for(let j=0;j<3;j++){let pos=R.length+j;while(pos>j){
     if(w[pos-1]!==mu){
       const p=path(x,w.slice(0,pos-1))[1], a=w[pos-1],b=w[pos];
       const two=path(p,[a,b]),alt=path(p,[b,a]);ok(same(two[1],alt[1]));
       const old=path(x,w)[0];[w[pos-1],w[pos]]=[w[pos],w[pos-1]];
       const newer=path(x,w)[0];ok(d2(old,newer)===d2(two[0],alt[0]));
       const cells=new Set([cell(x),cell(add(x,mu,3))]);
       for(const v of [p,add(p,a),add(p,b),two[1]])ok(cells.has(cell(v)));
       sum+=d2(two[0],alt[0]);count++;
     }else{[w[pos-1],w[pos]]=[w[pos],w[pos-1]];}
     pos--;
   }}
   ok(same(w,target));ok(count===3*off.reduce((a,v,nu)=>a+(nu===mu?0:v),0));ok(count<=18);maxSwaps=Math.max(maxSwaps,count);
   ok(d2(original,desired)<=count*sum);
   const shifted=path(add(x,mu,3),R)[0];ok(d2(mul(original,conj(shifted)),path(x,h)[0])===d2(original,desired));
 }
 ok(maxSwaps===18);
 const counts=new Map();
 for(let a=0;a<nc;a++)for(let b=0;b<nc;b++)for(let c=0;c<nc;c++)for(let d=0;d<nc;d++){const X=[a,b,c,d];for(let mu=0;mu<4;mu++){const Y=X.map((v,i)=>i===mu?mod(v+1,nc):v);for(const z of [X,Y])counts.set(z.join(","),(counts.get(z.join(","))||0)+1);}}
 ok(counts.size===nc**4);for(const v of counts.values())ok(v===8);
 let maxPath=0,loads=new Map();
 for(const off of offsets){let p=[0,0,0,0],k=0;for(let mu=0;mu<4;mu++)for(let j=0;j<off[mu];j++){let e=p.join(",")+":"+mu;loads.set(e,(loads.get(e)||0)+1);p=add(p,mu);k++;}ok(same(p,off));ok(k<=8);maxPath=Math.max(maxPath,k)}
 ok(maxPath===8);for(const v of loads.values())ok(v<=81);
 for(const a of units)for(const b of units)for(const c of units){ok(d2(a,c)<=2*d2(a,b)+2*d2(b,c));ok(d2(mul(a,b),mul(a,c))===d2(b,c));ok(d2(mul(b,a),mul(c,a))===d2(b,c))}
 ok(648===18*18*2);ok(5184===648*8);ok(31104===12*4*8*81);
 ok(12*192*8<2**15);ok(2592<2**12);ok(10<2**4);ok(17<32);
 ok(6*12+6*2===84);ok(5*18+12===102);ok(102+84===186);
 ok(180+4*(66+8)+6*40+96===812);ok(812<900);
 ok(24+48===72);ok(2*72+4*8<900);
 ok(900+24+12+5+60+186===1187);ok(1187<1200);
 ok(1200+1-1202===-1);
 // Exact finite conditional Jensen for squared moments (integer weights).
 for(let a=0;a<=8;a++)for(let b=0;b<=8;b++)for(let w=0;w<=10;w++){
   const s=w*a+(10-w)*b;ok(s*s<=10*(w*a*a+(10-w)*b*b));
 }
 return n;
}
console.log(check()+' exact assertions passed');
