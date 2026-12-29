# A short adjoint observed in one retained frame

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author, 29 December 2026 UTC.
Input [e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb).

Use the original massless SU(2) adjoint Majorana half-overlap, periodic
gauge field, four antiperiodic spin axes, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturation components and the one original signed normalization.
Keep the fitted trajectory, common selections, delays and hypotheses of
[Tree §§1–4](overlap_tree_compensation_dec29.md).
The [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, pp. 164–165,
(13.7)–(13.11), gives the coarse-to-fine response used below.
Use the order of Proposition 118.6 and Lemma 118.7 on pp. 954–955,
including the shared substitutions on the entire word.

## 1. A signed estimate

In [Variation (1)](overlap_joint_schedule_variation_dec26.md) fix
the period $d$ and a sufficiently late retained level $t$. Write
$a=a_N$, $y=x_N$, $m_s=a_s/a$ and use
$h_*=\lceil y(\log y)^{3/2}\rceil$ in fine bonds as in
[Passage (7)](overlap_joint_schedule_passage_dec26.md). Keep
the full exterior output and the history $A$ from $t$ through
zero. Write $\nu$ for the **image** of the unmarked vector
measure $\rho_t$ on these data. At the empty coordinate with
the history integrated this gives one.

Take a fixed number of even insertions, each at prescribed sites.
An insertion uses a connected union of at most $C h_*$ fine
bonds, with at most $C(1+h_*/b_N)$ balls in its connected
cover at $b_N=\lceil(\log y)^2\rceil$. It is composed of ordered
parallel transports with a bounded total multiplicity per bond,
fixed smooth stencils or the small averages' individual stencils
of [Widths (1)](overlap_division_widths_dec25.md), and at most
two original centered letters in the entire list. Use the six
derivative bounds of Widths, permitting fixed polynomial losses
in $1+y$ for the values and derivatives. Include the incidence
tests. Keep all spin transitions and ordered signs. In particular
one may take the fine contraction instead of two letters.
The sites in different insertions may coincide or be arbitrarily
far apart. All color contractions are invariant, except for the
following option on one insertion.

* It can have one adjoint at a site of $t$ embedded all the way
  up to $N$. Include that site in the support. The function with
  its slots is covariant there and invariant elsewhere.

Let $\nu'$ be the image with these insertions. In the singlet case
let $c$ be its actual empty reading integrated over $A$. In the
adjoint case set $c=0$. For these choices, uniformly in the sites,
$$
                  \|\nu'-c\nu\|_{\rm TV}
                         \le C_{t,d} a^{1/2}.                      \tag{1}
$$
The norm integrates the Hilbert norm of the output vector, with
the finite color coordinates included. The retained frames are
fixed in the test. The assertion is on $A$ after integration of
the finer arguments. Inserting an arbitrary function of the
original bonds on the left of (1) would invalidate the proof.

## 2. The open index at one step

Use the total sum over anchors of
[Local (1)–(3)](overlap_division_local_dec24.md) with the
two moments, six derivatives and fixed cover reserves of
[Restricted §2](overlap_joint_schedule_local_dec26.md).
For a connected term carrying the distinguished adjoint,
anchor at its embedded site. Its parent is the same site on
each coarser lattice down to $t$. The rotations used to pass
to the slice fix this site. On the repair frames make the change
of [Sites §2](overlap_breaking_multiple_sites_dec28.md).
The extra index thus requires no action on the tensor under
the slice changes. Under a change of the *coarse* gauge frame
it transforms by the adjoint there. This follows by changing
all the fine frames and the conditional choices together.
All connected sums, send operations and masks respect this
covariance. Group internal color indices before evaluating
a coefficient at identity. One can equivalently project each
such tensor by averaging constant frame changes with the inverse
action on its external index. The constant action preserves
the bounds and supports.

In particular the zero-slot value of such a regular coefficient
at identity is fixed under every constant rotation, hence zero.
No numerical constant can be extracted on any support carrying
this label. A first derivative at identity can be nonzero.
For $s+1\to s$ put $L=m_s/m_{s+1}$ and $j=J_{s+1}$ as in
[Step (3)–(4)](overlap_schedule_step_dec26.md).
The linear cost for a distinguished input in this norm is at most
$$
                              C_j L^{-1}.                          \tag{2}
$$
Here $C_j$ is taken before the ratio. To see this, apply the
reduction of [Columns §2](overlap_schedule_columns_dec26.md)
at the restricted orders. In all nonprincipal terms the bound
of Local §2 preceding the principal occurrence uses just the
norm, the single distinguished sum and the hits. Slot estimates
and kernel lengths are unchanged. One external tensor factor
has fixed dimension. An exceptional occurrence has its assigned
seed. A difference of masks retains its failed support and the
seed or tail gain. After delay all these linear errors, including
the wave error, cost at most $L^{-3}$ in input units.
For the principal occurrence with at least two slots,
[Inherited (2)–(3)](overlap_occupied_inherited_dec24.md)
before the moment cancellations gives at most $C_j L^{-3}$.
All increments are even. For a long zero-slot input the spare
cover gives the same bound by
$e^{-c\lceil L^{1/3}\rceil}\le C L^{-3}$.

For a short zero-slot input use the common ball and mask identity
of [Linear §2](overlap_division_linear_dec24.md). Use the frame
at the embedded site for the axial gauge. Undo the tree extension
as in [Kernels §2](overlap_order_kernels_dec26.md), keeping the
endpoint action on the adjoint. The endpoint change and its
positive derivatives cost a fixed-ratio polynomial in the
scale radius times the fine link unit on this patch. The
linear row on the coarse field and on a unit coarse direction
costs $C_j/L$ by November (13.9)–(13.11), with the anchor and
quadratic distance weight. Thus the deterministic value costs
$C_j/L$ by integration of the first differential from zero,
where the value vanishes. The interpolation and its domain
are those of Local §2. The fluctuation error at order zero
is bounded by
$C'_j(1+b_{s+1})^{C'_j}(t_{s+1}+S_{s+1}^{-1})$
in the incoming norm, with the fine link unit
$t_{s+1}=x_{s+1}^{-1/2}S_{s+1}$ and threshold $S_{s+1}$
of Step. For orders one
through six take the actual first sensitivities on the
integrand. With $k$ first sensitivities their cost is
$C_j L^{-k}$ up to this same error. A higher sensitivity,
density derivative or first-response error has the small
factor of Columns §2 directly, using the Gaussian moments there.
This uses at most six derivatives. Delay absorbs the errors
in (2). There is no use here of a zero derivative on a
noninvariant coordinate.

## 3. Passing the whole list

For a singlet retain the numerical extraction of Local §2.
Its linear bound on the remaining increment and the newly
extracted scalar is $C_jL^{-3}$ by Restricted §2. For both
types use the weaker bound $\tfrac12 L^{-3/4}$, taking the
ratios sufficiently large as in Step. The choice
$L^{1/4}\ge 2C_j$ suffices for (2) with the errors included.
Finite earlier levels can instead be included in the constant
at fixed $t$. Use the same ratios on every input. At a join
root the connected sum at the adjoint occurrence if present,
and otherwise at a specified occurrence. The total sum bound
for one factor and the hit bounds for the others of Restricted
§2 give a single-step scale polynomial times the product of
their total sums. In detail the tree rooted at the chosen
occurrence uses the sum of its weights once. Each further
occurrence uses its hit, bounded by its total sum with a
spare cover unit. Anchor moves cost a fixed power of one
plus the joined diameter. The three tree sums of Local §2
absorb the cover powers. This works also if the adjoint is
joined to a previously formed singlet. The external index
is retained in just one factor.

For the initial push use the estimate of Restricted (5)–(6)
on **individual** stencils before summing positions. A raw
two-letter tensor is a single occurrence on the indicated
cover. The extra moment is at most $C(1+h_*)^2$ and the
two raw slot costs use [Block §2](overlap_reconstruction_tied_dec27.md).
Derivatives of the transports distribute among at most
$C h_*$ occurrences. Through order six the distance and
placement loss is bounded by $C(1+h_*)^{18}$ as in Widths §2.
The raw third list of Block permits a contraction within this
term or with the other input letters. Keep the joint support
even when all its slots contract. For a failed support use
the first intersecting assignment and restore the actual
intersecting classes as in Restricted §2. There is no derivative
on that decision. A changed order of fine links on the cover
does not affect these bounds. The regular values at identity
of singlets are extracted with the mask correction of Local.
At the initial push the open-index term uses its full norm,
as in Sites §3.

For fixed degree all these first-step costs, also for any
coincident initial sublist, fit in a number with logarithm
bounded by
$$
 C'_j\big(1+h_*/b_N+\log(2+y)\big)
       + C(1+\log\log y)^3 ,
 \qquad j=J_N.
$$
This uses the path cover and Step (3), so the quotient by
$\log(1/a)$ tends to zero. No bounding box of side $h_*$
is filled. Increase this number to $Q\ge1$ by taking also
the maximum over single steps of the join costs times
$2^{b+2} b! L^{3/4}$, where $b$ is the list length. Include
the initial $L_N^{3/4}$ cost. By Step (3)–(4) still
$\log Q/\log(1/a)\to0$.

For a nonempty sublist of size $k$, its connected increment
and new numerical extraction at $s$ have combined total at most
$$
                        Q^{2k-1}m_s^{-3/4}.                        \tag{3}
$$
The first push is covered by the choice of $Q$. The linear step
uses half the bound. A partition into $l\ge2$ incoming
increments costs the product $Q^{2k-l}m_{s+1}^{-3l/4}$
before its join. Since $2k-l\le2k-2$, the spare $Q$ covers
all joins and the change of scale. Here ordered partitions
of $k$ positions are at most $k!2^{k-1}$ by cutting a
permutation into consecutive groups. If small hit balls
are used first, scale all square-zero labels down and undo
those radii on the fixed coefficient. The bounds are
multihomogeneous on each input set. No factor $Q$ is
multiplied once per level.

The extracted scalars sum geometrically since consecutive
ratios are at least three. At the stop use the complete
exponential and packing estimate of
[Means §3](overlap_shrinking_means_dec29.md) with the full
output as in Variation. Every product containing a stopped
increment has variation at most $C_{t,d}Q^{2b}m_t^{-3/4}$.
An adjoint coefficient must contain such an increment.
For a singlet the remaining numerical product multiplies
$\nu$. Testing at the empty coordinate identifies its number
with $c$ up to the same error, and $\|\nu\|_{\rm TV}\le C_{t,d}$.
Since $m_t=a_t/a$, this proves (1) at all sufficiently late
cutoffs. This argument bounds the signed image. An absolute
estimate on a single open clover at fixed original links
would not give (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
