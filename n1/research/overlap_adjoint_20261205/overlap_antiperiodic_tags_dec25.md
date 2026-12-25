# Elementary fields and measured links on the all-antiperiodic torus, uniformly in the volume

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C18, D07.2 and D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ec9bb9bec9351cb8e80a39c450b5e7d533bb1683** with
[the transfer note](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**. Use
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[family (2)–(5)](overlap_mixed_family_dec25.md),
blob **5f0685ba0bccbb970885783c60819db6a08d3579**,
[limits §§1–4](overlap_spectrum_limits_dec25.md),
blob **2f19428dc3e6a3ba6589a983ed6b1277fa321221**,
[sewing (2)](overlap_mixed_sewing_dec25.md),
blob **0d6a9488e23f5b1585c1c9d9ba3f6696eb0f895e**,
[raw (2)](overlap_mixed_raw_dec25.md),
blob **1472d13a89cda7dab7835c9006bd6b5e504d0ebb**, and
[halves (1)–(4)](overlap_gram_halves_dec25.md),
blob **3160a46dbb76bde9616eeda32082aaef2102edee**.

The volume note bounds currents, pairs and centered auxiliary words
independently of the period. It leaves out the elementary gluino and equation
fields, the measured links and loops, the gauge averages and the raw words.
At a fixed period these already have a joint limit with the others. That limit
is a product of a contact measure and the auxiliary functional. We show that
the contact measure of data in a fixed box does not grow with the period. So
the bound, the four-space limit and time-reflection positivity extend to the
complete joint list of family §1, at a fixed observing level.

Spin is antiperiodic on all four axes throughout, as accepted by the operator.
The result is conditional on the packets cited and on their November inputs.
No grade is changed here.

## 1. The data

Fix a closed cube $K\subset\mathbb R^4$, a level $s\ge0$ and a largest measured
width $u_{\max}$. A **joint word** $T$ in $K$ consists of the following.

* **Elementary tags**, $b$ of them: equation and ordinary rows from the list of
  family §1, with their actual noise, equation corrections and shared births, at
  widths at most $u_{\max}$, and the smooth unblocked rows.
* **Gauge averages**, $g$ of them, of [widths
  (1)](overlap_division_widths_dec25.md), at fixed positive, fixed microscopic
  or shrinking widths.
* **Marks**, $p$ of them: currents and bilinears with $C^4$ profiles.
* A finite list $W$ of measured links, polygons and their products.
* A coefficient array $Y(W,A)$. It is bounded and jointly Borel in $W$ and in
  finitely many links and tags $A$ of the levels $0,\dots,s$. It takes values in
  the finite combinations of products of auxiliary slots $B_l\lambda$, $0\le
  l\le s$, centered or raw.

All shrinking widths, of tags and of averages, belong to **one countable
collection** of sequences in $N$, fixed before the selection of limits §§3–4.
That selection makes every ratio of two such widths converge, together with
the gauge means, along one sequence of cutoffs for all periods. Without it the
contact (2) of limits need not have a limit.

Every cell, path, stencil, anchor, profile and read lies in the interior of $K$,
lifted from the torus. Take the selected periods $d=3^i$ with $d\ge d_K$, where
$d_K$ exceeds $32u_{\max}$, thirty-two times every other fixed width in use, and
twice the side of $K$ enlarged by the finitely many radii used below, and so
large that the volume note applies to one fixed cell which contains $K$ and has
its faces at distance at least $Ba_0$ from it, with the buffer $B$ there. Move
the four seams off the lift of $K$ by a sign at each site. This has determinant
one and changes no adjoint link. All grids have one common origin on the lift.

Let $\omega_d(T)$ be the limit of the normalized reading at period $d$ as
$N\to\infty$ along the one subsequence of family §1. For spin antiperiodic on
all axes this limit exists by transfer §4, entries C17 and D02.2. The
renormalized marks use the birth prescribed in family §1 and raw §1. The
unmodified reading and the centered one have the same limit, by raw (2) at each
fixed period. That also removes the contacts of an equation or ordinary row with
an auxiliary slot, and of two raw auxiliary slots.

## 2. The contact measure does not depend on the period

Expand each tree row at a fixed positive width in the coordinates of family (1).
Keep every other row whole: the smooth unblocked rows, the shrinking trees, the
four- and six-run rows, the rays and the local columns. Divide each coordinate and
each whole row by its cost in family (3). Let $I$ run over the ordered lists of $b$
such normalized rows and let $Y_I$ be the coefficient, with the costs included.
An unblocked row must not be expanded in microscopic coordinates: the sum of
their costs grows like $a^{-2}$. By family (2)
$$
 \omega_d(T)=\sum_I\pm\int\mathfrak m_I(dW)\;
        \omega_d^{\rm aux}\big(\mathcal O\,Y_I(W,\cdot)\big).            \tag{1}
$$
Here $\mathcal O$ is the product of the marks, $\omega_d^{\rm aux}$ is the
functional of the volume note at level $s$, the signs are the fixed
permutation signs of family §2, and the integral over $W$ is taken last. The
finite complex measure $\mathfrak m_I$ is the measured factor of
[limits §§1–3](overlap_spectrum_limits_dec25.md): product Haar on the links of
the finest grid and on the independent representatives of the polygons, times
the coefficient of the contact exponential, times the
gauge averages, projected to $W$. We write $\mathfrak m_I$ also for its limit as
$d\to\infty$, taken in §4.

**Lemma.** For $d\ge d_K$ the measure $\mathfrak m_I$ depends on $d$ only
through the bounded means of the shrinking gauge averages and the finitely many
rounding choices of the polygons. With constants of $K$, $u_{\max}$ and the
chosen stencils only,
$$
 \|\mathfrak m_I\|\le b!\,(1+C_K)^g(1+C_K')^b A_1 .                      \tag{2}
$$
If $b$ is odd, $\mathfrak m_I=0$.

*Proof.* A contact entry between fixed widths is a sum over the intersection of
two cells, or over a common anchor or site, by the table of
[contacts §1](overlap_spectrum_contacts_dec25.md). Its path lies in the larger
of the two cells. Between shrinking tags it is limits (2),
$\lambda^4\int f_i^TC^{-1}f_{j}$, where $\lambda$ is the limit of the ratio of
the widths. This ratio depends on $N$ only and the sequence of cutoffs is common
to all periods, so $\lambda$ does not depend on $d$. Between a shrinking and a
fixed positive width the entry is zero. The birth matrix pairs columns on common
sites with the factor $\min(u,u')/2$. The numbers $G_{ij}$ of the local columns
are means for the infinite grid, and two rays contribute the identity or zero.
So the contact exponential is a fixed function of links in the cells that meet
$K$. These cells lie on the lift, where no sign occurs. The law of finitely many
links of the finest grid under product Haar is product Haar, whatever the torus.
A fixed positive-width average is a function of such links. A fixed microscopic
one is replaced by a number that depends on the stencil and profile only. This
leaves the two exceptions named. The estimate (2) is the prefactor in family
(5). Its inputs are the orbit bound $A_1$ of
[forest (2)](overlap_division_forest_dec25.md), which is an absolute constant,
the supremum of the averages, and the counts in $K$, as in
[expanding §1](overlap_mixed_expanding_dec25.md). The contact exponential is
even. $\square$

The auxiliary functional carries all dependence on the volume. In the thermal
packets the same factorization holds, but no bound for $\omega_d^{\rm aux}$
uniform in $d$ is known.

## 3. The uniform bound

Write $Y_I$ as a finite sum of products of auxiliary rows with bounded Borel
coefficients. Let $\|Y_I\|_*$ be the infimum, over such representations, of the sum
of the products of the suprema of the row norms, each row in its own level's cell
units. This number does not refer to the period.

**Theorem 1.** There is $\kappa=\kappa(s,p,K)$ such that for all selected
$d\ge d_K$
$$
 \boxed{\displaystyle
 |\omega_d(T)|\le \kappa\,b!\,(1+C_K)^g(1+C_K')^bA_1
     \Big(\sum_I\|Y_I\|_*\Big)
     \prod_{\substack{1\le\nu\le p\\\mathrm{marks}}}\|f_\nu\|_{C^4}.}      \tag{3}
$$

*Proof.* Fix $W$ and $I$. Three remarks bring $\mathcal O\,Y_I(W,\cdot)$ to the
form of volume (7).

* *One level.* Substitute $B_l\lambda=B_{l,s}B_s\lambda$ in every slot of level
  $l<s$, on one history. Then average the **whole** word $Y_I(W,\cdot)$ over the
  draws below level $s$, at fixed links and tags of level $s$. Reads that share
  a draw are averaged together. This is the exact transfer of
  [buffer (1) and §2](overlap_gram_buffer_dec25.md). The operator norm of the
  resulting level-$s$ word is at most $\|Y_I\|_*$ everywhere, since the laws are
  probabilities and the exterior powers of $B_{l,s}$ are contractions. The
  enlarged reads stay in the cell, at distance at least $Ba_s$ from its faces,
  by the choice of $B$ there.
* *Gauge invariance.* The transferred word $Y_I(W,\cdot)$ alone need not be
  gauge invariant, because color may be carried by $W$. The marks are invariant,
  and the density of $\omega_d^{\rm aux}$ is equivariant under the rotations at
  the level-$s$ sites, by [sewing §2](overlap_mixed_sewing_dec25.md). So
  $Y_I(W,\cdot)$ may be replaced by its average over these rotations. The
  average has no larger norm.
* *Parity.* Split $Y_I(W,\cdot)$ into its even and odd parts. Each has at most
  the norm of the sum. The part for which the whole word is odd gives zero.

Now volume (7) gives $|\omega_d^{\rm aux}(\mathcal O\,Y_I(W,\cdot))|\le
\kappa\|Y_I\|_*\prod\|f_\nu\|_{C^4}$, with $\kappa$ independent of $d$ and $W$,
since the reference law of the level-$s$ links and tags is a probability. The
function of $W$ on the left is measurable by Fubini's theorem, since
$\omega_d^{\rm aux}$ has a bounded density in $A$ at each fixed $d$. Integrate
over $\mathfrak m_I$ and use (2). $\square$

The density is bounded by $e^{CV_s}$ only. This enters the measurability and not
the estimate. Equation (3) extends in the usual way:

* to rows in the norms of family (3) and (4), with the number of cells that
  meet $K$ in place of all cells, and to square-summable width sums by
  truncation. The errors are bounded by (3), so they are uniform in $d$;
* to smooth joint tests in the positions of $q$ slots, with the seminorm
  $C^{10q+2}$ of family §3. The Fourier series is taken in a box around $K$, so
  its constant does not depend on $d$.

## 4. The four-space limit

**Theorem 2.** Fix the countable collection of shrinking widths of §1 and the
subsequence of periods of volume §4. After one further extraction of periods the
following holds for every joint word $T$ of §1, in any compact cube, at any level
$s$ and any degrees:
$$
 \boxed{\displaystyle
  \lim_{d\to\infty}\ \lim_{N\to\infty}\omega_{d,N}(T)=\omega_\infty(T)
   :=\sum_I\pm\int\mathfrak m_I(dW)\,
       \omega_\infty^{\rm aux}\big(\mathcal O\,Y_I(W,\cdot)\big).}          \tag{4}
$$
The limit satisfies (3). It holds for **every** bounded Borel array $Y$. No
extraction depends on $Y$.

*Proof.* Put the means of the lemma into the diagonal, and the finitely many
rounding choices at each of the countably many grid coordinates. These are
bounded, respectively finite, so $\mathfrak m_I$ converges in variation. At
fixed $W$ volume §4 gives convergence of
$\omega_d^{\rm aux}(\mathcal O\,Y_I(W,\cdot))$ along one subsequence for all
integrable words and all $C^4$ profiles, after the averaging over rotations used
in §3. For reads of several levels the transferred word depends on $d$ through
finitely many fitted parameters. These converge in the same diagonal, and the
word converges in $L^1$, as shown there. The integrands are bounded by
$\kappa\|Y_I\|_*\prod\|f_\nu\|_{C^4}$, uniformly in $d$ and $W$. Dominated
convergence in $W$ proves (4). $\square$

Thus (4) is a functional on all fixed degrees of the joint list at once. It has
the consistency relations of family §2 between levels, under
refinement of paths, forgetting and graded permutation. They hold at each period
and pass to the limit by (3). The order of limits is cutoff first, then volume.

**One sequence.** For a countable set of elementary data one can also choose a
single sequence $N(d)$. At each period the convergence in $N$ is in variation on
the gauge and history arguments, by family (2), sewing (2) and
[density §3](overlap_mixed_density_dec25.md). So it is uniform over all arrays
$Y$ of norm one. It is also uniform for marks in a compact set of the $C^4$
topology, for example a ball of $C^5$ with support in a cube. At the $j$-th
selected period take $N$ so large that the error is at most $1/j$ for the first
$j$ elementary data whose $d_K$ is at most that period, all levels and mark
degrees at most $j$, all arrays of norm at most $j$ and all marks of $C^5$ norm
at most $j$ in the cube $[-j,j]^4$. Then (4) holds along $(d,N(d))$ as one limit
for these data. Here the cutoff is chosen after the period. No statement is made
for a cutoff that grows more slowly.

## 5. Reflection positivity with elementary fields and measured links

Let $x_4=q$ be a plane with $q\in(\mathbb Z+\tfrac12)a_0$. It is a link plane of
every level. Let $P_1,\dots,P_n$ be gauge-invariant joint words in the half
$x_4>q$, with all measured data at a positive distance from the plane, that is
whole descending trees, paths, stencils, anchors and profiles, and every gauge
argument of the coefficients. Reads of level $l$ have distance at least $Ba_l$.
The reflection $\Theta$ acts on the whole prescription as in halves §1. A
reflected corner becomes an upper corner. For $P$ in the half let
$$
 \mathcal M_+P=\sum_I\pm\int\mathfrak m_I(dW)\,\mathcal O\,Y_I(W,\cdot)
$$
be the operation of halves §2. It leaves marks and auxiliary slots, and
$\omega_d(P)=\omega_d^{\rm aux}(\mathcal M_+P)$.

**Theorem 3.** The limit $\omega_\infty((\Theta
P_i)P_j):=\lim_d\lim_N\omega_{d,N}((\Theta P_i)P_j)$ exists, and
$$
 \boxed{\displaystyle
 \omega_\infty\big((\Theta P_i)P_j\big)
   =\omega_\infty^{\rm aux}\big((\Theta\mathcal M_+P_i)\,\mathcal M_+P_j\big),
 \qquad
 \Big[\omega_\infty\big((\Theta P_i)P_j\big)\Big]_{i,j}\succeq0 .}          \tag{5}
$$

*Proof.* At a fixed period this is halves (3) and (4). The hierarchy note §5
listed the halves note, raw rows and the mixed family as **not** transferred, and
transfer §4 covers the mixed family and raw rows but not halves. We transfer
halves here, by going through the places where it uses its thermal character.

* The identity $\overline{D(U^\theta)}Sr_\theta=Sr_\theta D(U)$ with
  $S=C\gamma_4$ rests on (13)–(16) of
  [the temporal forms](sources20_temporal_forms.md). There $r_\theta$ is a real
  signed permutation. Real spatial seam signs connect equal times and are the
  same on a slice and its image, so they commute with $r_\theta$. The time seam
  is unchanged. Halves also uses (17) there, that the reflection conjugates the
  vacuum expectations. It follows from (16) for every choice of real seam signs,
  because the reflection matrix has determinant one and the number of sites is
  even.
* The polynomial $D_R$ and its bound use the plaquette collar only. Neither
  depends on the character.
* The estimates of hybrid, raw, contacts, sewing, limits and of
  [moments (2)](overlap_spectrum_moments_dec25.md) hold by transfer §4,
  including the replacement of the zero-mass pressure bound. The remaining
  steps concern disjoint supports, common vertex grids and Haar measure.
* The positivity of the auxiliary form at a fixed period is item 4 of the
  hierarchy note, for $\mu=4$.

In (3) of halves the right side contains only auxiliary slots and marks, on both
sides of the plane. It is one word of volume §4, in a cell that contains both
supports. By the lemma $\mathcal M_+P$ is the same word at every period $d\ge
d_K$, up to the constants in the diagonal. Its norm is finite by (2). So volume
§4 gives the limit in $d$ of the right side, hence of the left side. Positive
semidefinite matrices converge to positive semidefinite ones. The second
reflecting plane at $d/2$ leaves every compact set. $\square$

Since raw and centered words have the same limits, (5) also covers raw
auxiliary words, which item 4 of the hierarchy note excludes. Odd words are
included, with the phase conventions of [plane §2](overlap_gram_plane_dec25.md).
We state (5) for the time axis only. The ternary trees and the four- and six-run
paths distinguish the axes, and the exchange of axes was not carried through
the measured tower.

On words without marks and auxiliary slots whose coefficients do not read the
auxiliary links and tags $A$, the form in (5) has rank one, as in halves §3. In
general its null space is the inverse image under $\mathcal M_+$
of the null space of the auxiliary form. So the elementary fields and measured
links add **no state of their own** to this limit. They carry contacts only. Any
interaction in the four-space functional must be found in $\omega_\infty^{\rm
aux}$.

## 6. What this gives and what it does not

For spin antiperiodic on all axes, and conditional on the inputs named above:

* **C18.** The second clause asks that normalized source functionals inherit "the
  stated uniform bounds" after all integrations, and the third excludes
  exponential volume losses. Theorem 1 gives such bounds in the volume for the
  cutoff limits of the joint list, at a fixed observing level.
* **D10.2.** Theorem 2 is the four-space limit of the joint list with its order
  of limits. Its estimates use fixed smooth seminorms and do not depend on the
  volume. The clause "at fixed renormalization scale" needs the three conditions
  of [the local Ward note §4](overlap_antiperiodic_ward_dec25.md), with $x_*$
  taken in its smaller set of full measure.
* **D07.2.** Theorem 3 passes reflection positivity to the same functional, with
  contacts and odd words, on the time axis, at a positive margin and with the
  buffers. Zero-mode-saturated coefficients are part of it: the polynomial is
  undivided on every rank, by
  [saturation §1](overlap_mixed_saturation_dec25.md) and raw §1.

It does **not** give the following.

* Any statement for thermal spin.
* A bound uniform in $d$ at cutoffs below the onset $N(d)$. The onsets of the
  packets depend on the period.
* Uniformity as the observing level $s\to\infty$, or in the number of marks.
* Local composites beyond the 24 currents, the six pairs and
  gauge-invariant functions of the listed links at fixed resolution.
* Center flux sectors other than the trivial one.
* Uniqueness of the limit, clustering, rotation invariance, or a lower bound
  that excludes a trivial or Gaussian $\omega_\infty^{\rm aux}$.
* A completed gate. The map still declares periodic space. Whether the list
  of family §1 is the full list required by C18 and D10.2 is a question for a
  scope review.

## 7. Finite check

    python3 -I -B -W error check_overlap_antiperiodic_tags_dec25.py

The [checker](check_overlap_antiperiodic_tags_dec25.py) uses random adjoint
links.

* It compares the mixed and birth matrices of nested trees on two tori of
  different size with the same data on a box that the seams of the smaller
  one cut. It compares both with the formula that uses only the path between the
  corners and the factor $a(\min(h,h')-1)/2$. Two nested widths are tested in four
  dimensions and three in two dimensions. Seam signs cancel in these entries
  because cells do not cross seams, so this part cannot detect a wrong seam sign.
* It reflects whole prescriptions on every axis. The images have upper corners,
  both matrices go to minus their complex conjugates, and entries between the two
  halves are zero. These relations hold for other spin matrices than $C\gamma_\mu$
  too, so this part does not test the choice of that matrix.
* It tests $\overline{D(U^\theta)}Sr_\theta=Sr_\theta D(U)$ with $S=C\gamma_\mu$
  for the half overlap on every axis, with all seam signs, on small lattices.
  The same relation holds for the Wilson kernel, from which it follows.
* It tests that order reversal and the pair sign give complex conjugation, and
  the factorization of a word on two halves.

No interacting integral, no limit and no uniform estimate is tested.

## 8. Review

A separate agent of the same model family as the author read this note against its
sources and found no blocking error. It found one wrong statement, on the rank
in §5, where the coefficients may read $A$. It asked for the hypotheses on
shrinking widths and on $d_K$ in §1, for the separate treatment of whole rows in
(1), for the averaging of whole words in §3, for (17) in §5 and for the
restrictions now stated in §6. All are included above. It ran 41 changes of its
own on the checker. Twelve were not caught: two are the seam signs, seven leave a
true identity, and three led to two added assertions and to the remark on the
spin matrix. It did not check the November sources or re-prove the cited
packets.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
