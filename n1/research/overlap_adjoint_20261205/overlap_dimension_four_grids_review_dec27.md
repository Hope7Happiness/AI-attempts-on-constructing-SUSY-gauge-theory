# Scientific review of the scalar estimate on intervening grids

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Separation, Tuning, Groups
and Sectors.

**ACCEPT [Grids §§1–4, (1)–(8)](overlap_dimension_four_grids_dec27.md)**
at **cd6add3563fd637761cadf3a77022d4973799f95**.
All ten direct pins agree on disk and at input
**a41dcb4c7175d52469071ac3ae553d8eae7fa3b2**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Retain the hypotheses of §§7–16 and 118–120, especially
Proposition 118.6 and Lemma 118.7 on pp. 954–955, and the
cited adjoint estimates. Use massless adjoint Majorana overlap
with periodic fundamental $SU(2)$ links, four antiperiodic
spin axes, zero angle, trivial imposed center, all saturations
and one original vacuum denominator. Take the cutoff limit
at fixed period before the selected period limit at the
same physical scale.

## 1. Remainder on the original positions

Use the total Taylor degree $w_I$ of
[Products (2), (6), (8)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
and the profile lengths $\rho_s=b_s^2 a_s$ of
[Columns (1)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**.
For cover $n$ on a short lift, differentiate the Taylor
polynomial on all $4|I|$ coordinates in any prescribed order
of length $j\le w_I$. The result is the Taylor polynomial
of degree $w_I-j$ of that derivative. The integral remainder
on a unit test at length $\rho_s$, weighted in the finer
norm, therefore costs at most
$$
 C_I\rho_t^j\big(C(1+n)\rho_t\big)^{w_I+1-j}
                    \rho_s^{-(w_I+1)}
 \le C'_I(1+n)^{w_I+1}
          (b_t/b_s)^{2(w_I+1)} M_{s,t}^{-(w_I+1)} .
$$
For $j>w_I$ use $(\rho_t/\rho_s)^j$ directly. For a failed
lift [Scalar §2](overlap_division_scalar_dec24.md)
**ada8435b94c8e452577f8dfbb943ba1707e3d01c**
gives $d\le C(1+n)b_t a_t$ for the period $d$.
Since $\rho_s$ is bounded and $d$ bounded below,
$1\le C'(1+n)\rho_t/\rho_s$. The direct bound at every
$j\le w_I$ then gives the same estimate. For $w_I<0$
only the direct test is needed. These arguments allow
joint tests and use fixed orders throughout.

By [Separation §§2–3](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
and [Packing §3](overlap_dimension_four_packing_dec27.md)
**b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**,
the actual parent cells and Taylor center suffice for
the support. Segments in the hull enter the test norm.
Since $b_t/b_s\le 2^{t-s}\le M_{s,t}$, a projected ball
fits in a bounded number of coarse balls. On a failed
lift a path spanning the period to retain the torus
test domain costs at most $C(1+d/(b_s a_s))\le C'(1+n)$
balls. There are $M_{s,t}^4$ descendants of the scalar
root, counted once for the entire list.

Take $0<2\delta<\min(\epsilon,7/8)$ and absorb the fixed
polynomial in $b_t$ using [Step (3)–(4)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
With the change weight $\omega_t=M_{t,r}^{-1/8}$ or unit
weight, the exponent in (5) is bounded above by
$4+w_I-4+2\delta-\max(0,w_I+1)+1/8\le -7/8+2\delta$.
The integer condition for even sets matters at negative
weight. The remaining factor $M_{0,s}^{2\delta-\epsilon}$
is at most one.

## 2. Difference of samplings

Testing the order $k=|\alpha|$ centered monomial with its
Taylor factorial costs at most $C_I(1+n)^k\rho_t^k$.
Thus the spare cover gives (6). Common sheet changes
have sign one on the diagonal, so the jet is periodic.
Under [Translations (5)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**,
each microscopic site in one axis occurs $M_{0,t}$ times
among the translated sites of the level-$t$ grid as the
shift ranges over $M_{0,N}$ representatives. Indeed the
shift has one prescribed residue modulo $M_{t,N}$ and each
such shift selects one level-$t$ site. The four-axis
factor is $(M_{0,t}/M_{0,N})^4=(a_N/a_t)^4$.

Take the partition after this identity and after evaluating
the jet. Every tangential derivative is a sum over the
original positions. The partitioned jet $f$ thus has
derivatives of order $j$ bounded by $C_j a_s^{-j-k}$ on a
volume at most $C a_s^4$. Its two samplings have identical
multipliers at every frequency selected by the microscopic
grid, including zero, since the centers are microscopic
sites. For $t\ge s$, Fourier summation at order $R>w_I+6$
costs $C_R a_s^{-k}M_{s,t}^{4-R}$ per piece. The exponent
after (6) and division by (3) is at most
$w_I-k+2\delta+1/8-R$. At $t=N$ the difference vanishes.

For $t<s$ the sample count after averaging is bounded by
$C M_{s,N}^4 M_{t,N}^{-4}=C M_{t,s}^{-4}$. Hence the
scale factor in the ratio to (3) is
$$
 M_{0,s}^{2\delta-\epsilon}
 M_{t,s}^{-(w_I-4+2\delta)+k-4}\frac{\omega_t}{\omega_s}
       \le M_{t,s}^{-2\delta}.
$$
This includes $k=w_I$. Both sums converge uniformly
since successive mesh ratios are at least three. Each
piece reads only the original diagonal in its support.
There is no relocation of any gauge argument.

## 3. Subtraction and scale changes

In (2) the local terms from $t\ge s$ cancel except for
their negative averages. The averages for $t<s$ already
enter with negative sign before those steps. This gives
the original multiple term for $r=N$, $W_N=0$. The full
singleton subtraction uses Separation (2)–(4) under
$M_{0,N}\ge M_{0,s}^2$. Singletons have no pair change.

For (8) take only the aligned scalar change at $r$ and
the subsequent differences at $t<r$. The same center
and lift rule on each aligned record make Taylor
subtraction linear on the difference, as in
[Numbers §§1–3](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**.
Zero change on these records leaves the old coefficients
unchanged. The coefficient in microscopic volume units
is exactly
$$
 -\sum_{\substack{0\le t\le r\\\mathrm{levels}}}
                          a_t^{-4} c_{t,\alpha}.
$$
By (6) each summand costs at most
$C_\delta M_{0,t}^{w_I-k+2\delta}$, and the positive
$2\delta$ gives the geometric bound even at $k=w_I$.
At $s=0$ the root count on a fixed physical box costs
$C(1+n)^4 a_0^{-4}$, paid by spare cover at fixed $a_0$.
The gain is $M_{0,r}^{-1/8}$. For a single group the
enlargements of the support above preserve the polynomial
cell count of [Groups §3](overlap_dimension_four_groups_dec27.md)
**e274a34ca30089e3c2e336a0411326d7452bdaed**.

As checks I used exact arithmetic on 280 shifted grids,
56,280 frequency cases, 15,288 differentiated two-variable
Taylor monomials and 210 signed instances of (2).

This acceptance assumes (1) at each operation.
[Tuning (1)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**
and [Volume (1)](overlap_dimension_four_volume_dec27.md)
**3c92ee439af322716b14d5bf81bbfe63c4451c87**
concern a common separation level. The scalar estimate
alone does not establish the nonlinear induction or the
volume estimate for unequal pairs. This is an internal
scientific review without a grade or formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
