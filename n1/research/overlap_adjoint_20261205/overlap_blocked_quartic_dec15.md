# Four transported massless overlap sources including the zero-vacuum stratum

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01–D02.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and exact
checks. 15 December 2026, Los Angeles.
Input main **9f374cc12c16ec9a550708be44304d79e2bf9203**.

## 1. Uniform test and separation average

Use the [massless pair settings §§1,3–4](overlap_rational_pair_dec15.md)
**9c47f59c74bd0fbf456c1c3537d2c95c35ef9bb4** at
**8a33b66cd85f1b401ff473c30c21f6531a1408ac**.
Thus $D$ is the adjoint thermal half overlap, with original
positive Majorana exponent, charge $C$, smooth gauge collar
$d\mu_\beta$, periodic links and space spin, antiperiodic
time spin. Use $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$
in a fixed compact positive interval and a ternary width
$a\le N/32$ with observed period $n=N/a$.
Keep $\tau=\beta^{-1/2}$, $u_0=\sqrt{\log\beta/\beta}$,
$q=u_0^2/\tau$. Use the original constant and quadratic mass
coefficients $p_0,p_2$, their gauge integrals $P_0=Z_0,P_2$,
and the original one-mark probability $\pi_1$ on the field
and the marked squared singular value $v_l$ once per quartet.
Set

$$
 S_N=\frac{P_2}{VP_0}\Pr_{\pi_1}(0<v_l\le\tau^2),\qquad
 S_0=\frac{P_2}{VP_0}\Pr_{\pi_1}(v_l=0).
$$

Take the ordered four slots of $\chi_a$ in
[blocked propagators §1](overlap_blocked_propagator_dec14.md)
**40d77329acb863991456d35dea7ec7704b1ca9d6**.
Keep the full iterated coisometry $Q_a$, spin components and
contact. Permit repeated slots, a fixed list of adjoint paths
of lengths at most $C_* a$ and invariant tensors of norm
at most one at every vertex. Write $I$ for the original
**undivided** four-slot coefficient at fixed links and $B_{\rm f}$
for the normalized free value of this same test at zero mass.
Define the error in the original vacuum units,

$$
          {\cal E}_4=\frac1{P_0}\int|I-p_0B_{\rm f}|\,d\mu_\beta .
$$

For $a u_0\le1$, uniformly over the placements, we obtain

$$
                 \boxed{{\cal E}_4\le C_1 a^2(q^2+S_N+S_0).}         \tag{1}
$$

For two gauge-invariant bilinears, each with both slots at
its own observed root and any attached paths as above, fix
their shapes and translate one by a coarse displacement $d$.
Keep the order of the four slots and the exact product
including both exchanged pairings. Denote this error by
$\mathcal E_4(d)$. With $e=(a u_0)^2+a^3u_0^2(q+\sqrt{S_N})$
from the pair estimate, we prove for $a u_0\le1$

$$
 \boxed{\displaystyle
 \frac1{n^4}\sum_{d\ {\rm observed\ displacements}}{\cal E}_4(d)
       \le C_1\left[e+e^2+\frac{a^6}V S_0\right].}                  \tag{2}
$$

In particular the full averaged error tends to zero if
$e\to0$ and $a^6 S_0/V\to0$. The bound for the exact-zero
part in (2) gains the full displacement count over (1).
A common spectator of modulus at most one may multiply
each difference, even if it depends on the displacement.
No independence of gauge insertions is assumed.

## 2. Positive vacuum and the single low pair

Use $\mathbb E_0$ for integration with $p_0 d\mu_\beta/P_0$.
On invertible fields the original covariance of $\chi_a$ is

$$
 \Sigma=-[c_a1+a^{-1}Q_aD^{-1}Q_a^T]C^{-1},
                     \qquad c_a=(1-a^{-1})/2.
$$

Split the inverse at the projection $\Pi$ onto $|D|\le\tau$,
where $|D|=(D^\dagger D)^{1/2}$. Write $\Sigma_>$ for
the high inverse with the unchanged contact and
$\Sigma_< =\Sigma-\Sigma_>$. Both pieces are skew by
the charge symmetry of $|D|^2=(D+D^\dagger)/2$.
On the positive vacuum $I/p_0$ is the full ordered
Pfaffian with its specified path contractions.

By the [count event](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**
and blocked propagators §3 the mean rank divided by $V$
is at most $C_1 u_0^4$. Erasing the positive mark as
in the pair calculation,

$$
 \frac1V\mathbb E_0\operatorname{Tr}\Pi |D|^{-2}
 =\frac{4P_2}{VP_0}\mathbb E_{\pi_1}
      \frac{\mathbf1_{0<v_l\le\tau^2}}{1-v_l}
 \le 8 S_N .                                                         \tag{3}
$$

The fraction is zero outside its event. Thus (3)
of the pair proof for the normal low inverse gives at any roots
$X,Y$, using the Hilbert–Schmidt norm on their twelve-slot blocks,

$$
 \begin{aligned}
 \mathbb E_0\|\Sigma_<(X,Y)\|_{\rm HS}
                       &\le C_1 a^3 u_0^2\sqrt{S_N},\\
 \mathbb E_0\|\Sigma_<(X,Y)\|_{\rm HS}^2
                       &\le C_1 a^2 S_N .
 \end{aligned}                                                       \tag{4}
$$

The first estimate uses Cauchy–Schwarz on the rank
and the trace in (3). All estimates use simultaneous
fine translation with the original seam signs.

For $a u_0\le1$ the high-only four-slot error relative
to the complete free value is at most
$C_1[(a u_0)^2+(a\tau)^3+(a u_0)^4/(a\tau)^2]\le C_1'a^2 q^2$
by blocked propagators (3) at order two. For a single
high block use also the estimate **before** multiplying
entries in §§4–5 there. There is a bounded block
$\widetilde T$ with

$$
 \mathbb E_0\|\Sigma_>(X,Y)-\widetilde T(X,Y)\|_{\rm HS}^2
                      \le C_1 a^2 q^2 .                             \tag{5}
$$

Indeed use the bounded comparison in those sections
with restored contact and the value zero on the
exceptional set. Perform the argument in the joint law
of the field and the common fine translation.
The projection terms are bounded with first mean
$C_1[a(\tau+u_0)]^3$. The squared inverse term and removed
part of the first variation cost $C_1(a u_0)^4(1+(a\tau)^{-2})$.
The exceptional cost is at most
$C_1(1+1/(a\tau))^2\exp(-V\beta^{-1-1/440})$. This gives
(5) in that joint law, where (4) also holds. Equivalently
one may project the block onto the closed Hilbert–Schmidt
ball containing the comparison. The distance can only
decrease, and this truncation translates with the field.

In the three pairings of the Pfaffian expand each change
from the high-only value. One low block times a bounded
block costs the first line of (4). One low block times the
error of (5) costs $C_1 a^2 q\sqrt{S_N}$. Two low blocks
cost $C_1 a^2 S_N$. All path products are bounded.
Since $a u_0^2\le u_0\le q$, this proves the positive
vacuum part of (1).

## 3. Exact saturation and positions

By [quartic saturation §3](overlap_quartic_saturation_dec13.md)
**397acd0e2b7d16fecad1773d5dcbeca28651e754**
the only possible singular contribution has nullity four.
All four slots must come from the physical projection,
each with coefficient $a^{-1/2}$. Neither a noise contact
nor a complementary nonzero pair can supply a kernel slot.
For an orthonormal frame $U$ of the four kernel columns,
the remaining skew Pfaffian has modulus $p_2$. Therefore
each coordinate contribution to $|I|$ is bounded by

$$
                       p_2 a^{-2}\prod_{i=1}^4
                                \|U^\dagger J_{X_i}\|_{\rm op},      \tag{6}
$$

by the determinant bound on its four columns. Here $J_X$
is the twelve-column map of $Q_a^T$ at root $X$ and
$X_i$ is the root of slot $i$. The real transport permits
complex conjugation of the kernel frame without changing
the block norms. The tensors and finite path list only add
a fixed constant.

In each grid with a fixed offset modulo $a$,

$$
       \sum_{X\ {\rm observed\ roots}}
           \|U^\dagger J_X\|_{\rm op}^2
       \le \operatorname{Tr} U^\dagger Q_a^T Q_a U\le4 .
$$

Each factor in (6) is at most one. Drop two and use
Cauchy–Schwarz on the other two in the translation mean.
The cost is at most $4/n^4=4a^4/V$. For the bilinears in
(2), average also over $d$. The two roots are then
independent uniform positions **within the same grid**
for the counting average. The four factors cost at most
$16/n^8$. By signed translation invariance these means
can be taken before integrating. Since the integral
of $p_2$ on this stratum is exactly $VP_0 S_0$, the
two costs in original units are respectively $C_1 a^2 S_0$
and $C_1 a^6 S_0/V$. This finishes (1) and the singular
contribution to (2). These saturation bounds themselves
hold for every width.

## 4. Exchange of the two bilinears

Consider first the two Pfaffian products in which each
pair joins the two roots. At fixed links, after averaging
the common origin and $d$, the absolute value of either
product is bounded in each grid by

$$
 \frac{C_1}{n^8}\sum_{X,Y\ {\rm observed\ roots}}
                   \|\Sigma(X,Y)\|_{\rm HS}^2
                         =\frac{C_1}{n^8}\|\Sigma\|_{\rm HS}^2 .
$$

This uses the norm of a transpose for the reversed pair.
It includes $X=Y$. Because $Q_a$ has norm one,
for all widths on the positive vacuum,

$$
 \frac1{n^8}\mathbb E_0\|\Sigma\|_{\rm HS}^2
 \le C_1\left(\frac1{n^4}+
        \frac{\mathbb E_0\operatorname{Tr}|D|^{-2}}{a^2 n^8}\right)
 \le C_1'\frac{a^6}V(1+S_N).                                        \tag{7}
$$

For the last inequality use (3) and dyadic summation on
$r<|D|\le2r$ from $\tau$ to one. The mean cost per volume
on a band is at most $C_1 r^{-2}(r+u_0)^4$.
The sum costs $C_1(1+u_0^4/\tau^2)$, bounded at large $N$.
The free inverse uses the thermal count $C_1 V r^4$
down to its gap, giving the same bound with $S_N$ omitted.
Thus the two exchanges together cost at most the right
side of (7) with enlarged constant in the absolute
comparison, retaining all terms. When $a u_0\le1$ this
is at most $C_1(e+e^2)$. Indeed $a^4\le u_0^{-4}$ and
$V u_0^6\ge1$ eventually give $a^6/V\le (a u_0)^2$,
while $V u_0^4\ge1$ gives $a^6 S_N/V\le e^2$.

## 5. Product of the two local readings

At fixed links and fixed grid let an overline denote
uniform averaging over its $n^4$ roots. Let $b_i(X)$,
$i=1,2$, be the high-only invariant bilinear readings,
$f_i(X)$ the complete free readings and $l_i(X)$ the low
contributions. These include the attached paths and
tensors of each test. The high contact is included once.
Use the same shape on translation, with any seam signs on
the rows also on the free comparator. The free values
are bounded by blocked propagators §§2–4. Put
$D_i=\overline{|b_i-f_i|}$ and $L_i=\overline{|l_i|}$,
and let $\mathbb E$ here include $\mathbb E_0$ and the
uniform grid offset. We prove

$$
 \begin{aligned}
 \mathbb E D_i&\le C_1 e,\qquad
 \mathbb E D_i^2\le C_1(e+e^2),\\
 \mathbb E L_i&\le C_1 e,\qquad
 \mathbb E L_i^2\le C_1(e+e^2).
 \end{aligned}                                                       \tag{8}
$$

The first moments follow from blocked propagators (3)
at order one and (4) above. The order-one bound is
$C_1[(a u_0)^2+(a\tau)^3+a^3 u_0^4/\tau]\le C_1'e$.
It is an all-origin estimate. A bound on the mean at
a prescribed offset requires another argument.

On the event of §2 we have at **every** grid offset

$$
 \begin{aligned}
 \overline{\|\Sigma_>(X,X)\|_{\rm HS}}
 &\le C_1+\frac{C_1 a^3}V
     \operatorname{Tr}\left[\mathbf1_{\{\tau<|D|\le1/a\}}|D|^{-1}\right]\\
 &\le C_1'(1+a^3 u_0^4/\tau).
 \end{aligned}                                                       \tag{9}
$$

The contact and inverse above $1/a$ are bounded after
the factor $a^{-1}$. Use the polar factor on the middle
term and sum over the disjoint cells of this single grid.
Below $u_0$ the dyadic count costs $C_1 u_0^4/\tau$
per volume and above it through $1/a$ at most $C_1/a^3$.
This proves (9). Thus $D_i^2\le C_1(1+e)D_i$ there.
On the complement use $D_i\le C_1(1+1/(a\tau))$ and
the exceptional probability. This proves the first
line of (8).

For $L_i$ use the whole low trace at the prescribed offset,

$$
 L_i^2\le
 \frac{C_1 a^6}{V^2}(\operatorname{Tr}\Pi |D|^{-1})^2
 \le\frac{C_1 a^6}{V^2}\operatorname{rank}\Pi\,
                           \operatorname{Tr}\Pi|D|^{-2}.
$$

On the event, $\operatorname{rank}\Pi\le C_1 V u_0^4$,
so the expectation costs at most $C_1 a^6 u_0^4 S_N$ by
(3). On the complement use $\operatorname{rank}\Pi\le12V$,
and perform (3) with this exceptional indicator on both
sides. The one-mark law also satisfies the exceptional
probability bound of §2. In the original units its cost
is at most

$$
         C_1 a^6\frac{P_2}{VP_0}
                               \exp(-V\beta^{-1-1/440}) .
$$

This is absorbed in $e$ without assuming bounded susceptibility.
Indeed by the [pressure bound (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b** and positivity, as
in [fixed degree §2](overlap_fixed_degree_dec13.md)
**385d87a1586e3661f588f5f1f63d8d722995d220**,

$$
  P_2/P_0\le\beta^2 Z_{1/\beta}/Z_0
            \le\beta^2\exp(C_1 V\beta^{-221/220}).
$$

Here $Z_m$ is the original partition at mass $m$ and
$221/220>1+1/440$. This proves (8).

For the direct Pfaffian product subtract its free value
and use the two independent root sums at the same offset.
The absolute mean is bounded by

$$
 C_1\mathbb E\left[D_1+L_1+D_2+L_2+(D_1+L_1)(D_2+L_2)\right]
                         \le C_1'(e+e^2)
$$

by (8) and Cauchy–Schwarz. Together with §§3–4 this proves
(2), including every coincidence. All three Pfaffian
products were estimated separately only on the invertible
locus. The singular term was kept as its undivided exterior
coefficient.

[Exact checks](check_overlap_blocked_quartic_dec15.py)
test the mass weights, four-slot minors, oriented pairings,
common grid average, trace and moment powers. A uniform
bound for the low susceptibilities, fixed physical width
convergence and higher-order saturation remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
