# The joint Wilson local limit around the whole thermal circle

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Two mass domains

Use the operators, signs, free rule and fixed number
of local polynomials in
[short arc §1](wilson_short_arc_limit_dec13.md)
**d695b332758b39893ed078a162db4c260459a0e3**.
Thus the expectation is that of the full signed
Wilson–Majorana law with its original charge division,
negative exponent, periodic links and spatial spin,
and antiperiodic temporal spin. Products retain every
ordering sign and coincident contact. Each local
invariant factor has bounded lattice diameter,
degrees and coefficients, and uses canonical
gluinos, links, scaled elementary face entries
$\sqrt\beta(U_f-1)$ and gauge-entry conjugates.
Spatial placements are arbitrary.

First take $-cg^2<m\le1/2592$,
$0<c<c'<2G_0+4I_W$ fixed, $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval.
For every integer period tending to infinity,

$$
 \boxed{\displaystyle
   \sup_{\rm all\ placements,\ m}
    |\langle O\rangle_m-\langle O\rangle_{\rm free}|
                               \longrightarrow0 .}                   \tag{1}
$$

This includes arbitrarily many **fixed** time groups
at unrestricted cyclic separations on $N^4$.

For a second assertion group the factors into a
fixed number $k\ge2$ of disjoint arcs in cyclic
order. Write $A_i$ for the interval operator of
group $i$, $s_i$ for its number of slices including
internal gaps, $a_i$ for the number of blank slices
from group $i$ to its successor. Require
$a_i\ge\delta N$ with fixed $\delta>0$. For the
positive neutral transfer $T$ keep
$Z_1=\operatorname{Tr} T^N$. Let
$u_i=Z_1^{-1}\operatorname{Tr}(T^{N-s_i}A_i)$.
In the order of the groups put

$$
               G=\langle O\rangle_m-\prod_{i=1}^k u_i .
$$

Use fixed Grassmann parities by linearity and the
prescribed signs if reordering or moving the seam.
For $\nabla_i$ a forward unit translation difference
of the whole group $i$, take fixed nonnegative
orders $j_i$ with total $j$. Then

$$
     \boxed{\displaystyle
        N^j\left|\prod_{i=1}^k\nabla_i^{j_i}G\right|
                                     \longrightarrow0 .}             \tag{2}
$$

This holds also for centered unit differences.

* In the first domain each $s_i=o(N)$ is allowed.
  Each group still has a fixed number of local factors.
* On the **full** domain $m\in J\Subset(-1,\infty)$,
  $4\le\beta=4/g^2\le B_0\log N$, $\beta\to\infty$,
  require bounded $s_i$. Here (2) and the comparison
  in (1) at these placements hold without any
  residual-box assumption.

The estimates are uniform with the stated bounds,
using any prescribed sublinear width bound in the
first case. No physical sheet sum of pointwise
errors is taken.

## 2. Two different thermal norms of a centered group

The argument extends the complex shifts of
[sheet rosters §§3–4](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**
to intervals whose individual operators can contain
many contacts and blank slices. For one such group
write $s,A,u$ for its data and $A_c=A-uT^s$.
For $p\ge1$ used below $\|\cdot\|_p$ denotes the Schatten
norm, the $\ell^p$ norm of the singular values.

First,

$$
       Z_1^{-1/2}\|T^{N/4-s/2} A_c T^{N/4-s/2}\|_2\longrightarrow0 .
                                                                         \tag{3}
$$

Indeed its square equals the function
$F_A(N/2-s)$ of short arc §3. On the full mass
domain with bounded width use
[two intervals (4)](../joint65_20261211/wilson_two_interval_limit_dec12.md)
**d50a387d31d5d97ee7acae78a7f1fea702ab5124**
and log convexity. For sublinear widths in the
first domain take $r=\lfloor N/4\rfloor$.
The readings $F_A(r),F_A(N-2s-r)$ involve the
group and its adjoint in one arc of length $2s+r$
after a cyclic shift in the second case. This
length is at most $\lfloor N/2\rfloor$ eventually.
Apply short arc (1) separately to the joint reading
and the two uncentered means. Free cross pairings
vanish uniformly as both gaps diverge, by
[patch §5](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**.
All other entries are bounded. The adjoint is a
reversed product of allowed local factors as in
short arc §2. Thus the two readings tend to zero.
Log convexity of the positive spectral square
between them proves (3), including noninteger
midpoints.

For any fixed integer $p\ge3$,

$$
        Z_1^{-1/(2p)}\|A_c T^{N/(2p)-s}\|_{2p}\le C_p .                \tag{4}
$$

To see the integer arithmetic in (4), put
$L=N-2ps>0$ and $H=A_c^\dagger A_c$. Then

$$
     \|A_c T^{L/(2p)}\|_{2p}^{2p}
          =\|H^{1/2}T^{L/(2p)}\|_{2p}^{2p}
          \le\|H^{p/2}T^{L/2}\|_2^2
          =\operatorname{Tr}(T^L H^p).
$$

The equality of the norms uses the same squared
operator. The inequality follows by interpolating
$H^{pz/2}T^{Lz/2}$ in the strip $0\le\Re z\le1$
at $z=1/p$. At the left edge the operator norm
is at most one and at the right edge the
Hilbert–Schmidt norm is $\|H^{p/2}T^{L/2}\|_2$.
Zero eigenvalues of $H$ contribute zero throughout.
A justification of the interpolation is given below.
The last trace has exactly $N$ slices. Expand the
$2p$ adjacent copies of $A_c,A_c^\dagger$ into their
marked and unmarked terms. On the first domain
short arc (2) bounds each reading after division
by $Z_1$. On the full domain the width $2ps$
is bounded, so patch (1) applies directly.
The separate means are bounded the same way.
This proves (4) without changing the period or
requiring it divisible by $2p$.

## 3. Interpolation and the available gaps

Interpolate (4) with (3) with fraction
$\theta=1/(p-1)$ on (3). Then
$(1-\theta)/(2p)+\theta/2=1/p$. Write

$$
 \alpha=\theta(N/4-s/2),\qquad
 \omega=(1-\theta)(N/(2p)-s)+\theta(N/4-s/2).
$$

Thus $\alpha,\omega\ge0$ and
$\alpha+\omega=N/p-s$. The interpolated norm gives

$$
       Z_1^{-1/p}\|T^\alpha A_c T^\omega\|_p\longrightarrow0 .          \tag{5}
$$

Use the affine powers of $T$ in the strip, so all
imaginary powers on the edges are unitary.
Replacing $A_c$ by $A$ gives a bounded expression
in (5), since the missing term is $uT^{N/p}$.

For completeness, let an analytic family have
edge bounds $M_i$ in Schatten exponents $p_i$,
$i=0,1$, allowing infinity. For $0<t<1$ let
$1/r=(1-t)/p_0+t/p_1$ with $1<r<\infty$.
In finite dimension test the family at $t$ by
trace against any dual matrix of norm one at
$r'=r/(r-1)$. In its singular value decomposition
replace each positive singular value $b$ by

$$
           b^{\,r'[(1-z)(1-1/p_0)+z(1-1/p_1)]}.
$$

Keep zero values zero and the two unitary factors
fixed. The dual matrix is unchanged at $t$ and
has dual norm at most one on both edges. Schatten
Hölder and scalar three-lines give the bound
$M_0^{1-t}M_1^t$ on the trace, hence on the norm.
The same proof uses finite-rank test matrices on
the transfer space, taking the supremum. The
families here are bounded on their strips at each
finite cutoff by bounded positive powers and
imaginary contractions. Their scalar matrix elements
are continuous up to the edges by spectral calculus
on the support, so this argument applies to the
two interpolations.

## 4. Independent complex translations

Choose an integer $p>\max(k,4/\delta,2)$.
Use (5) on each group with its own width.
Put $z_{k+1}=z_1$. At independent complex shifts
$|z_i|<\delta N/8$ the continuation of the trace
in cyclic order, with the fixed signs, is

$$
      \frac1{Z_1}\operatorname{Tr}\prod_{i=1}^k
                        \big[A_i T^{a_i+z_{i+1}-z_i}\big] .
$$

The residual real length in each gap after assigning
$\omega_i$ and $\alpha_{i+1}$ to its two ends
is at least $3\delta N/4-2N/p>0$. Their sum is
$N(1-k/p)$. In the expansion $A_i=(A_i)_c+u_i T^{s_i}$
the term with no centered factor is exactly the
product of means. All other terms have at least
one small factor in (5). A residual complex power
with real length $l>0$ has Schatten $N/l$ norm
$Z_1^{l/N}$. Hence the reciprocal indices sum to
one and all $Z_1$ powers cancel in Hölder. The
difference from the product of means tends uniformly
to zero throughout the polydisk.

Holomorphy follows at fixed cutoff by spectral
truncation on smaller closed polydisks, retaining
positive real lengths in every gap, as in sheet
rosters §4. Equivalently, $T$ is trace class
and those lengths exceed one for large $N$, so
the trace series for each power converges locally
in trace norm. At integer translations the trace
equals the original expression with its fixed
continuation signs. Cauchy's formula on smaller
disks of radii $\delta N/16$ gives the limit in
(2) for mixed derivatives at any shifts of modulus
at most $j$. Repeated unit differences are integrals
of those derivatives over fixed unit segments, or
their symmetric averages. This proves (2).

## 5. Removing the positioning hypothesis in the first domain

Along any sequence take a subsequence with fixed
cyclic order and convergent positions of each
local factor after division of its starting time
by $N$, on the unit circle. Collect equal limiting
positions. A single group fits in a sublinear arc,
so short arc (1) applies. Otherwise the finitely
many distinct limiting positions have a positive
minimum cyclic separation. Each group has
sublinear width and the intervening gaps are at
least $\delta N$ for some $\delta>0$ along this
subsequence. Apply (2) at $j=0$, then short arc
(1) to each group. On the free side cross pairings
vanish as in §2. This proves (1) by subsequences.
The full-domain conclusion at bounded widths
follows identically using the patch theorem within
each group.

These are unscaled point-polynomial limits with
the stated scaled faces. They do not bound a
renormalized spatial current sum or establish a
massless critical trajectory.

[Exact checks](check_wilson_cyclic_limit_dec13.py)
test the fractional padding, reflected traces,
interpolation exponents and mixed translations.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
