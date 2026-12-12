# Separate review of terminal covariance and complete-source mass removal

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/wilson_mass_response`. Date: 12 December 2026,
America/Los_Angeles. Author of the reviewed composition:
`/root/overlap_joint_covariance`. Input main:
`b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`.

**Verdict: accepted for the two bounded research statements below.
No milestone status, grade or score increase is supported.**

This is a distinct-agent internal analytic and replay review. I did not
author the composition or its checker. During review I requested the
explicit mass-zero reference for the clipped product, independently
confirmed the source-sign clarification first raised by the root reviewer,
and supplied the adjoint-visible path negative control. The author
incorporated these points before the final freeze. These contributions
are disclosed; this is not external review or different-model-family
grading evidence.

## 1. Exact reviewed bytes

| Artifact | Git blob |
|---|---|
| `terminal_covariance_and_mass_removal_20261212.md` | `3629bd179ace0a678c883a0c2e643ac445e8e529` |
| `check_terminal_covariance_and_mass_removal_20261212.py` | `914c5cd42be2fd175526428da3954b97de0b907c` |
| `terminal_covariance_and_mass_removal_20261212_checks.json` | `13220f4a368650f33fac7f981499ac1652e2c730` |
| `terminal_covariance_and_mass_removal_20261212_sources.json` | `8350cb054f3d60e10841092b56209ef965128391` |

The companion review receipt records SHA-256 digests, byte counts,
the replay result and every input identity. I independently retrieved
the immutable GitHub identities of all fourteen source-manifest entries,
then checked their complete local bytes against both recorded hashes.
The analytic inputs include the exact hierarchical map, physical
copy law, exterior logarithm, prior all-degree mass-removal proof,
massive Gram and determinant bounds, and terminal normalization criteria.
Their original authorship and main availability are preserved.

## 2. Original source, signs and massive bounds

The actual composed map is real and charge compatible. Its row at each
fine site has the exact factor \(b^{-2}\), and every terminal coordinate,
fine spinor coordinate and contact is retained. I checked these properties
against UV20, blob `f1c9be16f985bef85869c7c86f04981537aa3ca4`.

UV20 fixes the ordered-field covariance with a minus inverse.
For \(2k\) ordered insertions the source-tag permutation has sign
\[
(-1)^{(2k)(2k-1)/2}=(-1)^k.
\]
Consequently the left-placed source matrix in equation (1) is the negative
of the ordered-field contraction. The final note states this explicitly,
and the checker tests both signs against complete Berezin coefficients,
including a nonzero two-row negative control. Absolute bounds and copy
variances are unchanged by this conversion.

The complete Gram bound uses the Hermitian determinant \(FF^\dagger\)
while the source congruence retains ordinary transpose. No factorial,
rank restriction or independence of complex source rows is introduced.
The original inverse bound gives the claimed
\((c_b+1/(bm))^k\) at \(m>0\).

I also checked the strengthened lower contact in equation (5):
\[
\operatorname{Re}D_m-D_m^\dagger D_m
=m(1-m)(1-D^\dagger D)\ge0
\quad\Longrightarrow\quad
\operatorname{Re}D_m^{-1}\ge1.
\]
Real coisometry then gives the determinant lower bound
\(((1+b^{-1})/2)^{r/2}\). The upper bound follows from the same full
covariance norm. At \(m=1\) both bounds agree. These massive bounds are
credited to existing work; they do not establish a massless amplitude.

## 3. Conditional physical covariance

The probability in section 3 is the original physical probability
containing \(p(D_m)\), not the lifted scalar probability. Both hard
copies share their first coarse links and their original fine frames.
The first average depends only on these frames; every subsequent
average depends on the shared ordered coarse products. Hence
\(Q_b(U)=Q_b(U')\) without fixing further physical links.

For a fixed terminal row, its pulled-back site norms are deterministic
and have squared sum equal to the original row norm squared. This
justifies the correlated-row envelope in equation (20) of the
whole-coarse source, blob `811434d856895a272c14a55992e59a220797a380`.
A conditional link bound at every frozen frame is not assumed.

The two physical mean factors give \(b^{-1}\) in the coefficient and
\(b^{-2}\) after squaring; the common contact cancels exactly. Thus the
constant \(2048\) in equation (7) is correct, with no mixed-sector
factor sixteen. The conditional variance is one-half the copy moment.
For the complete conditional exterior logarithm the constants are
\[
\frac12\cdot\frac14\cdot2048=256,\qquad
\frac6{11}\cdot\frac{88}{85}\cdot256=\frac{12288}{85}.
\]
The source budget in equation (9) implies \(\|A_U\|_h\le1/8\),
so the existing finite exterior exponential and logarithm estimates
apply to every degree. I checked the deterministic alternative in
the minimum in equation (10) as well.

With the stated \(V_c\ge\log\beta\) and \(0<m\le1\),
\[
m^{-4}S^2\le257^8m^{-12},\qquad
2048\cdot3072=6291456.
\]
At \(m\ge b^{-1/6}\beta^{-1/24}\),
\(b^2\beta m^{12}\ge\sqrt\beta\), giving the displayed decay.
This is a first-hard conditional statement. It controls neither the
coarse/frame means nor extra gauge dependence in physical current rows.
It does not give an arbitrary-depth source induction.

## 4. Simultaneous sea and complete-source mass removal

In section 4 the clipped product is now explicitly formed from every
skew pair of the massless matrix \(CD\), and is fixed while the complex
mass changes. PR #516 supplies its ratio bound at \(u=\beta^{-1}\)
on the declared logarithmic coupling family. This is the required
mass-zero specialization, not a change of the source normalization.

For \(|m|=1/(6V\beta)\), contraction of \(1-D\) and singular-value
min--max give the stated factor \(1+1/(6V)\) per skew pair.
The complete mean/noise expansion keeps every contact. For \(b/\beta\ge12\),
\[
\frac1{\sqrt2}+\frac1{\sqrt{12}}<1,
\qquad
\left(1+\frac1{6V}\right)^{6V}<3.
\]
For example the first strict inequality reduces, after its positive
squaring steps, to \(25/144>1/6\).
The undivided coefficient is therefore bounded by \(3C(u)\), uniformly
per unit-row word, including saturated kernel fields. No massless
inverse or fieldwise vacuum division is used.

Cauchy's complete geometric tail gives
\[
3C(u)\frac{6V\beta m}{1-6V\beta m}
\le36V\beta mC(u)
\quad\left(0\le m\le\frac1{12V\beta}\right).
\]
The ordered rows and bounded spectator remain fixed as the mass varies.
The positive original mass polynomial gives \(Z_m\ge Z_0>0\).
Changing numerator and denominator together consequently costs
\[
36V\beta mR(u)[1+R(u)]
\le72V\beta mR(u)^2.
\]
Combining this with \(R(u)\le e^{CV\varepsilon_\beta}\) proves
equation (16), including its factor \(72\) and exponent \(3C\).
The sum over a row dictionary correctly retains
\(\prod_i(1+h_i\|F_i\|)\); uniformity per word is not converted
into an unqualified rank-independent summed norm.

Finally, \(b=N/32\) gives exactly
\[
bm\le\frac{e^{-3CV\varepsilon_\beta}}{2304N^3\beta}.
\]
This tends to zero, so the mass-removal window cannot be combined
with a fixed positive lower bound on \(bm\) to infer a massless
uniform source amplitude. The prior terminal scalar criterion and
its spectral-probability equivalent are correctly preserved.
The saturation input prevents replacing all massless source
coefficients by vacuum-probability inverse moments.

## 5. Independent replay and acceptance boundary

I ran, from the frozen packet directory,

```text
python3 -I -B check_terminal_covariance_and_mass_removal_20261212.py
```

Exit status was zero. **23,377 exact assertions passed**, and stdout
matched the frozen checks JSON byte for byte. The fixtures enumerate
all 256 terminal subwords in each of seven complete 16-fine-coordinate,
8-terminal-coordinate Gaussian examples. They include source-sign
conversion, full reintegration, complete contacts and kernel saturation.
The path fixtures cover all 6,642 sites at widths 3 and 9, additional
depths, and the adjoint-visible axial-path witness. These are finite
algebra checks; the analytic arguments above supply the stated uniform
bounds. I did not rerun the two older PR #516 checkers and do not
reassign their author-recorded replay counts to this review.

At ledger blob `247ea74b8bf2b5a803ebe017fe132760790d4cd4`,
B08.5 and C14--C18 remain partial. In particular the packet does not
prove the cutoff-uniform upper bound for \(\int T_b\,d\mu_\beta/Z_0\),
renormalized soft-mass identification, calibrated recursion, complete
next-input admission, or summable physical-source bounds through all
scales. The conditional covariance and absolute mass approximation
are accepted as research suppliers. They award zero additional credit;
the adjoint-overlap canonical score remains \(352/5\).

No blocking issue remains in the four reviewed artifacts.

