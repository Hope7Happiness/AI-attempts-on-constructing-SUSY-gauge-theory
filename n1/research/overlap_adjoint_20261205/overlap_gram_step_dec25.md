# An integration step with simultaneous gauge, wave and pair readings

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the pair calculation](overlap_gram_pair_dec25.md)
through **d98cd934f66660630de7edfad0e02f9a2ab4a4d8**
and the parameter and cover choices of
[components §1](overlap_occupied_components_dec24.md).
The raw exponential is needed only on the **first**
integration. At every subsequent input the mass
coordinate is inside the regular exterior logarithm.
This distinction avoids identifying a raw operator
with exterior multiplication on a displaced ket.

## 1. The input disks

With $x_j=x+j\ell$ of [trajectory §2](overlap_occupied_trajectory_dec24.md)
put
$$
 W_j=w(x_j)+2^{-(N-j)} x_N^{-1}S_{x_N}^{K},\qquad
      w(x_j)=x_{j+1}^{-1/2}\tau(x_j).                               \tag{1}
$$
The capital $W_j$ here is an allowance at level $j$,
distinct from the wave test $W_{q_f}$ and from
the plaquette weight. The fixed $K$ will be chosen
after the rough estimate for the first integration.
Then delay $x$ as necessary. Uniformly for $j\le N$,
$$
     W_{j+1}\le2 W_j\quad(j<N),\qquad
         w(x_j)\le W_j\le 2x_j^{-1} S_{x_j}^{K}
$$
for $K>1$ since $y^{-1}S_y^K$ decreases for large $y$.

Set $y=x_{s+1}$, $g=y^{-1/2}$, $t'=\tau(x_s)$,
$b=b(x_s)$, as in components. At level $s+1<N$
let $E,K_{\rm exc}$ be the regular residual and
exceptional input arrays. The subscript distinguishes
the latter from the power in (1). Use their usual
norms at exponent one. Take
$$
 \max(\|E\|,\|K_{\rm exc}\|)\le 2 W_{s+1},\qquad
             |v_{s+1}|\le 2 L^{-3/2} W_{s+1}.                     \tag{2}
$$
Require the short scalar zeros and projected
two-leg zeros of inherited §1 on $E$, including
those of pair §1. Use all the symmetry and
locality conditions there, allowing both even charges.
The input logarithm is $E+v_{s+1}U$ with the
stencil and predicates of pair §1. At $s+1=N$
use [heat (5)](overlap_gram_heat_dec25.md) in place
of the residual and exceptional arrays, and
$e^{v_N B/h^2}$ on their left instead of adding
the formal stencil. Use the same disk (2) for
$v_N$. Use the full trial disks for $\beta_{s+1}$
of trajectory §2.

## 2. Output estimates

Use the gauge and wave adjustments of
[wave §§1–3](overlap_occupied_wave_dec24.md),
blob **98e52052436fd601bd05b5449c38bdfced0c89c0**,
and [reset (1)–(7)](overlap_occupied_reset_dec24.md),
blob **24c9d1a2838b102f244d857bf10b0a29ab61f043**.
Write $E'$ for the resulting regular array before
removing its scalar pair coordinate, $K'$ for the
packing, $v'=P_3^{\rm sc} E'$. Both unchanged
kinetic tests vanish. The total scalar shift
is kept exactly as in reset (7), with heat §3 at
entry. Write $z_s$ for the wave and $\Delta_s$ for
the shift subtracted in the inverse coupling update.
One has
$$
 \begin{aligned}
  \|E'\|+\|E'-v'U\|+h^2|z_s|+(t')^2|\Delta_s|
       &\le C\{W_s/L+L|v_{s+1}|\},\\
             |v'-L v_{s+1}|&\le C\{W_s/L+|v_{s+1}|\},\\
           \|K'\|&\le C_{L,h}e^{-c_L S_y^2}.                       \tag{3}
 \end{aligned}
$$
These bounds are on common lists of labels with
zeros included. The leading $C$ can be fixed before
$L,h$, for the fixed cover reserves, by delaying
$x$ afterwards. The outputs are real on the real
data and holomorphic on complex lines of the disks.
Here are the details of the changes in the estimates.

### Connected sums

Use [integrand (1)](overlap_occupied_integrand_dec24.md),
blob **2d7533f6e81eb64d8a9b608248764072445d4367**.
For the raw factor the extra list of pair §3
enters on the left of that Wick calculation.
At subsequent steps distinguish the single
stencil in the exponential, without introducing
a new copy of an excitation slot. Discard equal
signed labels in the entire incoming exterior
list before decorating. These operations preserve
the exact product. At input the total inherited
size is at most $C W_{s+1}$. For the first step
one can use the separate size $y^{-1}S_y^{K_0}$
for the heat residual by heat (5). Exponential
seed gains include the original and all repaired
marks. No assumption on the charge of a whole
component except parity is needed in the two
trees.

More explicitly, with $p$ a fixed polynomial bound
in $1+b+S_y$ with $L,h$ dependent constants, the
hit estimate of components §4 is at most $p$
times the indicated input size. This is
$\le pg$ after delay, also with (1). In §5 there,
multiply a selected inherited type of size $\eta$
by $\epsilon_*/\eta$ and the remaining types by
$\epsilon_*/g$ in the elementary positive bound.
Before rescaling, all inherited sizes are at
most $g$ after delay. After rescaling the
sizes are bounded by a constant times $\epsilon_*$
before the fixed polynomial hit losses. The
negative power defining $\epsilon_*$ in components
§5 pays those losses and both tree margins.
Decrease its prefactor for the extra list.
Undoing the multipliers
gives $pg\eta$ for every contribution involving
that type except its principal singleton. Repeated
vertices of that type use $p\eta^2\le pg\eta$.
At a seed with no second small factor retain
the spare $e^{-c_L S_y^2}$ from components (3)
instead. Every incoming exceptional occurrence
requires such a product in the held charts.
This proves the same bounds when its norm is
allowed (2), even for its charge-two part. All
of these bounds use regular derivatives through
six and the assigned exceptional values. There
is no change to the underlying Gaussian or
the flag area cost.

With no regular or raw insertion the two
retained cumulants and the stationary subtraction
of [generated (1)](overlap_occupied_generated_dec24.md),
blob **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**,
are unchanged. Indeed every new exceptional
occurrence was just bounded by a seed estimate.
The generated norm is below $w(x_s)/L$ after
delay. A principal residual singleton after
the first step has the bound of pair §2 and
inherited (1), at most $C_A W_s/L$ including
the preimages and the summable errors of
inherited §4. At the first step use the **rough**
$ p y^{-1}S_y^{K_0}$ bound on the heat residual,
with no short zeros. The polynomial here is
that of the one incoming estimate and is
independent of the upper allowance $K$.
Fix $K$ larger than $K_0$ plus its degree plus
two. Since $(1+b)^j/S_y$ tends to zero for
each fixed $j$, this cost is below $W_s/L$
after delay. No later step needs this rough
bound on an entire residual.

At zero trial wave the scalar stencil contributes
at most $C_A L|v_{s+1}|$, with reading
$L v_{s+1}$ up to $C_A|v_{s+1}|$, by pair §3.
The nonprincipal errors above are below
$W_s/L$ after delay. Applying the bounded
reading to the other terms proves the second
bound of (3) at this stage. In particular
one needs a bound of order $W_s/L$ on the
unforced mass reading. A bound of order
$W_s$ here would not give the contraction
used below.

### Wave and gauge corrections

Set $\alpha=W_s/L+L|v_{s+1}|$ for this paragraph.
The first bound of wave (5) before fitting
becomes $C_A\alpha$. Its second bound still
holds on $|z|\le g$ since the only new change
in its proof is the total incoming hit, which
is still at most $pg$. The charge of an extra
even insertion does not change the analytic
wave disk of any open or contracted kernel.
For the variation of the additive exponent
the same **opposite-type** stencil $\mathcal D$
of wave (3)–(4) is taken out on the same
recorded paths. Use the wave trial radius
$32 C_w C_A\alpha/h^2$ in wave §3. It lies
inside $g/2$ after delay. Equivalently a
single such disk with $\alpha$ replaced by
its upper bound on (2) gives uniform iteration,
and the equation at the fixed point gives
the sharper bound $h^2|z_s|\le C_A'\alpha$.
The finite test and the short redistribution
of the opposite-type slope use exactly the
bounds of wave (2). All mass readings of
the extracted wave stencil and of both copies
of the short slope correction vanish. The
remaining change of the mass reading is bounded
by $pg|z_s|\le W_s/L$. This proves the second
line of (3) at the fitted wave.

For the scalar adjustments use reset §§2–3
with incoming norm $C_A'\alpha$. The Hessian
test gives $|d_{\rm loc}|+|d_q|\le C\alpha/(t')^2$.
Both are allowed to exceed the usual $C/S_{x_s}$
near the top. The **regular** cost of either
correction, including its enlarged copy in
the second test, is at most $C_A''\alpha$ by
reset (2)–(5). For a failed predicate use the
actual clipping estimate, before dropping its
factor of $t'$. At a hit it gives at most
$$
        C_{L,h}(1+b)^C
        \{\alpha+(|d_{\rm loc}|+|d_q|)(t'+(t')^2)\}
         \le C_{L,h}(1+b)^C \alpha/t'.                              \tag{4}
$$
By (1) and (2) this tends to zero even after
any fixed power of $1+b$. All omitted path
choices are summed with the same length
reserve as in reset §2. Thus (4) satisfies
components §5 and preserves an exponential
gain for every assigned group. The scalar
adjustments never change the two-leg regular
reading. At the end split
$E'=(E'-v'U)+v'U$ on identical predicates,
at cost $C_A\|E'\|$. This is an exact equality
on the whole packing. The residual satisfies
all the required short zeros by pair §1.
The fit, common supports and absolute majorants
give the holomorphy exactly as in reset §4.
This proves (3).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
