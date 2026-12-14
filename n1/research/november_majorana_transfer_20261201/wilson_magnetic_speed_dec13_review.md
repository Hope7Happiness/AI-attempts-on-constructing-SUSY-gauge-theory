# Independent review of issue #270: Wilson magnetic speed

Reviewed commit: ceb5b247fc857c01f2f3edc3137481602a8cf5cd
Reviewed tree: 3724b72c80c6c21be1ab08a439262e3c10d1b616
Parent: 809bbc5cbbbc1af93c608ebed1fb1e113a9a029f
Parent tree: 5faad42e4759c792a637173a5cce3268e318317e
Input main: f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
Input-main tree: 5d066e7dceb3146381c68422f3ec23013ee2b049

## Verdict

Accepted conditionally. The submitted checker passes 3556 exact checks. The independent diagnostic below passes 1259 exact checks for the angular constants, clover/curl symbol, mass-denominator range, pseudodifferential-series convergence, and maximizer sign. The balanced-column constants and the \(uV_s\)-maximizer bookkeeping are algebraically consistent.

The asymptotic claims still depend on two nontrivial supplier steps: quantitative concentration of \(H_K/V_s\) on the balanced measured columns, and a uniform summation of the pseudodifferential commutator after all iterated commutators and the \(g^{-1}\) factor. These are not established by the finite checker. The paper itself also does not claim the physical Ward numerator or full interacting transfer.

Prior-role disclosure: the magnetic-generator supplier was separately reviewed by another internal agent. I use its pinned result only as a dependency and do not count that review as independent evidence here. I have also reviewed adjacent overlap contact work in this workspace; that work is not evidence for this Wilson report.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_magnetic_speed_dec13.md | 9852fca9c60d62d4f34d0434139a4347bc4702d7 | e8a37d7148382c56a028a3c4351c9e258335c097c6ce2c8b85573e3e12eab5e7 |
| check_wilson_magnetic_speed_dec13.py | fe05db3d388b41c9092c1252dd50a646157d55a2 | 87a07949a6018350a11c2cda57e78eee8c3342dc200c7847e0bede5ce202dbb0 |

| direct dependency | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_magnetic_generator_dec13.md | 7f7f715d36921086cab865a35b4e9a3a9ba06564 | 16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0 |
| wilson_magnetic_increments_dec13.md | 14c7ed6b8ddf66afadb2d476a6e7b4217265e180 | 883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5 |
| wilson_charged_slice_dec13.md | e65b5da4bf61f47c6f7d603de25c3ee90eea92cd | 4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c |
| wilson_kinetic_cut_dec13.md | 6f98eefc66519ada12048b3d934343d7c0b5b9ad | 8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9 |
| wilson_fractional_decay_dec13.md | b12525e151e760ae543009a5db7e5d9aacee4606 | bc15a0b9733102ac7138a0aab5ddada0679e00bca0a041a9236f9cae44b62996 |

## Constants and contractions

For

$$
a_i(k)=2-2\cos k_i,\qquad
h(k)=\sqrt{a(k)(a(k)+4)},
$$

the exact Laurent moments are

$$
\int \cos^2(k_i/2)\,dk=1/2,\quad
\int a_i\cos^2(k_i/2)\,dk=1/2,\quad
\int a_i^2\cos^2(k_i/2)\,dk=1.
$$

They give the stated \(9/32\) lower constant, \(21\) upper constant, and the \(3/4\) and \(3/2\) contraction factors. For the allowed mass cap \(|m|\le1/2592\), the denominator \(1+m+a(p-k)/2\) lies strictly between \(1/2\) and \(8\) on the tested \(a\in\{0,\ldots,12\}\).

The independent phase tests verify the longitudinal cancellation, clover symbol

$$
h(k)(a_i(k)+a_j(k))
\cos^2(k_i/2)\cos^2(k_j/2),
$$

the transverse curl Gram matrix, its rank-two identity, and the projection relation. The canonical Fock-square check in the submitted checker also passes.

## Balanced concentration and support

The proposed reduction

$$
\|(H_K/V_s-\tau)X\|_2=o(1)\|X\|_2
$$

has the right formal centering: \(H_C=-2\sum d_{e,j}^2\) has the stated one-link eigenvalues, and the Fourier trace gives \(\tau=\frac34\int_k h(k)\). However, the paragraph passing from local moments and two-patch contraction to a uniform variance estimate does not display a quantitative covariance sum for the balanced potential columns, arbitrary plane profiles, bounded shifts, and the mass frame. This is a theorem boundary, not a checked finite identity.

The pseudodifferential commutator uses the convergent ratio \(3/(4+m)<1\), and the finite walk support argument is plausible. A complete proof still has to sum the polynomial walk factors after \(p\) commutators, retain the \(g^{-1}\) scaling, and pass the truncation uniformly through the column moment bounds. The finite checker cannot certify this infinite-range step.

## Maximizer quantifier

For \(\tau>0\), the limiting shape \(u e^{-\tau u}\) has derivative \(e^{-\tau u}(1-\tau u)\), hence a strict unique maximum at \(u=1/\tau\). The lower bound \(S_m(f)\ge9/32\) prevents the coefficient from vanishing. Therefore the stated conclusion for choices whose unscaled norm is within \(o(1/V_s)\) of the supremum follows from the claimed uniform scaled convergence, provided that convergence is supplied by the two asymptotic steps above.

The physical profile has squared profile norm \(3\), whereas the normalized theorem assumes squared norm \(1\). The paper explicitly keeps the factor \(3\) in \(S_m(f)\); this is consistent by homogeneity.

## Derivation-gap audit

| gap id | type | location | claim | missing step | severity |
|---|---|---|---|---|---|
| G1[G-THM] | concentration theorem | §2, (4) | \(H_K/V_s\) converges to \(\tau\) on every balanced measured column | give a quantitative centered two-point covariance bound and sum it uniformly over displacements, mass frames, shifts, and profiles | P1 |
| G2[G-THM] | pseudodifferential commutator | §3, (5) and §4 | the infinite mass-frame series remains uniformly controlled after iterated commutators and \(g^{-1}\) | write the tail sum with its polynomial-in-\(n\) factors and prove the uniform moment-majorant before removing the walk cutoff | P1 |
| G3[G-SCOPE] | physical transfer | final paragraph | the result controls the physical Ward numerator or interacting transfer | those quantities are explicitly outside the paper’s claim | P2 |

No P0 algebraic inconsistency was found in the checked constants, charge-free Fourier symbol, contraction factors, or maximizer argument.

## Reproduction

    git --git-dir=work/susy.git show --no-patch --format='%H%n%T%n%P' ceb5b247fc857c01f2f3edc3137481602a8cf5cd
    git --git-dir=work/susy.git diff --check 809bbc5cbbbc1af93c608ebed1fb1e113a9a029f ceb5b247fc857c01f2f3edc3137481602a8cf5cd
    git --git-dir=work/susy.git show ceb5b247fc857c01f2f3edc3137481602a8cf5cd:n1/research/november_majorana_transfer_20261201/check_wilson_magnetic_speed_dec13.py | python3 -I -B -

Submitted checker stdout:

    Wilson magnetic speed: 3556 exact checks passed

Independent diagnostic source:

```python
from fractions import Fraction as F
from itertools import product, combinations
from sympy import Matrix, Rational, I, zeros, eye
from collections import Counter

counts=Counter()
def ck(label,ok):
    if not ok: raise AssertionError((label,counts[label]))
    counts[label]+=1

A={-1:-1,0:2,1:-1}; C={-1:F(1,4),0:F(1,2),1:F(1,4)}
def mul(x,y):
    o=Counter()
    for i,a in x.items():
        for j,b in y.items(): o[i+j]+=a*b
    return o
m0=C[0]; m1=mul(C,A)[0]; m2=mul(mul(C,A),A)[0]
ck('Laurent',[m0,m1,m2]==[F(1,2),F(1,2),F(1)])
ck('lower',F(3,2)*(2*m0*m2+2*m1*m1)/8==F(9,32))
ck('upper',F(3,2)*2*m1*m0*14*2==21)
ck('factor',F(12,16)==F(3,4) and F(24,16)==F(3,2))
for mass in (F(-1,2592),F(0),F(1,2592)):
    for aa in range(13):
        den=1+mass+F(aa,2)
        ck('denominator range',F(1,2)<den<8)

for phases in product((1,-1,I,-I,Rational(3,5)+I*Rational(4,5)),repeat=3):
    vec=Matrix([p-1 for p in phases])
    adjoint=lambda M:M.H.expand()
    zz=(adjoint(vec)*vec)[0].expand()
    rows=[]
    for ii,jj in combinations(range(3),2):
        row=zeros(1,3); row[0,ii],row[0,jj]=-vec[jj],vec[ii]
        rows.append(row)
        avg=((1+phases[ii])*(1+phases[jj])*row/4).expand()
        ck('longitudinal',(avg*vec).expand()==zeros(1,1))
        ck('clover',(avg*adjoint(avg))[0].expand()==(
            (abs(vec[ii])**2+abs(vec[jj])**2)*
            (1-abs(vec[ii])**2/4)*(1-abs(vec[jj])**2/4)).expand())
    curl=Matrix.vstack(*rows)
    gram=(adjoint(curl)*curl).expand()
    ck('transverse',gram==(zz*eye(3)-vec*adjoint(vec)).expand())
    ck('energy',gram.trace()==2*zz and
       (gram*gram).expand()==(zz*gram).expand())
    ck('projection',(curl*gram-zz*curl).expand()==zeros(3))

for mass in (F(-1,2592),F(0),F(1,2592)):
    rho=F(3,1)/(4+mass)
    ck('series ratio',0<rho<1)
    for nn in range(20): ck('binomial tail term',rho**nn>=0)

for tau in (F(1,2),F(3,4),F(1),F(5,3)):
    for uu in (F(0),F(1,4),F(1,2),F(3,4),F(1),F(2),F(4)):
        ck('maximizer derivative',
           (1-tau*uu==0) or ((1-tau*uu>0)==(uu<1/tau)))

print(dict(counts))
print('independent Wilson magnetic speed diagnostics:',
      sum(counts.values()),'exact checks passed')
print('maximizer check: unique stationary point u=1/tau for each tested positive tau')
```

Independent diagnostic stdout:

    {'Laurent': 1, 'lower': 1, 'upper': 1, 'factor': 1, 'denominator range': 39, 'longitudinal': 375, 'clover': 375, 'transverse': 125, 'energy': 125, 'projection': 125, 'series ratio': 3, 'binomial tail term': 60, 'maximizer derivative': 28}
    independent Wilson magnetic speed diagnostics: 1259 exact checks passed
    maximizer check: unique stationary point u=1/tau for each tested positive tau

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
