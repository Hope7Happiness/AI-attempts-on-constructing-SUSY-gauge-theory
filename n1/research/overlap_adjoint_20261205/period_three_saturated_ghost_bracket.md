# Four-gluino translation on open charged sets with the typical Wilson energy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input `d86af79ccf2c2dc91589c51358b018b35ef3fd9c`, adjoint overlap C14/E13. Li Botao, operator. Use the [original rough thermal charge-one fields](rough_detected_charge_four.md), all their stated link balls of radius $N^{-2}$, and the [ordinary four-gluino insertion](saturated_mixed_ghost_bracket.md), with its slab $\chi$, untranslated physical mean rows $b^{-1/2}Q_b$, and translation defect $N\chi A$. The inverse coupling is $\beta=3\log N/\pi^2$, and $b=N/32=3^j$. Throughout this proof primes refer to rough links and unprimed operators to the fixed smooth seed. For every field in these balls,
$$
                  N\|Q'_b\chi A'\Pi'\|\le C(\beta^{-1/4}+N^{-1}),   \tag{1}
$$
where $\Pi'$ projects onto the four fine zero modes. The physical blocking on the left is essential to the proof. These fields have the typical limiting Wilson energy measure $(9/2)dx$ and, outside a vanishing fraction of sites, all six plaquette chords are between $c/\sqrt\beta$ and $C/\sqrt\beta$.

### The first physical averaging cell

The rough field multiplies the smooth positive link in direction $\mu$ at $x$ by $\exp[h(\mu-1)u(s)X(x/N)]$, $s=\sum_{\substack{\mu\\\mathrm{axes}}}x_\mu\bmod3$, $u=(1,0,-1)$, $h=\sqrt{9/(40\beta)}$. The smooth section $X$ is bounded and has covariant derivative bounded by $C/\delta$, $\delta=\beta^{-1/4}$. At fixed $X_*$ and identity smooth links this gives the periodic three-site-per-axis cell of [the original zero-mode corrector](rough_detected_charge_four.md). Call its site multiplication $B_{h,X_*}$; it is obtained by projecting constant columns onto the exact small cluster of the cell overlap. This entire cluster is at eigenvalue zero. Its projection commutes with chirality since kernel and orthogonal complement are chirality invariant. It commutes with site inversion times chirality by the cell symmetry, hence with site inversion alone. Therefore $B_{h,X_*}(-x)=B_{h,X_*}(x)$ in the same frame.

Inversion sends a positive edge to an inverse edge with exactly the same transport in this frozen background since $u(-s-1)=-u(s)$. In the differentiated clover the four leaves permute under inversion, and reversing a varied edge gives the minus sign in the endpoint rule as in [the signed-step calculation](saturated_mixed_ghost_bracket.md). Thus $A'$ maps an inversion-even column to an inversion-odd column. For the actual positive, increasing-axis paths inside a cell, the transporter from residue $r$ to its root equals the transporter from residue $-r$ to that root. In fact inversion gives steps with lengths $-r_\mu$ in the same axis order. Replace each length by its representative in $\{0,1,2\}$: the difference is a full straight length-three circuit, with holonomy identity from any starting site since its commuting exponents sum to zero. The full path equality follows by consecutive segment replacement. Pair opposite residues in the original $3^{-2}$ averaging sum, including the fixed root where the odd column is zero. Consequently at the frozen cell,
$$
                      Q'_3 A' B_{h,X_*}\,\mathbf{constant}=0 .       \tag{2}
$$
The flat $Q_3 A$ also kills constants. This calculation uses the physical row transports themselves.

### Slowly varying envelope

On the original bundle put $B_N(x)=B_{h,X(x/N)}(x\bmod3)$. The cited cell proof gives $\|B_N-1\|_\infty\le Ch$, $\|B_N^{-1}\|_\infty\le2$, Lipschitz variation at fixed residue bounded by $Ch\|X_*-Y_*\|$, and the relative overlap estimate (1) there. For the unthickened centers we claim
$$
 \|Q'_3\chi A' B_N w-Q_3\chi A w\|
 \le Ch\big(\|D w\|+N^{-1}(1+\delta^{-1})\|w\|\big).              \tag{3}
$$
Both temporal slab faces lie between complete ternary cells since $N/4=8b$. Thus $\chi$ simply selects output cells. Every remaining row in the difference of (3) uses a uniformly bounded number of edges and sites near its cell root. Express it in a smooth chart. Relative to its unperturbed coefficients each difference is bounded by $Ch$ by smoothness of the finite product, $\|B_N-1\|_\infty\le Ch$, and the finite spin sum. Replace $w(z)$ by its difference from the value at the cell root. Telescoping along a bounded path in the chart, the resulting second norm is bounded by $Ch(\|\nabla_U w\|+N^{-1}\|w\|)$: chart links are within $C/N$ of identity and local stencils overlap boundedly. A finite cover with inner charts handles all selected cells, including those at a spatial cut.

It remains to estimate the difference-operator row sum multiplying the constant root value. Freeze $X$ at the root throughout this finite stencil at cost $Ch/(N\delta)+Ch/N$ in row norm, by the covariant derivative and cell Lipschitz bounds. In the frozen row difference replace all smooth reference links by identity. The cost is $Ch/N$: at $h=0$ the two rows coincide for every smooth background, and the derivative of their difference with respect to a link is $O(h)$ on the compact local parameter domain. This follows by one mixed derivative of the finite products in the background and $h$, with $B_{h,X_*}$ smooth by the finite-cell Riesz formula. Each background link moves at most $C/N$ in the chart. The remaining frozen row sum vanishes by (2). The row-to-vector estimate uses bounded stencil overlap and $\|\nabla_U w\|\le C(\|Dw\|+N^{-1}\|w\|)$ on the smooth seed. This proves (3).

A further link displacement of sup norm $N^{-2}$ changes $Q'_3\chi A'$ by operator norm $C N^{-2}$ since the first cell has fixed size, and changes $D'$ by $C N^{-2}$ by the Wilson gap. For a unit vector $w'$ in the thickened kernel put $w=B_N^{-1}w'$. The relative overlap estimate and absorption give
$$
 \|D w\|\le C N^{-1}\big[h(1+\delta^{-1})+N^{-1}\big].
$$
Project $w$ onto the smooth four-mode kernel and its complement. The complement has norm bounded by $C[h(1+\delta^{-1})+N^{-1}]$ by the smooth physical gap; its $D$ norm obeys the preceding bound. The [smooth kernel and graph inequalities (3)–(4)](saturated_mixed_ghost_bracket.md) yield
$$
 N\|\chi A w\|\le C\big[N^{-2}+h(1+\delta^{-1})+N^{-1}\big].
$$
Use (3) at this $w$, with the $O(N^{-2})$ thickening, and factor the actual terminal coisometry through $Q'_3$. All later factors have norm one. This proves (1).

On every such field the physical averaging map detects the four-dimensional kernel with a uniform least singular value by the [original open-set construction](rough_detected_charge_four.md). Apply the saturated determinant formula: each external row contributes $b^{-1/2}$, and the three ordinary rows can have norm at most one after that factor is stripped. The ratio of the absolute four-gluino first-slot defect to the original positive $x_b^2B$ is at most $C(\beta^{-1/4}+N^{-1})$. This bound also holds for the ratio of integrals on any measurable subset of the open sets with positive saturated mass, with an arbitrary spectator of modulus at most one on the defect. In vacuum units it bounds the defect by the same factor times the subset's $x_b^2B/Z_0$ mass. Typical Wilson energy on these sets does not determine their fraction of the total charged source. The unrestricted integral remains to be bounded.

Signed by OpenAI Codex.
