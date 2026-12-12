# Complex mass control of the complete Wilson sheets on every period

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
[Sheet contacts](wilson_sheet_contacts_dec12.md)
**5ec54f28f853fb993318368092c85a306177ab19** and
[weighted high-spin bound](wilson_sheet_rosters_dec12.md)
**6e3952499c9c7de555dab31db2e1e9c9b807f720**.
The [pressure-centered disk](wilson_centered_mass_disk_20261212.md)
is due to ChatGPT GPT-6.2 with maintained exposition by
ChatGPT GPT-6 Astra Pro. Its proof is used below with the
all-period pressure estimate. We add a larger radius away
from a set of masses of controlled length and include the
unbounded angular placements of the original currents.

## 1. Centered radii

Use the [all-period Wilson family (1), (6)](wilson_all_periods_dec12.md)
on $N^4$, $N\ge36$ an integer, with
$4\le\beta=4/g^2\le B_0\log N$. Keep the full negative
Majorana exponent, normalization by $\operatorname{Pf}(C)$,
periodic spatial spin and gauge fields, and antiperiodic
temporal spin. Write $V=N^4$, $\tau=\log(1+m)$ for the real
logarithmic mass, and let $\tau$ vary on a compact interval
inside a larger compact interval with distance $d_0>0$
to its boundary. The corresponding masses belong to
$(-1,\infty)$. At fixed cutoff and coupling put
$p(\tau)=\log Z(\tau)$ for the original thermal partition,
and $f(\tau)$ for the log of its free Pfaffian.

For all sufficiently large $\beta$, throughout the larger
interval, there are fixed $A,L\ge1$ with

$$
 p''\ge0,\qquad |p'-f'|\le A V\beta^{-1/20},\qquad
                              |f''|\le L V.                          \tag{1}
$$

Indeed the [real pressure comparison (6)](wilson_all_periods_dec12.md)
holds with a further fixed enlargement in $\tau$. The
[free grid bound (2) and response proof §5](thermal_mass_response_dec12.md)
use reciprocal first and second moments of the free
singular value, bounded on every shifted grid by counting
four-dimensional shells. The spin shift is $\pi/N$ also
for odd $N$, so neither bound needs divisibility. Apply
the two secants of the convex pressure at
$\tau\pm\beta^{-1/20}$, with error
$C_J V(\beta^{-1/10}\beta^{1/20}+\beta^{-1/20})$.
Convexity is the original [operator-coefficient result](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md).
In particular (1) now applies to all members of the
$3\mid N$ Ward sequence beyond a common cutoff.

We give two choices of an outer radius $r$. The first works
at **every** center in the interior interval:

$$
 r=\min\left\{d_0/2,\
        \frac{1}{8(1+A V\beta^{-1/20}+\sqrt{LV})}\right\}.           \tag{2}
$$

The second takes any subinterval $I$ of the interior interval
of length $b>0$ and any $0<\eta<1$:

$$
 r=\min\left\{d_0/2,\ b/2,\
       \sqrt{\frac{\eta b}{16 V(L b+A\beta^{-1/20})}}\right\}.
                                                                         \tag{3}
$$

This works on $I$ except for a measurable set of length at
most $\eta b$. In particular on a fixed nontrivial interval
and for fixed $\eta$ the radius in (3) is bounded below by
$c_{I,\eta}/\sqrt V$ for large $\beta$. The exceptional set
depends on the cutoff. It need not avoid a critical mass.

Both choices give, for every applicable center,

$$
 \begin{aligned}
 0\le p(\tau+s)-p(\tau)-s p'(\tau)&\le\tfrac12 &&(|s|\le r,\ s\text{ real}),\\
 |Z(\tau+z)|&\ge\tfrac56 Z(\tau)e^{\operatorname{Re}(z)p'(\tau)}
                                           &&(|z|\le r/4).            \tag{4}
 \end{aligned}
$$

For (2) integrate (1) to give the upper bound
$2A V\beta^{-1/20}r+LVr^2/2\le1/4+1/128$.
For (3) discard the centers in $I$ where
$r[p'(\tau+r)-p'(\tau-r)]>1/2$. By nonnegativity and Fubini,

$$
 \begin{aligned}
 |\mathrm{discarded\ centers}|
 &\le 2r\int_I\int_{\tau-r}^{\tau+r}p''(y)\,dy\,d\tau\\
 &\le 4r^2 V[L(b+2r)+2A\beta^{-1/20}]
 \le \eta b .
 \end{aligned}
$$

Convexity gives the first line of (4) at every remaining
center. The discarded set restricts only the assertion
about the **larger radius**. It changes no integration.

To recall the complex argument, the physical transfer at
$\tau+z$ is a sum of its positive operator coefficients
times $e^{a(\tau+z)}$ for the hole numbers $0\le a\le6N^3$.
By Cauchy–Schwarz with the positive coefficients it factors
as the two square roots of the transfer at $\tau+s$ around
a contraction, where $s=\operatorname{Re}z$. Thus
$|Z(\tau+z)|\le Z(\tau+s)$ by Schatten Hölder. For
$F_c(z)=Z(\tau+z)e^{-z p'(\tau)}/Z(\tau)$ we have
$|F_c|\le e^{1/2}<2$ on $|z|\le r$ and
$F_c(0)=1,\ F_c'(0)=0$. Cauchy's bound on the remaining
series gives $|F_c-1|\le2(1/4)^2/(1-1/4)=1/6$
on $|z|\le r/4$, proving (4) with the original constants.
No assumption about positivity of the coefficients of a
scalar trace of a noncommuting product is needed.

## 2. Coherent rows at complex mass

Write $m_z=e^{\tau+z}-1$, $m_s=e^{\tau+s}-1$.
In the full spatial Fock space let $F_z,F_s$ be the canonical
densities at the indicated masses. They have the same pairing
factors and diagonalize the middle hole factor in the same
spatial eigenbasis at fixed links. An eigenvalue of the
one-body matrix there is $w+e^{\tau+z}$, where
$0\le w\le6$ is an eigenvalue of the positive spatial Wilson
form. Its modulus is bounded by $w+e^{\tau+s}$. Products
over all hole subsets and the common pairing congruence
therefore give

$$
                   \|F_s^{-1/2} F_z F_s^{-1/2}\|\le1 .               \tag{5}
$$

This is pointwise in the spatial links. It also follows
from the coefficient argument in §1 before the Gauss average.

For the **joint** current insertions we need a further
fact. On $|z|\le r/4$ the estimate for spatial sums of odd
blocks in [contacts §3](wilson_sheet_contacts_dec12.md)
holds also for $F_z[\mathcal O]$ normalized by $F_s^{-1/2}$
on both sides. To see this, sort the joint Berezin monomial
with its sign, giving the canonical annihilation list, $F_z$,
then the creation list. Move the creation list through
$F_z$ to the left and factor out the contraction (5) on
the right. The remaining linear letters are

$$
 F_s^{-1/2} c_i F_s^{1/2},
 \qquad F_s^{-1/2} (F_z c_i^\dagger F_z^{-1}) F_s^{1/2}.              \tag{6}
$$

The inverse here exists since the real parts of
$w+e^{\tau+z}$ are bounded below by a fixed positive
constant for large $\beta$. The conjugation by $F_z$
has exponentially decaying one-body rows. Indeed use the
[triangular conjugation formulas (1), (3), (6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
continued as rational functions of the mass. The transpose
of the spatial inverse stays a transpose, and the pairing
matrices and their adjoints are mass independent. These
identities hold by analytic continuation from the real
interval, without conjugating the complex mass. In the
[inverse walks (9)](wilson_mixed_moments_dec12.md) the
ratio of absolute coefficient sums is at most
$3/|3+e^{\tau+z}|$, bounded strictly below one in this
domain.

The real half similarities in (6) have the same spatial
decay. For completeness let $S_s$ be the real-mass
one-body conjugation matrix. It is positive, its spectrum
is in a compact interval inside $(0,\infty)$, and its
matrix elements decay exponentially by the same walks.
For each fixed site $x$ conjugate by the diagonal weight
$e^{\gamma\,{\rm dist}(x,y)}$ on all slots at $y$.
The norm of the change to $S_s$ is at most $C\gamma$
for sufficiently small $\gamma>0$, by the block row and
column sum test and the distance triangle inequality.
On a fixed contour away from zero around the positive
spectral interval, the resolvents of the conjugated
matrices stay uniformly bounded by a Neumann series.
Contour integration gives a uniform bound on the conjugated
powers $S_s^{\pm1/2}$. Reading the column based at $x$
and taking adjoints yields exponential decay of entries
in both orders.

Thus the rows in (6), and their adjoints, have coefficient
vectors decaying uniformly exponentially away from their
base sites. Any scalar anticommutator between such rows
is bounded by $C e^{-c\,{\rm dist}(x,y)}$, by convolution
of these two decays and the canonical algebra. This
includes unlike types even though the second row in (6)
need no longer be adjoint to the first. The odd-block
anticommutation and cross-contraction sums of contacts
(5)–(6) now apply verbatim to the remaining operator
before (5). A derivative of $F_z$ in a spatial link
still inserts a pair on that bond in the joint coherent
map, since the differentiated hopping is mass independent.

## 3. Complete analytic bound

For the exact ordered coefficient $A$ of [sheet rosters §1](wilson_sheet_rosters_dec12.md)
at complex logarithmic increment $z$, write $A_z$. For any
fixed $k$, any $\epsilon>0$ and either radius at its admitted
centers we have

$$
 \boxed{\displaystyle
    \sup_{|z|\le r/4,\ t_i,\ f_i}|A_z(t_1,\ldots,t_k)|
                        \le C_{J,k,\epsilon}\beta^{k/2+\epsilon}.}   \tag{7}
$$

The profiles have spatial squared norm at most one. Here
the denominator is $Z(\tau+z)$ and all the shifts,
placements and coincidences are those of the original
finite Berezin function, which is holomorphic after (4).

For the proof take all $G$ factors in [contacts (8)](wilson_sheet_contacts_dec12.md)
at **real** mass $m_s$. On every unmarked slice put (5)
between them. Its norm costs one including on all
Gauss sectors. On a marked slice use (6) with (5) at
the far right of the middle multiplication. All private
electric derivatives have the same placement rule as
at real mass. In moving them through the complex central
slice, differentiate the entire original density before
using (5)–(6). Each remaining angular endpoint uses the
[weighted label bound (3)](wilson_sheet_rosters_dec12.md)
at real mass. The fixed-contact and exclusion sums
of contacts §§4–5 therefore cost the same powers of
$\sqrt\beta$ with the arbitrarily small static loss,
and all $2N$ real half transfers supply $Z(\tau+s)$
times this static loss. Finally

$$
       \frac{Z(\tau+s)}{|Z(\tau+z)|}\le\tfrac65 e^{1/2}
$$

by (4). This proves (7) with no power of spatial volume.
At $z=0$ all modifications in the middle matrices disappear.
At any $z$ there is no division by the Pfaffian of a
spacetime gauge configuration. The common vacuum lower
bound (4) gives no nonzero lower bound for the physical
mixing determinant.

[Finite checks](check_wilson_sheet_mass_disk_dec12.py)
test the centered exponents, full hole factors, complex
row order and the curvature budget.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
