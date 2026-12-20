# Independent technical review: overlap path tilt

Issue #305, `overlap_adjoint_20261205`, with the common gauge input used by
Issue #270.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and checker replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `43bad947b6213595f0c9b4cd7a83900e988aabb6`.

Proof blob: `540cf715bd7df4ff747ef29e3b19627b74a64ae8`.
Path-tilt checker blob: `9dc129b16f1de00e69675144e978533fbf71062a`.
Pinned checker dependency blob:
`1150a0df4d556a8b149085291cd3efd5db852f49` for
`check_overlap_reflected_pressure_dec16.py`.

The correct repository-relative replay command is:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_tilt_dec20.py
```

It produced the following receipt:

```text
{'cauchy': 24, 'chaos': 48, 'ends': 8224, 'kernel': 972,
 'mean': 48, 'meeting': 48, 'one_end': 24, 'ordered': 16,
 'symmetric': 270, 'trace': 336, 'two_ends': 24}
total 10034
```

## Gaussian path estimate

For paths of length at most `d`, with no unoriented bond repeated, the
coefficient expansion of a path average has the stated common-bond count.
The squared degree-`r` coefficient is bounded by
`(4/beta)^r E binom(|gamma intersection gamma'|,r)`. The circular complex
Gaussian moment identity gives the factor `r!`; symmetrizing `j` tensor copies
gives `(jr)!/(r!)^j <= j^(jr)`. The checker independently covers the ordered
path expansion, repeated and reversed labels, chaos moments, meeting count,
and symmetric-word bound.

The Taylor truncation order `n=ceil(32(1+|t|))`, the restriction
`d<=c beta`, and `|t|<=c beta/d` are used before the summation of the
relative Taylor errors. The displayed Gaussian quotient follows from the
zero mean of the holomorphic increment and the squared norm estimate. The
claim is scoped to the polynomial extension in complex link coordinates; it
does not assert positivity of the complex continuation itself.

## Interior gluing and Fock factor

The coherent vectors `u_X` and `v_X` have the three displayed Gaussian
inner products. The shifted Gaussian calculation gives the two interchanged
arguments and the endpoint factors `P(X)/P(Y)`. Tensoring with the same full
collar vector avoids dividing out the collar.

The Schatten comparison is applied before the final Gauss projection. The
cyclic scalar factors telescope only on the declared chain of open transfers,
with the one temporal gap reserved for the joint projection. For the pure law,
the ordered trace is nonnegative. For Wilson, the proof uses positive seam
gluing at positive mass; `Re D_W(m)>=m` and continuation from large positive
mass prevent a Pfaffian sign crossing on the stated interval. The proof does
not assume that an arbitrary product of positive matrices has a positive
trace; it invokes positivity only for the fixed Fock trace after the stated
gluing.

The disjoint-support condition for tests sharing a gap is explicit. The
resulting logarithmic moment bound retains the full `C N^3 ell` normalization
cost and the source term
`C beta^(-1) sum_i D_i t_i^2 H_i`. No cancellation of the collar or of the
remaining fiber is hidden in this step.

## Slab localization

The chord is made gauge invariant by transporting both endpoints with the
temporal products. The eight signed-coordinate union and the choice
`t_i=delta sqrt(h_i beta/D_i)` produce a linear gain in `h_i` and a quadratic
cost; the fixed small `delta` is chosen after the constants are fixed. The
large-duration case is bounded separately. Integrating the tail bound gives
the exponential moment for the weighted chord sum.

The final cell estimate uses reflected copies with disjoint common-gap
supports, a missed wall gap, and the stated even slab count. The root by
`N^4/B_0^4` removes the extensive `N^3 ell` cost under the declared bounded
power range for `B_0`; the reflection preserves the chord and path length.
The proof is for the stated pure overlap law and the positive-mass Wilson
range only, with fixed test shapes and disjointness hypotheses.

## Verdict

No defect was found in the Gaussian identity, common-bond combinatorics,
analytic restriction, endpoint ratio cancellation, positive-mass Fock gluing,
transport ordering, or slab localization. The finite receipt is independently
replayed from the two pinned sources with the repository-relative command
above.

The result is a scoped conditional path-tilt and localization estimate for
the original pure Wilson law, the collared pure overlap law, and the stated
positive-mass all-antiperiodic Wilson law. Within the declared path-length,
coefficient, disjoint-support, and slab hypotheses, the bounds are uniform
over the permitted path families; they are not a claim for arbitrary
gauge-invariant operators or an unrestricted source hierarchy. The result is
not by itself a proof of the full physical source hierarchy, critical
trajectory, continuum limit, or supersymmetry completion.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
