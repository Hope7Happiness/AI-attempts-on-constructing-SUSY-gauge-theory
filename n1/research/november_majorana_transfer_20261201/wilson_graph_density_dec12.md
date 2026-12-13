# Four-dimensional Wilson graph densities for signed masses

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18, D01 and D02. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Open-color reflections (1)–(6)](wilson_straight_reflections_dec12.md)
**8b404a343d266089f6e4c6ea94e46aa2565d848e**.
[Angular cost (2)–(3)](wilson_weighted_lines_dec12.md)
**022b584bda8c01afe9a41f028151e2496a562d4b**.
[Spin comparison (1)](wilson_spin_winding_dec12.md)
**e706a1753f008ee693f661a6f9d6c4b2b38fd6b4**.
[Every-period partitions](wilson_subpole_every_period_dec12.md)
**1a46a3cc578d25f6d10469351ebf4d58108e17f5**.

## 1. Both long and short edges

Use the original signed $I^\eta$ of the reflection
proof with $V=N^4$, $\beta/\log N$ in a compact positive
interval and $m\in J\Subset(-1,\infty)$.
For any finite list of $a$ straight oriented segments
of lengths $1\le L_j\le N$ on the torus, with no bond
used twice across the entire list, retain the full
ordered fundamental products $W_j$ at the prescribed
locations. Use either orientation, any axes, any spin
$\eta$, and $h$ ordered unit or smaller deterministic
Majorana rows at individual sites. The segments can
touch each other, share plaquettes and close around
the torus. Let $\nu$ be the induced measure on $W$
from that source coefficient divided by $Z_4$, and
$\nu(1)$ its total mass. Write $dW$ for product Haar
of mass one. The empty list of rows gives the signed
gauge marginal in the same units.

There are positive constants $C,c,A$ such that, for
all sufficiently large $N$, calling $L_j\ge A\beta$
long and writing $r$ for the number of short segments,

$$
 \boxed{\displaystyle
 |\nu(1)|\le (C\sqrt\beta)^h,\qquad
 \left\|\frac{d\nu}{dW}-\nu(1)\right\|_\infty
 \le (C\sqrt\beta)^h
    \left[(C\beta^6)^r
      \prod_{j\ \mathrm{long}}(1+C e^{-c L_j/\beta})-1\right].}       \tag{1}
$$

The density is continuous. For the first inequality
apply (4) of the reflection proof without any transports.
The remaining claim includes arbitrary numbers and
ratios of lengths. For a common length $b'\ge A\beta$
and $N=nb'$ it includes all $4n^4$ spacetime
products simultaneously at a fixed origin.

Within either of the following domains the density
estimate holds with **the actual $Z_\eta$** instead
of $Z_4$, with a factor two outside each right side:

1. $0<m_0\le |m|\le1/2592$ for any fixed $m_0$, by
   the spin comparison. This includes both endpoints
   of the original $|m|\le1/2592$ cap at logarithmic
   running. The separate [heavy upper search value](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d65fb0c241e1230ee64617846ee531ca4fd7ebfd/n1/milestones/catalog.md#L3090-L3094)
   growing with $N$ is outside this domain.
2. $\beta=4\log N/K$ and $-b/\beta\le m\le m_1$,
   with $K,m_1>0$ and $0<b<b_{\rm pole}$ fixed, by
   the every-period theorem. For this band the
   [exterior proof](wilson_exterior_haar_dec12.md)
   gives a stronger result for long products.

In particular, in both domains the vacuum density
in its own units lies between $1-\epsilon$ and
$1+\epsilon$ with
$\epsilon=2[(1+C e^{-c b'/\beta})^{4n^4}-1]$ on
that grid. For $\epsilon<1$ the **raw grid marginal**
is positive. No positivity of the signed fine-history
law is asserted. Outside these domains (1) remains
in $Z_4$ units.

## 2. Keep the dimensional factor on a unit bond

Take one Fourier entry per nontrivial segment, of
spin $l_j/2$ and dimension $d_j=l_j+1$. Omit all
trivial entries entirely. Write $\Lambda$ for the
remaining total length and $s=\beta^{-221/220}$.
In this section a designated part of each of some
entries consists of just **one bond**. Split those
entries into matrix products on their designated
first bond and the remaining segment, dropping
empty segments. Expanding the joining index costs
at most $d_j$ for each split entry.

The reflection proof uses a lower length cutoff
only when (1) of the angular proof absorbs a
resolution factor $l+1$. Here keep that factor.
In detail, run the protection folds of §4 of
the reflection proof at length one on the one-bond
entries in the direction of greatest total designated
spin label. Let $B$ be the sum of the designated
labels in all axes and $B'$ the final protected sum.
As in (5) there, $\mathbb E B'\ge B/8$.
For each initial designated entry the expected
number of its protected copies is at most one,
since a cut can lose protection and a missed entry
has mean one copy. By the endpoint argument (6)
there with the number of entries instead of their
spin sum, survival of any protection has probability
at most $C a_{\rm des}/V$, where $a_{\rm des}$ is
the number designated.

For each surviving copy apply the angular deformation
with $\tau=\kappa/\beta$, $6C\kappa\le1/4$ in (3)
there. The log gain is at most
$\log(l+1)-3\kappa l/(4\beta)$, since $l\ge1$.
On leaves carrying any protection the additional
volume cost is $C_J V s$, and otherwise use (4)
of the reflection proof. Thus the extra log cost
after averaging is at most

$$
     \sum_{j\ \mathrm{designated}}\log d_j
           + C_J a_{\rm des}s-c_0 B/\beta .
$$

The ordinary charge for final closed traces is at
most $\sum_j(L_j/N)\log d_j$ in expectation, the
endpoint terms being omitted as proved at the end
of the reflection proof. The row and length cost
is $h\log(C\sqrt\beta)+C_J s\Lambda$ after increasing
$C$. Here the number of changes of axis in the
reflection procedure stays bounded. Adding the
joining indices, the bound on the log modulus of
the original coefficient in $Z_4$ units is

$$
 h\log(C\sqrt\beta)+C_J s\Lambda
 +\sum_j (L_j/N)\log d_j
 +2\sum_{j\ \mathrm{designated}}\log d_j
 -\frac{c_0}{\beta}\sum_{j\ \mathrm{designated}}l_j.                \tag{2}
$$

We used $a_{\rm des}\le\Lambda$. Zero coefficients
satisfy the corresponding exponential bound directly.

## 3. A second estimate on the same coefficient

Now designate just the long entries and put
$p=\lceil A\beta\rceil$. On each long segment
take $q_j=\lfloor L_j/p\rfloor$ successive pieces
of length $p$ and its remainder if nonempty.
There are at most $q_j$ internal indices to sum.
Designate all full pieces after this expansion.
Use (1) of the reflection proof with its endpoint
charges omitted. The sum of the dimensional log
costs for one long entry, including the joining
indices, is at most

$$
 (q_j+L_j/N)\log d_j\le2q_j l_j.
$$

The gain is $-c_2 p q_j l_j/\beta$. Choose $A$
above that theorem's threshold and at least $4/c_2$.
Since $p q_j\ge L_j/2$, the resulting second log bound
on the **same** Fourier entry is

$$
 h\log(C\sqrt\beta)+C_Js\Lambda+
 \sum_{j\ \mathrm{short}}(L_j/N)\log d_j
       -\frac{c_2}{4\beta}\sum_{j\ \mathrm{long}}L_j l_j .          \tag{3}
$$

The remainder pieces are not lost. Their full
length is still counted in $\Lambda$ and in
the final-trace charge.

Take the mean of (2), designating just the short
segments there, and (3). For a long segment,
$C_J s L_j+(L_j/N)\log d_j$ is absorbed in half
the remaining gain since $\beta s+\beta/N\to0$.
For a nontrivial short entry $C_J s L_j\le C_J A$
eventually and $L_j/N\le1$. Exponentiation gives

$$
 (C\sqrt\beta)^h
 \prod_{j\ \mathrm{short,\ nontrivial}}
          (C d_j^2 e^{-c l_j/\beta})
 \prod_{j\ \mathrm{long,\ nontrivial}}
                  e^{-c L_j l_j/\beta}.                              \tag{4}
$$

All constants are independent of $a,h$ and the
representation labels. The modulus in (4) is
that of the complete integrated coefficient.

## 4. Summation including small spacings

Fourier inversion as in §4 of the exterior proof costs
at most $d_j^3$ per entry. For a long segment the
nontrivial sum is at most $C e^{-c L_j/\beta}$
since $L_j/\beta\ge A$. For a short one use

$$
 1+C\sum_{l\ge1\ \mathrm{spin\ labels}}
       (l+1)^5e^{-c l/\beta}\le C'\beta^6 .
$$

Indeed $(l+1)^5\le120\binom{l+5}{5}$ and
$(1-e^{-c/\beta})^{-1}\le1+\beta/c$.
Removing the term with all labels zero proves (1)
by uniform absolute convergence. Haar solving for
one link per segment gives the same continuous
density. Odd and excessive numbers of rows vanish
by the original Berezin integral.

[Exact tests](check_wilson_graph_density_dec12.py)
include arbitrary orientations, dimension costs,
positive remainders, the common length threshold
and the short-segment power. The $Z_4$ argument does
not bound $Z_4/Z_\eta$ in a moving negative-mass
neighborhood of the pole. No renormalized physical
interaction or sign of the lower Ward numerator
is inferred from these raw products.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
