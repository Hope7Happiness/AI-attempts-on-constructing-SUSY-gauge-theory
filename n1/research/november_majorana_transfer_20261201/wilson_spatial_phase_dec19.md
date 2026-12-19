# Signed Wilson pressure beyond the one-loop mass

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

Use [upper kinetic (1)–(2)](wilson_spatial_symbol_dec19.md)
at **4ad69f490ad4d88b934b09c943beb0103a80ee5e**.
Use $D_0,K,H_m,\alpha_*,g,\beta,\ell,L_a$ there and
[plane phase §§1–6](wilson_plane_phase_dec19.md) with its
negative exponent and divisor $\operatorname{Pf}(C)$.
Write $J=C\,\mathrm{chir}$, $P_m^\eta$ for the true oriented
Pfaffian divided by this divisor, $I^\eta$ for the full integral,
$d\mu_\beta$ for the unnormalized Wilson gauge weight times
probability Haar, and $Z_4=I^{(4)}[1]$ at all-antiperiodic spin.
Use every real spin seam $\eta$. Fix $\epsilon>0$ and take
$$
       m=-u,\qquad (\alpha_*+\epsilon)g^2\le u\le1/2592,\qquad
       \beta=4/g^2,\quad \beta/\log N\ \text{in a compact
       positive interval}.                                         \tag{1}
$$

## 1. A shifted gap and the sign on zero-rank fields

Use the kinetic bound with tolerance $\epsilon/4$.
On the torus tiled by the cells there take its $Q$.
We may also compute this $Q$ on one auxiliary link assignment
within $\beta^{-100}$ of the actual links, keeping the actual
links in the Dirac matrix. Then
$$
        K\le\rho H_0^2+(\alpha_*+\epsilon/2)g^2 1+C Q
$$
since the bounded local shifts change in operator norm
by $O(\beta^{-100})$. Use the extra coordinate projections
of that theorem for all sites within distance six of a
face above a sufficiently small fixed chord threshold,
including in the auxiliary version. Halving that threshold
before testing covers perturbations.

For $u\le b\le1/2$, $t\ge0$,
$$
 \boxed{\displaystyle
       \sigma_{\min}\big(H_{-b}+\mathrm i(Q+t1)\big)
                           \ge c_\epsilon (b+t) .}                  \tag{2}
$$
Let $z$ be a unit column and $v$ the norm after applying this
matrix. The imaginary pairing gives
$t+\langle z,Qz\rangle\le v$ and
$\|(Q+t1)z\|\le C\sqrt v$ if $v\le1$. Multiplying by
chirality, which commutes with $Q$, gives
$\langle z,Kz\rangle\ge b-v$ by the real part. Thus
$$
 b-v\le2\rho b^2+C_\rho v+(\alpha_*+\epsilon/2)g^2 .
$$
The last mass term is at most
$(1-\epsilon/(2(\alpha_*+\epsilon)))b$. Choose $b_0>0$
with $2\rho b_0\le\epsilon/(4(\alpha_*+\epsilon))$.
This gives $v\ge c_\epsilon b$ for $b\le b_0$.
For $b_0\le b\le1$ use the
[signed remainder (4)–(5)](../joint65_20261211/averaged_curvature_count_dec12.md).
Its absolute multiplication bound is at most
$b_0^2/2+C Q$ by the fixed-threshold marks, taking the
threshold below $b_0^2/240$. Thus
$$
 b_0^2/2-Cv\le\|H_{-b}z\|^2\le C'v
$$
when $v\le1$. The case $v>1$ follows with $v\ge t$.
This proves (2), including the extended upper endpoint one.

If every rank vanishes, the original matrix has the same
gap at $t=0$. The original plaquettes are in the strict
index collar, since we also take the fixed threshold below
$1/2048$. All real seams have positive $P_m^\eta$ by the
[adjoint index and charge calculation](wilson_restricted_sign_dec12.md)
continuing from $-1$ down to $-u$, also along the Hermitian
phase interpolation there. These statements use no probability
estimate. The shifts will be removed.

## 2. Two grids and the pressure bound

Let $T$ and $d$ be the least powers of two at least
$\beta^{1/4000}$ and $\beta^{1/2000}$ respectively and put
$D=d L_a$. For this section use a regular torus $2D\mid N$,
with $V=N^4$, $M_D=V/D^4$. Use a forward grid of closed
$L_a$-cells and the exact $Q$ of §1 on the original links.
Let $h_B$ be the reflection-invariant integer upper bound
$h_B^+$ of upper kinetic (2), including the marked cubes of
plane phase §3 for the reference filling. It dominates the
total ranks used by cell $B$. We take a contribution of at
least one per marked fixed cube, increasing the fixed coefficient
of the corresponding high-face budget if necessary. This
retains (2) of upper kinetic. For prescribed integers $j_B\ge0$
write $\Omega=\{h_B=j_B\ \text{in every cell}\}$,
$h=\sum_{B\ \mathrm{cells}}j_B$.

Fix a grid of $16L_a$-cells with boundaries on $L_a$ planes.
Within these cells allow additional rectangular boxes $B'$
of $L_a$ through $2L_a$ bonds per side, of fixed bounded
site multiplicity, with arbitrary integer starts and any
coordinate reflections. Use their own rank majorants
$h_{B'}^+$ of upper kinetic (2). Take any fixed $a\ge0$,
and define the nonnegative scalar
$$
 U=\exp\left(a\ell\sum_{\substack{B'\\\mathrm{additional\ boxes}}}
                                      h_{B'}^+\right).
$$
In particular $U=1$ is allowed. For sufficiently small fixed
$c_0>0$ use the singular-value product $C_m^\eta(c_0/\beta)$
of plane phase §1, once per skew pair and floored at $c_0/\beta$.
We prove
$$
 \boxed{\displaystyle
 \frac1{Z_4}\int_\Omega C_m^\eta(c_0/\beta)U\,d\mu_\beta
 \le \exp\!\left(M_D e^{-c\beta/\ell^8}-c h\beta/\ell^8\right).}    \tag{3}
$$
The constant depends on the fixed choices including $\epsilon$.
No change of mass or absolute value is made in the denominator.

### A signed bound on translated $D$-cells

Translate the $D$-grid independently by multiples of $16L_a$
in each axis, keeping all small and additional boxes intact.
Assign each of the latter to its containing $D$-cell $E$.
Let $U_E$ be the corresponding part of $U$. On any simultaneous
alternating repetition of one $E$, write $\mathcal R$ for
the copies with their actual links, using conjugation and
reflected paths as in [signed cells §2](wilson_cell_seminorm_dec15.md).
Every extra list has bounded site multiplicity after repetition,
since at most sixteen copies meet at a wall. For fixed $p>0$,
by upper kinetic (2),
$$
 \log\mathbb E_{\rm g}(\mathcal R U_E)^p
                          \le M_D e^{-c_p\beta/\ell^8}.              \tag{4}
$$
Indeed expand by subsets with positive integer values on
each selected box, paying the joint tail on that subset.
There are at most $C d^4 M_D$ boxes. Each integer sum is
bounded by $\sum_{l\ge1\ \mathrm{ranks}}
\exp((p a\ell-c\beta/\ell^8)l)$. The polynomial $d^4$
is absorbed by decreasing $c_p$.

Let $G_E$ be the event that all constituent $h_B$ vanish.
On a repetition of $1-G_E$, every repeated cell requires
at least one such positive rank. On a repetition of
$G_E(U_E-1)$ every cell requires a positive additional
rank. Either event has pure probability at most
$\exp(-c M_D\beta/\ell^8)$ by (2) of upper kinetic,
with at most $(C d^4)^{M_D}$ witness choices.
Apply [the clipped second moment (2)](wilson_signed_marks_dec12.md)
at $1/\beta$, which dominates the lower clip, and Hölder
with powers $2,4,4$ to the clip, $U$ and the event. The log
cost per cell from the second moment is at most
$$
       C D^4\beta^{-221/220}
               \le C'\beta^{2+1/500-221/220}
                      =o(\beta/\ell^8).                             \tag{5}
$$
Since $\|1\|_\square=1$ for the scalar seminorm with
$\|F\|_\square^{M_D}=|I^{(4)}[\mathcal R F]|/Z_4$,
the triangle inequality gives
$$
       \|G_E U_E\|_\square\le 1+e^{-c\beta/\ell^8}.
$$
Here $G_E$ also denotes its indicator.

Take arbitrary local scalars on $E$ bounded in modulus by
$U_E$ times the sector restrictions there, and $k$ ordered
unit or smaller deterministic site rows anywhere. On
repeating a cell with $h_E=\sum_{B\subset E}j_B>0$,
the same estimate gives the rooted log cost at most
$-c h_E\beta/\ell^8$ in addition to row costs. In fact the
integer test on every repeated $L_a$-cell must satisfy
the prescribed lower bound, and (5) is absorbed by one
positive rank. The row cost on the repetition is at most
$(\beta/c_0)^{k'/2}$ by the complementary minor bound for
$k'$ rows. At $h_E=0$ the repetition on its support has
positive Pfaffian and inverse bound $C_\epsilon\beta$
by (2). Take the modulus of the scalar and use the
inverse minor bound on this support, then the estimate
for $\|G_E U_E\|_\square$. By the four signed slab
inequalities with ordered rows, the resulting bound on
the full integral divided by $Z_4$ is
$$
        (C_\epsilon\sqrt\beta)^k
        \exp\{M_D e^{-c\beta/\ell^8}-c h\beta/\ell^8\}.              \tag{6}
$$
The spin basis cost is at most $12^{2k}$ and the repeated
row count has mean $k$. This holds on every allowed translation
of the $D$-grid, with the same constants.

## 3. A rank bound for the phase

If $h=0$, the clip equals the positive vacuum on the support
by (2) with $c_0$ small. Equation (6) proves (3) directly.
For $h>0$ fix the lists of marked cubes and the successful
net assignments of [plane phase §3](wilson_plane_phase_dec19.md).
The proof there gives a field $U'$ with maximum chord at
most $1/8192$, changing at most $C h$ links, all with
marked endpoint coordinates dominated by $Q$. As there,
these lists and assignments cost at most $\exp(C h\ell)$
and their success events are products of closed $L_a$-cell
tests. Covering by successful choices is used on the positive
left side of (3) only.

Use the three segments of plane phase §4 for $M(t)$,
with $Q$ held fixed on the original links. First add
$\mathrm i Q$ at $H_{-1/2}(U')$, then return the links by
linear operator interpolation to $H_{-1/2}(U)$ with this
shift, and finally decrease $b$ to $u$ at $H_{-b}(U)+\mathrm i Q$.
As in that proof, on the first two segments the imaginary
pairing and the coordinate marks give
$\|H_{-1/2}(U')z\|\le v+C\sqrt v$ for a unit column and
$v=\|M(t)z\|\le1$. Thus the gap there is fixed.
On the last segment use (2). For a sufficiently small $c_0$
all segments have gap at least $c_0/\beta$. The initial
orientation is positive by the fixed collar. With
$$
 p_*=\operatorname{Pf}(-J[H_{-u}(U)+\mathrm iQ])/\operatorname{Pf}(C)
$$
the rank and phase identities of plane phase (7)–(9) give
$$
 \begin{aligned}
 p_*&=e^{\mathrm i\Theta}|p_*|,\qquad
 C_m^\eta(c_0/\beta)\le(C\beta)^{h/2}|p_*|,\\
 \Theta&=\tfrac12\int_{\rm path}
       \operatorname{Im}\operatorname{Tr}(M(t)^{-1}M'(t))\,dt,
                  \qquad |\Theta|\le C h\ell .
 \end{aligned}                                                       \tag{7}
$$
Indeed the first two derivatives have rank at most $C h$.
On the last segment use
$-\operatorname{Tr}((M^{-1})^\dagger Q M^{-1}\mathrm{chir})$
for the imaginary trace. The factor before chirality has rank
at most $h$ and norm at most $C/b$ by the inverse difference
identity. The comparison of products uses the displacement
by at most $h$ singular slots and the gap at the shifted
endpoint. These estimates include singular unshifted fields.

## 4. Short Chebyshev factors before translating the grid

Use the Hermitian dilation of $M(t)$ and the polynomials
$R_j$ of [plane phase §5](wilson_plane_phase_dec19.md) with
lower endpoint $c_0/\beta$ and fixed upper endpoint $\Lambda$.
Choose $\Lambda$ above the norm on **every** field including
unsuccessful net assignments. For fixed lists, use the assigned
replacement constants on their links everywhere and the
actual Borel $Q$ on every field. It has bounded norm by overlap.
For the trace starts and the first two derivatives, use the
list of positive-budget cells on the chosen sector and the
marked substitutions. This need agree with (7) only on the
sector with successful assignment.

As in plane phase (11), in each inverse use differences
$R_j-R_{j-1}$ for $j\ge1$. They have norm
$\le C\beta e^{-c j/\beta}$ on the sector. Group the terms
$\theta_j$ of $\Theta$ by total index, using two inverses
on the last segment and one otherwise. With small fixed
$\gamma>0$,
$$
       \sum_{\substack{j\ge1\\\mathrm{series}}}
                 e^{\gamma j/\beta}|\theta_j|
                             \le C h\beta^4 .
$$
Keep Taylor orders through $k=\lceil C_1 h\ell\rceil$ in
$e^{-\mathrm i\Theta}$ and total index through
$J_*=\lceil C_2 h\beta\ell^2\rceil$. For sufficiently large
successive fixed $C_1,C_2$, the retained sum $F_*$ satisfies
$|F_*-e^{-\mathrm i\Theta}|\le1/2$. The real phase Taylor
error is at most $(C h\ell)^{k+1}/(k+1)!$. For the index
tail use
$$
 e^{-\gamma J_*/\beta}\sum_{\substack{0\le l\le k\\
                            \mathrm{Taylor\ orders}}}
          (C h\beta^4)^l/l!
              \le \exp(-\gamma J_*/\beta+C_3 h\ell^2)
$$
by $h^l/l!\le e^h$. We must not expand the entire degree
$O(J_*)$ into stencil steps at cost $O(J_*\ell)$ in log.

For each difference polynomial on $[-\Lambda,\Lambda]$
the absolute supremum is bounded by $C(1+j)^2$.
Indeed $|p_j|\le1$ there for the Chebyshev quotient
$p_j$ defining $R_j=(1-p_j)/x$ in plane phase §5.
The argument of the numerator ranges from $-1$ through
the denominator argument, and $T_j$ increases above one.
Markov's polynomial derivative inequality and $p_j(0)=1$
give the bound, also at zero. Expand in $T_i(x/\Lambda)$
with degree at most $2j$, paying at most $C(1+j)^3$ in
coefficient sum by the cosine integral.

Now split a Chebyshev term by
$$
 T_{2i}=2T_i^2-1,\qquad T_{2i+1}=2T_iT_{i+1}-T_1
$$
until every factor has degree at most $T$, as in
[nested cuts (2)](wilson_nested_cuts_dec13.md).
For starting degree at most $2j$ there are at most
$C(1+j/T)$ leaves, and the same bound on split nodes
in a complete balanced tree. Indeed after
$\max(0,\lceil\log_2(2j/T)\rceil)$ rounds all degrees fit.
The coefficient sum of this splitting is at most
$\exp(C(1+j/T))$ by the product rule and the two recursions.
Insert intermediate site and fiber indices **at the leaves**.
Each step has at most $\beta^C$ choices since its range
is at most $C T L_a$ with bounded fiber. Each leaf entry
has modulus at most one on every field, and its link
support is in a cube of radius $C(T+1)L_a$. The extra
$L_a$ allows the entire cell dependence of a projection.
The range and support hold for fixed reference substitutions,
for the dilation, and for adjoints. A trace starts at a
$Q$ summand in a positive cell or at a changed link,
with at most $C h\beta^C$ choices, including its entries.
Decompose $Q$ into cells at that start. Other constant
spin factors and the path parameters cost a fixed factor
per trace.

For clarity the total log cost before expanding any leaf
at a wall is at most
$$
           C h\ell^2+C (k+J_*/T)\ell .                              \tag{8}
$$
For $l\le k$ traces choose the segment and hence at most
$2l$ positive indices of total at most $J_*$. The number
of index choices for $r'\le2k$ indices is
$\binom{J_*}{r'}\le(eJ_*/r')^{r'}$ for $r'>0$.
Its log is at most $C k\ell$ since $2k<J_*$ eventually
and $J_*/k\le C\beta\ell$. By concavity
$\sum\log(1+j)\le r'\log(1+J_*/r')\le C k\ell$.
The $h^l$ trace-start choices are paired with $1/l!$
as above. The remaining log costs are bounded by the
number $C(k+J_*/T)$ of leaves times $C\ell$.
This works for arbitrarily large sector rank $h$.

## 5. Taking the modulus and removing the shifts

On each successful sector use $|p_*|\le2\operatorname{Re}(p_*F_*)$.
Apply (7) and expand the shift in $p_*$ into the original
Grassmann integral. Each projection of rank $q$ contributes
a skew form whose powers above $q/2$ vanish. Expand in site
coordinates after that truncation. The word uses at most $h$
rows, with coefficient sum at most $\exp(C h\ell)$ by the
bounded powers of $L_a$ per entry and at most $h$ nonempty
projection terms. The coefficient functions of these rows
are bounded after normalization and depend on individual
$L_a$-cells, also for enlarged coordinate projections.
Nothing has been divided by the unshifted Pfaffian.

Use the triangle inequality with the cost (8), including
the ordinary integral over segment parameters. For each
fixed resulting **uncut** integral, choose a translation
of the $D$-grid. The expected number of leaf cubes touching
a wall in a uniform such translation is at most
$$
       C(k+J_*/T)\,(T+16)/d .
$$
Indeed the possible translations are spaced by $16L_a$.
Thus some translation has at most that many hits. The
choice is made for fixed scalar supports before applying
(6), independent of the links. No extra summation over
translations is required. On a hit expand the degree-$T$
leaf into monomials using the Chebyshev recursion. The
log cost is at most $C(T+1)\ell$ per hit since every
stencil entry has at most $\beta^C$ choices of the next
site and summand, and is a bounded function of one
$L_a$-cell after decomposing $Q$. An original link is
assigned to a containing cell. Adjacent $L_a$-cells are
never bisected, and every unhit leaf already belongs to
one $D$-cell. The additional majorants $U_E$, success
events and sector restrictions still factor on this grid.
Therefore each remaining integral obeys (6).

The combined log cost besides (6) is bounded by
$$
 C h\ell^2+C(k+J_*/T)\ell
       \big(1+(T+1)(T+16)/d\big)
 \le C' h\ell^3(1+\beta/T+\beta T/d)=o(h\beta/\ell^8).
$$
Here $T$ grows as a fixed positive power and $d\ge T^2/4$.
This absorbs all rank and phase losses and proves (3).

## 6. Large cells at regular periods

Sum (3) over all integer budgets. The geometric factors
cost at most $\exp(M_D d^4 C e^{-c\beta/\ell^8})$.
Consequently for arbitrary additional boxes as above, even
without the restriction to the $16L_a$ cells,
$$
 \boxed{\displaystyle
 \frac1{Z_4}\int C_m^\eta(c_0/\beta)\,
  \exp\!\left(a\ell\sum_{\substack{B'\\\mathrm{additional\ boxes}}}
                  h_{B'}^+\right)d\mu_\beta
              \le \exp\!\left(M_D e^{-c'\beta/\ell^8}\right).}       \tag{9}
$$
For the extension assign each box strictly inside one
$16L_a$ cell using the offsets $0,8L_a$ per direction.
Hölder on the **positive clipped measure** with sixteen
classes reduces to the proved case with $16a$. Each class
can use its own forward subdivision and sector sum. This
argument does not compare two signed integrands pointwise.

Take $L$ divisible by $D$, bounded by a fixed power of
$\beta$, with $2L\mid N$. In each closed $L$-cell allow
a bounded scalar $F$ majorized in modulus by the exponential
in (9) on a list of additional boxes contained in that
cell, with bounded site multiplicity there. For $j$ active
cells and $k$ ordered deterministic unit site rows,
at every fixed $A_0>0$ eventually
$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\left[
       \prod_{\substack{\mathrm{active}\\\mathrm{cells}}} F
                 \prod_{i=1}^{k}\lambda(v_i)\right]\right|
       \le (C_\epsilon\sqrt\beta)^k \exp(j\beta^{-A_0}).}            \tag{10}
$$
Repeat each active cell with signed slabs and ordered rows
as in (6). Its repeated list has bounded multiplicity. Use
complementary minors at $c_0/\beta$ and (9), then the
$(L/N)^4$ power. The log price per active cell is
$(L/D)^4 e^{-c'\beta/\ell^8}<\beta^{-A_0}$. A repetition
with no scalar and no rows costs one. With only rows the
same argument with $U=1$ absorbs the extra price into
a fixed factor per row, as the repeated row count is a
positive integer. Use the mean row count and spin basis
cost as in (6). This proves (10) for the full original
law, still on regular periods.

The [finite checks](check_wilson_spatial_phase_dec19.py) cover the
gap margin, Chebyshev splitting, composition count,
translated walls and the strict scale inequalities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
