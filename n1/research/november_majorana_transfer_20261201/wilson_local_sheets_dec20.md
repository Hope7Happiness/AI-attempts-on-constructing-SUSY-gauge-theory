# The full Wilson current sheets on spatially localized tests

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14, C18,
D01, D02 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **5ec17423dfd5d7266368b0d05151777d0621b012**.
Use [local pressure (1)](wilson_local_pressure_dec20.md)
at **b4951ace5ce45257574503e553545532da34fd0f**.

## 1. Profile condition

Keep the physical law, masses, couplings, $B$, $K$ and $G_R$ of
local pressure. Use [the Wilson current series §1](wilson_spread_series_dec19.md),
blob **1e943b216ceeefedaee864168fdb26bce7b77d3e**, and its
bounded spinor readouts of the original $S_\mu/g,\chi/g,T_0/g$,
including individual terms, the four leaves, all derivative
contacts, and the original fermion order. Each row has its own
spatial counting profile $f_i$ at its center time $t_i$.
Write $A$ for the signed thermal expectation of the ordered
product and $A_{\rm free}$ for the free comparison in
[bounded intervals §1](wilson_spread_interval_dec19.md),
blob **f62d1e0237d2775632eb838d22126154e378d9f2**. The latter
uses the same $N,m$, thermal Wilson inverse times $C^{-1}$,
and the independent linear gauge curls with covariance the
four-dimensional curl projection. The factors on each clover
entry are unchanged.

Take $b=\lceil\beta\rceil$ and partition the spatial torus
by intervals of lengths between $b$ and $2b$ per axis,
calling the resulting boxes $\mathcal P$. Such intervals
exist for all sufficiently large $N$ by adjoining a remainder
to the last interval. Allow arbitrary placements of the
partition, even separately for each profile. Replace the old
maximum-entry condition by
$$
 \boxed{\displaystyle
 \|f_i\|_2\le1,\qquad
   b^3\sum_{\substack{P\in\mathcal P\\\mathrm{spatial\ boxes}}}
              \max_{x\in P}|f_i(x)|^2\le C_0 .}                      \tag{1}
$$
$C_0$ is fixed. For instance (1) includes bounded multiples
of $M^{-3/2}$ in absolute value supported in a cube of side
$M$ whenever $b\le M\le N$, subject to the unit norm.
At most $(M/b+3)^3$ boxes meet the support. The earlier
condition $\|f_i\|_\infty\le1/N$ need not hold for $M^3<N^2$.

For all even $k=2h\ge2$ and all times the two bounds of
current series (2) hold under (1). Namely, with $n_t$ the
number of centers at time $t$, $d(t,u)$ the shorter cyclic
distance and $D_*$ the smaller sum of alternating cyclic
gaps, including zero gaps,
$$
 \boxed{\begin{aligned}
 |A|&\le C^k e^{-aD_*}
            \prod_{t\ {\rm times}}\sqrt{n_t!},\\
 |A|&\le C_1^h
 \sum_{\substack{\mathcal M\\\mathrm{perfect\ pairings}}}
               \prod_{\{i,j\}\in\mathcal M}e^{-a d(t_i,t_j)} .
 \end{aligned}}                                                       \tag{2}
$$
Here $0\le a\le1$ is any parameter with odd thermal probability
$p_-\le e^{-aN}$ as in that proof. Zero is always allowed.
Constants are uniform in order and may depend on $C_0$.
Odd orders vanish.

Let $C_{\rm free}$ be the skew matrix of free pair readings
in the given order as in [the all-time limit §1](wilson_spread_limit_dec19.md),
blob **d38eddf3f1d0f29ee18224786955b61d8d07a2cb**. With the
supremum over all time tuples, (1), admitted masses, couplings
and readouts, for every fixed $0\le R_0<\infty$,
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}
 \sum_{\substack{h\ge1\\\mathrm{pair\ counts}}}
 \frac{R_0^{2h}}{(2h)!}\sup\left(
       |A-A_{\rm free}|+
       |A_{\rm free}-\operatorname{Pf} C_{\rm free}|
                  \right)=0.}                                      \tag{3}
$$
The two terms inside the supremum use $2h$ labels each.

## 2. The pressure cost of one profile

Use [weighted rows §§1–3](wilson_spread_rows_dec19.md),
blob **bb7eb2ec7c4a600778b28f5df782417705d75361**. The two
positive scalars per profile on their respective cuts are
$$
 \begin{aligned}
 H_i&=1+\sum_{\substack{x\\\mathrm{spatial\ sites}}}
 |f_i(x)|^2\sum_{\substack{f\ {\rm near}\ x\\\mathrm{faces}}}\beta E_f,\\
 Q_i&=1+\sum_{\substack{x\\\mathrm{spatial\ sites}}}
 |f_i(x)|^2\sum_{\substack{e\ni x\\\mathrm{bonds}}}d(l_e).
 \end{aligned}
$$
Use any fixed finite list of near faces translated with $x$
and bounded multiplicities, and $d(l)=l\log(1+l/\beta)$.
For some fixed $\delta>0$,
$$
 \log\frac{\|e^{\delta H_i}G_R\|_{2N}}{\|G_R\|_{2N}}\le C,\qquad
 \log\frac{\|G_R e^{\delta Q_i}\|_{2N}}{\|G_R\|_{2N}}\le C .          \tag{4}
$$

Indeed split either nonconstant sum according to the box of
$x$. For each piece the maximal coefficient is at most
$C_2\max_{x\in P}|f_i(x)|^2$ by finite incidence, and its
support is inside a cube of side $4b$ for all sufficiently
large $N$. Then $4b\le N/16$. Ignore zero pieces. Rescale each
piece to maximum coefficient $c$ from local pressure (1).
The desired exponent is the sum of the rescaled exponents
with nonnegative weights of total at most
$\delta C_2 C_0/(cb^3)$. Choose $\delta$ to make this at most
one. Add the zero exponent with the remaining weight. The
logarithm of the norm is convex in the coefficients on both
cuts jointly. Indeed three-lines on any segment places the
imaginary parts on the far left and far right as unitary
factors. One may truncate the electric energies first.
Local pressure bounds each rescaled log ratio by
$C(b^3+\beta b^2)\le C' b^3$. Convexity and the constant
term in each weight prove (4). There is no cost for the number
of boxes, and pieces on different boxes need not commute
through $G_R$.

## 3. Bounds independent of the number of derivatives

On the kinetic cut let
$L=\prod_{e\ {\rm spatial\ bonds}}\max(1,(l_e+1)/(A_0\beta))$
with $A_0$ large. For the fixed exponent $s=12+D'$,
[weighted rows (1)](wilson_spread_rows_dec19.md) gives
$\|G_R L^{2s}\|_{2N}\le C\|G_R\|_{2N}$. The joint tail
used there is independent of the profile. For a product $Y$
of $r$ freely summed angular rows of one canonical type and
$u$ fixed $D^j/\beta$ factors with at most $D'$ per bond,
use the block bound of weighted rows (4). It is
$C^{r+u} L^s\prod_{i=1}^r Q_i^{1/2}$, since the block proof
uses only the counting square norms and the degree bound
six per site for like canonical types. Retain the open
components in the output sector as in that proof.
For $v$ more magnetic profiles we obtain
$$
 \boxed{\displaystyle
 \left\|\left(\prod_{i=1}^v H_i^{1/2}\right) G_R Y\right\|_{2N}
 \le C^{1+p+r+u+v}\sqrt{r!\,v!}\,\|G_1\|_{2N},}                    \tag{5}
$$
where $p$ counts static pairs in $R$.

To see the order dependence, for $r>0$ apply
$\sqrt x\le(2et)^{-1/2}e^{tx}$ at $t=\delta/(4r)$.
The product price outside the exponential is
$(2r/(e\delta))^{r/2}\le(2/\delta)^{r/2}\sqrt{r!}$.
Use $v$ in the magnetic estimate and omit empty products.
The combined logarithmic norm with these two exponents
and $L^s$ is bounded relative to $\|G_R\|_{2N}$ by convexity
using weights $1/(4r)$ on each electric estimate in (4),
$1/(4v)$ on each magnetic estimate, $1/2$ on the $L^{2s}$
estimate and any remaining weight on zero. All kinetic
weights commute. The contraction remaining after dividing
$Y$ by its scalar block bound acts on the right, since
$Y$ preserves the spin tuple. The magnetic product is
bounded by its exponential via a multiplication contraction
on the left. Apply [static pairs (6)](wilson_static_pairs_dec19.md)
for $\|G_R\|_{2N}\le e^{Cp}\|G_1\|_{2N}$. The result includes
the adjoint half by taking adjoints. Fixed-cutoff removal of
kinetic truncations uses the same tails as in (4) and
weighted rows (1).

Apply the full [contact expansion §§1–5](wilson_spread_contacts_dec19.md),
blob **c9731e6b114babd0a7968b0387d9e152d688444f**. For each
time let $c_t,r_t,s_t,v_t$ count respectively the fixed
labels, free left and right angular labels, and free middle
labels. The fixed-label sum costs $C^k\prod_t\sqrt{c_t!}$
by its (4) using only the square norms. The middle scalar
weights belong to the right half by (3) there. Apply (5)
on each participating half. By current series §2 the
incidence caps $D=2000,D'=24$ suffice, and at most $6k$
pairs are charged over all halves, since all temporal
blocks and exposed brackets originate in the fixed list.
There are at most $6k$ participating halves. The factor
$L^s$ is thus used with one fixed $s=36$ regardless of
the order. The label factorials obey
$$
       c_t! r_t! s_t! v_t!\le n_t!,\qquad
                  c_t+r_t+s_t+v_t=n_t .
$$
The exact neutral norm is used on each untouched half.
Schatten Hölder with exponent $2N$ and the parity placement
of current series §3 give the first line of (2), since the
odd unmarked runs have total length at least $D_*-3h$
for either assignment. Pairing successive centers over the
shorter alternating class gives at least
$2^{-h}\prod_{t\ {\rm times}}\sqrt{n_t!}$ pairings of total
shorter distance at most $D_*$ by the tie count there.
This proves (2), including repeated times and all crossings.

## 4. Uniform comparison at arbitrary times

We verify the changes needed in the all-time limit proof.
Each profile diagonal now has operator norm at most
$\sqrt{C_0}\,b^{-3/2}$ and Hilbert–Schmidt norm at most
one. Two Hilbert–Schmidt diagonals in a free alternating
cycle of length $l$ therefore give the bound
$$
                 C^l(\sqrt{C_0}\, b^{-3/2})^{l-2}.
$$
This uses the uniform spatial operator bounds for its gauge
and fermion edges in bounded intervals §6. The factor
$C/(1+d)$ on any one gauge edge crossing time distance
$d$ is retained by all-time limit §2. Every cycle of length
at least four vanishes at fixed order. The cycles of length
two give the Pfaffian with the original sign. Products of
bounded-width groups at diverging mutual time distances thus
factor in the free limit. The fixed-width interacting
comparison of bounded intervals (1) already allows all
unit square profiles, including reflected groups.

For completeness let $T=G_1^\dagger G_1$, $\rho=T^N/Z_1$,
and $M$ a bounded-width group of $s$ slices in kinetic
centering divided by $Z_1^{s/N}$. Subtract its mean
$u=\operatorname{Tr}(\rho^{1-s/N}M)$ times $\rho^{s/N}$
to give $M_c$. For fixed group order, (5) and the same
contact count before closing the trace give
$\|M_c\|_{N/s}\le C_k$. At unmarked gaps use $\rho$
to the corresponding fraction of the period. Define
$$
 F(v)=\|\rho^{(N-2s-v)/(2N)} M_c \rho^{v/(2N)}\|_2^2,
                         \qquad 0\le v\le N-2s .
$$
The positive sum in the eigenbases makes $F$ log convex,
with finite endpoints by the norm just proved. For each
fixed integer $l>0$ the readings $F(l)$ and $F(N-2s-l)$
are the two centered reflected products of bounded width.
Their limit superiors are at most $C_k/(1+l)$ by the
fixed-width comparison and free cycle bound. The constant
is independent of $l$ because the free kernels are uniform.
Convexity, then $l\to\infty$, gives $F(v)\to0$ if both
$v,N-2s-v$ diverge.

On any subsequence at fixed order pass to one with fixed
cyclic order and each gap bounded or diverging. Join bounded
gaps into groups, including the clover collars. With two or
more groups take the first after a largest blank gap of
length at least $N/(2k)$ eventually. Put $v$ equal to the
smaller of the next blank gap and $\lfloor N/3\rfloor$.
Interpolate the $N/s$ bound with the Hilbert–Schmidt bound
at $0<\theta<1/(2k)$ as in all-time limit (4).
This spends $\theta(N-2s-v)/2$ steps on the left and
$\theta v/2$ on the right, with reciprocal exponent
$(1-\theta)s/N+\theta/2$. These powers fit in the two
gaps. The term with $M_c$ tends to zero by Hölder on
the rest. The mean term joins the two gaps and the width.
Repeat in order, keeping the prescribed seam and the
permutation signs. The final single group uses the
fixed-width comparison directly. This proves the first
error in (3) tends to zero at each order. The second has
already been bounded by the free cycles.

The free majorant $C^k\sqrt{k!}$ of all-time limit (2) uses
only the spatial square norms. Equation (2) bounds the
interacting term by the same form, and the pair count
$(2h)!/(2^h h!)\le\sqrt{(2h)!}$ bounds the Pfaffian.
The resulting series of $(CR_0)^{2h}/\sqrt{(2h)!}$ converges.
This proves (3).

For $a_{\rm lat}=(36\cdot3^j)^{-1}$, $L=3^r$,
$N=L/a_{\rm lat}$ and $a_{\rm lat}\beta\to0$,
the sampled spatial profiles $a_{\rm lat}^{3/2}f(a_{\rm lat}x)$
of any uniformly bounded function of fixed compact support
satisfy (1) after a constant independent of $N$ by the box count.
At $r=j$ the previous maximum bound would charge
$N a_{\rm lat}^{3/2}=3^{j/2}/6$ per such unit-amplitude profile.
The present estimate also applies to a cube of only
$\lceil\beta\rceil$ sites per axis. Equations (2)–(3) compare
the stated bare current sheets. Passing to the renormalized
spacetime current with its $a_{\rm lat}^{-7/2}$ factor still
requires physical-scale estimates. The error in (3) is additive
and does not certify a nonzero Ward determinant.

[Exact checks](check_wilson_local_sheets_dec20.py) address the
profile, contact, cycle and asymmetric gap estimates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
