# A local bound for each fixed number of low mass marks

Here the [fitted AP law](README.md) and the full centered words are crucial.
We assume the positive **integrated site** estimate (3) of
[sites](../../overlap_adjoint_20261205/overlap_division_sites_dec24.md)
as transferred in [AP measured §2, items 1–2](../../overlap_adjoint_20261205/overlap_ap_measured_dec25.md),
at the unperturbed real target with its vacuum deficit bound. We use
its mixed flag and bilinear version, including a single flag with no
bilinear. No coefficient law, erasure event, spectral regularity of
the gauge measure or mass fit from PR 600 is assumed.

## 1. Statement in vacuum units

Write $y=x_N\asymp\beta_{\rm bare}\asymp\log n$, $V=n^4$, use
$v=c^2$ per quartet and write $\beta=\beta_{\rm bare}$.
Put $S_y=\exp((\log\log y)^2)$, $\tau=y^{-1/2} S_y$,
$B=\lceil(\log y)^2\rceil$, $R=\lfloor\tau^{-1/3}\rfloor$,
$r=\lfloor\sqrt R\rfloor$. Here $R,r$ are local to this proof.
A flag is the actual incident-face test at chord $>\tau$ from
[startup §1](../../overlap_adjoint_20261205/overlap_occupied_startup_dec24.md).
Take
$$
 t_S=\prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i,\qquad
 R_j=\frac{\int p_{2j}\,d\mu}{V^j Z_0},\qquad p_{2j}=\sum_{|S|=j}t_S .
$$
Use $\mathcal L(s)=\{i:c_i\le s\}$ **including zeros**.
Write $A_j(s),L_j(s)$ for the same integral as $R_j$ restricted
respectively to $S\subset\mathcal L(s)$ and to
$S\cap\mathcal L(s)\ne\varnothing$. Set $A_0=R_0=1$.
At each fixed physical period with the specified deficit bound,
for every fixed integer $j\ge1$,
$$
 \boxed{\begin{aligned}
 A_j(R^{-1})&=O_{d,j}(y^{-j/7}),\\
 L_j(\beta^{-1/2})\ \le\ L_j(R^{-1})&=O_{d,j}(y^{-1/7}),\\
 R_j &=\alpha_n^j/j!+O_{d,j}(y^{-1/17}),\qquad
 \alpha_n=\frac1V\sum_{\text{free AP quartets}}w_i .
 \end{aligned}}                                                     \tag{15}
$$
$w=(1-v)/v$ occurs only at $v>0$. Delays may depend on $d,j$.
The first estimate is stronger than a single distinguished low
trace at high fixed orders. We earn a gain for **every pair** of
lines, at the same $L$ and $\epsilon=10^{-9}$ in sites (3).
No change in the fitted trajectory as a function of $j$ is made.

## 2. Complete-line positivity with several spectral insertions

For a positive matrix $Q$ on fine columns commuting with chirality
and quaternionic structure use an orthonormal eigenbasis of pairs.
Each pair consists of a row $f$ and $f^\natural=\bar f J$ in row
notation, of sign $\sigma$. Define the even insertion
$$
 F(Q)=\sum_{\text{first rows }f} q_f\sigma(fX)(f^\natural X),
 \qquad
 P(Q_1,\ldots,Q_k)=\langle\Omega_+,\prod_i F(Q_i)\Psi\rangle .
$$
Here $X,\Omega_+,\Psi$ are exactly [words (1)](../../overlap_adjoint_20261205/overlap_occupied_words_dec24.md).
The insertion is real-linear in $Q$. In fact the two rows of
a pair give the same monomial if each is taken as the first,
since $(f^\natural)^\natural=-f$. Thus one can take half the
sum over all rows. Its matrix between the two $X$ columns is
$\frac12 Q^T\Gamma J$, by summing $q_f f_i\bar f_j$ with the
sign of its chiral block. In particular $F(I)=-X^TCX/2$ and
$F(I_x)$ is the sum of the two signed color sums at a site.
Here $I_x$ denotes the projection onto all slots at $x$.
The matrix element $P$ is nonnegative for positive arguments
by [square (1)](../../overlap_adjoint_20261205/overlap_division_square_dec24.md)
applied to each tuple of eigenlines. This works for unrelated
bases and on singular strata. Consequently it increases in each
argument in the positive semidefinite order on these matrices.
No positivity on entangled tensors is required.

Let $E=1_{[0,s]}(|D|)$ and $k=2j$. At fixed links,
$$
 \begin{aligned}
 \frac{P(I,\ldots,I)}{k!}&=p_{2j},\\
 \frac{P(E,\ldots,E)}{k!}&=\sum_{|S|=j,\ S\subset\mathcal L(s)} t_S,\\
 \frac{P(E,I,\ldots,I)}{(k-1)!}
      &=2\sum_{|S|=j}|S\cap\mathcal L(s)|\,t_S .
 \end{aligned}                                                      \tag{16}
$$
Indeed expand the exponential with insertion
$m_1 F(E)+m_2 F(I-E)$ in the paired decomposition of words
§2. On each positive mixed quartet its vacuum entry is
$v+m_i^2(1-v)$, using the corresponding scalar $m_i$.
Unit lines have entry one. A mismatched chiral line contributes
$m_1$ with the sign already compensated by $\sigma$, hence
$m_1^{2b}$ in all, even for a purely chiral kernel. This
also proves the signs by reduction to the constant-mass
calculation, factor by factor. Extract the total degree $k$
after setting $m_1=m_2=m$ or $m_2=0$, or differentiate first
in $m_1$ at the common variable. For the last identity one
can equally sum [polarized mass (3)](polarized_mass.md) over
the first rows in $E$ with odd order $2j-1$. In the centered
formula there the factor $1-m$ on the two external rows cannot
change the odd coefficient, since the centered complete-line
count must be even by charge modulo four. The restored contact
is even. The *full* complex trace of the odd form counts four
per marked quartet. This explains the factor two in (16).

## 3. A good box cannot contain much of a low vector

Let $x$ have no flag within maximum distance $8R$. Uniformly
for $s\le R^{-1}$,
$$
                  \|I_{B_r(x)}E\|\le C r/R .                        \tag{17}
$$
Both distances and the ball are in fine sites. Work in a lift
putting the four cuts outside this box. Gauge along a coordinate
tree from its center. Each link through radius $4R$ differs from
identity by $O(R^2\tau)$ since exchanging neighboring path steps
costs one conjugated face and at most $CR^2$ exchanges suffice.
This is the estimate of [bonds §3](../../overlap_adjoint_20261205/overlap_division_bonds_dec24.md)
and the adjoint change only alters its constant. Extend the
gauge to all sites. Compare with the free half overlap $D_0$
with the same relocated AP cuts.

Take $\chi=1$ on $B_{R/2}(x)$, zero outside $B_R(x)$, between
zero and one and $C/R$-Lipschitz. Uniformly on the support,
$$
 \|[D,\chi]\|\le C/R,\qquad
 \|(D_0-D)\chi\|\le C(R^2\tau+e^{-cR}).
$$
Indeed use fixed Wilson resolvent contours as in
[bonds §2](../../overlap_adjoint_20261205/overlap_division_bonds_dec24.md)
or one positive contour and subtract the identity. Exponential
decay in both Schur sums gives the commutator by the first
distance moment. In the resolvent difference put the Wilson
hop difference between the two resolvents. Hops inside $3R$
cost $CR^2\tau$ in operator norm by bounded degree. The others
are separated from the cutoff on the right, so its adjacent
resolvent has exponentially small restricted Schur sums.
Since $R^2\tau\le1/R$, this proves
$\|D_0\chi\psi\|\le C\|\psi\|/R$ on $\operatorname{ran}E$.
It uses the gap of the Wilson kernel only.

For $1\le l\ll n$ and any vector $u$,
$\|I_{B_l(x)}u\|\le C l\|D_0 u\|$. To see this use the free
AP Fourier transform in its trivialization. The free heights
are bounded below by $c_* |p|$ on the principal cell, by the
[symbol in §1](toron.md). There is no zero momentum. Modes
$|p|>1/l$ therefore cost $Cl$ in inverse norm. For the other
modes, pointwise Cauchy–Schwarz costs
$(V^{-1}\sum_{|p|\le1/l}|p|^{-2})^{1/2}\le C/l$, by summing
shells of thickness $1/n$ with $O((1+j)^3)$ points at shell
$j$, and minimum radius at least $\pi/n$. The ball has at
most $Cl^4$ sites. Apply this with $u=\chi\psi$ and $l=r$.
The resulting (17) applies to every superposition, also to
exact zero vectors.

## 4. Successive expansion in position

Expand $P(E,\ldots,E)$ *one argument at a time*. Given the
previously chosen sites $x_1,\ldots,x_{i-1}$ let $U$ be the
union of the $r$-balls of those previous sites with good
$8R$ boxes, empty for $i=1$. Then
$$
 E\ \le\ 2 I_U E I_U+2 I_{U^c} E I_{U^c}
    \ \le\ C_k (r/R)^2 I_U+2 I_{U^c}.                              \tag{18}
$$
The first matrix inequality follows from the squared norm of
$E(I_U+I_{U^c})u$. The second follows by summing (17) squared
over at most $k$ balls, then using $\|I_U E I_U\|=\|I_U E\|^2$.
All these projections preserve both structures required in §2.
Use monotonicity in argument $i$ and write each site-set projector as a sum of
$I_x$. Continue with the remaining arguments still equal to
$E$. This procedure gives the following bound, with
$\eta=(r/R)^2$ and
$h(\mathbf x)=\#\{i\ge2:\min_{l<i}\rho(x_i,x_l)\le r\}$:
$$
 P(E,\ldots,E)\le C_k\sum_{\mathbf x} P(I_{x_1},\ldots,I_{x_k})
 \left(\eta^{h(\mathbf x)}
       +\sum_{l<i}\mathbf1_{\rho(x_i,x_l)\le r}\sum_{\rho(z,x_l)\le8R}\mathbf1_{\mathrm{flag}(z)}\right).
                                                                    \tag{19}
$$
A close hit can lose its gain only if a previous site within
$r$ of it had a bad box. In that case discard all small factors
and charge the flag at that earlier site. A bad site with no
later close hit never needs such a charge. The loss from the
number of previous sites depends only on $k$. There is no choice of an eigenbasis
depending on a future site, nor a bound by the rank of $E$.

## 5. Summing the positive estimates

Here and below write $P_{\mathbf x}=P(I_{x_1},\ldots,I_{x_k})$.
For fixed $k$ the site estimate gives, with
$\theta=3-2\epsilon$, $\epsilon=10^{-9}$, and
$W_b(t)=\min(1,(C_d b/(1+t))^\theta)$,
$$
 \frac1{Z_0}\int P_{\mathbf x}\,d\mu
 \le C_{d,k} y^{k\epsilon}\prod_{i=1}^k W_B(d_i),\qquad
 d_i=\min_{l\ne i}\rho(x_i,x_l).                                    \tag{20}
$$
Use both signs at each site, one label per line, weights
$1/k$ and maximal lengths allowed by sites (1), zero at small
distances. Condition (2) there follows from the sum of weights
and $\theta<\lambda$. The cutoff at $L^N=n/(n_0d)$ and one
rounding step cost fixed constants. Coincidences use length
zero and excess repetitions vanish. The factor $\exp(C_0V_0)$
is included in $C_{d,k}$.

Bound the product by summing over choices of one outgoing
edge to a **different index** at each vertex. Each component
is a cycle of length at least two with trees pointing to it.
For $1\le b\ll n$, the kernel $W_b(\rho)$ on the torus has
$$
 \sup_x\sum_z W_b(\rho(x,z))\le C_d b^\theta n^{4-\theta},
 \quad
 \|W_b\|_{\rm HS}\le C_d\sqrt V b^2,\quad
 \|W_b\mathbf1_{\rho>r}\|_{\rm HS}\le C_d\sqrt V b^\theta r^{2-\theta}
 \quad(r\ge b).
$$
These follow by summing shells with $O((1+t)^3)$ sites.
Delete tree leaves using the first bound. Cycle sums are
$\operatorname{Tr}W_b^l\le\|W_b\|_{\rm HS}^2\|W_b\|^{l-2}$
by real symmetry, with the operator norm bounded by the row
sum. Thus after dividing by $V^{k/2}$ every graph except a
disjoint union of mutual pairs gains at least $n^{2-\theta}$
up to fixed powers of $b$ and fixed constants. With $b=B$ or
$B+R$ this beats every power of $y$ at fixed $k,d$.

For a graph of mutual pairs, every pair within $r$ contributes
at least one distinct later endpoint to $h(\mathbf x)$.
Discard any additional gains and sum each pair independently.
In units of $V$ the weighted squared-kernel sum per pair is at
most $C_d(\eta B^4+B^{2\theta}r^{4-2\theta})$. Including
$y^{2\epsilon}$ from (20) this is
$y^{-(1-2\epsilon)/6+2\epsilon+o(1)}=O(y^{-1/7})$
as an upper bound. This proves the first rate in (15) for
the first term of (19).

For the flag term fix $l<i$ with $\rho(x_i,x_l)\le r$
and fix the displacement $z-x_l$ inside $8R$. Add one flag
label and use all weights $1/(k+1)$. If $d_j>16R$ then
$j\ne l$ and $\rho(x_j,z)\ge d_j-8R\ge d_j/2$. Otherwise
length zero suffices. Thus sites (3) gives (20) with $B$
enlarged to $B+16R$, an additional $C_{d,k}y^\epsilon$
and the gain $e^{-c S_y^2}$. The close hit guarantees that
the label $l$ itself is in the length-zero case. After this
comparison drop the close condition. The same graph sums,
times $C_k R^4$ possible displacements, are negligible to
every inverse power of $y$ since $S_y^2/\log y\to\infty$.
This completes the first assertion of (15) by (16).

For later use let $F$ count all flagged sites. For every fixed
$j\ge0$, $M>0$,
$$
 \frac{1}{V^j Z_0}\int p_{2j}\frac{F}{V}\,d\mu
                 \le C_{d,j,M} y^{-M}.                             \tag{21}
$$
Here the flag is at a **fixed independent site** $z$ before
averaging. In (20) take nearest distances to the other
indices or $z$. Every outgoing edge may now end at $z$.
A component attached to that fixed vertex is entirely summed
by leaf deletion with one row sum per varying vertex. The
other components have the same bounds as before. Use the
flag gain once. For $j=0$ use just that flag. This argument
explains why it is important in (19) to pay for a moving
bad box only at an actual near pair.

## 6. The unmarked high factors

On the event $G=\{F/V\le y^{-4}\}$ we show
$$
 \left|\frac1V\sum_{c_i>R^{-1}}w_i-\alpha_n\right|
                    \le C_d y^{-1/17}.                             \tag{22}
$$
Two estimates suffice. First, for $R^{-1}\le t\le1$,
$$
 \frac{1}{V}\operatorname{rank}1_{[0,t]}(|D|)
                 \le C(t^4+R^4 F/V).                               \tag{23}
$$
Choose centers on the torus with spacing comparable to $R/4$
and cutoffs as in §3 whose squared sum lies between one and
a fixed constant. For instance divide each circle into intervals
of lengths between $R/5$ and $R/3$ and use the left endpoints.
The enlarged $8R$ boxes have bounded overlap. Bad centers
account for at most $C R^4 F$ in the sum of squared cutoff
norms over an orthonormal basis of the spectral subspace,
by tracing the local site projections. At good centers $x$
write $D_0^x$ for the free operator pulled back by the frame
and cut choice of §3. For every vector of that subspace,
$$
 \sum_{x\ {\rm good}}\|D_0^x\chi_x\psi\|^2
                       \le C(t^2+R^{-2})\|\psi\|^2 .
$$
Indeed the sum for $\chi_x D\psi$ uses bounded overlap.
For the comparison error in §3 the same Schur proof bounds
$(D_0^x-D)I_{B_R(x)}$ by $C/R$, so one may sum the local
input norms. For the commutator use
$\sum_x|\chi_x(u)-\chi_x(v)|^2\le C\rho(u,v)^2/R^2$,
Cauchy–Schwarz in the kernel sum with one factor of the
exponential weight, and sum the remaining distance moment.

In the latter free frames remove frequencies with free height
greater than $K t$. Their total squared norm after the
cutoffs is bounded by $C/K^2$ times $\|\psi\|^2$. Choose $K$
large and absorb this term after summing the basis. The other
free projection has diagonal trace at each site at most
$C_K t^4$ by the free AP symbol and Fourier count. The frame
changes are pointwise unitary, so this trace is unchanged.
At each good center the sum over the given basis is at most
the full trace against $\chi_x^2$. This proves (23), counting
complex coordinates and including the entire kernel.

Second, let $h=y^{-1/32}$. Define the Lipschitz function
$g(c)=(c^{-2}-1)\phi(c/h)$ with $\phi=0$ up to one,
linear up to two, then one, and $g(0)=0$. Its Lipschitz
constant on $[0,1]$ is $O(h^{-3})$. Fix a single global
frame using disjoint boxes of widths between $R$ and $2R$.
Inside each unflagged box choose the coordinate tree of §3,
using only interior faces. Use the same AP seam on the
comparison torus. In flagged boxes and on crossing hops
keep the full bounded differences. Each such hop costs
bounded trace norm by its fixed rank. The interior good
hops each cost $O(R^2\tau)$. Thus for the hermitian Wilson
kernels and then for the overlap by the resolvent identity
at the fixed gap,
$$
 \frac1V\|D-D_0\|_1
 \le \frac C V\|H-H_0\|_1
 \le C(R^{-1}+R^2\tau+R^4 F/V),
$$
where $\|\cdot\|_1$ is the matrix trace norm. Only the two
endpoint kernels must have this gap. For the two Hermitian
matrices $\Gamma D,\Gamma D_0$ apply $g(|\cdot|)$ in the
trace. The trace difference costs at most the Lipschitz
constant times the trace norm difference. Indeed add the
positive and negative parts of the difference in succession.
For each positive increment, ordered eigenvalues increase by
the min-max principle and the sum of increments equals its
trace. The same argument applies to a decrement. As
$(\Gamma D)^2=|D|^2$, divide the result by $4V$ to obtain
the smoothed quartet comparison.

On $G$ the error is $O(h^{-3}/R)$. To restore the sharp high
sum use (23) in shells doubling from $R^{-1}$ to $2h$.
The error is at most $C(h^2+R^6 F/V)$, since each shell
at scale $t$ contributes at most
$C(t^2+t^{-2}R^4 F/V)$. For the free sum use the Fourier
count down to its first nonzero mode at cost $Ch^2$.
Together these give (22), since $R=y^{1/6-o(1)}$.
The same free estimate near zero gives
$\alpha_n\to\alpha_\infty=3\int_{[-\pi,\pi]^4}
(c(p)^{-2}-1)\,d^4p/(2\pi)^4\in(0,\infty)$
by truncation and Riemann sums.

## 7. Restoring all mixtures and the integrated pressure

Let $a_k(U)$ be the unnormalized restricted sum defining
$A_k(R^{-1})$, in particular $a_0=p_0$. At each field,
$$
 p_{2j}=\sum_{k=0}^j a_k(U)\,
               e_{j-k}(w_{c>R^{-1}}).                              \tag{24}
$$
This follows by selecting the high marks from the high vacuum
product already in $a_k$. No zero division occurs. The terms
with $k\ge1$ give $L_j(R^{-1})$ after integration in its
units. On $G$ the high symmetric factor divided by $V^{j-k}$
is bounded by $C_{d,j}$ by (22). On $G^c$ keep the entire
$p_{2j}$ with the indicator bounded by $y^4 F/V$ and use
(21). This proves the second line of (15). For $k=0$ the
high factor on $G$ differs in these units from
$\alpha_n^j/j!$ by $O_{d,j}(y^{-1/17}+R^2/V)$.
Indeed the repeated-index terms of the ordered power are
bounded by $\binom j2\max_i(w_i/V)(\sum_i w_i/V)^{j-1}$
on the high list. Use (21) at $j=0$ to restore the missing
vacuum probability. This proves (15).

In particular for the formal expansion at the original
parameters,
$$
 [z^j]\log\frac{Z(\sqrt{z/V})}{Z_0}
       =\mathbf1_{j=1}\alpha_n+O_{d,j}(y^{-1/17})
                 \qquad(j\ge1).                                    \tag{25}
$$
This is a polynomial operation on the first $j$ coefficients
of the series with constant one. It does not interchange
limits with a mass derivative. It implies neither normal
convergence on a mass disk nor uniform control of extensive
higher cumulants at fixed nonzero mass.

For comparison with [PR 600 §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d97301a01e6d7752c8983070848995248d1d2c02/n1/research/overlap_adjoint_20261205/claude_c14_20261216/fine_tags_one_variable.md),
use the *algebra* of that note with the AP vacuum here.
At $s=\beta^{-1/2}$,
$$
 A_j(s)=\mathbb E_0\varepsilon_j+
     \sum_{b=1}^{j}\zeta_b\,\mathbb E_{*,b}\varepsilon_{j-b},
 \qquad
 \varepsilon_k=V^{-k}e_k(w_{0<c\le s}).
$$
The $b$ term means the integral on the $4b$-dimensional
kernel stratum with weight $p_{\rm red}/(V^b Z_0)$, also
when that stratum is null. Thus each summand is
$O_{d,j}(y^{-j/7})$. In particular (7) includes a vanishing
low part $\mathbb E_0Y+\zeta_1$. These are **distinct** marks.
No estimate of the repeated power $\mathbb E_0Y^j$ for $j>1$
or of the old thermal comparison errors is inferred.
Even the rate for $j=1$ leaves the factor $d^2/a$ in the
direct two-row argument of [polarized mass §3](polarized_mass.md).
For transported physical sources one needs a row argument
such as [the growing-grid estimate](growing_graph.md).

## 8. A low-band two-row estimate with no restriction on observed links

There is a physical application of the localized mark in addition
to its pressure meaning. It works for **both** random rows, even
if the link data come from the whole history. Its cost is in the
number and size of ordinary fine site entries.

Take $l\ge0$ fixed. With rows held fixed in $m$, let
$\mathcal V^{[2l]}_u(f,g)$ denote the same positive variation
as [polarized mass (6)](polarized_mass.md) with $[m^{2l}]T_m$
in place of $T_0$, divided also by $V^l$. Use the same physical
$\sqrt a$ per row. The odd term $[m^{2l+1}]$ is its negative
before absolute values, by (1). Suppose the site vector norms
of $f,g$ before dilation are bounded by deterministic envelopes
$b_x,b'_x$ and put $B_f=\sum_x b_x$, $B_g=\sum_x b'_x$.
For $0<u\le\beta^{-1/2}$,
$$
 \boxed{\displaystyle
 \mathcal V^{[2l]}_u(f,g)
 \le 4(l+1)a\,\frac{u}{\sqrt{1-u^2}}\, B_f B_g\, L_{l+1}(u).}        \tag{26}
$$
Indeed let $M_{l+1,u}$ be the matrix of the full positive form
$[m^{2l+1}]U_m$ on the two chiral blocks, compressed by the
spectral projection on $[0,u]$. Formula (3) of polarized mass
gives its value on each positive height as $k_c^2 B_{l,c}$,
where $B_{l,c}=p_{\rm red} e_{l-b}(w_{\widehat{\ell_c}})$
and negative indices give zero. By (1) the mixed coefficient
at that height is bounded by
$a k_c B_{l,c}\|fE_c\|\|gE_c\|$. The same two inequalities
as in (6) therefore suffice with the integrated positive
forms divided by $V^l$. In this proof the positive
$B_{l,c}$ includes all possible saturated zeros for $l\ge b$.

By (16) the full trace of $M_{l+1,u}$ integrated in
$V^{l+1}Z_0$ units is at most $4(l+1)L_{l+1}(u)$.
Each site's trace is equal **after** integration, by periodic
translation of the links and conjugating translated AP cuts
back by site signs. The Haar product, the plaquette factors,
the Pfaffian and these traces are unchanged by this change of
variables. Thus each site trace in $V^l Z_0$ units obeys
this same bound. The diagonal block bounds the form on an
arbitrary unit row there by its trace. Use the integrated
seminorm triangle inequality over sites and take the two
row costs in product. This proves (26) without translating a
random row or its history, and preserves the zero term of
the positive majorant.

In particular if both rows have pointwise counting norm at
most one and each has deterministic support on at most
$C a^{-2}$ sites, take the sum of the site traces on the
support directly to bound the form by $C a^{-2}$ times the
same site bound. This argument requires no envelope with small
sum. For a physical sharp band $u=a\delta\le\beta^{-1/2}$ it
gives $O_{d,l,C}(\delta\, y^{-1/7})$, even for link-dependent
partitions and phases. A single transported normalized cell
of width $h\le a^{-1/2}$ in fine sites obeys this condition.
At $l=0$ this is the original unmodified massless two-row
observable. Higher $l$ are undivided response coefficients,
not estimates for a massive trajectory. For a dense row
supported on $V$ sites the support argument alone still
loses a power of the cutoff.
