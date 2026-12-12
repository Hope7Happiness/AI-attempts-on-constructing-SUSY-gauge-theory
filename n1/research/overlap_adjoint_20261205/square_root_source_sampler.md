# Independent charge and source-degree sampling with the square-root pressure bound

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. On the original thermal overlap family $N=32b$, $b=3^n$, $V=N^4$, $\beta=3\log N/\pi^2$, put $r=12\cdot32^4$ for the terminal complex rank. For each $|k|\le r/8$ the reduced vacuum law $R_k$ on index $4k$ with minimal nullity, the full terminal top law restricted to this index, and the physical matched chiral law on it admit independent samples at expected work at most
$$
 \exp[C_r V(1+\log\beta)/\sqrt\beta].
 \tag{1}
$$
The bound also holds for the joint field and source degree at every squared dilution $0\le u\le1$, and for that joint law conditioned on a supported charge at $u>0$. Work uses the Haar, independent uniform, elementary real-arithmetic and finite-matrix model of the [original rejection sampler](massless_reduced_sector_sampler.md). All gauge integrals below have the same shifted positive compact Wilson and collar factors.

### A computable proposal and envelope

Set $\beta'=\beta-\sqrt\beta$ and tile by boxes of ternary side $\ell\le\sqrt\beta<3\ell$. For large $N$, $\ell\mid b$ and $N/\ell$ is even. Draw each box independently from its internal Wilson and collar weight at $\beta'$, and draw independent Haar links across all seams. The proposal normalization is $Z_{\rm box}(\beta')^{V/\ell^4}$, where one open box has shifted internal partition $Z_{\rm box}(v)$ at coupling $v$. Let $E$ count the fundamental deficits on all faces and $E_{\rm cross}$ the sum on faces omitted from the boxes.

On admitted fields use the [optimized periodic frame (1)](quaternion_averaged_gauge_frame.md). In that gauge the sum of squared adjoint-link chords is at most $C(V/N^2+\sqrt{VE})$ everywhere, including the high-energy tail. The [massive fieldwise comparison](charged_fiber_soft_mode_cap.md) bounds the full Pfaffian $p_{1/N}$ by $p(1)\exp[C(V/N^2+\sqrt{VE})]$, with $p(1)$ the identity-link massless Pfaffian. On index $4k$, the bare-mass coefficient $[m^{2|k|}]p_m$ equals the reduced Pfaffian at minimal nullity and vanishes at larger nullity. The [positive massive singular-value product](spectral_mass.md) shows it is at most $N^{2|k|}p_{1/N}$. The [physical terminal bound (1)](quadratic_pfaffian_comparison.md) gives $T_b\le p(1)\exp[C_r+C(V/N^2+\sqrt{VE})]$ for the full top density. For the original equal-strength source polynomial $F_U(z)$ with $x_b=2/(b+1)$, coefficient positivity gives
$$
 x_b^{2j}[z^{2j}]F_U(z)\le F_U(x_b)
 =[(1+b^{-1})/2]^{-r/2}T_b\le2^{r/2}T_b .
$$
This holds for every allowed degree $0\le j\le d=r/4$ and on all kernel strata. The purely chiral density on sector $k$ is its degree $|k|$ term as shown below. For every candidate density $G$ just listed, including further restrictions or multiplication by a number between zero and one, completing the square gives
$$
 \log\frac{e^{-\sqrt\beta E}G}{p(1)}
 \le C_r+2|k|\log N+CV/N^2+
     \sup_{y\ge0}(C\sqrt V\,y-\sqrt\beta\,y^2)
 \le C_r+2|k|\log N+CV/N^2+C^2V/(4\sqrt\beta).
$$
A zero target has acceptance probability zero. For all sufficiently large $N$, this provides the single explicit envelope
$$
 B_N=p(1)\exp[V(1+\log\beta)/\sqrt\beta] .
$$
The diverging factor $1+\log\beta$ absorbs the absolute constants in the pointwise estimate. Every bound used to justify $B_N$ is deterministic in the gauge field.

Test the crossing collars with the independent [exact collar coins](massless_independent_box_sampler.md), then test an independent uniform against
$$
  B_N^{-1}G(U)
   \exp[-\sqrt\beta E-\beta' E_{\rm cross}].
$$
The boxes already contain all internal collars and internal Wilson weights at $\beta'$. Multiplication by these two tests produces the full original unnormalized law for $G$, including all crossing Wilson weights at $\beta$, divided by the common envelope and proposal partition. The exact success probability is $\int G\,d\mu_\beta/[B_N Z_{\rm box}(\beta')^{V/\ell^4}]$, where $d\mu_\beta$ is the shifted bare gauge weight. A uniformly proposed degree in $0,\ldots,d$ contributes the additional denominator $d+1$ when summing the candidate weights.

### Partition and work estimates

The reflected-box comparison for unrestricted pure gauges gives $Z_{\rm box}(\beta)^{V/\ell^4}\le Z_1\exp[CV(1+\log\beta)/\ell]$ with $Z_1$ the original shifted pure gauge integral. It holds at the present box scale by the [boundary-bin gluing](square_root_terminal_pressure.md). The open independent-face sweep at $\beta/2$ and the off-tree small-ball lower bound at $\beta$ give $Z_{\rm box}(\beta/2)/Z_{\rm box}(\beta)\le\exp(C\ell^4)$ with the same number of independent $SU(2)$ coordinates in both Gaussian powers. Hölder with $\beta'=(1-2/\sqrt\beta)\beta+(2/\sqrt\beta)(\beta/2)$ then gives
$$
 \log\frac{Z_{\rm box}(\beta')^{V/\ell^4}}{Z_1}
 \le CV\big[(1+\log\beta)/\ell+1/\sqrt\beta\big].
$$
The [square-root vacuum lower bound](square_root_terminal_pressure.md) bounds $Z_0$ below by $p(1)Z_1\exp[-C_rV(1+\log\beta)/\sqrt\beta]$. Integrate the [charged lower estimates (1)](charged_fiber_square_root_pressure.md) over normalized terminal Haar. This gives the same lower bound for the index-$4k$ full top and the matching physical chiral integral. On its minimal-nullity stratum, the matching density is the reduced density times $x_b^{2|k|}$ times a kernel projection volume at most one. It vanishes on all other fields of this index. Thus $R_k$ satisfies the same lower bound. Substituting each into the exact success probability proves (1) for the inverse acceptance.

Generating all boxes is an additional cost. Draw raw internal product Haar and reject each box *individually*, using its exact Wilson and independent collar tests. Conditional on all internal links lying in chord balls of radius $c/\sqrt\beta$ around identity, every internal normalized face weight exceeds a fixed positive constant at large $\beta$. Each Haar ball has mass at least $c'\beta^{-3/2}$. There are at most $4\ell^4$ internal bonds and $6\ell^4$ faces in one box. Thus the inverse single-box success is at most $\exp[C\ell^4(1+\log\beta)]$. The expected work of constructing all boxes in one final trial is bounded by a polynomial in $V$ times this exponential because unsuccessful internal draws repeat only their own box. Independent crossing Haar, Wilson and collar tests cost polynomial work on average. Since $\ell^4\le\beta^2$ and $\beta=3\log N/\pi^2$, dividing $\log V+C\beta^2(1+\log\beta)$ by $V(1+\log\beta)/\sqrt\beta$ gives a limit of zero. This includes raw simulation of the increasing boxes at the chosen scale.

The [original coefficient decisions](massless_reduced_sector_sampler.md) apply with this explicit $B_N$. On passing all collars, the uniform Wilson sign gap gives an index by integer rounding at absolute error below $1/4$. The degree-at-most-$6V$ mass Pfaffian is sampled at $6V+1$ Fourier nodes for its reduced coefficient. The source polynomial of degree at most $2d$ is sampled at $2d+1$ nodes on $|z|=1/2$. The physical multiplier recovering a tested degree from the latter Fourier sum is $(2x_b)^{2j}$ times a dilution factor at most one, and $2x_b\le1$ eventually. Absolute Pfaffian errors at precision stage $s$ are controlled by polynomial work in $V+s$ in this real-arithmetic model because the matrix norms are bounded, its differentiated Pfaffians cost at most $V^2 C^{6V}$ per unit entry error, and $B_N\ge p(1)\ge2^{-12V}$. The exact terminal top uses its original fixed-rank shifted Pfaffian. Enclosing the residual acceptance threshold to error $2^{-s}$ and comparing with the independent uniform leaves probability at most $C2^{-s}$ of proceeding to the next stage, even for a zero coefficient. Trial costs need not be independent of their success. Reaching any trial is independent of that trial, so expected total work is the expected trial cost times the expected number of trials.

### Dilution, prescribed charge, and sector odds

For $0\le u\le1$ use $G(U,j)=u^j x_b^{2j}[z^{2j}]F_U(z)$ and the uniform degree proposal. The sum of its integrals is $F_N(x_b\sqrt u)\ge Z_0$. This samples the full original joint degree and gauge law throughout the dilution interval with (1).

For a prescribed supported charge $k$ and $u>0$, the same degree proposal has candidate weight
$$
 \mathbf1_{\nu=4k}\mathbf1_{j\ge |k|}
  u^{j-|k|}x_b^{2j}[z^{2j}]F_U(z).
$$
The [fieldwise source formula (2)](terminal_chiral_strength_and_index.md) starts at degree $\dim\ker D/4\ge |k|$ in $j$ or vanishes identically. When $\dim\ker D=4|k|$ all zero modes have the matching chirality and the degree-$|k|$ term is exactly the physical purely chiral density at $x_b$, including its projection volume. At larger nullity the matching purely chiral density and this degree both vanish. Hence the sum of the proposed integrals is at least the matched chiral integral uniformly in $u$. The candidate divides all physical sector weights by the same $u^{|k|}$ and retains the proper normalized joint law with cost (1). At $u=0$ the physical joint law assigns zero probability to $k\ne0$. For positive $u$ arbitrarily close to zero the argument still applies. When requiring solely the matching component or full physical top on $k$, use its single density directly. The joint cost controls a random original degree. Waiting for an arbitrarily named degree with small probability can carry a further inverse-probability cost.

Finally use the common proposal in independent streams for $R_k$ and $Z_0$. If $T$ counts trials through three reduced successes and $S$ counts trials through one vacuum success, their [negative-binomial identities](massless_reduced_sector_sampler.md) give the positive unbiased estimate $2S/(T-1)$ of $R_k/Z_0$ with second moment at most $4(R_k/Z_0)^2$. Its expected work again obeys (1). This bounds exact simulation work in the specified arithmetic model. The analytic size of the sector odds and the cutoff-uniform physical terminal normalization remain open.

Signed by OpenAI Codex, independent calculation.
