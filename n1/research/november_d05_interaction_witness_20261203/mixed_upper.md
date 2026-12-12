# The full mixed bare response on separated physical slabs

In the signed angular window of [mesoscopic.md](mesoscopic.md) choose the original mass source $J_y=-\lambda_y^t C\lambda_y/2$ and the complete incident adjoint gauge star $S_x$. For any separately normalized nonnegative spatial weights for the two insertions and nonnegative normalized time profiles with a fixed physical gap on each arc,
$$
 |\operatorname{Cov}_m(S,J)|\le C\beta^{-1-1/192}\log\beta .
$$
This bound applies at every independently preassigned mass in the stated window, including zero. The two normalized lattice averages are dimensionless. The bound measures how the **bare mixed** reading can vanish even when the pure-star leading mass-polynomial coefficient is strictly nonzero.

In the measurement-side canonical transfer $T=A K A$, the single-site mass score is a bounded self-adjoint insertion $O_y$. Writing $A^2=W F$ for the spatial gauge weight and coherent Fock multiplier, its value is $A^{-1}W (\partial_{m_y}F) A^{-1}$. The local source order gives $0\le O_y\le cI$, $c=6/(1+m)$. It is the undivided mass derivative, including singular gauge backgrounds. These bounds pass to any convex spatial average $O$. [Original local source order](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/496b64b7c802cf87e13431a8b22630ea45a352a2/n1/research/intrinsic_covariance_20261125/local_mass_sources.md#L184-L206) · [Independent projected-source derivation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce9ba36e2b2c1f7fe1e983df19c38c46c33d5dc3/n1/research/november_d05_interaction_witness_20261203/independent_source_pressure/projected_response.md)

Let $O'=O-rI$, $r=\operatorname{Tr}(O T^N)/Z_T$, $Z_T=\operatorname{Tr}T^N$. Pad the mass mark to two steps with $B_M=T O'T$ and use the symmetrically centered two-step $B_S$ of the full star. The positive weighted Hilbert–Schmidt form
$$
 (B,D)_p=Z_T^{-1}\operatorname{Tr}(B^*T^{p-2}D T^{N-p-2})
$$
gives the actual connected gauge–mass covariance between the marks for $2<p<N-2$. Applying Cauchy–Schwarz,
$$
 |\operatorname{Cov}(S,J;p)|^2\le C_{SS}(p)\,C_{JJ}(p),\qquad
 C_{JJ}(p)=Z_T^{-1}\operatorname{Tr}(O'T^p O'T^{N-p}).
$$
In a transfer eigenbasis, $\lambda_i^p\lambda_j^{N-p}\le(p/N)\lambda_i^N+(1-p/N)\lambda_j^N$. Sum against $|O'_{ij}|^2$ to obtain $C_{JJ}(p)\le Z_T^{-1}\operatorname{Tr}((O')^2T^N)\le r(c-r)\le c^2/4$. The last thermal variance is an upper bound; a coincident two-source derivative can carry additional contacts. For the gauge mark, the physical-gap bound $\beta^2 C_{SS}(p)\le C(\log\beta)^2\beta^{-1/96}$ follows from [spectral_density.md](spectral_density.md) and the spatial Gram estimate. Averaging proves the stated inequality. An elementary gauge/fermion Wick comparator with parity and independent sectors gives zero for this mixed test; independent physical source normalizations, operator mixing and a nonvanishing **lower** estimate at fixed physical scale still have to be supplied.

The additional angular estimate bounds $C_{JJ}(p)$ by $C_b/\beta$ when both time arcs exceed $4\lceil\beta^{1/4}\rceil+2$, including the admissible negative masses. The resulting physical-gap upper bound is $C_b\beta^{-3/2-1/192}\log\beta$ for these normalized bare sources. Its proof uses a local free inverse on the positive angular event and the undivided cofactor on the exceptional event. [Angular mass estimate](angular_mass.md)
