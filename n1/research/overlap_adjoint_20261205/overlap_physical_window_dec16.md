# A fixed physical spectral window for all terminal overlap words

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D01, D02. Human operator Li Botao.
OpenAI Codex GPT-6 /root, 16 December 2026, Los Angeles.
Input main **125b45d224da4b2048b0c9db72365ae645ed1376**.
The missing estimate is uniform integrability on the original gauge law.

## 1. A window of any fixed positive physical size suffices for boundedness

Use the original smooth compact gauge collar $d\mu_\beta$, periodic gauge
and spatial spin, antiperiodic time, the positive Majorana exponent with
charge $C$, $N=32b$, $b=3^i\ge3$, $V=N^4$ and $\beta/\log N$ in a fixed
compact positive interval. Use $k$ fixed sites at terminal spacing $b$,
$4l=12k$ test rows with the original transported coisometry $Q$, and
$x_b=2/(b+1)$. All sites are allowed together. In the notation of
[ordered pressure (1)](overlap_ordered_pressure_dec13.md) write $p(xQ^TQ)$
for the original doubled mass insertion, $p_{2j}^Q$ for its coefficient of
$x^{2j}$, and $p_0$ for the massless vacuum. Thus $Z_0=\int p_0\,d\mu_\beta>0$.
The argument $x$ is a probe. The physical scalar uses $x=x_b$.

Write $v_i$ for the squared singular values of the full thermal half
overlap $D$ once per quartet, in increasing order. In
[November Overlap.lean, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
the safe Hermitian Wilson kernel gives a self-adjoint involutive sign
by spectral calculus. Multiplication by the self-adjoint chirality
involution makes $2D-1$ unitary. Thus $D+D^*=2D^*D$, and the squared
massive singular value is $v_i+m^2(1-v_i)$.
Use the adjoint-specific quartet and sign inputs of
[weighted marks §1](overlap_weighted_marks_dec16.md), including the
untwisted index theorem, to get $p_0=\prod_i v_i$. These inputs also
give the even positive mass expansion with all saturated terms.

For $x>0$, $\delta>0$ define $B_q(x,\delta)$ by the following integral
in massless vacuum units, with $B_0=1$,

$$
 B_q(x,\delta)=\frac1{Z_0}\int
  \sum_{|S|=q}
    \prod_{i\in S}\big[x^2(1-v_i)\mathbf1_{\{x^2(1-v_i)>\delta v_i\}}\big]
    \prod_{i\notin S}v_i\,d\mu_\beta .
$$

The labels run from 1 to $3V$. Only marks are restricted. All unmarked
factors remain. The marked singular values are below $x/\sqrt{\delta+x^2}$.
At $x_b$ this is below $64/(N\sqrt\delta)$.

Set $\eta=\beta^{-1/220}$ and $K=\lfloor N^3/4\rfloor$. For fixed $l$,
all sufficiently large $N$ and all such probes and thresholds,

$$
 \boxed{\displaystyle
 0\le T_j(x):=\frac{x^{2j}}{Z_0}\int p_{2j}^Q\,d\mu_\beta
 \le \binom lj\left[
   \delta^j+\frac{B_j(x,\delta)}{\binom{K+1}j}
   + C j\eta\sum_{q=0}^j\delta^{j-q}B_q(x,\delta)\right],
 \quad 1\le j\le l .}                                               \tag{1}
$$

In particular for **any** fixed $\delta>0$, boundedness of
$\eta B_q(x_b,\delta)$ through $q=l$ implies uniform boundedness of all
terminal words in the original vacuum units. The window can be
narrower than the free thermal gap. The price $\delta^j$ is finite
but can be large. Section 3 gives a rate for a stronger test.

## 2. Proof on the unrestricted law

Use [ordered pressure (1), §§2–3](overlap_ordered_pressure_dec13.md)
at $\epsilon=1$ and the second member of its minimum. For a set $S$ let
$U(S)=\prod_{i\in S} x^2(1-v_i)\prod_{i\notin S}v_i$.
The inherited estimate after integrating is

$$
 T_j(x)\le\frac1{Z_0}\int\left[
 \sum_{\substack{S\subseteq\{K+1,\ldots,K+l\}\\ |S|=j}} U(S)
 +C j\eta \binom lj U(\{1,\ldots,j\})\right]d\mu_\beta .              \tag{2}
$$

The gain bounds the translated terminal rows under the original
homogeneous coefficient law, transferred to the leading ordered
product. It is used **before** placing any window restriction on the
integrand. The inherited bound includes the full kernel volume when
$p_0=0$.

For the first term, a singular field contributes zero. At an invertible
field put $u_i=x^2(1-v_i)/v_i$, a nonincreasing list. Each product
divided by $p_0$ is at most $u_{K+1}^j$.
If $u_{K+1}>\delta$, each of the $\binom{K+1}j$ subsets of the
first $K+1$ positions contributes at least $p_0u_{K+1}^j$ to the window
sum. Otherwise the product costs at most $p_0\delta^j$.

In the leading product let $q$ count the window hits among the
first $j$. Replace the other marked factors by $\delta v_i$. Those are
positive-$v_i$ positions. This bounds $U(\{1,\ldots,j\})$ by
$\delta^{j-q}U(\{1,\ldots,q\})$, also when one of the unmarked
positions has $v_i=0$. Sum the nonnegative bounds by count and
integrate. This proves (1) with constants independent of $x,\delta$.

## 3. A gain on the existing spatially weighted susceptibility

Use $M_q$ exactly as in [weighted marks (1)](overlap_weighted_marks_dec16.md).
Its integrand is the same sum with the indicator replaced by
$\chi(N\sqrt v)$, where $\chi(z)=1$ for $z\le1$ and
$\chi(z)=z^{-4}(1+\log z)^2$ for $z>1$, and $x=x_b$.
Then for $a>0$,

$$
 \boxed{\displaystyle
 T_j(a x_b)\le C_l\,\eta\,a^{2j}
       \sum_{q=0}^j M_q^{2/3}M_j^{1/3}.}                             \tag{3}
$$

In particular, if the previous sufficient weighted bounds hold uniformly,
the unrescaled terminal algebra approaches its **pure contact**
answer in the absolute norm of [all weights (4)](overlap_all_weight_supremum_dec13.md),
at rate $C_l\beta^{-1/440}$. The earlier sufficient condition asserted
boundedness of this algebra. The implication concerns these
transported fields. It does not automatically cover local
gauge-invariant composites with additional cutoff-dependent factors.

For the proof it suffices by homogeneity to take $a=1$. At positive
$v_i$ put $u_i=x_b^2(1-v_i)/v_i$ and $w_i=u_i\chi(N\sqrt{v_i})$.
Both lists decrease. Since $Nx_b\le64$,
$\chi(N\sqrt{v_i})\ge 64^{-4}\min(1,u_i^2)$.
Consequently $u_i\le64^4 w_i$ for $u_i>1$ and
$u_i\le64^{4/3} w_i^{1/3}$ otherwise. Write $H_q$ for the
undivided integrand of $M_q$ before normalization. On the first
$j$ positions take $q$ to count the $u_i>1$, including all zeros
of $D$ in those positions. Then

$$
 U(\{1,\ldots,j\})\le 64^{4j} H_q^{2/3}H_j^{1/3}.
$$

Indeed keep the indicated initial sets of sizes $q,j$ in the
two sums. All marked zeros carry weight $x_b^2$ on both sides
and all unmarked zeros kill the left side. For other labels use
the preceding two bounds. Integrating by Hölder gives the last
sum in (3).

For the later ordered product use $p_0$-probability, on which the
field is invertible almost surely. The product divided by $p_0$ is at most
$u_{K+1}^j\le64^{4j}(w_{K+1}^j+w_{K+1}^{j/3})$.
Here $H_j\ge p_0\binom{K+1}j w_{K+1}^j$ by ordering.
Its integrated cost per subset is at most

$$
  64^{4j}\left(\frac{M_j}{\binom{K+1}j}+
             \left[\frac{M_j}{\binom{K+1}j}\right]^{1/3}\right).
$$

Use Jensen for the fractional power. The integrated $H_j$ may
include extra saturated terms, which only increase the bound.
Both inverse binomial powers are bounded by $C_l\eta$.
Inserting the two estimates in (2) proves (3).

For the precise consequence let $F(W),G(W)$ be the original terminal
source and contact polynomial of all weights §1 with $s_b=(1+b^{-1})/2$,
and $\|\cdot\|_1$ its Hilbert coefficient norm. Write
$\Delta=\sum_{j=1}^l T_j(x_b)$. That paper's (4) gives

$$
 \Delta\le\frac1{Z_0}\int\sup_W
 \frac{\|F(W)-p_0G(W)\|_1}{\|G(W)\|_1}d\mu_\beta
 \le \sqrt{\Delta(2+\Delta)} .
$$

Here $W$ ranges over finite nonnegative site weights common to the
twelve slots of each site. The upper bound extends to gauge spectators
of modulus at most one. Taking $W=1$ bounds each fixed coefficient,
including several slots at one site, with the fixed factor $\|G(1)\|_1$.
No repeated rows are added to the coisometry.
A positive lower limit of the middle expression forces
$\max_{1\le j\le l} M_j\ge c_l\beta^{1/220}$ eventually by (3).
In fact if $\eta B_q(x_b,\delta)\to0$ for all $1\le q\le l$ at
each fixed $\delta>0$, (1) gives $\limsup\Delta\le(1+\delta)^l-1$.
Send $\delta$ down to zero. Conversely a strictly positive lower
limit of the error forces $\max_{1\le q\le l} B_q(x_b,\delta)\ge
c_{l,\delta}\beta^{1/220}$ eventually at every sufficiently small fixed
$\delta$. This is a necessary growth test. Neither that signal nor
the upper bounds on the initial quartets are established here.

[Exact checks](check_overlap_physical_window_dec16.py) exercise the
strict boundary, mixed later products, zero sectors and weighted
comparisons. [Soft mass transport](overlap_soft_transport_dec16.md)
uses (1) with a running probe and distinguishes that probe from the
unchanged terminal scalar.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
