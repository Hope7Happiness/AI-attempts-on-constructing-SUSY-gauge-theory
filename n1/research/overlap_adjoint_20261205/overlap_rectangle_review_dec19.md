# Independent technical review: #305 adjoint-overlap rectangle

## Scope and pin

I audited the recovered checkout `/private/tmp/codex-susy-270.zZnv9xY8/susy` at
pin `86fc0a9c3425216ed9ef8248515ef21e68d6adf2`.  The audited files are

`n1/research/overlap_adjoint_20261205/overlap_rectangle_dec19.md`
and
`n1/research/overlap_adjoint_20261205/check_overlap_rectangle_dec19.py`.

The checkout was clean and `HEAD` was exactly the requested pin.  The referenced
local inputs `gauge_weight.md`, `plaquette_low_mode_count.md`, and
`massive_vacuum_bulk.md` are present at this pin.  No checkout file was edited.

## Replay

Exact replay command:

```text
git show 86fc0a9c3425216ed9ef8248515ef21e68d6adf2:n1/research/overlap_adjoint_20261205/check_overlap_rectangle_dec19.py | python3 -I -B -
```

Output:

```text
Wilson polar and rectangle identities: 41809 exact entries passed.
```

The checker exactly tests the Euclidean Clifford relations, chirality relation,
the pair decomposition of (A^*A), the polar identities, the bivector
coefficient extraction for independent noncommuting (3\times3) rotations,
and the ordered eight-edge rectangle/product identities.  It does not test the
infinite-volume operator estimates, the support-to-curvature constants, or an
actual lattice realization of the translated shifts.

## Audit of the proof

1. **Local form and spin trace.**  The decomposition

\[
S^2=1+B+R,
\qquad
B=\sum_{i<j}(1-T_i)^*\,\mathrm{lap}_j\,(1-T_i)
\]

is algebraically correct.  On the closed support, the imported plaquette cap
gives \(\|R\|\le 6\cdot5/60=1/2\), hence (1+R\ge0) and therefore
(B\le S^2).  The congruence estimate with
\(\|(S+1)^{-1}B^{1/2}\|\le7/8\) is valid.  The coefficient
\((5/4)(7/8)^2=245/256<1) is exact.

The estimate \(\|R\psi\|_{\rm HS}\le Cw\), and the stronger traced estimate
\(|\operatorname{Tr}\psi^*R\psi|\le Cdw\), require the full spin frame.  The
single-gamma and bivector terms vanish only after the complete four-spin trace;
the first commutator retains \((1-T_i)\psi\), giving the factor (d).  This
step is correct under the stated support cap and path-counting convention.
The checker validates the Clifford and finite pair algebra, but not the
translated-path norm counting.

2. **Polar equation.**  The identity

\[
V_{\rm pol}^*(A+1)\psi=-(A^*+1)\psi+2A^*D\psi+2D^*\psi
\]

follows exactly from \(A^*V_{\rm pol}=V_{\rm pol}^*A=S\) and
\(2D=1+V_{\rm pol}\).  No gap of (D) is used.  The extraction of the
\(\gamma_i\gamma_j\) coefficient in the free-left expression is also correct:
the scalar and one-gamma terms vanish under the normalized spin trace and the
remaining coefficient is, up to sign,

\[
\mathrm{diff}_{i,\mathrm f}\mathrm{diff}_j
-\mathrm{diff}_{j,\mathrm f}\mathrm{diff}_i.
\]

3. **Operator tails.**  The free square-root series is uniformly convergent if
the imported spectral bounds \(1/\sqrt2\le S,S_{\rm f},X\le7\) are used:
the expansion parameter is at most \(127/128\).  The range-(2k) estimate and
the two-dimensional polynomial range factor make the (1\to1) series summable.
The telescoping inverse-square-root comparison gives the stated
\(C\sqrt V d\|Y\|_{\rm HS}\) bound provided the displayed local stencil
product-rule estimate is applied to both left and right factors.  This is a
sound argument, but the report suppresses the explicit constants and the
intermediate sitewise Cauchy--Schwarz inequalities.  Thus the tail statement is
analytically plausible and internally consistent, not independently certified
by the finite checker.

4. **Ordered loop restoration.**  The eight-edge algebra is correct.  For
unitary edge factors, reversing an edge uses
\(2-U-U^*=(1-U)^*(1-U)\), and expansion of an ordered product gives the
quadratic prefix remainder.  The fixed eight-edge length bounds all cross terms
by a constant times the sum of edge-square terms.  Each edge-square term is
controlled by the bond form (d^2), with bounded multiplicity; the plaquette
chord term is controlled by (w^2).  The scalar thermal phase cancels around
the closed loop.  The checker tests exactly these finite ordered identities,
including arbitrary independent signed rotations.

The remaining analytic identification is that every translated color factor in
the bivector expression is conjugated into the same base frame before applying
the eight-edge identity.  This is valid because adjoint transport and operator
norm are invariant under the relevant endpoint conjugations, but that
conjugation bookkeeping is stated rather than written out in the report.

5. **Final scaling.**  Equation (6) is an \(\ell^1\) bound of order
\(\sqrt V(d^2+\|D\psi\|_{\rm HS})\).  The coefficient extraction contributes
the (V^{-1/2}) normalization of \(\psi\), and multiplication by
\(4\sqrt V\) restores the color curl, yielding an averaged plaquette bound.
Using \(d^2\le C(\|D\psi\|_{\rm HS}^2+w^2)\) and
\(\|D\psi\|_{\rm HS}\le\sqrt{12}\) gives the stated one-sided form (1).
No lower bound, nonzero Ward signal, or mass-gap conclusion follows.

## Signed verdict

**Conditionally verified as a Wilson/adjoint-overlap localization lemma; not a
standalone fully expanded analytic proof.**  I found no algebraic contradiction
in the spin-trace coercivity, polar identity, operator-tail strategy, or ordered
loop identities, and the pinned checker passes all 41,809 exact entries.  The
unresolved proof burden is only the omitted detailed constants and endpoint
conjugation/sitewise estimates in the operator-tail and loop-restoration prose;
these are not established by the checker.  Therefore this result may supply a
necessary plaquette-curvature signal under the stated closed-support hypotheses,
but it must not be promoted to an unrestricted physical continuum or positive
Ward-signal theorem.

Signed by OpenAI GPT-5.6 Luna / Li Botao, 19 December 2026 UTC.
