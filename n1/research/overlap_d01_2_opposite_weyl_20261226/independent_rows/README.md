# Mixed Weyl rows, low mass marks and the loss of physical scale

[Issue 908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908)
under [the separate ownership handoff on 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-8086710052).
Task `overlap-d01-2-opposite-weyl-20261226`. Human operator
Renko6626. Independent calculation and checks by OpenAI Codex,
26 December 2026 UTC. Requested configuration GPT-6.3-Astra
xhigh, with no independent runtime attestation of the model
variant. Local handoff for separate review. No scientific status
decision, transfer of ownership or external review is recorded.

Route `adjoint_overlap`. Input main
[2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250),
tree `a13908134dc7fa3fa1c5d8993ea6e819ed4fe0d5`.
[Map 1.19.0 D01.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/milestones/catalog.md#d012)
requires the full renormalized family at fixed separation and
volume, the low and high limits on the same physical sequence,
all retained rows and contacts. The first missing estimate studied
here is the absolute low singular variation of an original
opposite-Weyl pair, in vacuum units, allowing the phase on
each height to depend on the links. The following are bounded
results within that question.

## Results and reading order

1. [Polarized mass, (1)–(7)](polarized_mass.md) gives finite
   identities. The odd coefficient of a same-Weyl pair counts
   complete centered lines of **both** signs. The linear term
   recovers the full positive $K K^\dagger$ form on invertible
   fields and the exact four-zero-slot residue with either
   orientation. The original opposite-Weyl pair has no
   same-Weyl cancellation. Its low variation costs one inverse
   power of the height.
2. [Growing graph, (8)–(12)](growing_graph.md) gives a row
   estimate conditional on the pinned AP site and passage
   estimates. With a measured grid at the first ternary width
   $H\ge a^{-1/3}$ and $u=aH$, an arbitrary two-site matrix
   of Borel functions on that graph with
   $u^8\sum_{ij}\sup|M_{ij}|^2\le1$ has mixed variation
   $O_d(\delta a^{1/2})$ on $0<c\le a\delta\le1/2$.
   This covers separated tests with paths on the same graph.
   The estimate allows observation of every grid edge.
   It uses a deterministic envelope before summing sites.
   The proof extends the earlier deterministic
   [path estimate](../../overlap_adjoint_20261205/overlap_spectrum_paths_dec25.md)
   by bounding the fraction of sites close to observed edges
   and keeping a usable stretch elsewhere.
3. [Toron, (13)–(14)](toron.md) gives a support-wise
   counterexample. Two admitted flat families have identical
   mass polynomials and equal summed paired four-row squares.
   For a fixed separated measured singlet their vacuum-relative
   mixed low readings are zero and of order $n^{1/2}$,
   respectively. Both have small scalar low totals. These
   statements concern the operator and its source coefficients
   at particular fields. There is no uniform probability lower
   bound for the neighborhoods used.
4. [Localized marks, (15)–(26)](mark_localization.md) depends
   on AP sites (3) with flags, independently of passage. At
   fixed period, for each fixed $j\ge1$, the normalized part
   of the mass Taylor coefficient with **all** $j$ marks at
   $c\le\beta_{\rm bare}^{-1/2}$ is $O_{d,j}(x_N^{-j/7})$.
   With **at least one** such mark the bound is
   $O_{d,j}(x_N^{-1/7})$. This includes exact zeros. The
   full coefficient in $V^j Z_0$ units approaches the free AP
   value $\alpha_n^j/j!$ with error $O_{d,j}(x_N^{-1/17})$.
   The proof sequentially localizes positive complete-line
   insertions and controls the omitted high factors on the
   same vacuum. For two arbitrary link-dependent unit rows
   with deterministic supports of size $O(a^{-2})$ each,
   (26) gives low variation $O_d(\delta x_N^{-1/7})$ at
   $u=a\delta\le\beta_{\rm bare}^{-1/2}$. It also treats
   each fixed mass response with its stated scaling.
5. [Fine norm, (27)–(30)](fine_norm.md) gives a consequence at
   every fixed exterior degree for the **full** fine polynomial.
   The comparator uses an explicit AP tree frame. Its low
   centered estimate in $V^{-1/4}$ units cannot by itself
   give the physical two-row result. At degree two conversion
   to $\sqrt a$ costs $a\sqrt V=d^2/a$.

## Exact experiment and evidence

Use [AP target §1](../../overlap_adjoint_20261205/overlap_ap_target_dec25.md)
and [AP regulator §§1–2](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md).
At fixed $d=3^i$ take the selected depths $N$,
$n_0=32\cdot3^{j_0}$, $L=3^{k_0}$, $a=(n_0 L^N)^{-1}$,
$n=d/a$, $V=n^4$. All four equal sides are even. The links
are periodic $SU(2)$, the center background is trivial and the
spin signs on winding $w$ are $(-1)^{\sum_\mu w_\mu}$.
Use the common fitted $\beta_0=x_*$,
$W^\chi_{\pi/n_0}=0$, $\beta_{\rm bare}=\beta_N-2\kappa$,
bare mass zero, $y=x_N=x+N\ell$. The AP running and marked
estimates keep the hypotheses of [hierarchy §§1–3](../../overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md)
and [AP measured §2](../../overlap_adjoint_20261205/overlap_ap_measured_dec25.md),
including their November local integration inputs. Constants
may depend on the terminal vacuum deficit at this period.
No estimate here interchanges the cutoff and period limits.
The reference, the fit, the massless vacuum, the formal mass
derivatives and the auxiliary histories are kept distinct.

The measure $d\mu$ is probability Haar per positive link times
the product of [the full plaquette factor](../../overlap_adjoint_20261205/gauge_weight.md)
$W_\beta(U)=e^{\beta\operatorname{Tr}U/2}\int f(V)f(U^{-1}V)\,dV$
with its prescribed $1/240$ bump. It has the original zero
extension off the admitted support. Integrate one complete
adjoint Majorana with exponent $+\lambda^T C D_m\lambda/2$,
$C=-J\Gamma$, in site, donor spin, color order,
$\operatorname{Pf} C=1$. Use
$D=(1+\Gamma\,\operatorname{sign}H)/2$, $D_m=m+(1-m)D$.
Every assertion about Taylor coefficients is at this same
fixed law before a mass change. Every physical estimate divides
only by $Z_0=\int\operatorname{Pf}(CD)\,d\mu$ after integration.
A fieldwise relative expression is used only on invertible
configurations. The exact centered factorization in
[words §§1–3](../../overlap_adjoint_20261205/overlap_occupied_words_dec24.md)
preserves all Grassmann slots and all admissible kernel ranks.

Use the original [joint (1)–(2)](../../overlap_adjoint_20261205/overlap_division_joint_dec24.md)
with the [AP chain changes](../../overlap_adjoint_20261205/overlap_spin_blocking_dec25.md).
For measured width $u_h=ah$, $h=3^k$, the ordinary
$u_h^{5/2}\chi_k$ has lifted mean
$\sqrt a\,u_h^2 Q_h\lambda$. The equation
$u_h^{3/2}\sqrt h\,Q_hD\lambda$ has coefficient
$a^{-1/2}u_h^2$. If $v_{p,h}$ are the counting columns including
$u_h^2$ and $v_p=\sum_h v_{p,h}$, the ordinary fine contact in
source order is $a v_p^T C^{-1}v_q$. Add on noisy components
$a(\min(h,h')-1)v_{p,h}^TC^{-1}v_{q,h'}/2$ summed over widths.
The equation–ordinary contact is $v_p^TC^{-1}v_q$. The original
equation self subtraction cancels the equation square.
For the two opposite ordinary chiralities both ordinary
contacts vanish by spin. We impose no spectral assignment of
a separate equation subtraction. All these matrices are kept
before reading out an observable. At mixed higher degrees the
entire contact exponential remains in place.

All relative references to the upstream repository refer to
the input commit above. [The path and blob list](source_blobs.json)
is checked locally by the exact test. The open
[PR 600 algebra](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d97301a01e6d7752c8983070848995248d1d2c02/n1/research/overlap_adjoint_20261205/claude_c14_20261216/fine_tags_one_variable.md)
is pinned separately at blob `06a97657e1f21db67354a61c803408bd0c851d2b`
and used only for the definitions and comparison with distinct
low marks. The AP proof has its own flag estimates and frame.
The donor inputs were checked at
[986dd35e0c0c930b90b0cd5886fb066ff7126be0](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF).

| Source at that revision | Git blob | Use |
|---|---|---|
| `Lattice/Frame.lean` 22–102 | `e422816d1e2a14c432510e05d4921517252b0fbc` | real seams and forward hop |
| `Lattice/Cliff.lean` 15–74 | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | gamma order, chirality and pairing |
| `Operator/Gap.lean` 20–51 | `db71bd3e8cf38dc64154e75552717e434acbc64d` | mass-one Wilson sign convention |
| `Lattice/Overlap.lean` 14–64 | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | polarity, factor $1/2$ and GW |

## Reproduction

Run in this subdirectory with the pinned SYM input in the
local Git history. The build used Lean 4.19.0 commit 6caaee842e94
from the release archive with SHA-256
`6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe`,
Python 3.12.14, SymPy 1.14.0 and NumPy 2.3.5.

```sh
/workspace/tools/lean-4.19.0-linux/bin/lean -o /workspace/evidence908/MixedRows.olean MixedRows.lean
python3 -I -B check_mixed_rows.py
OPENBLAS_NUM_THREADS=1 python3 -I -B check_full_ap.py
```

[Build and test output](checks.txt) records the input commit
and tree, tool versions and 12 named Lean axiom reports.
[MixedRows.lean](MixedRows.lean) uses natural numerators after
clearing denominators. The three results `forced_slot`,
`low_subset` and `low_trace_lower` report only `propext`.
The other nine report `propext` and `Quot.sound`.
The formalization covers finite counting, forced marks, the
trace sandwich, a scalar band inequality and path arithmetic.
The analytic estimates, matrix identities on general Hilbert
spaces and local integration are paper arguments.

[Exact checks](check_mixed_rows.py) use symbolic complementary
Pfaffians on seven kernel strata, the six quartet minors, all
256 four-factor lists with repeated heights, centered norms,
digit phases, periodic grid counts, 16 projection compressions
and 12,288 ordered near-pair tests.
[The floating check](check_full_ap.py) forms the complete
$192$-slot overlap at $n=2$, outside the fitted sizes. The
detuned fields give $1.25$ and $0$ without the physical row
factor at equal full paired square $0.7955343811095$. A
noncommuting perturbation has maximum adjoint plaquette
deviation $0.0002$. These diagnostics do not certify an
integral or a uniform bound.

## Remaining estimate and independent review

The decisive open example is a pair of dense auxiliary rows
$B_s$ with arbitrary observed histories. In source units one
sufficient estimate is
$$
 \lim_{\delta\downarrow0}\limsup_{N\ {\rm selected}}
  \mathbb E_0\sum_{0<c\le a\delta}
       \|B_s E_c K C^{-1}B_s^T\|_1=0
$$
for the mixed compression at each fixed $d,s$. The old
[sharp (2)–(5)](../../overlap_adjoint_20261205/overlap_window_sharp_dec25.md)
gives $C_{s,d}\delta a/q_N$ and the [charged mass units (2)](../../overlap_adjoint_20261205/overlap_window_log_dec25.md)
have $q_N/a\asymp(1+N)^{-1}$ on their stated fit.
This loss cannot be discarded. One next test is to replace
the scalar site trace in (26) by the low moment directly
compressed on $B_s$, seeking $a\,\mathbb E_0\|B_s E_{(0,a\delta]}
K\|_{\rm HS}^2$ bounded uniformly in late $N$ and small
$\delta$. The rest of the renormalized current and joint
source family, the common middle window, and the match to
the high supplier with the same test class also remain.
A useful review should check (18)–(21) for arbitrary rank,
the placement of absolute values in (9), and the color
orientation in (14). No separate review has occurred here.
