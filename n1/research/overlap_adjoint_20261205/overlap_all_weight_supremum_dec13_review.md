# Independent review of issue #305 pair 6: all-weight overlap supremum

Reviewed commit: ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5
Reviewed tree: 3b1cef999b94d3b02232c752323976f1a6d51e91
Parent: 2ff6288984423f8d84a760f33e7499acd6667c48
Parent tree: 0a58a9df5fba4c49acc62a9eae8def58b2109c6b
Input main: 96d601d6f07390f0d1c848af32c4023ecf9e216e
Input-main tree: ee2e83ccb2cb7daef58253aab5e55b4b92505dce

## Verdict

Accepted conditionally. The submitted checker passes 6430 exact checks. The independent exact diagnostic below passes 7114 exact checks. The chiral determinant inequality, Schur-complement kernel factor, zero-weight continuity, and common-weight supremum are consistent.

The proof is conditional on the pinned weighted-phase, saturated-rows, and contact-norm suppliers. All three supplier paths are present in the declared input-main tree. The result correctly reduces the integrated weighted supremum and contact-error supremum to the unresolved original scalar \(T\); it does not claim a physical gauge-integral bound.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint source and Wilson--Majorana supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_all_weight_supremum_dec13.md | d602d6f8eb6379a033603e6922dfbb6c0ac78212 | 3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227 |
| check_overlap_all_weight_supremum_dec13.py | 4e1b43ec163c540539c3c328f7a84560798bcf94 | 2b226ee6624dc29075f07c4fc07a583aaaf83b714968c25d31d49e81ba30a8db |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| overlap_weighted_phase_dec13.md | ffd95467b92ed25d5cc8d2b91951e63679ef0f14 | 23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879 |
| overlap_saturated_rows_dec13.md | f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1 | 47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77 |
| overlap_contact_norm_dec13.md | f9921d0b30d1b33cee589d0f434ef490b15dbc20 | 15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231 |

## Common-weight scalar supremum

For common site weight \(w\), the contact argument is

$$
x(w)^2=\frac{w^4}{b^2\left(1+s_b^2w^4\right)},\qquad
0\le x(w)<x_b=\frac1{b s_b}=\frac2{b+1},
$$

and \(x(w)\) increases to \(x_b\). The scalar mass coefficients are nonnegative, so \(p(x(w))\) increases to \(p(x_b)\). The fieldwise weighted determinant bound below therefore has a sharp common-weight sequence attaining the supremum.

At deficient observed kernel rank, saturation makes both source polynomials vanish. At full rank, the kernel coefficient is the volume factor from the forced rows; no weight ratio enters the limit.

## Chiral determinant bound

Let \(A>0\) commute with chirality \(\Gamma\), and let \(X\) anticommute with \(\Gamma\). With \(T=A^{1/2}(1+X)A^{1/2}\), the claimed inequality is

$$
\det(1+T^\dagger T)
\le\det(1+A^2)\det(1+X^\dagger X).
$$

The doubled block determinant and Schur complement reduce the quotient to \(\det(1+Y)\), with \(Y\) anticommuting with the doubled chirality. The minor Cauchy--Schwarz inequality gives

$$
|\det(1+Y)|^2=|\det(1-Y^2)|
\le\det(1+Y^\dagger Y).
$$

The singular-value contraction of the \(A\)-factor gives \(Y^\dagger Y\le B^\dagger B\), hence

$$
\det(1+Y^\dagger Y)\le\det(1+B^\dagger B)
=\det(1+X^\dagger X)^2.
$$

Taking square roots proves the displayed bound. Exact rational tests in dimensions two through six cover noncommuting \(X\) and unequal positive chiral weights.

## Kernel Schur factor

For positive weights, split the tag space into the observed kernel \(\mathcal V\) and its orthogonal complement \(\mathcal W\), and write

$$
A=H_{22}-H_{21}H_{11}^{-1}H_{12}.
$$

The \(H^{1/2}\)-volume on \(\mathcal V\) is \(\sqrt{\det H_{11}}\). Polar decomposition reduces the remaining Gaussian to \(A^{1/2}(1+X)A^{1/2}\). The needed prefactor inequality is

$$
(\det H_{11})^2\det(1+A^2)\le\det(1+H^2).
$$

Indeed, with \(P_{\mathcal W}\) the projection onto \(\mathcal W\),

$$
|\det(H+iP_{\mathcal W})|^2
=(\det H_{11})^2\det(1+A^2).
$$

For \(0\le P\le1\),

$$
|\det(H+iP)|^2
=(\det H)^2\det\!\left(1+(H^{-1/2}PH^{-1/2})^2\right)
\le\det(1+H^2),
$$

because \(H^{-1/2}PH^{-1/2}\le H^{-1}\). This proves the weighted fieldwise bound

$$
\frac{\|F(z,W)\|_1}{\|G(W)\|_1}
\le\omega\det(1+X^\dagger X)^{1/4}.
$$

The zero-weight cases follow by continuity; \(\|G(W)\|_1\ge1\) prevents a denominator singularity.

## Supremum and contact error

At \(z=0,1\), the right side equals \(p_h(x_b)\) or \(p(x_b)\). The common-weight limit therefore proves

$$
\sup_W\frac{\|F(W)\|_1}{\|G(W)\|_1}=p(x_b),
\qquad
\sup_W\frac{\|F_h(W)\|_1}{\|G(W)\|_1}=p_h(x_b).
$$

For the contact-subtracted source, pointwise contact positivity gives

$$
\|F(W)-p_0G(W)\|_1^2
\le\|G(W)\|_1^2\bigl(p(x_b)^2-p_0^2\bigr).
$$

The common-weight sequence gives the lower bound \(T-1\) after integration, while Cauchy--Schwarz gives

$$
T-1\le\frac1{Z_0}\int\sup_W
\frac{\|F(W)-p_0G(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta
\le\sqrt{(T-1)(T+1)}.
$$

Measurability is obtained by continuity and restriction to rational finite weight vectors. The same argument applies when the supremum is taken outside the integral.

## Derivation-gap audit

Ten displayed equation groups and all numbered claims in §§1--4 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §1 kernel coefficient and weighted contact construction | conditional on the pinned suppliers |
| G2[G-SCOPE] | downstream physical bound | §4 scalar \(T\) and gauge integration | explicitly left open by the note |

G1 is a dependency boundary, not a local algebraic failure. G2 is the intended scope: the exact weighted supremum is proved, while its physical integrated scalar remains unpaid.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5
git show --no-patch --format='%H%n%T%n%P' 96d601d6f07390f0d1c848af32c4023ecf9e216e
git diff --check 2ff6288984423f8d84a760f33e7499acd6667c48 ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5
git show ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5:n1/research/overlap_adjoint_20261205/check_overlap_all_weight_supremum_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap all weight supremum: 6430 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1

def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return [list(x) for x in zip(*A)]
def add(A,B): return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def det(A):
    if not A: return Q(1)
    if len(A)==1: return A[0][0]
    return sum(((-1)**j)*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)))
def eye(n): return [[Q(int(i==j)) for j in range(n)] for i in range(n)]
def gram(A): return matmul(tr(A),A)

for n in range(2,7):
    h=n//2
    for seed in range(80):
        s=[Q(1+((seed+3*i)%7),2) for i in range(n)]
        X=[[Q(0) for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                if (i<h)!=(j<h):
                    X[i][j]=Q((seed+2*i+3*j)%9-4,3)
        T=[[s[i]*((1 if i==j else 0)+X[i][j])*s[j]
            for j in range(n)] for i in range(n)]
        lhs=det(add(eye(n),gram(T)))
        A2=[[s[i]*s[i] if i==j else Q(0) for j in range(n)] for i in range(n)]
        rhs=det(add(eye(n),gram(A2)))*det(add(eye(n),gram(X)))
        ck(lhs<=rhs)

for h in (Q(1),Q(2),Q(3)):
    for a in (Q(1,2),Q(1),Q(2)):
        for c in (Q(1,3),Q(1),Q(3)):
            for u in range(-2,3):
                for v in range(-2,3):
                    H=[[h,Q(u),Q(v)],
                       [Q(u),a+Q(u*u,h),Q(u*v,h)],
                       [Q(v),Q(u*v,h),c+Q(v*v,h)]]
                    H2=matmul(H,H)
                    S=[[a,Q(0)],[Q(0),c]]
                    ck(h*h*det(add(eye(2),matmul(S,S)))
                       <=det(add(eye(3),H2)))

for b in range(1,30):
    xb=Q(2,b+1)
    prev=Q(0)
    sb=Q(b+1,2*b)
    for w in range(1,100):
        x2=Q(w*w*w*w,b*b*(1+sb*sb*w**4))
        ck(x2>prev); ck(x2<xb*xb); prev=x2

for coeff in ([1,2,1],[2,0,3,1],[0,1,4]):
    b=7; prev=Q(0); sb=Q(b+1,2*b)
    for w in range(1,100):
        x2=Q(w*w*w*w,b*b*(1+sb*sb*w**4))
        p=sum(Q(c)*x2**j for j,c in enumerate(coeff))
        ck(p>=prev); prev=p

print('independent overlap all-weight diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```text
independent overlap all-weight diagnostics: 7114 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
