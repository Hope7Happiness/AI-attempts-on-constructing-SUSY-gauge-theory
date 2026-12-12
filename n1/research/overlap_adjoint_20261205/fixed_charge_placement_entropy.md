# The placement factor in the neighboring fine-index sectors of the pure gauge law

Issue #305, adjoint overlap C14, input main `b688abac583db6bcc17f6a2c623365d007a5a6bf`. Li Botao, operator. OpenAI Codex, derivation. Write $P_j$ for the probability that the actual thermal adjoint overlap has integer charge $\nu/4=j$ under the original **pure gauge** law. The integer $j$ here labels charge, and the cutoff tends to infinity through $N=32b$, $b$ a power of three. Put $V=N^4$ and $\beta=3\log N/\pi^2$. For every fixed integer $j$, either sign and fixed $\epsilon>0$ there is $c_{j,\epsilon}>0$ such that eventually
$$
 P_{j\pm1}\ \ge\ c_{j,\epsilon} V e^{-(2\pi^2+\epsilon)\beta} P_j .                    \tag{1}
$$
Compared with the [single fixed-position bound](local_charge_insertion.md), the factor $V$ counts disjoint positions. In particular for every fixed integer $h$,
$$
 -2|h|\ \le\ \liminf_{N\to\infty}\frac{\log(P_h/P_0)}{\log N}
 \le \limsup_{N\to\infty}\frac{\log(P_h/P_0)}{\log N}\ \le 0,\qquad
 \liminf_{N\to\infty}\frac{\log P_h}{\log N}\ge -4-2|h|.           \tag{2}
$$

### A sharper neutral starting probability

Given the spatial arrays $X$ on the two time cuts, normalize the two identical half measures of [the conditional sewing formula](conditioned_index_sewing.md). Give each half its internal spatial and mixed-face deficits and one half of the sum of the purely spatial deficits on the cut slices. The two half energies then sum to $E$. For $H=(9/4+\eta)V/\beta$ with fixed $\eta>0$, let $p_X$ be the conditional probability that the half energy exceeds $H$. Under the pure boundary marginal the two halves are conditionally independent. Hence
$$
 (\mathbb E_1 p_X)^2\le\mathbb E_1 p_X^2\le\mathbb P_1\{\beta E/V>9/2+2\eta\}\longrightarrow0
$$
by [the full energy law](running_energy_law.md). For any two halves of energy at most $H$ on this same $X$, their join has energy at most $2H$ and charge the difference of their integer half labels. The [index action inequality](cubical_index_action.md) bounds the diameter of the set of these labels by $2H/(9\pi^2/5)$. There are at most $1+\lfloor 2H/(9\pi^2/5)\rfloor$ such integer labels, including any gaps in their range. Zero charge includes pairs of low-energy halves with equal label. Cauchy–Schwarz first on their label masses and then in the pure boundary marginal gives
$$
 P_0\ge\frac{(1-\mathbb E_1p_X)^2}{1+\lfloor 2H/(9\pi^2/5)\rfloor},\qquad
 \liminf_{N\to\infty}\frac{V}{\beta}P_0\ge\frac{2\pi^2}{5},
$$
where the last bound takes $\eta\downarrow0$ after the cutoff limit.

### An incoming insertion and its distinct inverse images

Fix either sign. Use the corresponding finite buffered link multiplication in [the index insertion](local_charge_insertion.md). It changes $\nu/4$ by the chosen sign on a sufficiently small fixed neighborhood of identity raw links on the buffer. Choose the original discretization on a sufficiently large period of the present lattice family. At identity its energy increment is between $9\pi^2/5$ by the [index action inequality](cubical_index_action.md) and $2\pi^2+\epsilon/2$ by the template construction. Only finitely many incident face deficits change, continuously in the links. Shrink the fixed incoming buffer neighborhood so that throughout it
$$
 5\pi^2/3\ \le\ E(\text{image})-E(\text{input})\ \le\ 2\pi^2+\epsilon.
$$
All affected faces on both fields stay in a fixed compact subset of the positive collar, so their product of collar ratios lies between two fixed positive constants. Each multiplication preserves product Haar and has a pointwise inverse. The original pure gauge density ratio on its image is thus between $c e^{-(2\pi^2+\epsilon)\beta}$ and $C e^{-5\pi^2\beta/3}$ relative to its input.

Choose $M$ translates with disjoint buffered vertex sets, separated so their changed face sets are disjoint, with $cV\le M\le V$. A fixed large ternary spacing fits all sufficiently fine tori in the family. Write $A_i$ for the incoming raw buffer event at position $i$, $B_i$ for its image under that position's multiplication, and $S$ for the number of $B_i$ present. For any set of $d$ distinct positions, apply all their inverse multiplications on the intersection of the corresponding $B_i$. No affected face meets two changes. The inverse map lands in supported configurations and its normalized Haar Jacobian is one. Thus under the full pure gauge law
$$
 \mathbb P_1\!\left(\bigcap_{i\ \mathrm{selected}}B_i\right)\le (C e^{-5\pi^2\beta/3})^d,\qquad
 \mathbb E_1\binom{S}{d}\le \binom{M}{d}(C e^{-5\pi^2\beta/3})^d\le (C/N)^d .     \tag{3}
$$
The last inequality uses $V e^{-5\pi^2\beta/3}=N^{-1}$ exactly. This argument integrates the possibly correlated events; it uses no conditional independence in a charged sector.

### Comparison with the size of the incoming sector

For a sufficiently large constant $K$, the pure gauge probability of $\beta E>K V$ is at most $e^{-cV}$ by [the running energy law](running_energy_law.md). On the complementary set, at least half the $M$ buffers have every internal face chord below any prescribed fixed positive threshold for sufficiently large $N$. Otherwise a fixed positive energy in a positive fraction of the disjoint buffers would exceed $K V/\beta$. On each such open cube the tree gauge has all internal links in half the radius of $A_i$ when the face threshold is chosen small enough. A product Haar choice of sufficiently close site frames on this fixed buffer has probability bounded below by $c_\epsilon>0$ and puts its actual links in $A_i$. The pure gauge law, the energy and the exact sector are gauge invariant. Averaging over these site frames and summing the positions therefore gives
$$
 \mathbb E_1\!\left[\mathbf1_{\nu/4=j}\sum_{\substack{1\le i\le M\\\mathrm{positions}}}\mathbf1_{A_i}\right]
 \ge c_\epsilon V (P_j-e^{-cV}).
$$
Change variables at each position separately, retaining its image multiplicity. For any integer $d\ge1$ this yields
$$
 \begin{aligned}
 c_\epsilon V e^{-(2\pi^2+\epsilon)\beta}(P_j-e^{-cV})
 &\le \mathbb E_1[S\,\mathbf1_{\nu/4=j\pm1}]\\
 &\le d P_{j\pm1}+(d+1)(C/N)^{d+1}.                               \tag{4}
 \end{aligned}
$$
Indeed on $S>d$ one has $S\le(d+1)\binom{S}{d+1}$, so the unrestricted (3) bounds even the entire contribution of this set in the selected output sector.

To compare this absolute error with the signal, first use [the pure neutral lower bound](conditioned_index_sewing.md) and the published two-sided single-position neighboring-sector inequality, with tolerance $\epsilon$, finitely many times. They give
$$
 P_j\ge c_{j,\epsilon}\,\frac{\beta}{V}\,e^{-|j|(2\pi^2+\epsilon)\beta}.
$$
Consequently the first term of (4) before subtracting the exponentially small tail is at least $c_{j,\epsilon}\beta N^{-(|j|+1)(6+3\epsilon/\pi^2)}$. Choose $d+1>(|j|+1)(6+3\epsilon/\pi^2)$, fixed independently of $N$. Both errors in (4) divided by this lower bound tend to zero. Absorbing them proves (1). Iteration from zero uses $V e^{-(2\pi^2+\epsilon)\beta}=N^{-2-3\epsilon/\pi^2}$. Letting $\epsilon$ decrease after the cutoff limit and using $P_h\le P_0$ from conditional reflection gives (2).

These probabilities refer to the original compact-link pure gauge weight, for which the mass-one Majorana Pfaffian equals one. In the massless physical vacuum every sector $h\ne0$ has zero measure. Its terminal sources require estimates for the reduced Pfaffian and the overlap of its kernel with the physical rows.

Signed by OpenAI Codex, independent derivation `phase_review`.
