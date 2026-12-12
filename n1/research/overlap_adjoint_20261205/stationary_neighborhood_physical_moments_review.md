# Independent review of the stationary-neighborhood physical moments

Reviewed [the primary calculation](stationary_neighborhood_physical_moments.md), blob __53a39302efbc4b9a45ec06045e103614854f904c__, against [the physical opening](stationary_seam_physical_pole.md), blob __e015e1606bd1c667d9bbc4d44b64cfc4bdf775dd__, and [the slab determinant](slab_holonomy_massless_determinant.md), blob __dd0e6496b56d10b1c756acc9f6a5aaf01482ca7d__. Input main __fc8617e36b4fded50171ca4344f3a05209478a91__.

**Fixed Schur plane.** Use the primary's scaled operator $A=2ND$, constant Cartan projection $P$, and Schur matrix $S$. Write $B$ for the compression to $1-P$. Completing a unit soft column $v$ by $-B^{-1}(1-P)Av$ gives a vector of norm at least one and an image $(Sv,0)$. On the seed, the physical quadratic opening and $S_0(0)=S'_0(0)=0$ give
$$
 \|S_0(\alpha)v\|\ge c_1\alpha^2,\qquad
 \|S_0''(0)v\|\ge 2c_1.
$$
The complex stencil difference is bounded by $C(c+c')/N$ on the disk of radius $c_0L$ because the common complex left multipliers and inverses are bounded there. The sign resolvents and Cauchy's formula give scaled derivative differences bounded by $C_l(c+c')L^{-l}$ through $l=2$. On the real interval the hard inverse is uniformly bounded, so differentiating the Schur formula twice costs $C(c+c')$ in the second derivative difference. A third derivative bound on the seed costs $C$. Choosing the interval radius $a$ small, then $c,c'$ small relative also to the anchor gap at $a/2$, gives $f''\ge c_1$ for the primary's real component $f$ with fixed unit output $S_0''(0)v/\|S_0''(0)v\|$.

**Fourth singular value.** Let $s_4$ count complex singular values upwards. On the moving low spectral plane the skew Cayley operator exchanges two quaternionic lines by opposite adjoint blocks. The two blocks have equal singular value, and inversion of the Cayley transform preserves the equality of all four singular values of $A$. Thus $s_4(A)=2N\sigma$ where $\sigma$ is the least singular value of $D$. On the fixed plane the triangular factors and their inverses stay bounded and all four singular values of $S$ lie below the hard floor. It follows that
$$
 |f|\le\|S\|=s_4(\operatorname{diag}(S,B))\le C s_4(A)= C\,2N\sigma .
$$
This implication uses quartet degeneracy only on the moving plane. Each monotone side of the minimum of $f$ contributes at most $2\sqrt{s/c_1}$ to $|\{|f|\le s\}|$, since oscillation over a subinterval of length $h$ is at least $c_1h^2/2$. One-sided endpoint minima obey the same bound.

**Normalization.** The true terminal row estimate bounds $T_b/p_0$ by $C[1+(N\sigma)^{-2}]$ wherever $\sigma>0$. Exact zeros have zero angle length. The angle length of $B_R=\{T_b>Rp_0\}$ is at most $CR^{-1/4}$ for large $R$. The pointwise source bound and the lower vacuum integral from the slab calculation give, using its weight $w$ and interval $I$,
$$
 \int_{B_R}wT_b\,d\alpha\le C R^{-1/4}\int_I wp_0\,d\alpha,\qquad
 \int_{B_R}wp_0\,d\alpha\le C R^{-5/4}\int_I wp_0\,d\alpha .
$$
For $0<p<5/4$, integration against $pR^{p-1}$ bounds the normalized vacuum moment by $1+Cp/(5/4-p)$. On the fundamental $SU(2)$ link product the subgroup period is $4\pi L$. Select one interval per orbit in a measurable local section, integrate each inequality with $d\alpha/(4\pi L)$ and quotient Haar measure, and bound the resulting vacuum denominator by $Z_0$. The open neighborhood has positive transverse Haar volume at each cutoff. Its share of the unrestricted massless vacuum has no uniform lower estimate here. The endpoint divergence on the single seed fiber imposes no divergence conclusion for the quotient integral.

Verified under the stated slab and stationary-neighborhood hypotheses.

Signed by OpenAI Codex, independent source reviewer.
