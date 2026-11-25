# Independent AI review of the complete compact quartic packet

**24 November 2026. Reviewer: GPT-6 Astra Pro, extraction agent.**
Human operator: **Li Botao**. The author of the reviewed quartic proof and
the first two finite programs is the separately operating quartic agent.
This is a separately attributed AI review, not external human refereeing
or formal proof certification.

Input proof pin: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
Parent task: [Issue #27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).

## 1. Acceptance decision

I accept the following bounded statements of
[`actual_compact_quartic.md`](actual_compact_quartic.md):

1. The exact full fourth-degree density and negative-logarithm coefficients
   under the **actual averaged-kernel lifted law**, with all physical source
   factors and the separate source-free physical Pfaffian explicitly kept.
2. Its equality to the complete gauge-exchange coefficient in the fixed-volume
   limit `g downarrow 0`, using the new full compact coercivity estimate.
3. The volume-independent rooted bound for that leading coefficient only.
4. The complete rational finite-torus catalog, all 495 coefficients, including
   the nonzero coefficient `-3395/6561` and all three color Ward identities.
5. The improved first-step gap `1/3408`, its complete inverse locality, and
   the separate all-depth **free-reference** gap `1/64752`.

**C07 remains partial.** Its second acceptance clause requires a rooted
bound for the actual complete finite-coupling compact covariance, including
separation of the two response pairs and the full background domain. The
proof supplies this bound for the leading Gaussian coefficient and supplies
the complete finite-coupling coefficient identity, but it has not bounded
their difference in that norm. No additional milestone credit follows.

## 2. Normalization, signs, and field scope

The scalar factor in the gauge law is exactly the complete oriented
`Pf(CL)/Pf(C)`, multiplied by every normalized averaged gauge kernel and the
original Wilson factor. This is the lifted law of the retained-density
coefficient. The retained physical factor `Pf(CD')/Pf(C)` appears explicitly
in the source-free physical conditional functional, and is not silently
absorbed into the different covariance used for that coefficient.

For the quadratic two-form in the exponent, the coefficient of four
ordered odd variables in its square has signs `+,-,+`. The factor one half
in the logarithmic cumulant cancels the two orders of the even two-forms;
the **negative** logarithm therefore has signs `-,+,-`, exactly as equations
(5) and (11). The contraction is bilinear, without complex conjugation.
Both the modular and rational programs implement that bilinear contraction.

The derivative `3 Q G (partial D_W) G Q^dagger` follows by differentiating
the exact inverse in the chart where the complete forest average is
constant. Its two hopping endpoints have the opposing Wilson signs shown
in equation (10). The temporal antiperiodic seam sign is present on both
endpoints. Reversing all Pauli generators changes both response factors,
so it leaves the complete quartic unchanged.

The rational reconstruction is accepted only after exact integer residuals
of the original real and imaginary fermion equations and gauge equations
vanish. The author also verifies invertibility modulo primes. Thus this
is not an unproved denominator reconstruction from agreement at two primes.
The use of identical flat color blocks in a linear solve is exact:
all three generators and all twelve retained coordinates are restored in
the exterior polynomial. All 495 alternating coefficients are retained.

## 3. The full compact limit and its precise limitation

The compact proof retains the actual normalizer `Z(4t/g^2)`. Its logarithmic
derivative tends to one at large argument. Combining its exact contribution
with the numerator cancels the path variance and gives the Hessian
`curl^dagger curl+B_3^dagger B_3`; replacing the normalizer by its vacuum
value would produce the wrong matrix.

The newly proved whole-domain estimate is a lower bound by
`sum |u_e|^2/(1704 pi^2)` and has its matching global upper bound on the
identity-coarse fiber. After `u=g phi`, it supplies an integrable Gaussian
majorant on the entire fixed finite-dimensional fluctuation space. The
complete fine Pfaffian is continuous, strictly positive, and bounded above
and below relative to its vacuum value on that compact finite-volume
domain. Its comparison constant may depend on volume; the proof states
this dependence instead of asserting uniformity.

The exact real exponential-coordinate derivative and its Duhamel formula
bound the difference quotient of each retained quadratic coefficient by
a constant times `sum |phi_e|`. Dominated convergence therefore applies to
its product for two pairs and its mean. This proves equation (16), including
the entire compact contribution, at each fixed volume.

During review I requested that `U(g phi)_e` be explicitly written as
`exp(i g phi_e dot sigma/2)` and that derivatives away from zero be identified
as real exponential-coordinate derivatives. Those repairs are present in
the final proof. They do not change any coefficient or normalization.

The existence of a nonzero limit proves the stated nonzero finite-coupling
coefficient for sufficiently small positive `g` on that same finite torus.
It supplies neither a volume-independent threshold nor an interacting
continuum witness. The proof explicitly excludes both inferences.

## 4. Gap, locality, and the leading rooted norm

The chord-valued compact bound, before its weaker principal-coordinate
estimate, gives `H >= 1/3408`. The factor is fixed by the exact small-field
chord coefficient `1/4` and the quadratic-action coefficient `1/2`.
The complete Wilson Hessian has row/column sum at most 24 and midpoint
range one. The actual averaging square has row/column sum at most `1/9`
and range at most eleven. Thus the stated first distance moment is bounded
by `451/15<31`. Exponential conjugation with exponent `1/211296` costs
less than half the spectral gap and proves the inverse bound with prefactor
6816. These are full matrices in the actual forest coordinates.

For the repeated free family, the pinned inequality
`H_j >= (1/19) curl^dagger curl` gives the claimed `1/64752` conditional
gap. Its later kernels are not finite range; the new corollary correctly
retains their original weighted first-moment bound and strip exponent.
It does not reuse the first-step exponent for them or treat the actual
interacting output as this free family.

The leading quartic's network has five lengths connecting its four external
roots through the two complete hopping responses. Each rooted position sum
is paid by its remaining exponential. The three color directions and
three alternating pairings give the factor eighteen in equation (21),
including the inverse prefactor two. The four-spinor and three-color rows
in the multilinear norm are arbitrary complete unit vectors. This checks
the claimed leading-kernel norm; it does not bound the missing full-law
connected remainder.

## 5. An independent exact calculation of every finite coefficient

The reviewer added
[`verify_independent_quartic.py`](verify_independent_quartic.py), whose
method differs from the author's 244-by-244 gauge elimination and modular
reconstruction. It recomputes the same full finite integral as follows.

### Complete fermion source solve

At the flat one-cell vacuum the source `Q^dagger` is exactly spatially
constant. Its invariant spatially constant source family is therefore
solved by the two **three-dimensional temporal matrices**

\[
 \mathbf1-T_0^T+\frac13\mathbf1\mathbf1^T,
 \qquad
 \mathbf1-T_0+\frac13\mathbf1\mathbf1^T,
 \quad
 T_0=\begin{pmatrix}0&1&0\\0&0&1\\-1&0&0\end{pmatrix},
                                                               \tag{1}
\]

against the complete temporal source `(1,1,1)^T/9`. The right-source
solutions are exactly

\[
 \begin{pmatrix}-1/27\\1/27\\1/9\end{pmatrix},
 \qquad
 \begin{pmatrix}1/9\\1/27\\-1/27\end{pmatrix}.                \tag{2}
\]

The transposed equations interchange these solutions. They are inserted
for both spinor entries of each `gamma_0` eigenvalue and for all three
colors. This solves the full source equations on their exactly invariant
family; it does not remove a determinant factor or a fine physical field.

### Complete gauge integration in a different chart

Extend each of the complete nonforest response currents to all 324 fine
links by solving the exact tree incidence equations, starting at the
leaves. Each nonroot vertex determines its one incoming tree current;
the root equation follows from the sum of all divergences being zero.
This is the complete dual change associated with fixing the original
forest. All twenty real/imaginary spin-response currents have exactly
zero divergence.

For such a current, integrate the **full** positive quadratic form

\[
 \operatorname{curl}^{\dagger}\operatorname{curl}
 +\operatorname{grad}\operatorname{grad}^{\dagger}
 +B_3^{\dagger}B_3                                            \tag{3}
\]

on all 324 edge coordinates of each color. To see equality with the forest
calculation, write every complete field uniquely as its forest-fixed field
plus a gradient with the root parameter fixed. The gauge-invariant action
and the conserved current are independent of the latter parameters. The
added gauge quadratic can be completed in those parameters; its Gaussian
factor is source independent and cancels in the same normalized ratio.
All gauge parameters are integrated in this calculation.

On the one-cell torus, each fine link enters precisely three of the 81
averaging paths. Hence `B_3` has coefficient `1/27` on every fine link of
its orientation. The scalar form for each of the four orientations in (3)
is the complete periodic site Laplacian plus the constant matrix whose
every entry is `1/729`. The new code checks the entire 324-edge identity
with all 486 wrapped plaquettes and the actual full path counts.

The scalar inverse depends only on the number of coordinates in which two
sites differ. Its five exact entries, for zero through four differing
coordinates, are

\[
 \frac{185}{729},\quad\frac{95}{729},\quad
 \frac{163}{1458},\quad\frac{77}{729},\quad\frac{299}{2916}.
                                                               \tag{4}
\]

The complete 81-by-81 inverse identity is checked with integer residuals.
All four edge orientations, all three color generators and all spinor
responses are then contracted. The resulting **495 rational coefficients
match the author's catalog exactly**, including all 417 zeros and 78
nonzeros. Their shared SHA-256 is

`9061b94b2ba9cc217a2d6f9602f1fdf773e40be9189ee079f456edc1755b3dcd`.

The independent certificate records the first nonzero value
`[chi_0 chi_1 chi_3 chi_4] = -3395/6561`, the complete inverse identity,
the complete gauge quadratic identity and all current incidence residuals.
This independently verifies the finite coefficient. The full compact
limit still follows from the separate analytic argument in section 3.

## 6. Commands actually run

```sh
python -I -B n1/research/stage40_20261124/quartic/verify_actual_gaussian_quartic.py
python -I -B n1/research/stage40_20261124/quartic/verify_rational_quartic.py
python -I -B n1/research/stage40_20261124/quartic/verify_independent_quartic.py
```

All three passed. The first two regenerated the author's exact certificates;
the third generated
[`independent_quartic_certificate.json`](independent_quartic_certificate.json).

The accepted packet supplies a nonzero full compact finite-volume
weak-coupling quartic and explicit leading-kernel locality. The unclosed
estimate remains the full finite-coupling pair-separation bound on the
same compact law and background domain. It is not replaced by finite
coefficient agreement, global color invariance, or this review.
