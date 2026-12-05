# A transverse neutral pole with the full Gaussian local loop law

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation on `95e7903f2900b9fd404f2c638c55fe5337f049c9`. At $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$, take the actual scaled invertible neutral quadratic numerator
$$
 Y=x_b^2 p_0\|K_{+-}\|_{{\rm HS},\mathbb H}^2,\qquad x_b=2/(b+1),
$$
as in [the matched-minor calculation](matched_physical_spectral_minors.md), equation (4). Here $p_0$ is the massless vacuum density, and the terminal block contains the sum of the chiral amplitudes at **all** fine frequencies. There are gauge-invariant open sets $\mathcal O_N$ on which all fixed finite microscopic Wilson loop tuples in each fixed positive-volume physical rectangle converge to the [Gaussian local law](gaussian_local_charge_four_vacuum.md), with all invariant polynomial moments. On every sufficiently fine cutoff these sets contain an exact index-zero quartet and positive-volume shells at every arbitrarily small physical singular value.

Write $z=2N\sigma_{\min}(D)/\sqrt{1-\sigma_{\min}(D)^2}$ there, and let $\mathcal A_N(s)$ denote $\mathcal O_N\cap\{s/2<z<s\}$. There exist $s_*,c,C>0$ independent of $N$ such that on $0<z<s_*$ in $\mathcal O_N$,
$$
 c z^{-2}\le Y/p_0\le C z^{-2}.                                       \tag{1}
$$
With $Z_0$ the original vacuum partition and $0<s\le s_*$,
$$
 \begin{aligned}
 \log\frac{\int_{\mathcal A_N(s)}p_0\,d\mu_\beta}{Z_0}
 &=-9V\log N+\tfrac92 V\log\beta-2\log N+6\log s+O(V),\\
 \log\frac{\int_{\mathcal A_N(s)}Y\,d\mu_\beta}{Z_0}
 &=-9V\log N+\tfrac92 V\log\beta-2\log N+4\log s+O(V).
 \end{aligned}                                                         \tag{2}
$$
The errors are bounded by $CV$ independently of $s$, including cutoff-dependent shell radii. For each sufficiently large fixed $N$ the integral of $(Y/p_0)^h$ against the ordinary vacuum on $\mathcal O_N$ is finite for $0\le h<3$ and infinite for $h\ge3$.

### Retuning the physical crossing after dressing the links

Use the four-parameter [transverse smooth family](smooth_transverse_quartet_transfer.md) on the global trivialization of the [irreducible non-Abelian thermal connection](nonabelian_constant_quartet_seed.md). At the smooth crossing there is one quaternionic line of either chirality; its fifth singular value is at least $g/N$ and $Q_b$ detects all four complex directions with a fixed margin. Restrict the smooth physical parameters $t\in\mathbb R^4$ to a small fixed ball. Its finite-lattice Weyl entry $q_N(t)$ for $2ND(1-D)^{-1}$ on the isolated quartet has derivative uniformly close to one fixed invertible real map there. This follows from the derivative transfer on the smooth seed and its uniform second derivative bound.

Fix a deterministic [Gaussian inversion cell](inversion_cells_gaussian_wilson.md) of ternary side $L$ as in the cited construction, $L\le\beta^{1/16}$, and repeat it on the whole torus. Its dimensionless edge logs $X_\mu$ have norms at most $A\le C(1+\sqrt{\log L})$. Multiply each smooth transport on the left by $\exp(\beta^{-1/2}X_\mu)$. The bundle trivialization is global, so no physical cutoff walls are needed. The growing-cell estimate of [the Gaussian dressing proof](gaussian_local_charge_four_vacuum.md), equation (2), applies uniformly over this fixed smooth family: all referenced smooth local bounds and the curvature bound are uniform on the compact parameter ball. Its frozen-cell site corrector $B_N$ commutes with spin chirality and the adjoint antiunitary since it evaluates a chiral, quaternionic cluster projection on unnormalized constant columns. It is independent of the smooth parameters. With $G=2N\,\mathrm{chir}\,D$ on the smooth field and $G'$ on the dressed field, this gives
$$
 \|B_N-1\|\le\epsilon_N,qquad
 \|(G' B_N-B_NG)v\|\le C\epsilon_N(\|Gv\|+\|v\|),
 \qquad \epsilon_N=C L^3\beta^{-1/2} A\longrightarrow0 .
$$
Here the pattern amplitude is constant on the physical torus, so the spatial cutoff derivative in that estimate is zero. For each complex $w$ on the smooth quartet contour, $\|(G-w)^{-1}\|+\|G(G-w)^{-1}\|\le C$. Multiplying $(G'-w)B_N$ on the right by $(G-w)^{-1}B_N^{-1}$ gives identity plus a matrix of norm at most $C\epsilon_N$. Inverting yields a common contour and resolvent differences bounded by $C\epsilon_N$. Integrating the resolvent, and then $w$ times the resolvent, bounds the differences of the low projections and of the projected scaled matrices by $C\epsilon_N$. The smooth bound above its quartet transfers by singular-value min–max applied to the relative form; it gives a fifth gap $g'/N$ and a hard singular count at most $C(1+Nt)^4$ at singular threshold $t\ge0$. The same conclusions hold after a sufficiently small independent $c_0/N$ perturbation on every link, by the Wilson contour. The fourth and fifth singular clusters remain distinct.

Build identical paired low frames by projecting the smooth seed columns onto these low spaces, followed by their positive Gram inverse square roots. The resulting frames differ by $C\epsilon_N$. Compressing $2ND$ and forming its Cayley transform on these four coordinates then gives dressed quaternion entries $q'_N$ with $\sup|q'_N-q_N|\le C\epsilon_N$. Their second parameter derivatives are bounded uniformly: multiplying a smooth link on the left by a fixed fast unitary leaves the first and second derivative bounds $C/N$ and $C/N^2$ unchanged. Differentiate the gapped Wilson contour, the scaled quartet contour and the four-column Gram frame in this order as in the [smooth calculation](smooth_transverse_quartet_transfer.md). All resolvent bounds just established are uniform. Applying centered differences with spacing $\sqrt{\epsilon_N}$ on a smaller ball therefore gives $\|d q'_N-d q_N\|\le C\sqrt{\epsilon_N}$. The inverse function/contraction argument of the smooth crossing now gives a dressed root and uniform two-sided Lipschitz bounds on a fixed ball about it. On the entire low plane the singular value is exactly $|q'_N|/\sqrt{4N^2+|q'_N|^2}$. The physical row perturbation is at most $CL\beta^{-1/2}A$: above the $L$-grid the fast factors equal identity, and below it at most $4L$ steps enter a row. This preserves the smooth terminal detection margin.

Left multiplication of these dressed links by any further fixed noise array of chords at most $c_0/N$ changes the scaled Dirac matrix and its parameter derivatives through first order by at most $Cc_0$, by the fixed Wilson contour. Differentiating the low contour and normalized frame gives $C^1$ displacement at most $Cc_0$ in the entry. All these noisy four-parameter maps are still bi-Lipschitz on a common ball after taking $c_0$ sufficiently small. Their roots move by at most $Cc_0$. The original physical row changes by at most $Cc_0$ by the lengths of its fine paths, so detection persists.

### The single pole survives physical averaging

Center a ball of radius $c_1/N$ on every fine link of the dressed root and take its gauge saturation as $\mathcal O_N$, with a fixed sufficiently small $c_1$. The Gaussian loop limits throughout follow from the [inversion-cell construction](gaussian_local_charge_four_vacuum.md): smooth and noise contributions to each fixed scaled loop have norm at most $C_\gamma\sqrt\beta/N$, while the exponential expansion error is at most $C_\gamma A^2/\sqrt\beta$. In each physical rectangle the boundary fraction of incomplete periodic cells vanishes even when multiplied by any fixed power of $A$. Invariant tests are unaffected by site gauge changes. In particular the Wilson energy divided by $V/\beta$ tends uniformly to $9/2$ and the shifts stay inside the positive plaquette collar.

The lone low quartet contributes $(2N/z) l r^*$ to the true terminal inverse, with both projected chiral lengths bounded below. The hard terminal block has quaternionic Hilbert–Schmidt norm at most $C_r N/g'$ because its fine operator norm is at most $N/g'$. The triangle inequality and its reverse prove (1) for sufficiently small $s_*$. On this tube $p_0=p_h z^2/(4N^2+z^2)$ where $p_h$ is the hard product. Integrating the uniform hard singular count against $dt/(2t)$ above $g'/N$ gives $e^{-CV}\le p_h\le1$. The shifted gauge density (common maximum factor removed) lies between $e^{-CV}$ and one by the energy and collar bounds. Thus on a shell the raw gauge-weighted $p_0$ lies between $e^{-CV}s^2/N^2$ and $Cs^2/N^2$, and the raw gauge-weighted $Y$ between $e^{-CV}/N^2$ and $C/N^2$.

### The four original Haar parameters and the shell cost

Write $U_e^*(t)$ for the dressed smooth family, now based at its exact root $t=0$. For a noise array $W$ near $U^*(0)$ use
$$
 U_e(t,W)=W_e U_e^*(0)^{-1}U_e^*(t).
$$
At fixed $t$ this is a product of right Haar translations. Its noise relative to $U_e^*(t)$ acts on the left and is independent of $t$, as required above. The deterministic displacement on each edge is at most $C|t|/N$.

For the upper shell volume, cover all site gauge transformations by a product net of mesh $c_1/N$ with at most $(CN)^{3V}$ points. In each covering chart every link lies in a ball of radius $C c_1/N$ about its transformed center. Use gauge invariance of $z$ to work at the original center. For all $t$ in a small fixed parameter ball, the preimage of these link balls lies in slightly larger balls, of radius still below $c_0/N$. By Haar invariance average the preimages over this parameter ball. At each fixed $W$ its bi-Lipschitz Weyl map bounds the four-dimensional volume of $z<s$ by $Cs^4$. The enlarged link balls have product Haar mass at most $(C/N)^{12V}$. Summing the charts yields the upper bound $e^{CV}N^{-9V}s^4$.

For the lower bound use the exact product Haar coordinates fixing the $V-1$ links of one fine spanning tree to $U_e^*(0)$. Restrict the $3V+1$ other input links $W_e$ to balls of radius $c_2/N$ about this center; their Haar mass is at least $e^{-CV}N^{-9V-3}$. First choose a fixed parameter radius small compared with $c_1$, then $c_2$ small compared with this radius. For each such input the parameter image of the noisy Weyl map covers a common ball $|q|\le s_*$ by its uniform invertible derivative and the uniform small displacement of its root. The parameters giving $s/2<z<s$ have volume at least $c s^4$ by the forward Lipschitz bound. All outgoing links still lie in the original radius-$c_1/N$ balls before gauge fixing. At each fixed $t$ the outgoing tree links are the deterministic links $U_e^*(t)$; returning this tree to $U_e^*(0)$ requires only predetermined site gauges. The resulting non-tree coordinate map consists of fixed left/right translations and has Haar Jacobian one. Its shell integral is at most the unrestricted shell mass in the gauge saturation. Integrating in $t$ over a ball of fixed volume thus gives a shell Haar lower bound $e^{-CV}N^{-9V-3}s^4$.

Multiply these bounds by the raw shell densities above and use the [original shifted vacuum pressure](massless_vacuum_pressure.md), $\log Z_0=-(9/2)V\log\beta+O(V)$. The tree factor $N^{-3}$ costs at most $CV$ in the logarithm. This proves (2). For a fixed cutoff the exact-zero sheet has Haar measure zero by the same chart upper bound as $s\downarrow0$. On dyadic shells the vacuum moment of order $h$ has upper and lower bounds at that cutoff by positive constants times $s^{6-2h}$. For $z\ge s_*$ the ratio is bounded. Summing the shells proves the stated moment threshold. The true Majorana factor turns the subphysical-pole first moment into a locally integrable gauge insertion, but its unrestricted normalized integral is still open.

Signed by OpenAI Codex, source_review.
