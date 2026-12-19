# Independent technical and scope review: corrected overlap pressure

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #305, `overlap-adjoint-20261205`
- Reviewed commit: `2308b625ea94d9812a908e29ab7cac40c6e59246`
- Pressure amendment: `80744336`
- Declared prior input: `fcf3f2d092f3446d3b4547941baa4109aa82f4bf`
- Reviewed paths:
  - `n1/research/overlap_adjoint_20261205/overlap_pressure_variation_dec19.md`
  - `n1/research/overlap_adjoint_20261205/overlap_corner_pressure_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_pressure_variation_dec19.py`
  - `n1/research/overlap_adjoint_20261205/check_overlap_corner_pressure_dec19.py`

## Commands and captured results

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_pressure_variation_dec19.py
# 9248 exact assertions passed

python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_corner_pressure_dec19.py
# 21332 exact assertions passed
```

The first checker covers moving-frame/Haar signs, entropy algebra, and scale powers. The second covers positive coefficient polynomials, circle two-sign identities, lower-integral inequalities, contour perturbations, matching powers, and minor bounds. Neither checker proves the interacting gauge integral or continuum estimates.

## Joint rectangle construction and thermal grid

The amended pressure note now states the exact joint input: the rectangle theorem at the declared prior revision applies to any deterministic list of face-disjoint axis rectangles, with arbitrary positions and lengths under its (D\)-grid hypotheses. For the present cubes, (D=9H), (2D\mid N) eventually, (D\ge8H), and distinct disjoint cube witnesses have disjoint face sets. The explicit sixteen-grid/Hölder assignment and four closed-wall trace steps are therefore a valid application of that cited input, including unit faces and original-tiling walls. The new note correctly distinguishes the (H)-site velocity tiling from the (9H)-bond auxiliary grid.

The remaining condition is the cited rectangle theorem itself and its reflected-kernel implementation; no independence is being inferred in this note. Subject to that input, the witness union bound and the joint (J_Q,B_Q) exponential estimates have the stated powers.

## Pressure variation and rejected-cube entropy

The moving-frame derivative has the correct left/right signs and the Haar divergence terms have the correct sign in

\[
\beta\mathbb E_{\nu_p}\mathcal V E_{m tot}
=\mathbb E_{\nu_p}[\operatorname{div}\mathcal V+\mathcal V\log w+p\mathcal V W].
\]

The relative-entropy inequality, the (H^4\ell^3/\beta=O(\ell^{-37})) coefficient, and the exceptional vertical-trace coefficient (H/\sqrt\beta) are algebraically consistent. No sign or scale contradiction was found.

## Opposite-sign lower integral and matching masses

The lower integral uses the correct Cauchy--Schwarz form

\[
\mathbb E[\mathbf1_Ee^W]\ge
\frac{\mathbb P(E)^2}{\mathbb E e^{-W}},
\]

so the negative tilt supplies the lower partition bound without replacing the original denominator by an absolute measure. The same real mass (m) is retained in (F_m), (p_m), (p_{m,\mathrm f}), and the clipped product. The circle identity gives (D_m^*D_m=m^2+(1-m^2)D^*D); the checker confirms the real lift and positive polynomial identities.

## Nonzero sectors and complex coefficient contour

The coefficient transfer retains the untwisted quartet hypothesis, original orientation, all coefficient sectors, and the (p_0>0) qualification where division by (p_0) is used. The cited coefficient laws are still an input for the sea-mark matching and nonzero-index treatment; the new checker verifies the finite polynomial identities but not the sector probability theorem.

For the complex mass circle, the matrix identity

\[
\det(B_m+h1)=(1+h)^{12V}p_{m'}^4,
\qquad m'^2=\frac{m^2+h}{1+h},
\]

is correct. The (m\le\eta) and (m>\eta) cases use the appropriate (h) scale, the Hilbert--Schmidt perturbation, and the two-sign quadratic loss. The lower quartet-density gain is weaker than the raw (d^2V) bound but the stated (d^3V) lower bound is valid for fixed (0<d<1). No concrete counterexample was found. The contour estimate remains conditional on the cited imaginary-link and thermal-chart bounds, and on the coefficient-law treatment of nonzero sectors.

## Full scope

The two notes conditionally establish original-normalization pressure and coefficient-contour estimates at the stated finite thermal grid, with explicit real/complex mass matching and physical-source contour costs. They do not independently prove the cited rectangle/reflection theorem, the uniform thermal grid and coefficient laws, unrestricted massless source normalization, induced interactions, continuum/volume reconstruction, supersymmetry restoration, or the supercharge/vacuum milestones. The future `overlap_corner_transfer_dec19.md` step is not used in this audit.

## Verdict

**Conditionally acceptable as a corrected pressure and complex-coefficient technical package; no concrete sign, mass-matching, sector, inverse-trace, or power contradiction found.** The explicit joint rectangle construction and opposite-sign lower integral are now correctly stated. Remaining results are conditional on the cited rectangle, thermal-grid, coefficient-law, imaginary-shift, and source-contour inputs. No score change follows from this commit.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
