# All terminal paths in the corrected measure and separation from the physical law

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5 and D01–D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Use [transfer (1)–(4)](overlap_layer_transfer_dec20.md) at
**715391b6e8b25b30fd9166ffc15703ad2c2b7010**.
Keep $N=32b$, $b=3^i\ge3$, $V=N^4$, $1\le\beta\le N$,
periodic spatial spin, antiperiodic time and the
[physical ternary tree](uv20_exact_blocking.md).
The original massless terminal top is
$$
 T_b=c_b^{r/2}\operatorname{Pf}(C[D+(bc_b)^{-1}Q_b^T Q_b]),
 \qquad c_b=(1-b^{-1})/2,\quad r=12\cdot32^4 .
$$
Keep $d\nu_L=e^{-L\Delta}d\mu_\beta$ and
$Z(L)=\int p_0 d\nu_L$ as in transfer. For $N$ sufficiently
large and even $L\ge C_0 N^6\log N$ we prove
$$
 \boxed{\displaystyle
       2^{-r/2}\le\frac{\int T_b\,d\nu_L}{Z(L)}\le C_r.}            \tag{1}
$$
This controls the original full coefficient polynomial under
an **additional gauge weight**. In §3 the two laws become
mutually separated by a specific gauge-invariant event.

## 1. A sum of single-slice readings for the actual paths

Let $E$ denote the sum of electric plaquette deficits in
[electric (1)](overlap_layer_electric_dec20.md).
Take a transported unit chiral line on a terminal cell.
Restrict it to one of the $b$ fine time slices and normalize
to unit norm, as in [coherent sampling (1)](coherent_time_slice_sources.md).
Write $v$ for its first partner, choosing a coordinate color
at the root and the stated unit spin. The partner operation
is $\mathrm{spinJ}$ composed with complex conjugation.

We first give a decomposition
$$
       v=\sum_{l\ {\rm rows}} a_l v_l,\qquad
       \sum_{l\ {\rm rows}} a_l^2/\omega_l\le C(1+b^2 E),
       \qquad\sum_{l\ {\rm rows}}\omega_l\le C .                    \tag{2}
$$
All $a_l$ are real. The unit vectors $v_l$ use just the spatial
links on this time slice. The list of their path prescriptions
and the positive $\omega_l$ are independent of the gauge field.
The same coefficients work for the other partner.

Put temporal links within the cell's time interval to identity
by parallel transport from the selected time. Leave that entire
slice unchanged. In these frames the original root vector
acquires one orthogonal color rotation, and temporal spin signs
can be kept outside the cell or included in the common sign.
All paths to this slice have the same time digits and endpoints.
The calculation is for the **original** row on that slice,
since its frame was fixed. A spatial step on a path has an
actual adjoint transport $U$ in these frames and a comparison
transport $U'$ on the same oriented spatial bond at the selected
time. For a fixed spatial bond $e$ write $E(e)$ for the sum of
temporal face deficits based on it over the cell's time interval.
Telescoping adjacent times gives
$$
                 \|U-U'\|^2\le C b E(e),\qquad
              \sum_{e\ {\rm spatial\ bonds}} E(e)\le E.            \tag{3}
$$

Project the path to the spatial lattice, keeping its ordered
steps and the time of each actual step. Each of the $b^3$
endpoints has weight $b^{-3/2}$. The spatial length is at most
$3(b-1)$. First use the whole comparison path. Splitting
the common rotated root into three fixed colors gives three
unit rows of weight $\omega_l=1$, with summed coefficient
square one. For the difference, telescope by replacing one
step at a time. Each summand has the actual prefix through
the start of the changed step, the matrix $U-U'$, and the
comparison suffix after that step. All ordered matrices
act in the original direction from the endpoint to the root.

Group these summands by projected path prefix through the
step, including its ternary level. At level $s=3^h$,
$h=i-1,\ldots,0$, the run in any given spatial direction
has length zero, $s$ or $2s$. A fixed spatial bond at
this level can occur with only one such prefix. Indeed
the displacement along the running axis divided by $3s$
and rounded down determines the earlier digits there.
The position within this run is the remainder. At axes
already visited at the level, the displacement determines
digits through $s$. At later axes it determines digits
through $3s$. Lower digits are absent from the prefix.
The time digits are fixed. This describes also a step used
by both a length-$s$ and a length-$2s$ run.
Use displacements from the cell origin before periodic reduction.

For a prefix used by $n_e$ endpoints at that level, resolve the
row through $U-U'$ in three fixed colors at the start of
the comparison suffix. The normalized suffix vectors $v_l$
use weight $n_e^{-1/2}$ on just those endpoints. Their
three coefficients have sum of squares at most
$C (n_e/b^3)b E(e)$ by (3). Choose, for each of the three,
$$
                    \omega_l=\frac{n_e}{b^3}\frac1{\sqrt{bs}} .
$$
Since the total length at this level per endpoint is at
most $6s$, the weights sum there to at most $18\sqrt{s/b}$.
Using uniqueness of the prefix per bond, the sum of squares
divided by weights is at most $C b\sqrt{bs}\,E$ there.
Sum the geometric series in $\sqrt{s/b}$ to obtain (2).
This procedure allows the same bond to occur at different
levels with different prefixes.

## 2. Comparison in the tilted vacuum

Hold all but one of the centered lines fixed. Its undivided
reading is a nonnegative real quadratic form in real linear
combinations of its two-partner embedding, by
[the centered calculation](coherent_time_slice_sources.md)
with all contacts as in transfer §1. Denote this form by
$A(v)$. Cauchy–Schwarz on its positive square root gives
$$
       A(v)\le
       \left(\sum_{l\ {\rm rows}}a_l^2/\omega_l\right)
                       \sum_{l\ {\rm rows}}\omega_l A(v_l).
$$
Use this one line at a time on $E\le N^{-2}$. The cost per
line is bounded by a constant by (2). For every $q$-line
list of independently sampled times, integrate the upper
bound after dropping that restriction by positivity. All
remaining rows have the required single-slice dependence.
Thus transfer (3) bounds this part in $Z(L)$ units by
$C^q(1+e^{-cL})$, also when the rows resulting from two
different prefixes overlap.

For $E>N^{-2}$, electric (1) gives $\Delta\ge c/(2N^2)$
at sufficiently large $N$. Apply $0\le A_J\le1$ and
the shifted lower bound of transfer (4). The remaining
integral of each such reading in $Z(L)$ units costs at most
$$
                  e^{C V\log L-cL/(2N^2)}
                             \le e^{-c'L/N^2}.                       \tag{4}
$$
The choice of $C_0$ in (1) suffices since
$L/\log L$ is increasing. This includes $q=0$.

The parent coefficient at strength $x_b=2/(b+1)$ costs at
most $[2b/(b+1)]^q$ times the average of the independently
sampled readings by coherent sampling (1). Sum the resulting
bounds over the subsets of $r/2$ lines. Restore the coefficient
$[(1+b^{-1})/2]^{r/2}$ of the
[terminal polynomial](terminal_quadratic_response.md).
This proves the upper bound in (1), with a constant
depending only on the terminal rank. The empty term gives
the lower bound. Every bounded terminal row word and bounded
gauge spectator now obeys the corresponding absolute bound
by [terminal normalization](terminal_normalization_equivalence.md).
Neither the physical mean $b^{-1/2}Q_b$ nor its noise contact
has been changed. Every comparison was made before division
on a field with zero vacuum weight.

## 3. An event separating both pairs of measures

Let $\mathcal E=\{E\le N^{-2}\}$. Under either probability
with density $p_0$ or $T_b$ relative to $d\nu_L$,
$$
              \Pr(\mathcal E^c)\le e^{-c L/N^2}.
$$
Use (4) for the vacuum and $T_b\le1$ for the top, by
the occupation expansion of [layer spectrum §3](overlap_layer_spectrum_dec20.md)
and its total coefficient bound. Apply the lower bound in (1).

Under either probability with the same density relative to
$d\mu_\beta$, one has instead
$$
                    \Pr(\mathcal E)\le e^{-c V\log N}.               \tag{5}
$$
Here is a direct Haar proof. Use the shifted factors as
in [frequency offsets §1](overlap_frequency_offsets_dec20.md).
The denominator is at least
$2^{-r/2}e^{-C V}(1+\beta)^{-3(3V+1)/2}$, using the original
lower bound for the top. The shifted gauge factors and the two
densities are at most one. On $\mathcal E$ insert the majorant
$e^{V-N^6 E}$. Put temporal links to identity except on the
closing step and omit that step's deficits. Integrate spatial
links in descending time order against the incoming face at
each bond. This gives $3(N-1)A$ factors at most $C N^{-9}$
by the Haar estimate of [frequency gauge (2)](overlap_frequency_gauge_dec20.md).
Since $\beta\le N$, division by the stated lower bound proves (5).
The unweighted top in $Z_0$ units satisfies the same small
upper bound on this event.

In particular (1) implies no constant upper bound under
the original law by domination of its density by a
cutoff-independent multiple of the corrected one. The
absolute weight of $\mathcal E^c$ is required in the original
[terminal criterion](terminal_normalization_equivalence.md).

The [exact tests](check_overlap_layer_terminal_dec20.py)
check prefix multiplicities, suffix reconstruction, weight
sums, the positive quadratic inequality and the two time
and Haar exponents.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
