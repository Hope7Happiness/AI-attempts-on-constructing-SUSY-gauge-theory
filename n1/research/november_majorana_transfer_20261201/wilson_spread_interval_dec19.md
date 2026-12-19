# Complete Wilson current products in a bounded time interval

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Use [the ordered spatial comparison](wilson_spread_slice_dec19.md)
at **562e8f0a5312dc0c31db7c1fa01e34000499d891** together
with the [product replacement](wilson_spread_algebra_dec19.md)
and [ordered contacts](wilson_spread_contacts_dec19.md).

## 1. Statement

Take the signed current products $A$ of
[the pairing series §1](wilson_spread_series_dec19.md), retaining
the full mass range, all contacts, both endpoint clovers and
all signs. The number of rows is fixed. Take **any** spatial
profiles of counting norm at most one, with no maximum-entry
condition. Suppose every row and its adjacent slices fit in
a common bounded number of slices.

Use $A_{\rm free}$ for the same spatial sums of the
[patch calculation §1](../joint65_20261211/wilson_patch_limit_dec12.md).
The gauge field in each clover divided by $g$ uses the signed
four linear face rows divided by four in each adjoint component.
Indeed the imaginary quaternion component $q^j$ in one leaf
contributes $q^j/(2g)=\sqrt\beta q^j/4$. Their one-color
covariance before the clover average is the orthogonal projection
onto the full four-dimensional periodic linear curls. Independently
the ordered gluino contractions use $D_m(1)^{-1} C^{-1}$ at the
actual thermal period and in the original charge convention.
Then
$$
                  \boxed{\sup |A-A_{\rm free}|\longrightarrow0 .}    \tag{1}
$$
The supremum includes the spatial profiles and positions, all
coincidences and the moving masses. We also allow the individual
terms with bounded spin coefficients, reversed orientations,
and the reflected words obtained by taking the Hilbert adjoint
of the marked interval. For the latter use
[two intervals §2](../joint65_20261211/wilson_two_interval_limit_dec12.md):
reverse slice order, exchange the two coherent lists, conjugate
coefficients and reverse crossing arguments with the actual
order signs. These operations keep one clover component and
one original gluino per label. Linear combinations include
the reflected readouts. The finite width bound is used only in
this note.

## 2. The differential form of the slice maps

Apply the ordered contact expansion, first fixing the positions of
the nonsingleton list. Their total absolute spatial price is bounded
by contacts (4), which uses only the square norms. Each resulting
term has on a slice the unnormalized map $L B W L$, $L=K^{1/2}$.
In the notation of contacts §§2–3,
$$
 W=(B^{-1}Y_{\rm left}B)\,
                 (B^{-1} C_{\rm remaining})\,Y_{\rm right}.
$$
Before the two outside lists are extracted all canonical rows
are in one coherent integral. Static endpoint tensors are in
the middle, with all adjoint components of exposed brackets
contracted in the indicated order. The full map intertwines
the two sector actions. In taking the differential products
inside a marked interval we may transmit the static indices
without projections, since a complete map sends invariants
to invariants, as in
[pointwise contacts (3)](../joint65_20261211/wilson_pointwise_contacts_dec12.md).

We verify that $W$ can be read as a bounded sum, in absolute
coefficient weight, of products of fixed local words and
independent odd sums of the ordered spatial comparison. At
an intermediate cut the fixed factors can have color. All
independent sums are invariant on their own.

* Each independent outside row is a matching canonical
  component times a scaled angular derivative. Conjugation of
  the left rows by $B$ acts on each factor separately, by
  [mixed moments (8)–(9)](../joint65_20261211/wilson_mixed_moments_dec12.md).
  It preserves the flat linear gauge times linear fermion form.
  An open bracket of size at least two has at least one
  $\beta^{-1/2}$ beyond a scaled derivative.
* In the middle after removing $B$ on the left, each
  annihilator becomes $F^{-1}c_iF$ and each creator remains
  $c_j^\dagger$, with all annihilators ordered before creators.
  Here $F$ is the spatial Fock density. The magnetic singleton
  and gauge-force singleton have a single such row each.
  A differentiated hop singleton has three rows including
  the matching gluino and a factor $\beta^{-1/2}$.
* To collect the three rows of that last block if separated
  in the order, interchange neighboring entries retaining both
  the signed interchange and the anticommutator. The latter
  is zero for like types and equals the corresponding entry
  of the inverse spatial Wilson matrix for unlike types by
  [joint odd blocks (1)](wilson_joint_odd_blocks_dec14.md)
  after conjugation. Its walk expansion has exponentially
  summable length weights. A contraction within an independent
  block leaves its odd parity. A contraction with a different
  block joins the two. Sum positions of every joined component
  absolutely. With two or more independent labels, a fixed
  relative displacement of a pair costs one by Cauchy–Schwarz.
  The walks specify the possible displacements up to fixed
  endpoint offsets. Equivalently at total walk length $l$
  there are only $C(1+l)^C$ choices of relative displacements
  along a spanning tree. Other profiles are bounded by one.
  With a previous fixed center as root just count the relative
  displacements. Keep all these positions fixed thereafter.
  Internal row interchanges or contractions use the same
  coefficient tensors at each translate. Every added walk
  can be kept as an ordered matrix, with the uniform
  exponential tail of mixed moments (9). The number of
  original labels here is fixed.

In particular the contraction calculation just used is on the
**uncentered** multiplication. No canonical contraction is
taken across an angular derivative. Outside and middle lists
remain in their indicated relative order. This establishes
the asserted product description, with all original permutations.
At bounded lengths there are only boundedly many tensor
components per original factor. In a contact with several
centers the factors are supported at bounded distances apart
plus the walk lengths. At the end of the interval every fixed
component has its original invariant contraction. Scalar
profile weights assigned to fixed positions are kept unchanged
in the flat calculation.

## 3. Norms before reducing the interval

Put $T=L B L$ on invariants, $\tau=Z_1^{1/N}$,
$\rho=T^N/Z_1$ and $M(W)=L B W L/\tau$, with the displayed
static input and output when present. For the **unreduced**
maps at subsequent slices keep the joint multiplication of §2
before expanding its Fock conjugations. With fixed row count
we have
$$
                    \|M(W)\|_N\le C\beta^b                           \tag{2}
$$
for a fixed $b$. Indeed contacts (3) and the deterministic
face bound cost at most a fixed power. Each outside summed
row on a spin tuple costs $C(1+\max_e l_e)/\sqrt\beta$
by [sheet contacts (3)](../joint65_20261211/wilson_sheet_contacts_dec12.md).
For a fixed angular component use the identical spin bound,
with the extra adjoint spectator of weighted rows §3.
On $\max l_e\le A\beta$ the product costs at most a fixed
power of $\beta$. Above that cutoff the one-bond bound
[static multiplicity (2)](wilson_static_multiplicity_dec14.md)
gives a relative $2N$-norm at most $C N^3 e^{-cu}$ for the
maximum shell $u$, by partitioning according to a bond attaining
it. Choose $A$ using the positive lower bound on $\beta/\log N$.
The sum against any fixed power of $1+u$ is bounded. Use
[static pairs (6)](wilson_static_pairs_dec19.md) and Hölder
on the two halves. This is (2). The proof applies to a term
of contacts after fixing its nonsingleton list and summing its
independent profiles. One need not bound each later reordering
of the middle separately in (2).

At the leading edge of the interval there is a different
estimate. If $X$ is any product of the class in §2 with
neutral output, and $N/2\le a\le N-1$, then
$$
       \|\rho^{a/N} M(X)\|_{N/(a+1)}\le C .                          \tag{3}
$$
The same norm on terms with one walk length above $H$ is
$O(e^{-\eta H})$ for some $\eta>0$. To see this write the
marked map as
$$
 \tau^{-1/2}G^\dagger\, (B^{1/2}XB^{-1/2})\,
                    G_R\tau^{-1/2},
$$
where $G$ is neutral. Transfer $\rho^{1/2}$ to the spatial
centering through $G^\dagger$ by the polar decomposition.
Use the square estimate of [spatial algebra §§1–2](wilson_spread_algebra_dec19.md)
on the entire similarity, allowing the finite output indices
before restriction. Use the two half norms and the remaining
$\rho^{a/N-1/2}$ by Hölder. The reciprocal exponents sum to
$(a+1)/N$. The static input has a fixed number of pairs.
This proves (3) also for weights from the absolute sums over
joined positions. In individual entries one can first retain
the full finite static tensor and take its components in the
square norm. No thermal power of a charged transfer was
moved through a component.

## 4. Absorbing the slices

Start with the spin seam outside the marked interval of width
$s$. In normalized units the trace starts with $\rho^{(N-s)/N}$.
The first marked map has neutral output. Retain its product
description, cutting walks in each factor at $D\log\beta$.
The tails cost $o(1)$ by (3) and (2), taking $D$ large
after the exponents on the finitely many later slices.

For a retained product $X$ let $P$ be the ordered product of
the separate kinetic replacements of spatial algebra (5).
Set $E=L^{-1} X L-L P L^{-1}$. With $Y$ the next word we have
$$
 M(X)M(Y)
   =\rho^{1/N}M(B^{-1}P B\,Y)
                 +\rho^{1/N} E\,M(Y).                              \tag{4}
$$
Indeed $M(X)=(T/\tau)L^{-1}X L$ and the remaining $L^{-1}L$
cancels before $B Y$. At the common cut $L$ acts trivially
on the open indices. Work first on smooth vectors with the
truncated product. In particular the output of $M(Y)$ lies
in the range of the left $L$, and the transformed truncated
words have polynomial growth on harmonics at fixed cutoff.
The equality thus uses no inverse of the thermal transfer.
The full contracted operators can be restricted at their
outer cuts. Intermediate projections are unnecessary by §2,
or by first contracting the invariant maps and only then
expanding in entries.

In the second term of (4) spend $1/2$ of the accumulated
neutral exponent on $E$ by spatial algebra (5), at $p=1$
there. Choose its inverse power greater than the sum of
the subsequent exponents in (2). The remaining powers and
unreduced maps use Hölder as above. The error is $o(1)$
uniformly in the terms of the absolute position estimates.
In the first term expand $Y$ as in §2. Conjugation distributes
over the product $P$. The kinetic polynomials at fixed order
cost at most a polynomial in each walk length in the
differential class. They are equivariant since they use
Casimirs on both sides. Thus the new leading word has
the same product description, on the next slice with
neutral output after contracting prior static indices.
Keep the existing length cutoffs if desired. At every step
the new orders are fixed after the previous ones, and
the estimate (3) uses the untruncated bounds on the new
class. This avoids choosing a cutoff to absorb the growth
of its own replacement order.

Repeat through the interval. The final expression
$\operatorname{Tr}(\rho^{(N-1)/N} M(W))$ is the spatial
reading of $B^{1/2}WB^{-1/2}$ by cyclicity. All length cutoffs
can be removed there by the exponential tails for the final
fixed product, since they tend to infinity. The flat input
rule of [the ordered comparison (1)](wilson_spread_slice_dec19.md)
applies. In particular each independently summed differential
factor began with one linear gauge and one linear fermion row,
or with vanishing flat expression. The separate kinetic
polynomials preserve this property by §2 of that proof.
Apply the same comparison to the fixed and contracted pieces
under their absolute sums. This proves convergence to the
flat **ordered differential calculation**. The next section
identifies it with the original smeared free calculation.

## 5. Restoring all the temporal contacts in the flat calculation

Use [patch (6)–(10)](../joint65_20261211/wilson_patch_limit_dec12.md)
on the finite spatial torus. The flat scalar kernel on a
transition is $\exp(-\|A-A'\|^2/2)$ with real bond coordinates
$A,A'$. The first endpoint derivative is $\partial_A/2$,
the second $\partial_{A'}/2$. On one color coordinate the
ordered derivatives of its log are
$$
        \frac{A'-A}{2},\quad\frac{A-A'}{2},\qquad
          \frac14\begin{pmatrix}-1&1\\1&-1\end{pmatrix}
$$
for the two first derivatives and the second derivative matrix.
There are no higher ones. The same values follow by expansion of
$\beta(q_0-1)$ at the common identity with the scaled generators.
Indeed the quadratic form is $-\|A-A'\|^2/2$ and the first
derivative on the actual transition was read via (1) of
ordered contacts. Every size-two block in that formula gives
the **negative** of the corresponding log Hessian entry,
including the two original leaf factors $\pm1/2$ outside.
Higher blocks have $\beta^{1-s/2}\to0$ for $s>2$.
Thus the full family of terms is exactly the inverse
partition formula for the Gaussian kernel. For instance on
one side two identical coordinate leaves give
$(\partial_A/2)^2/4+1/16$ on the kernel, yielding
$(A'-A)^2/16$ after division. Static endpoints take their
identity-link values in this computation.

All brackets of scaled angular derivatives vanish in the
leading algebra. Differentiations of magnetic multipliers give
the actual linear boundary and then zero. On the spatial gauge
exponent the first derivative is the linear force, the second
its derivative and higher orders vanish. Differentiations of
fermion hops vanish. These statements follow by the same
generator product as in §1 of the ordered spatial comparison.
Consequently the slice sorting is the ordinary ordered product
rule on the flat variables, with the full ordered coherent
map at $F_0$. Anticommutator terms from reorganizing that map
in §2 are kept. The flat kinetic replacement on a product is
exactly the product of the replacements by patch (8), since
the terminating Gaussian conjugation preserves products. The
coherent trace after restoring the factors is
$$
       \frac{\operatorname{Tr}
        (F_0^{N-s}C_{1,{\rm F}}\cdots C_{s,{\rm F}})}
            {\operatorname{Tr} F_0^N}
$$
with $C_{i,{\rm F}}$ the original joint insertions.
This is why we take the thermal Fock option in the ordered
spatial comparison. The trace includes all coincident canonical
terms with the original permutation signs. The operations
above can be undone at each finite $N$ in the flat calculation,
before any profile sums. Power-suppressed terms were disposed
of in the differential norms in §4, not by summing pointwise
errors in the original basis.

For the scalar factors the vacuum reading gives the
infinite-time Gaussian with periodic space, by the positive
auxiliary stiffness calculation of patch §§4–5. More explicitly
at each fixed spatial momentum the symbol under the time
integral is the full four-dimensional curl projection for all
nonzero temporal frequencies, by patch (10). This includes
the longitudinal electric sector. Taking the auxiliary stiffness
to zero at each finite spatial period is justified by the
bound one under this integral. It remains to compare to
**periodic time** in the spatial sums.

## 6. Comparing the two times by spatial operator norms

At spatial momentum $k$ and temporal frequency $\theta$, put
$u_\mu=e^{ip_\mu}-1$ with $p=(\theta,k)$ and
$|u|^2=\sum_{\mu\ {\rm axes}} |u_\mu|^2$. Off zero the
orthogonal projection on exterior products with $u$ is exterior
multiplication by $u$ followed in operator notation by the
adjoint contraction on its right, divided by $|u|^2$.
Its entries are sums of signed
$u_\mu\overline{u_\nu}/|u|^2$. At zero take the zero
projection. For fixed $k$ each real and imaginary part
of these ratios has total variation bounded independently of
$k$. The numerator and denominator are trigonometric polynomials
of degree at most one in $\theta$. Off a possible zero the
derivative numerator has degree at most two and either vanishes
identically or has at most four zeros on the circle. The
ratio is bounded by one, and the possible reassignment at
zero adds bounded variation. The same argument bounds the
variation after a bounded time phase, by the product rule for
variation. Therefore the $N$-point average differs from the
normalized integral by at most $C/N$, by summing the variation
on each mesh interval times $1/N$. Uniformly at every bounded
time lag the two gauge covariances on spatial sites differ in
operator norm by at most $C/N$ by spatial Fourier transformation.
Clover shifts and spin readouts are fixed bounded matrices.

Each time-lag free fermion kernel also has bounded spatial
operator norm. At fixed momentum use the ordered canonical
map in §1 of [joint odd blocks](wilson_joint_odd_blocks_dec14.md)
and the positive transfer $F_0$. The normalized one-row
multiplications are bounded since the spatial one-body matrix
is at least $(1+m)1$. For two distinct times the two powers
of $F_0$ after centering, in thermal units, cost one by
Schatten Hölder. At coincidence the joint two-row map has
bounded relative norm from the same source. This proof applies
to any two unit spatial rows, including conjugates.

In the independent gauge and fermion Wick expansions the
two pairings form disjoint alternating cycles. At each vertex
insert the diagonal matrix of its profile. The spatial sum
on a cycle is a trace of the ordered matrices, transposing an
edge kernel when traversing it backwards. Each diagonal has
Hilbert–Schmidt norm at most one and operator norm at most
one. Use two of the diagonals in Hilbert–Schmidt norm, and
all remaining factors in operator norm, including on cycles
of length two. Spin, color and clover labels cost a bounded
number of terms. Telescoping the covariance change on each
gauge edge now costs $C_k/N$ on the full spatial sum.
This proves (1). The same reasoning concerns the exact flat
sum, without any division by a configuration Pfaffian.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
