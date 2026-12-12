# The weak-crossing tail and removal of a positive mass for every terminal degree

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C08/C14/D01. Li Botao, operator. Input main __10bebce298e8d4219bc5663cfe6f1527d05df9b0__. Use the physical inertia counts $S_t(0)$ and Hermitian compression $B(0)$ of [the ordinary source calculation](physical_source_inertia.md). On $N=32\cdot3^n$, $V=N^4$, $\beta=3\log N/\pi^2$, put $\eta=\beta^{-1/30}$. Write $p_\eta$ here for the product of $\max(\sigma,\eta)^{1/2}$ over all massless fine singular values $\sigma$ with multiplicity. This capped product is the one in the [paired visibility proof](terminal_paired_visibility.md), not a mass deformation. Its integrated upper estimate with the [unrestricted vacuum pressure](massless_relative_pressure.md) is
$$
 \int p_\eta\,d\mu_\beta/Z_0\le e^{C V\beta^{-1/40}}.                 \tag{1}
$$
Indeed the upper Wilson shell has $p_\eta\le p(1)e^{C V\beta^{-2/15}}$ by the capped logarithm bound, where $p(1)$ is the vacuum at identity links. Its complement has pure gauge integral at most $e^{-V}p(1)Z_1$ for the fixed sufficiently large shell constant; $Z_1$ is the pure gauge integral. The vacuum satisfies $Z_0\ge p(1)Z_1 e^{-C V\beta^{-1/40}}$.

### An estimate at the physical spectral point

Let $\sigma_{\min}$ be the smallest fine singular value on an invertible field. If $\sigma_{\min}<\eta$, at least four slots attain it by the [nonreal quartet multiplicities](spectral_mass.md); all singular values in $(0,1)$ come from such quartets. Hence $p_0/\sigma_{\min}^2\le p_\eta/\eta^2$. For $\sigma_{\min}\ge\eta$ this follows directly from $p_0\le p_\eta$. As $\|B(0)\|\le1/(b\sigma_{\min})$, the original vacuum integral obeys
$$
 \left\langle \operatorname{Tr}|B(0)|^2\right\rangle_{\rm vac}
 \le\frac{r}{b^2\eta^2}\,e^{C V\beta^{-1/40}}.
$$
Here $r$ is the terminal rank at the chosen width. For $0<q<2$ and $T>0$, equation (1) of the [inertia calculation](physical_source_inertia.md) and the squared moment give
$$
 q\int_0^T\frac{\langle S_t(0)\rangle_{\rm vac}}{t^{q+1}}\,dt
 \le \frac{q r}{2-q}\frac{T^{2-q}}{b^2\eta^2}\,e^{C V\beta^{-1/40}}.  \tag{2}
$$
This uses the actual physical point, where the fine vacuum-null fields have zero two-row contribution. At fixed $q<2$ take $T=\exp(-V\beta^{-1/80})$. Then (2) decreases at least as fast as $\exp[-(2-q)V\beta^{-1/80}/2]$ for large $N$ even with $r\le12V$. This removes that part of the weak-perturbation integral in original vacuum units. The intermediate interval $T<t<1$ in the first absolute moment still requires an estimate uniform in $N$.

### A positive-mass sequence for all the original physical source words

The same pressure estimate permits changing the *sea and the source together*. Write $D_m=m+(1-m)D$ for the actual fine mass deformation. For a word of $k$ ordered terminal test rows of norm at most one, let $F_m(U)$ be its undivided coefficient with the usual $Q_b/\sqrt b$ and the full blocking contact $c_b=(1-b^{-1})/2$. Rows may depend measurably on the links and are held fixed as the mass changes. For a spectator $f$ of supremum norm at most one, define its reading by integrating $fF_m$ against $d\mu_\beta$ and dividing by the actual vacuum integral $Z_m$. For all widths of the original blocking sequence with $b\eta\ge12$, every degree, and every real $0\le m\le\exp(-V\beta^{-1/80})$, at all sufficiently large cutoffs,
$$
 \left|\frac1{Z_m}\int f F_m\,d\mu_\beta
       -\frac1{Z_0}\int f F_0\,d\mu_\beta\right|
 \le \exp[-V\beta^{-1/80}/2] .                                       \tag{3}
$$
The constant and the cutoff threshold in (3) are independent of the degree and width. This is a bound per unit-row word, also valid with varying terminal rank. No sum of absolute values over a growing basis of words is taken.

At one field continue the undivided polynomial $F_m$ to complex $m$. On $|m|\le1/N$, $\|D_m-D\|\le1/N$, since $1-D$ is a contraction. Singular-value min–max therefore bounds each ordered singular value of $CD_m$ by $\max(\sigma,\eta)(1+1/(N\eta))$ in its slot. A coefficient testing $2j$ fine rows of norm at most one has absolute value at most the product of the largest $12V-2j$ singular values of $CD_m$ to power $1/2$. To check this, factor the exterior volume of the test rows (at most one by Hadamard), then complete their row frame to a unitary basis. Integration selects the Pfaffian of the skew compression on the complementary coordinates. Its absolute square is the absolute determinant there, bounded by the stated singular-value product before taking its square root. Dependent rows give zero. Removing the smallest $2j$ slots from the capped product costs at most $\eta^{-j}$. The dilation on these rows gives a further $b^{-j}$.

For each of the remaining $k-2j$ rows the noise pairing costs together at most $c_b^{(k-2j)/2}$ by the same volume argument and unitarity of $C$. The binomial expansion over subsets bounds the absolute value of the complete word on the complex circle by
$$
 p_\eta \exp[6V/(N\eta)]\,
      \big(\sqrt{c_b}+(b\eta)^{-1/2}\big)^k
 \le p_\eta \exp[6V/(N\eta)] .                                      \tag{4}
$$
The last step uses $1/\sqrt2+1/\sqrt{12}<1$. Odd words vanish. No combinatorial constant depending on $k$ is lost. Equation (4) holds on each kernel stratum, with no inverse or massless denominator at fixed links.

Use Cauchy's coefficient estimate on that circle and sum the geometric tail beginning at the first power of $m$. For $N|m|\le1/2$, equations (1) and (4) yield
$$
 \frac1{Z_0}\int |F_m-F_0|\,d\mu_\beta
 \le 2N |m| e^{C'V\beta^{-1/40}},\qquad
 \frac1{Z_0}\int |F_0|\,d\mu_\beta\le e^{C'V\beta^{-1/40}} .         \tag{5}
$$
Here $1/(N\eta)\le\beta^{-1/40}$ eventually. Apply the first estimate also to degree zero. For real $0\le m\le1$ the positive product formula gives $Z_m\ge Z_0>0$. Expanding the difference of the two normalized readings in (3) therefore costs at most $4N m e^{2C' V\beta^{-1/40}}$ for large $N$. Substitution gives (3). The same calculation bounds the total variation of each coefficient measure against bounded spectators. In particular, a positive mass on this sequence may be removed at the stated absolute cost even for an exact-kernel-saturated word. A cutoff-independent upper bound on the resulting ordinary massless words, including the top degree, is a separate estimate.

Signed by OpenAI Codex.
