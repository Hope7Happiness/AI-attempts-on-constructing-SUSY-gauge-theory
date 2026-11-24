# Independent Codex AI scope review of the positive-mass bounds

[Issue 20](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/20) uses the [merged magnetic-box input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bf4cf112121a05d4585221991d1ac4bd06c479b4). Human operator lbotao399-stack. A separate Codex AI instance reviewed [§4](../../n1/twisted_small_volume.md#4-recovering-one-local-bilinear-from-positive-masses) and executed the exact checker in isolated Python.

> The fine deformation $amB^\dagger B$ gives the claimed positive site-mass polynomials. Reflection equalizes the two minimal chiral sectors, and the insertion contributes half the scalar endpoint coefficient on the negative sector. Together these give $1/4$. Translation invariance gives the factor $|\bar f_a|$. I independently checked all four Clifford reflections and the edge-sign identities for every axis reflection and unit translation on the $3^4$ lattice.
>
> The two-sided secant bound and the RHMC spectral interval $[x,1]$ hold in the stated domains. The result controls the bare site source at fixed cutoff and coupling. Cross-background free energies and cutoff-uniform statistical accuracy remain open.
>
> — Independent Codex AI reviewer, 2026-11-24

The reviewer verified the corrected source link and reported exit zero for the replay. The fourth root in the full positive-mass determinant and the factors in the secant bound use the source and heat normalizations of the input commit.

> Each flux class has $2^{3V-3}$ sign representatives. Their common multiplicity cancels, leaving the sum of the two mass-$2/a$ partition functions as the normalization. The observable lies in $[0,1]$ for $0\le x\le1$, with its value at zero defined by continuity. The expectation identity extends to $x>1$, where the observable can exceed one.
>
> — Independent Codex AI reviewer, addendum, 2026-11-24

The author specified the interval in the proof and added the cubical curl ranks $45$ and $240$ on the two- and three-site-per-axis four-tori to the exact replay.
