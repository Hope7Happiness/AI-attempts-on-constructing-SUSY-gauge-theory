# Divergence of the physical quadratic response relative to the vacuum on the Gaussian loop patch

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation on `fd88b0ee9bd0fd9a021c793f6ba4911b25dcc907`. Use the retuned neutral root of [the Gaussian local loop construction](gaussian_neutral_subphysical_pole.md), with $V=N^4$, $N=32b$ and $\beta=3\log N/\pi^2$. For a sufficiently small fixed $c>0$, integrate over the product of fundamental link chord balls of radius $c/N$ about this root. Write $d\mu_\beta$ for product Haar times the original plaquette weight, $p_0$ for the original massless vacuum and $Y$ for its [physical centered quadratic numerator](matched_physical_spectral_minors.md), including all fine frequencies in each terminal chiral amplitude. On this product patch, for sufficiently large $N$,
$$
  \frac{\int Y\,d\mu_\beta}{\int p_0\,d\mu_\beta}
   \ge c'\frac{\beta^{5/8}}{1+\log\beta}.                                    \tag{1}
$$
The same estimate holds on fixing the links of any predetermined spanning tree to their central values and integrating the other balls in that tree gauge. All fields in each patch have the previously proved Gaussian limits for fixed finite microscopic Wilson loop tuples and their polynomial moments in each fixed positive-volume physical rectangle.

### Transferring a trial vector through the Gaussian dressing

Let $G_s=2N\,\mathrm{chir}\,D$ at the constant tuned [smooth thermal seed](constant_holonomy_quartet_shift.md) and $G_d$ at the retuned dressed root. The Gaussian cell has side $L\le\beta^{1/16}$ and edge log bound $A\le C(1+\sqrt{\log L})$. Put $\epsilon_N=L^3 A/\sqrt\beta+N^{-1}$. The [uniform site corrector](gaussian_neutral_subphysical_pole.md) gives a multiplication operator $B_N$ with
$$
 \|B_N-1\|\le C\epsilon_N,\qquad
 \|(G_d B_N-B_NG_s)f\|\le C\epsilon_N(\|G_s f\|+\|f\|).                     \tag{2}
$$
Indeed the undressed smooth parameters used at the dressed root differ from those of the constant continuum crossing by at most $C(L^3A/\sqrt\beta+1/N)$ by the uniform inverse derivative of the Weyl entry. The tuned constant coefficient itself differs by at most $C/N^2$ from its continuum crossing. Smooth link changes due to these parameter shifts have chord at most $C\epsilon_N/N$; the Wilson contour therefore changes the smooth scaled operator by at most $C\epsilon_N$. Substituting this in the site's relative estimate gives (2). No derivative of the corrector in the noise is required.

Use the same left noise $\exp X_e$ at both centers, with $\|X_e\|\le Cc/N$ and zero at frozen links. Denote the changes in $G_s,G_d$ by $E_s,E_d$. Let $\Delta$ be the maximum fundamental chord between the two central fields. Then $\Delta\le C(A/\sqrt\beta+\epsilon_N/N)$ and
$$
 \|E_s\|+\|E_d\|\le Cc,\qquad \|E_d-E_s\|\le Cc\Delta .                       \tag{3}
$$
Along the two paths with multipliers $\exp(tX_e)$, the Wilson matrices differ by $C\Delta$ and their first $t$ derivatives by $C(c/N)\Delta$ from the forward and reverse stencils. Their resolvents differ by $C\Delta$ on a fixed common sign contour, and each Wilson derivative has norm at most $Cc/N$. Subtract the two differentiated contour integrands, integrate in $t$, and multiply by $N$ to get (3). In particular $\|E_dB_N-B_NE_s\|\le C\epsilon_N$.

Temporarily sample the unfrozen noise from the normalized **product Haar** law without any tilt. Let $v$ be one normalized plane-wave zero vector of $G_s$, $P_R$ the projection of $|G_s|$ onto $[0,R]$ and $Q_R=1-P_R$. For $R$ above a fixed constant, use
$$
 w=v-[Q_R(G_s+E_s)Q_R]^{-1}Q_R E_s v,
$$
where the inverse on $Q_R$ has norm at most $2/R$ by (3) and the central spectral cut. Consequently $1\le\|w\|\le C$, $\|G_s w\|\le C$, and
$$
 \|(G_s+E_s)w\|\le \|P_R E_s v\|+C/R .                                     \tag{4}
$$
Indeed the $Q_R$-part vanishes, and $P_RG_s Q_R=0$; subtracting $E_sw$ from the bounded residual also proves the graph norm bound. Applying (2)–(3) to $w$ and using $\|B_Nw\|\ge1/2$ bounds $z=2N\sigma_{\min}(D)$ at the actual dressed noisy field by $C(\epsilon_N+\|P_RE_s v\|+1/R)$.

As in the [constant-seed Fourier calculation](centered_neutral_patch_concentration.md), linearizing $E_s$ in the logs leaves operator norm error at most $C/N$. Each matrix element of its linear part between $v$ and any single normalized plane-wave eigenvector of $G_s$ is a sum of independent mean-zero complex terms of absolute value at most $C/V$ per link. Inversion symmetry of each Haar ball gives centering. The two resolved plane waves on the Wilson contour have endpoint values bounded by $C/\sqrt V$, giving this per-link estimate for every frequency. There are at most $C(1+R)^4$ eigenvectors in a Fourier eigenbasis of $P_R$. With $0<s\le s_0<1$ choose $R=1/s$, shrinking $s_0$ to ensure (4). To bound the norm of the projected linear term by $s$, it suffices that its individual coefficients are at most $c_1s/(1+R)^2$. Hoeffding's inequality on real and imaginary components and the union bound give
$$
 \mathbb P_{\rm Haar}\{z>C(\epsilon_N+s)\}
 \le C s^{-4}\exp(-c_2 V s^6).                                               \tag{5}
$$
All constants are uniform on the original cell sequence and under any choice of frozen links.

### Restoring the original physical densities

Let $p_h$ be the product of the square roots of the fine singular values above the four low complex slots. The oscillation of its logarithm over the patch is at most $CV/N$. To see this, order the singular values. Between any two fields their individual changes are at most $C/N$ by (3) at the common dressed center. For either field the hard gap is at least $g/N$ for fixed $g>0$, and the number of singular values below $t$ is at most $C(1+Nt)^4$ by the [dressed count](gaussian_neutral_subphysical_pole.md). On dyadic shells starting at $g/N$ these estimates give $\sum_{i>4\;\mathrm{hard\ slots}}\sigma_i^{-1}\le CV$. Now use $|\log u-\log v|\le |u-v|(u^{-1}+v^{-1})$ on each hard slot. All plaquettes stay in a fixed positive smooth collar about identity. Changing between any two fields on the patch changes each plaquette by at most $C/N$ and its log weight by at most $C(1+\beta)/N$ using the bounded collar derivative and the Wilson factor. Thus the normalized gauge-times-hard law has density at most $\exp(CV(1+\beta)/N)$ relative to the product Haar probability. This argument uses only oscillations of the weights on this patch.

In (5) take $s=M[(1+\beta)/N]^{1/6}$ for a sufficiently large fixed $M$. After restoring the weights, the exceptional probability is at most $\exp[-c_3 V(1+\beta)/N]$ eventually. Since $z\le C$ everywhere by (3) at the exact dressed root, for the normalized hard expectation $\mathbb E_h$ this yields
$$
 \mathbb E_h z^2\le C\left[\epsilon_N^2+
                   \left(\frac{1+\beta}{N}\right)^{1/3}\right]
 \le C'\frac{1+\log\beta}{\beta^{5/8}}.                                    \tag{6}
$$
The common low quartet contributes exactly $z^2/(4N^2)$ to $p_0/p_h$. By choosing $c$ small, the [true one-quartet response](gaussian_neutral_subphysical_pole.md), equation (1), yields $Y\ge c' p_h/N^2$ on the invertible part of the patch. Its Weyl radial variable there equals $z/\sqrt{1-z^2/(4N^2)}$. The four smooth parameters have full rank at the dressed root, so the invertible locus has positive measure and full Haar measure in the balls: the overlap determinant is real analytic on their connected product and is nonzero somewhere in it. For a frozen spanning tree, first make an arbitrarily small smooth displacement off the root, then gauge-transform its tree links back to the central values by propagating frames from one fixed root site. At each fixed cutoff these frames depend continuously on the displacement and tend to identity. All non-tree links stay inside their open balls for sufficiently small nonzero displacement. Gauge covariance preserves invertibility, so the same analytic argument applies on that tree patch. Dividing the two integrated estimates and using (6) proves (1). The lower bound concerns the two integrals on the specified patch; the previous Gaussian shell upper bound on the enclosing gauge-orbit tube still applies in unrestricted vacuum units.

Signed by OpenAI Codex, source_review.
