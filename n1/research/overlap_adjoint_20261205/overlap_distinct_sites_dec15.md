# Distinct sites in the original ordered overlap coefficient

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. A loss bounded only by the insertion order

Use [the position law §§1–4](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**,
[the one-site estimate (2)](overlap_site_occupation_dec15.md)
**43475010d3e27577eb832d650250ca49ed5f954b**
at **4c34c70862bfc82025c6ef68ffc940619ce7daf4** and
[the vacuum normalization (1)](overlap_chiral_collision_dec15.md)
**2707f9c1a667840613584bb2a4e78e625a6f18bc**.
Keep the thermal half overlap, smooth gauge support,
positive Majorana exponent and centered line factors at
$N=32\cdot3^j$, $V=N^4$. Fix one Weyl chirality and take
$d=2k\ge2$ ordered insertions.

At a contributing gauge field $U$ there are exactly $4k$
complex zero modes, solely of the chosen chirality.
Write $E$ for a paired orthonormal frame of this kernel
and $H_{\mathbf1_A}=E^*\mathbf1_A E$ for the compression
of the projection onto any set $A$ of sites. Let
$\tau=\operatorname{Tr}_{\mathbb C}/2$ on the kernel.
For the ordered physical positions $X_1,\ldots,X_d$
of the position law at these links,

$$
 \boxed{\displaystyle
 \Pr(X_i\ne X_j\text{ for all }i<j\mid U)
 \ \ge\left(\frac{4194304}{4782969}\right)^d
       >\left(\frac78\right)^d .}                                    \tag{1}
$$

This holds also for growing order whenever the sector
exists. In fact the site trace bound implies $d<V/3$.
For any partition into cells $A$ satisfying
$\tau H_{\mathbf1_A}\le1$ at this field, one also has

$$
 \Pr(\text{all }d\text{ positions occupy different cells}\mid U)
                       \ge \exp(-d).                                 \tag{2}
$$

The cells can be chosen after the gauge field is fixed,
before drawing the positions. The site bound in (1) requires
no hypothesis on larger cells.

## 2. Deleting repetitions

Let $n_A$ be the count in each cell and
$s_A=\tau H_{\mathbf1_A}$ its expectation. Write $z_A$
for one scalar per cell. The position law gives

$$
 G(z)=\mathbb E\left[\prod_{A\ {\rm cells}}z_A^{n_A}\mid U\right]
      =\sqrt{\det_{\mathbb C}
                   \left(\sum_{A\ {\rm cells}}z_AH_{\mathbf1_A}\right)} .
$$

The root means the Pfaffian polynomial continued from
positive profiles. Its coefficients are nonnegative, it
is homogeneous of degree $d$, and $G(1)=1$. It has degree
at most three in any single **site** variable. It is real
stable, meaning it has real coefficients and is nonzero
when all arguments have positive imaginary parts. Indeed
the imaginary part of the compressed matrix is strictly
positive since the compressions sum to identity. For the
fixed vector $s$ of original means define the capacity of
a polynomial $P$ with nonnegative coefficients by

$$
 \operatorname{cap}_s(P)=\inf_{z_A>0\ {\rm all\ cells}}\,
                   \frac{P(z)}{\prod_{A\ {\rm cells}}z_A^{s_A}} .
$$

The weighted arithmetic-geometric mean applied to the
count law gives $\operatorname{cap}_s(G)=1$, with equality
at all arguments one.

Take a real stable $P$ with nonnegative coefficients,
positive capacity at this same $s$ and $0\le s_A\le1$.
In the indicated variable $T=z_A$ write $p(T)=P(z)$
with constant and linear coefficients $a_0,a_1$ depending
on the other variables. Replace $p$ by $a_0+a_1 T$.
At fixed positive other arguments $a_0>0$ if $s_A<1$,
since otherwise $T\downarrow0$ forces zero capacity.

Specialization to real values preserves upper half-plane
nonvanishing unless the resulting polynomial is identically
zero. To see this, approach those values from above. If
the limiting polynomial has a zero with the remaining
arguments in the open upper half-plane, restrict to any
complex line through that point. On a small disk of
radius $r>0$ about line parameter zero each approximant
$q$ is nonvanishing. Factoring into linear factors gives
$|q(w)|\le |q(0)|(1+|w|/r)^D$ for the common degree
bound $D$. Coefficient convergence forces the entire
limiting line polynomial to vanish. This works in all
directions.

If $a_0$ is not identically zero it is therefore nonzero
at upper half-plane arguments of the other variables.
For such arguments all roots $\rho_j$ of $p$ have
nonpositive imaginary parts and

$$
       \operatorname{Im}\frac{a_1}{a_0}
       =\operatorname{Im}\left(-\sum_{j\ {\rm roots}}\frac1{\rho_j}\right)
       \le0 .
$$

Thus $a_0+a_1T$ cannot vanish for $\operatorname{Im}T>0$,
since $-1/T$ has positive imaginary part. If $a_0$ is
identically zero, $s_A=1$ and $a_1$ is nonzero at positive
other arguments by capacity at $T\downarrow0$. Specialize
the stable polynomial $p(T)/T$ at zero. This gives stability
of $a_1$ and hence of $a_1T$. Nonnegative coefficients
are preserved in either case.

## 3. The loss in capacity

Fix positive values of all other arguments, and write
$s=s_A$ in this single-variable calculation. The roots
of $p$ are real and nonpositive by specialization,
reality and positivity. If $a_0=0$, the infimum of
$p(T)/T$ for $T>0$ equals $a_1$ and is unchanged.
If $s=0$ both infima equal $a_0$. Otherwise $a_0>0$,
$0<s\le1$ and $a_1>0$ since a constant polynomial
would give zero capacity at infinity and every
nonconstant product with strictly negative roots has
positive linear coefficient.

For an upper degree bound $h\ge2$, pad the factorization
with zeros $b_j$ as necessary. The arithmetic-geometric mean
gives

$$
 p(T)=a_0\prod_{j=1}^h(1+b_j T)
       \le a_0\left(1+\frac{a_1 T}{h a_0}\right)^h,\qquad b_j\ge0 .
$$

After division by $T^s$ the right side attains its
minimum at $T=s a_0/[(1-s/h)a_1]$. The linear truncation
divided by $T^s$ has its minimum at
$T=s a_0/[(1-s)a_1]$ for $s<1$ and infimum $a_1$ at
infinity for $s=1$. Substitution gives

$$
 \begin{aligned}
 \inf_{T>0}\frac{a_0+a_1T}{T^s}
 &\ge \frac{(1-s/h)^{h-s}}{(1-s)^{1-s}}\,
          \inf_{T>0}\frac{p(T)}{T^s},\\
 (h-s)\log(1-s/h)-(1-s)\log(1-s)
 &\ge -s .
 \end{aligned}                                                       \tag{3}
$$

Use the continuous endpoint values. The last inequality
uses $(1-u)\log(1-u)\ge-u$ for $0\le u\le1$.
The multiplier in (3) is at most one, by concavity
of its logarithm with zero initial value and slope.
This includes the two unchanged cases.

Divide by the powers of the other arguments and take
their infimum. The new capacity stays positive. Repeat
with the **original means** for every cell, using
$\sum_{A\ {\rm cells}}s_A=d$. At all arguments one
the final value is the probability of at most one
position per cell, and is at least its capacity. This
proves (2).

For single sites choose $h=3$ at every step. The bound
on the quaternionic rank and the one-site estimate give
$s_A\le610887/2000000<1/3$. The logarithm in (3)
has second derivative $1/(3-s)-1/(1-s)<0$ in this
interval. Its value at $s$ is at least $3s$ times
its value at $1/3$. Multiplication gives (1), since

$$
 \frac{(8/9)^8}{(2/3)^2}=\frac{4194304}{4782969}>\frac78 .
$$

## 4. Restoring the vacuum units

The ordered measure $Z_N$ has weight $d!p_{\rm red}$
times the gauge measure divided by the massless vacuum
integral $Z_0$ on the stated sector, where $p_{\rm red}$
is the product of square roots of positive singular
values. The conditional position law multiplies that
weight. For the union $\Delta$ of pair diagonals, (1)
therefore yields

$$
 Z_N(\mathbf1_{\Delta^c})\ge
       \left(\frac{4194304}{4782969}\right)^d Z_N(1).
$$

The same inequality holds after multiplication of the
gauge weight by any bounded nonnegative function of the
links on both sides. It remains true at zero sector mass,
where no normalized integrated position law is needed.
For each fixed $d$ this prevents the entire coefficient
from concentrating on **exact** coincidences. Adjacent
sites at distance $1/N$ can still carry substantial weight.

[Exact checks](check_overlap_distinct_sites_dec15.py)
test capacity ratios, truncations, means and distinct
events on finite frames.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
