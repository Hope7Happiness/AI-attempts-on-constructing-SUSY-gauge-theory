# Two rational probes for the complete massless overlap pair

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01.
Human operator Li Botao. The [first probe](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7700179530)
and [second subtraction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7701943672)
were proposed by Li Botao and ChatGPT GPT-6.2 at
**587d1052ba508fb9ea28f99c89eb09eb8854f7e2**.
OpenAI Codex GPT-6 /root, derivation, contact comparison,
square-norm and translated estimates, exact checks.
15 December 2026, Los Angeles. Input main
**9f374cc12c16ec9a550708be44304d79e2bf9203**.

## 1. The law used in every comparison

Use [local currents §§1,3,5](overlap_local_current_dec14.md)
**dac3c93a9b9d1ef4a77e5e63c1553806bdd3f886** and
[blocked propagators §§1–5](overlap_blocked_propagator_dec14.md)
**40d77329acb863991456d35dea7ec7704b1ca9d6**.
Keep the original adjoint half overlap $D$, smooth gauge
collar $d\mu_\beta$, positive Majorana exponent, charge $C$,
periodic links and spatial spin, antiperiodic time,
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval. Let $p_0,p_2$ be the constant and quadratic
coefficients of the physical mass polynomial
$\operatorname{Pf}(CD_m)$ for $D_m=D+m(1-D)$.
Write $P_i=\int p_i\,d\mu_\beta$ for these two integrals.
Every expectation $\mathbb E_0$ below uses $p_0 d\mu_\beta/P_0$.

Write $v_l$ for the squared singular value once per quartet.
The one-mark law $\pi_1$ has density
$(1-v_l)\prod_{k\ne l}v_k/P_2$ against counting on the
marked quartet $l$ and the original gauge weight.
Use the original scales and strict positive mark

$$
 \tau=\beta^{-1/2},\qquad u_0=\sqrt{\log\beta/\beta},\qquad
 q=(\log\beta)/\sqrt\beta=u_0^2/\tau,\qquad
 S_N=\frac{P_2}{VP_0}\Pr_{\pi_1}(0<v_l\le\tau^2).
$$

The [November polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
give $D+D^\dagger=2D^\dagger D$ and normality. At invertible
fields put $A=D^{-1}-1$, so $A^\dagger=-A$ and
$|A|^2=(1-D^\dagger D)/(D^\dagger D)$.
For $0<m\le1/2$ put

$$
 \begin{aligned}
 A_m&=(1-D)D^\dagger[D^\dagger D+m^2(1-D^\dagger D)]^{-1}
       =\frac{D_m^{-1}-(D_m^{-1})^\dagger}{2(1-m)},\\
 d_m(v)&=\frac{v}{v+m^2(1-v)},\qquad e_m(v)=1-d_m(v),\qquad
 A_{\rm aux}=(4A_{\tau/2}-A_\tau)/3.
 \end{aligned}
$$

Both probe matrices exist on all fields. On invertible
fields $A_m=A d_m(D^\dagger D)$. Clearing the two denominators gives

$$
       1-\frac{4d_{\tau/2}(v)-d_\tau(v)}3
                               =e_{\tau/2}(v)e_\tau(v).             \tag{1}
$$

The scalar remainder equals one at zero. On a singular field
the undivided pair vanishes since the kernel has at least
four slots by [exterior marks §§1–2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**. This fact
does not extend to the four-source coefficient.

## 2. The full remainder in two norms

Write $B=A-A_{\rm aux}$ on the invertible locus.
For a matrix $T$ let $\|T\|_{\rm tr}$ be the sum of its
singular values and $\|T\|_{\rm HS}^2$ the sum of their squares.
We have for all sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 V^{-1}\mathbb E_0\|A-A_m\|_{\rm tr}
        &\le C_1(m^2+u_0^2\sqrt{S_N}),\\
 V^{-1}\mathbb E_0\|B\|_{\rm tr}
        &\le C_1(u_0^4/\tau+u_0^2\sqrt{S_N}),\\
 V^{-1}\mathbb E_0\|B\|_{\rm HS}^2
        &\le C_1(q^2+S_N).
 \end{aligned}}                                                       \tag{2}
$$

Indeed for $B$ the summands in the trace norm, each
repeated four times, are
$\sqrt{(1-v_l)/v_l}\,e_{\tau/2}(v_l)e_\tau(v_l)$.
The first line uses the same formula with only $e_m$.
By the count in blocked propagators §3 and the exceptional
probability of [rectangle moments (1)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**,

$$
 V^{-1}\mathbb E_0\#\{l:\sqrt{v_l}\le r\}\le C_1(r+u_0)^4 .
$$

Indeed the exceptional probability is at most
$\exp(-V\beta^{-1-1/440})$ and there are $3V$ labels.
For $\sqrt{v_l}\le\tau$ bound both $e$ factors by one.
The squared sum per volume without multiplicity is at most

$$
 V^{-1}\mathbb E_0
 \sum_{\substack{l\ {\rm quartets}\\0<v_l\le\tau^2}}
                         \frac{1-v_l}{v_l}=S_N .
$$

This identity cancels only the positive marked vacuum
factor. Any other zero leaves a zero in the unmarked product.
The trace estimate follows there by Cauchy–Schwarz with
the mean count $C_1 u_0^4$.

For $\sqrt{v_l}>\tau$ bound the two summands respectively
by $m^2 v_l^{-3/2}$ and $\tau^4 v_l^{-5/2}/4$.
On dyadic bands $r<\sqrt{v_l}\le2r$ starting at $\tau$,
the three costs per volume in order are bounded by

$$
 C_1(r+u_0)^4\left(m^2 r^{-3},\ \tau^4 r^{-5},\
                                     \tau^8 r^{-10}\right).
$$

Below $u_0$ summation gives
$C_1(m^2u_0^4/\tau^3,u_0^4/\tau,u_0^4/\tau^2)$.
Above it the costs sum to $C_1(m^2,\tau^4/u_0,\tau^8/u_0^6)$,
including the band crossing $u_0$ with a fixed factor.
Since $u_0^4/\tau^3\to0$ this proves (2).

On free links write $B_{\rm f}$ for the free remainder.
The count is at most $C_1 V r^4$ down to the thermal
gap by the free symbol in blocked propagators §2.
Below $\tau$, the dyadic sums of $1/\sqrt{v_l}$ and
$1/v_l$ per volume cost $C_1\tau^3$ and $C_1\tau^2$
respectively. The high bands give the same bounds.
In particular

$$
 V^{-1}\|B_{\rm f}\|_{\rm tr}\le C_1\tau^3,\qquad
 V^{-1}\|B_{\rm f}\|_{\rm HS}^2\le C_1\tau^2.
$$

For the single probe the full free trace per volume
costs $C_1 m^2$ by the bound $m^2 v_l^{-3/2}$ on every band.

## 3. Translated and fixed-site contractions

For a ternary width $a\le N/32$ use the actual transported
isometric columns $J_i$ of $Q_a^T$ at a prescribed cell
of the original list, including the signed temporal seam.
Translate the entire list by each fine site and write
$\langle\cdot\rangle$ for its uniform mean. The matrix
$B$ stays fixed during this mean. At every invertible field,

$$
 \begin{aligned}
 \left\langle\|a^{-1}J_i^\dagger B J_j\|_{\rm HS}\right\rangle
              &\le \frac{a^3}V\|B\|_{\rm tr},\\
 \left\langle\|a^{-1}J_i^\dagger B J_j\|_{\rm HS}^2\right\rangle
              &\le \frac{a^2}V\|B\|_{\rm HS}^2 .
 \end{aligned}                                                       \tag{3}
$$

For the first line split $|B|^{1/2}$ between the columns
using the commuting polar factor of the normal matrix $B$.
The Hilbert–Schmidt norm is bounded by the product of
the two resulting column norms. Use Cauchy–Schwarz over
translations. In each of the $a^4$ classes modulo $a$
the translated supports of either column list are disjoint,
so each sum of squared norms in the class is at most
$\operatorname{Tr}|B|$. For the second line drop
$J_iJ_i^\dagger\le1$ and sum using the same argument
on the remaining columns with $B^\dagger B$.
The same proof covers $A-A_m$ and the free remainders.
After integration signed translation invariance gives
the corresponding estimates for the fixed list.

For clarity, the [arbitrary-row objection by Li Botao and ChatGPT GPT-6 Astra Pro](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7699906015)
does apply to repeated global scalar rows. At fine sites
$x,y$ the actual current rows $F_i(x),F_j(y)$ of local
currents §1 evaluate the block $B(x,y)$ only. Thus the
sum of absolute contractions against $C^{-1}$ over all
site pairs is bounded by

$$
 \left(\sum_{x,y\ {\rm sites}}\|B(x,y)\|_{\rm HS}^2\right)^{1/2}
 \left(\sum_{x,y\ {\rm sites}}\|F_i(x)\|^2\|F_j(y)\|^2\right)^{1/2}.
$$

The first factor is exactly the full Hilbert–Schmidt
norm. The repeated scalar example would instead require
the all-ones matrix, of Hilbert–Schmidt norm $V$.

## 4. The full ordered pair and its contact

For $a u_0\le1$ take the ordered two-slot gauge-invariant
test $B_{\rm pair}$ of blocked propagators §1, with arbitrary
spin components, any separation or repeated slots, a fixed
number of gauge paths of lengths at most $C_*a$, and invariant
tensors of norm at most one at each vertex. Use the complete
free test at the same period and width. Then

$$
 \boxed{\displaystyle
 \mathbb E_0|B_{\rm pair}-B_{{\rm pair},{\rm f}}|
 \le C_1\left[(a u_0)^2+a^3 u_0^2(q+\sqrt{S_N})\right].}           \tag{4}
$$

A common bounded gauge spectator of modulus at most one
may multiply the difference. Its measure and value are
unchanged throughout the comparison.

In fact the positive probe covariance
$\Sigma_m=-[c_a1+a^{-1}Q_a D_m^{-1}Q_a^T]C^{-1}$ with
$c_a=(1-a^{-1})/2$ satisfies the conclusion of blocked
propagators (2) at pair order also under $\mathbb E_0$.
Sections 2–5 of that proof first work deterministically
on the translated common event. Its complement contributes
at most $C_1(1+1/(am))\exp(-V\beta^{-1-1/440})$ by the
probe inverse bound and the same event in this law.
No reweighting by a ratio of mass polynomials is used.

For chirality $\Gamma$, the charge commutes with $\Gamma$
in the stated representation. Use
$\Gamma D_m^{-1}\Gamma=(D_m^{-1})^\dagger$. Hence

$$
 \frac{\Sigma_m-\Gamma\Sigma_m\Gamma}{2(1-m)}
                   =-a^{-1}Q_a A_m Q_a^T C^{-1}.                    \tag{5}
$$

All spin transformations have fixed norm. The identity
contact cancels. The right charge factor is common. At either probe the invariant comparison
of (5) with its free value costs at most
$C_1[(a u_0)^2+a^3 u_0^4/\tau]$. The sum of the
absolute coefficients of the two probes is $5/3$.

The original massless covariance on the invertible locus is

$$
 -(c_a+a^{-1})C^{-1}
 -a^{-1} Q_a (A_{\rm aux}+B) Q_a^T C^{-1}.
$$

The first term acts at coincident cells only. If an attached
gauge contraction changes even at such a coincidence, apply
the same comparison to $\Sigma_1=-(c_a+a^{-1})C^{-1}$.
Its error is bounded by $C_1[(a u_0)^2+(a u_0)^4/a]$
and hence by $C_1'(a u_0)^2$. This restores the whole
contact, including any gauge loops. The other remainder
and its free counterpart are controlled by (2)–(3).
This proves (4), including the undivided pair on the
zero-vacuum locus.

For comparison a single probe gives a bound by
$C_1[(a u_0)^2+a^3(u_0^4/m+m^2+u_0^2\sqrt{S_N})]$,
with the first two terms in parentheses balanced in power
at $m=u_0^{4/3}$. At $S_N\le C_1 q^2$ the two-probe
bound in (4) vanishes for
$a=o(\sqrt\beta/(\log\beta)^{2/3})$. The same pair rate
can also be obtained by restoring the omitted low pair
in blocked propagators (3) at threshold $\tau$ with
the positive mark of §2. Equations (1)–(5) give a
comparison using whole positive probes and the entire
rational remainder.

[Exact diagnostics](check_overlap_rational_pair_dec15.py)
test the positive and zero marks, rational subtractions,
chirality, translated bounds, spin contacts and exponents.
An absolute estimate of $S_N$ and convergence at the
terminal width remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
