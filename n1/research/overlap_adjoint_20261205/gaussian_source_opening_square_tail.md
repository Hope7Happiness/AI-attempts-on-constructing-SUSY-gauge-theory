# A squared-gap exceptional exponent under the physical Gaussian-patch sources

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Use the [squared chord cost](gaussian_source_opening_cost.md) $\mathcal C_g$, true sources $F=Y,T_b$, Gaussian dressing error $\epsilon_N$, and centered tree-product saturation $S_c$ of that proof. For some fixed $k,K,g_*>0$, all sufficiently large $N$, and
$$
 K[\epsilon_N+(1+\beta)/N]\le g\le g_*,
 \qquad
 \frac{\int_{S_c\cap\{\mathcal C_g<k g^2V/N^2\}} F\,d\mu_\beta}
      {\int_{S_c} F\,d\mu_\beta}
 \le K e^{-k Vg^2}.                                                    \tag{1}
$$
Here $V=N^4$. The matching upper cost remains valid pointwise by the four smooth parameters in the cited calculation.

### A local bound on the actual Gaussian hard inverse

Let $G_s$ be the scaled Hermitian half-overlap at the tuned constant crossing. Write $G$ for the scaled Hermitian half-overlap at any noisy dressed field on the raw patch enlarged as in [the root mesh](neutral_concentration_tree_gauge_events.md). The Gaussian site corrector $B_N$ and the [relative estimate](gaussian_patch_conditional_susceptibility.md), equations (2)–(3), imply for every fine vector $f$
$$
 \|G_s f\|^2+\|f\|^2\le C(\|G B_N f\|^2+\|B_N f\|^2).
$$
Indeed the graph error for the dressed central operator relative to $G_s$ is $C\epsilon_N(\|G_s f\|+\|f\|)$, with $\|B_N^{-1}\|\le2$. The scaled noise on the dressed field has norm at most $Cc$. Move $C\epsilon_N\|G_sf\|$ to the left. Positive inversion of the resulting quadratic forms gives
$$
 (1+G^2)^{-1}\le C B_N(1+G_s^2)^{-1}B_N^* .                           \tag{2}
$$
For the projection $P_x$ onto the twelve fine spin-color coordinates at site $x$, translation invariance up to the thermal seam makes the site trace of $(1+G_s^2)^{-1}$ equal to its total trace divided by $V$. The scaled [smooth count](centered_neutral_patch_concentration.md), including the four exact zeros, gives total trace at most $CN^2$. The constant-mode contribution to that bound is four. Since $B_N$ is site multiplication of bounded norm, (2) gives
$$
 \|(1+G^2)^{-1/2}P_x\|\le C/N.
$$
Let $D_h^{-1}$ be the inverse of $D$ on the hard subspace, extended by zero elsewhere. On those slots $\sigma\ge g'/N$ for a fixed $g'>0$. There $1/\sigma^2\le (4+1/(g')^2)N^2/(1+4N^2\sigma^2)$. By normality and $G^2=4N^2D^*D$ this proves $\|D_h^{-1}P_x\|\le C$ for every site at every such field.

For a unit tangent at a single link, differentiation of the hard product gives
$$
 \partial_e\log p_h=\tfrac12\operatorname{Re}\operatorname{Tr}(D_h^{-1}\partial_eD).
$$
For example, write its logarithm as one quarter of the trace of $\log(D^*D)$ on the isolated hard spectrum and differentiate the spectral trace. This also holds when the low block vanishes. On the fixed Wilson contour each marked derivative of $D$ inserts a Wilson derivative of bounded trace norm supported on the two endpoints between the resolvents, with a left chirality factor. Its right trace multiplier is the compression of $R D_h^{-1}\,\mathrm{chir}\,R$ to those endpoints, where $R$ is the Wilson resolvent. Each column of $\mathrm{chir}\,R$ at an endpoint has sitewise exponential decay, uniformly by the Wilson gap and nearest-neighbor stencil. Summing $\|D_h^{-1}P_x\|$ against that decay and using $\|R\|\le C$ bounds the compression by $C$. Consequently $|\partial_e\log p_h|\le C$. The oscillation of $\log p_h$ on one link ball is at most $C/N$ by a path through its center.

### Smooth quartet under the dressed gauge law

Apply the same independent-coordinate left noise variables to the smooth and dressed centers, with arbitrary predetermined frozen coordinates at zero. Let $z_s=2N\sigma_{\min}(D_s^{\rm noise})$ on the auxiliary smooth field. Both the normalized product Haar law on these noise balls and its tilt by the *dressed* original gauge density will be used. Under product Haar,
$$
 \mathbb E_{\rm Haar}z_s\le C/N.
$$
To check the mask dependence, apply (5) of the [centered smooth calculation](centered_neutral_patch_concentration.md) to one central null plane wave $v$. There $E_s=L(X)+O(N^{-1})$ in operator norm with $L$ real linear in the noise. Every Fourier matrix element of $L(X)v$ has mean zero by inversion symmetry and variance bounded by $C/V$, since one independent link contributes at most $C/V$ and there are at most $4V$ links. Frozen links contribute zero exactly. The four low central components have expected squared norm at most $C/V$. For the reduced scaled inverse applied on the central complement, multiply each variance by its inverse squared eigenvalue; their weights sum to at most $CN^2$. Thus the expected norm of that vector is at most $C/N$. Substituting into the corrected-vector estimate gives the Haar mean asserted above.

Under the normalized dressed gauge law on this product write $\mathbb E_g$ for expectation. Changing a single link within its ball changes a bounded number of plaquettes by $C/N$. The log weight derivative on the fixed positive neighborhood is at most $C(1+\beta)$ per face. Each single-link conditional density relative to Haar on its ball is therefore between $\exp[\pm C(1+\beta)/N]$. Its logarithm variable has conditional mean bounded by $(Cc/N)(e^{C(1+\beta)/N}-1)$ using Haar centering. Thus
$$
 \|\mathbb E_g L(X)\|\le CN\max_e\|\mathbb E_g X_e\|\le C(1+\beta)/N .
$$
Only links sharing a plaquette can influence one another's conditional laws. The total variation per neighbor is at most $C(1+\beta)/N$, even using only these conditional density bounds. The symmetric majorant has row and column sums below $1/2$ eventually, also with any prefix or mask fixed. The [conditional coupling](physical_patch_charged_source.md) bounds the Doob conditional range of a function with one-coordinate oscillations at most $d$ by $2d$. The variance bound $C/V$ for centered Fourier matrix elements therefore holds under $\mathbb E_g$ as well. Repeating the trace calculation with their actual means subtracted, and including the preceding bias, gives $\mathbb E_g z_s\le C(1+\beta)/N$.

The single-coordinate oscillation of $z_s$ itself is at most $C/V$. On a path changing only that link, the four-dimensional smooth noisy spectral plane is separated by a fixed gap in scaled units. The [maximum-norm frame estimate](quartet_response_entire_orbit_tube.md), (3)–(4), gives pointwise norm at most $C/\sqrt V$ for every unit vector in that plane. The same holds after applying a Wilson resolvent or its adjoint and spin chirality, by their exponential kernels. Compress the derivative of $2N\,\mathrm{chir}\,D_s^{\rm noise}$ to the plane. For link velocity of norm one the two marked resolvent legs and bounded endpoint stencil give norm at most $CN/V$. Along each differentiable path segment transport the frame by the derivative of its spectral projection so that its frame derivative is perpendicular to the current plane. Since this plane reduces the Hermitian operator, its compressed matrix derivative consists only of the just-bounded compression. Its least singular value is $z_s$ and changes by at most the integrated operator norm, including at exact zero. The path through the ball center has total length at most $C/N$. This proves the oscillation estimate. Iterating the conditional Hoeffding bound over at most $4V$ links yields
$$
 \mathbb P_g(z_s>\mathbb E_g z_s+t)\le e^{-k Vt^2},\qquad t>0.            \tag{3}
$$

### Hard density and unrestricted choices of endpoint

For $\log p_h$ the same Doob estimate uses $d=C/N$ proved above. Evaluating its centered exponential moment at two, and using Jensen at one, gives
$$
 \frac{\mathbb E_g p_h^2}{(\mathbb E_g p_h)^2}\le e^{CV/N^2}.
$$
Cauchy–Schwarz and (3) show that the hard conditional probability of $z_s>\mathbb E_g z_s+t$ is at most $\exp(CV/N^2-kVt^2)$. In the [four-dimensional trial-plane inequality](gaussian_source_opening_cost.md), (3), take $t$ a sufficiently small fixed multiple of $g$. The lower threshold in (1) absorbs $\epsilon_N$, the gauge bias, and the hard exponential cost. For a sufficiently small $k$ this excludes all endpoints at squared link cost less than $kg^2V/N^2$ outside a hard exceptional set of relative mass $C e^{-k' Vg^2}$ in the enlarged chart.

The cost event is gauge invariant. The $C N^{15}$ root charts cover $S_c$, and the hard mass of each enlarged chart is at most twice that of the centered chart. Here $Vg^2\ge K^2 N^2(1+\beta)^2$, so the mesh polynomial is absorbed in a reduced exponential rate. On the full-measure invertible part of $S_c$ the original $Y,T_b$ are bounded above and below by fixed multiples of $p_h/N^2$. These comparisons yield (1) under each of the two actual source laws conditioned on $S_c$. This estimate gives no bound for the source mass on its complement.

Signed by OpenAI Codex, independent calculation `phase_review`.
