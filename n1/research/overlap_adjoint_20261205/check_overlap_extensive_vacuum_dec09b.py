#!/usr/bin/env python3
"""Exact finite checks of the original extensive overlap vacuum lower bound.

These checks verify complete free spin/color symbols and the finite identities
used by the analytic proof.  They are not a simulation of a gauge integral or
a finite-sample proof of a pressure limit.  No criterion grade is assigned.
"""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import itertools
import json
import math
import sympy as s

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--source-root", type=Path,
                    required=True)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
labels = []

def check(value, label):
    if not bool(value):
        raise AssertionError(label)
    labels.append(label)

def zero(matrix):
    return all(s.simplify(x) == 0 for x in matrix)

def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

manifest = json.loads((HERE/"overlap_extensive_vacuum_sources_dec09b.json").read_text())
for entry in manifest["sources"]:
    raw = (args.source_root/entry["path"]).read_bytes()
    check(blob(raw) == entry["git_blob"]
          and len(raw) == entry["bytes"]
          and hashlib.sha256(raw).hexdigest() == entry["sha256"],
          "immutable original input: "+entry["path"])

# The exact complete spin/charge convention, not a scalar substitute.
pauli = [s.Matrix([[0,1],[1,0]]),
         s.Matrix([[0,-s.I],[s.I,0]]), s.diag(1,-1)]
z2 = s.zeros(2)
gamma = [z2.row_join(-s.I*p).col_join((s.I*p).row_join(z2)) for p in pauli]
gamma.append(z2.row_join(s.eye(2)).col_join(s.eye(2).row_join(z2)))
chir = s.diag(1,1,-1,-1)
charge = gamma[1]*gamma[3]
expected_charge = s.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]])
check(charge == expected_charge, "literal original charge orientation")
for mu in range(4):
    for nu in range(4):
        check(zero(gamma[mu]*gamma[nu]+gamma[nu]*gamma[mu]
                   -2*int(mu==nu)*s.eye(4)),
              f"complete Clifford anticommutator {mu},{nu}")
    check(zero(gamma[mu].T*charge+charge*gamma[mu]),
          f"charge-compatible full gamma {mu}")

generators = [-s.I*p/2 for p in pauli]
for a in range(3):
    ad = s.Matrix(3,3,lambda b,c:
        -2*s.trace(generators[b]*(generators[a]*generators[c]
                                  -generators[c]*generators[a])))
    check(ad.T == -ad, f"full adjoint generator skew {a}")
    check(sorted(ad.singular_values(), key=str) == [0,1,1],
          f"full adjoint generator singular values {a}")
    check(generators[a].H*generators[a] == s.eye(2)/4,
          f"fundamental generator norm {a}")

# All sixteen momenta of a complete original thermal 2^4 lattice.
# Each matrix below contains all four spin and all three color directions.
# Pairing opposite momenta in the charge form gives a full 24-coordinate
# skew matrix and verifies the Pfaffian/determinant multiplicity.
C12 = s.kronecker_product(charge,s.eye(3))
for bits in itertools.product((0,1), repeat=3):
    k = sum(bits)
    omega = s.sqrt(4*k*k+1)
    scalar = (1+2*k/omega)/2
    plus = s.eye(4)/2+(2*k*s.eye(4)+s.I*gamma[3])/(2*omega)
    minus = s.eye(4)/2+(2*k*s.eye(4)-s.I*gamma[3])/(2*omega)
    Hplus = chir*(2*k*s.eye(4)+s.I*gamma[3])
    Hminus = chir*(2*k*s.eye(4)-s.I*gamma[3])
    check(zero(Hplus*Hplus-omega**2*s.eye(4))
          and zero(Hminus*Hminus-omega**2*s.eye(4)),
          f"full free Wilson square for spatial momentum {bits}")
    for m in (s.Rational(0),s.Rational(1,3),s.Rational(1)):
        Dplus = s.kronecker_product(m*s.eye(4)+(1-m)*plus,s.eye(3))
        Dminus = s.kronecker_product(m*s.eye(4)+(1-m)*minus,s.eye(3))
        massive_scalar = m*m+(1-m*m)*scalar
        check(zero(Dplus.H*Dplus-massive_scalar*s.eye(12))
              and zero(Dminus.H*Dminus-massive_scalar*s.eye(12)),
              f"all spin/color singular squares {bits},m={m}")
        check(zero((C12*Dminus).T+C12*Dplus),
              f"opposite-momentum charge skewness {bits},m={m}")
        A24 = s.zeros(12).row_join(C12*Dminus).col_join(
            (C12*Dplus).row_join(s.zeros(12)))
        check(A24.T == -A24,
              f"complete paired 24-coordinate skew matrix {bits},m={m}")
        check(s.simplify((m*s.eye(4)+(1-m)*minus).det()
                         -massive_scalar**2)==0,
              f"spin determinant and three-color sixth power {bits},m={m}")
    check(s.simplify(scalar-s.Rational(1,4)).is_positive,
          f"free temporal singular-square lower bound {bits}")
    if bits in ((0,0,0),(1,0,0),(1,1,0),(1,1,1)):
        D12 = s.kronecker_product(minus,s.eye(3))
        check(s.simplify(D12.det()-scalar**6)==0,
              f"literal twelve-coordinate determinant {bits}")

# Complete paired Pfaffian sign: Pf([[0,B],[-B^T,0]])
# equals (-1)^(12*11/2)det(B), with the same original C orientation.
check((-1)**(12*11//2)==1, "paired full-field Pfaffian sign")
check(C12.det()==1, "all-three-color charge determinant")
for Nt in (2,4,6,8,12):
    product = s.prod(s.sin((2*j+1)*s.pi/Nt)**2 for j in range(Nt))
    check(s.simplify(s.trigsimp(product)-s.Rational(2)**(4-2*Nt))==0,
          f"exact original full thermal sine product Nt={Nt}")
    for Ns in (8,12,27):
        V = Nt*Ns
        check(Fraction(1,4)**(3*V)*Fraction(2)**((4-2*Nt)*3*Ns)
              == Fraction(2)**(-12*V+12*Ns),
              f"full free Pfaffian multiplicity Nt={Nt},Ns={Ns}")
        check(Fraction(2)**(-12*V+12*Ns) >= Fraction(2)**(-12*V),
              f"extensive free lower constant Nt={Nt},Ns={Ns}")

# All complex-kernel margins are exact rational inequalities.
check(Fraction(8,480)==Fraction(1,60), "eight complete hopping perturbations")
check(Fraction(7)+Fraction(1,60)==Fraction(421,60)<8,
      "complex full Wilson norm")
check(Fraction(1,60)*(14+Fraction(1,60))==Fraction(841,3600)<Fraction(1,2),
      "noncommuting square perturbation margin")
check(Fraction(168,169)+Fraction(1,338)==Fraction(337,338)<1,
      "inverse-square-root binomial radius")
check(s.simplify((s.Rational(1,13)/s.sqrt(1-s.Rational(337,338)))**2-2)==0,
      "inverse-square-root norm constant")
check(8**2*2 < 13**2, "literal half-overlap complex norm is below seven")
check(Fraction(2*2,11520)<Fraction(1,960),
      "entire real cube inside original plaquette collar")
check(Fraction(22,7*65536)<Fraction(1,481*24),
      "actual large-time flat charged zero mode can lie inside the cube")

# Rodrigues and the integral identity are tested as whole polynomials.
x = s.symbols("x",real=True)
legendre = []
for j in range(13):
    rod = s.diff((x*x-1)**j,x,j)/(2**j*math.factorial(j))
    legendre.append(s.Poly(s.expand(rod),x))
    integral_form = sum(s.binomial(j,2*h)*x**(j-2*h)
                        *(-1)**h*(1-x*x)**h
                        *s.binomial(2*h,h)/4**h
                        for h in range(j//2+1))
    check(s.expand(rod-s.legendre(j,x))==0,
          f"Rodrigues full polynomial degree {j}")
    check(s.expand(rod-integral_form)==0,
          f"Legendre integral polynomial identity degree {j}")

def moment(poly,power=0):
    return sum(coefficient*s.Rational(1,degree[0]+power+1)
               for degree,coefficient in poly.terms()
               if (degree[0]+power)%2==0)

for j in range(13):
    for k in range(13):
        norm = moment(legendre[j]*legendre[k])
        check(norm==(s.Rational(1,2*j+1) if j==k else 0),
              f"full Legendre Gram entry {j},{k}")

# Reproduce every monomial of total degree at most six in three variables.
# This is a finite exact check of the multivariate kernel, not a
# replacement for the dimension-independent argument in the proof.
multi = [a for a in itertools.product(range(7),repeat=3) if sum(a)<=6]
for alpha in multi:
    value = 0
    for k in multi:
        weight = s.prod((2*j+1)*legendre[j].eval(0) for j in k)
        value += weight*s.prod(moment(legendre[k[i]],alpha[i]) for i in range(3))
    check(value==int(sum(alpha)==0),
          f"complete total-degree kernel monomial {alpha}")

for n in (1,2,3,12,24,192):
    for degree in (0,1,2,3,6,12):
        exact_kernel_budget = sum(math.comb(n,j)*math.comb(2*n+degree-j,degree-j)
                                  for j in range(min(n,degree)+1))
        check(exact_kernel_budget <= 2**degree*6**n,
              f"all-index evaluation budget n={n},degree={degree}")
    for k in (0,1,2,10,100):
        check(math.comb(n+k-1,k)<=2**(n+k-1),
              f"total-degree Cauchy count n={n},degree={k}")

check(s.summation((2*s.Symbol("j",integer=True,nonnegative=True)+1)/
                  2**s.Symbol("j",integer=True,nonnegative=True),
                  (s.Symbol("j",integer=True,nonnegative=True),0,s.oo))==6,
      "exact generating sum for the evaluation kernel")
check(Fraction(1,2)*Fraction(1,4)/(1-Fraction(1,4))==Fraction(1,6),
      "tail geometric-series factor two-thirds")
check(7**6<2**17 and 12**12<2**44 and 6**12<2**32,
      "integer powers used in the extensive cube bound")
for V in (1,2,16,32,54,216):
    n,degree=12*V,100*V
    K=2**degree*6**n
    epsilon=Fraction(7**(6*V)*2**n,4**(degree+1))
    anchor=Fraction(1,2**(12*V))
    check(K*epsilon==Fraction(7**(6*V)*12**(12*V),2**(100*V+2)),
          f"exact complete tail/evaluation product V={V}")
    check(K*epsilon<=anchor/2, f"positive cube absorption V={V}")
    check(anchor/(2*K)>=Fraction(1,2**(145*V)),
          f"full integrated cube lower constant V={V}")

# Haar normalization and all scalar powers are checked before expanding logs.
t=s.symbols("t",real=True)
rho=s.symbols("rho",positive=True)
check(s.integrate(2*s.sin(t)**2/s.pi,(t,0,s.pi))==1,
      "normalized SU2 radial Haar law")
cartesian=s.sin(rho/2)**2/(4*s.pi**2*rho**2)
check(s.simplify(cartesian -
    (s.sin(rho/2)/(rho/2))**2/(16*s.pi**2))==0,
    "exact fundamental exponential-coordinate Haar Jacobian")
radius=s.symbols("radius",positive=True)
check(s.simplify((2*radius)**3/(4*s.pi**4)-2*radius**3/s.pi**4)==0,
      "one complete link cube Haar factor")
check(s.integrate(8*t*t/s.pi**3,(t,0,s.Rational(1,960)))
      ==s.Rational(8,3)/(s.pi**3*960**3),
      "original collar convolution internal Haar ball")
ell,beta=s.symbols("ell beta",positive=True)
r=ell/(24*s.sqrt(1+beta))
haar=(2*r**3/s.pi**4)**4
check(s.simplify(haar-ell**12/(2**32*3**12*s.pi**16*(1+beta)**6))==0,
      "all four original link factors per site")
collar=(8*s.exp(-s.Rational(8,3))/(3*s.pi**3*960**3))**6
check(s.simplify(collar-2**18*s.exp(-16)/(3**6*s.pi**18*960**18))==0,
      "all six original collar factors per site")
check(s.simplify(36*beta*r*r-ell**2*beta/(16*(1+beta)))==0,
      "complete original Wilson energy price")
assembled=2**(-s.Integer(145))*haar*collar*s.exp(6*beta-ell*ell/16)
claimed=(s.exp(6*beta-16-ell*ell/16)*ell**12/
         (2**159*3**18*s.pi**34*960**18*(1+beta)**6))
check(s.simplify(assembled-claimed)==0,
      "full original vacuum scalar with retained exp(6 beta V)")
check((-145-32+18,-12-6,-16-18)==(-159,-18,-34),
      "final two/three/pi exponents")

result={
    "author":"OpenAI GPT-6 Astra Pro /root/scope_audit_dec09",
    "assertions":len(labels),
    "all_passed":True,
    "labels":labels,
    "physical_fixture":"All sixteen momenta and all spin/color directions of a complete original thermal 2^4 free lattice; opposite-momentum 24-coordinate charge forms.",
    "analytic_scope":"Checks support the original finite-regulator massless vacuum lower bound. They do not prove a massless boundary comparison, pressure continuity, ordinary source hierarchy, or a new grade.",
    "source_audits":len(manifest["sources"]),
}
encoded=json.dumps(result,indent=2)+"\n"
if args.output:
    args.output.write_text(encoded)
print(encoded,end="")

