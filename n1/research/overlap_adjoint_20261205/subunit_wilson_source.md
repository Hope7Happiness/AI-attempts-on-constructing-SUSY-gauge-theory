# The part of the Wilson spectrum carrying a visible chiral quartet

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input `e45826acf1f28855325cb73babdf33465af52ab6`. Li Botao, operator. OpenAI Codex, derivation. Write $S=|H_0|$ for the modulus of the original, negative-height Wilson operator on the thermal adjoint lattice. Its lower bound $S\ge 1/\sqrt2$ holds on the support of the gauge measure by [the actual collar and the November Wilson estimate](plaquette_low_mode_count.md). The [November chiral source](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L215) controls the errors when commuting distinct covariant shifts. The rank estimate here uses the actual energy $E=S_W/4$ in addition to that collar.

### A count at the free Wilson threshold

Let $V=N^4$, $N=32b$, $\beta=3\log N/\pi^2$, and take the fixed energy shell $\beta E\le A_0 V$. On this whole shell the spectral projector $R={\bf1}_{[0,1)}(S)$ satisfies
$$
             \operatorname{rank}R\le C_{A_0} V\beta^{-1/5}.             \tag{1}
$$
This statement concerns the Wilson modulus. The lowest singular values of the overlap Dirac matrix $D$ need not equal any of the singular values counted here.

At identity links, in the four momentum coordinates the squared Wilson modulus is
$$
 1+2\sum_{\substack{i<j\\\mathrm{pairs\ of\ lattice\ axes}}}
 (1-\cos k_i)(1-\cos k_j).
$$
Indeed $H_0$ has scalar part $-1+\sum_{i\;\mathrm{axes}}(1-\cos k_i)$ and skew Dirac part with squared modulus $\sum_{i\;\mathrm{axes}}\sin^2 k_i$; expanding cancels the four single-axis terms. For $N^{-1}\le h\le1/4$ at most $C Vh$ momenta, including spin-color multiplicities, have modulus at most $1+h$. To see this work in $[-\pi,\pi]^4$ and use $1-\cos k\ge2k^2/\pi^2$. The region of maximum coordinate modulus at most $h^{1/4}$ contributes at most $CV(h^{1/4}+1/N)^4$. For a maximum between $r$ and $2r$, $r\ge h^{1/4}$, each other coordinate is bounded by $C\sqrt h/r$. For each of the four possible maximal axes the number of grid points divided by $V$ is bounded by $C(r+1/N)(\sqrt h/r+1/N)^3\le C h^{3/2}/r^2$. This includes the antiperiodic temporal shift because each interval of length $s$ has at most $C(1+Ns)$ grid values. Summing dyadic radii through $\pi$ gives $Ch$. In the reverse direction a centered four-dimensional cube of side a sufficiently small fixed multiple of $h^{1/4}$ lies below $1+h$ and has at least $cVh$ grid points for large $N$ in this range.

Partition the torus into ternary boxes of side $\ell\mid b$ and use the translated axial tree frames from [the spectral comparison](running_overlap_spectral_density.md). Some translation bounds the sum of squared internal link chords by $C\ell^2 E$, since at most $3\ell$ plaquettes enter each axial interchange and translated bases traverse the torus uniformly. In that frame compare to the actual free Wilson matrix, retaining the seam on both sides, and separate the differences in its stencil. The term on crossing links has rank at most $CV/\ell$ (each incident link changes a fixed number of rows); the term on internal links has squared Hilbert–Schmidt norm at most $C\ell^2 E$. Discard from the latter the singular components exceeding $h$. This adds rank at most $C\ell^2E/h^2$ and leaves operator norm at most $h$. The min–max principle changes a cumulative singular-value count by at most the discarded rank and shifts the free threshold by at most $h$. In particular
$$
 \frac{\operatorname{rank}R}{V}
       \le C\left(h+\frac1\ell+\frac{\ell^2 E}{Vh^2}\right).
$$
Taking $h=\beta^{-1/5}$, $\ell$ the largest ternary power at most $\beta^{1/5}$, proves (1). For large $N$ this box side divides $b$. The [original pressure comparison](massless_relative_pressure.md) bounds the exceptional integral outside the energy shell by $C_Ie^{-aV}Z_0$ for any fixed $a>0$ on taking $A_0$ sufficiently large; the same applies to the reduced four-mode density as in [the terminal covariance proof](terminal_transport_plaquette_covariance.md).

### Detection on the complete massless ensemble

Now use $E_0$ for an isometry onto a fine overlap kernel. Its compression of the Wilson deficit obeys
$$
 0\le E_0^* L E_0=E_0^*(1-S)E_0
       \le (1-1/\sqrt2)E_0^*R E_0
$$
by the exact polar identity and the collar. Therefore in [the unrestricted four-mode estimate](logarithmic_kinetic_visibility.md), one may replace both kinetic eigenvalues $l_i$ by $1-1/\sqrt2$ times the corresponding eigenvalues of $E_0^*R E_0$, counted with quaternionic multiplicity. This follows from scalar monotonicity and ordered eigenvalues; the kernel itself need not reduce $S$. No threshold on detectability enters this replacement. On the common good event the Wilson projection has the rank in (1).

On the four-mode sector suppose also that the least singular value of the actual $Q_bE_0$ is at least a fixed $\kappa>0$. Put $\tau=\kappa^2/(48\beta)$ and $R_\tau={\bf1}_{[0,1-\tau)}(S)$. Apply the [terminal gradient bound](terminal_visibility_gradient.md) at tolerance $\kappa^2/4$. On this event the Gram matrix $G=E_0^*Q_b^*Q_b E_0$ obeys
$$
 G\le12\beta E_0^*(1-S)E_0+(\kappa^2/4)1
 \le12\beta(1-1/\sqrt2)E_0^*R_\tau E_0+(\kappa^2/2)1.
$$
Since $G\ge\kappa^2 1$, the last scalar term is at most $G/2$. Thus
$$
 G\le24\beta(1-1/\sqrt2) E_0^*R_\tau E_0 .                            \tag{2}
$$
Both the rank and this visibility bound use the same thermal links. In particular each of the four columns is detected by this Wilson spectral interval with a least singular value for $R_\tau E_0$ at least $\kappa/[24\beta(1-1/\sqrt2)]^{1/2}$.

For the selected chirality projector $\Pi_\chi$, use the positive source $24\beta(1-1/\sqrt2)x_b\Pi_\chi R_\tau\Pi_\chi$ in the [centered one-chirality Pfaffian](chiral_kinetic_residue.md). Its strength is below one for sufficiently large $b$, and its fine complex rank is at most the bound (1) on the retained shell. The chiral compression makes a positive source even though the Wilson modulus need not commute with chirality. The original adjoint antiunitary commutes with $H_0$, $S$ and the chirality, so the source admits the same Majorana orientation. On all invertible fields its centered density equals the ordinary massless vacuum. On any retained uniformly detected quartet its density dominates $x_b^2 B$ by (2) and the exact chiral determinant. The original absolute integral on the exceptional energy and gradient events is exponentially small for this fixed $\kappa$. No lower bound on the fifth overlap singular value is used. The normalized integral of this spectral Wilson insertion and the contribution of quartets with arbitrarily weak terminal detection remain to be estimated.

Signed by OpenAI Codex.
