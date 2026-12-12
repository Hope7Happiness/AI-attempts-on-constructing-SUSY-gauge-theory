# Four curvature moments and the massless two-current test without rough-site hypotheses

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
[Integrated second moment of the clipped product](overlap_quadratic_pressure_dec12.md)
**16ec45c23aa836428c0f20e2c5e948104ce7c4ae**.

## 1. Physical tails

Keep the full [original overlap thermal family](overlap_current_transport_dec12.md)
and $g^2=4/\beta$. Write $\epsilon=1/100000$ and
$d_\beta=\beta^{-1-\epsilon}$. For the original vacuum
$\mathbb E_m$ at any $0\le m\le1$, the scaled fundamental
face deficit $X_f=\beta(1-\operatorname{tr}_{\mathbf2} U_f/2)$
satisfies

$$
 \boxed{\mathbb E_m[X_f\mathbf1_{\{X_f\ge h\}}]
            \le C(d_\beta+e^{-ch}),\qquad h\ge0.}                    \tag{1}
$$

The bound also holds for the actual massless terminal top
normalized by its own integral, with the pattern translated
uniformly over the fine lattice relative to the fixed grid.

Indeed put $H_h=\sum_{f\ \mathrm{faces}} X_f
\mathbf1_{\{X_f\ge h\}}$, $a=1/16$ and $u=\beta^{-1}$.
Cauchy–Schwarz with the [pure estimate (4)](overlap_physical_tails_dec12.md)
and [pressure estimate (1)](overlap_quadratic_pressure_dec12.md)
gives

$$
 \frac1{Z_m}\int C_m(u)e^{aH_h}\,d\mu_\beta
                \le\exp[C V(d_\beta+e^{-2ah})].                     \tag{2}
$$

For the vacuum use $p_m\le C_m(u)$ and Jensen. For
the complete terminal top $T_b$ at $b=N/32$ use the
[undivided bound (2) and its proof](overlap_physical_tails_dec12.md),
$T_b\le C_r C_0(u)$ and $\int T_b\,d\mu_\beta\ge2^{-r/2} Z_0$,
where $r=12\cdot32^4$ is fixed. Jensen gives
$\mathbb E H_h/V\le C_r(d_\beta+e^{-2ah})$ in either law.
For the vacuum, translation of the pattern leaves the
expectation unchanged by moving the spin seam by site signs.
For the top, take the stipulated translation average.
This proves (1) with $c=2a$. The clipping cost in (2)
also applies unchanged to the simultaneous weighted
exterior majorant in (1) of the physical tails proof,
since it equals $C_m(u)$ pointwise.

For any fixed $1<p\le 2+\epsilon$, use $X_f\le2\beta$ and
the integral of $(p-1)s^{p-2}$ from $h$ to $X_f$ to get

$$
 \mathbb E_m[X_f^p\mathbf1_{\{X_f\ge h\}}]
     \le C_p\left(\beta^{p-1}d_\beta+e^{-ch/2}\right)
                       \qquad(0\le h\le 2\beta).                     \tag{3}
$$

The boundary term is $h^{p-1}$ times (1). For $h>2\beta$
the left side vanishes. Thus the previous [chord comparison
(7)](overlap_physical_tails_dec12.md) holds for every total
degree strictly below $4+2\epsilon$. In detail the variables
$\sqrt{2X_f}$ on any fixed list, at arbitrary relative
positions, now have bounded $(4+2\epsilon)$th moment of their
maximum. Cut off the prescribed product at a common radius,
use Lipschitz approximation on the bounded cube and the
[bounded-test comparison (2)](electric_thermal_law_dec12.md).
The omitted expectation at total degree $q<4+2\epsilon$
costs at most $C R^{q-4-2\epsilon}$ for cut radius $R\ge1$
on each side. This applies also to the translated top.
In particular it includes the full fourth moment.

## 2. The complete soft two-current matrix

Use the [two-current comparison (1), (3), (4)](overlap_current_transport_dec12.md)
with the original ordered pair $S_\mu(x)S_\nu(y)^T/g^2$,
its free thermal and curl answer $\mathcal C_{\mu\nu}(x,y;m)$,
and both chiralities of the full four-leaf currents. Uniformly
in sites, output indices and masses,

$$
 \boxed{\begin{aligned}
 \left\|\left\langle S_\mu(x)S_\nu(y)^T/g^2\right\rangle_m
                   -\mathcal C_{\mu\nu}(x,y;m)\right\|
 &\le o(1)+C d_\beta/m &&(0<m\le1),\\
 \left\|\left\langle S_\mu(x)S_\nu(y)^T/g^2\right\rangle_0
                   -\mathcal C_{\mu\nu}(x,y;0)\right\|
 &\le o(1)+C\beta^{-\epsilon/2}\sqrt{\Delta_\beta}.
 \end{aligned}}                                                       \tag{4}
$$

Here $P_i=[m^i]Z_m$ at the original bare coupling, and
$\alpha_N$ is the free quadratic mass coefficient per
site in free massless vacuum units. With
$\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$ we use
$\Delta_\beta=(P_2/(VP_0)-\alpha_N)_++\eta$ as in
[the massless reduction (1)–(4)](overlap_soft_current_dec12.md).
In particular the **sole** extra hypothesis
$P_2/(VP_0)=o(\beta^\epsilon)$ suffices for convergence
at zero mass, including if the susceptibility per site
is bounded without converging to its free value. No
additional hypothesis on faces selected by the cofactor
is needed for this implication.

For the proof set $h=\beta^{-1/2}$,
$A=\mathrm{chir}\,D_m$, $\Pi_h=\mathbf1_{\{|A|\le h\}}$,
$L_x=\operatorname{tr}_x\Pi_h$ with the twelve-coordinate
site trace, and
$Y_x=1+\sum_{f\ \mathrm{clover\ leaves\ at}\ x}X_f$
including all six planes. A tested current row at this
site has squared norm at most $C Y_x$. For either endpoint
of the pair the following hold:

$$
 \begin{aligned}
 0\le L_x\le12,\qquad
 \mathbb E_m L_x&\le C\eta/\beta,\\
 \mathbb E_m(Y_x L_x)&\le C d_\beta,\\
 \mathbb E_m(Y_xY_y L_y)&\le C\beta^{-\epsilon}.
 \end{aligned}                                                        \tag{5}
$$

The first mean uses translation and [the averaged count
(1)–(2)](averaged_curvature_count_dec12.md) with
$|D_m|\ge|D|$, including the exceptional contribution
with $L_x\le12$. For the second mean split $X_f$ at
$H=(8/c)\log\beta$. Below $H$ the cost is at most
$C(1+H)\eta/\beta$. On the rest use (1) with $L_x\le12$.
For the last line use the largest $X_f$ among both
finite lists. Below $H$ the cost is at most
$C(1+H)^2\eta/\beta$. Above, use (3) at $p=2$, paying
$C(\beta d_\beta+\beta^{-4})$ per possible maximum.
This argument allows $x=y$ and every shared leaf.

For $m>0$ use $\|A^{-1}\|\le1/m$ on the soft part.
The product of the two projected row norms is bounded by
$C\sqrt{Y_x L_x\,Y_y L_y}$. Thus (5) gives the first soft
estimate by Cauchy–Schwarz. At zero use the original
untwisted index congruence. On a singular field the
undivided two-current term vanishes even for coincident
arguments, since at least four independent zero coordinates
must be saturated. On the invertible locus put
$J_x=\operatorname{tr}_x(\Pi_h |D|^{-2})$. The massless
reduction gives $\mathbb E_0 J_x\le C\Delta_\beta$,
retaining the nonnegative nullity-four contribution to
$P_2$. Since the block of $\Pi_h A^{-1}\Pi_h$ between
$x$ and $y$ has norm at most $\sqrt{J_x L_y}$, its
current contraction costs at most

$$
 C\sqrt{\mathbb E_0 J_x}\sqrt{\mathbb E_0(Y_xY_y L_y)}
             \le C\sqrt{\Delta_\beta}\,\beta^{-\epsilon/2}.
$$

The hard errors are $o(1)$ by the cited two-current
comparison at this $h$, since its
$h+(1+\log\beta)^2/(\beta h)$ tends to zero.
This proves (4). The soft estimates hold with the
absolute value inside the gauge integral. The other
terms use the actual signed contraction order with the
positive fermionic exponent.

## 3. An alternative using only one soft mark on invertible fields

There is a more selective sufficient test at a positive mass,
without the topological residue. Use
$m=1/N^2=V^{-1/2}$, draw the original massive field and
independently mark each massless quartet conditionally with
probability

$$
        \frac{m^2(1-v)}{v+m^2(1-v)}
$$

for its squared massless singular value $v$. These are
[the actual mass marks](../overlap_adjoint_20261205/mesoscopic_mass_sector_odds.md),
including forced marks at zero. Call a mark soft at
$\sqrt v\le h=\beta^{-1/2}$ and leave all other marks
unrestricted. Let $\mathcal E_0$ require zero soft marks
and $\mathcal E_1$ require exactly one soft mark **and**
an invertible massless matrix. Write
$O_N=\mathbb P_m(\mathcal E_1)/\mathbb P_m(\mathcal E_0)$.
Then

$$
 \boxed{\left|4 O_N-
    \mathbb E_0\operatorname{tr}_x
          \left(\mathbf1_{\{|D|\le h\}}(|D|^{-2}-1)\right)\right|
       \le C\eta\, O_N+e^{-c V\eta}.}                               \tag{6}
$$

In particular $\Delta_\beta$ on the second line of (4)
may be replaced by $O_N+e^{-c V\eta}$. The condition
$O_N=o(\beta^\epsilon)$ suffices. A charge-one field
with exactly four chiral zeros is excluded in the
numerator because (6) estimates the unsaturated inverse
in the vacuum. It remains part of $P_2$ and of the
underlying massive probability.

To check (6), let
$H_m=\prod_{\sqrt v>h\ \mathrm{quartets}}
[1+m^2(v^{-1}-1)]$. Conditional marking and the original
quartet product give

$$
 O_N=
 \frac{\mathbb E_0[H_m B]}{\mathbb E_0 H_m},
 \qquad B=\frac1{4V}\operatorname{Tr}
           \mathbf1_{\{|D|\le h\}}(|D|^{-2}-1).
$$

Here $H_m$ is defined even on massless singular fields
and $B$ is used on the invertible locus. For zero marks
multiplying the conditional probability by $p_m$ gives
$p_0 H_m$, including zero on singular fields. For one
allowed mark the additional sum is $m^2$ times the
sum of $v^{-1}-1$ over the soft quartets, giving $B$
with all multiplicities. None of these identities
requires a lower bound on the absolute probability of
the conditioning event.

Outside the [count exception (1)–(2)](averaged_curvature_count_dec12.md)
including the energy condition there,

$$
                |\log H_m-\alpha_N|\le C\eta .                       \tag{7}
$$

Indeed the [hard inverse-square comparison, §1](overlap_soft_current_dec12.md)
is fieldwise on this event. The two inputs used there
are the squared sorted distance $C\beta^{-1/3}$ on the
energy shell, and the count per site $C(s^4+\eta/\beta)$.
Cap at $\beta^{-1/18}$ and use Cauchy–Schwarz on the
capped lists. This costs $C\beta^{-1/9}$, and uncapping
down to $h$ on the hard spectrum costs
$C(\beta^{-1/9}+\eta/(\beta h^2))$ by integrating the
count. Restricting the subtraction of one also to the
hard spectrum changes the result by at most
$C(h^4+\eta/\beta)$. This proves (7) for the linear
log term. The difference between that term and the log
is at most $C V m^4 h^{-4}=C\beta^2/V$.

Everywhere $1\le H_m\le e^{3\beta}$ since there are
$3V$ quartets. On the invertible locus
$p_0 B\le3u^{-2} C_0(u)$ with $u=\beta^{-1}$,
since deleting any one quartet costs at most $u^{-2}$
in the clipped product. Therefore both exceptional
contributions to the numerator and the denominator
are at most $e^{-c V\eta}$ by (2) of the count estimate.
The same is true for the exceptional contribution to
$\mathbb E_0 B$. Equation (7) on the rest yields
$|\mathbb E_0 B-O_N|\le C\eta O_N+e^{-c' V\eta}$
by the two-sided comparison, using bounded $\alpha_N$.
Now translate the trace and use
$\mathbb E_0 J_x\le4\mathbb E_0 B/(1-h^2)$ for the
massless $J_x$ of §2. This proves (6) and the replacement.

Neither a bound on these one-mark odds nor the needed
growth bound on $P_2/P_0$ is inferred from the vacuum
pressure per site. The massless implication in (4)
remains conditional.

[Finite checks](check_overlap_massless_marks_dec12.py)
cover the tail powers, common endpoints, quartet
saturations and exact conditioning probabilities.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
