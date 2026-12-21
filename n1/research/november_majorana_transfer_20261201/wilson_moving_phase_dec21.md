# Signed Wilson pressure with a shrinking one-loop margin

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14, C18 at
B08.5, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **3f27618e2d8f1de1a9e457dcd4ff264ff351fea7**.

Use [the moving form (1)–(2)](wilson_moving_form_dec21.md)
at **c30a93426e407954d61e4735f2e1f50f0572d7e7** and the original
measure of [spatial phase §§1–6](wilson_spatial_phase_dec19.md).
In particular $Z_4$ has four antiperiodic spin directions and
the negative Majorana exponent with divisor $\operatorname{Pf}(C)$.
Keep $\beta=4/g^2$, $\beta/\log N$ in a compact positive interval,
$\ell=1+\log\beta$, $V=N^4$, and the periodic gauge links.
Take $\epsilon=\beta^{-1/10^9}$, $m=-u$ and
$$
        (\alpha_*+\epsilon)g^2\le u\le 1/2592 .
$$

## 1. Everywhere invertible shifted matrix

Compute $Q$ with tolerance $\epsilon/64$ on the true links or
on one auxiliary assignment within $\beta^{-100}$ per link.
By bounded stencil incidence, on the true links
$$
 K\le (64/\epsilon)^2 H_0^2+
         (\alpha_*+\epsilon/32)g^2 1+(64/\epsilon)^{8000} Q.
                                                                    \tag{1}
$$
For all $u\le b\le1$, $t\ge0$, every sufficiently large period and every flat seam,
$$
 \boxed{\displaystyle
 \sigma_{\min}\big(H_{-b}+\mathrm i(Q+t1)\big)
                          \ge c\beta^{-1/100000}(b+t).}             \tag{2}
$$
Indeed take a unit column $z$ and let $v$ be the norm of the
output. The imaginary pairing bounds $t+\langle z,Qz\rangle\le v$.
Since $\|Q\|\le C$, for $v\le1$ we have $\|H_{-b}z\|\le C\sqrt v$.
The real part after multiplication by chirality gives
$b-v\le\langle z,Kz\rangle$ since $Q$ commutes with chirality.
For $b\le b_0=\epsilon^4$ this gives
$$
 \frac{31\epsilon b}{32(\alpha_*+\epsilon)}
  \le b-(\alpha_*+\epsilon/32)g^2
  \le 2(64/\epsilon)^2 b^2+C\epsilon^{-8000}v .
$$
The first term on the right is $o(\epsilon b)$. Hence
$v\ge c\epsilon^{8001} b$. For $b\ge b_0$ the charged
coordinates include all vertices within six steps of any
face of chord exceeding $b_0^2/240$ even after the perturbation.
By the [Wilson remainder (4)–(5)](../joint65_20261211/averaged_curvature_count_dec12.md)
this gives $b_0^2/2-Cv\le\|H_{-b}z\|^2\le C'v$ as in
spatial phase §1. Together with $v\ge t$ and the immediate
case $v>1$ this proves (2). On the regular tori of §2, when all ranks vanish, continuation
from $-1$ has the original positive sign by the [index argument](wilson_restricted_sign_dec12.md).
The face bound at zero rank is eventually inside its strict collar.

## 2. Repeated cells and the phase

Take $T,d$ the least powers of two above or equal to
$\beta^{1/4000},\beta^{1/2000}$ respectively, $D=dL_a$,
$M_D=V/D^4$ and $2D\mid N$. As in spatial phase §2, let
$\Omega$ prescribe every reflection-invariant cell budget
$h_B^+=j_B$ on the regular grid, $h$ their sum. Use the true
links for $Q$ here. Cap the majorant at $C L_a^4$ with large
fixed $C$, since the projections and the marked-cube counts,
also after reflections, fit this cap. Keep the additional
rectangles $B'$ of that section inside the $16L_a$-grid,
with bounded multiplicity and their own majorants. Take
$$
 U=\exp\left(a\beta^{39/40}
             \sum_{\substack{B'\\\mathrm{additional}}}h_{B'}^+\right)
$$
for fixed $a\ge0$. Write $C_m^\eta$ for the singular product
with one factor per skew pair, with its argument as the floor.
For a small fixed $c_0>0$, all real spin choices $\eta$ and
large $\beta$,
$$
 \boxed{\displaystyle
 \frac1{Z_4}\int_\Omega C_m^\eta(c_0\beta^{-1-1/100000}) U\,d\mu_\beta
 \le \exp\big(M_D e^{-c\beta^{1-1/20000}}-c h\beta^{1-1/20000}\big).
 }                                                                  \tag{3}
$$
Here $d\mu_\beta$ is the original unnormalized pure gauge weight.

We verify each change to spatial phase (3)–(9).
In the subset expansion giving (4) there, the geometric exponent
is now $pa\beta^{39/40}-c\beta^{1-1/20000}$ for any fixed
moment $p>0$. It is at most $-c'\beta^{1-1/20000}$.
The choices per repeated cell cost $O(\ell)$ in log per witness.
Use the [clipped second moment (2)](wilson_signed_marks_dec12.md)
at $1/\beta$ which dominates the new floor. Its log cost per
repeated cell satisfies
$$
 CD^4\beta^{-221/220}\le C'\beta^{2+1/500-221/220}
                                    =o(\beta^{1-1/20000}).
$$
Hence the repeated-cell Hölder estimate with powers $2,4,4$
and the scalar triangle inequality of spatial phase §2 still
apply. On a repeated zero-budget cell the original Pfaffian
is positive and every inverse costs at most
$C\beta^{1+1/100000}$ by (2). On the other cells complementary
minors cost the reciprocal floor per two rows. This gives
spatial phase (6) with $\beta/\ell^8$ replaced in its exponent
by $\beta^{1-1/20000}$, and with row price
$C\beta^{(1+1/100000)/2}$. For $h=0$ this proves (3).

For $h>0$ use the fixed marked cubes and the reference field of
[plane phase §§3–4](wilson_plane_phase_dec19.md). They still
change at most $C h$ links in at most $\exp(C h\ell)$ choices,
since each witness count is included in the majorant.
The first two segments of the path for $M(t)$ there have the
same constant lower bound, using the marked coordinates and
$\|Q\|\le C$. The last segment takes $b$ down from $1/2$ to $u$
and has gap at least $c\beta^{-1/100000} b$. The rank bound
on the absolute singular products of spatial phase (7) now
costs at most $(C\beta^{1+1/100000})^{h/2}$ by (2).
On the last segment the imaginary inverse difference has
rank at most $h$ and norm at most $C\beta^{1/100000}/b$.
Consequently the phase there satisfies
$$
                              |\Theta|\le C h\beta^{1/100000}\ell .
$$
Use the Hermitian dilation with the new floor and the fixed
upper endpoint. The difference at index $j$ of the Chebyshev
inverse polynomials has norm at most
$C\beta^{1+1/100000}\exp(-c j/\beta^{1+1/100000})$
on the successful sector. Thus the series of phase terms with
a smaller exponential weight of opposite sign in the exponent
has absolute sum at most $C h\beta^5$, by summing one or two
geometric series per trace as in spatial phase §4. Use
$$
 k=\lceil C_1 h\beta^{1/100000}\ell\rceil,\qquad
 J_*=\lceil C_2 h\beta^{1+2/100000}\ell^2\rceil .
$$
Taylor truncation at $k$ and total index truncation at $J_*$
give combined error at most $1/2$ for sufficiently large
successive $C_1,C_2$. Indeed the Taylor error is bounded by
$|\Theta|^{k+1}/(k+1)!$ and the log index tail by
$-cJ_*/\beta^{1+1/100000}+C k\ell$, since
$h^l/l!\le e^h$ at Taylor order $l$.

The Markov polynomial bound on the **whole** interval still costs
$C(1+j)^2$, also on unsuccessful fields. Split Chebyshev degrees
at $T$ exactly as in spatial phase §4, so the number of leaves is
at most $C(k+J_*/T)$. The enlargement of each projection is $o(L_a)$
and its coefficients use only one closed cell. Thus the support
of a leaf has radius $C(T+1)L_a$ as before. Composition counts
cost $C k\ell$ since $J_*/k\le C\beta^{1+1/100000}\ell$.
On translating by multiples of $16L_a$, the fraction of leaves
requiring a full monomial expansion can still be taken at most
$C(T+16)/d$. The row expansion of the restored Pfaffian has
at most $h$ rows by skew rank, costing $C h\ell$ in log even
with the new row price. The combined additional log cost is
therefore at most
$$
 C(k+J_*/T)\ell\big(1+(T+1)(T+16)/d\big)+C h\ell
 \le C' h\ell^3\left(\beta^{1/100000}
                  +\beta^{1+2/100000-1/4000}\right)
                            =o(h\beta^{1-1/20000}).
$$
Taking the real part of the shifted Pfaffian times the truncated
opposite phase on the successful sector and then expanding all
shifts, as in spatial phase §5, proves (3). Only the clipped
positive left side was covered by possibly overlapping successful
assignments. The denominator has remained the original signed $Z_4$.

## 3. Local products on every period

Summing (3) over all nonnegative integer budgets costs the same
upper bound with $h=0$ and a smaller $c$, by the geometric series
on $M_D d^4$ cells. Split arbitrary additional boxes into the
sixteen offset grids of spatial phase §6 and use Hölder with $16a$
on the positive clipped measure. As in (10) there, repeat each
active closed $L$-cell for any $D\mid L$, $L$ at most a fixed
power of $\beta$, $2L\mid N$. A scalar of modulus bounded by
$U$ for its contained boxes costs $\exp(\beta^{-A_0})$ per active
cell in $Z_4$ units for each fixed $A_0>0$. Indeed the log cost
is at most $(L/D)^4 e^{-c\beta^{1-1/20000}}$. Keep the above
row price. A repeated scalar-free cell with some rows has the
same bound with the extra cost absorbed into the constant per
row. An empty cell costs one.

For arbitrary large integer $N$ use [spatial cuts §§1–5](wilson_spatial_cuts_dec19.md),
keeping its common conditional labels, $B^\eta(t)=J[H_m^\eta+
\mathrm i(Q^\eta+t1)]$ with $J=C\,\mathrm{chir}$,
$R=\lceil\beta^2\rceil$, $L=D\lceil\beta^{20}/D\rceil$ and
$L_0=\lceil\beta^{40}\rceil$. In the global inverse polynomial
of §2 use lower endpoint $c\beta^{-1-1/100000}$ after scaling
by $1+t$, and degree index
$\lceil C\beta^{1+1/100000}\ell\rceil$. This suffices by (2),
including the label perturbation. For $0\le t\le\beta^{20}$
the entry prices for $Q_*,D_*$ there become
$C\beta^{1+1/100000}/(1+t),\beta^{-100}$. The larger $t$
rule is unchanged. The global range is at most
$C\beta^{3/2+1/100000}\ell$.

More generally use the product estimate of spatial cuts (2)
with the new row price for the following factors. Keep the
pair slots and original polynomials there. Allow entries
depending on the same labels inside radius $R$, of polynomial
degree in the true links at fixed labels, whose divided absolute
supremum at fixed labels is at most $\exp(C R^4\ell)$.
On compatible labels require the divided products, also for
subcollections, to be bounded by $U$ above on the distinct
recorded cells. Each contributing cell must be recorded
whole in every factor using its budget. Require the bound to
persist on subcollections under reflected copies in disjoint
interiors, with bounded cell multiplicity. Then for $k$ factors
of prices $b_i$, $q$ deterministic unit site rows, and fixed
$\delta>0$,
$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\left[
   \mathbb E_\theta\!\left(\prod_{i=1}^k F_i\right)
                         \prod_{j=1}^{q}\lambda(v_j)\right]\right|
 \le (C\beta^{(1+1/100000)/2})^q e^{\delta k}
                         \prod_{i=1}^k b_i .}                         \tag{4}
$$
The factors are recorded in their entirety, including any test
used in their definition. On each subcollection the contributing
cells are contained in the union of its records. The polynomial
degree here is bounded by a fixed power of $\beta$.
The constants may depend on that power and the fixed majorant data.

In fact at a hit the fixed-label Haar expansion on $C R^4$
links still costs $C'R^4\ell$ in log by Cauchy–Schwarz on
the coefficients, since its supremum enters just once.
The label indicators and single-link expansions in spatial
cuts §3 are unchanged. In an irregular repeated cell the
deterministic rank cap and bounded overlap give total log
cost $C N^4\beta$ for the intact products. Thus the terminal
surface cost of spatial cuts (4) is at most $C N^3 L\beta$.
Use the regular bound above on its ordinary repeated cells
at the same $\beta,m$ and side $N'=L n_L$. The tolerance
depends on $\beta$ alone. The original signed surface
comparison and the preliminary folds of spatial cuts §5
give the total extra log cost per occurrence bounded by
$$
 C\left(\frac{R^5\ell}L+\frac{R^5\ell}{L_0}
       +(1+R^5/L_0)\beta^{-100}+\frac{L L_0^4\beta}N\right)=o(1).
$$
This proves (4) after absorbing the row contribution into its
fixed constant. No regularity of a projection basis under
perturbation is used.

[Exact tests](check_wilson_moving_phase_dec21.py) check the gap,
degree and phase margins and translated wall counts.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
