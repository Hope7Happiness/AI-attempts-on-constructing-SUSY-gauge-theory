#!/usr/bin/env python3
"""Exact finite controls for the full flat-coarse finite-beta proof.

No physical Haar integral, continuum limit, or joint spectral gap is computed.
Run from the repository root; the five source blobs must match their pins.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
COUNTS = Counter()

def check(ok, phase, detail=""):
    if not ok:
        raise AssertionError((phase, detail))
    COUNTS[phase] += 1

def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

SOURCES = {
    "n1/research/joint65_20261211/overlap_joint_covariance_20261212.md":
        "9395e38e7662ff95e32a73750b8304f9d5062dad",
    "n1/research/joint65_20261211/overlap_complete_hard_gradient_20261212.md":
        "dc97797d315e2936c6e9ee506bd6b7c22782af1a",
    "n1/research/overlap_adjoint_20261205/original_collar_one_link_connected.md":
        "8b2132f418a0b53295e7be366fee384d103eea1a",
    "n1/research/overlap_adjoint_20261205/gauge_weight.md":
        "b48862a87ad76d1e70707bb647f582671a73238f",
    "n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md":
        "f1c9be16f985bef85869c7c86f04981537aa3ca4",
}
for p, sha in SOURCES.items():
    check(git_blob((ROOT / p).read_bytes()) == sha, "immutable_sources", p)

# Rational constants: the remaining analytic ingredients are in the proof.
def exp_lower(integer, terms):
    return sum((F(integer)**j / factorial(j) for j in range(terms + 1)), F(0))

for exponent, target, terms in [(6, 312, 18), (5, 128, 18),
                                (7, 768, 22), (9, 6144, 28)]:
    check(exp_lower(exponent, terms) > target, "partition_constants",
          (exponent, target, terms))
check(768**3 == 12 * 6144**2, "partition_constants")
check(F(16, 15) + F(4, 3) == F(12, 5), "partition_constants")
check(F(12, 5) - 2 == F(2, 5), "partition_constants")
check(F(1, 2) * F(240, 960)**3 == F(1, 128), "partition_constants")
check(F(1, 12) * F(1, 4)**3 == F(1, 768), "partition_constants")
check(F(486, 2) == 243, "partition_constants")
check(240 * F(3, 2) == 360, "partition_constants")
check(243 + 486 * (6 + 5 + F(2, 5)) + 240 * (7 + 9)
      == F(48117, 5) < 10000, "partition_constants")
check(384 * 20000 == 7680000, "partition_constants")
check(8 * 8 * 2**2 == 256, "source_constants")
check(F(16**2, 2) == 128, "source_constants")
check(16 * 128 * 7680000 == 15728640000, "source_constants")
check(15728640000 // 4 == 3932160000, "source_constants")
check(48 * 3932160000 == 188743680000, "source_constants")
check(F(6, 11) * F(88, 85) == F(48, 85), "source_constants")
check(F(8, 7) * F(7, 6) == F(4, 3), "source_constants")
check(2 * 7680000 == 15360000, "source_constants")
check(16 * F(4, 3) == F(64, 3), "source_constants")
check(159 * F(8, 512)**2 <= F(1, 4), "source_constants")

# Independent integer word construction on every one of the 240 hard types.
def endpoint(word):
    return tuple(word.count(mu) for mu in range(4))

def target_word(r, mu):
    if r[mu] < 2:
        out = list(r)
        out[mu] += 1
        return [nu for nu in range(4) for _ in range(out[nu])]
    out = list(r)
    out[mu] = 0
    return [mu] * 3 + [nu for nu in range(4) for _ in range(out[nu])]

def fill(r, mu):
    first = [nu for nu in range(4) for _ in range(r[nu])] + [mu]
    last = target_word(r, mu)
    current = list(first)
    swaps = []
    for i, wanted in enumerate(last):
        j = current.index(wanted, i)
        while j > i:
            a, b = current[j-1:j+1]
            prefix = current[:j-1]
            swaps.append((tuple(prefix), endpoint(prefix), a, b))
            current[j-1], current[j] = current[j], current[j-1]
            j -= 1
    check(current == last, "integer_word_geometry", (r, mu))
    return first, last, swaps

def add_step(x, mu, amount=1):
    out = list(x)
    out[mu] += amount
    return tuple(out)

def chain(word):
    out = Counter()
    x = (0, 0, 0, 0)
    for mu in word:
        out[x, mu] += 1
        x = add_step(x, mu)
    return out

def cleaned(c):
    return {k: v for k, v in c.items() if v}

def face_chain(x, a, b):
    out = Counter()
    out[x, a] += 1
    out[add_step(x, a), b] += 1
    out[add_step(x, b), a] -= 1
    out[x, b] -= 1
    return out

ROWS = {}
columns = defaultdict(Counter)
weighted = defaultdict(Counter)
for r in product(range(3), repeat=4):
    for mu in range(4):
        first, last, swaps = fill(r, mu)
        if not swaps:
            continue
        check(len(swaps) ==
              (sum(r[nu] for nu in range(mu + 1, 4)) +
               (3 * sum(r[:mu]) if r[mu] == 2 else 0)),
              "integer_word_geometry", (r, mu))
        diff = chain(first)
        diff.subtract(chain(last))
        faces = Counter()
        used = []
        for prefix, x, a, b in swaps:
            check(all(0 <= v <= 2 for v in x), "integer_word_geometry")
            faces.update(face_chain(x, a, b))
            p = (x, min(a, b), max(a, b))
            used.append(p)
            columns[(min(a,b), max(a,b))][x] += 1
            weighted[(min(a,b), max(a,b))][x] += len(swaps)
        check(cleaned(diff) == cleaned(faces), "integer_word_geometry")
        check(len(set(used)) == len(used), "integer_word_geometry")
        ROWS[(r, mu)] = (first, last, swaps)

check(len(ROWS) == 240, "integer_word_geometry")
check(max(len(row[2]) for row in ROWS.values()) == 18, "integer_word_geometry")
expected = [(162,36,180,864), (162,24,168,1026), (162,20,192,1188),
            (162,12,84,1026), (162,8,84,1188), (162,4,36,1188)]
table = []
for ab, exp in zip(sorted(columns), expected):
    got = (sum(columns[ab].values()), max(columns[ab].values()),
           max(weighted[ab].values()), sum(weighted[ab].values()))
    check(got == exp, "integer_word_geometry", (ab,got,exp))
    table.append({"axes": list(ab), "values": list(got)})
check(max(max(c.values()) for c in weighted.values()) == 192,
      "integer_word_geometry")

# Exact noncommuting unit quaternions: full group words, not linearization.
ONE = (F(1), F(0), F(0), F(0))
def qm(p,q):
    a,b,c,d = p
    e,f,g,h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def qi(p):
    return (p[0], -p[1], -p[2], -p[3])
def qc(p):
    return 2 * (1-p[0])
def unit(p):
    return sum(v*v for v in p) == 1
def mod6(x):
    return tuple(v % 6 for v in x)

@lru_cache(None)
def link(den, x, mu):
    x = mod6(x)
    r = tuple(v % 3 for v in x)
    if (r,mu) not in ROWS:
        return ONE
    seed = sum((j+1)*v for j,v in enumerate(x)) + 7*mu
    t = [F(((seed + 3*j) % 5) - 2, den) for j in range(3)]
    s = sum(v*v for v in t)
    out = ((1-s)/(1+s), *(2*v/(1+s) for v in t))
    return out

def path(den, base, word):
    x = mod6(base)
    out = ONE
    for mu in word:
        out = qm(out, link(den, x, mu))
        x = mod6(add_step(x,mu))
    return out

def face(den, x, a, b):
    x = mod6(x)
    return qm(qm(link(den,x,a), link(den,mod6(add_step(x,a)),b)),
              qm(qi(link(den,mod6(add_step(x,b)),a)), qi(link(den,x,b))))

noncommuting_seen = False
for den in (7, 1000000):
    for base in ((0,0,0,0),(3,3,3,3)):
        for (r,mu),(first,last,swaps) in ROWS.items():
            product_faces = ONE
            for prefix, local, a, b in swaps:
                x = tuple(base[j]+local[j] for j in range(4))
                pref = path(den,base,prefix)
                plaquette = face(den,x,a,b)
                check(unit(plaquette), "nonlinear_group_words")
                conjugated = qm(qm(pref,plaquette),qi(pref))
                product_faces = qm(product_faces,conjugated)
            first_value = path(den,base,first)
            last_value = path(den,base,last)
            check(last_value == ONE, "nonlinear_group_words")
            check(first_value == qm(product_faces,last_value),
                  "nonlinear_group_words", (den,base,r,mu))
            check(first_value == link(den,tuple(base[j]+r[j] for j in range(4)),mu),
                  "nonlinear_group_words")
    x = (1,1,1,1)
    p,q = link(den,x,0),link(den,x,1)
    noncommuting_seen |= qm(p,q) != qm(q,p)
check(noncommuting_seen, "nonlinear_group_words")

# One entire admitted 6^4 periodic rational fixture, every hard link and face.
den = 1000000
hard_chords = F(0)
face_chords = F(0)
hard_count = face_count = 0
for x in product(range(6), repeat=4):
    for mu in range(4):
        if (tuple(v%3 for v in x),mu) in ROWS:
            u = link(den,x,mu)
            check(unit(u), "complete_periodic_fixture")
            hard_chords += qc(u)
            hard_count += 1
    for a in range(4):
        for b in range(a+1,4):
            u = face(den,x,a,b)
            check(qc(u) < F(1,960**2), "complete_periodic_fixture")
            face_chords += qc(u)
            face_count += 1
check((hard_count,face_count) == (3840,7776), "complete_periodic_fixture")
check(hard_chords <= 192*face_chords, "complete_periodic_fixture")

# Exact field Q(sqrt(3)), needed to keep the original mixed-source constant.
class Q3:
    __slots__ = ("a","b")
    def __init__(self,a=0,b=0):
        if isinstance(a,Q3):
            self.a,self.b = a.a,a.b
        else:
            self.a,self.b = F(a),F(b)
    def __add__(self,o):
        o=Q3(o);return Q3(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Q3(-self.a,-self.b)
    def __sub__(self,o):return self+-Q3(o)
    def __rsub__(self,o):return Q3(o)+-self
    def __mul__(self,o):
        o=Q3(o)
        return Q3(self.a*o.a+3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=Q3(o);den=o.a*o.a-3*o.b*o.b
        return self*Q3(o.a/den,-o.b/den)
    def __eq__(self,o):
        o=Q3(o);return self.a==o.a and self.b==o.b
    def __bool__(self):return bool(self.a or self.b)
    def norm(self):return abs(self.a)+2*abs(self.b)
    def pair(self):return [str(self.a),str(self.b)]

def mt(a):return list(map(list,zip(*a)))
def mm(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Q3())
             for j in range(len(b[0]))] for i in range(len(a))]
def ma(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def ms(a,t):return [[x*t for x in row] for row in a]
def eye(n):return [[Q3(int(i==j)) for j in range(n)] for i in range(n)]
def inv(a):
    n=len(a)
    t=[list(row)+row2 for row,row2 in zip(a,eye(n))]
    for k in range(n):
        pivot=next(i for i in range(k,n) if t[i][k])
        t[k],t[pivot]=t[pivot],t[k]
        v=t[k][k];t[k]=[x/v for x in t[k]]
        for i in range(n):
            if i!=k:
                v=t[i][k]
                t[i]=[x-v*y for x,y in zip(t[i],t[k])]
    return [row[n:] for row in t]
def matrix_equal(a,b):
    return all(x==y for ar,br in zip(a,b) for x,y in zip(ar,br))

C=[[Q3() for _ in range(6)] for _ in range(6)]
for j in range(3):
    C[2*j][2*j+1]=Q3(1);C[2*j+1][2*j]=Q3(-1)
Cp=[row[:2] for row in C[:2]]
Q=[[Q3() for _ in range(6)] for _ in range(2)]
for site,weight in enumerate((F(1,3),F(2,3),F(2,3))):
    for spin in range(2):Q[spin][2*site+spin]=Q3(weight)
check(matrix_equal(mm(Q,mt(Q)),eye(2)),"complete_source_congruence")
check(matrix_equal(mm(C,mt(C)),eye(6)),"complete_source_congruence")
G=[]
B=[]
for masses in [(F(1,2),F(2,3),F(3,4)),
               (F(2,3),F(4,5),F(1,2)),
               (F(3,4),F(1,2),F(5,6)),
               (F(1),F(1),F(1))]:
    D=eye(6)
    for j in range(6):D[j][j]=Q3(masses[j//2])
    g=inv(ma(D,mm(mt(Q),Q)))
    check(matrix_equal(mm(ma(D,mm(mt(Q),Q)),g),eye(6)),
          "complete_source_congruence")
    G.append(g)
    retained=ms(mm(Cp,ma(eye(2),ms(mm(mm(Q,g),mt(Q)),-1))),3)
    mixed=ms(mm(g,mt(Q)),Q3(0,1))
    fine=mm(g,mt(C))
    b=[retained[i]+[-mixed[j][i] for j in range(6)] for i in range(2)]
    b += [mixed[i]+fine[i] for i in range(6)]
    check(matrix_equal(b,ms(mt(b),-1)),"complete_source_congruence")
    B.append(b)
R=[a+b for a,b in zip(ms(mm(C,mt(Q)),Q3(0,1)),eye(6))]
for i in range(1,len(G)):
    lhs=ma(B[i],ms(B[0],-1))
    rhs=mm(mm(mt(R),mm(ma(G[i],ms(G[0],-1)),mt(C))),R)
    check(matrix_equal(lhs,rhs),"complete_source_congruence")
# Exact reintegration at mass one, all fine and retained coordinates.
g=G[-1]
Dprime=ma(eye(2),ms(mm(mm(Q,g),mt(Q)),-1))
reintegration=ma(g,mm(mm(mm(mm(g,mt(Q)),inv(Dprime)),Q),g))
check(matrix_equal(reintegration,eye(6)),"complete_source_congruence")

# Complete exterior algebra over eight tags, including every nonzero grade.
def ea(a,b):
    out=dict(a)
    for k,v in b.items():
        out[k]=out.get(k,Q3())+v
        if not out[k]:del out[k]
    return out
def es(a,s):return {k:v*s for k,v in a.items() if v*s}
def em(a,b):
    out={}
    for k,x in a.items():
        for l,y in b.items():
            if k&l:continue
            parity=sum((l&((1<<j)-1)).bit_count() for j in range(8) if k>>j&1)%2
            value=x*y*(-1 if parity else 1)
            key=k|l;out[key]=out.get(key,Q3())+value
            if not out[key]:del out[key]
    return out
def ep(a):
    out={0:Q3(1)};term={0:Q3(1)}
    for j in range(1,9):
        term=es(em(term,a),F(1,j))
        if not term:break
        out=ea(out,term)
    return out
def el(a):
    u=ea(a,{0:Q3(-1)})
    check(0 not in u,"exterior_body")
    out={};term={0:Q3(1)}
    for j in range(1,9):
        term=em(term,u)
        if not term:break
        out=ea(out,es(term,F((-1)**(j+1),j)))
    return out
def en(a):return sum((v.norm() for v in a.values()),F(0))
def mean(values,weights):
    out={}
    for a,w in zip(values,weights):out=ea(out,es(a,w))
    return out

AA=[]
for b in B[:3]:
    a={((1<<i)|(1<<j)):b[i][j]/512**2
       for i in range(8) for j in range(i+1,8) if b[i][j]}
    check(en(a)<=F(1,8),"full_exterior_log")
    check(el(ep(a))==a,"full_exterior_log")
    AA.append(a)
weights=[F(1,2),F(1,3),F(1,6)]
avg=mean(AA,weights)
center=[ea(a,es(avg,-1)) for a in AA]
check(mean(center,weights)=={},"full_exterior_log")
variance=sum((w*en(a)**2 for a,w in zip(center,weights)),F(0))
expcenter=mean([ep(a) for a in center],weights)
remainder=ea(expcenter,{0:Q3(-1)})
check(en(remainder)<=F(6,11)*variance,"full_exterior_log")
check(en(el(expcenter))<=F(48,85)*variance,"full_exterior_log")
fulllog=el(mean([ep(a) for a in AA],weights))
check(ea(fulllog,es(avg,-1))==el(expcenter),"full_exterior_log")
check(any(k.bit_count()==6 and v for k,v in fulllog.items()),
      "full_exterior_log","nonzero degree six retained")
change=sum((w*en(ea(a,es(AA[0],-1))) for a,w in zip(AA,weights)),F(0))
check(en(ea(fulllog,es(AA[0],-1)))<=F(4,3)*change,"full_exterior_log")

# Exact mass-one frame quartic; averages use precisely the Haar first two moments.
rotations=[]
for perm in permutations(range(3)):
    inversions=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
    for signs in product((-1,1),repeat=3):
        if ((-1)**inversions)*signs[0]*signs[1]*signs[2]!=1:continue
        r=[[0]*3 for _ in range(3)]
        for i in range(3):r[i][perm[i]]=signs[i]
        rotations.append(r)
check(len(rotations)==24,"exact_frame_contact")
check(sum(F(r[0][0],24) for r in rotations)==0,"exact_frame_contact")
check(sum(F(r[0][0]**2,24) for r in rotations)==F(1,3),"exact_frame_contact")
frame=[]
for r in rotations:
    z=r[0][0]
    frame.append({3:Q3(F(161,162)),12:Q3(F(161,162)),
                  9:Q3(F(-z,162)),6:Q3(F(z,162))})
frame=[{k:v for k,v in a.items() if v} for a in frame]
frame_log=el(mean([ep(a) for a in frame],[F(1,24)]*24))
check(frame_log[15]==Q3(F(-1,78732)),"exact_frame_contact")
frame_mean=mean(frame,[F(1,24)]*24)
check(el(ep(frame_mean)).get(15,Q3())==Q3(0),"exact_frame_contact")
check(frame_log != el(ep(frame_mean)),"exact_frame_contact")

proof=HERE/"overlap_flat_fiber_finite_beta_20261212.md"
receipt={
    "input_main":"29b199985cee866680ef5704fddb8b120760a2b7",
    "status":"passed",
    "exact_assertions":sum(COUNTS.values()),
    "assertions_by_phase":dict(COUNTS),
    "source_blobs":SOURCES,
    "signed_incidence_table":table,
    "nonlinear_periodic_fixture":{"fine_periods":[6,6,6,6],
        "hard_links":hard_count,"plaquettes":face_count,
        "all_plaquette_chords_below":"1/960"},
    "proof_sha256":hashlib.sha256(proof.read_bytes()).hexdigest(),
    "checker_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope":"Finite exact controls only. No physical Haar integration, nonlinear gap, critical source estimate, or score change."
}
(HERE/"overlap_flat_fiber_finite_beta_20261212_receipt.json").write_text(
    json.dumps(receipt,indent=2)+"\n")
print(json.dumps({"status":"PASS","exact_assertions":sum(COUNTS.values()),
                  "assertions_by_phase":dict(COUNTS)},indent=2))

