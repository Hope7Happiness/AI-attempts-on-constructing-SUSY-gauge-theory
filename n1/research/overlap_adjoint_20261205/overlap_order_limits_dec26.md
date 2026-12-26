# Products of every prescribed finite list in a scheme of sufficient order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use §§7.1, 118.1–118.3, 123, 125–127.
All steps refer to one massless adjoint Majorana
with the four antiperiodic signs in zero center background.

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–6](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Normalization §§1–4](overlap_order_normalization_dec26.md)
  **6b5b14e9c0e6589d5c0e25181db3a5b9460f3299**.
* [Marks §§1–6](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Vacuum §§1–3](overlap_order_vacuum_dec26.md)
  **1ef67351493cd6eb3b4f2c9c4fcc570035972204**.
* [Reflection §§1–4](overlap_order_reflection_dec26.md)
  **9faaedec5696cb970fcdb082f1bddbe3b5ec9658**.
* [Fields §§1–8](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Density §§1–3](overlap_mixed_density_dec25.md)
  **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.
* [Products §§3–6](overlap_composite_products_dec25.md)
  **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**.
* [Buffer §§1–3](overlap_gram_buffer_dec25.md)
  **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**.
* [Current §§1–4](overlap_gram_current_dec25.md)
  **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**.
* [Repair §1](overlap_occupied_repair_dec24.md)
  **675aca93ccc4f06c717cfcd21657901feff34368**.
* [Hierarchy §§1–4](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Volume §§1–4](overlap_antiperiodic_volume_dec25.md)
  **d0b834d5678f515f8feec873a7cf4d8c76e14f85**.
* [Block law §1](overlap_ap_transfer_dec25.md)
  **71c4d99638ef5283b3eecc59c5b545b15e8bf93f**.

## 1. Quantifiers

**Theorem.** Assume the cited packet and
November estimates with their stated
hypotheses. Given a finite number $p\ge1$
and dimension bound $\Delta$, choose
$$
  D\ge\max(5,4+\lceil p\max(\Delta-4,0)\rceil),\qquad
  P=D-2,\quad R\ge D+1,\quad m\ge D-1,\quad J\ge\max(6,D).
$$
Use the $m$-fold fermion average of kernels
§1 and the $J$-fold gauge predictor in the
actual hierarchy, with their fixed laws.
At these choices fields (S1)–(S3) hold.
In particular the higher-order inputs in
fields §7 require no further assumption on
extending the estimates beyond $D=5$.
With the fit of normalization §4 and vacuum
§2 the products and grouped words of fields
§§5–6 obey Theorems 1–4 there.

Explicitly this includes all the invariant
polynomials of dimension at most $\Delta$
in fields (2), with derivatives, and
products through $p$ labels at arbitrary
coincidences, normalized by the readings of
fields (13)–(21) at physical length $a_0$.
For $I$ of at least two labels the highest
subtraction dimension including derivatives
on the profiles is
$$
 w_I=4+\sum_{\substack{i\in I\\\mathrm{labels}}}(\Delta_i-4),
$$
where $\Delta_i$ is the dimension of the
$i$th field. No subtraction is required
for $w_I<0$. The order of limits is cutoff
first and then period, on subsequences.
The products with buffered auxiliary
observations have the uniform bound (6)
below, with the four reflections of the
selected hierarchy. For $k\le p$ labels
on a fixed compact box one may use the
joint supremum seminorm of derivatives
through total order $(D+5)k+2$. Physical
normalization here means a specified
linear reading in the actual functional
construction. It does not assert that
the physical quotient is faithful on
every polynomial.

The thresholds for $L,h,x$ and the side,
the fit, and this first choice of sequences
are for a fixed pair $(p,\Delta)$. In
particular the quantifiers here do not
give compatibility of the fields of
different pairs. A comparison of the
microscopic sequences is a further issue.

**Inputs.** Choose $\nu$ with
$0<1-\nu\le1/(20(D+2))$. Choose the
fixed reserves of marks, the vacuum
and reflection arguments, including the
output exponents in §3 below, before
taking $L$ a sufficiently large power
of three. Use the finite caps of kernels
§§3–4, increase $h$ at fixed $L$ and
then take the delay and side of vacuum
§1. For each fixed scheme all polynomial
losses from a fixed number of moments
are paid at this stage. Kernels §§1–2
give (S1) and (S3), including restoration
of the gauge row of the November kernel.
Integration and normalization give the
unmarked part of (S2). Marks §§2–6 give
the remaining one-step inputs of fields
§§3–5 and the change-of-start estimates.
They allow fields Theorems 1–3 with the
terms in (11) of products and the scalar
prescription of fields (24). In particular
the coefficients of a subset are unchanged
on restricting the label list, by the
recursions on proper subsets. Linearity,
graded permutation and compatibility
with separated products hold at finite
cutoff, including all the coincident
terms, by marks §§2, 6 and reflection (6).
We verify the inputs from (S2) for
fields Theorem 4 next.

## 2. Fixed period

Use a grouped word with fixed finitely many
groups having at most $p$ labels each and
positive distance between distinct groups'
supports, as in fields §5. The prescription
on a set meeting two groups has no bare
term and no scalar subtraction. It agrees
with the single-group prescription whenever
both apply. Indeed every field preimage and
local scalar term on that set evaluates
derivatives of profiles at one common site.
At least one vanishes in a neighborhood
there. This works for refinements of a
grouping when distances allow them, and
then for any two groupings using their
common refinement. The linear and higher
terms of the actual transfer coincide by
induction on the label subsets. This
proves the grouping assertion of fields
Lemma 5(a) without identifying any
unevaluated preimage with zero.

Let $\mathcal H_{s,u}$ be the coefficient
density of this physical list at level $s$
before the last bra, divided by its original
vacuum, with start $u>s$. Use Haar links
and the actual reference law of the repair
tags at that level. For profiles supported
in a fixed box with unit $C^{D+1}$ norms
and fixed unit vector bounds, one has
$$
 \begin{aligned}
 \|\mathcal H_{s,u}\|_\infty&\le C_{s,d},\\
 \|\mathcal H_{s,t}-\mathcal H_{s,N}\|_\infty
                &\le C_{s,d}L^{-(t-1-s)/20}
                                      \quad(s<t<N).                \tag{1}
 \end{aligned}
$$
Constants here may also depend on the
fixed word length, box and margins and on
the scheme. For the first inequality use
vacuum (1), (9) before testing the ket.
In the regular exponential and packing
take the absolute majorant on each
assigned support. A coefficient of the
fixed label set uses only finitely many
partitions of that set. At level $s$
each nonempty factor costs at most
$V_s$ times the rooted bounds of marks §6.
The already combined scalar remainders
from levels $l\ge s$ are summable by
marks (12) and the cover gain of that
section for sets in several groups.
Below $s$ the numerical subtractions
in the input exponent are still pending.
Use their full cost
$C\sum_{0\le l<s,\ \mathrm{levels}}V_l L^{Cl}$
as in marks §6. The unmarked elements
are bounded by their full exponential
with the disjointness restrictions dropped.
This gives the first inequality in the
exterior Hilbert norm. The same calculation
with one distinguished difference uses
marks (10)–(13), with the common central
sites on the pending terms and their
finite sum. In that sum
$L^{-(t-1-l)/20}\le L^{-(t-1-s)/20}$.
The unmarked entries are identical for
these two starts. This proves (1).
For arbitrary profiles restore the product
of their norms. If a label is zero its
coefficient vanishes.

Take $u=N$. On the full transfer from
$s+1$ to $s$ all numerical subtractions
are included already and no new insertion
is made. Thus by (1) at $s+1$ and vacuum
§3 the output is relatively compact in
the square integral at each fixed $s,d$.
Apply the countable selection of density
§3 on all levels and selected periods,
label types, finite groupings, rational
support boxes and positive rational
margins. Use finite unions of such boxes
on the spin lift. Use dense vector and
$C^{D+1}$ profile sets, allowing a small
enlargement of each support preserving
the required positive distances. The
telescoping multilinear bound (1) gives
convergence for every admissible profile.
In particular the result holds in variation
on the whole history through zero by
vacuum §3 and can be paired with bounded
Borel observations jointly. The second
line of (1) gives the identical limit
at every start $t(N)\to\infty$ with
$t(N)<N$. All of this is on a single
subsequence at this fixed order.

Reflection §§3–4 now apply. A finite
reflected matrix uses a fixed number of
words and a positive minimum distance
to the planes. Each entry uses the
combined grouped word on both sides.
The comparison errors there tend to
zero by (1) and the chosen growing
start. This proves positivity at that
period, including odd words, without
the volume estimate. It is the positivity
used below for each individual filled
torus.

## 3. The sum on a filled torus

Use the cells of volume §1 with side
$\ell=3^k/2^q$, $1\le q\le5$, and
$M=d/\ell$ an even integer. Here $\ell$
denotes a length. Use the reflection
planes of that section also as the faces.
In each cell use up to $g$ groups of
at most $p$ labels. Fix margin $\delta_0>0$
from the faces and separation at least
$2\delta_0$ between distinct groups in
the cell. We may decrease the margin.
Across cells the latter bound follows
from the former. Keep the auxiliary
factor $Y$ of volume §1 with buffer $B$
from reflection §4. Fix its observing
level $s$ and take $\ell>4\max(\delta_0,Ba_s)$.
The levels of the following recursion
are indexed by $j$. Unit profile and
orientation norms suffice.

Give every label the radius
$$
 r_j=r L^{-\kappa_*\max(j,j_0)},\qquad
 \kappa_*=\max(\Delta-4,0)+4\delta,\qquad
 \delta=\frac1{40p}.                                                \tag{2}
$$
Here $j_0$ denotes the large level $s_0$
of products (14), independent of the
side exponent of the mesh. Let $g_j,q_j$
be the two rooted sums of products §5 at
exponent two, now over evaluated sets
meeting respectively one and at least two
groups, with the label-set sums inside the
supremum over roots. We prove with constants
independent of $N$ and $M$ that
$$
 \begin{aligned}
 g_j&\le C r L^{-2\delta\max(j-j_0,0)},\\
 q_j&\le C r\exp(-c_0 L^{19j/20})\quad(j\ge j_0),\qquad
 q_j\le C r\quad(j<j_0).                                           \tag{3}
 \end{aligned}
$$

For the first estimate take one additional
cover unit on output. At cover $n$
a nonzero evaluated entry must read
a descendant in each closed support of
its label set. This holds for the
derivative stencils and passes to the
full recursion by the support rule of
marks §3. For a fixed root the number of
possible cells within $C(1+n)b_j a_j$
is at most $C_\ell(1+n)^4$, including
periodic copies by overcount. Each has
at most $g$ possible groups, each with
at most $2^p-1$ nonempty subsets. The
spare exponential pays this count.
Fields (22) in one group and
$\kappa_I\le |I|(\kappa_*-2\delta)$
give the first bound for $0<r\le1$.
The input to (22) here involves just
one group, including its own numerical
preimages.

For a set $I$ meeting $m(I)\ge2$ groups
there are no numerical preimages in the
evaluated output. At large $j$ its cover
has the lower bound of marks §6 with a
constant depending on $\delta_0$ only
besides the scheme. Its traversal proof
uses one point per group and at most
one such point per enlarged ball. Hence
this bound is independent of the total
number of groups. Write $m=m(I)$ in
this paragraph and $c_0$ for the cover
constant. Passing from output exponent
four to two gives a factor
$e^{-2c_0(m-1)L^{19j/20}}$.
Raising the radii from $r_{j+1}$ to
$r_j$ costs at most $L^{2\kappa_* p(m-1)}$
since $|I|\le pm\le2p(m-1)$.
Marks (3) at the input radii gives,
for $p_j(g_{j+1}+q_{j+1})\le1/2$,
$$
 \begin{aligned}
 q_j\le \sup_{m\ge2}
 \left\{L^{2\kappa_*p(m-1)} e^{-2c_0(m-1)L^{19j/20}}\right\}
  \left[CL\,q_{j+1}+p_j(g_{j+1}+q_{j+1})^2\right].                 \tag{4}
 \end{aligned}
$$
Here $p_j$ is the positive majorant
of marks (3). The linear term uses the
whole input with the same label set and
thus only $q_{j+1}$. The product term
is the unrestricted hit bound after the
raw per-flag estimate. In particular
there is no independently chosen nearby
group for every power after this summation.

Choose $j_0$ so large that for every
$j\ge j_0$,
$$
 2\kappa_*p(j+1-j_0)\log L+\log(4(1+CL))
                       \le c_0 L^{19j/20}.                         \tag{5}
$$
This is possible since $L^{19j/20}/(1+j)$
tends to infinity. In (4) the supremum
is then at most
$e^{-c_0 L^{19j/20}}/(4(1+CL))$.
Use the claimed bound at $j+1$ with a
common constant at least that in the
first bound. Since $p_j\le P_\delta
L^{\delta j}$ for a fixed $P_\delta$,
$p_j(g_{j+1}+q_{j+1})\le C_{j_0} r$.
With $r$ sufficiently small this proves
the smallness condition and the second
bound inductively from $q_N=0$.
For $j<j_0$ the radii are constant.
Use (4) without its supremum factor,
that is, use the rough bound of marks
§3 with no exponential gain and with
the radii unchanged. These finitely
many estimates give $q_j\le C_{j_0} r$
by further decreasing $r$. This proves
(3). It also covers $N<j_0$ directly.

**One radius for all extractions.**
Use $r_{j_0}$ for every coefficient
at the end. For a cross-group scalar
or array at $j\ge j_0$ repeat (4) from
input radius $r_{j+1}$ directly to this
radius. The cost is at most
$L^{2\kappa_*p(j+1-j_0)(m-1)}$ and
(5) applies without change. The scalar
has no local subtraction. The linear
term of its estimate uses the scalar
map on the same label set and hence
still uses $q_{j+1}$. Consequently these
scalar costs over all levels are bounded by
$$
 C\sum_{\substack{0\le j<j_0\\\mathrm{levels}}}V_j+
 C\sum_{\substack{j\ge j_0\\\mathrm{levels}}}
                  V_j e^{-c_0 L^{19j/20}}\le C' d^4 .
$$
For a set within one group apply marks
(12) to the unevaluated scalar of just
that group, including its Taylor terms.
All those remainders cost at most a fixed
constant per cell by the finite number
of subsets and the convergent geometric
series. Pending subtractions below $s$
cost $C_s V_s$ by the full numerical
bound at each such level in marks §6
and the fixed number per cell. For the
arrays at $s$ the one-group change of
radius costs at most
$L^{\kappa_* p\max(s-j_0,0)}$, fixed
at the observing level. These estimates
do not use (1) with its period-dependent
mark constant.

Thus by vacuum (1), (9) and the same
exponential estimates as in §2 the
normalized filled coefficient at level
$s$, beyond the vacuum onset of the
given period, is bounded in essential
supremum by
$$
              r_{j_0}^{-pgM^4}
                    \exp(C d^4+C_s V_s).
$$
The inverse radius is charged once per
label. The displayed bound is valid
also with fewer labels since $r_{j_0}\le1$.
The Hilbert operator norms of the $Y_c$
in distinct cells multiply as an upper
bound. Their link and tag arguments
are independent under the unweighted
reference law by the buffer and repair
§1, which gives independence for one
enlarged set against a union. Integrate
these norms under that law before taking
the cutoff limit. Since $d^4/M^4=\ell^4$
and $V_s/M^4=(n_0 L^s\ell)^4$, the
filled expectation is bounded by
$\kappa^{M^4}$ times the product of
the $L^1$ norms, for a constant
$\kappa$ independent of $d$. The
physical gauge law is used in the
density, with no independence assumption
on its restrictions.

## 4. Four-space limits

Apply volume (6) on the cutoff limits at
each selected period. The proof applies
to grouped labels since each half-product
of the chosen cells is itself a grouped
word, including the reflections of all its
groups. Its renormalization agrees with
that of the individual cells by §2. The
form is positive in each parity and
different parities have zero pairing.
Reordering odd slots or crossing an
antiperiodic seam gives a sign in the
reflection comparison of absolute values.
For clarity the one-axis inequality is
the square of the absolute value at an
assignment bounded by the product at the
two reflected half assignments, by
Cauchy–Schwarz. Normalize each constant
assignment to have value at most one,
using an arbitrary positive rescaling
if its value is zero. Among maximizing
assignments a longest consecutive run
would extend by reflection from its
endpoint unless the assignment were
constant. Indeed if its length is less
than $M/2$ use the half containing the
run, and otherwise use a half entirely
within the run. Both reflected assignments
of a positive maximizer must again be
maximizers. This proves the bound with
power $1/M$ for even $M$. Iterate on
the four axes as in volume §3.

For $A$ in one cell and the identity
in all others the normalized empty value
is one. The resulting power $M^{-4}$
on the filled bound gives
$$
 \boxed{\displaystyle
 |\omega_d(A)|\le
 \kappa(s,p,g,\Delta,\ell,\delta_0)
   \|Y\|_{L^1}
   \prod_{\substack{i\\\mathrm{field\ labels}}}
            \|f_i\|_{C^{D+1}}\qquad (d\ge2\ell) .}                 \tag{6}
$$
Here the chosen orientations have norm at
most one. For arbitrary orientations multiply
by the product of their norms. The signed
group acts by bounded matrices, absorbed
once per label in the constant. The tiling
argument applies for $i\ge k$ where $d=3^i$
and $\ell=3^k/2^q$. If $d\ge2\ell$ with
$i<k$, there are only finitely many such
periods at the given $\ell$. At each of them
the single-cell bound follows from (1)
by pairing at level $s$ and integrating
$|Y|$ against its reference law. Increase
the constant to cover their finite maximum.
This proves fields (27). For
the original current and pair prescription
of marks §6 the separate collision
bounds there also give volume (2)–(7)
by its original argument. Its power
$-11/25$ on the scalar remains unchanged.
No equality of the two local subtraction
prescriptions is needed.

Use the exhaustion in volume §4.
For a bounded region the reference
instruction laws are consistent once
the lifted neighborhood fits inside
the torus with its dependence margins.
Indeed the cyclic deletion and open-word
identities in repair §1 restrict the
underlying coloring for any one displacement
to open segments, with independent
restrictions separated by a missing site.
For a fixed finite neighborhood and fixed
finite displacement list these adjacency
relations agree on all sufficiently large
tori. No complete cycle is contained there.
This gives the same finite reference law
including its independent frame variables.
The spaces of integrable auxiliary factors
on these finite sets of reads with the
operator norm are separable. Extend from
invariant functions by gauge averaging as
in volume §4. Use a countable dense set
of such factors, the profile sets of §2,
all fixed observing levels and cells with
rational margins. On a common subsequence
of periods also take the limits of the
finitely indexed coupling and wave
parameters at every fixed level, which
are bounded independently of $d$.
Then (6) extends the limits to all the
stated arguments.

When passing between fixed levels use
the actual conditional kernel on the
finitely many required bonds and choices
with the bounded pullback of reflection
§4. Its $L^1$ operator bound on the local
arguments follows from the bounded
gauge density and likelihoods in vacuum
§3 and (10) there. Dominated convergence
in the fitted numbers gives convergence
for each transferred test in $L^1$.
Even for words with shared reads the
conditional transfer of the whole word
is exact. The buffer keeps the enlarged
tests in the cell. Thus the linear
transfer relation passes by (6) to
the period limit. A multi-level
observation can be tested at its finest
level. This gives the asserted consistency.
Only cutoff followed by volume has
been used.

Let $\Phi$ be a smooth joint test on
$k\le p$ positions supported in a fixed
compact box. Extend by zero inside a
larger box and periodize in the larger
one. Use product cutoffs equal to one
on the original box. In its Fourier
series let $n$ run over the $4k$
integer frequencies. Each product of
cutoff plane waves has product of
$C^{D+1}$ norms at most
$C_k(1+|n|)^{k(D+1)}$. Put
$r=(D+5)k+2$. Integrating by parts
$r$ times in a largest component for
$n\ne0$ bounds the coefficient by
$C_k(1+|n|)^{-r}\|\Phi\|_{C^r}$,
with the direct integral at zero.
Therefore (6) sums with
$$
  \sum_{\substack{n\in\mathbb Z^{4k}\\\mathrm{Fourier\ frequencies}}}
            (1+|n|)^{-4k-2}<\infty .
$$
This also holds before the volume limit
at fixed $d$ with (1) and its own constant.
The extension is unique since the series
of a smooth test converges with every
fixed derivative. For half-space tests
choose the cutoffs within the half space.
Opposite sides are separated groups,
so the same argument applies to the
reflected pairing. This passes positivity
to joint tests.

For every compact list in the half
space the opposite plane eventually
exits its support. The positive finite
matrices of §2 give positive limiting
matrices, and the exact $a_0\mathbb Z^4$
translations and proper signed permutations
of the hierarchy pass to this limit.
For the adjoint identity place one
parallel plane strictly below the support
with all buffers. The matrix on
$\{1,F\}$ is Hermitian. Thus
$\omega_\infty(\Theta F)
=\overline{\omega_\infty(F)}$ there
for even $F$ and both sides vanish for
odd $F$. Translation by twice the difference
of the two plane coordinates gives the
same relation for every indicated plane.
This proves the theorem.

The cell argument establishes local bounds
at each fixed observing level and fixed
order. It gives no estimate uniform in
$D,p$ or in the observing level, and
does not remove the auxiliary buffer
or assert continuous covariance for
the new fields. It leaves the identification
of fields across schemes, the full source
and sector questions and the mass gap open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
