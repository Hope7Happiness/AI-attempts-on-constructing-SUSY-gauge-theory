# Independent review of issue #305 pair 10: high overlap row trace

Reviewed commit: 301da460d156d94c65baea569ca243dfa3d4b7e7
Reviewed tree: 5dd7fe277f96ae0beadde522d60c7dec3e6075d9
Parent: ad534c24702635ef02c30a0d9a925d87614678ca
Parent tree: 9f4b018136b8cf6567064cd208cb6c7b100f1fc3
Input main: 96d601d6f07390f0d1c848af32c4023ecf9e216e
Input-main tree: ee2e83ccb2cb7daef58253aab5e55b4b92505dce

## Verdict

Accepted conditionally. The submitted checker passes 24220 exact checks. The independent exact diagnostic below passes 187999 exact checks. The pure-event transport averaging, tent normalization, site-row scaling, trace-product estimate, two-ended resolvent algebra, and high-projection trace factors are consistent.

The proof is conditional on the pinned sparse-carry, two-ended-decay, geometric-transport, and two-sided-low-mode-count suppliers. All direct supplier paths are present in the reviewed tree. The note does not independently prove those pure-event supplier estimates or the physical overlap normalization.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint transport and Wilson pure-gauge supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_high_row_trace_dec13.md | 01acb663e0ebae9e9586416a7209c520889d170a | 5029aee4d32c9dfa37639578658eb0fcf571fa8d342997bf750e38722fb10565 |
| check_overlap_high_row_trace_dec13.py | 1c252a158cd0c31992e8e86f96fa20223ea28445 | 196dad0596eb2941c7cd9d2eed7dcf59b08db1f71cd6241b7773b8e5814e0303 |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| direct supplier | SHA-1 | SHA-256 |
|---|---|---|
| overlap_sparse_carry_dec13.md | 3294ac35bc172805bd4b5e6725e3c7c528970d4a | 23405ba8386a010b3602b711ae653c3e6afac6c265f85b5adc0f743fa1e35012 |
| overlap_two_ended_decay_dec13.md | 6a866324a375f8ae6569917aa83042b810381fd7 | bd618406ebfba5cc6c0d19af563ea4794bbfcd07b396eaf98d3a4a4fb3e4be40 |
| wilson_geometric_transport_dec13.md | fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497 | 6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8 |
| two_sided_low_mode_count.md | d99972aa42c991a3c4990bc64b7ed5df99848bba | f982e1cfdb4a1f41908a8259c8fd010016ef997acee9e0c4724192a49ddc96fc |

## Pure event and averaged transport

Set

$$
s=\beta^{-221/220},\qquad q=\frac{\log\beta}{\sqrt\beta},\qquad
\rho=b^{-1}+\beta^{-441/1100}.
$$

The sparse-carry event and the geometric-transport event intersect with failure probability at most \(e^{-BVs}+e^{-(B+1)Vq^2}\), and \(q^2\ge s\) for sufficiently large \(\beta\). The normalized site-row matrix \(v=(b^2/\sqrt{12})Q_b^T\) has Hilbert--Schmidt norm one at each site. The row derivative estimates imply

$$
\|P(\cdot,y)v(y)-v(\cdot)\|_{1,V}
\le C_B\operatorname{dist}(x,y)\rho.
$$

For \(r=1+\operatorname{dist}(x,y)\le1/q\), the averaged paths satisfy

$$
\|Q_y(x)-P(x,y)\|_{2,V}\le C_B\frac r{\sqrt\beta},
\qquad
\|P(x,x')Q_y(x')-Q_y(x)\|_{2,V}\le C_Bq.
$$

With the normalized tent of width \(L=\lceil1/m\rceil\), \(m>\rho\), the convolution field \(w\) obeys

$$
\|\nabla_\mu w\|_{1,V}\le C_B(\rho+q),\qquad
\|\nabla_\mu w\|_{2,V}\le C_B\left(\sqrt{\frac{\rho}{L}}+q\right).
$$

Since \(L\le2/\rho\) and \(q\le\rho\), its squared second-gradient cost is \(C_B\rho/L\). The proof handles the \(m\le\rho\) endpoint by contraction.

## Site matrices, trace product, and resolvent

Let \(Y=Q_b^T\), \(Z=(\sqrt{12}/b^2)w\). The normalized site rows give

$$
\frac{\|Y-Z\|_{\mathrm{HS}}^2}{2R}\le C_BL\rho,\qquad
\frac{\|\nabla_\mu Z\|_{\mathrm{HS}}^2}{2R}\le C_B\frac{\rho}{L},
\qquad
\frac{\|Z^\dagger\nabla_\mu Z\|_{\mathrm{tr}}}{2R}\le C_B\rho.
$$

The two-sided polar comparison controls the Hermitian overlap factors and gives

$$
\|Z^\dagger DZ\|_{\mathrm{tr}}\le C_BR\rho.
$$

For \(a=(1-m)/m\), \(J=mD_m^{-1}-1\), the circle identity gives

$$
J=-aD+a^2D(1+aD)^{-1}D,
\qquad
\|J\|_{\mathrm{op}},\ \|(1+aD)^{-1}\|_{\mathrm{op}}\le1.
$$

Therefore

$$
\|Z^\dagger JZ\|_{\mathrm{tr}}\le C_BR\rho/m,
$$

and insertion of \(Y=Z+(Y-Z)\), followed by Hilbert--Schmidt product bounds, gives the first estimate of (1). The direct contraction bound covers \(m\le\rho\).

## High projection and endpoint factors

At squared singular value \(v\), the Hermitian part of \(-J\) is

$$
\frac{(1-m)v}{m^2+(1-m^2)v}.
$$

At \(m=h/2\), \(v>h^2\) gives a fixed positive lower bound, and the inverse trace estimate controls the high spectral count. The high inverse has operator norm at most \(1/h\), so its trace and Hilbert--Schmidt costs are

$$
\|K_{\rm hi}\|_{\mathrm{tr}}
\le\frac{C_BR}{h}\min(1,\rho/h),
\qquad
\|K_{\rm hi}\|_{\mathrm{HS}}^2
\le\frac{C_BR}{h^2}\min(1,\rho/h).
$$

The same unnormalized estimate applies to row subsets, so no hidden rank factor is introduced.

## Derivation-gap audit

Thirteen displayed equation groups and all numbered claims in §§1--4 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §§1--2, pure-event transport and polar comparison | conditional on the pinned suppliers |
| G2[G-SCOPE] | scope boundary | §4, physical overlap normalization | explicitly not claimed |

G1 is a dependency boundary, not a local algebraic failure. The row normalization, trace product, resolvent identity, high spectral factor, and subset extension are locally derived and independently checked.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 301da460d156d94c65baea569ca243dfa3d4b7e7
git show --no-patch --format='%H%n%T%n%P' 96d601d6f07390f0d1c848af32c4023ecf9e216e
git diff --check ad534c24702635ef02c30a0d9a925d87614678ca 301da460d156d94c65baea569ca243dfa3d4b7e7
git show 301da460d156d94c65baea569ca243dfa3d4b7e7:n1/research/overlap_adjoint_20261205/check_overlap_high_row_trace_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap high row trace: 24220 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q
from itertools import product

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(a,x): return (a*x[0],a*x[1])
def bar(x): return (x[0],-x[1])
def sq(x): return x[0]*x[0]+x[1]*x[1]

for L in range(1,220):
    tent=lambda j: Q(max(0,L-abs(j)),L*L)
    total=sum(tent(j) for j in range(-L,L+1))
    variation=sum(abs(tent(j+1)-tent(j)) for j in range(-L-1,L+1))
    ck(total==1); ck(variation==Q(2,L))
    ck(sum(abs(j)*tent(j) for j in range(-L,L+1))
       ==Q(L*L-1,3*L))

for i in range(16):
    n=32*3**i
    for j in range(i+1):
        b=3**j; V=n**4; r=12*(n//b)**4
        ck(V*Q(12,b**4)==r)
        ck(Q(r*b**4,12*V)==1)

for k,tden in product(range(-70,71),range(1,45)):
    t=Q(k,tden)
    z=(Q(0),Q(0)) if k==70 else (Q(1,1+t*t),t/(1+t*t))
    v=sq(z)
    for m in (Q(1,32),Q(3,32),Q(7,32)):
        a=(1-m)/m
        b=add((Q(1),Q(0)),sc(a,z))
        rinv=sc(1/sq(b),bar(b))
        J=add(rinv,(-Q(1),Q(0)))
        ck(v==z[0] and sq(b)>=1)
        ck(J==sc(-a,mul(z,rinv)))
        ck(J==add(sc(-a,z),sc(a*a,mul(mul(z,rinv),z))))
        ck(sq(rinv)<=1 and sq(J)<=1)
        ck(-J[0]==(1-m)*v/(m*m+(1-m*m)*v))
        if 2*m<=1 and v>(2*m)**2:
            ck(-J[0]>=Q(2,5))
            ck(0<=1/v-1<=1/(2*m)**2)
        L=-(-m.denominator//m.numerator)
        ck(1<=m*L<=2)
        ck(m*(a+a*a/L)<=2)
        ck(m*(a+L)<=3)

for i,j in product(range(1,65),range(1,65)):
    m,rho=Q(i,64),Q(j,64)
    if rho>=m: continue
    L=-(-m.denominator//m.numerator)
    ck(L*rho<=2)
    ck(rho*rho<=2*rho/L)
    ck(L*rho+rho/(L*m*m)<=3*rho/m)
    ck(L*L*rho*rho<=2*L*rho)

print('independent high-row diagnostics:',checks,'exact checks passed')
```

Independent diagnostic stdout:

```text
independent high-row diagnostics: 187999 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
