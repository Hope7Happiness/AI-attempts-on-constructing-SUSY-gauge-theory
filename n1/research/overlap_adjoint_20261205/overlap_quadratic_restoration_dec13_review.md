# Independent review of issue #305 pair 2: quadratic high restoration

Reviewed commit: 3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4
Reviewed tree: f96fe740195c08132628ba031840a94502fb7e6e
Parent: 4184fc8d8dab3e51dde1201efa76e87450bbc7fc
Parent tree: 9299ba914d3fb237608a70804f1255421af9009f
Input main: 96d601d6f07390f0d1c848af32c4023ecf9e216e
Input-main tree: ee2e83ccb2cb7daef58253aab5e55b4b92505dce

## Verdict

Accepted conditionally. The submitted checker passes 19486 exact checks. The independent exact diagnostic below passes 32421 exact checks. The two determinant comparisons, kernel compression, all contact degrees including zero modes, and the \(R x_b^2\) growth law are consistent.

The result is conditional on the pinned saturated-rows, ordinary-degrees, exterior-marks, massless-visibility, and contact-norm suppliers. The saturated-rows supplier is absent from the declared input-main tree and enters through parent 4184fc8d...; the other four supplier paths are present in input main. The proof explicitly leaves the dilated low scalar \(L_h(\sqrt{1+\delta})\) to a separate estimate, so it does not claim an unconditional \(T\to1\) result. It also does not prove a norm estimate for \(F-F_h\) or physical renormalized-row normalization.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint source and Wilson--Majorana supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_quadratic_restoration_dec13.md | 3884d7539f9c773d7aea2d245f5d59cf9ec483e9 | db842f617acf45ebdd14caae1dae06a16936fc2df565aa040c54e5b68f69a5e7 |
| check_overlap_quadratic_restoration_dec13.py | 90d1cd0ec73a07d47bd32442377ac72f9bac1f05 | 4de6b92e57d52b1bc1dc94b40d0352ef014f8c066f8ee19715ed338f0325fac8 |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| overlap_saturated_rows_dec13.md | f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1 | 47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77 |
| overlap_ordinary_degrees_dec13.md | 267cf8fcbc8ae51faf3076381eb5244caede2cf7 | ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a |
| overlap_exterior_marks_dec13.md | 224600591d631afdbf8ff4699f3f48db438a3905 | 51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e |
| overlap_massless_visibility_dec13.md | ca086e01f04d37a84e73e96fae2f9d41ccf9fd98 | cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1 |
| overlap_contact_norm_dec13.md | f9921d0b30d1b33cee589d0f434ef490b15dbc20 | 15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231 |

The saturated-rows file is introduced by parent 4184fc8d... and is absent from input main 96d601d6.... The other supplier paths exist in input main.

## Quadratic determinant comparison

Let \(d=\sqrt{1+\delta}\), and let \(A\) and \(J\) be the compressed low and high anti-Hermitian matrices on the complement of the observed kernel. For the upper bound, the exact nonnegative square gives

$$
(x(A+J))^\dagger x(A+J)
\le (1+\delta)x^2A^\dagger A+(1+\delta^{-1})x^2J^\dagger J.
$$

For the lower bound apply the same inequality to \(x(A+J)/d\) and \(-xJ/d\):

$$
\frac{x^2}{1+\delta}A^\dagger A
\le x^2(A+J)^\dagger(A+J)
+\frac{x^2}{\delta}J^\dagger J.
$$

For positive semidefinite matrices, the rectangular determinant identity and \((1+X)^{-1}\le1\) give

$$
\det(1+X+Y)
\le\det(1+X)\det(1+Y).
$$

Taking fourth roots and including the kernel factor \(d^{\pm r}x^r\) yields exactly the two inequalities in (1). No insertion polynomial is divided by; the saturated-rows supplier supplies the continuous singular-field and deficient-rank cases.

The high kernel cost is valid on the strict high spectral subspace because the circle identity gives

$$
\|(D^{-1}-1)u\|^2=(v^{-1}-1)\|u\|^2,\qquad v>h^2,
$$

and hence

$$
H_2=\operatorname{Tr}(K_{\rm hi}^\dagger K_{\rm hi})
\le2R(h^{-2}-1).
$$

The fourth-root normalization is retained throughout.

## Contact degrees

For \(D_j(a)=\binom{R-j}{a-j}/\binom Ra\), with \(u_j\ge0\), the ordinary-degree supplier gives

$$
N_a(F)^2=\sum_{j,k}D_{j+k}(a)u_ju_k,\qquad
\langle G,F\rangle_a=\sum_jD_{2j}(a)u_j.
$$

Since \(D_j(a)\) increases with \(j\) decreasing to the relevant range and \(D_{2j}(a)\le D_j(a)\),

$$
u_0\le\langle G,F\rangle_a\le\sum_j u_j,\qquad
u_0^2\le N_a(F)^2\le\left(\sum_j u_j\right)^2.
$$

Thus, pointwise,

$$
0\le N_a(F-p_0G)^2
\le p(x_b)^2-p_0^2.
$$

At \(a=R\), \(N_R(F)=p(x_b)\) and the lower contact-error bound is \(p(x_b)-p_0\). Cauchy--Schwarz on
\(\sqrt{p(x_b)-p_0}\sqrt{p(x_b)+p_0}\) gives

$$
T-1\le\max_a\frac1{Z_0}\int N_a(F-p_0G)\,d\mu_\beta
\le\sqrt{(T-1)(T+1)}.
$$

This applies to all degrees, including the first degree \(2r\) forced by a fully observed kernel and the vanishing deficient-image case.

## Rank-growth calculation and scope

With \(R=6(N/b)^4\) and \(x_b=2/(b+1)\),

$$
\frac12Rx_b^2(h^{-2}-1)
=\frac{12N^4(h^{-2}-1)}{b^4(b+1)^2}.
$$

If \(b\) lies between fixed positive multiples of \(N^\alpha\), this is bounded for \(\alpha\ge2/3\), and it tends to zero for \(\alpha>2/3\) at fixed \(h,\delta\). The upper bound alone implies \(T\to1\) only after separately proving

$$
L_h(\sqrt{1+\delta})\longrightarrow1
$$

and choosing \(\delta\) so that the determinant price tends to zero. The note correctly leaves that low-polynomial estimate unpaid.

## Derivation-gap audit

Eight displayed equation groups and all numbered claims in §§1--3 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §1 singular-field saturation and zero-mode compression | conditional on overlap_saturated_rows_dec13.md, introduced by the parent |
| G2[G-SCOPE] | unresolved downstream estimate | §3, \(L_h(\sqrt{1+\delta})\to1\) | explicitly stated as a remaining estimate, not claimed as proved |

G1 is a provenance boundary, not a local algebraic defect. G2 is correctly scoped in the note and does not invalidate the conditional quadratic comparison.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4
git show --no-patch --format='%H%n%T%n%P' 96d601d6f07390f0d1c848af32c4023ecf9e216e
git diff --check 4184fc8d8dab3e51dde1201efa76e87450bbc7fc 3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4
git show 3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4:n1/research/overlap_adjoint_20261205/check_overlap_quadratic_restoration_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap quadratic restoration: 19486 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q
from math import comb

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1

def gram(M):
    a,b,c,d=M
    return [[a*a+c*c,a*b+c*d],[a*b+c*d,b*b+d*d]]
def add(X,Y):
    return [[X[i][j]+Y[i][j] for j in range(2)] for i in range(2)]
def det(X):
    return X[0][0]*X[1][1]-X[0][1]*X[1][0]
I=[[Q(1),Q(0)],[Q(0),Q(1)]]

for seed in range(5000):
    A=[Q((seed*(j+1)+j*j+2)%11-5) for j in range(4)]
    J=[Q((seed*(j+3)+2*j+1)%9-4) for j in range(4)]
    C=[A[i]+J[i] for i in range(4)]
    for d in (Q(7,6),Q(2),Q(4)):
        delta=d*d-1
        x=Q(2,3)
        p=det(add(I,[[x*x*v for v in row] for row in gram(C)]))
        low=det(add(I,[[x*x/d**2*v for v in row] for row in gram(A)]))
        high=det(add(I,[[x*x/delta*v for v in row] for row in gram(J)]))
        up=det(add(I,[[x*x*d*d*v for v in row] for row in gram(A)]))
        hi=det(add(I,[[x*x*(1+1/delta)*v for v in row] for row in gram(J)]))
        ck(low<=p*high)
        ck(p<=up*hi)

for R in range(2,15):
    for shift in range(R//2+2):
        u=[Q(0) if i<shift else Q((3*i+shift+1)%7+1)
           for i in range(R//2+1)]
        top=sum(u)
        for a in range(R+1):
            D=lambda j: Q(comb(R-j,a-j),comb(R,a)) if 0<=j<=a else Q(0)
            f=sum(D(j+k)*u[j]*u[k]
                  for j in range(len(u)) for k in range(len(u)))
            g=sum(D(2*j)*u[j] for j in range(len(u)))
            ck(u[0]<=g<=top)
            ck(g*g<=f<=top*top)
            e=f-2*u[0]*g+u[0]*u[0]
            ck(0<=e<=top*top-u[0]*u[0])
            if a==R:
                ck(e==(top-u[0])**2 and f==top*top)

for N in (96,192,384,768):
    for divisor in (32,16,8,4):
        b=Q(N,divisor)
        R=6*(N/b)**4
        xb=2/(b+1)
        E=R*xb*xb
        ck(E>0)
        ck(E<=24*N**4/(b**6))
        ck(R*xb/b>=0)

print('independent overlap quadratic diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```text
independent overlap quadratic diagnostics: 32421 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
