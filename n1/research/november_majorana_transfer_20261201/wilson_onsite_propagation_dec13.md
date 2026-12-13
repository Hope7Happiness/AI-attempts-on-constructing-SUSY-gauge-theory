# Signed Wilson bounds for smeared rows and spin seams at decreasing mass

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles. Input main
**46949282b1886f485cb50bfdb0db12561ae2159f**.

## 1. Main estimates

Use the physical signed Wilson–Majorana integral $I^\eta$
with negative exponent, $d\lambda/\operatorname{Pf}(C)$,
periodic $SU(2)$ gauge links and real spin seams $\eta$.
Keep every sufficiently large integer period $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. Set $Z_\eta=I^\eta[1]$, with $Z_4$ the
four-antiperiodic partition and $Z_1$ antiperiodic only in
time. Fix $a>0$, $0<\alpha<221/880$ and

$$
 a\beta^{-\alpha}\le u=|m|\le1/2592,\qquad
 E_*=|\log(1+m)|,\qquad
 \alpha<\ell<221/880,\quad L=\lfloor\beta^\ell\rfloor .
$$

Let $0<\xi<1/2$ and $\delta>0$ be fixed.
For all sixteen signs we prove

$$
            \boxed{\displaystyle
         0\le 1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N}.}                     \tag{1}
$$

Use the external factors $P$ of
[the selected-step estimate (1)–(5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/81b61a0841ac45a553058dacb61c82eed61e742e/n1/research/november_majorana_transfer_20261201/wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**,
with $\sigma=\xi/16$, $\epsilon>0$ chosen so that
$\alpha(1+\epsilon)<\ell$ and $A$ fixed as there.
There are $k$ ordinary scalar factors and $p$ transport
entries of total length $\Lambda$. Take $2h$ ordered
deterministic Majorana rows $r_i$ of arbitrary spatial
and temporal support. Write $\|r_i\|_2$ for the usual
Euclidean norm over the full lattice with spin and color.
For sites take the maximum of their four shortest cyclic
coordinate distances. Write $D$ for the minimum, over
matchings of the row labels, of the sum of the distances
between each pair of supports. Here the distance between
sets is the minimum over their points. Take $D=0$ for
no rows and omit trivial zero rows.

For each fixed $h$, uniformly over these data,

$$
 \boxed{\begin{aligned}
 \frac{1}{Z_\eta}
   \left| I^\eta\!\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 \le{}&C_{h,\xi}e^{\delta k+C(p+\Lambda/L)}
       u^{-h}e^{-(1-\xi)E_* D}
                       \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                       \tag{2}
$$

In particular if all external rows split into two odd
groups at distance at least $\rho N$, then $D\ge\rho N$.
Odd total degree vanishes.
There is also a bound with no restriction on $h$,
for site rows, given in §4. Constants may depend on
the fixed parameters. No constant depends on the
positions or on the number of external scalar factors.
The seam and exponential estimates here concern the
complete integrated coefficients. They do not assert
an absolute-to-signed comparison for individual fields.

## 2. Removing the site potential from closed paths

Use [the site potential](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c586bac8966f82d21b9365d599356f3cf5d40e4a/n1/research/november_majorana_transfer_20261201/wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**
with the powers and truncated steps of
[the local inverse calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2da563b32b95fdd78b3fce8eaf5bd513a76911c0/n1/research/november_majorana_transfer_20261201/wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**.
We give the details connecting the path costs to the
unshifted measure. The fixed-link identities are those
of [the signed spin calculation (4), (6)–(8)](wilson_spin_winding_dec12.md)
**77c39ee6a5701bd7ec8ddbc682a0029ff592ea37**.
Below use $D$ only for the distance of the external
rows. A residual step means $1-Q_S B^\eta(t)$.

Choose one onsite unitary congruence putting
$J=C\,\mathrm{chir}$ in the form of six ordered skew
pairs per site with upper entry one. Apply the same
congruence to the denominator and to the ordered rows.
All site norm bounds persist. Denote the set of pairs
by $\mathcal P$ and the site of pair $j$ by $x(j)$.
Set $G_\eta(t)=B^\eta(t)^{-1}$ and
$F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)$.
These use $B^\eta(t)=CD_W(m)+\mathrm i J(q+t1)$
in the common congruence. Write $P^\eta_S$ for the
normalized fixed-field Pfaffian with just the shifts
$\mathrm i q_{x(j)}J$ on a subset $S\subset\mathcal P$,
at $t=0$. The subscript here is a set of pairs,
independent of the truncation length in $Q_S$.
Then

$$
 \begin{aligned}
 F_\eta(0)/F_{\eta'}(0)&=e^{\mathcal L},\\
 \mathcal L&=-\tfrac12\int_0^\infty\operatorname{Tr}
        [(G_\eta(t)-G_{\eta'}(t))\,\mathrm iJ]\,dt,\\
 P^\eta_S&= F_\eta(0)
     \sum_{\substack{T\subset\mathcal P\setminus S\\
                            \mathrm{restored\ pairs}}}
         \left(\prod_{j\in T}\mathrm i q_{x(j)}\right)
                             \operatorname{Pf}G_\eta(0)_{T,T}.
 \end{aligned}                                                       \tag{3}
$$

The first equality integrates the Pfaffian logarithmic
derivative along invertible matrices with common leading
coefficient at infinity. The last one follows by restoring
the pairs with factors $1+\mathrm i q_{x(j)}
\lambda_{j1}\lambda_{j2}$. Both coordinates of each pair
are listed in order. The covariance with the negative
quadratic exponent is $G_\eta(0)$.

For each alternating cycle $\gamma$ of Wick edges and
restored pairs orient from its smallest coordinate, Wick
edge first, and expand each inverse in this direction
after using skewness when needed. Its change of seam
factor $s_\gamma$ is the product of the changed signs
to the winding numbers by the short lifts of the steps.
Write $w_{\eta'}(\gamma)$ for the signed term including
the shifts. Moving whole pairs past one another is an
even permutation, so signs factor over cycles. Expand
$s_\gamma=1+(s_\gamma-1)$ in (3) and sum all unmarked
cycles by (3) again, retaining all their winding sectors.
For pair-disjoint marked cycles $\Gamma$ with union
of pairs $S(\Gamma)$ this gives

$$
 P^\eta_\varnothing=e^{\mathcal L}
    \sum_{\Gamma\ \mathrm{marked\ collections}}
        P^{\eta'}_{S(\Gamma)}
            \prod_{\gamma\in\Gamma}(s_\gamma-1)w_{\eta'}(\gamma).
                                                                         \tag{4}
$$

Return each $P^{\eta'}_{S(\Gamma)}$ to the original
integral by inserting
$\prod_{j\in S(\Gamma)}(1-\mathrm i q_{x(j)}
\lambda_{j1}\lambda_{j2})$. Each pair thus supplies at
most two potential factors. In particular there are at
most twelve occurrences of $q_x$ per site, regardless
of the number of cycles. Equation (1) of the selected-step
proof applies once to the complete product in every term.

Subtract $P^{\eta'}_\varnothing$ and expand the exponential.
Every remaining term contains at least one closed path
with nonzero relative winding, since terms of the trace
difference in $\mathcal L$ with unchanged seam cancel.
Select **one** such path for the level construction
of §3 there, taking $d_*=N$ in a direction of nonzero
winding. All other paths use the ordinary prices.
For $\tau=1-8\sigma$ and $\gamma_{\rm ord}=1/200000$,
the total numerical costs of one such path are bounded by

$$
          C V\beta^{3A}e^{-\tau E_*N},
       \qquad C V\beta^{3A}e^{-\gamma_{\rm ord} E_*N}                       \tag{5}
$$

respectively. Indeed a trace has at most $12V$
starts, bounded onsite coefficients and one inverse.
Its weighted row sum costs at most $2\beta^{2A}$ for
$0\le t\le\beta^2$. For $t>\beta^2$ the zero-residual
term cancels, leaving the integrable $C/t^2$ bound.
A cycle with $j\ge1$ restored pairs has $j$ inverses
and $j$ onsite joins, with cost at most
$24V (C\beta^{-28A})^j$ after weighting, including
the possible additional row insertions and the factor
$|s_\gamma-1|\le2$. Given a start, each inverse end
determines the next join and the following start.
There is no additional order factor. Sum over $j$.

One may count all choices of which path is selected.
Ordered lists of $j$ marked cycles overcount the actual
collections by $j!$ before dropping disjointness for
the numerical bound. The exponential for the traces
already has the factorial. Thus the integrated difference
in $Z_4$ units is bounded by the first expression
in (5) times the exponential of the second, increasing
$C$ to include the two types. At fixed cutoff the original
series converge absolutely by the residual norm bound
and the integrable large-$t$ estimate. No series has
used an inverse of an unshifted Pfaffian or discarded
a singular field.

Now $E_*N/\log N\to\infty$, so (5) gives the required
upper bound since $\tau=1-\xi/2$. The original orientation
is real by [the charge calculation, §3](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**.
Use $|Z_\eta|\le Z_4$ from the empty-list reflection
inequality. This proves (1), in particular positivity
for all seams. The same subtraction with a common
spin-independent $P$ costs the extra
$e^{\delta k+C(p+\Lambda/L)}$ in $Z_4$ units.

## 3. All open contractions at fixed degree

At fixed links apply the last identity in (3) with
$S=\varnothing$ and the external rows first. Use the
full Pfaffian of pairings among the $2h$ row labels
followed by the coordinates of $T$. In particular,
for general linear rows **every** restoration pair
is allowed before expanding Wick contractions, even
if its coordinates occur in an external row. This
uses the polynomial identity for the exponential,
including products vanishing by antisymmetry.

The Wick edges and the onsite pair edges form open
paths between external labels and closed cycles.
Fix the open paths with their internal pairs and let
$S$ now consist only of the pairs they use. Moving
the other two-slot blocks to the end is even, and
the Pfaffian sign separates because no pairing joins
these remaining coordinates to the open paths.
Summing the remaining pairs and cycles therefore gives

$$
     \sum_{\mathcal P'\ \mathrm{open\ systems}}
                           w_\eta(\mathcal P') P^\eta_{S(\mathcal P')}.
                                                                         \tag{6}
$$

Here $w_\eta$ includes the ordered matching sign, the
shift coefficients on the open paths and all their
$G_\eta(0)$ edges, including direct bilinear elements
between external rows. This version with general
external slots uses no coordinate exclusion at those
slots. Summing all contractions enforces alternation
also for coinciding or dependent rows. Restore
$P^\eta_{S(\mathcal P')}$ by the negative insertions
as in §2. The same bound twelve on multiplicity holds.

First take each row supported on a set $X_i$ of radius
at most $w=\lceil1/u\rceil$. For each matching of
external labels use the selected-step estimate (5)
on all $h$ paths together. In that argument each path
uses only a bounded overlap and $h$ is fixed. Thus the
threshold for the joint estimate is uniform. An internal
pair is visited only once. After applying the bound
to terms with their actual multiplicities one may
sum the numerical prices without mutual exclusions.
The resulting contribution per matching in $Z_4$ units
is at most

$$
 e^{\delta k+C(p+\Lambda/L)}
 \left(\frac{C_\sigma}u\right)^h
 \prod_{(i,j)\ \mathrm{matched}}
     \|r_i\|_2\|r_j\|_2\,e^{-\tau E_*d(X_i,X_j)} .                   \tag{7}
$$

This step retains the full matrix element of $Q_S$
between two external columns in the direct term.
Taking absolute values of all its site entries first
would lose powers of the block volume.

For arbitrary rows partition each cyclic axis into
$\lfloor N/w\rfloor$ intervals of lengths $w$ and
$w+1$, distributing the remainder. This is possible
since $w^2<N$ eventually. Their fourfold products,
called boxes, have maximum radius at most $w$.
Split each row into its restrictions to these boxes,
using the actual intersections with its support in (7).
For an edge $(i,j)$ remove the common factor
$e^{-(1-\xi)E_* d(\operatorname{supp}r_i,\operatorname{supp}r_j)}$.
The remaining box kernel from $T$ to $T'$ is bounded
by $e^{-\xi E_*d(T,T')/2}$. Its row and column sums
are bounded by $C_\xi$. Indeed for cyclic box-index
distance $j$ in maximum norm the minimum distance
between the boxes is at least $(j-1)_+ w$, where
the positive part is zero for negative arguments.
There are at most $C(1+j)^3$ such boxes and $E_*w\ge1/2$.
Cauchy–Schwarz on the weighted double sum therefore
bounds this edge by

$$
     C_\xi\left(\sum_{T\ \mathrm{boxes}}\|1_T r_i\|_2^2\right)^{1/2}
             \left(\sum_{T'\ \mathrm{boxes}}\|1_{T'} r_j\|_2^2\right)^{1/2}
                 =C_\xi\|r_i\|_2\|r_j\|_2 .
$$

Each external label occurs once. Sum the
$(2h)!/(2^h h!)$ matchings and use $Z_4/Z_\eta\le2$
from (1). This proves (2).

## 4. Two extensions

For arbitrary $h$ and all site rows one has, with
$\gamma_{\rm ord}=1/200000$,

$$
 \boxed{\displaystyle
 \frac{1}{Z_\eta}
 \left| I^\eta\!\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 \le 2 e^{\delta k+C(p+\Lambda/L)}
     (C u^{-5})^h e^{-\gamma_{\rm ord}E_* D}
                              \prod_{i=1}^{2h}\|r_i\|_2 .}            \tag{8}
$$

Expand each site row in coordinates at cost $\sqrt{12}$
times its norm. Discard identically vanishing external
products with repeated coordinates. Use (6) and only
ordinary weighted bounds. Start at the first unused
external coordinate and sum the final inverse end over
the remaining distinct coordinates at cost at most its
entire row sum $C u^{-5}$. Each internal join and
preceding inverse cost at most $C\beta^{-28A}$, as in
§4 of the selected-step estimate. The next external
label is determined by the terminal coordinate.
Repeat, thus summing the matchings without a factorial
loss. The triangle inequality gives the distance factor.
No selected cube is used, so no overlap constant depends
on $h$.

For fixed $h$, (2) also holds for the following
link-dependent rows. Allow each coefficient at $x$ to
be a fixed scalar times a polynomial on links of a
fixed cube at $x$, of supremum at most one and degree
bounded by a fixed power of $\beta$. Use the Euclidean
norm and support of the list of fixed scalars in (2).
We verify the additional step needed for this assertion.

For the direct term in (7), normalize the fixed scalar
lists on the two boxes to unit norm. The resulting
columns have norm at most one pointwise. The whole
element of $Q_S$ retains its good and global bounds.
At first expansion of its radius-$3R$ cube in §2
of the selected-step proof, expand the two columns as
well. This leaves a polynomial number of terms in
$\beta$, each with two extra fixed-cube factors.
Those cubes lie in the original radius-$3R$ cube
for large $N$ because the two test supports have
diameter at most $2w$ and distance at most $S$ for
a nonzero entry. The first absolute coefficient sum
remains bounded by a fixed power of $\beta$. The
splitting argument works with at most four initial
constituents, hence size $4R^{1+\epsilon}$ until
first expansion. In every other open term expand the
columns as in the proof of (5) there, with two extra
ordinary factors at their positions. Their fixed
exponential price is absorbed in $C_{h,\xi}$.
The block summation and the original charge orientation
are unchanged. This extension does not include arbitrary
whole-history dependence of the row coefficients.

## 5. Physical tests

For the source convention
[of (18) in the source-moment proof](wilson_signed_source_moments_dec12.md)
**8d9548fa23f6de8ca8d357df3369b245bf0e764b**
on a unit physical box, $H_i(x)=N^{-5/2}f_i(x/N)$.
Equation (2) takes the explicit form

$$
 \begin{aligned}
 \frac1{Z_\eta}
 \left|I^\eta\!\left[P\prod_{i=1}^{2h}\lambda(H_i)\right]\right|
 &\le C_{h,\xi}
       \frac{e^{\delta k+C(p+\Lambda/L)-(1-\xi)E_*D}}{(Nu)^h}\\
 &\quad\times\prod_{i=1}^{2h}
    \left(N^{-4}\sum_{x\ \mathrm{sites}}\|f_i(x/N)\|^2\right)^{1/2}.
 \end{aligned}                                                       \tag{9}
$$

Any wavefunction or composite multipliers must be
included at their actual norms. For bounded sample
norms, bounded $k,p,\Lambda/L$ and $h>0$ these
unrescaled readings vanish. When the rows split into two odd groups
at distance $\rho N$ the exponential in (2) absorbs
any polynomial coefficient budget in $N$, even with
$\Lambda=O(N)$ and fixed $k,p,h$, because
$uL\to\infty$ and $uN/\log N\to\infty$.

Suppose on the cap that a dense graded word span has
odd reflected norms obtained from sums of these
separated readings up to errors tending to zero, with
the last budgets including row norms and term counts.
Assume the four odd supercharges realize the mixed
algebra on a common dense graded invariant domain and
some self-adjoint translation generator is nonzero.
Then for **each** fixed $0<\alpha<221/880$,

$$
                     \boxed{\ \beta^\alpha |m_N|\longrightarrow0.\ } \tag{10}
$$

Indeed a violating subsequence obeys (2) for some
$a>0$. All those odd norms vanish, and bounded parity
projection and density make the odd subspace zero.
Every odd charge then vanishes on the domain. The
mixed algebra and linear independence of the identity
and three Pauli matrices force all translations to
vanish there and hence everywhere by closedness.

In particular this includes $\alpha=1/4$. For any
diverging times in [the signed zero theorem (1)](wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90**
on $\beta=4\log N$, $3\mid N$, every bare zero has
$t_N^4|m_N|\to21/2$. Thus (10) requires
$t_N/\beta^{\alpha/4}\to\infty$ for each such $\alpha$.
It excludes those zeros at $t_N=O(\beta^{1/16})$
under the stated hypotheses. The sign at the prescribed
$t=N/3$, critical tuning and the renormalized source
hierarchy there remain open. The proof makes no claim
at the endpoint exponent $221/880$.

[Exact checks](check_wilson_onsite_propagation_dec13.py)
test the arbitrary-row restoration and ordered signs,
box sums, spin powers and exponent margins.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
