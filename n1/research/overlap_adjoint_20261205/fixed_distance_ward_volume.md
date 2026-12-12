# A volume-independent bare coupling for the fixed-distance massless Ward fit

Issue #305, adjoint overlap B09. Li Botao, operator. OpenAI Codex, derivation. Research input `0acc69808af8b13c9debd8e7877c358b0773c0d3`. Use the original single adjoint Majorana field with periodic spatial boundary, the antiperiodic temporal spin seam, periodic gauge links and zero center background. The thermal vacuum partition is positive. The whole-space prescription below takes the common subsequence of expanding thermal boxes. A periodic-spin parity trace would define a different insertion and never divides these readings. The operator is the November half-normalized overlap. The November massive-QCD ratio lemma requires a nonzero denominator for the physical readout. Here the actual numerator and denominator are the two-spin supercurrent fit of the massless Majorana measure. [Overlap definition, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) · [QCD ratio lemma, lines 61–66](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/MassiveCompletion/PCACReadout.lean#L61-L66) · [Original mass prescription](ward_mass_response.md).

### The two signed thermal residues at every interior separation

At fine spacing $a_n=(32\cdot3^n)^{-1}$, $n\ge1$, take physical side $3^j$ for any integer $j\ge0$. The common lattice period in sites is $N=3^j/a_n$. Fix an integer sink time $3\le t<N/2$. Keep the original clover probe at zero, the spatial slice sum, and the two centered current slices at $t-1,t+1$. At fixed $N$ the absolute product of two specified clover components is bounded by $C_N S_W$, where $S_W$ is the Wilson action. The central-chart estimate for the compact integral therefore applies to each of these finitely many rows and translates. The weighted overlap cofactor is continuous there. Its central value is the thermal vacuum Pfaffian times the ordered free contraction, and noncentral terms have zero logarithmic residue. This justification is at fixed period and needs no estimate uniform in $N$. [Compact two-clover residue](ward_mass_compact_residue.md).

Use $g$ for the bare coupling, $\beta=4/g^2$. In the notation of the [thermal sign calculation](ward_mass_thermal_signs.md), $G,V$ are the periodic clover kernels, $U,H$ the antiperiodic overlap kernels and $A,B,L$ their nonnegative spatial coefficients. At nonzero spatial momentum the contributions to $c_2/g^2$ and to the undifferenced first time-current trace divided by $g^2$, in the fixed-period limit $g\downarrow0$ before the common spatial factor $N^{-3}$, are
$$
 -4[(A+B)G(s)U(s)+2L V(s)H(s)],\qquad
 -4[A G(s)U(s)+L V(s)H(s)] .
$$
The four kernels decrease strictly on $0<s<N/2$. At $s=N/2$ their finite formulas give $G,U>0$ and $V=H=0$. Thus $GU$ and $VH$ decrease strictly between any two interior stencil points up to and including that endpoint. For $k=(2\pi/N,0,0)$ the source formulas give $A>0$ and $L>0$. The zero spatial mode contributes $-36/N$ to the first expression and the same $-24/N$ on each current slice. Taking the original centered difference and summing the spatial grid gives
$$
 \lim_{g\downarrow0} c_2(0)/g^2<0,\qquad
 \lim_{g\downarrow0} \tau_1(0)/g^2>0 .
$$
The contact in the clover kernel at separation one is why the argument uses $t-1\ge2$.

### One coupling at each spacing for every finite volume

Remove the common field-independent exponential and retain the Wilson factor $e^{-\beta S_W/4}$. The two undivided readings are entire in $\beta$ by compact integration of their bounded weighted cofactors. The preceding residues and positive vacuum imply that neither entire function vanishes identically. In the fixed length unit prescribe
$$
 \bar\beta_n=\frac{3}{\pi^2}\log(1/a_n),\qquad
 d_n=\exp[-(32\cdot 3^{2n})^8],\qquad
 \beta_n=\bar\beta_n+\xi d_n .
$$
For each $(n,j,t)$ the product of the undivided readings has isolated zeros as a function of $0<\xi<1$ because $d_n>0$. The union of those zero sets is countable. Choose any $\xi$ in its complement. On an invertible field the chirality-odd part of $D^{-1}$ leaves $c_1=s_2=\tau_2=0$ at separated sites. On a massless singular field every two-row cofactor vanishes by the original quaternionic and index divisibility theorem. The two-spin numerator $P$ and determinant $\delta$ of the original fit consequently give, at each of the three indices above,
$$
 P(0)=0,\qquad \delta(0)=-c_2(0)\tau_1(0)\ne0,\qquad
 a_n^{-1}\mathfrak m(0)=a_n^{-1}P(0)/\delta(0)=0 .
$$
This includes $t=N/3$ and $t=(3a_n)^{-1}$, whose physical separations are $3^{j-1}$ and $1/3$, respectively. Every fixed positive separation sampled on a fine time grid is included eventually on the expanding diagonal. The coupling depends only on the spacing. Its prescribed leading logarithm is the one-loop coefficient in the original normalization. [Mass numerator and singular fields](ward_mass_response.md) · [Leading coupling subtraction](ward_root_near_physical_coupling.md).

### Stability of the published four-space distributions

For any unnormalized insertion at fixed coefficients, variation of its normalized integral from $\bar\beta_n$ to $\beta_n$ multiplies the integrand at $\bar\beta_n$ by the change of normalized Wilson weight. Its difference from one has modulus at most $e^{d_n N^4/4800}-1$, since $0\le S_W/4\le N^4/4800$ and the vacuum is nonnegative. For a source pairing with supremum dual norm $M_N$ on the full microscopic exterior algebra the resulting absolute error is at most
$$
 (e^{d_n N^4/4800}-1)\,C_N M_N .
$$
Here $C_N$ is the original normalized full-density bound, including singular configurations. In its formula the radius $\delta$ of the link ball (distinct from the fit determinant) satisfies $\delta=\min(1/3840,\sin(\pi/N)/64)\ge 1/(3840N)$. Since $\bar\beta_n\le3\log N/\pi^2$, the expanded exponent gives
$$
 \log C_N\le N^4\big[21\log2+10\log24+18\log960+4
                 +12\log3840+13\log N\big].
$$
[Normalized reweighting identity](ward_root_near_physical_coupling.md) · [Full-density exponent, §5](raw_full_density.md) · [Wilson-action bound](ward_mass_equal_action.md).

For $j\le n$ the fine side obeys $N\le 32\cdot3^{2n}$. For all sufficiently large $n$, the last upper bound and $\log(2N^4)$ together are at most $(32\cdot3^{2n})^8/4$, uniformly in this window. Using $e^x-1\le2x$ for $0\le x\le1$, the absolute error is at most $\exp[-(32\cdot3^{2n})^8/2]$ whenever $M_N\le\exp[(32\cdot3^{2n})^8/4]$. A fixed degree and finitely many compactly smeared tests as in the four-space theorem cost at most a fixed power of $N$ in microscopic dual norm: each sampled coordinate has bounded coefficient times a fixed power of $a_n$, at most $12N^4$ choices per row, and the entries of $D$, $C^{-1}$ and parallel transports are bounded. Finite Wick subtractions are sums of bounded entries and site sums of the same kind. Supremum-bounded gauge words, center insertions transferred by the exact change of links, and the reflected smearings of total weight at most one obey the same bound. For normalized bounded gauge tests alone the error is already at most their supremum times $e^{d_n N^4/4800}-1$.

In particular on $j=n$ every published subsequential four-space limit of those tests is identical at the two couplings on the same subsequence. This includes the nonzero mixed equation contact, compact center-surface identity and the stated positive spatial Wilson Gram matrices. The collar, overlap kernel and exact finite axial change of variables are the same at both couplings. The nonvanishing of the two Ward readings holds also for $j>n$ at each finite volume. Uniform absolute conditioning of the Ward determinant, a renormalized interacting coupling at fixed physical scale and control of unrestricted ordinary sources remain open. [Four-space tests](four_space_balanced_equations.md) · [Compact center surfaces](four_space_center_surfaces.md) · [Reflected spatial words](four_space_reflected_spatial_words.md) · [Quantum axial identity, §7](measure_and_chiral.md).

Signed by OpenAI Codex.
