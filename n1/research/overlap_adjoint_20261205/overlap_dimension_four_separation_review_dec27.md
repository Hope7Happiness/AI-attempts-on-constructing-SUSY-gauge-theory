# Scientific review of the separation estimate at one root

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Planes, Flow and Inverse.

**ACCEPT [Separation §§1–3, (1)–(6)](overlap_dimension_four_separation_dec27.md)**
at **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
All ten direct pins agree on disk and at input
**9baf253ebce74456f3971664246564ae1f82b7a7**.
I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Retain its cited hypotheses from §§7–16 and 118–120, in
particular Proposition 118.6 and Lemma 118.7 on pp. 954–955,
and the adjoint estimates. Use massless adjoint Majorana
overlap with periodic fundamental $SU(2)$ links, four
antiperiodic spin axes, zero angle, trivial imposed center,
all saturations and the original vacuum denominator once.
At fixed $q$ take the cutoff limit before the selected
period limit at the same physical scale.

## 1. The singleton and both grids

[Products §§2–4](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
uses all children and subtracts the whole singleton scalar.
The identity in [Translations (5)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
averages the subtraction in the exponent. Hence the steps
already taken contribute $W_s-P_NW_s$, and the others
contribute $-P_NW_s$. An odd singleton has zero scalar.
The connected maps commute with output mesh translations
of all child data, including their support tests and anchor
shares. The spin signs cancel in this even scalar.

In one axis write $n_s=d/a_s$ for the number of sites.
At frequency $2\pi k/d$, $k$ integral, the root sum
is $n_s$ if $n_s$ divides $k$ and zero otherwise, up to
a common origin phase. On the retained modes the ratio
of the geometric series for $P_N$ is
$\exp(\pm2\pi\mathrm i k/n_N)$. Its $M_{0,N}$th power
is one since $n_0$ divides $n_s$. The normalized sum
therefore equals one exactly when $n_N$ divides $k$,
and zero otherwise. This order of the two operations
is essential. I also checked the two filters by integer
character cycles in 30,000 one-axis cases. Tensoring
the four identities gives the prefactor
$(d/a_s)^4(a_q/d)^4=(a_q/a_s)^4$.

Take the orders $r,R$ and $\delta$ of Lemma 1.
The four-dimensional mode sum converges since $R-r>4$.
After the fixed polynomial in $b_s$ is absorbed, (4)
costs at most
$$
 C M^{\Delta_i-4+2\delta}
           M_{q,s}^{\Delta_i+2\delta-R}.
$$
Below $q$ the nonconstant multiplier costs at most
$C(1+b_s)^{2r}M^{2r-R}$ since $M_{q,N}\ge M$.
The constant mode leaves $M^{-4}M_{0,s}^{\Delta_i+\delta}$.
Both scale sums give (3) since $\Delta_i\ge3$ and the
successive ratios are at least three. The argument
localizes the resulting numerical functional, which has
no remaining link or slot. Taking absolute values of
the fine roots before filtering would lose this gain.

## 2. Internal cuts and the cover estimate

[Connected §1](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**
retains the assigned supports and negative tests.
The unmasked physical start of Products keeps the failed
branches in the integration. Retained starts have their
own masks. The identity with separated singletons uses
the physical start. A starting field counterterm or a
translated local scalar on any subset of size at least
two evaluates a jet on that subset's diagonal. Every
jet of the internal multiplier vanishes there. This
remains true inside the multilinear recursion. The
subtractions of [Scalar §2](overlap_division_scalar_dec24.md)
**ada8435b94c8e452577f8dfbb943ba1707e3d01c**
as extended by Products (8) are zero on failed lifts.
Products of singleton numbers still have to be retained.

By [Columns (1) and §3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**,
$\rho_s/a_q=b_s^2/M_{q,s}$ and
$\rho_s/\rho_q=(b_s/b_q)^2/M_{q,s}$.
Hence every fixed test order costs at most a polynomial
in $1+b_s$ for $s\ge q$. This applies inside each
coefficient norm, including after the regular link
derivatives and in exceptional value. No derivative
of a mask occurs. The joint test estimate follows from
[the ordered norm (5)](overlap_composite_step_dec25.md)
**00e1f47fca40616f1b903db9a731aa1e24dd7e00**
and [Marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
Concatenating the chosen ordered derivatives on disjoint
positions repeats no sequence for the specified lengths.

By [Tests §1](overlap_division_tests_dec24.md)
**91e6fc7d795a6984db065e1c4855a78dffcd575b**
all original argument cells descend from the recorded
support. A surviving cut, including any derivative,
requires distance at least $c a_q$. Chaining its $n$
balls gives (6) in torus distance. In coarse site units
each ball projects within radius $b_s/M_{q,s}+C\le b_q+C$.
Joining incident cells therefore uses at most $C n$
coarse balls. The box hull is the domain of a test
supremum. Its entire volume need never be charged as
active support. If the fine short lift fails, then
$d\le C(1+n)b_sa_s$. Even a path spanning a period
to retain the whole-torus test convention costs at most
$C(1+d/(b_q a_q))\le C'(1+n)$ coarse balls.

For any required finite coarse exponent choose the
corresponding larger output reserve before the ratios
as in [Step §1](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
Products (6) at exponent two on the input suffices,
using Columns §2 and Products (7) once at the output.
A spare unit bounds $(1+n)^H$ for each fixed $H$.
With $M_{q,s}^4$ descendants per root and the fixed
polynomial absorbed, the cost at step $s$ is at most
$$
 C M^{w_I-4+2\delta} M_{q,s}^{w_I+2\delta-H}.
$$
For $H>|w_I|+6$ this is summable, including negative
$w_I$. At $q$ itself the same test argument directly
bounds the regular and exceptional entries of Products (6).

This acceptance covers one occurrence before inserting
pair factors between occurrences. It establishes no
factorization across those cuts or simultaneous limit
of the full product. This is a conditional scientific
review. No formal verification or grade change is claimed.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
