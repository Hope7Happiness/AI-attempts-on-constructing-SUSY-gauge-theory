#!/usr/bin/env python3
"""Exact finite full-coordinate mass Hessian and source contacts."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import factorial
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent
checks = 0
negative_controls = []

def check(value, label):
    global checks
    if not value:
        raise AssertionError(label)
    checks += 1

# Ordinary Taylor coefficients of 1,t,s,t^2,ts,s^2.
ZERO = (Q(0),)*6
ONE = (Q(1),)+(Q(0),)*5
def jet(x):
    return x if isinstance(x, tuple) else (Q(x),)+(Q(0),)*5
def ja(a,b):
    return tuple(x+y for x,y in zip(a,b))
def js(a,x):
    return tuple(v*x for v in a)
def jm(a,b):
    if not any(a) or not any(b):
        return ZERO
    return (a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],
            a[0]*b[3]+a[1]*b[1]+a[3]*b[0],
            a[0]*b[4]+a[1]*b[2]+a[2]*b[1]+a[4]*b[0],
            a[0]*b[5]+a[2]*b[2]+a[5]*b[0])
def ji(a):
    if not a[0]:
        raise ZeroDivisionError("zero jet body")
    n=ja(js(a,1/a[0]),js(ONE,-1))
    return js(ja(ja(ONE,js(n,-1)),jm(n,n)),1/a[0])
def jp(a,n):
    out=ONE
    for _ in range(n):
        out=jm(out,a)
    return out
def jlog(a):
    n=ja(js(a,1/a[0]),js(ONE,-1))
    return ja(n,js(jm(n,n),-Q(1,2)))
def total(values):
    out=ZERO
    for value in values:
        out=ja(out,value)
    return out
def zeros(n,m=None):
    return [[ZERO for _ in range(n if m is None else m)] for _ in range(n)]
def ident(n):
    return [[jet(i==j) for j in range(n)] for i in range(n)]
def tr(a):
    return [list(r) for r in zip(*a)]
def ma(a,b):
    return [[ja(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def ms(a,x):
    return [[js(v,x) for v in r] for r in a]
def mm(a,b):
    return [[total(jm(x,y) for x,y in zip(r,s) if any(x) and any(y))
             for s in tr(b)] for r in a]
def mc(a,k):
    return [[jet(v[k]) for v in row] for row in a]
def trace(a):
    return total(a[i][i] for i in range(len(a)))
def matrix_check(a,b,label):
    check(a==b,label)
def inverse(a):
    n=len(a)
    out=[list(a[i])+ident(n)[i] for i in range(n)]
    for j in range(n):
        p=next(i for i in range(j,n) if out[i][j][0])
        out[j],out[p]=out[p],out[j]
        factor=ji(out[j][j])
        out[j]=[jm(v,factor) for v in out[j]]
        for i in range(n):
            if i!=j and any(out[i][j]):
                factor=out[i][j]
                out[i]=[ja(x,js(jm(factor,y),-1)) for x,y in zip(out[i],out[j])]
    return [r[n:] for r in out]
def pfaffians(a):
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return ONE
        if mask.bit_count()%2:
            return ZERO
        first=(mask&-mask).bit_length()-1
        rest=mask^(1<<first)
        out=ZERO
        sign=1
        left=rest
        while left:
            bit=left&-left
            j=bit.bit_length()-1
            if any(a[first][j]):
                out=ja(out,js(jm(a[first][j],pf(rest^bit)),sign))
            sign=-sign
            left^=bit
        return out
    return pf
def blocks(block_list):
    out=zeros(sum(len(b) for b in block_list))
    start=0
    for b in block_list:
        for i,row in enumerate(b):
            for j,value in enumerate(row):
                out[start+i][start+j]=value
        start+=len(b)
    return out

spin_c=[[jet(x) for x in r] for r in
        ((0,1,0,0),(-1,0,0,0),(0,0,0,1),(0,0,-1,0))]
spin_j=[[jet(x) for x in r] for r in
        ((0,0,1,0),(0,0,0,-1),(-1,0,0,0),(0,1,0,0))]
spin_chir=[[jet((1 if i<2 else -1) if i==j else 0)
            for j in range(4)] for i in range(4)]
C=blocks([spin_c]*3)
CF=blocks([C,C])
CHIR=blocks([spin_chir]*6)
I=ident(24)
IC=ident(12)
q=zeros(12,24)
for i in range(12):
    q[i][i]=jet(Q(3,5))
    q[i][12+i]=jet(Q(4,5))
matrix_check(mm(q,tr(q)),IC,"full coisometry")
matrix_check(mm(mm(q,ms(CF,-1)),tr(q)),ms(C,-1),"full charge compatibility")
F=zeros(4,24)
raw_coordinates=(0,1,14,15)
for i,x in enumerate(raw_coordinates):
    F[i][x]=ONE
mass=zeros(24)
root=zeros(24)
for i in range(24):
    v=(Q(0),Q(i<12),Q(i>=12),Q(0),Q(0),Q(0))
    mass[i][i]=v
    root[i][i]=ja(ja(ONE,js(v,-Q(1,2))),js(jm(v,v),-Q(1,8)))
ht,hs=mc(mass,1),mc(mass,2)

def original_operator(angle,singular=False):
    d=zeros(24)
    for colour in range(3):
        for site in range(2):
            for spin in range(4):
                i=site*12+colour*4+spin
                d[i][i]=jet(angle*angle/(1+angle*angle))
                for other in range(4):
                    j=(1-site)*12+colour*4+other
                    d[i][j]=js(spin_j[spin][other],angle/(1+angle*angle))
    if singular:
        for i in range(24):
            if i%12<4:
                for j in range(24):
                    if j%12<4:
                        a,b=i//12,j//12
                        d[i][j]=jet(((1 if a==b else 0)
                            -(Q(3,5) if a==0 else Q(4,5))
                            *(Q(3,5) if b==0 else Q(4,5)))
                            if i%4==j%4 else 0)
    matrix_check(mm(tr(d),CF),mm(CF,d),"charge transpose")
    matrix_check(ma(d,tr(d)),ms(mm(tr(d),d),2),"complete overlap circle")
    matrix_check(ma(mm(d,CHIR),mm(CHIR,d)),ms(mm(mm(d,CHIR),d),2),"Ginsparg Wilson")
    return d

def bordered(a,rows):
    n,r=len(a),len(rows)
    out=zeros(n+r)
    for i in range(n):
        out[i][:n]=a[i][:]
    for i in range(r):
        for j in range(n):
            out[j][n+i]=js(rows[i][j],-1)
            out[n+i][j]=rows[i][j]
    return out

def fiber(angle,prior,singular=False):
    d=original_operator(angle,singular)
    dm=ma(mass,mm(mm(root,d),root))
    matrix_check(ma(ma(ms(mc(dm,3),2),ms(mc(dm,4),2)),ms(mc(dm,5),2)),
                 zeros(24),"constant-mass second matrix derivative is zero")
    lifted=ma(dm,mm(tr(q),q))
    inv=inverse(lifted)
    g=mc(inv,0)
    for h,k,slot,factor in ((ht,hs,4,1),(ht,ht,3,2),(hs,hs,5,2)):
        vh=ma(h,ms(ma(mm(h,d),mm(d,h)),-Q(1,2)))
        vk=ma(k,ms(ma(mm(k,d),mm(d,k)),-Q(1,2)))
        vhk=ms(ma(ma(mm(mm(h,d),k),mm(mm(k,d),h)),
                  ms(ma(mm(mm(h,k),d),mm(d,mm(h,k))),-1)),Q(1,4))
        matrix_check(ms(mc(dm,slot),factor),vhk,"direct physical second local mass matrix")
        wrong=ma(mm(mm(mm(mm(g,vh),g),vk),g),mm(mm(mm(mm(g,vk),g),vh),g))
        answer=ma(wrong,ms(mm(mm(g,vhk),g),-1))
        matrix_check(ms(mc(inv,slot),factor),answer,"independent jet elimination Hessian")
        check(ms(mc(inv,slot),factor)!=wrong,"omitted second matrix term fails")
        negative_controls.append("second local matrix contact")
    scalar=pfaffians(mm(CF,lifted))((1<<24)-1)
    log_scalar=jlog(scalar)
    for first,second,slot,factor in ((1,2,4,1),(1,1,3,2),(2,2,5,2)):
        a,b,ab=mc(dm,first),mc(dm,second),ms(mc(dm,slot),factor)
        exact=js(trace(ma(mm(g,ab),ms(mm(mm(mm(g,a),g),b),-1))),Q(1,2))[0]
        check(factor*log_scalar[slot]==exact,"direct Pfaffian score Hessian")
    check(scalar[4]==scalar[0]*(log_scalar[4]+log_scalar[1]*log_scalar[2]),
          "second score and first-score product retained")
    check(scalar[4]!=scalar[0]*log_scalar[1]*log_scalar[2],"fixed-score exponential fails")
    negative_controls.append("second Pfaffian score")
    joint=zeros(16)
    ac=mm(C,ma(IC,ms(mm(mm(q,inv),tr(q)),-1)))
    fm=mm(mm(F,inv),tr(q))
    hh=mm(mm(mm(F,inv),ms(CF,-1)),tr(F))
    # Retained degree r carries its exact physical factor sqrt(3)^r.
    for i in range(12):
        for j in range(12):
            joint[i][j]=ac[i][j]
    for i in range(4):
        for j in range(12):
            joint[12+i][j]=fm[i][j]
            joint[j][12+i]=js(fm[i][j],-1)
        for j in range(4):
            joint[12+i][12+j]=hh[i][j]
    matrix_check(joint,ms(tr(joint),-1),"full source skewness")
    all_pf=pfaffians(joint)
    fine_pf=pfaffians(bordered(mm(CF,dm),F))
    original={}
    for mask in range(16):
        if mask.bit_count()%2==0:
            original[mask]=fine_pf(((1<<24)-1)|(mask<<24))
            check(jm(scalar,all_pf(((1<<12)-1)|(mask<<12)))==original[mask],
                  "normalized kernel versus undivided fine Berezin polynomial")
    if singular:
        check(original[0][0]==0,"original physical vacuum zero")
        check(original[15][0]!=0,"saturated source survives physical zero")
        check(scalar[0]>0,"complete lifted body positive")
    return {"D":d,"joint":joint,"pf":all_pf,"original":original,
            "weight":js(scalar,prior/3**6),"score":log_scalar}

left=fiber(Q(1,3),Q(2,7),True)
right=fiber(Q(2,3),Q(5,7))
weight=ja(left["weight"],right["weight"])
probability=jm(left["weight"],ji(weight))
check(probability[0]*(1-probability[0])
      *(left["score"][1]-right["score"][1])
      *(left["score"][2]-right["score"][2])!=0,
      "two-score covariance is nonzero in the complete mixture")
delta_pf=pfaffians(ma(left["joint"],ms(right["joint"],-1)))

@lru_cache(None)
def stirling(n,k):
    if n==k==0:
        return 1
    if n==0 or k==0 or k>n:
        return 0
    return k*stirling(n-1,k)+stirling(n-1,k-1)

@lru_cache(None)
def cumulant(n):
    return total(js(jp(probability,k),(-1)**(k-1)*factorial(k-1)*stirling(n,k))
                 for k in range(1,n+1))

density={}
logarithm={0:jlog(weight)}
nonzero={}
digest=sha256()
for mask in range(1<<16):
    degree=mask.bit_count()
    if degree%2:
        continue
    density[mask]=ja(jm(left["weight"],left["pf"](mask)),jm(right["weight"],right["pf"](mask)))
    if degree:
        value=jm(cumulant(degree//2),delta_pf(mask))
        if degree==2:
            value=ja(value,right["pf"](mask))
        logarithm[mask]=value
        if value[4]:
            nonzero[degree]=nonzero.get(degree,0)+1
    digest.update((str(mask)+":"+str(logarithm[mask])+"\n").encode())

def sign(a,b):
    count=0
    while a:
        bit=a&-a
        count+=(b&(bit-1)).bit_count()
        a^=bit
    return -1 if count%2 else 1

# Independent d_t(rho*d_s log rho)=d_ts rho, with full exterior ordering.
selected={0,(1<<16)-1}
for degree in (2,4,6,8,10,12,14):
    patterns=list(combinations(range(16),degree))
    for indices in (patterns[0],patterns[len(patterns)//2],patterns[-1]):
        selected.add(sum(1<<i for i in indices))
for mask in sorted(selected):
    answer=Q(0)
    sub=mask
    while True:
        other=mask^sub
        if sub.bit_count()%2==0:
            answer+=sign(sub,other)*(density[sub][1]*logarithm[other][2]
                                     +density[sub][0]*logarithm[other][4])
        if not sub:
            break
        sub=(sub-1)&mask
    check(answer==density[mask][4],"independent exterior mixed Hessian identity")
check(nonzero.get(4,0)>0,"nonzero generated four-field Hessian")
check(any(v[4] for m,v in logarithm.items() if m>>12),"original sources retained")
check(any(v[4] for m,v in logarithm.items() if m>>12 and m&((1<<12)-1)),
      "mixed retained and original sources retained")

def pa(a,b):
    out=dict(a)
    for mask,value in b.items():
        out[mask]=ja(out.get(mask,ZERO),value)
    return {m:v for m,v in out.items() if any(v)}
def ps(a,x):
    return {m:js(v,x) for m,v in a.items() if any(v)}
def pm(a,b):
    out={}
    for am,av in a.items():
        for bm,bv in b.items():
            if not am&bm:
                m=am|bm
                out[m]=ja(out.get(m,ZERO),js(jm(av,bv),sign(am,bm)))
    return {m:v for m,v in out.items() if any(v)}
def quadratic(a):
    return {(1<<i)|(1<<j):a[i][j]
            for i in range(len(a)) for j in range(i+1,len(a)) if any(a[i][j])}
def pe(a):
    out={0:ONE}
    term={0:ONE}
    for j in range(1,3):
        term=ps(pm(term,a),Q(1,j))
        out=pa(out,term)
    return out
def pc(a,k,factor=1):
    return {m:jet(factor*v[k]) for m,v in a.items() if factor*v[k]}
def euler(a,sites):
    return {m:js(v,sum(bool(m&(1<<i)) for i in sites))
            for m,v in a.items() if any(m&(1<<i) for i in sites)}

inverse_mass=zeros(24)
inverse_root=zeros(24)
for i in range(24):
    v=mass[i][i]
    inverse_mass[i][i]=ja(ja(ONE,v),jm(v,v))
    inverse_root[i][i]=ja(ja(ONE,js(v,Q(1,2))),js(jm(v,v),Q(3,8)))
contact_matrix=ms(mm(mm(F,mm(ms(CF,-1),inverse_mass)),tr(F)),-1)
contact=pe(quadratic(contact_matrix))
source_sites=({0,1},{2,3})
raw_contact=mm(mm(F,ms(CF,-1)),tr(F))
qh=ps(quadratic(mm(mm(F,mm(ms(CF,-1),ht)),tr(F))),2)
qs=ps(quadratic(mm(mm(F,mm(ms(CF,-1),hs)),tr(F))),2)
constant_contact=pe(ps(quadratic(raw_contact),-1))

for fixture in (left,right):
    raw=fixture["original"]
    rescaled={}
    for mask,value in raw.items():
        factor=ONE
        for i,coordinate in enumerate(raw_coordinates):
            if mask&(1<<i):
                factor=jm(factor,inverse_root[coordinate][coordinate])
        rescaled[mask]=jm(value,factor)
    actual=pm(contact,rescaled)
    zero=pc(raw,0)
    for same,slot,factor in ((False,4,1),(True,3,2)):
        hsites=source_sites[0]
        ksites=source_sites[0] if same else source_sites[1]
        qk=qh if same else qs
        dh,dk=pc(raw,1),pc(raw,1 if same else 2)
        stated=pc(raw,slot,factor)
        stated=pa(stated,ps(euler(dk,hsites),Q(1,2)))
        stated=pa(stated,ps(euler(dh,ksites),Q(1,2)))
        stated=pa(stated,ps(euler(euler(zero,ksites),hsites),Q(1,4)))
        if same:
            stated=pa(stated,ps(euler(zero,hsites),Q(1,2)))
        stated=pa(stated,ps(pm(qh,pa(dk,ps(euler(zero,ksites),Q(1,2)))),-Q(1,2)))
        stated=pa(stated,ps(pm(qk,pa(dh,ps(euler(zero,hsites),Q(1,2)))),-Q(1,2)))
        stated=pa(stated,ps(pm(pm(qh,qk),zero),Q(1,4)))
        omitted_pair=stated
        if same:
            stated=pa(stated,ps(pm(qh,zero),-1))
        stated=pm(constant_contact,stated)
        target=pc(actual,slot,factor)
        for mask in range(16):
            check(stated.get(mask,ZERO)==target.get(mask,ZERO),"second doubled-source contacts")
        if same and fixture is right:
            check(pm(constant_contact,omitted_pair)!=stated,"omitted second pair contact fails")
            negative_controls.append("second original source pair contact")

check(8*156**3+156**2==30395664,"inverse Hessian constant")
check(3*(8*156**3+156**2)==91186992,"Schur Hessian constant")
check(6*(156+4*156**2)==585000,"full trace Hessian constant")
check(Q(3,16)+Q(1,32)+Q(1,64)==Q(15,64),"primitive reserve")
check(Q(2)*Q(1,4)*Q(1,2)==Q(1,4),"ordered double-site coefficient factor")

parser=argparse.ArgumentParser()
parser.add_argument("--output",type=Path,default=HERE/"second_local_mass_checks.json")
args=parser.parse_args()
receipt={
    "status":"passed","exact_assertions":checks,
    "fine_majorana_coordinates":24,"retained_majorana_coordinates":12,
    "independent_original_source_tags":4,
    "complete_even_source_coefficients_enumerated":len(logarithm),
    "mass_taylor_coefficients_per_source":6,
    "independent_exterior_product_targets":len(selected),
    "physical_zero_saturated_fixture":True,
    "negative_controls":negative_controls,
    "nonzero_mixed_mass_hessian_by_degree":nonzero,
    "full_logarithmic_hessian_digest":digest.hexdigest(),
    "checker_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
    "proof_sha256":sha256((HERE/"second_local_mass_response.md").read_bytes()).hexdigest(),
    "scope":"Exact rational complete-coordinate algebra. The two-fiber fixture is not an original interacting compact SU(2) integral. No volume, cutoff, original-vacuum, coarse-complement or continuum estimate is inferred."
}
args.output.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
print(json.dumps(receipt,indent=2,sort_keys=True))
