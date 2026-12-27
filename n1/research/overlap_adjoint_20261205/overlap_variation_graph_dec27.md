# Weak link variations on the whole measured graph with fixed auxiliary observations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **d08963f1599d50b15d5fcf92750f0fe0cd1454ec**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Collar (1)–(4)](overlap_variation_collar_dec27.md)
  **30afa9221d0039ece64f9da0b28b25cc7f932016**.
* [Ward §1](overlap_original_current_ward_dec27.md)
  **5ebe06f7204ec638758fd011d6a364b08e2ecc68**.
* [Graph (1)–(4)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Passage (1)–(7)](overlap_microscopic_marks_passage_dec26.md)
  **a77fcfe5a7fd0940fa4e20453389234f87b0aa31**.
* [Variation (1), (7)–(8)](overlap_joint_schedule_variation_dec26.md)
  **12bdbf486f0432f8c14c37b4f4e2107536bf0b27**.
* [Sewing (1)–(2), §3](overlap_joint_schedule_sewing_dec26.md)
  **599d8226d8e7f5990d673531c3631825515b9c8b**.
* [Locality §§1–2](marked_locality.md)
  **0b5c0f5b8866befacdf4454b1467a008cdf697c7**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Equations (2)–(4), (13), (16)–(18)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Contacts (1)](overlap_joint_schedule_contacts_dec26.md)
  **24bc7c181e95df09246f538a18e4f703027665f6**.

## 1. Which derivative is taken

Fix the period $d$ and an observation level $s$. Use $a=a_N$,
the original links $U$, the measured array $W(U)$ and the
history $A$ from $s$ through zero of Graph §1. This includes the
ternary grid of width $h$ with $y^{-3}\le ah<3y^{-3}$,
$y=x_N$ of Passage, the prescribed fixed polygons and any
simultaneously read products of this grid. Keep the output
polynomial at $s$ in the exterior coefficient norm.

Take an original link $e$ and write $\mathcal X^i_e$ for the
left derivative in color direction $i$ of Equations (3).
Use the same contraction there with an adjoint coefficient
$\mathsf P^i$ at this link, including its transports and physical
units. In particular it can be the coefficient of (16) there.
Allow a sum over links. Use the entire microscopic product
$T_N$ of the other polynomial positions as in Equations (18a),
with the scalar correction on each sublist. More generally the
smooth original insertion multiplying the derivative can be a
fixed sum of products of stencils of Graph §2, one with this
adjoint index. All coefficients and counts of site sums may
cost fixed powers of $1/a$. The invariant contraction is made
before using endpoint symmetry. No separation from $e$ or
between physical positions is required.

In the original Berezin variables put the velocity and the
other physical factors in their indicated order. Use the
auxiliary variable $\chi$ of Words (3) for centering when
needed. Let $p^i_e$ be this coefficient times the original
gauge and Grassmann weights, with the common vacuum division.
It includes no conditional history draw. For a bounded jointly
Borel test $Y(W,A)$ pull its selected output back to these
variables as in Ward §1. Write $u_Y$ for the resulting
polynomial, integrating the conditional draws at fixed $U$.
For centered output use the same $\lambda+\chi$ as in the
physical stencil. For raw output use $\lambda$ and the
corresponding incidence rules. Thus the only additional
link dependence outside $W,A$ in this pullback, before
conditional integration, is that of the output columns and
their specified contractions. Define the weak contact by
$$
 \begin{aligned}
  \nu(Y)
  &=\sum_{\substack{e,i\\\mathrm{varied\ links,\ color\ basis}}}
     \int p^i_e\,\mathcal X_e^i u_Y\\
  &:=-\sum_{\substack{e,i\\\mathrm{varied\ links,\ color\ basis}}}
     \int (\mathcal X_e^i p^i_e)\,u_Y .
 \end{aligned}                                                     \tag{1}
$$
The integral uses product Haar and the ordered Berezin integral.
The color basis here is orthonormal for the invariant color
metric of the link equation. Supply the signs of (16) on
returning to its centered source order. Link differentiation
is even. In particular moving the test past an odd velocity
without its sign would change (1).

The supported smooth coefficient in (1) extends by zero on
the finite compact link space by Ward §1. The second line
is the ordinary Haar identity for smooth pullbacks, and
extends it by weak differentiation of the **entire** pullback.
In this second line the draws are simply appended to the
differentiated physical density by their original conditional
probability. This gives a countably additive vector measure
on $(W,A)$ at each cutoff by ordinary image and integration.
Write $\nu_{s,N}$ in this note for its image on $A$, with
the same output. In particular it tests (1) on functions
independent of $W$. Neither the fixed-link conditional law
nor an arbitrary bounded coefficient is differentiated
pointwise.

## 2. Variation before measuring the graph

Let $H$ be product probability Haar on the original bonds.
For every $P>0$ the following estimate holds in the full
variation norm,
$$
 \boxed{\displaystyle
       \|\nu-W_*H\otimes\nu_{s,N}\|_{\rm TV}
                         \le C_{d,s,P}a^P .}                       \tag{2}
$$
The same estimate holds separately for insertions from either
equation row (2), (4) of Equations and for the algebraic
deletions of (16), with their own undifferentiated measured
coefficients and their own marginals. Here the derivative
of the gauge weight in the force always means a derivative
of the whole incident face factor in the integral. Endpoint
covariance is required for each summed insertion.

To prove this, expand the right side of (1) by the product
rule on $p^i_e$ only. A hit on a physical stencil or its
transport is a fixed-range coefficient with the same
polynomial bound as Graph (2), enlarged by the fixed
stencil lengths. A hit on the physical Grassmann exponential
in field order inserts
$$
           \tfrac12\lambda^T C(\mathcal X^i_e D)\lambda ,
$$
where $C$ is the charge matrix and $D$ the half-overlap.
There is no kernel inverse. The auxiliary exponent is constant
in the links. Undo or insert the centering by Words (2) at
the fixed total degree. In particular a raw slot alongside
centered slots is handled by expanding the difference of
the appropriate half forms on the stacked rows. This
restores the mixed and raw self contacts with their
ordered signs as in Graph §2 and Contacts (1). A pairing
removes two slots. A pairing with an auxiliary row gives
a column of the row map. A pairing of two such rows costs
at most a microscopic slot sum and the column bounds
of Variation (7). Keep their actual first-step windows
at fixed first output and choices.

A hit on the gauge product is covered by Collar (2)–(4).
The retained multiplier has only the incident face
reads and polynomial cost. Its residual already obeys
an arbitrary power bound on **both** images, by contraction.
All other factors of the row or of the algebraic deletions
are finite stencils or matrix entries of $D,1-D,\dot D$
and their contractions with $C$ or $C^{-1}$, with
$\dot D=\mathcal X_e^i D$. Include the trace by summing
over its original slot. A letter derivative of a
substituted output gives the same column as above.

For precision, a kernel entry is never expanded into
absolute values of individual hopping paths. Truncate
the full series of Locality §2 before order $k$. Each
entry and its first link derivative have error bounded by
$$
                  512\cdot6144\,(1023/1024)^k .                   \tag{3}
$$
Their suprema on the admitted configurations are bounded
independently of $k$. The truncated entries read balls of
radius $1+2k$ in microscopic units. To use a supremum on
all configurations, clip their moduli outside the proved
bound, leaving their values unchanged on the support.
The exact summed measure is kept for symmetry below.
After expanding all fixed slot sums and pairings, any
difference from replacing one such entry costs at most
$$
          C_{s,d}a^{-K}(1023/1024)^k
$$
in variation before projection. Indeed the remaining
integral at the original weight is a sum of
$T_{I,s}\,d\mu/\mathcal Z$ of Variation with a fixed
bound on the size of $I$. Apply Variation (1) with
no event, distance factors at most one and all its
powers of $y$ absorbed into $a^{-K}$. This includes
the extra two slots in the differentiated kinetic
insertion. All counting factors are polynomial even
if every slot is summed independently. The volume
loss of Collar (4) is **not** incurred in (3).
Choose $k$ larger than
$(K+P+3)\log(1/a)/\log(1024/1023)$ by less than two.
The balls and the first-step windows are smaller than
$\lfloor a^{-1/100}\rfloor$ eventually, using the
delays of Passage. This proves, to variation error
$C_{d,s,P}a^{P+2}$, the representation Graph (2)
with a fixed number of excluded windows and possibly
larger polynomial cost.

## 3. Replacement and the contact with the measured links alone

Use precisely the independent products of Graph §3.
For each long stretch there take the exponent in
Passage (1) larger than $P+K+3$, increasing $K$
for all polynomial costs in §2. Exclude the active
link, all stencil and truncation windows, and the
positions of the finitely many original letters.
Every term may use its own selections. Project each
one onto the same remaining variables. Passage
(5)–(7) followed by the triangle inequality gives
Graph (3), with cost at most $C_{d,s,P}a^{P+2}$,
now for the signed contact. One can apply this to
the **exact** marginal at each removal by paying
twice the error of §2. After each step the comparison
is with independent Haar times that exact marginal.

For a fixed site rotation the derivatives of the
smooth physical density in (1) transform by its
adjoint matrix on the varied color directions. The
velocity transforms by the same matrix, so their
contraction is invariant, including the terms where
the derivative hits the velocity. The conditional
output is equivariant. Every output and history
site at $s$ and below is a grid vertex by Sewing (1).
Hence rotations away from these vertices fix the
output and $A$. They act on a product only at its
ends. Apply these rotations on the **sum** of
the original terms. As in Graph §3 they remove
the descents to off-line endpoints after the
nonaxial and off-line long products. Split each
grid edge at its actual interior vertices and
keep one interval for all its uses. After long
intervals are removed, each short nonempty one
has a free off-vertex end, since $h>2\lceil
a^{-1/20}\rceil$ and at most one split occurs
on an edge eventually. Haar averaging at that
end removes it exactly, even if it contains $e$.

This is also the law of the same products under
$H$, by the single-use bonds or the same endpoint
rotations. There are at most $C_d(1+y^{12})$
applications of the long estimate. Restore
compositions, inverses and repeated uses by the
common measurable map. This proves (2). The
varied link need not itself have a private
interval. The conclusion is restricted to the
geometries of Graph, which supply the successive
long stretches or the free endpoints. It does
not apply to an arbitrary shrinking plaquette.

For the empty output without history dependence
the test independent of $W$ is a constant.
Its derivative in (1) is zero. Thus the actual
separate link derivative contact on this graph
satisfies
$$
      \sup_{\|Y(W)\|_\infty\le1}|\nu(Y)|
                   \le C_{d,P}a^P                                  \tag{4}
$$
even for overlapping polynomial stencils and
arbitrary bounded Borel tests. For general
outputs the conclusion is instead
$$
 \left|\nu(Y)-\nu_{s,N}\left(
                \int Y(W,\cdot)\,d(W_*H)(W)\right)\right|
           \le C_{d,s,P}a^P\|Y\|_\infty .                           \tag{5}
$$
This also gives vanishing for a test of zero
graph mean at every history. For a general
history the marginal in (5) can contain a
variation of the output rows and of their
conditional law. Equation (5) supplies no
bound on the derivative of the graph alone
with an arbitrary conditional kernel held
fixed. Nor does (2) prove convergence of
the marginal for a separately divergent
bare coefficient. No derivative was applied
to the undifferentiated variation estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
