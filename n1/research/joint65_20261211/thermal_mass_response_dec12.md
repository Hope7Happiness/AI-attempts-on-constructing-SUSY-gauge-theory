# The pressure and the mass response across the signed interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **b9704aa5c4f0916506e6bb999584323ffc5ae4c4**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. A same-mass comparison

Keep the two [original thermal measures](retained_pressure_dec12.md),
$N=32\cdot3^j$, $V=N^4$, periodic space, antiperiodic spin in time,
$\beta/\log N$ in a fixed positive compact interval. Use each route's
own pure gauge integral $Z_{\rm g}$, vacuum $Z_m=\int p(D_m)d\mu_\beta$
and free matrix $D_m(1)$ at identity links with the **same** mass.
All comparisons keep the oriented Majorana coefficient $p$.

* For Wilson, $D_m=D_W(m)$, $\beta=4/g^2$, the canonical negative
  exponent and division by $\operatorname{Pf}(C)$. Take any compact
  interval $J\subset(-1,\infty)$, including in particular
  $[-1/2592,1/2592]$. The physical vacuum can be signed pointwise.
* For overlap, use $0\le m\le1$, the [positive exponent and charge
  form](../overlap_adjoint_20261205/measure_and_chiral.md), the
  [smooth collar](../overlap_adjoint_20261205/gauge_weight.md) and
  $D_m=m+(1-m)D$ with the [November half overlap, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).

Uniformly on these intervals,

$$
 \boxed{\frac1V\left|\log\frac{Z_m}{Z_{\rm g}\,p(D_m(1))}\right|
 \le
 \begin{cases}
 C_J\beta^{-1/10}&\text{Wilson},\\
 C(1+\log\beta)/\sqrt\beta&\text{overlap}.
 \end{cases}}                                                        \tag{1}
$$

The [earlier comparison (5)](retained_pressure_dec12.md) is sharper
in its Wilson window $|m|\le M/\beta$. Here (1) gives a rate even at
a fixed negative Wilson mass. The [November real lower budget](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L87-L135)
is a motivation for keeping the signed denominator. Its analytic
extracted scalar and complete complex density bounds remain separate
requirements.

## 2. The thermal grid

On a torus of common side $n$, write $q_m(k)$ for the singular
value of the free symbol at momentum $k$ in the principal cube.
The spatial momenta are multiples of $2\pi/n$, and time is shifted
by $\pi/n$. On Wilson put $w_i=1-\cos k_i$ for direction $i$. Then

$$
 \begin{aligned}
 q_m(k)^2
 &=\left(m+\sum_{i\ \mathrm{axes}} w_i\right)^2
    +\sum_{i\ \mathrm{axes}}\sin^2 k_i\\
 &=m^2+2(1+m)\sum_{i\ \mathrm{axes}}w_i
              +2\sum_{\substack{i<j\\\mathrm{axis\ pairs}}}w_iw_j
 \ \ge\ m^2+c_J|k|^2 .
 \end{aligned}                                                       \tag{2}
$$

The oriented free Pfaffian is positive by continuity from positive
mass with no zero on the shifted grid. On overlap
$q_m^2=m^2+(1-m^2)q_0^2\ge q_0^2$ by the unitary circle and
$q_0\ge c|k|$ by the [free symbol](../overlap_adjoint_20261205/free_anchor.md).
The number of momenta of norm at most $s$ is bounded by $C n^4s^4$,
including zero count below $\pi/n$. Integrating this estimate gives

$$
 \frac1{n^4}\sum_{k\ \mathrm{thermal\ momenta}}
 (|\log q_m(k)|+q_m(k)^{-1}+q_m(k)^{-2})\le C_J .
$$

There are six skew pairs per momentum. On Wilson the free log
density differs from

$$
 3\int_{[-\pi,\pi]^4}\log q_m(k)^2\,\frac{d^4k}{(2\pi)^4}
$$

by at most $C_J/n$. Indeed each directional derivative of the
symbol has norm at most one, so the log gradient away from zero
is bounded by $C_J/|k|$. Sum the cell diameter times this bound
over cells outside distance $4\pi/n$ from zero. The remaining
bounded number of cells and their grid values cost at most
$C_J n^{-4}(1+\log n)$ by (2). Differentiation in $m$ costs at
most $1/q_m$ in $\log q_m$, and a second derivative at most
$C/q_m^2$. In particular the free first and second mass derivatives
per site are uniformly bounded, also at zero.

## 3. A small torus inside the signed pressure comparison

On Wilson choose $n=2\lfloor\beta^{1/10}/2\rfloor$ and use the
ordinary thermal torus, with all its winding links. The
[surface estimate (1)](signed_surface_dec12.md) compares the
vacuum log densities at $n$ and $N$ with error $C_J/n$ by
subtracting the same joint infinite-volume limit. This holds
also for their pure gauge log densities. Indeed the pure transfer
in any direction is the positive central convolution between
spatial Wilson multipliers on gauge-invariant states. Its trace
gives exactly the normalized Haar integral. Omit the Fock factors
and the spin seam terms in [the spectral estimate (2)–(3)](signed_surface_dec12.md).
The identical power comparison leaves $C/n+C\log(1+\beta)/n^4$
at side $n$. This is at most $C'/n$.

Let $E$ be the sum of the fundamental half-trace deficits over
faces. Under the pure law at side $n$, for any fixed $a>0$ one
can choose $A$ independent of the coupling so that

$$
 \Pr_{\rm g}(\beta E>A n^4)
 \le e^{-A n^4/2} Z_{\rm g}(\beta/2)/Z_{\rm g}(\beta)
 \le e^{-a n^4}.
$$

The tree and independent-face bounds of the surface proof give
the middle ratio at most $e^{C n^4}(1+\beta)^6$.

**All links on the retained set.** Use the increasing-coordinate
tree from the origin and the operator norm of fundamental matrix
differences. **Every** path interchange costs at most the chord
of the elementary face it crosses. A product of $s$ such
interchanges with distinct faces costs at most $\sqrt{2sE}$
by unitary invariance and Cauchy–Schwarz. A nonwrapping edge in
the tree frame is within $C\sqrt{nE}$ of one, by sorting its
one added step past the later coordinate runs.

For direction $i$ let $H_i$ be the product around the full
$i$ circle at the origin. A wrapping edge starts with
$x_i=n-1$. First move its last step left across the later runs
of the tree word for $x$. The $n$ steps of direction $i$ are now
consecutive. Move this whole winding to the front across the
earlier runs. The other letters are exactly the tree word of
the endpoint. Each earlier direction uses one rectangle of size
$n$ by $x_j<n$, and the later directions use strips of width
one. For each pair of axes the two integer levels specify one
swap, also modulo $n$. Thus the wrapping edge in this frame is
within $C n\sqrt E$ of $H_i$. Commuting two complete windings
uses an $n$ by $n$ sheet of distinct faces. Therefore

$$
 \max_{i,j}\|H_iH_j-H_jH_i\|
     \le C n\sqrt E\le C_A n^3/\sqrt\beta\le C_A/n^2 .               \tag{3}
$$

Write each $H_i$ as a unit quaternion. Its commutator difference
with $H_j$ has norm twice the cross-product length of their
imaginary vectors. If all imaginary lengths are at most $1/n$,
choose the nearer central element for each. Otherwise choose an
axis of largest imaginary length. The perpendicular components
of the other imaginary vectors are at most $C_A/n$ by (3).
Delete them and normalize the resulting quaternions to length
one. The norm change on normalization is no larger than the
deleted length. In either case this gives commuting approximants
within $C_A/n$. They have commuting $n$th roots with angles at
most $\pi/n$, using one common axis including for the central
elements. The seam field with these approximants and identity
interior links is gauge equivalent to the constant field of their
roots. Explicitly, for links transformed by $g_x U_{x,i}g_{x+i}^{-1}$,
take $g_x$ to be the product of the roots to powers $-x_i$ on
the fundamental representatives. The wrap contributes power $n$.
This periodic transformation preserves the thermal spin seam and
the Majorana orientation, since adjoint rotations have determinant
one. All the original links in this frame consequently have
chord at most $C_A/n$.

**No cancellation on this set away from a shrinking mass window.**
Contract these real links to identity along their principal logs.
All chords obey the same bound. Each adjoint difference is at most
twice the fundamental chord in operator norm. The fixed Wilson
stencil therefore gives $\|D_m-D_m(1)\|\le C_A'/n$ along the path.
If $|m|\ge 2C_A'/n$, (2) gives
$\|(D_m-D_m(1))D_m(1)^{-1}\|\le1/2$. The real Pfaffian keeps its
free sign. The trace norm of this relative perturbation is at
most $C_J n^4/n$ by the inverse first moment in §2. Expanding
the log determinant with the $1/2$ Majorana power gives

$$
 \left|\log\frac{p(D_m)}{p(D_m(1))}\right|
 \le \tfrac12\|(D_m-D_m(1))D_m(1)^{-1}\|_1
       \sum_{\substack{k\ge1\\\mathrm{log\ series}}}
              2^{1-k}/k
 \le C_J n^4/n .                                                     \tag{4}
$$

Choose $a$ first larger than the free log bound per site plus
$6\log(8+\max_{m\in J}|m|)+2$. Then fix $A$ and the mass threshold.
On the omitted set the full absolute Pfaffian is bounded by
$(8+|m|)^{6n^4}$. In units of the free Pfaffian its integrated
contribution in pure probability is at most $e^{-2n^4}$. Subtract
this possible negative term from the retained lower bound and
add it to the upper bound. The log cost per site is at most $C_J/n$.

For smaller $|m|$ compare to $2C_A'/n$. Enlarge $J$ inside
$(-1,\infty)$ to include a neighborhood of zero. The [signed
mass inequality (10)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
bounds the log-density change by $6|\Delta\log(1+m)|\le C_J/n$.
Section 2 does the same for the free density. This proves the
comparison at side $n$ for every mass. Use the two surface
comparisons and the free cell error of §2 to return to $N$.
This proves the first line of (1) without any sign restriction
on the original large-volume integrand.

## 4. Upper bounds for all source degrees and the overlap lower bound

Return to side $N$. Use the clipping product $C(u')$ and
complementary minor $W_k$ of the [retained pressure proof, §§1–3](retained_pressure_dec12.md)
at the actual mass, with $0<u'\le1$. At $\beta E\le A' V$ the
periodic quaternion frame gives squared mean adjoint chord at
most $C_{A'}/\sqrt\beta$. At this same field on either route,

$$
 \boxed{
 \log\frac{C(u')}{p(D_m(1))}
 \le C_J V\big[\beta^{-1/2}+(u')^2\beta^{-1/4}+(u')^4\big].}          \tag{5}
$$

To check the hypotheses, put $A_1=(D_m-D_m(1))D_m(1)^{-1}$.
The plane-wave bound on $\|A_1\|_{\rm HS}^2+|\operatorname{Tr}A_1|$
is $C_JV/\sqrt\beta$. On Wilson the difference has no scalar
mass term and (2) controls both inverse moments. On overlap the
difference is $(1-m)(D-D(1))$. In the [contour calculation (3)](../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md)
the right inverse is now $D_m(1)^{-1}$. It still preserves
momentum, is scalar in color, and costs at most $q_0^{-1}$. In
particular the color trace of a changed hop is still quadratic
in the chord. These are the only free inverse properties used
there. Replacing singular values below $1/2$ in $1+A_1$ as in
the cited retained proof costs $C_JV/\sqrt\beta$ in log and
$C_J\sqrt V\,\beta^{-1/4}$ in the inverse Hilbert–Schmidt
difference from identity. In the maximizing inverse exterior
power there are at most $C V(u')^4$ factors by §2. The free
clipping excess is bounded by the integral of this count
against $du'/u'$. Undoing the replacement by a left contraction
can only lower the clipped product. This proves (5) even on
vacuum-null configurations.

For overlap at $m\ge\beta^{-1}$ use $u'=m$, so $C(m)=p(D_m)$
and its free counterpart equals $p(D_m(1))$. In the inverse
exterior-power comparison one can avoid the term involving
$(u')^2$ altogether. Indeed $|\det(1+A_1)|$ is the product of
the singular values **before** replacement. The replacement affects
at most $C V/\sqrt\beta$ values, and every original value is at
least $m$ since $\|D_m(1)\|\le1$ and $\|D_m^{-1}\|\le1/m$.
Each replacement costs at most $\log\beta$ in absolute log. The
replaced determinant has absolute log at most $CV/\sqrt\beta$.
Thus

$$
 \left|\log\frac{p(D_m)}{p(D_m(1))}\right|
 \le C V(1+\log\beta)/\sqrt\beta
$$

on this shell. For $0\le m<\beta^{-1}$ use
$p(D_m)\ge p(D)$ by the circle formula applied at each field,
and the [original massless lower bound (1)](../overlap_adjoint_20261205/square_root_terminal_pressure.md).
The free change costs

$$
 0\le\log\frac{p(D_m(1))}{p(D(1))}
 =3\sum_{k\ \mathrm{thermal\ momenta}}
     \log\left(1+m^2\frac{1-q_0(k)^2}{q_0(k)^2}\right)
 \le C V m^2 .
$$

Equation (5) at $u'\downarrow0$ gives the upper bound. The
complement of the shell has pure probability at most $e^{-aV}$
for arbitrarily large fixed $a$ by the [tree comparison](retained_pressure_dec12.md),
and $p(D_m)\le1$ on overlap. This proves the second line of (1).

In particular the vacuum estimates (1), (7)–(9) in the
[Creutz calculation](creutz_response_dec12.md) and the entire
[mixed-stop exception (1)](mixed_stop_exclusion_dec12.md)
now hold on the mass intervals of §1. In their proofs replace
the free massless matrix by $D_m(1)$, and the off-shell clipping
bound by $(9+|m|)^{6V}$. The height $u'\le\eta^{1/4}$ costs at
most $C_J V\eta$ in (5), where
$\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$ also pays (1).
The signed transfer for the spatial mean requires only $m>-1$.
The overlap Ward-zero claim is still at $m=0$. No root on the
Wilson interval is inferred.

## 5. A connected Wilson response on moving mass intervals

Write $\tau=\log(1+m)$ and
$\Sigma=\tfrac12\sum_{x\ \mathrm{sites}}\lambda_x^TC\lambda_x$.
With $\langle\cdot\rangle_m$ the signed Wilson expectation,
uniformly on $J$,

$$
 \boxed{\left|
 -\frac{1+m}V\langle\Sigma\rangle_m
 -\frac{6(1+m)}V\sum_{k\ \mathrm{thermal\ momenta}}
      \frac{m+\sum_{i\ \mathrm{axes}}(1-\cos k_i)}{q_m(k)^2}
 \right|\le C_J\beta^{-1/20}.}                                       \tag{6}
$$

The first term is the derivative of the interacting log density
in $\tau$. The second is the corresponding free derivative
subtracted. By [mass convexity (10)–(11)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
the former lies between its two pressure secants at distance
$h=\beta^{-1/20}$. Use (1) on a slightly larger compact interval
and the bounded free second derivative in §2. This costs
$C_J(\beta^{-1/10}/h+h)$, proving (6).

Let $\rho_m$ be the kinetic-centered physical state
$T_m^N/Z_m$. For $\tau_1<\tau_2$ with both masses in $J$, put
$\Delta\tau=\tau_2-\tau_1$. Use the connected expectation
$\langle\Sigma;\Sigma\rangle_m=\langle\Sigma^2\rangle_m-
\langle\Sigma\rangle_m^2$. Integrating the [complete state
inequality (1)](wilson_even_response_20261212.md) yields

$$
 \begin{aligned}
 \frac1V\int_{\tau_1}^{\tau_2}\|\partial_\tau\rho_m\|_1^2\,d\tau
 &\le\frac1V\int_{\tau_1}^{\tau_2}
 \big[(1+m)^2\langle\Sigma;\Sigma\rangle_m
               -(1+m)\langle\Sigma\rangle_m\big]\,d\tau\\
 &=\left[\frac1V\partial_\tau\log p(D_m(1))\right]_{\tau_1}^{\tau_2}
      +\text{error},\qquad
 |\text{error}|\le C_J\beta^{-1/20}.
 \end{aligned}                                                       \tag{7}
$$

In particular
$\|\rho_{m_2}-\rho_{m_1}\|_1^2
 \le C_J V\Delta\tau(\Delta\tau+\beta^{-1/20})$
by Cauchy–Schwarz. This is a bound on the full state with the
scalar contact present. It does not bound the curvature at a
specified mass. The original pressure error in (1) still permits
a divergent total log loss. Physical source ratios, the Wilson
critical trajectory and the November complex budget remain open.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
