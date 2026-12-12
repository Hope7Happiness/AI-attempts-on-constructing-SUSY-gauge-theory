# Exponential Wilson odd-cluster decay without an additive exceptional term

Li Botao (李博滔), human operator. ChatGPT GPT-6 */root/charges*,
internal AI author. Issues #270 and #16, Wilson–Majorana
B08/B09, C14/C18, D07 and F08. Input main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`.

**What is new.** The [earlier endpoint theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_physical_endpoint.md)
already gives the one-loop lower bound for fixed-degree physical
polynomials with polynomial costs. I retain its coefficient.
The new estimate has no additive exceptional probability, no factorial
and no growing cost per site row. It applies to all source degrees
at once, with the same exponential distance gain after integrating
**all** marked configurations. This permits growing degrees,
nonlocal gauge spectators, quasilocal fermion tails and
superpolynomial renormalization costs in the stated budgets.
The proof uses the full signed law away from an interacting critical
point. It does not locate that point.

## 1. Precise regimes and bound

Keep the conventions of [the signed Wilson estimate §§1–4](../seventy_1212/wilson/README.md)
on even tori of side $N$, $V=N^4$, including the antiperiodic temporal
seam, $\beta=4/g^2$ and the orientation of its $P_m,Z_m$.
Use either of the following regimes, for sufficiently large $N$.

1. All its periods $b_0\log N\le\beta\le B N^2$ and
   $-c/\beta\le m\le1/2592$ with exactly its sufficiently small $c$.
2. On $\beta=4\log N/K$, fixed $K>0$, assume that for some integer
   $\sqrt\beta\le L\le2\sqrt\beta$ the quotient $N/L$ is even.
   Fix $0<b<b_{\rm pole}$ and take $-b/\beta\le m\le1/2592$,
   using the existing [signed subpole theorem](../../team_20261124/c14/canonical_source_metric_20261125/continuation/strict_subpole_mass_derivatives/input/critical_mass_subpole_signed_chessboard.md)
   for $m<0$ and regime 1 for $m\ge0$. The inputs and their
   availability are also recorded in the
   [endpoint audit](../../november_majorana_transfer_20261201/wilson_critical_endpoint_supplier_audit_dec12.md).
   No constants uniform as $b\uparrow b_{\rm pole}$ are assumed.

Use the complete row norms of [the signed moment proof (3), (17)](../../november_majorana_transfer_20261201/wilson_signed_source_moments_dec12.md).
For the estimate write
\[
 \rho(H_i)=\min\{\|H_i\|_{4/3},\sqrt\beta\,\|H_i\|_2\}
\]
with sitewise Euclidean spin-color norm, and let $I_m(H)$ be its
ordered Berezin integral (4) **before** division by $P_*$, retaining
the factor $1/\operatorname{Pf}(C)$. Rows and the scalar spectator
$f$ may be measurable functions of the entire gauge field. Split
$2k$ rows into two odd lists supported in sets at periodic graph
distance at least $d$. There exist $C_0,C_1,\kappa>0$, depending
only on the regime constants, such that for **all** $1\le k\le6V$,
\[
 \boxed{\displaystyle
 \frac{\int e^{-S_W/g^2}|f I_m(H)|\,dU}{Z_m}
 \le C_0 C_1^k e^{-\kappa d/\beta}\,
     \sup_U\left(|f(U)|\prod_i \rho(H_i(U))\right).}             \tag{1}
\]
For arbitrary even lists take $d=0$, including the vacuum. Odd
total degree and overfull total degree have zero coefficient.
The modulus is on the complete minor. Taking absolute values of the
individual Wick matchings inside it is not justified by (1).

## 2. The two positive references

In either regime there is a scalar mass increase $h_x$, supported
on a random union of marked boxes, with
$0\le h_x\le h_0/\beta$. Write $M$ for the number of marked sites
and $D_{\rm lift}=D_W(m)+h$ for the matrix with that increase.
The following inputs, including the exponential moment, suffice.
The constants $a_0,A_0$ are fixed independently of $N$.
\[
 \begin{aligned}
 \operatorname{Re}D_{\rm lift}&\ge W-a_0/\beta,\qquad
 \|D_{\rm lift}^{-1}\|\le A_0\beta,\qquad P_{\rm lift}>0,\\
 \frac{1}{Z_m}\int e^{-S_W/g^2}P_{\rm lift}
                 e^{uM/\beta}\,dU&\le C_0
       \quad\text{for every fixed }u\ge0\text{ and large enough }N .
                                                               \tag{2}
 \end{aligned}
\]
Here $P_{\rm lift}$ means just the oriented Pfaffian of the lifted
quadratic with the original orientation factor. The elementary identity
$W=\frac12\sum_\mu(1-T_\mu)^\dagger(1-T_\mu)$ uses the
[November unitary shifts and lap_factor, lines 20–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L55)
and the Wilson mass convention. The real spin seam is unitary.

In regime 1 take $D_{\rm lift}=D_*$, using $h=q-m$ on bad tiles
if $m<q=c/\beta$, zero otherwise. One can take $a_0=c$,
$h_0=2c$, $A_0=1/c$. Each tile $T$ with $n_T$ sites has conditional
mark probability at most $e^{-n_T}$ by the proof of §3 of the
signed estimate. Other tiles' marks depend only on frozen links.
Successive conditioning and expansion of the product give
\[
 \mathbb E_* e^{uM/\beta}
 \le\prod_T[1+(e^{u n_T/\beta}-1)e^{-n_T}]
 \le\exp(Ve^{-L^4/2})
\]
for $\beta\ge2u$ and $L=2\lceil\beta^{1/3}\rceil$ as there.
Multiply by $(1-2Ve^{-L^4})^{-1}$. This tends to one since
$L^4\ge16\beta^{4/3}$.

In regime 2 at negative mass take the subpole theorem's
$h=H=(1+\lambda A)^{-1}A$, $A=c_1P/\beta$ on its marked boxes.
Here $P$ is the site projection. Take $a_0=b$, $h_0=c_1$.
That theorem's (2) gives
$\operatorname{Re}(D'+A)\ge c_0/\beta$ with
$D'=D_W(m)(1+\lambda D_W(m))^{-1}$. Since
\[
 D_{\rm lift}^{-1}
 =(1+\lambda D_W(m))^{-1}(D'+A)^{-1}(1+\lambda A),
\]
one can take $A_0=4/c_0$ for large $\beta$, using
$\operatorname{Re}(1+\lambda D_W(m))\ge1-\lambda b/\beta$.
For the moment upper bound one may include the positive factor
$\det(1+\lambda A)^{1/2}\ge1$ in the lifted density.
In the all-antiperiodic seam the original insertion giving this
density times the site exponential is exactly
\[
 \prod_{\text{boxes }T}
       (1+e^{u L^4/\beta}Y_1(T)-Y_0(T))
\]
in the notation of its (4). This holds before integration because
the local marks are indicators. The absolute *integrated* mixed-mark
bound there gives the following upper bound relative to the original
all-antiperiodic partition,
\[
 [1+(1+e^{u L^4/\beta})e^{-c'L^4}]^{V/L^4}
 \le \exp(2Ve^{-c'L^4/2}).
\]
Here $u/\beta\le c'/2$ eventually and $L^4\ge\beta^2$.
The [fieldwise seam comparison (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_gapped_comparison_seams.md)
costs at most $\exp(C N^3\beta e^{-c'' N/\beta})$ with a fixed
positive exponent constant, since the marks are seam independent.
The two original partitions have ratio tending to one by the end
of the signed subpole theorem. This proves (2). For both regimes
$C_0=4$ suffices eventually at any fixed $u$. Only one fixed
$u$ will be used, independent of the number of source rows.

## 3. A weighted inverse with a uniform row bound

Let $\phi$ be any integer-valued site function of Lipschitz constant
one. Set $\kappa=1/(64\max(1,A_0))$ and
$D_s=e^{s\phi}D_{\rm lift}e^{-s\phi}$ for $s=\kappa/\beta$.
The eight hops change by total norm at most
$8(e^s-1)\le16s\le(4A_0\beta)^{-1}$. The inverse series gives
$\|D_s^{-1}\|\le2A_0\beta$. Put $B_1=W+\beta^{-1}I$.
We have
\[
 \operatorname{Re}D_s\ge B_1-a_1/\beta,\qquad
 a_1=1+a_0+16\kappa .
\]
For $u=D_s^{-1}f$ this implies
\[
 \|B_1^{1/2}u\|^2\le\|u\|\|f\|+(a_1/\beta)\|u\|^2
 \le (2A_0+4a_1A_0^2)\beta\|f\|^2 .
\]
The identical estimate for the adjoint, followed by duality, gives
$\|D_s^{-1}B_1^{1/2}\|\le C_2\sqrt\beta$ with
$C_2^2=2A_0+4a_1A_0^2$. Now take $f=B_1^{1/2}v$. The same first
inequality with its inner product retained gives
\[
 \|B_1^{1/2}u\|^2\le \|B_1^{1/2}u\|\|v\|+a_1 C_2^2\|v\|^2,
 \qquad
 \|B_1^{1/2}D_s^{-1}B_1^{1/2}\|
 \le C_3=\frac{1+\sqrt{1+4a_1 C_2^2}}2 .                     \tag{3}
\]
No positivity of the Hermitian part of the unlifted negative-mass
matrix is presumed.

The discrete Sobolev inequality of [the signed estimate §5](../seventy_1212/wilson/README.md)
gives $\|u\|_4^2\le C(2\langle u,Wu\rangle+N^{-2}\|u\|^2)$.
Since $\beta/N^2\le B$ (take $B=1$ eventually in regime 2),
duality and $B_1\ge\beta^{-1}$ imply
\[
 \|H_i B_1^{-1/2}\|_2
 \le C_4\rho(H_i),\qquad C_4=\max(1,\sqrt{C\max(2,B)}).
\]
The same holds on the right for $B_1^{-1/2} C^{-1}H_i^T$
since $B_1$ is real symmetric and commutes with the sitewise
unitary charge form. Consequently the matrix with entries
$H_i D_s^{-1} C^{-1}H_j^T$ is a product of row and column factors
with individual Euclidean norms bounded by
$\sqrt{C_3} C_4\rho(H_i)$ and $\sqrt{C_3} C_4\rho(H_j)$, respectively.
Indeed insert $B_1^{-1/2}$ on both sides of the middle operator in
(3) and split its singular values into their square roots.

## 4. Mark every pair by a polynomial and use the upper triangle only

Take $\phi$ equal to distance to the second support truncated at $d$.
Every original row then has a single level $\phi_i$, either $d$ or
zero. Compared to the lifted Gaussian, the original exponential has
the additional factor
\[
 \prod_{x\ \mathrm{marked}}\exp(h_x\lambda_x^TC\lambda_x/2).
\]
At each such site $C$ is three copies of the Wilson charge matrix,
a signed pairing of twelve positions into six disjoint pairs.
Hence this factor is the product of $6M$ factors
$1\pm h_x\lambda_{x,i}\lambda_{x,j}$. Expand it into subsets.
An inserted pair has the same level on both rows and each of its
rows has $\rho=1$ for $\beta\ge1$. Preserve all external and
internal ordering signs. This identity also works if the original
Pfaffian vanishes, since the only covariance to be used is that of
the invertible lifted quadratic.

In one term with $l$ such pairs, sort the $2k+2l$ rows by decreasing
level. This changes only an overall sign. Form the skew polynomial
with upper entries
\[
 M_{ij}(z)= z^{\phi_i-\phi_j}
       H_i D_{\rm lift}^{-1} C^{-1}H_j^T,\qquad i<j ,
 \quad p(z)=\operatorname{Pf} M(z).                              \tag{4}
\]
Up to that sign $p(1)$ gives the complete ordered lifted Gaussian
expectation by the negative Wilson exponent. For every integer cut
between consecutive levels $0,\ldots,d$, one side has an odd number
of original rows and an even number of inserted rows. In every
complete matching at least one matched edge crosses that cut.
The exponent of the monomial equals the sum of the crossing counts
over these $d$ cuts. Thus $z^d$ divides $p(z)$. This argument counts
crossings even when a chain of marked mass pairs bridges the distance.

For $z=e^{s+i\theta}$ the upper entries are
$e^{i\theta\phi_i} H_i D_s^{-1} C^{-1}H_j^T e^{-i\theta\phi_j}$,
since the level is constant on each row. The factorization of §3
gives vectors $v_i,w_j$ with
\[
 M_{ij}(z)=\langle v_i,w_j\rangle\quad(i<j),\qquad
 \|v_i\|,\|w_i\|\le\sqrt{C_3} C_4\rho(H_i).
\]
There is no need to bound the norm of a triangular projection.
On the auxiliary finite exterior space use annihilation $a(v)$ and
creation $a^\dagger(w)$ with
$\{a(v),a^\dagger(w)\}=\langle v,w\rangle$ and vacuum $\Omega_0$.
The vacuum expectation of the ordered product of
$a(v_i)+a^\dagger(w_i)$ equals $p(z)$. The first creation term kills
the left vacuum. Anticommuting the first annihilator to the right
gives the contractions $(-1)^j\langle v_1,w_j\rangle$ with the
remaining ordered products, precisely the Pfaffian recursion.
The norm of each factor is at most $\|v_i\|+\|w_i\|$ by the same
anticommutation relations. This auxiliary estimate introduces no
additional species in the measure. With $C_1=4C_3 C_4^2$ we have
\[
 \sup_{|z|=e^s}|p(z)|\le C_1^{k+l}\prod_{i=1}^{2k}\rho(H_i).
\]
Apply the maximum modulus bound to $p(z)/z^d$ at $z=1$. This gains
$e^{-sd}$ without a single Wick counting factor. The sum over
all inserted subsets is bounded by
\[
 |I_m(H)|\le P_{\rm lift}\,
   e^{-sd} C_1^k\prod_{i=1}^{2k}\rho(H_i)
   \prod_{x\ \mathrm{marked}}(1+C_1 h_x)^6
 \le P_{\rm lift}\, e^{-sd} C_1^k
     \prod_{i=1}^{2k}\rho(H_i)\,e^{6 C_1 h_0 M/\beta}.             \tag{5}
\]
Repeated or overfull rows cause no problem at $z=1$.
Use (2) with $u=6C_1 h_0$. This proves (1), with the original
signed denominator. In particular the price on a marked box is
exponential in its volume divided by $\beta$, whereas the input
suppresses its volume with a fixed positive coefficient. No
exceptional probability remains as a separate term.

## 5. Quasilocal words, contact terms and necessary mass displacement

Here is a general sufficient budget for a renormalized observable.
For a sum of ordered monomials with coefficients $f$, call the cost
the sum over its terms of
\[
 C_1^{\#\mathrm{rows}/2}\sup_U\left(|f|\prod_i\rho(H_i)\right).
 \tag{6}
\]
The representation can depend on $N$. Costs are submultiplicative
before taking expectations by concatenation. Absolute-convergent
series of terms are allowed by (1) at $d=0$. Arbitrary gauge
dependence, including gauge transport outside the indicated sets,
is allowed within this bound. For an arbitrary gauge-dependent
Grassmann polynomial one can always use its coordinate expansion,
though its cost need not be small.

For two odd observables write each as a sum of pieces with
fermionic supports enlarged from a fixed set by distances $r=0,1,\ldots$.
Let $A_r,B_r$ bound the costs of these pieces. If the original
sets have periodic distance $d$, (1) gives the upper bound
\[
 C_0\sum_{r,t} A_rB_t
        e^{-\kappa (d-r-t)_+/\beta}
 \le C_0 e^{-\kappa d/\beta}
       \Big(\sum_r A_r e^{\kappa r/\beta}\Big)
       \Big(\sum_t B_t e^{\kappa t/\beta}\Big) .                 \tag{7}
\]
Here $x_+=\max(x,0)$. Any smaller positive $\kappa$ also works in
(7) with the original $C_1$. A row with a tail splits into annuli
by restriction. For several such rows group products by the largest
annular distance. The weighted cost is bounded by the product of
the individual weighted sums since a maximum is bounded by a sum.
This treats general quasilocal expansions for which the displayed
right side tends to zero. If only an unweighted tail is known,
take $r,t\le d/4$ at cost $e^{-\kappa d/(2\beta)}$ and bound the
rest by their actual unweighted product costs. There is no assumption
that every abstract quasilocal definition has either budget.

Take a compact positive-time physical word with odd total parity
and its reflected adjoint. The distance $d$ must include both gaps
round the periodic lattice. For fixed positive physical separation
and $n$ sites per unit length this gives $d\ge\tau n$ eventually
for some $\tau>0$ if the supports stay away from the two planes.
If each weighted sum in (7) is bounded by
$\exp(\epsilon_N n/\beta)$ for some $\epsilon_N\to0$ and
$n/\beta\to\infty$, the reflected norm tends to zero. For example,
at logarithmic coupling and $n$ a fixed positive power of $N$
this includes a sum of $\exp(o(n/\beta))$ terms of degree
$o(n/\beta)$ with uniformly bounded per-row costs and total scalar
cost $\exp(o(n/\beta))$. If instead each row costs a fixed power
of $N$, degree $o(n/(\beta\log N))$ suffices with the same remaining
budgets. These statements require the stated support or weighted
tails. They do not allow a single arbitrarily large counterterm.

A finite physical difference of order $j$ on one slot costs at
most $(2n)^j$ and a fixed enlargement by $j$ steps. An internal
local subtraction deleting pairs keeps parity, hence stays in the
same argument with its own cost. Arbitrary derivatives of delta
between the two halves have zero pairing on these tests because
the supports are separated. A finite stencil approximating such
a derivative eventually has empty intersection across the gap.
Noncompact stencil tails must instead pass (7). These observations
also apply to sums representing improved currents and to odd
clusters containing integrated derivatives. For the bare clover
current on a fixed compact chart, the tensor coefficients, link
bounds and total quadrature weight give cost at most
$C n^{7/2}\sqrt\beta$ in (6), since $1/g=\sqrt\beta/2$.
Thus the two-current absolute reading on the original signed law
is bounded by $C n^7\beta\,e^{-\kappa d/\beta}$. At fixed $\beta$
this conclusion is not asserted for unbounded volume.

Assume now that the same continuum vacuum hierarchy has a positive
graded reconstruction, with a bounded parity involution. Suppose
the span of its compact positive-time words is dense and each odd
one admits (7) with the stated vanishing bound, for every fixed
strict subpole margin to be used. This can be an ordered limit of
finite physical boxes if these bounds hold at each box before
taking the volume limit, or a joint limit with both gaps controlled.
On any subsequence remaining in that regime the odd word vectors
all have norm zero. Projecting the dense span by $(1-(-1)^F)/2$
then gives a dense subset of the odd subspace consisting only of
zero. Thus that subspace is absent. Nonzero time-ordered derivative
contacts cannot supply an odd state in this Hilbert space.

There is also a current-only version. If a renormalized local
supercurrent obeys the reflected zero-norm test, it annihilates
the vacuum after smearing, provided the physical field has the
usual positive-time Laplace representation. Indeed a compact time
smear with positive Laplace transform on the forward energy axis
has squared norm the integral of that strictly positive weight
squared against the spatially smeared positive spectral measure.
A zero norm forces the measure to vanish. The corresponding
real-time current thus kills the vacuum on every compact smear.
For a local vacuum cyclic for the graded algebra of each nonempty
open region, graded locality gives zero action on words in any
open spacelike complement. These vectors are dense. Closability
implies that the smeared current vanishes on its entire domain:
the closed graph contains all pairs $(\psi,0)$. Under these extra
hypotheses no condition on the cost of all other odd generating
words is needed. This argument requires the stated local cyclicity
and does not deduce it solely from global cyclicity.

If odd supercharges exist on a common parity-invariant dense domain
in the first case, they are zero there. In the current-only case
the same conclusion holds for charges defined by limits of these
smeared currents. If their mixed bracket is the prescribed
$2(H\mathbf1\pm\sum_j\sigma_j^T P_j)$ there, trace and the three
Pauli traces force $H=P_j=0$ on that domain. This contradicts
nonzero translations. Hence for $m_N\to0$ the mass of a physical
nontrivially translating supersymmetric limit in regime 2's
geometry and coupling must satisfy
\[
 \liminf_N(-\beta m_N)\ge b_{\rm pole},\qquad
 \liminf_N\frac{-m_N}{g_N^2}\ge\frac{b_{\rm pole}}4 .            \tag{8}
\]
Indeed a smaller liminf would give infinitely many members with
$-\beta m_N\le b$ for some fixed $0<b<b_{\rm pole}$, including
possible nonnegative masses. The bounds apply to that subsequence.
On general periods with regime 1's coupling range and its required
observable and separation budgets one obtains eventual
$-\beta m_N>c$ by the identical argument, not the stronger
coefficient without the tiling hypothesis.

The statement is conditional on the specified reconstruction and
source budgets, and is a necessary condition only. The
[earlier examples at the endpoint](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_physical_endpoint.md)
already exhibit ultraviolet measurement roots with matching leading
coefficient and null odd propagation. The present proof gives no
uniform constants at equality and makes no claim of an interacting
Ward root. The [two-current contact calculation](../../november_majorana_transfer_20261201/wilson_two_current_contact_dec12.md)
uses observation length $\lfloor\exp\sqrt{\log T}\rfloor$ in
lattice units for $T\le\beta$. It has no conflict with (7), which
needs a growing gap relative to $\beta$.

From this directory use `python3 -I -B check_wilson_band.py` for
the finite identities supporting the new estimates.

