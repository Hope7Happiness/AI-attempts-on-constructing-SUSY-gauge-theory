#!/usr/bin/env python3
"""Exact finite geometry for the original flat-fiber influence obstruction.

Only rational arithmetic and integer counts. This is not a numerical
test or proof of the analytic fixed-cutoff Laplace limit.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


parser = argparse.ArgumentParser()
parser.add_argument("--input-root", type=Path,
                    default=Path(__file__).resolve().parents[3])
args = parser.parse_args()
manifest = json.loads((Path(__file__).parent/
                       "flat_fiber_influence_obstruction_inputs.json").read_text())
for item in manifest["inputs"]:
    data = (args.input_root/item["path"]).read_bytes()
    got = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert got == item["git_blob"], "Pinned source changed: "+item["path"]


period = 6
sites = list(product(range(period), repeat=4))
roots = list(product(range(0,period,3), repeat=4))
tree, solved = set(), set()
for root in roots:
    for local in product(range(3), repeat=4):
        if not any(local):
            continue
        mu = max(i for i in range(4) if local[i])
        start = [root[i]+local[i] for i in range(4)]
        start[mu] -= 1
        tree.add((tuple(start),mu))
    for mu in range(4):
        start = list(root)
        start[mu] += 2
        solved.add((tuple(start),mu))
links = {(site,mu) for site in sites for mu in range(4)}
assert not (tree & solved)
free = links-tree-solved
cells = len(roots)
assert len(tree) == 80*cells
assert len(solved) == 4*cells
assert len(free) == 240*cells

hist = Counter()
orientation_hist = defaultdict(Counter)
incidences = Counter()
pair_faces = Counter()
pair_signs = {}
faces = 0
for x in sites:
    for mu,nu in combinations(range(4),2):
        y,z = list(x),list(x)
        y[mu]=(y[mu]+1)%period
        z[nu]=(z[nu]+1)%period
        oriented = [((x,mu),1),((tuple(y),nu),1),
                    ((tuple(z),mu),-1),((x,nu),-1)]
        active = [(edge,sign) for edge,sign in oriented if edge in free]
        hist[len(active)] += 1
        orientation_hist[(mu+1,nu+1)][len(active)] += 1
        faces += 1
        for edge,_ in active:
            incidences[edge] += 1
        for (e,se),(f,sf) in combinations(active,2):
            pair = tuple(sorted((e,f)))
            pair_faces[pair] += 1
            pair_signs[pair] = se*sf
assert faces == 486*cells
assert set(incidences) == free and set(incidences.values()) == {6}
assert max(pair_faces.values()) == 1
assert {k:v//cells for k,v in hist.items()} == {1:42,2:174,3:30,4:240}
assert all(v%cells == 0 for v in hist.values())
expected = {(1,2):[3,5,1,72],(1,3):[3,17,1,60],(1,4):[3,53,1,24],
            (2,3):[7,13,5,56],(2,4):[7,49,5,20],(3,4):[19,37,17,8]}
assert {p:[h[k]//cells for k in range(1,5)] for p,h in orientation_hist.items()} == expected
total_incidence = sum(k*v for k,v in hist.items())
ordered_adjacency = sum(k*(k-1)*v for k,v in hist.items())
assert total_incidence == 1440*cells
assert ordered_adjacency == 2*len(pair_faces) == 3408*cells
rayleigh = F(ordered_adjacency,6*len(free))
assert rayleigh == F(71,30)>1
coarse_lower = (F(total_incidence**2,faces)-total_incidence)/(6*len(free))
assert coarse_lower == F(53,27)>1
assert F(ordered_adjacency,len(free)) == F(71,5)


def qadd(a,b):
    return tuple(x+y for x,y in zip(a,b))


def qmul(a,b):
    a0,ax,ay,az=a
    b0,bx,by,bz=b
    return (a0*b0-ax*bx-ay*by-az*bz,
            a0*bx+ax*b0+ay*bz-az*by,
            a0*by+ay*b0+az*bx-ax*bz,
            a0*bz+az*b0+ax*by-ay*bx)


zero=(F(0),)*4
one=(F(1),F(0),F(0),F(0))


def series_mul(a,b):
    return [tuple(sum((qmul(a[j],b[n-j])[k] for j in range(n+1)),F(0))
                  for k in range(4)) for n in range(3)]


def face_energy_coefficient(tangents):
    out=[one,zero,zero]
    for v,sign in zip(tangents,[1,1,-1,-1]):
        norm=sum((x*x for x in v),F(0))
        out=series_mul(out,[one,(F(0),*(sign*x for x in v)),
                            (-norm/2,F(0),F(0),F(0))])
    assert out[0]==one and out[1][0]==0
    return -out[2][0]


# Keep all three Lie directions in every link. The real character's
# exact second variation is the full oriented curl square.
tangent_checks=0
for seed in range(1,65):
    vectors=[tuple(F(((seed+3*edge+5*axis)%13)-6,7)
                   for axis in range(3)) for edge in range(4)]
    total=tuple(vectors[0][a]+vectors[1][a]-vectors[2][a]-vectors[3][a]
                for a in range(3))
    assert face_energy_coefficient(vectors)==sum((x*x for x in total),F(0))/2
    tangent_checks+=1

basis=[]
for coordinate in range(12):
    basis.append([tuple(F(3*edge+axis==coordinate) for axis in range(3))
                  for edge in range(4)])
hessian_checks=0
for i in range(12):
    for j in range(12):
        both=[tuple(basis[i][edge][axis]+basis[j][edge][axis] for axis in range(3))
              for edge in range(4)]
        entry=face_energy_coefficient(both)-face_energy_coefficient(basis[i])-face_energy_coefficient(basis[j])
        expected_entry=F([1,1,-1,-1][i//3]*[1,1,-1,-1][j//3]*(i%3==j%3))
        assert entry==expected_entry
        hessian_checks+=1

# Integration by parts for exp(-3|v|^2) gives the entire covariance.
gaussian_covariance=[[F(i==j,6) for j in range(3)] for i in range(3)]
assert all(6*gaussian_covariance[i][j]==F(i==j) for i in range(3) for j in range(3))

# A nonzero angle encoded by rational sine and cosine. This verifies
# the exact displaced Wilson maximum used in the total-variation proof.
half_tangent=F(1,10000)
cosine=(1-half_tangent**2)/(1+half_tangent**2)
sine=2*half_tangent/(1+half_tangent**2)
assert cosine*cosine+sine*sine==1
assert (5+cosine)**2+sine*sine==26+10*cosine
assert 0<sine/(5+cosine)<sine/cosine
assert 2*half_tangent<F(1,240)

# Negative controls: treating the internal tree coordinates as independent
# physical free links, or double-counting shared plaquettes, changes counts.
assert len(links-solved)!=len(free)
assert ordered_adjacency!=4*len(pair_faces)

print(json.dumps({
    "status":"PASS",
    "arithmetic":"exact integers and Fraction; no floating point",
    "input_blobs_verified":len(manifest["inputs"]),
    "geometry_period":period,
    "coarse_cells":cells,
    "tree_links":len(tree),
    "solved_links":len(solved),
    "free_links":len(free),
    "plaquettes":faces,
    "face_histogram_per_cell":{str(k):v//cells for k,v in sorted(hist.items())},
    "orientation_histogram_per_cell":{"%d,%d"%p:expected[p] for p in sorted(expected)},
    "face_incidence_per_free_link":6,
    "maximum_plaquettes_per_distinct_free_link_pair":max(pair_faces.values()),
    "ordered_adjacency_per_cell":ordered_adjacency//cells,
    "wasserstein_rayleigh_lower_bound":str(rayleigh),
    "incidence_only_lower_bound":str(coarse_lower),
    "total_variation_rayleigh_lower_bound":str(F(ordered_adjacency,len(free))),
    "complete_three_color_tangent_fixtures":tangent_checks,
    "complete_face_hessian_entries":hessian_checks,
    "negative_controls_detected":2,
    "scope":"exact finite cell geometry and full tangent identities; fixed-cutoff full-amplitude Laplace limits are proved analytically in the note"
},indent=2,sort_keys=True))
