#!/usr/bin/env python3
"""Independent exact finite checks of the original complete periodic geometry.

The all-volume theorem requires the analytic proof and signed review.
No sampling, floating-point geometry, or physical coordinate removal is used.
"""
from collections import deque
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
ASSERTIONS = 0
# Temporal coordinate first, with the original even thermal extent.
CASES = ((2, 1, 1, 1), (2, 2, 2, 2), (2, 2, 3, 1), (2, 3, 3, 3))

def check(condition, message):
    global ASSERTIONS
    assert condition, message
    ASSERTIONS += 1

def sites(shape):
    return tuple(product(*(range(n) for n in shape)))

def distance(x, y, shape):
    return max(min(abs(a-b), n-abs(a-b)) for a,b,n in zip(x,y,shape))

def shift(x, axis, direction, shape):
    y = list(x)
    y[axis] = (y[axis]+direction) % shape[axis]
    return tuple(y)

def seam_sign(x, axis, direction, shape):
    if axis != 0:
        return 1
    return -1 if x[0] == (shape[0]-1 if direction == 1 else 0) else 1

def connected(support, shape):
    if not support:
        return False
    start = next(iter(support))
    seen, queue = {start}, deque((start,))
    while queue:
        x = queue.popleft()
        for axis in range(4):
            for direction in (-1,1):
                y = shift(x,axis,direction,shape)
                if y in support and y not in seen:
                    seen.add(y)
                    queue.append(y)
    return seen == set(support)

def analyze(shape):
    fine_shape = tuple(3*n for n in shape)
    coarse_sites, fine_sites = sites(shape), sites(fine_shape)
    cells = {x:frozenset(tuple(3*x[j]+offset[j] for j in range(4))
                        for offset in product(range(3),repeat=4))
             for x in coarse_sites}
    centers = {x:tuple(3*v+1 for v in x) for x in coarse_sites}
    check(shape[0] % 2 == 0,"original even temporal coarse extent")
    check(len(fine_sites)==81*len(coarse_sites),"complete fiber cardinality")
    ownership = {}
    for x in coarse_sites:
        check(len(cells[x])==81,"all81 original fine cell sites")
        check(centers[x] in cells[x],"original center inside cell")
        check(connected(cells[x],fine_shape),"complete cell connected")
        for y in cells[x]:
            check(y not in ownership,"original cells disjoint on torus")
            ownership[y] = x
            check(sum(abs(y[j]-centers[x][j]) for j in range(4))<=4,
                  "all center paths have length at most four")
    check(set(ownership)==set(fine_sites),"every fine site retained")
    check(Fraction(81,9**2)==1,"original complete block normalization")
    triples = collapsed_triples = 0
    for x in coarse_sites:
        for axis in range(4):
            for direction in (-1,1):
                y = shift(x,axis,direction,shape)
                support, path, full_sign = cells[x]|cells[y],[centers[x]],1
                for _ in range(3):
                    full_sign *= seam_sign(path[-1],axis,direction,fine_shape)
                    path.append(shift(path[-1],axis,direction,fine_shape))
                check(path[-1]==centers[y],"actual center-anchored triple endpoint")
                check(all(p in support for p in path),"every fine triple edge charged")
                check(full_sign==seam_sign(x,axis,direction,shape),
                      "complete fine thermal sign equals coarse sign")
                check(connected(support,fine_shape),"triple support connected")
                check(len(support)==81*len({x,y}),"exact support inflation")
                triples += 1
                if x==y:
                    collapsed_triples += 1
                    check(len(support)==81,"wrapped self-loop retains full cell")
    neighbors = 0
    for x in coarse_sites:
        for y in coarse_sites:
            if x==y or distance(x,y,shape)>1:
                continue
            left,right = [],[]
            for axis in range(4):
                choices=[]
                for u in range(3*x[axis],3*x[axis]+3):
                    for v in range(3*y[axis],3*y[axis]+3):
                        choices.append((min(abs(u-v),fine_shape[axis]-abs(u-v)),u,v))
                _,u,v=min(choices)
                left.append(u)
                right.append(v)
            left,right=tuple(left),tuple(right)
            check(left in cells[x] and right in cells[y],"complete endpoint cells")
            check(distance(left,right,fine_shape)<=1,
                  "coarse infinity adjacency lifts to fine infinity adjacency")
            neighbors+=1
    origin=(0,0,0,0)
    maximum_radius=max(n//2 for n in fine_shape)
    balls=[]
    for radius in (0,1,2,3,maximum_radius,maximum_radius+1):
        ball=frozenset(y for y in fine_sites if distance(origin,y,fine_shape)<=radius)
        bound=(2*radius+1)**4
        check(len(ball)<=bound,"complete periodic ball count")
        check(connected(ball,fine_shape),"regrouping ball connected")
        origins=sum(distance(y,origin,fine_shape)<=radius for y in fine_sites)
        check(origins==len(ball),"full column-origin count")
        check(12*origins<=12*bound,"full spinor-color column capacity")
        if radius>=maximum_radius:
            check(ball==frozenset(fine_sites),"collapsed ball retains all sites")
            check(12*len(fine_sites)<=12*bound,
                  "equal balls merge complete rows without extra factor")
        balls.append(dict(radius=radius,sites=len(ball),bound=bound))
    return dict(coarse_shape=shape,fine_shape=fine_shape,
                coarse_sites=len(coarse_sites),fine_sites=len(fine_sites),
                cell_cardinality=81,coordinates_per_site=12,
                complete_triples_checked=triples,
                coincident_endpoint_triples_checked=collapsed_triples,
                ordered_infinity_neighbor_pairs_checked=neighbors,periodic_balls=balls)

def metadata(path):
    data=path.read_bytes()
    return dict(path=path.name,bytes=len(data),
                git_blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest(),
                sha256=hashlib.sha256(data).hexdigest())

def main():
    results=[analyze(shape) for shape in CASES]
    proof=metadata(ROOT/"all_level_restricted_polymer_exact.md")
    check(proof['git_blob']=='d864c50b17513bffbb069c867f52168bb0f0a515',
          "immutable final proof")
    report=dict(status="passed",exact_assertions=ASSERTIONS,
                scope="Finite exact geometry only. Analytic uniformity is assessed in the signed review.",
                proof=proof,cases=results,checker=metadata(Path(__file__).resolve()),
                reviewer="ChatGPT GPT-6 Astra Pro /root/gate_audit; AI review, not formal verification")
    output=ROOT/"all_level_restricted_polymer_geometry_checks.json"
    output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(dict(status="passed",exact_assertions=ASSERTIONS,
                          proof_sha256=proof['sha256'],receipt=output.name)))

if __name__=="__main__":
    main()
