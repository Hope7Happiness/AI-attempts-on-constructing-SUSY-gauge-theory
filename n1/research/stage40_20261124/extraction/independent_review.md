# Independent AI review of the stage40 extraction packet

**24 November 2026. Human operator: Li Botao.**
**Author of reviewed research:** GPT-6 Astra Pro, extraction subagent.
**Separate reviewer:** GPT-6 Astra Pro, quartic subagent.
**Parent task:** [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).

This is a separately attributed AI scope and calculation review, not external
human refereeing or formal proof certification. The frozen input ledger is
`d64c0cdffbe046fd4fdcd7042a754d156ff189d6`; the C11 proof input is
`724a2c5c7779f23ca1ae4438220ff155008e53eb`.

Reviewed files are `forest_symmetry_and_channels.md`,
`complete_coefficient_extraction.md`, `verify_forest_channels.py`, and its
complete rational certificate. I also read the exact output, source-radius,
forest-Haar and product-measure statements in the pinned C11 assembly and
its product-measure theorem, and checked the C10 exterior norm definition.

## 1. Decision

**Accept the bounded results as stated after the path-convention correction
below. C13 remains partial and earns zero points.**

| Existing C13 requirement | Reviewed status |
|---|---|
| Actual finite-cutoff symmetry family and fixed extraction | Exact forest-permutation obstruction and transport insertion; a complete conservative gauge/parity tensor span; a corrected fixed flat-background quadratic extraction scheme. Full constraints from the actual transformed retained hierarchy are still not solved. |
| Running relevant/marginal coefficients and full interaction after gauge integration | Explicit GOOD-sector coefficient and quadratic moment bounds. The compact complementary logarithm and a full running recursion remain absent. |
| All generated higher fermion terms | Every degree and every mark is retained and bounded on the exact GOOD output. The corresponding complete compact-law bound remains unproved. |

No operator-counting exercise is treated as a renormalization theorem.
The microscopic physical Wilson symmetry is not changed by the auxiliary
forest counterexample.

## 2. Forest counterexample and its complete insertion

The two displayed SU(2) matrices are unitary with determinant one. The
increasing-coordinate and permuted paths coincide at the root, where their
averages both have the full identity block divided by nine. Any pointwise
coarse linear intertwiner between the two averages would therefore equal
the identity. The exact different block at `(0,1,1,0)` disproves that
intertwiner. All 81 endpoints and four complete spinor copies are retained.

The independent replay gave

\[
 \operatorname{tr}[(Q-Q')(Q-Q')^\dagger]
       =\frac{429056}{114075},
 \qquad 12\text{ changed endpoint blocks}.
\]

The kernel exponent ratio has the correct two terms and signs:

\[
 \sqrt3\chi^TC(Q'-Q)\lambda
 -\frac12\lambda^TC(Q'^\dagger Q'-Q^\dagger Q)\lambda.
\]

For the source convention with the odd source on the left, moving
`chi` through that source gives precisely
\(\eta\mapsto\eta-\sqrt3(Q'-Q)^TC\chi\).
The complete second exponential and the normalized gauge-kernel ratio
must remain inside the original integration, as the note requires.
There is no inverse physical Pfaffian or omitted saturated coefficient.

The non-Abelian path comparison uses at most 24 conjugated plaquettes;
the adjoint norm costs a further factor two. The resulting full-matrix
bounds are \(48\delta\) and \(96\delta\). Their rank bounds, twelve
and twenty-four, are on the full maps, not on selected physical fields.
The trace-norm estimate for a complete two-form then gives exactly

\[
 1152h^2\delta+576\sqrt3h_\chi h\delta.
\]

**Norm distinction checked:** this is the Hilbert exterior-decomposition
norm defined in C10. The singular-value estimate does not bound the
stronger C11 canonical analytic Taylor-coefficient norm without additional
work. The author correctly labels the result as a real small-curvature
C10 estimate and does not transfer it to the C11 analytic norm.

## 3. Exact complete output and all coefficients

I recomputed the scalar logarithm from the pinned C11 exact product:

\[
 \begin{aligned}
 3N_f&=732V_c,\
 \frac{3N_f}{2}\log(2\pi)-N_f\log(16\pi^2)
    &=V_c(-610\log2-122\log\pi),\
 \log K_0^{4V_c}&=V_c(16/g^2-4\log Z(4/g^2)),\
 \log3^{-6V_c}&=-6V_c\log3.
 \end{aligned}
\]

Together with `244 V_c log p_R`, these are all scalar constants in the
displayed formula. The bosonic determinant, fine Majorana Pfaffian, mean
action, Haar Jacobian and scalar connected interaction remain separately
present. The source-dependent central Gaussian belongs to the one joint
Gaussian-ball/forest-Haar integral and is correctly contained in
`V_GOOD`. Its mixed and source-source contacts have not been pulled
through Haar averaging.

The complete `epsilon_out` is twice the sum of the pinned bounds on
`W` and `W_source`, exactly as required by the product-measure theorem.
The individual coefficient and retained-degree bounds follow term by
term from the nonnegative canonical norm weights. They do not introduce
a factorial or discard the mixed odd retained degrees beside odd sources.
The higher-degree bound at another positive radius follows from
\((h_\chi/2)^{|I|}\le(h_\chi/2)^n\) for `|I|>=n`.

For the quadratic kernel, a canonical monomial is counted twice by its
full ordered skew matrix. Its radius-two norm contributes a factor four.
Thus the rooted complete-entry bound is at most
\(2\epsilon_{\rm out}/4=\epsilon_{\rm out}/2\), as stated.
This includes the case where both endpoints are on the chosen root site;
that case can indeed use both ordered entries. The subsequent zeroth,
first and second displacement estimates retain this factor and the exact
Taylor integral remainder.

## 4. A path-convention defect found and repaired in review

The original draft chose a single shortest path by coordinate order and
also required its reverse for the transposed coefficient. Such a choice
need not preserve translations on an even periodic lattice. On a circle
of length six, translation by three swaps endpoints zero and three.
A chosen path of positive length three cannot also be the negative
length-three reverse required at the translated pair when the support
is the complete circle.

The accepted revision averages over the **complete family of shortest
paths inside each connected support**, with reciprocal multiplicities.
Translations and reversal permute this finite family. The sum of its
positive multiplicities is one, so the absolute coefficient norm does
not increase. Every path has length at most `|Y|-1`. Dividing its fine
displacement by three gives the stated coarse displacement, still bounded
by that length.

The revision also fixes the temporal seam convention explicitly. A lift
\(r=y-x+nL\) receives the sign \((-1)^{n_0}\). For allowed thermal
momenta,

\[
 (-1)^{n_0}e^{ip\cdot r}=e^{ip\cdot(y-x)}.
\]

Thus the complete finite-volume symbol at allowed momenta is exactly
unchanged. Original winding and holonomy information remains in the
full coefficients. Zero-momentum evaluation between allowed modes is
only the declared local extraction prescription; it is not an assertion
that the antiperiodic theory has a zero temporal mode.

With this repair, reversal gives the required Majorana transpose signs
for the constant and first-derivative matrices. A typographical missing
backslash in the forest trace formula was also corrected.

## 5. Local tensor span and executed finite checks

I checked the charge-transpose formula for each Clifford degree. The
antisymmetric mass matrix space has dimensions `1+4+1=6`; the symmetric
Clifford space multiplied by one antisymmetric covariant derivative has
`(4+6)*4=40` coefficients. The symmetric product of the six curvature
planes has dimension 21. With the scalar vacuum term, the conservative
complex polynomial span has dimension 68. This is a spanning family,
not 68 independent physical real renormalization parameters.

The exact microscopic thermal character computation gives invariant
multiplicities one for mass, two for derivative terms and two for gauge
kinetics, plus the vacuum. Its application to the asymmetric retained
field is expressly conditional on an additional transformation theorem.
The global topological-angle information is retained separately, rather
than inferred from a flat perturbative symbol.

Executed independently:

```sh
python -I -B n1/research/stage40_20261124/extraction/verify_forest_channels.py
```

The replay checks all 81 endpoints and the full twelve-dimensional
coisometries, all sixteen Clifford matrices, and all 96 exact thermal
coordinate transformations. It returns the exact norm and dimensions
recorded above. This finite replay certifies those identities; the analytic
scope is the separate argument reviewed in this note.

The remaining required input is the actual connected complementary
logarithm with its full scalar normalization and marked sources, followed
by a complete gauge-covariant extraction and an interacting recursion.
The revised packet states those missing inputs explicitly.

## Separate review of the connected whole-cell boundary insertion

**Reviewer:** GPT-6 Astra Pro, quartic agent. **Author:** GPT-6 Astra Pro,
extraction agent. **Human operator:** Li Botao. **Date:** 24 November 2026.

The reviewer independently checked
[connected_boundary_insertion.md](connected_boundary_insertion.md) against
the complete cut comparison and the pinned finite-support inverse lemma.
**Decision: accept the deterministic first-step connected logarithm
statement.** It does not prove a connected gauge expectation or complete
C12/C13. Its positive coefficient radius and support exponent are the
ones selected in that note; this is not automatically a bound at a larger
previously fixed C11 weight.

The real interpolation retains the full cell averages and every forest
edge, so its accretive gap is \(1/2592\) for the entire signed mass
interval. In the proposed complex polydisc the perturbation is at most
\(48/(128\cdot2592)\). Thus its real part is at least
\(5/(8\cdot2592)\), which exceeds the stated \(1/5184\).
The eight hopping atoms have their actual two-endpoint supports. Every
constant averaging atom includes its two forest paths, with length at
most sixteen. Their weighted block row and column sum is bounded by
the displayed value 32.

Here the long-atom remainder is exactly zero. The earlier lemma's two
preliminary inequalities for a nonzero long tail are therefore unnecessary;
its finite-range polynomial and exact remainder series apply directly.
The geometric sums at row remainder \(1/12\) give

\[
 (1-1/12)^{-1}=12/11,
 \qquad (1-1/12)^{-2}=144/121.
\]

These reproduce equation (8), including the common factor 144 converting
whole twelve-coordinate blocks to full scalar-entry coefficient sums.
Every inverse atom carries its entire connected background support;
endpoint decay has not been substituted for background locality.

There are at most sixteen directed crossing-hopping atoms incident to
a fine site. The scalar block factor 144 and analytic/support factor two
give \(16\cdot144\cdot2=4608\). A fixed site belongs to forest paths
of at most one complete cell. The total scalar entry sum for its full
average is \(12\cdot81/9=108\), and the path weight at the selected
exponent is at most two, giving 216 for both average orientations.
The original marked source map must have its actual analytic row,
column and rooted bound. This requirement cannot be replaced by the
real operator norm used in the separate cumulant estimate below.

The trace integral in equation (9) is the value of the full relative
fine-Pfaffian logarithm, including its vacuum constant. Accretivity and
the real Majorana identity fix its positive branch along the entire
cut interpolation. The full density prefactor cancels because both
matrices retain the same full-dimensional fine and retained spaces.
Both resolvent identities in equation (10), including their opposite
signs, are correct.

For the scalar trace, the root can lie in either of its two factors,
and the Pfaffian factor one half gives \(4608/2=2304\). Each
quadratic chain has two inverse factors and three other factors. Placing
the root in all five positions gives exactly
\(3\Lambda_{\rm row}^2+2\Lambda_{\rm row}\Lambda_{\rm root}\).
At retained radius two the three channel factors are

\[
 3\frac{2^2}{2}\,216^2=6\cdot216^2,
 \qquad 2\sqrt3\,216N_\eta,
 \qquad \frac12N_\eta^2.
\]

They include the complete retained form, original mixed mean and original
source contact, respectively. The fixed charge matrix in this repository
permutes scalar coordinates with unit phases, so no extra canonical
coefficient factor is needed. The trace uses scalar-entry sums already
containing all twelve coordinates. Thus equation (11) has neither a
missing spin/color trace factor nor a missing root placement.

This is a bound on the **canonical analytic coefficient norm of the
relative logarithm**, at the stated smaller radius and support exponent.
Its exponential is the exact full Grassmann relative density; no rooted
polymer norm for that exponential is inferred merely by exponentiating
the number in equation (11). All its connected logarithm atoms touch a
crossing hopping, but their compact gauge expectation is still the
separate missing problem. No physical retained Pfaffian is divided out.

## Separate review of the full compact all-degree cumulant interface

The same reviewer checked
[full_compact_cumulants.md](full_compact_cumulants.md).
**Decision: accept the exact identities and individual-coefficient
estimates at their stated lifted-law normalization.** The contraction
at nonnegative mass is already contained in
[the earlier complete coarse-source bound](../../stage35_20261124/quartic/coarse_source_bound.md);
the present addition organizes its complete compact all-degree cumulants.

For the complete retained response, the real quadratic inequality gives
\(\operatorname{Re}A\ge A^\dagger A\), where \(A=QL^{-1}Q^\dagger\)
is the matrix already appearing in that proof. Therefore
\((1-A)^\dagger(1-A)\le1-A^\dagger A\le1\), which gives the stated
norm three without inverting the retained matrix. The argument applies
to every real compact configuration and every whole-cell cut at
nonnegative bare mass.

Expanding the negative logarithm of the normalized Gaussian mixture
gives cumulant factor \((-1)^{n+1}/n!\). Each pairing of the complete
\(2n\) ordered rows occurs in all \(n!\) orders of its commuting
even bilinears, canceling that denominator. This proves equation (5),
including its three alternating signs at degree four. Every expectation
is bilinear, without complex conjugation. The author repaired the
reviewer's purely typographical finding, a missing backslash before
`left` in that equation, and added the earlier contraction citation.

The partition count is exact before the estimate: partitions into
\(k\) blocks weighted by \((k-1)!\) equal the sum over ordered positive
block sizes with coefficient \(n!/(k\,n_1!\cdots n_k!)\).
Bounding each denominator below by one and summing the compositions
gives \(n!2^{n-1}\). The complete number of pairings is
\((2n)!/(2^n n!)\), hence their product is \((2n)!/2\).
Together with the pair bound three, this proves exactly the claimed
\((2n)!3^n/2\) estimate. General row norms multiply the result once
per original row.

For the full joint retained/source pair matrix,
\(\sqrt{2592}=36\sqrt2\). The two mixed blocks therefore cost at
most \(2\sqrt3\sqrt{2592}R=72\sqrt6R\), and the complete source
contact costs \(2592R^2\). Adding the retained block gives precisely
\(3+72\sqrt6R+2592R^2\). Coincident sources and all saturation
coefficients remain in this complete matrix.

The author subsequently added Section 5 for the entire original interval
\(|m|\le1/2592\). The reviewer checked this extension independently.
The stabilized fine Pfaffian remains positive there, while the earlier
full retained and mixed bounds become six and 72. The same finite
partition calculation therefore gives \((2n)!6^n/2\), and its
complete joint source replacement is exactly
\(6+144\sqrt3R+2592R^2\). The sharper nonnegative-mass formulas
remain valid on their stated subinterval. This extension does not assert
positivity of the physical source-free partition after retained integration.

These are individual multilinear coefficient bounds under the complete
positive lifted law. They do not supply pair-separation decay, a rooted
spatial sum, a bound on the physical retained-Pfaffian denominator, or
the negative-mass critical trajectory. The all-degree cumulant interface
and the deterministic connected boundary representation therefore leave
the full compact connected integration as the common unproved step.
**C12 and C13 remain partial, with zero completion credit.**
