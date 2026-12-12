# Independent review: complete second local mass response

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/majorana`. Proof and checker author: ChatGPT GPT-6 Astra Pro,
`/root/overlap`. Date: 11 December 2026, Asia/Shanghai.
This is a distinct internal AI review. It is neither external human
refereeing nor a review by a different model family.

Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Issue: [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Reviewed proof: [second_local_mass_response.md](second_local_mass_response.md).
Its Git blob is `11fdf83a2ae97ac742dc9dc6351050ee90c61cc3` and SHA-256 is
`b849ab34dd50e45d11f803fbc0f5aacadcc125fc1393b8cb7ced7e2e9e6f7a59`.

## 1. Decision and exact scope

The bounded result is accepted: equations (16)--(17) give the complete
second local mass response of the stated conditional first-block endpoint
comparison, including its first two coupling derivatives. The domain is
the original intrinsic coarse domain `theta(B)<=theta_0/2`, coarse periods
at least nine, fixed `k>=4`, retained radius `h_chi=2`, and the original
source/gauge derivative budgets through order `k+2`. The mass derivatives
are at zero. The positive radii `rho,r_g` are fixed before varying volume
or coupling.

I read the complete first-mass predecessor and checked the new argument
against the physical local-spurion source, C04 source polynomial, guarded
finite networks, fixed-order real coarse jets, compact input stability,
even-coupling remainder and terminal calibration. The first-mass
predecessor explicitly distinguishes its fixed-score auxiliary exponential
from the true higher mass derivatives. The present proof supplies the
additional matrix and score terms required to make that distinction.

The source audit independently passed all 42 byte checks for the 14
immutable inputs. Historical C04/network/real-jet files are correctly
pinned at their historical commit and are not asserted to be paths on
the current main tree. The donor file retains the literal full
half-overlap definition and its full Ginsparg--Wilson identity; its
restricted-column lemma is not used. This review checks the incremental
result against the cited suppliers; it is not a fresh proof of every
earlier construction theorem.

## 2. The physical local mass Hessian

For the original family

\[
D_m=m+(1-m)^{1/2}D(1-m)^{1/2},
\]

the mixed second derivative of each square root is
`-dot m_1 dot m_2/4`. Its two occurrences give the two negative endpoint
terms in (2), while the product of first derivatives gives the two
positive terms with masses on opposite sides of `D`. The complete
second derivative therefore vanishes for constant directions and is
generally nonzero for independent local directions. Scalar mass
multiplication commutes with `C_f`; no commutation with `D` or `G` is
required.

Differentiating `L_m G_m=1` twice gives the two ordered products in
`d^2 G_m` and the indispensable negative `G d^2D_m G` term. The second
logarithmic Pfaffian derivative has precisely the trace of `G d^2D_m`
minus the trace of the ordered product of two first variations, with
the Majorana coefficient one half. Trace cyclicity supplies symmetry
in the two directions. All three Schur/source Hessians then follow by
differentiating their original matrices, with the factors `-3`,
`sqrt(3)` and `C_f^{-1}` unchanged.

The displayed numerical constants are exact:

\[
8\,156^3+156^2=30395664,
\qquad 3(8\,156^3+156^2)=91186992,
\]
\[
6(156+4\,156^2)=585000.
\]

The last coefficient uses all twelve spinor/colour coordinates per fine
site. Its extensive operator bound is explicitly separated from the
later rooted estimate. The inherited simultaneous mass tube
`sup_x|m(x)|<=1/1248` and inverse bound `312` justify the ordered
matrix derivatives on all original physical tuples, including those
where the unlifted physical matrix has zero modes.

## 3. Connected terms and complete source contacts

The derivative of a connected bracket is the sum of the brackets with
each differentiated argument and the bracket with the new logarithmic
Pfaffian score. Applying this identity twice gives exactly the six
series in (6): the second score, the two first scores, the second source
exponent, both first-score/first-source products, and the two first-source
derivatives. The complete source exponent contains the retained,
mixed and two-original-source blocks. Its positive Grassmann degree
makes the displayed series terminate in the finite exterior algebra.

The source-free scalar is exactly (7), including the covariance of the
two first scores. In particular a fixed first-score exponential would
omit the second score and would not compute this Hessian.

For the doubled-field dictionary, differentiating the original
rescaling and pair contact gives every term in (9). The product of the
two Euler operators contains one contribution to the second derivative
of an individual source row; the additional single Euler term supplies
the rest, producing the required `3/4` row coefficient. The second pair
contact has coefficient `-1` multiplying
`eta^T C_f^{-1} dot m_1 dot m_2 eta`; the product of first pair contacts
has coefficient `1/4`. Both are needed, including coincident marks.
The stated convention that Euler operators act only on their displayed
right-hand factors fixes the Grassmann ordering unambiguously.

These are identities of the unnormalized finite source polynomial.
Restoring the inverse source dictionary returns the same original
polynomial before any vacuum division. Saturated coefficients on
physical vacuum-zero configurations are consequently retained.

## 4. Rooted networks and the complete primitive budget

The actual finite-network product rule gives the coefficients
`6,4,2,1` in (11): there are three inverse positions and two first-mass
positions in each ordered length-five product, followed by two inverse
positions and one second-mass position in the length-three product.
The trace coefficient is six, and the actual 81 fine sites in a coarse
cell turn it into 486. Both mass marks are on endpoints of the same
complete network; coincident marks do not create an additional volume
sum. The sum over their positions occurs before the supremum over the
fixed physical root.

The first and second source networks retain the actual `Q`, `Q^sharp`,
charge matrices and original rows. Their mass factors do not remove
any row or spinor coordinate. The finite word-position increase and
concatenations are controlled by the geometric derivative in (13).
Stationary and whitening responses use the source's path-anchored
real-jet bounds. Smooth finite guards agree with the physical matrix
entries near every admitted tuple; no complex continuation of the
physical smooth gauge collar is assumed.

The proof uses the factorial-normalized Taylor coefficient convention
of the original real-jet norm. Ordinary Taylor convolution is
submultiplicative. The additional mass envelope includes the complete
second coefficients of primitive exponentials and their products of
first coefficients, rather than only the second logarithmic exponent.
Since every additional term has one or two mass occurrences and
`rho<=1`, the choice (14) makes its complete primitive contribution
no greater than the stated `a/32`.

Mass marks add no Gaussian variables. Distributing the coarse and two
coupling derivatives leaves the Gaussian degree at most `3(k+2)`.
The inherited shared rough-precision estimate is applied to the
entire marked monomial, and the weakened rough tail is assigned to
every rough primitive. This includes an unmarked rough primitive
entered by a marked network. Original positive action factors and
vanishing collars remain in the exact integral. Thus the old compact
gas construction applies with the stated enlarged primitive budgets.

The reserve arithmetic is

\[
\frac{3}{16}+\frac1{32}+\frac1{64}
=\frac{15}{64}<\frac14.
\]

The complete gas is therefore controlled with both coupling marks.
Its evenness and the uniform dominated second derivative justify the
integral Taylor factor one half in (16). The stationary source orbit
integral, its mass derivatives and every physical scalar endpoint
factor are retained. The argument bounds their full endpoint
difference; it does not assign the `g^2` bound to a generally nonzero
stationary mass Hessian.

## 5. Double-site extraction and physical normalization

For a diagonal local mass pair the ordinary Taylor coefficient is half
the Hessian entry. For two distinct sites the ordered double sum has
two occurrences of the same Hessian entry. In both cases the complete
ordered absolute double sum is twice the ordinary quadratic Taylor
coefficient sum. With the two retained-coordinate weights this gives

\[
\frac{2!}{\rho^2h_\chi^2}\,
\frac{ag^2}{2r_g^2}
=\frac{ag^2}{4\rho^2r_g^2},
\qquad h_\chi=2.
\]

The first and second coupling derivatives have exactly the corresponding
coefficients `a|g|/(2 rho^2 r_g^2)` and `a/(2 rho^2 r_g^2)`. There is no
extra factor from the coefficient of an ordered pair of distinct retained
Grassmann generators in the skew quadratic.

The implicit differentiation identities in (18) are correct. The
existing massless conditional coupling slope makes their denominator
nonzero at the declared calibration. These identities and estimates
do not establish a common physical mass/coupling trajectory.

Equation (19) keeps the retained Pfaffian, its mass derivatives and
the original `3^(-6V_c)` normalization. With sources, its retained
Berezin integral is the complete C04 exponential. This undivided
identity also holds on an empty coarse fiber; the conditional
logarithmic estimates are used only on their admitted positive
domain. The positive lifted fiber law is not substituted for the
original physical vacuum denominator.

## 6. Independent finite replay and acceptance boundary

I read the checker and independently ran:

```sh
python3 -I -B n1/research/joint60_20261211/overlap/check_second_local_mass_response.py --output /workspace/scratch/1aa333b67144/majorana-work/second_local_mass_review_replay.json
python3 -I -B n1/research/joint60_20261211/overlap/check_second_local_mass_sources.py --source-root /workspace/scratch/1aa333b67144/overlap-work/second-mass-inputs --output /workspace/scratch/1aa333b67144/majorana-work/second_local_mass_review_sources.json
```

The runs passed **156 exact algebra assertions** and **42 source-byte
checks**. Both independently written receipts are byte-identical to
the author's final receipts. The first replay attempts reached receipt
writing and failed because my separate output directory did not yet
exist. I created that directory and reran both commands successfully;
no author file was changed for this correction.

The algebra replay uses two complete 24-coordinate fine and
12-coordinate retained spinor/colour fixtures with four independent
original source tags. It enumerates all 32,768 even coefficients of
the retained/source algebra, retaining six local-mass Taylor
coefficients for each. There are 23 independent exterior-product
Hessian identity targets, including the complete top source word.
The normalized block identity is checked directly against the
undivided fine Berezin polynomial. Its exact grading carries the
physical `sqrt(3)` per retained coordinate; full retained integration
has precisely the factor canceled by `3^(-6)`.

The fixtures have a genuinely nonzero local second matrix derivative,
a zero constant-direction second matrix derivative, a nonzero
two-score covariance, and a saturated source surviving a physical
vacuum zero. Omitting the second matrix, second score or second pair
contact fails separate exact controls. The two-fiber fixture is
explicitly not the original interacting compact SU(2) integral;
these checks do not prove the analytic uniformity theorem. I also
independently evaluated eight exact arithmetic assertions for the
operator constants, root incidence, primitive reserve and Hessian
extraction factors.

The algebra checker SHA-256 is
`47ed0aa45d92e4129f7a8d287d109bd41f1b030d6267c7ce28aa6a3106456262`.
The source-manifest SHA-256 is
`3ac16885c80380ebb259457cd2c395d3e9fe0e350ffbbefa31c757be7d200303`.
The algebra receipt SHA-256 is
`08371ca9bb397a00028c9e12343a3f39f3c9a8820dcc5cb9e0935f6ec74f2051`;
the source receipt SHA-256 is
`ce48b043e6ef4f055b61d31cd971534a06d40a4012c5cf1c539aee9f41ff59f7`.

The accepted result remains conditional first-block progress. The
full physical coarse complement, original-vacuum-relative integration,
nonzero Ward-mass response, later-output admission and continuum
supercharge construction are not supplied. B08.5, C15 and C16 keep
their existing incomplete statuses and existing grades. No scientific
score change is certified by this review.
