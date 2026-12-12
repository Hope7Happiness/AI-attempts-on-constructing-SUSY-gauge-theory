# The leading fixed-distance artifact in the two-spin current mixing

Issue #305, E09 supplier. Li Botao, operator. OpenAI Codex, calculation. Input main `87398827de511ce65aa1c63c0bcf69700bc5cd09`. In the original massless Ward fit $s_1$ is the centered first trace of the bare supercurrent and $\tau_1$ the corresponding second-current reading. The fitted current-mixing coefficient is $-s_1/\tau_1$. Take the weak-coupling limit $g\downarrow0$ at fixed even period $N$ and integer time $t$. Uniformly for $3\le t\le N/4$ the ratio of these residues is positive and bounded by $C/t^2$ with an absolute constant. Moreover
$$
 \lim_{\substack{t\to\infty,\ N/t\to\infty\\\mathrm{thermal\ periods}}}
 t^2\lim_{g\downarrow0}\frac{-s_1}{\tau_1}=\frac32 .
$$
Thus at fixed physical distance $r=at$ in boxes whose physical side grows without bound, the leading ordered artifact is fixed in the original unmixed current basis. The source normalization and the applicability of the compact gauge residue to each translated row are those of the [fixed-distance proof](fixed_distance_ward_volume.md).

### Momentum bounds before taking either limit

For a nonzero spatial grid momentum $k$ in the principal cube write $d_i=2\sin(k_i/2)$, $h_i=\cos(k_i/2)$ for spatial axes $i$, and write $a_k$ for the spatial Wilson coefficient called $a$ in the [thermal kernel formulas](ward_mass_thermal_signs.md), to distinguish it from physical spacing. In those formulas $2a_k=|d|^2$. Moving the temporal Dirac matrix through the clover bivector gives $S_4=\gamma_4\chi-2T_4$. Thus the first trace of the undifferenced supercurrent is the second clover trace minus twice the undifferenced first $T_4$ trace. Their two mixed electric-magnetic terms cancel. The remaining supercurrent residue at nonzero momentum is $4(A-B)G U$, where $G,U$ are respectively the periodic gauge and antiperiodic temporal-vector kernels. The positive coefficient is
$$
 A-B=\frac34\sum_{\substack{i\ne j\\\mathrm{ordered\ spatial\ axes}}}
 h_i^2 d_j^2(a_k+d_j^2/2).
$$
Indeed the electric coefficient has summand $3(2+a_k)h_i^2d_j^2/4$ and the magnetic summand is $3 h_i^2h_j^2d_j^2/2$. The zero spatial mode is constant at the three stencil slices and drops out of both centered currents. The least nonzero axial momentum gives a strictly decreasing product $GU$ and $A-B>0$. Hence the centered supercurrent residue is strictly negative.

In the following difference bounds the times are $t-1,t+1$. For the periodic kernels $G,V$ the identities are
$$
 G(t-1)-G(t+1)=2V(t),\qquad
 V(t-1)-V(t+1)=2\sinh^2\omega_b\,G(t),
$$
where $\cosh\omega_b=1+a_k$. On the principal cube $c|k|\le\omega_b\le C|k|$, by the elementary sine bounds and the expression $2\operatorname{arsinh}\sqrt{a_k/2}$. Thus $1-e^{-N\omega_b}$ is bounded away from zero on the nonzero grid. The explicit images give $G(t\pm1)\le C e^{-c t|k|}/|k|$ and $V(t\pm1)\le C e^{-c t|k|}$ after reducing $c$ if needed. For the antiperiodic positive spectral measure of total mass one, $U(t\pm1)\le1$ and $0\le U(t-1)-U(t+1)\le C/t$. The latter follows by integrating the derivative bound $2\omega e^{-(t-1)\omega}\le C/t$ for its individual two-image kernels. The scalar antiperiodic kernel $H$ has $H(t-1)-H(t+1)=2U(t)$ and $|H(t\pm1)|\le C/|k|$. For this last inequality every spectral energy $\omega$ is at least $c|k|$: near zero the measure starts at or above $\operatorname{arsinh}|\sin k|$, with the sine taken componentwise. On the rest of the cube this gives a gap except near the nonzero corners where all sines vanish. There the pole is absent since $a_k\ge2$ at the corner, and the cut threshold $(a_k^2+1+|\sin k|^2)/(2a_k)$ exceeds one on a neighborhood. Compactness gives the stated bound.

For $GU$ the absolute centered difference is at most $C(1+(t|k|)^{-1})e^{-ct|k|}$ by splitting the difference between the two factors. For $VH$ the corresponding bound is $C e^{-ct|k|}$. Use $A-B\le C|k|^4$ and $A,L\le C|k|^2$, where $L$ is the mixed coefficient of $VH$ in the $T_4$ reading. The absolute summands of the supercurrent and time-current residues are bounded by
$$
 C e^{-ct|k|}(|k|^4+|k|^3/t),\qquad
 C e^{-ct|k|}(|k|^2+|k|/t),
$$
respectively, before $N^{-3}$. On the rescaled grid $x=tk$ the spacing $2\pi t/N$ is bounded by $\pi/2$. Counting grid sites in successive unit radial shells after multiplying by their cell volume gives at most $C(l+1)^3$ in shell $l$. Thus the full sums are bounded by $Ct^{-7}$ and $Ct^{-5}$. The [uniform positive $t^5\tau_1/g^2$ residue margin](fixed_distance_ward_residue_margin.md) now proves the asserted $C/t^2$ bound for the ratio.

### The expanding-volume coefficient

For any rescaled grid momenta with $tk\to x\ne0$, $t\to\infty$ and $N/t\to\infty$, the electric and mixed coefficients satisfy $t^2A,t^2L\to3|x|^2$. Directly from the ordered-axis sum above,
$$
 t^4(A-B)\longrightarrow \frac34\left(|x|^4+
                 \sum_{i\;\mathrm{spatial\ axes}} x_i^4\right).
$$
The boson energy has $t\omega_b\to |x|$. The fermion atom has energy $\operatorname{arsinh}|\sin k|$ with the same scaled limit and its weight tends to one. The remaining spectral mass is $O(t^{-2})$ locally uniformly for $x$ on compact annuli, from the explicit atom weight $1-a_k/\sqrt{1+|\sin k|^2}$. For that remainder $U$ is bounded by its mass, its centered difference is bounded by $C/t$ times that mass, and $H$ is bounded by $C/|k|$ times that mass. Hence it makes zero limiting contribution to the centered products on these annuli.

At the atom the backward thermal images vanish in the scaled formulas because $N/t\to\infty$. For either product $GU$ or $VH$, half its value at $t-1$ minus half its value at $t+1$ tends to $2e^{-2|x|}$. For example $G(t)/t\to e^{-|x|}/|x|$, $U(t)\to e^{-|x|}$, and the centered decrement of $G$ is $V(t)\to e^{-|x|}$; the centered decrement of $U$ multiplied by $t$ tends to $|x|e^{-|x|}$ by the two-image formula. The same computation uses the displayed differences of $V,H$. All comparisons are uniform on compact annuli. The grid mesh tends to zero. The shell bounds control the tails, and the bounded functions $C(|x|^4+|x|^3)$, $C(|x|^2+|x|)$ control the deleted ball about zero after the corresponding rescalings. Thus the normalized sums tend to the integrals
$$
 \begin{aligned}
 -\lim t^7\lim_{g\downarrow0}s_1/g^2
 &=6\int_{\mathbb R^3}\left(|x|^4+\sum_{i\;\mathrm{spatial\ axes}}x_i^4\right)
                e^{-2|x|}\frac{d^3x}{(2\pi)^3}=\frac{27}{\pi^2},\\
 \lim t^5\lim_{g\downarrow0}\tau_1/g^2
 &=48\int_{\mathbb R^3}|x|^2 e^{-2|x|}\frac{d^3x}{(2\pi)^3}
 =\frac{18}{\pi^2}.
 \end{aligned}
$$
Here each outer limit has $N/t\to\infty$. On the unit sphere the mean of one coordinate to the fourth power is $\int_{-1}^1 u^4 du/2=1/5$. The radial moments are $6!/2^7$ and $4!/2^5$. Division gives $3/2$. The full massless measure supplied the inner weak-coupling residues. Identification with the interacting, physically normalized supercurrent on the logarithmic trajectory requires control of its remainder on that trajectory.

Signed by OpenAI Codex.
