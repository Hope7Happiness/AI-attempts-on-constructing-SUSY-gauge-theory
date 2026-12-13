function replayRaw(){
 const I=[1n,0n,0n,0n,1n], Z=[0n,0n,0n,0n,1n],abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function norm(a){let g=a.reduce((x,y)=>gcd(x,y),0n);return a.map(x=>x/g)}
 const add=(a,b)=>norm([...a.slice(0,4).map((x,i)=>x*b[4]+b[i]*a[4]),a[4]*b[4]]);
 const sc=(a,n,d=1n)=>norm([...a.slice(0,4).map(x=>x*n),a[4]*d]);
 const sub=(a,b)=>add(a,sc(b,-1n)),bar=a=>[a[0],-a[1],-a[2],-a[3],a[4]];
 function hm(a,b){const [p,x,y,z,d]=a,[q,u,v,w,e]=b;return norm([p*q-x*u-y*v-z*w,p*u+q*x+y*w-z*v,p*v+q*y+z*u-x*w,p*w+q*z+x*v-y*u,d*e])}
 const br=(a,b)=>sub(hm(a,b),hm(b,a)),vs=xs=>xs.reduce(add,Z);
 function chart(i,n,d){const a=[d*d-n*n,0n,0n,0n,d*d+n*n];a[i+1]=2n*n*d;return norm(a)}
 const st=(x,j,s=1)=>x.map((a,i)=>(a+(i===j?s:0)+4)%4),sw=x=>[x[0],x[2],x[1]],sj=j=>[0,2,1][j];
 const pairs=[[0,1],[0,2],[1,2]],perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 const sgn=p=>{let v=1;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(p[i]>p[j])v=-v;return BigInt(v)};
 let count=0;function eq(a,b){if(!a.every((x,i)=>x*b[4]===b[i]*a[4]))throw Error("mismatch "+a+" vs "+b);count++}
 function fields(U){
  function path(x,es){let q=I;for(const [j,s] of es){if(s===-1)x=st(x,j,-1);q=hm(q,s===1?U(x,j):bar(U(x,j)));if(s===1)x=st(x,j)}return q}
  function T(x,j,s,g){const y=st(x,j,s),q=s===1?U(x,j):bar(U(y,j));return hm(hm(q,g(y)),bar(q))}
  function B(x,i,j){const q=path(x,[[i,1],[j,1],[i,-1],[j,-1]]);return sc(sub(q,bar(q)),1n,8n)}
  function triple(x,i,j,k){return [[B(x,i,j),T(x,j,1,y=>B(y,i,k)),B(x,j,k)],[T(x,i,1,y=>B(y,j,k)),B(x,i,k),T(x,k,1,y=>B(y,i,j))]]}
  function raw(x,i,j,k){const [a,b]=triple(x,i,j,k);return sc(vs(pairs.map(([r,s])=>sub(br(a[r],a[s]),br(b[r],b[s])))),2n)}
  function E(x,i,j,k){const p=[i,j,k];return sc(raw(x,0,1,2),sgn(p))}
  function C(x,p,q){let terms=[];for(const [j,k,s] of [[p,q,1n],[q,p,-1n]])for(let i=0;i<3;i++)if(i!==j)terms.push(sc(br(T(x,i,-1,y=>B(y,i,j)),T(x,i,-1,y=>T(y,j,1,w=>B(w,i,k)))),4n*s));return vs(terms)}
  function W(x,p,q){let d=[];for(let i=0;i<3;i++)if(i!==p&&i!==q)d.push(sub(T(x,i,-1,y=>E(y,i,p,q)),E(x,i,p,q)));return sub(vs(d),C(x,p,q))}
  return {triple,raw,C,W};
 }
 const o=[0,0,0],fixture=(x,j)=>x.every(a=>a===0)?chart(j,1n,2n):I,swapped=U=>(x,j)=>U(sw(x),sj(j));
 let f=fields(fixture),g=fields(swapped(fixture));
 for(const [x,a,b] of [[o,[1344n,1600n,-192n],[192n,-1344n,-1600n]],[st(o,0,-1),[-960n,-1280n,0n],[960n,0n,-1280n]]]){
  eq(sc(f.raw(x,0,1,2),10000n),[0n,...a,1n]);eq(sc(f.raw(x,0,2,1),10000n),[0n,...b,1n]);eq(g.raw(sw(x),0,1,2),f.raw(x,0,2,1));
 }
 eq(sc(sub(g.W(o,2,1),f.W(o,1,2)),10000n),[0n,1536n,1536n,-512n,1n]);eq(f.C(o,1,2),g.C(o,2,1));
 let seed=185n;function rnd(n){seed=(1664525n*seed+1013904223n)%4294967296n;return Number(seed%BigInt(n))}
 let coords=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)coords.push([i,j,k]);
 for(let t=0;t<4;t++){const data=new Map();for(const x of coords)for(let j=0;j<3;j++)data.set([...x,j].join(","),chart(rnd(3),BigInt(rnd(11)-5),7n));const U=(x,j)=>data.get([...x,j].join(","));f=fields(U);g=fields(swapped(U));for(const x of coords){for(const [i,j,k] of perms){const [[a,b,c],[d,e,f0]]=f.triple(x,i,j,k),E0=sub(vs([d,e,f0]),vs([a,b,c]));eq(add(f.raw(x,j,i,k),f.raw(x,i,j,k)),sc(br(sub(a,f0),E0),-2n));eq(add(f.raw(x,i,k,j),f.raw(x,i,j,k)),sc(br(sub(d,c),E0),-2n))}for(const [p,q] of pairs)eq(f.C(x,p,q),g.C(sw(x),sj(p),sj(q)))}}
 return count;
}
console.log(replayRaw()+' exact raw-order assertions passed');
