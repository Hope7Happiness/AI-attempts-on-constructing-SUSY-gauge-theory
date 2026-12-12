# Separate internal AI review: complete connected sources on the charge fiber

Human operator: Li Botao (李博滔). Reviewer: ChatGPT GPT-6 Astra Pro
`/root/gate_audit`. Author: ChatGPT GPT-6 Astra Pro
`/root/overlap_progress`. 12 December 2026, Asia/Shanghai.
Issue 305, adjoint overlap. Input main:
`46e4833947d6dbacaab3a176084274671ddeb27a`.

**Decision: accept the nonextensive complete-source fluctuation
estimate and the spatially summable connected quartic, at the
specified actual charge-orbit conditional scope. No gate or grade
change.**

This is a distinct internal AI analytic review, not external human
refereeing or formal verification. I checked the proof against the
original complete charge-fiber theorem, the full-collar source
envelope and its Definition E support statements, and the centered
source identity. The companion receipt binds the proof, checker,
five input blobs and actual replay.

## 1. Original probability and common-endpoint estimate

The probability retains all `2^M` original charge histories and
their actual gauge-product and unsquared lifted-Pfaffian weights.
Its single-flip odds, contraction condition and Poincare inequality
are the supplied original-measure theorem, not assumptions about an
arbitrary reweighted sector measure. The physical kernel factor
cancels only from this conditional probability. No history is
normalized by its possibly zero original massless vacuum Pfaffian.

The buffered supports include both endpoints of every changed
Wilson block and are pairwise disjoint. Each complete difference
has norm at most 26 by the two endpoint norm bounds. Equation (6)
is the endpoint resolvent identity for the sign difference and
the inverse identity for the lifted matrix. It requires neither a
path between index sectors nor a physical fine inverse.

For each fixed original history, every right resolvent vector in
that identity is the same vector for all flips. The sum of its
squared lengths on the disjoint supports is bounded by its full
squared length. The other endpoint is bounded individually by the
uniform resolvent and lifted-inverse norms. Applying the finite
Euclidean triangle inequality and then the integral triangle
inequality gives

\[
\left(\sum_i|f^T\Delta_iG_mg|^2\right)^{1/2}
\le\frac{156^2\,26}{\sqrt2}\|f\|\|g\|.
\]

I checked the factor `1/sqrt(2)` from the full two-sign resolvent
integral. Keeping the common endpoint until after summation is
essential. The proof does not move an independent supremum over
histories inside that sum, which would destroy this estimate.

## 2. Complete joint congruence and all-degree logarithm

Expanding equation (8) with `C^T=-C`, `Q_3 C=C' Q_3` and
`G_m^T C=C G_m` gives every derivative block of equation (3):
the retained block is `-3 C' Q_3 DeltaG_m Q_3^T`, the two mixed
blocks have the displayed opposite transpose signs, and the fine
contact is `DeltaG_m C^(-1)`. The rectangular row map has norm
two on the full original spaces. Its two row factors therefore
multiply the squared sensitivity bound by sixteen. Applying the
original charge Poincare factor `2 delta` yields exactly

\[
\operatorname{Var}((3)_{ab})
\le16\delta\,156^4\,26^2 f_a^2f_b^2.
\]

The rows are fixed on the charge orbit, as required. Unchanged
composed means and actual physical scaling may be included in
them. Moving rows and spectators require their own differences;
the proof explicitly excludes treating those differences as zero.

The scalar `L^2` triangle inequality for the full weighted
coefficient norm and the unordered pair sum give the second
moment bound `4 delta 156^4 26^2` times the fourth power of the
total row budget. The unconditional centered norm is below
`159/640<1/4`. The factorial inequality in section 3 gives the
exponential remainder coefficient `6/11`, its unconditional norm
at most `3/88`, and logarithm multiplier `88/85`. Their product
with that second moment is

\[
4\cdot\frac6{11}\cdot\frac{88}{85}
=\frac{192}{85}.
\]

Thus equation (13) has the stated activation factor and no factor
counting charge cubes or fine volume. The independent source-radius
bound has coefficient `48/85`; it controls the logarithm even if
the activation bound itself is numerically large. The exact mean
quadratic is removed before exponentiation. The result concerns
the entire nonquadratic logarithm at all degrees, not a quartic
replacement of the density.

## 3. Definition E and the weighted influence matrix

The input envelope supplies a scalar support sum anchored at any
fixed fine site with bound `2^5805` and rate `2^(-1153)`.
It also supplies full matrix-entry row and column majorants
`2^1198` at rate `2^(-1152)`. These are support-cardinality
statements; diameter decay alone would not justify the argument.

A mixed flip of a scalar support coefficient is zero unless that
support meets changed endpoints from both cubes. Its connected
cardinality bounds their separation. The four endpoint values
and at most `n` choices in the first changed support therefore
give the constant and exponential in equation (14). The gauge
plaquette product has no mixed difference because the changed
plaquette sets are disjoint.

The logistic derivative between two endpoint conditional logits
is at most the odds bound `delta`. Equation (15) is consequently a
symmetric nonnegative majorant of every influence. The weighted
row and column estimate uses precisely the lattice identity

\[
\left(\frac{1+t}{1-t}\right)^4-1
=\frac{8t(1+t^2)}{(1-t)^4}\le160t
\quad(0<t\le1/2).
\]

Periodic-grid distances give no larger sum than the infinite-grid
bound, and restricting to the active subset only decreases it.
The explicit conditions (16) therefore give weighted norm at
most one half. The geometric-series inverse has weighted norm
at most two. This is a matrix on classical flip labels; it does
not modify a fermion field or any retained coordinate.

The fixed-grid construction applies on all sufficiently fine
allowed tori. The note properly excludes finite initial sizes
that do not contain the chosen grid.

## 4. Localized rows and the full connected quartic

For a source block to change under a flip, its connected support
must contain both external sites and a changed endpoint. Twice
its cardinality bounds the sum of the two distances to that
endpoint. The offset of the endpoint from its grid center costs
the stated factor `exp(2^(-1152) R)`. Taking the original
entrywise row and column majorants before the block norm gives
equation (18) with constant `2^1199`. The complete spinor blocks
and both source species remain included; no extra source-space
multiplicity is silently omitted.

The reversible heat-bath covariance identity has coefficient
`p_i(1-p_i)`, with no additional factor two. Coupled updates bound
semigroup oscillations by the exponential of the influence
majorant minus identity. Integration yields equation (19), also
for the bilinear complex covariance used by Grassmann
coefficients.

The four-row logarithm coefficient is the three signed covariance
pairings in equation (20). For each pairing, a graph through its
two charge centers and the four external sites bounds the
shortest connecting graph. Paying its exponential uses half the
endpoint decay and the weighted influence inverse. The three
free external-site sums cost three lattice sums; the remaining
center sum anchored at the fixed external site costs the fourth.
The influence inverse costs two, and there are three pairings.
This gives exactly

\[
6\delta\,2^{2398}e^{2^{-1151}R}
\left(\frac{1+e^{-2^{-1154}}}{1-e^{-2^{-1154}}}\right)^{16}.
\]

The estimate holds uniformly for the full four-linear spinor
coefficient norm. It is a spatial quartic estimate alongside
the separate all-degree total-source-budget bound, not an
all-degree local activity estimate.

## 5. Executed checks and remaining physical normalization

I independently ran

```sh
python3 -I -B /workspace/scratch/807300edf870/overlap-next/check_charge_fiber_connected_sources.py --input-root /workspace/scratch/807300edf870/susy-lattice/n1/research/overlap_adjoint_20261205
```

Result: **PASS**. The replay checked five input blobs, 1152 full
congruence entries, 400 nonextensive-sensitivity controls, 81
conditional Dirichlet checks, 6561 covariance-resolvent checks,
63 geometric checks, 495 quartic
covariance identities and 4096 exact re-exponentiated connected
coefficients. Its complete explicit mixture has nonzero degrees
two, four, six and eight. It retains the stated saturation and
unblocking controls; six negative controls were detected. The
fixtures are finite algebraic checks, not physical Haar
integrations or proofs of the uniform spatial estimates.

The result uses the original product's charge-flip odds and is
therefore sensitive to relative sector weights that are not
specified by one-link conditionals alone. Nevertheless it only
controls fluctuations inside each conditioned charge orbit.
Equation (22) correctly retains the additional covariance of
orbit means. Neither that term nor the logarithm generated by
the remaining exterior integral is bounded here.

The original final massless vacuum factor, spatial all-degree
activity norm, complete next-input admission, physical output
mass identification and arbitrary-depth induction remain open.
The accepted bounded supplier changes no milestone status,
grade or score.
