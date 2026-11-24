"""Exact finite checks for the new averaged block; no analytic theorem claim."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

def add_edge(out, x, mu, amount, n):
    key = (tuple(v % n for v in x), mu)
    out[key] += amount
    if not out[key]:
        del out[key]

def root_path(root, r):
    x = list(root)
    edges = []
    for mu in range(4):
        for _ in range(r[mu]):
            edges.append((tuple(x), mu))
            x[mu] += 1
    return edges

def lift(curr, b, coarse_n, connectors=False):
    n = b * coarse_n
    out = defaultdict(int)
    for (X, mu), amount in curr.items():
        root = tuple(b*v for v in X)
        target = list(root)
        target[mu] += b
        for r in product(range(b), repeat=4):
            if connectors:
                for x, nu in root_path(root, r):
                    add_edge(out, x, nu, amount, n)
            x = [root[nu]+r[nu] for nu in range(4)]
            for _ in range(b):
                add_edge(out, x, mu, amount, n)
                x[mu] += 1
            if connectors:
                for x, nu in root_path(target, r):
                    add_edge(out, x, nu, -amount, n)
    return dict(out)

def divergence(curr, n):
    out = defaultdict(int)
    for (x, mu), amount in curr.items():
        out[x] -= amount
        y = list(x)
        y[mu] = (y[mu]+1) % n
        out[tuple(y)] += amount
    return {x:a for x,a in out.items() if a}

def periods(curr):
    return [sum(a for (x,nu),a in curr.items() if nu == mu) for mu in range(4)]

def plaquette(mu, nu):
    root=(0,0,0,0)
    emu=tuple(int(i==mu) for i in range(4))
    enu=tuple(int(i==nu) for i in range(4))
    return {(root,mu):1,(emu,nu):1,(enu,mu):-1,(root,nu):-1}

# zeta=exp(i*pi/3), with zeta^2=zeta-1. Norm(a+b*zeta)=a^2+a*b+b^2.
zeta_powers=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
lap=[0,1,3,4,3,1]
weights=[Fraction(1),Fraction(4,9),Fraction(0),Fraction(1,9),
         Fraction(0),Fraction(4,9)]

def direct_variance_six(curr):
    total=Fraction(0)
    n=6
    grouped=[[ (x,a) for (x,nu),a in curr.items() if nu==mu] for mu in range(4)]
    zero_modes=0
    for p in product(range(6),repeat=4):
        amplitude_norm=0
        for row in grouped:
            real=other=0
            for x,a in row:
                phase=(-sum(p[i]*x[i] for i in range(4)))%6
                u,v=zeta_powers[phase]
                real+=a*u
                other+=a*v
            amplitude_norm+=real*real+real*other+other*other
        denominator=sum(lap[v] for v in p)
        if denominator:
            total+=Fraction(amplitude_norm,denominator)
        else:
            assert amplitude_norm==0
            zero_modes+=1
    return total/(6**4*81**2), zero_modes

def alias_covariance(k, mu):
    total=Fraction(0)
    alias_count=0
    for l in product(range(3),repeat=4):
        p=tuple((k[nu]+2*l[nu])%6 for nu in range(4))
        numerator=weights[p[mu]]
        for nu in range(4):
            numerator*=weights[p[nu]]
        denominator=sum(lap[v] for v in p)
        if denominator:
            total+=numerator/denominator
        else:
            assert not any(k)
        alias_count+=1
    return total/9,alias_count

def main():
    results={"scope":"Exact finite identities only. Analytic uniform bounds are in the proof notes.",
             "full_gauge_matrix_dimension_six":3*4*6**4,
             "full_gauge_matrix_dimension_eighteen":3*4*18**4,
             "all_color_multiplicity":3,"planes":[]}
    for mu in range(4):
        for nu in range(mu+1,4):
            current=plaquette(mu,nu)
            lifted=lift(current,3,2)
            full=lift(current,3,2,True)
            assert full==lifted
            assert divergence(lifted,6)=={}
            assert periods(lifted)==[0,0,0,0]
            direct,zero_modes=direct_variance_six(lifted)
            coarse=Fraction(0)
            checks=0
            for k in product(range(2),repeat=4):
                if not any(k):
                    continue
                c=[]
                delta=4*sum(k)
                for direction in range(4):
                    value, count=alias_covariance(k,direction)
                    assert Fraction(7,11)**12/delta<=value<=Fraction(1,delta)
                    assert value+1<=Fraction(19,delta)
                    c.append(value)
                    checks+=count
                coarse+=4*k[nu]*c[mu]+4*k[mu]*c[nu]
            coarse/=16
            assert coarse==direct
            direct_nine=lift(current,9,2)
            repeated_nine=lift(lifted,3,6)
            assert direct_nine==repeated_nine
            assert divergence(direct_nine,18)=={}
            assert periods(direct_nine)==[0,0,0,0]
            noise_squared=sum(Fraction(a,81)**2 for a in lifted.values())
            assert noise_squared<=Fraction(4,9)
            results["planes"].append({"plane":[mu,nu],
                "variance_direct_and_all_aliases":str(direct),
                "source_normalization":"per unit color and per g^2",
                "zero_mode_numerators_exactly_zero":zero_modes,
                "alias_summands_checked":checks,
                "connector_cancelled":True,"composition_b9_exact":True,
                "lifted_noise_square_norm":str(noise_squared)})
    assert len({x["variance_direct_and_all_aliases"] for x in results["planes"]})==1
    results["status"]="passed"
    path=HERE/"averaged_block_certificate.json"
    path.write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps({"status":"passed","certificate":str(path),
                      "variance":results["planes"][0]["variance_direct_and_all_aliases"]}))

if __name__=="__main__":
    main()
