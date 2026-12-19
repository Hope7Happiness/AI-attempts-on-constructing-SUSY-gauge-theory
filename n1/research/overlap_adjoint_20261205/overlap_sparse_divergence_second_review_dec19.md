# Second independent review: corrected overlap quartet divergence estimate

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited corrected commit: `990e6f3337b4de86e4544e2074db99acc165de4f`
Issue: #305, overlap-adjoint-20261205
Reviewed files: `overlap_quartet_divergence_dec19.md`, `check_overlap_quartet_divergence_dec19.py`

## Checker

Command:

`python3 -I -B /private/tmp/check_overlap_quartet_990e.py`

Result: `28323 exact checks passed`.

Reported categories include `weighted divergence 64`, `first integration 64`, `curvature sign sensitive 1`, `projector derivative 60`, `divided differences 60`, `four coordinates 180`, `reciprocal weights 1650`, `strict cubic loss 1`, `low axes 3321`, `band 18818`, `band sum 3321`, `count 261`, `distributed 261`, and `uniform response weight 261`.

## Verdict

The corrected note is algebraically coherent within its stated hypotheses and is improved materially over the first version. The exact-quartet normalization, fixed spectral margins, moving-projector estimates, collar limiting procedure, curvature sign, and Section 5 factor are now explicitly addressed. The result remains a conditional integrated bound on the separated neutral quartet window, not a physical C14/C18 or D01--D04/E11 closure.

## Corrections verified

1. The note now states the required exact quartet degeneracy. With four $G$-eigenvectors of magnitude $2N\sigma_1$,

$$
\frac14\|PGP\|_{\mathrm{HS}}^2=4N^2\sigma_1^2,
$$

so the measure normalization in (2) gives $p_0=p_{\mathrm{hard}}\sigma_1^2$. This is correct under the stated quaternionic/chiral quartet hypothesis; without that hypothesis the old normalization would fail.

2. The enlarged spectral window now has explicit margins

$$
s_1=s_0+\frac{g-s_0}{3},
\qquad
g_1=g-\frac{g-s_0}{3},
$$

and the circle of radius $(s_0+g)/2$ has distance $(g-s_0)/6$ from both clusters. This makes the resolvent constants cutoff-uniform, provided the cited Wilson gap and quartet theorem hold uniformly.

3. The moving-$P$ cutoff argument now gives a directional perturbation proof at eigenvalue ties. The estimate

$$
\sum_i\frac{|\partial_i\chi|^2}{d_i}\le C
$$

is therefore justified conditionally on the stated bounded-height spectral cutoff and the uniform $JG'$ estimate.

4. The collar extension now fixes $N$ and $\alpha$ first, supplies finite denominator and derivative bounds, constructs a smooth positive extension, and applies dominated convergence before taking uniform limits. This removes the earlier missing fixed-cutoff domination/boundary-flux step. Uniformity in $N$ and $\alpha$ still comes from (6)--(10), not from dominated convergence itself.

5. Section 5 correctly uses

$$
\alpha^2d_i^3<\frac{8h_i^3}{\alpha}
$$

on the dyadic band. The factor is $8$, because the cubic bound is applied to both sides of $\alpha/2<h_i/d_i\le\alpha$. The checker’s `strict cubic loss` and `band sum` categories confirm this correction. The resulting estimate $\nu(\mathcal E)\le C D_*r_*^{-5}$ is unchanged up to the constant.

The explicit example with at least $\theta V$ links, $d_e\le C_0\beta/N^2$, and response at least $\kappa/V$ gives $r_*=\theta\kappa$ and $D_*=4C_0N^2\beta$, hence the displayed $O(N^2\beta)$ upper bound. This is now a valid consequence of (5), although it is an upper bound that may exceed one and does not establish that the event occurs.

## Remaining conditional points

- The fourfold quartet, index-zero sector, Wilson sign gap, and fixed positive collar are hypotheses imported from the cited overlap/visibility results.
- The resolvent locality, mixed-link derivative estimates (6)--(7), hard-log curvature estimate (8), and exponential moment inputs are not proved by the finite checker.
- The bound in (4) applies to eligible link axes inside the separated window. It does not produce a positive-probability responsive link, a transported Ward insertion, or a lower bound on the event in Section 5.
- The conclusion remains an integrated vacuum-unit estimate. It does not establish signed normalization, local-current renormalization, continuum/volume reconstruction, or closure of C14, C18, D01, D02, D03, D04, or E11.

No change to the first review’s scope qualifications is required; the former normalization, spectral-margin, collar, and factor-of-8 objections are resolved under the newly stated hypotheses.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
