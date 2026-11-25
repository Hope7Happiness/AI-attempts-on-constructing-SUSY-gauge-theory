# Independent AI review of curved compact marginal moments

**24 November 2026. Reviewer: GPT-6 Astra Pro, compact agent
`/root/stage35_compact_covariance`, operated by Li Botao.**

Reviewed:
[`curved_compact_marginals.md`](curved_compact_marginals.md), after its
finite-torus terminal replacement was made explicit. This is a separately
attributed AI review of a bounded theorem, not external human refereeing.

## Verdict

**Pass for the complete positive fine-lifted law and its stated common
parameter domain.** The simultaneous moments and marginal tails are uniform
over the intrinsically small-curvature coarse fields, their holonomies,
all compatible rectangular finite tori, and the stated bare-mass interval.
The result supplies an input to the replica construction. It is not by
itself a connected interaction estimate or a physical source-free gauge
marginal theorem.

## Primary theorem and uniform-family adaptation

I read the author-hosted primary text of Ruelle's
[1976 theorem](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B47%5D.pdf),
including Theorem 2.2 and its Appendix. I also inspected the geometric
lemmas and Proposition 2.1 in the referenced
[1970 paper](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B28%5D.pdf).

The replacements use common lower bounds on bounded-region integrals
and common Gaussian integral bounds. Different site measures cause no
change after taking those uniform constants. Translation in the proof
only moves the selected root. Its geometric bounds use shell sums and
ratios of neighboring ball volumes. Periodic balls have the required
upper bounds from the cover. At saturation a separate whole-volume
replacement is necessary, as now supplied in the reviewed note.

In particular, one must choose the initial large-ball threshold high
enough that the terminal event implies the stated energy-per-volume
threshold. The uniform ratio of the last partial ball to the full ball
is included in this choice. This introduces one fixed constant, not a
period-dependent one.

For the terminal estimate, use the notation of the reviewed section:
`epsilon=(A-A*)/2`. For positive `A*`,

\[
 A\sum_x|\phi_x|^2
 \ge A^*\sum_{x\in K}|\phi_x|^2
       +\epsilon\sum_x|\phi_x|^2
       +\epsilon\sum_{x\notin K}|\phi_x|^2.
\]

The lower partition bound is `lambda_0^(|torus|)`. The last Gaussian
factor integrates to at most `max(1,M_epsilon)^(|torus|)`.
On the terminal event the middle factor is at most
`exp[-epsilon T|torus|]`. The displayed choice of `T` makes their
product at most one. Hence no infinite series over already saturated
balls, or uncharged terminal volume, remains.

No locality theorem for the dependence of the mean on the coarse field
is needed for this marginal statement. The coarse field and its actual
mean are fixed parameters of one inhomogeneous probability law. All
replacement energies use that same mean and complete fine matrix, and
all constants are uniform over the parameter family. A later connected
coarse-background norm would be a different question.

## Actual-law and numerical checks

The shifted reference measure retains the complete principal compact
domain. Its upper Gaussian moment is the product of 244 exact
three-dimensional Gaussian integrals. On the common unit cube,
`|v_e+g phi_e|<pi`; the normalized Haar density is at least
`1/(4pi^4)` per link. The resulting cube lower bound and the energy
upper coefficient give exactly the partition estimate (3).

The lower energy coefficient is the already reviewed
`1/(30672pi²)`. It applies on every subset of cells with the other
variables held at the same mean. The proof has not replaced a torus
by a matrix with modes or boundary links removed.

The local regularity accounting is conservative and valid:

\[
 2\cdot2\cdot72\cdot6+2\cdot2\cdot2\cdot8=1792<2048.
\]

Here the first factor two pays the three evaluations of a quadratic
remainder on two disjoint variable sets; the other factor two matches
the `1/2` in the regularity convention. The kernel bound comes from
the shifted full local energy, not a false global Hessian estimate
near a zero arithmetic path mean. Its zero-centered per-kernel upper
bound follows from the same three-occurrence path count as the global
bound. A specified fine site belongs to at most eight relevant kernel
cell supports.

The full fine-Pfaffian mixed Hessian gives the factor

\[
 244\cdot3072=749568,
 \qquad e^{4\lambda}e^{16\lambda}=e^{20\lambda},
\]

because fine anchor distance is at least three times the coarse
maximum-coordinate distance minus eight. Its rescaled factor `g²`
can be bounded by one on the declared rectangle. This verifies the
stated common summable regularity kernel.

Halving the stability coefficient gives `1/(61344pi²)` in the
marginal density. Halving again for the exponential moment gives
`1/(122688pi²)`, and

\[
 \frac{(122688\pi^2)^{3/2}\pi^{3/2}}{16\pi^2}
 =184032\sqrt{213}\,\pi^{5/2}.
\]

Thus the displayed `B_R`, the simultaneous link moment, and the
simultaneous link tail have the claimed constants. A specified set
of links meets at most that many cells. Selecting one of 244 witnesses
in each bad cell gives the cell bound. These are marginal statements
under the actual normalized law, without a fixed-exterior supremum.

## Source and scope audit

The actual complete fine Pfaffian is included in the scalar law from
the start. Fixed retained coefficients use the full Pfaffian Gram
bound. The stronger all-degree same-exterior source ratio can also
be used, but its reference polynomial must remain in the exterior
integral. Neither operation turns dependent bad events into independent
polymers.

The source-free **physical** marginal additionally contains the retained
coarse Pfaffian. The reviewed note does not rename the lifted law as
that physical law or divide by zero-mode coefficients. Later-scale
propagation, connected mixed-region activities, and full C12 remain
outside this pass.

## Verification record

The primary papers, new proof, inherited relative stability, Haar
formula, and exact path-incidence conventions were inspected directly.
All arithmetic above was checked algebraically. No finite simulation
or numerical matrix example was used as evidence for the uniform
analytic conclusion.
