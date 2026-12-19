# Independent technical and scope audit: overlap pressure variation

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #305, `overlap-adjoint-20261205`
- Reviewed revision: `07c707aeb2a410b87006270bba700affe5e777e0`
- Declared prior input: `fcf3f2d092f3446d3b4547941baa4109aa82f4bf`
- Reviewed paths:
  - `n1/research/overlap_adjoint_20261205/overlap_local_quadratic_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_local_quadratic_dec19.py`
  - `n1/research/overlap_adjoint_20261205/overlap_pressure_variation_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_pressure_variation_dec19.py`

## Commands and results

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_local_quadratic_dec19.py
# 2710 exact assertions passed

python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_pressure_variation_dec19.py
# 3185 exact assertions passed
```

The local checker covers finite curl/projection, moment, Taylor, and scale identities. The pressure checker covers moving-frame signs, Haar integration-by-parts fixtures, entropy algebra, and asymptotic power comparisons. Neither checker integrates the interacting pressure or proves uniform analytic estimates.

## Local-Hessian revision

The local quadratic argument has consistent scaling: (H\simeq\beta^{1/4}\ell^{-10}), (t=\ell^2/H), (q=\ell^4/\sqrt\beta), (tH=\ell^2), and (q/t\to0). The revised distant-column proof explicitly supplies finite-grid contour decay, momentum-shell summation, and the (s)-integration inequality. The inverse-curl identities (T^\phi d=d^*T^\phi=0) and (B^*B\Delta^{-1}T^\phi=T^\phi) modulo the constant projection are algebraically correct; the checker confirms their finite analogues. The zero- and first-moment seam estimates and the cutoff commutator then have the stated powers, conditional on those contour and thermal-count inputs.

The trace normalization in (6) is consistent: (\operatorname{Tr}L^\phi) is the Gaussian covariance trace of the quadratic Hessian with the same zero-mode deletion, and translation of the diagonal reading gives (a_N(m,t)\sum_y\phi(y)). No local algebraic contradiction was found.

## Pressure-variation audit

### Moving-frame derivative and signs

The frame formula

\[
\dot M_f=-Y_zM_f+\mathbf1_{\{f=e\}}vM_f+M_fY_{z'}
\]

and the expansion (\dot X_f=\mathbf1_{\{f=e\}}v+(dY)_f+\mathcal R_f) have the correct left/right signs. The outer conjugation and cutoff derivatives have the claimed (q\ell^3) and (\ell^5J_Q) costs. The finite checker confirms the frame, tangent, curl-sign, Haar product-rule, and entropy fixtures. The remaining proof uses the open frame derivative bound and the arbitrary-decay boundary columns from the local-Hessian note; those are cited inputs, not independently reproved here.

### Tilted entropy and rejected cubes

The relative entropy identity \(\mathcal H_p=p\Lambda'(p)-\Lambda(p)\) and Jensen bound (5) are correct. The numerical absorption in (7) is also consistent: (H^4\ell^3/\beta=O(\ell^{-37})), and the rejected-energy term is paid by (B_Q=(\beta E_Q-A_0H^4)_+\).

The material unaudited step is the joint tilted estimate (6). The note invokes disjoint face sets, rectangle tails, and a binomial expansion, but it does not give the closed-wall reflection/Hölder construction that converts those disjoint local events into the stated joint moment bounds under the interacting pure gauge law. This is not an independence argument; the required reflected-kernel factorization must be supplied or cited precisely for the chosen cube tiling, including boundary faces and the (B_Q) exponential. Conditional on that estimate, the entropy algebra in (7) is valid.

### Original Haar integration

Equation (8) has the correct sign for density (e^{-\beta E_{\rm tot}+pW}). The collar derivative is restricted to nonzero velocity faces, and the overlap-log variation bound in (9) has the correct exceptional-event entropy coefficient

\[
\frac{q\ell^2}{\beta t q_0^2}=\frac{H}{\sqrt\beta}.
\]

The trace estimate uses the vertical-trace event and the count through height (t), with the exceptional (12V/t) bound. This is conditional on the vertical count and its simultaneous mass/event normalization; the checker does not establish it.

### Cells and finite thermal estimates

The translation average of bump weights gives the factor (S_\phi/H^4), and the listed three local errors are bounded by (Cs) with the checker’s scale tests. The zero-height identification uses evenness in height and the four-dimensional inverse-moment majorant. The powers are integrable in four dimensions, including the lowest nonzero mode after normalized volume counting, so no concrete infrared contradiction was found.

The claimed (N^{-1/20}) Riemann error and uniform third inverse moments are imported from the cited thermal grid/pressure calculation. They need an exact finite-grid statement for the thermal seam and the two Riesz vertices; the present note only sketches the Hölder reduction. This is a second specific missing proof, separate from the joint tilted estimate.

## Scope and verdict

**Conditionally acceptable as a full pressure-variation technical lemma; no concrete sign, power, or trace-normalization contradiction found.** Both exact checkers pass. The principal missing proofs are (i) the closed-wall/reflection factorization required for the joint rejected-cube exponential bounds (6), and (ii) the cited uniform finite-thermal inverse-moment/Riemann estimate used in the zero-height limit. The result remains conditional on the corner-frame, vertical-trace, local-contour, and thermal-count inputs. It does not establish unrestricted massless source normalization, induced interactions, continuum/volume reconstruction, supersymmetry restoration, or the full supersymmetric-vacuum milestone. No score change follows.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
