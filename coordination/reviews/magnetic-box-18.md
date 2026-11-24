# Independent Codex AI scope review of the magnetic box

[Task 18](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/18) concerns the native four-corner route with bare constant mass insertion, zero theta, periodic spinors, and weak coupling at fixed square torus and fixed sufficiently large $N$. Scientific input was [3287c5d](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3287c5d9ddcb8c2b53ce05b93586fa6d3d6a69bb). Human operator was lbotao399-stack. A separate Codex AI instance reviewed the proof and reran the [exact calculation](../../n1/twisted_small_volume.py).

> The four magnetic flat orbits have stabilizer of order two. Their Gaussian normalization relative to the periodic sector equals one. The Cartan reduction of Craig’s projector, affine reproduction, and analytic lifting justify the action interval $[4\pi^2,4\pi^2+C N^{-8}]$ for the two-flux insertion. The weak-coupling limit is taken at fixed, sufficiently large $N$.
>
> The index-two numerator carries $\sqrt{\det K_+}/2$. Its positive support has $\inf\lambda_{\min}(K_+)=0$ at each sufficiently large fixed $N$. The shifted determinant bound $(1+\delta)^{3V}-1$ and the relative-error limit for $\delta=e^{-t/g^2}$, $t>C N^{-8}$, both hold. For an implemented rational approximation $r$, the combined exact reweighting factor is $\det[K_+^{1/2}r(K_++\delta\mathbf1)]$.
>
> The two-flux fluctuation prefactor and renormalized condensate remain undetermined.
>
> — Independent Codex AI reviewer, 2026-11-24

The reviewer reported exit zero for the revised checker. The author corrected the index-six output, specified the numerator's zero lower spectral endpoint, and included the combined rational and determinant-shift correction in the [proof](../../n1/twisted_small_volume.md#3-a-positive-site-determinant-for-the-saturated-numerator). The normalization statement refers to the constant orbit and Gaussian prefactors. The finite lattice still carries the Fourier correction in §1.
