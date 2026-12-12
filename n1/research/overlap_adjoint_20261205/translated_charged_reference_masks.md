# Charged fillings at most translations of an extended-quartet reference

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation on main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Use the actual thermal half-overlap at $V=N^4$, $\beta=3\log N/\pi^2$, its physical row coisometry $Q_b$ of fixed rank $r$, and the original vacuum integral $Z_0$. Fix a connected pattern of at most $M_0$ links, with $M_0$ fixed. At a neutral reference consider its $V$ translations. The following result obtains the strong chiral source comparison on a fraction at least $1-\tau$ of them, for any fixed $\tau>0$. It requires no pointwise decay in space of the hard Green function.

Let $P$ be a reducing quartet of singular value $0\le\sigma\le C/N$ at the reference, with one quaternionic line of each chirality. At zero take these lines to exhaust the kernel. The hard inverse $D_h^{-1}$ is extended by zero on $P$. Assume $\sup_x\|P_xP\|\le A/\sqrt V$, $\sup_x\|D_h^{-1}P_x\|\le A$ and $\|D_h^{-1}\|\le AN$, where $P_x$ projects onto the spin-color space at site $x$. Write $E$ for the total Wilson plaquette deficit; first take $E\le C_E V/\beta$. The constants $A,C,C_E$ are fixed. When a derivative opening is used below, require the quartet isolated from the hard spectrum. With $\partial_{e,X}$ the raw variation of a single link in a unit Lie direction, its extra hypothesis is
$$
 \sum_{\substack{e\\\mathrm{positive\ fine\ links}}}
       \max_{|X|=1}\|P(\partial_{e,X}D)P\|\ge a_0>0 .                    \tag{1}
$$

### Tests on one common reference

For a translated mask $M$, let $K_M$ be the square root of the sum of exponential endpoint weights in [the localized determinant](charged_one_sided_local_minors.md). Let $n_M$ count the sum, over marked terminal-tree edges, of the numbers of descendant sites, counting a site twice if two edges on its path are marked. Set $\eta=(\log\log N)^{-1/2}$. A translation passes the following tests at that reference for a constant $L$ fixed below:
$$
 E_R\le\eta,\quad n_M\le N^2,\quad
 \|K_M(D_h^{-1}+P)Q_b^*\|_{\rm HS}
    +\|Q_b(D_h^{-1}+P)K_M\|_{\rm HS}\le L/N.                           \tag{2}
$$
Here $E_R$ is the energy of cells meeting the mask as in the [local index inequality](local_index_change_probability.md).

At a fixed reference $\sum_M K_M^2\le C_{M_0}1$ by bounded incidence of translated endpoint weights, with summation over the $V$ translations of this pattern. The squared Hilbert–Schmidt sum of either mixed leg divided by $V$ is at most $C_{M_0}r(AN+1)^2/V\le C/N^2$ by the hard operator bound. Use the adjoint for the reversed leg. Hence the last test fails on a fraction at most $C/L^2$. Counting each terminal path of length at most $4b$, $b=N/32$, gives $\sum_M n_M\le C_{M_0} Vb$. The fraction failing the descendant test is at most $C_{M_0}/N$. Each cell occurs a bounded number of times in $\sum_M E_R$, so the energy test fails on a fraction at most $C_{M_0} C_E/(\beta\eta)$. Choose $L$ and then $N$ large enough to make their sum less than $\tau$. This proves the fraction claim separately at **each fixed reference**.

The comparison requires the physical rows after arbitrary changes on the mask. For a new coisometry $Q'$ each of its affected fine coefficients differs in operator norm by at most $2 b^{-2}$, from the two unitary path transports. The change is zero if the path avoids all varied bonds. Thus $\|Q'-Q_b\|_{\rm HS}\le C b^{-2}\sqrt{n_M}$. The two hard-local factors $\|(D_h^{-1}+P)K_M\|_{\rm HS}$ and $\|K_M(D_h^{-1}+P)\|_{\rm HS}$ are bounded by the hard site bounds and normality. On (2) this proves
$$
 \|K_M(D_h^{-1}+P)Q'^*\|+\|Q'(D_h^{-1}+P)K_M\|\le C_L/N               \tag{3}
$$
for every filling of the same exterior. This is the $\gamma=1$ hypothesis of the [full charged determinant estimate](charged_full_source_through_neutral_zero.md) at both chiralities.

### Positive and zero reference poles

At a fixed $p\ge1$, let $\mathcal U_q^{(p)}$ be the union of index-$4q$ fillings, $q\ne0$, admitting a neutral reference **on the actual varied mask** which passes (2) and has $\sigma\ge N^{-p}$ and the three operator bounds above. Different masks may use different references. For the complete terminal density $T_b$,
$$
 \limsup_{N\to\infty}
 \frac{\log [Z_0^{-1}\int_{\mathcal U_q^{(p)}}T_b\,d\mu_\beta]}{\log N}
 \le 4+2(p-1)-\frac{57}{5}|q| .                                        \tag{4}
$$
Indeed (3) verifies the outgoing mixed-leg assumption of the [positive-quartet real Haar average, equation (5)](positive_quartet_vacuum_radial_average.md) on precisely this fiber. Its real-ball lower bound costs only a power of $1+\log(1+\beta^{-1/2}/(V\sigma))$ in addition to the ordinary Haar and gauge costs. In particular $\sigma$ can be smaller than $1/V$ even in unit charge. Formula (4) gives a strictly negative power for $p<47/10$ in that sector.

Instead admit any $0\le\sigma\le C/N$ and require (1) only if $\sigma<V^{-1}$. Call the resulting set of charged fillings $\mathcal U_q$. Then
$$
 \limsup_{N\to\infty}
 \frac{\log [Z_0^{-1}\int_{\mathcal U_q}T_b\,d\mu_\beta]}{\log N}
 \le 10-\frac{57}{5}|q| .                                               \tag{5}
$$
For $\sigma\ge V^{-1}$ use (4) at $p=4$. Below this threshold, the gapped Wilson contour between two extended legs gives $\max_X\|P(\partial_{e,X}D)P\|\le C/V$. In a parallel low frame the derivative of $D_P(1-D_P)^{-1}$ is chiral off diagonal, skew-adjoint and quaternionic, with both chiral blocks on single quaternionic lines. Multiplication by $1-D_P$ on each side multiplies all singular values by the common scalar $1-\sigma^2$. Hence each link has a direction whose least compressed singular value equals the maximum norm in (1). Equation (1) now gives at least $\theta V$ edges with least value at least $a_0/(8V)$ for some fixed $\theta>0$. [Intrinsic derivative and counting argument](distributed_dressed_quartet_openings.md)

Apply the location estimates in the first section to single edges in each of the four orientations with $L$ enlarged so that fewer than $\theta V/2$ edges fail the combined tests for all sufficiently large $N$. Remove the original mask, losing at most $M_0$ edges. At least $\theta V/3$ available opening edges $e$ therefore satisfy their own (2). On the enlarged mask $M\cup\{e\}$ the affected cell energy is at most $2\eta$, the descendant count at most $2N^2$, and the squared weighted input mixed norms are subadditive since $K_{M\cup\{e\}}^2\le K_M^2+K_{\{e\}}^2$. This gives (3) with a larger constant on every filling of the enlarged exterior.

With the same neutral witness, the [real neutral opening on a compact mask and one extra link](distributed_dressed_quartet_openings.md) now gives an integrated lower bound $p_h w(U_0)/(\beta V^2)$ times $\exp[-o(\log N)]$, where $p_h$ is its hard Pfaffian and $w(U_0)$ its gauge weight. For this application the real plaquette estimate uses $E_R\le2\eta$: on balls of radius $c/\sqrt\beta$ all affected faces stay in the positive collar and the Wilson log cost is at most $C\sqrt{\beta M_0\eta}+C_{M_0}$. The low Schur estimates use only the extended quartet, bounded hard site columns and this single link derivative. The [through-zero numerator](charged_full_source_through_neutral_zero.md) on the same enlarged exterior costs $C p_h N^{-2-6|q|}$ plus the charge action in the gauge density. Divide, integrate over exteriors and sum over $e$ after division by $\theta V/3$. This costs at most $12/\theta$ for the extra link and at most $C_{M_0}V$ for the original masks. The action is $27|q|\log N/5-o(\log N)$ by the cellwise index bound, also for the disconnected enlargement. These powers give (5).

For (5) the global energy constraint can be discarded in defining the exterior event: [the absolute energy shell, equation (1)](massless_source_action_range.md) removes a set of true terminal mass at most $C_r e^{-2V}Z_0$. On the retained charged outputs the energy of every candidate neutral witness on the original mask differs by at most $12M_0$ since at most $6M_0$ plaquettes change, each with deficit in $[0,2]$. The reference therefore satisfies $E\le C_E V/\beta$ with a common enlarged constant, and the count of auxiliary low-energy openers applies. Formula (4) needs only the local energy in (2) for its fiber bound. The fraction assertion itself always compares translations at a common specified low-energy neutral field. It does not imply that a prescribed charged configuration admits a reference on a passing mask. The mass of charged configurations with no such reference is not bounded here.

Signed by OpenAI Codex.
