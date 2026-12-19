# A Wilson site potential with one polynomial per subinterval

19 December 2026 UTC. Li Botao, human operator. OpenAI Codex GPT-6
/root, derivation and checks. [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
november-majorana-source-pressure-20261201, Wilson–Majorana. C14 and C18 at B08,
D01 and E07. Earlier project results are cited at main
**f2b51c579cf9a6fb72dd770020e76d6913accfc5**.

## 1. Site lists

Use the definitions of $u,s,r,L_a,\beta,\ell,C_*,c_0,K_1$ in
[the line calculation (8)](wilson_line_sign_dec19.md). Here $N$
is any sufficiently large integer. Equations (5)–(7) there are
deterministic identities and form bounds on individual lifted
intervals, and (9) is arithmetic. These are the only line bounds
used here. In particular the pure probability estimate (1) and
the regular-cell passage test (11) there are **not** used on
an arbitrary period. [Signed cuts §§2–6](wilson_line_cuts_dec19.md)
use probability estimates on auxiliary regular tori only,
with the original lists passed through the cuts. Keep the original negative-exponent
Wilson–Majorana law with charge divisor, periodic links, real spin
seams $\eta$ and $m=\pm u$. All shifts below are auxiliary.

Fix $0<\sigma<1/20$, $A\ge\max(10^8,1000/\sigma)$ as in
[the curvature penalty §§1, 5–6](wilson_curvature_penalty_dec16.md).
For each $i<j$ partition the longitudinal coordinate $i$ into
intervals with $s$ through $2s-1$ bonds by putting the remainder
in the last interval. Use all transverse positions, so the
lower anchors along each such interval form one top strip $I$.
Subdivide recursively into integer halves differing by at most
one down to singletons. Keep **all** nodes of each tree.
Attach to the initial anchor of each node the statistic
$$
 Y_I=|S_d|^2/d+d^{-2}
       \sum_{\substack{1\le k\le d\\{\rm prefixes}}}|S_k|^2
$$
of line estimate (2), with $d$ its own length. At every site $x$
include also the individual deficits $E_f$ of all faces in its
closed cube of maximum radius five. Denote the resulting list
by $\mathcal L_x$. Every face belongs to at most $C\ell$ supports
in the whole family and $|\mathcal L_x|\le C\ell$. This counts
the same individual face at different sites as separate occurrences.

For each statistic $Y$ use the following upper bound $B_Y$ and
threshold $l_Y$ with $T$ fixed sufficiently large before $K_1$.

| $Y$ | $B_Y$ | $l_Y$ |
|---|---:|---:|
| $Y_I$ | $2d$ | $T\ell^2$ |
| $E_f$ | $2$ | $T\ell^2/4$ |

For $h=1,2$ define the probability polynomial and site function
$$
 \begin{aligned}
 Q_Y(h)&=\Pr\left\{\operatorname{Bin}
       \left(\lceil\beta B_Y/2\rceil,Y/B_Y\right)
                                   \ge3h l_Y/4\right\},\\
 q_x&=1-\prod_{Y\in\mathcal L_x}(1-Q_Y(2)).
 \end{aligned}                                                       \tag{1}
$$
All lie in $[0,1]$. For every sufficiently large fixed $D_0$
and large $\beta$ the two binomial tails give
$$
 \begin{aligned}
 \beta Y\le h l_Y&\ \Longrightarrow\ Q_Y(h)\le\beta^{-D_0},\\
 \beta Y\ge2h l_Y&\ \Longrightarrow\ Q_Y(h)\ge1-\beta^{-D_0}.        \tag{2}
 \end{aligned}
$$
Indeed the mean lies between $\beta Y/2$ and $11\beta Y/20$.
The exponential moment at $\pm\log(4/3)$ gives
$e^{-h l_Y/100}$ for the respective errors. Each prefix uses
ordered transports of length $O(d)$, hence $Y_I$ is polynomial
of degree $O(d)$ in the real fundamental coordinates. The degree
of $q_x$ is at most $C\beta s^2\ell\le\beta^2$ eventually.
Both the face and strip statistics are independent of the spin seam.

## 2. Global and local forms

With $q$ multiplication by $q_x$ on all twelve components,
$K=\operatorname{Re}D_W^\eta(0)$ and
$H_m=\mathrm{chir}\,D_W^\eta(m)$ we have
$$
 \boxed{\displaystyle
       H_{-1}^2\ge1-\frac{\sigma}{100}(K+u1)-121q .}                 \tag{3}
$$

Call a face high if $\beta E_f>4l_{E_f}$. For each high face
bound the original path terms directly by absolute endpoint
squares. The represented chord is at most two. By the
[commutator expansion §2](wilson_onsite_gap_dec13.md) the total
absolute weight of spin coefficients is at most $6(2+1+1+1)=30$.
For a fixed term both endpoint maps are translations. Thus
this charge costs at most 60 per site, only on sites with
$q_x\ge1-\beta^{-D_0}$. On the low faces use (5)–(6) of the
line estimate. The error is bounded by
$\zeta\langle z,Kz\rangle+C_\zeta T\ell^2\|z\|^2/\beta$
for arbitrary fixed $\zeta>0$, with the second coefficient $o(u)$.

A node passes if $\beta Y_I\le4T\ell^2$. From each top strip
stop at the first passing nodes, splitting only failed nonsingletons.
A failed singleton has $Y_I=2|\operatorname{Im}U_f|^2\le4E_f$,
so it is high. Thus every low linear term belongs to a stopped
passing interval. Complete (6) of the line estimate on each such
interval by adding and subtracting the high linear terms in it.
The subtractions cost at most another 60 per site on the same
high-site list, since $\|2[v]_\times\|\le2$ for the imaginary
part $v$ of a unit quaternion. The original high charge and
these subtractions together cost at most
$120(1-\beta^{-D_0})^{-1}\langle z,qz\rangle$.

Write $\mathcal E_I$ for covariant edge energy on the anchors
of $I$ and $\|z\|_I^2$ for their squared norm. The second line
of (7) in the line estimate bounds the complete linear form by
$$
 \begin{aligned}
 (\zeta+C_\zeta T d^3\ell^2/\beta)\mathcal E_I
 +\left(C\sqrt{T\ell^2/(\beta d)}
              +C_\zeta T d\ell^2/\beta\right)\|z\|_I^2 .            \tag{4}
 \end{aligned}
$$
The energy error tends to zero by (9) there. Also
$s\ell^2/(\beta u)\le C\ell^4/(\beta^2u^3)\to0$.
On a passing top the square-root coefficient is at most
$C\sqrt{T/K_1}\,u$.

For any other stopped node, its parent of length $d'$ failed,
with $d'\le3d$. Its initial site $y$ has
$q_y\ge1-\beta^{-D_0}$. Telescoping in the parent gives
$$
 \sqrt{\frac{T\ell^2}{\beta d}}\|z\|_I^2
 \le C\sqrt{\frac{T\ell^2}{\beta}}\,
       (\sqrt d\,|z(y)|^2+d^{3/2}\mathcal E_{\rm parent}).
$$
Each site or edge enters at most $C\ell$ parent charges including
all planes. The last two costs sum to
$o(1)(\langle z,qz\rangle+\langle z,Kz\rangle)$ because
$\ell^4s^3/\beta\le C\ell^{10}/(\beta^4u^6)\to0$.
The stopping intervals themselves have bounded overlap.
Choose $\zeta$ sufficiently small for the fixed coefficient of
$\mathcal E_I$, then $K_1$ sufficiently large relative to $T$
and $\sigma$. For large $\beta$ these bounds give (3).

If every top meeting the support of $z$ passes and every face
of the radius-five lists on the support is low, the proof
gives (3) **without** the $121q$ term for that column.
Indeed high terms can only cost at high sites and the parent
charge is unused on a passing top. This local statement also
holds by zero extension from a subcube.

## 3. The shifted inverse

Use precisely the dilation and inverse mesh of the curvature
penalty, with $J=C\,\mathrm{chir}$, $t\ge0$ and
$$
 \begin{gathered}
 B^\eta(t)=J[H_m+\mathrm i(q+t1)],\qquad E_*=|\log(1+m)|,\\
 b=u/512,\quad M=16,\quad n=\lceil16 A M b^{-1}\log\beta\rceil,
 \quad R=2n+8,\quad S=\lceil A\log\beta/E_*\rceil,\quad
 w=\lceil1/u\rceil .
 \end{gathered}                                                       \tag{5}
$$
This $B^\eta(t)$ is skew by the charge identity and site scalar
property of $q$. For a unit column set $v=\|B^\eta(t)z\|$. Then
$\langle z,qz\rangle+t\le v$, $|\langle z,Kz\rangle+m|\le v$.
For $m=-u$, $v\le1$, (3) and
$\|[(1-u)\mathrm{chir}+\mathrm i(q+t1)]z\|^2\le(1-u)^2+2v$
give
$$
 1-\frac{\sigma}{100}(2u+v)-121v
             \le\|H_{-1}z\|^2\le1-u+7v .
$$
Thus $3u/4\le129v$. At positive mass $v\ge u$ by the real
part. Use $v\ge t$ for $t\ge1$ to conclude
$$
 b\le \sigma_{\min}(B^\eta(t)/(1+t))
                    \le\|B^\eta(t)/(1+t)\|\le M .                  \tag{6}
$$

For a selected factor starting at $x_0$ require $\beta Y\le2l_Y$
on all lists attached in radius $3R$ and every top meeting
that radius. Include each listed test only once in this
selection. All link supports fit in radius $4R$ since $s/R\to0$.
On passage, $q_x\le C\ell\beta^{-D_0}$ inside $3R$ and (3)
without the potential holds on radius $R$. In particular there
$$
                  H_m^2\ge (1-\sigma/50)u^2 1+u K .
$$
Indeed at $-u$ use
$H_{-u}^2=uH_{-1}^2+(1-u)H_0^2-u(1-u)1$
and then combine the result with
$H_m^2=H_{-1}^2-1+u^2 1+2(1+m)K$ in weights $1-u,u$.
At positive mass use $\|D_W^\eta(u)z\|\ge u\|z\|$
in place of the first estimate.

Apply [local inverse (4)–(8)](wilson_local_decay_dec13.md) as
in curvature penalty §5. Its tilted remainder uses represented
chords at most $e=C\sqrt{T}\ell/\sqrt\beta$ in this neighborhood.
For the tilt $(1-\sigma)E_*$ the coefficient left on $K$
is at least $(1-\sigma/2)u-2u^2$ and the scalar in units
of $u^2$ is at least
$(1-\sigma/2)(1-\sigma/50)-(1-\sigma)^2-15e\ge\sigma/2$
eventually. The global rate uses (6) and the boundary error
uses $u(R-2w)/10000\ge(32\cdot16\cdot512/10000)A\log\beta-C$.
Thus all global and selected decay estimates used in curvature
penalty §6 apply with $D_0>50A$. They require $e\to0$ and
$u^{-1}\le\beta$, both valid here.

For $0\le t\le\beta^2$ take the degree parameter $n$ in the
[polynomial inverse from the Hermitian dilation §3](wilson_onsite_gap_dec13.md).
Write $Q$ for this inverse approximation, $Q_S$ for the
truncation to maximum cyclic distance at most $S$, and
$D=1-Q_SB^\eta(t)$. The residual before truncation is at
most $2\beta^{-32A}$ by (6). For sets $X,Y$ of radii at
most $w$ write $d$ for their minimum distance, using $d\le S$
for nonzero elements below. Use the following prices $b_i$
for additional scalars $F_i$, allowing the fixed-radius endpoint
polynomials of [inverse mesh §1](wilson_signed_mesh_dec15.md).

| $F_i$ | Ordinary price | Selected price |
|---|---|---|
| Entry of $D$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Element of $1_XQ_S1_Y$ between unit or smaller columns | $C u^{-1} e^{-E_*d/40000}$ | $C_\sigma u^{-1} e^{-(1-2\sigma)E_*d}$ |
| $q_x$ | $\beta^{-30A}$ | |

The first two ordinary bounds hold everywhere and the selected
ones on passage at the start site or a fixed $x_0\in X$.
This follows by the same truncation arithmetic in curvature
penalty §6. In detail, $E_*w\le4$, $w/R\to0$ and
$C(w^4+(S+1)^4)\le C'\ell^4 u^{-4}\le\beta^3$
by (8) of the line estimate. The spare factors
$e^{E_*S/40000}$ and $e^{\sigma E_*S}$ absorb the at most
$Cw^4$ removed blocks per row or column, at distances at most
$S+4w\le2S$. At $S,S+1$ the residual has at most nine stencil
blocks with multiplier bounded by $16(1+t)$.
The spare powers $A(1/40000-1/50000)>4$ and $\sigma A>4$
absorb $C(1+\beta^2)/u$. Closer in, use the untruncated
bound. At $t>\beta^2$ take $Q_S=(\mathrm i t)^{-1}J^{-1}$
and $D=-(H_m+\mathrm i q)/(\mathrm i t)$ with prices
$1/t,16/t$ only.

## 4. Majorants and independent site variables for cuts

As in curvature penalty §6 assume bounded overlap of the
selected radius-$4R$ cubes and bounded multiplicity of explicit
potentials at each site. Other ordinary matrix factors may
have arbitrary overlap. On all fields
$$
 \frac{|F_i|}{b_i}\le
  \prod_{Y\ {\rm assigned}}(1+\beta^{40A}Q_Y(h)).
                                                                         \tag{7}
$$
Use the selected lists with $h=1$ on selected elements, the
site list with $h=2$ on explicit $q_x$, and no list on the
other elements. A failed selection gives at least one filter
of size at least $1/2$ by (2), whereas the global bound on the
divided element is at most $\beta^{2A}$. For the potential use
$q_x\le\sum_{Y\in\mathcal L_x}Q_Y(2)$. Total face multiplicity in
(7) is at most $C\ell$ even for selected and explicit lists
together.

On first expanding a divided factor the absolute coefficient
sum is bounded by a fixed power of $\beta$ and each term has a
fixed number of ordinary factors. For the block expansion use
$Cw^8$ coordinate terms, and for the residual its at most nine
stencil terms. The dilation polynomial bound on the entire
interval is $2/b+n/M$. All reciprocal prices needed for these
two expansions are polynomial since $E_*d\le E_*S\le A\log\beta+1$
when the element is nonzero. At larger $t$ first cancel $1/t$.
Every resulting matrix polynomial, after its scalar bound is
extracted, is a polynomial of modulus at most one on $[-1,1]$
applied to a fixed-range Hermitian contraction. These are the
ordinary factors of [full cells §1](wilson_full_cells_dec15.md)
with one detail essential here.

For the expansion **only**, replace each $Q_Y(2)$ in the
stencil by an independent scalar in $[0,1]$ at its assigned site,
using the same variable at repeated occurrences of one list
entry. The resulting $q_x$ is still in $[0,1]$. Thus the upper
norm bound $M$ holds on this entire cube, even though (3)
need not hold there. The interval bound for the polynomial and
the normalized stencil bounds require only that upper norm.
With these variables the stencil has fixed hopping range, fixed
local link radius and degree at most a fixed power of $\beta$.
The genuine filters are substituted back for every evaluation
of the integral. This separation allows the
[cut argument](wilson_line_cuts_dec19.md) to keep (7) for intact
factors while paying for a split strip only when it is used.

[Finite checks](check_wilson_covariant_strips_dec19.py) test the
prefix statistic, parent charges, interval splitting and scales.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
