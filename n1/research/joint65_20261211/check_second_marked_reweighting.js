"use strict";
// Exact finite checks on four integrated and four external Grassmann coordinates, two real marks through order two; no physical gauge integral.
function exactCheck(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
  const f=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
  const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]);
  const neg=x=>[-x[0],x[1]],div=(x,y)=>f(x[0]*y[1],x[1]*y[0]);
  const zero=f(0),one=f(1);let checks=0;
  const key=(m,a,b)=>m+256*(a+3*b),unpack=k=>[k%256,Math.floor(k/256)%3,Math.floor(k/768)];
  const term=(m=0,a=0,b=0,c=one)=>c[0]?new Map([[key(m,a,b),c]]):new Map();
  const push=(A,k,c)=>{const v=add(A.get(k)||zero,c);if(v[0])A.set(k,v);else A.delete(k)};
  const sum=(...xs)=>{let A=new Map;for(let x of xs)for(let [k,c] of x)push(A,k,c);return A};
  const scale=(A,c)=>new Map([...A].map(([k,v])=>[k,mul(v,c)]).filter(([k,v])=>v[0]));
  const pop=m=>{let n=0;while(m){n+=m&1;m>>=1}return n};
  function prod(A,B){let C=new Map;for(let [i,x] of A)for(let[j,y] of B){let[m,a,b]=unpack(i),[n,c,d]=unpack(j);if((m&n)||a+b+c+d>2)continue;let parity=0;for(let p=0;p<8;p++)if(m&(1<<p))parity+=pop(n&((1<<p)-1));push(C,key(m|n,a+c,b+d),parity%2?neg(mul(x,y)):mul(x,y))}return C}
  const unit=term();
  const exp=A=>{if(A.has(0))throw Error("constant exponent");let B=unit,P=unit;for(let n=1;n<=10;n++){P=scale(prod(P,A),f(1,n));B=sum(B,P);if(!P.size)return B}throw Error("exp degree bound")};
  const inv=A=>{let a=A.get(0)||zero;if(!a[0])throw Error("zero body");let X=sum(unit,scale(A,neg(div(one,a))));let B=unit,P=unit;for(let n=1;n<=10;n++){P=prod(P,X);B=sum(B,P);if(!P.size)return scale(B,div(one,a))}throw Error("inv degree bound")};
  const log=A=>{let a=A.get(0)||zero;if(a[0]!==a[1])throw Error("log body not one");let X=sum(A,scale(unit,f(-1))),P=unit,B=new Map;for(let n=1;n<=10;n++){P=prod(P,X);B=sum(B,scale(P,f(n%2?1:-1,n)));if(!P.size)return B}throw Error("log degree bound")};
  const integ=A=>{let B=new Map;for(let[k,c]of A){let[m,a,b]=unpack(k);if((m&15)===15)push(B,key(m^15,a,b),c)}return B};
  const eta=i=>term(1<<(4+i)),chi=i=>term(1<<i),mark=(a,b)=>term(0,a,b);
  const mixed=(i,j,c)=>scale(prod(eta(i),chi(j)),f(c)),pair=(i,j,c)=>term((1<<i)|(1<<j),0,0,f(c));
  const sub=(A,T)=>{let B=new Map;for(let[k,c]of A){let[m,a,b]=unpack(k),P=term(0,a,b,c);for(let j=0;j<8;j++)if(m&(1<<j))P=prod(P,j<4?sum(chi(j),T[j]):term(1<<j));B=sum(B,P)}return B};
  const eqAll=(A,B)=>{for(let m=0;m<256;m++)for(let a=0;a<=2;a++)for(let b=0;a+b<=2;b++){let k=key(m,a,b),x=A.get(k)||zero,y=B.get(k)||zero;if(x[0]!==y[0]||x[1]!==y[1])throw Error("coefficient mismatch "+k);checks++}};
  for(let seed=1;seed<=12;seed++){
    const A0=sum(pair(0,1,2),pair(2,3,3));
    const M=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>(seed+3*i+5*j)%5-2));
    let base=sum(A0,pair(4,5,seed%3-1),pair(6,7,1));
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)base=sum(base,mixed(i,j,M[i][j]));
    const T=Array.from({length:4},(_,j)=>sum(...M.map((row,i)=>scale(eta(i),f(j%2===0?-row[j+1]:row[j-1],j<2?2:3)))));
    const contact0=sum(sub(base,T),scale(A0,f(-1)));
    for(let[k]of contact0){if(unpack(k)[0]&15)throw Error("incomplete square");checks++}
    const da=sum(pair(0,2,seed),pair(1,3,-1),mixed(1,0,2),pair(4,6,1));
    const db=sum(pair(0,3,1),pair(1,2,2),mixed(3,2,-1),pair(5,7,2));
    const delta=sum(prod(mark(1,0),da),prod(mark(0,1),db),prod(mark(1,1),sum(pair(2,3,1),mixed(0,1,1),pair(4,7,1))));
    const I=sum(term(1|2|16|32,0,0,f(seed,7)),term(4|8|64|128,0,0,f(-2,5)),term(1|2|4|8,1,0,f(1,3)),term(1|4|16|128,0,1,f(2,3)),term(2|8|32|64,1,1,f(1,4)),term(16|32|64|128,0,0,f(3,5)));
    const original=sum(base,delta),den=integ(exp(original)),num=integ(exp(sum(original,I))),d0=integ(exp(A0));
    eqAll(d0,term(0,0,0,f(6)));
    const fixed=A=>prod(integ(exp(sum(A0,A))),inv(d0));
    const P=sub(delta,T),IT=sub(I,T),fd=fixed(P),fn=fixed(sum(P,IT)),pref=prod(d0,exp(contact0));
    eqAll(den,prod(pref,fd));eqAll(num,prod(pref,fn));
    const exact=prod(num,inv(den)),rew=prod(fn,inv(fd));
    eqAll(exact,rew);eqAll(log(exact),sum(log(fn),scale(log(fd),f(-1))));
    eqAll(prod(den,exp(log(rew))),num);
  }
  for(let n=2;n<=18;n++)for(let u=0;u<=10;u++)for(let v=0;v<=10;v++){
    let a=BigInt(u),b=BigInt(v),N=BigInt(n);
    if((a+b)**N-b**N>N*a*(a+b)**(N-1n))throw Error("telescoping");checks++;
  }
  const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,i)=>s+x*B[i][j],0n)));
  const ma=(A,B)=>A.map((row,i)=>row.map((x,j)=>x+B[i][j])),ms=(A,n)=>A.map(row=>row.map(x=>x*n));
  const id=[[1n,0n],[0n,1n]],z=ms(id,0n),mp=(A,n)=>{let B=id;while(n--)B=mm(B,A);return B};
  const matEq=(A,B)=>{for(let i=0;i<2;i++)for(let j=0;j<2;j++){if(A[i][j]!==B[i][j])throw Error("matrix mismatch");checks++}};
  for(let seed=1n;seed<=20n;seed++){
    let A=[[seed,1n],[2n,3n]],B=[[1n,-1n],[seed,0n]],E=ma(A,B);
    for(let q=1;q<=9;q++){
      let rhs=z;for(let j=0;j<q;j++)rhs=ma(rhs,mm(mm(mp(E,j),B),mp(A,q-1-j)));
      matEq(ma(mp(E,q),ms(mp(A,q),-1n)),rhs);
      let short=z;for(let j=0;j<q;j++)short=ma(short,mp(E,j));
      let chunks=z;for(let j=0;j<4;j++)chunks=ma(chunks,mp(E,j*q));
      let full=z;for(let j=0;j<4*q;j++)full=ma(full,mp(E,j));
      matEq(mm(short,chunks),full);
    }
  }
  return checks;
}
console.log('exact assertions:',exactCheck());
