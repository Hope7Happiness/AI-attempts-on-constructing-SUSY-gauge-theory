# Independent review of issue #305 pair 12: centered high series

Reviewed commit: ca1d4e0c9083a48de768aeb3960eb463111af146
Reviewed tree: 0d17b8aa77221465e6d0b19cdd5873477a5fb73f
Parent: 156572530fc0d866b7951735cf07677eb0ee716f
Parent tree: 3180b158ea01507f101f97fe9a07698902c2521e
Input main: 96d601d6f07390f0d1c848af32c4023ecf9e216e
Input-main tree: ee2e83ccb2cb7daef58253aab5e55b4b92505dce

## Verdict

Accepted conditionally. The submitted checker passes 13140 exact checks. The independent exact diagnostic below passes 13846 exact checks. The centered curvature inequality, high-series Cauchy constants, kernel-degree handling, and integrated-scope bookkeeping are consistent.

The result is conditional on the pinned relative-restoration, saturated-rows, scalar-difference, degree-phase, complex-high-modes, all-weight-supremum, and ordinary-degrees suppliers. The physical low integral and the absolute test for the corrected low source remain explicitly open; the note does not silently promote them to a theorem.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint source and Wilson--Majorana supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

The local Lean source work/oe_Overlap.lean was inspected for the polarity-square and overlap-action circle identities. Its local SHA-256 is 80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2; this source is not part of the reviewed Git commit.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_centered_high_series_dec13.md | 79a5102136ed7ca47336773aa455460d028560bd | e425412dc32686946427fd150f64e7fb7928d18f09a014967dbb360ef71a2106 |
| check_overlap_centered_high_series_dec13.py | b6337461bb3768044098a18c141a180e49c7ac06 | 3021da5b19ca70a57ee155ada3016e29b3dd8741a576c548e6d8de951e3ba141 |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| direct supplier | SHA-1 | SHA-256 |
|---|---|---|
| overlap_relative_high_restoration_dec13.md | ca7313a6b2160d5936196c3b457aaf3ebc0aa319 | ba8ab66f1b5e2cced088c2165b043605daa0fa3e00a32d5caf8c759ddb44fe60 |
| overlap_saturated_rows_dec13.md | f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1 | 47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77 |
| overlap_scalar_difference_dec13.md | 4a2d1efdc6bb0cde5e3aa816ab7e4533325f6a7d | e1291dc86839232a645f7a35394514c7b60d13779cacd4b1e20710931d81018f |
| overlap_degree_phase_dec13.md | e3cac9f9a499c07975781883066a28904b7003ec | 33401fbbd71aca48712792f983d2709308da5ffa93e703bc4d2f64ee2c68d77e |
| overlap_complex_high_modes_dec13.md | f5c19c9ef952e0bb5233e985da59fb36862a0991 | 5e8d22a5830148dc5098b21d5014da46010f3befe8aa53fe299a0d7876147b76 |
| overlap_all_weight_supremum_dec13.md | d602d6f8eb6379a033603e6922dfbb6c0ac78212 | 3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227 |
| overlap_ordinary_degrees_dec13.md | 267cf8fcbc8ae51faf3076381eb5244caede2cf7 | ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a |

## Centered curvature

At degree \(2a\), write \(r\) for half the kernel dimension, \(n=R'-r\), \(m=a-r\), and \(w_i=d_i^2\ge1\). The size-\(m\) coefficient is governed by \(e_m(w)\). If \(p_i\) is the weighted selection probability, then

$$
\frac{\partial\log e_m}{\partial w_i}=\frac{p_i}{w_i},
\qquad
\frac{p_i}{w_i}\le\frac{m}{n}.
$$

The positive quadratic diagonal averages are

$$
v_i=w_i+2d_i\operatorname{Re}(zb_i)+|z|^2y_i,
\qquad
2\sum_i y_i=\operatorname{Tr}(E^\dagger E).
$$

Concavity of \(e_m^{1/m}\), together with the doubly-stochastic diagonal averaging of the squared singular-value matrix, gives

$$
\log\frac{e_m(v)}{e_m(w)}
\le\sum_i\frac{p_i}{w_i}(v_i-w_i).
$$

After taking the square root for the Hilbert coefficient norm, the quadratic term is bounded by

$$
\frac{m}{4n}\operatorname{Tr}(E^\dagger E)|z|^2
=c_a|z|^2.
$$

The linear term is the real derivative \(\gamma_a\). Therefore

$$
N_a(e^{-\gamma_a z}F(z))
\le e^{c_a|z|^2}N_a(F_h).
$$

For a positive real center, the same upper bound along real and imaginary directions gives \(u_{tt},u_{yy}\le2c_a\) for \(u=\log N_a(F(t+iy))\). Holomorphicity gives

$$
u_{tt}+u_{yy}
=2\frac{\|f\|^2\|f'\|^2-|\langle f,f'\rangle|^2}{\|f\|^4}
\ge0.
$$

Thus \(u_{tt}\ge-2c_a\). Integrating the one-dimensional Taylor remainder yields

$$
\left|\log\frac{N_a(F)}{N_a(F_h)}-\gamma_a\right|\le c_a.
$$

The anti-Hermitian circle identity and saturated rows handle zero modes and deficient image rank by the stated constant-degree convention.

## High-series constants

For the centered polynomial \(G(z)=e^{-\gamma_a z}F(z)\), Cauchy on \(|z|=\varrho\) and the first curvature bound give

$$
\|[z^k]G\|\le \varrho^{-k}e^{c_a\varrho^2}N_a(F_h).
$$

Multiplication by \(e^{\gamma_a}\) is converted to \(N_a(F)\) using the second line above. Choosing

$$
\varrho^2=1+\frac{j}{2c_a}
$$

gives

$$
\frac{\varrho^{1-j}}{\sqrt{\varrho^2-1}}
\le\left(\frac{2c_a}{j}\right)^{j/2},
\qquad
c_a\varrho^2=c_a+\frac j2.
$$

Hence the omitted high-series tail obeys

$$
e^{2c_a}\left(\frac{2e c_a}{j}\right)^{j/2}N_a(F).
$$

The \(c_a=0\) endpoint is obtained by taking \(\varrho\to\infty\). The independent rational checks reproduce the radius inequality and the \(j\)-dependent constants.

## Integrated scope

On the common event,

$$
c_a\le D_a=C\,a\theta\left(\frac{x_b}{h}\right)^2,
\qquad
\theta=\min\left(1,\frac{R(b^{-1}+\beta^{-441/1100})}{R'h}\right).
$$

Outside it, the event cost is retained as \(e^{-Vs}\). Since \(\|E\|\le x_b/h\le1\), everywhere \(c_a\le R'/2\), so the exceptional contribution is not divided by an uncontrolled determinant.

The integrated tail is therefore

$$
e^{2D_a}\left(\frac{2eD_a}{j}\right)^{j/2}\mathcal N_a(F)
+e^{-Vs}.
$$

For \(j\ge32(D_a+u)\), the first multiplier is at most \(e^{-u}\). The \(j=1\) correction is controlled when \(D_a\to0\), but convergence of the corrected low integral and the absolute test

$$
\frac{\int|e^{\gamma_a}-1|N_a(F_h)\,d\mu_\beta}
{\int N_a(F)\,d\mu_\beta}\longrightarrow0
$$

remain separate hypotheses. This is the correct integrated scope.

The endpoint arithmetic is exact:

$$
6\left(\frac{441}{6600}\right)=\frac{441}{1100},
\qquad
4-6\left(\frac23\right)=0,
\qquad
4-6=-2.
$$

## Derivation-gap audit

Thirteen displayed equation groups and all numbered claims in §§1--4 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §§1--2, circle, saturation, degree phase, and high-mode identities | conditional on the pinned suppliers and inspected Lean polarity identities |
| G2[G-SCOPE] | integrated-scope boundary | §4, corrected low integral and absolute test | explicitly left open; not claimed as proved |

G1 is a dependency boundary, not a local curvature defect. G2 is the intended obstruction and is stated explicitly.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' ca1d4e0c9083a48de768aeb3960eb463111af146
git show --no-patch --format='%H%n%T%n%P' 96d601d6f07390f0d1c848af32c4023ecf9e216e
git diff --check 156572530fc0d866b7951735cf07677eb0ee716f ca1d4e0c9083a48de768aeb3960eb463111af146
git show ca1d4e0c9083a48de768aeb3960eb463111af146:n1/research/overlap_adjoint_20261205/check_overlap_centered_high_series_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap centered high series: 13140 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1
def ep(w,m):
    p=[Q(1)]+[Q(0)]*m
    for x in w:
        for j in range(m,0,-1): p[j]+=x*p[j-1]
    return p[m]
def gr(w,m): return [ep(w[:i]+w[i+1:],m-1) for i in range(len(w))]

for n in range(2,13):
    for m in range(1,n+1):
        for seed in range(17):
            w=[Q(1+(seed+3*i)%9) for i in range(n)]
            b=[Q((seed+2*i)%7-3,3) for i in range(n)]
            y=[2*x*x+1 for x in b]
            s=ep(w,m); g=gr(w,m)
            for x,t in ((-2,1),(-1,0),(0,2),(1,1),(3,0)):
                v=[w[i]+2*x*b[i]+(x*x+t*t)*y[i]
                   for i in range(n)]
                if min(v)<0: continue
                ev=ep(v,m)
                tangent=1+Q(sum(g[i]*(v[i]-w[i]) for i in range(n)),m*s)
                ck(tangent>=0); ck(ev<=s*tangent**m)

for j in range(1,60):
    for c in (Q(1,128),Q(1,4),Q(1),Q(23)):
        r2=1+Q(j,2)/c
        ck(r2**(1-j)/(r2-1)<=Q(2*c,j)**j)
        ck(c*r2==c+Q(j,2))
        if j>=32*c:
            ck(Q(6)*c/j<=Q(3,16))
            ck(Q(3,16)<Q(1,3))

alpha=Q(221,220)
z=(1+alpha)/5
ck(z==Q(441,1100)); ck(z<Q(5,12))
ck(Q(3,2)*z-(1+alpha)/2==-z)
ck(4-6*Q(2,3)==0); ck(4-6==-2)
ck(6*Q(441,6600)==Q(441,1100))

print('independent centered-high-series diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```
independent centered-high-series diagnostics: 13846 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
