# Independent AI technical review of the large overlap gauge frames

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(6) on the original thermal family $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval. Equation (1) uses a single measurable event for all $0\le m\le1$. The bounds concern its pure gauge mass and the clipping cost there. They do not estimate the variation of the clipped product over the full ensemble or give the same event mass under a Pfaffian tilt.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5e004b513c8b770cb243f12080a55533bebfed5e) `5e004b513c8b770cb243f12080a55533bebfed5e` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/df7596cbc11f3d3c421a8212630a3d9fc3de5dfa) `df7596cbc11f3d3c421a8212630a3d9fc3de5dfa`. Only the first two files were added. The third is the previously reviewed transport theorem. The remaining files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_large_frames_dec12.md` | `2329ed4ed2b03197588092f2a03a57d37b38b7fb` |
| `check_overlap_large_frames_dec12.py` | `0f0e1d86c8619690ec7d428328cc13a39427fce8` |
| `overlap_transverse_transport_dec12.md` | `c8fe8cd4573bc29961c4aade5e47efafc16ccd54` |
| `fan_rectangles_dec12.md` | `9e8efbf63f58b728916bc1caad30dffbe8054780` |
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md` | `4d31d6c850d0f0266158edd1d5d1137137f8a91b` |

I retrieved [the donor definition](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`. Its recomputed Git blob is `87963f7dd352d0ef4ef29b075298251b2d95ad86`. It uses the factor $1/2$ on the full sum of identity and chirality times the Wilson polarity.

## Boundary paths and the frame

Eventually $L/3<q\le L$, $q\mid N$ and $N/q$ is even. For a transverse coordinate $x_i$ in the open box indexed from zero, the interval beginning at $\min(x_i,q-d)$ and ending $d-1$ steps later lies wholly in the box and contains $x_i$. In an averaged temporal link every transverse path stays between its endpoints coordinate by coordinate. Translating it to the adjacent time slice preserves that property. A fixed choice down each line therefore needs no exterior link.

Appending an original straight segment to the root path and moving it through a later run uses the transport theorem with the later axis as time. Both transverse sides are original, and the two long sides have precisely their prescribed endpoint cubes. The exchanged runs stay inside the coordinate rectangle, including for a backwards appended segment. Replacing the segment on its own axis costs at most $Cr\sqrt{d(1+\log\beta)/\beta}$ before exact combination with the preceding run. This term has power $-13/100$ before the square root of the logarithm. At most three exchanges each cost $C\beta^{-1/200}$.

To make the color direction explicit, for the increasing-axis path product $P_{ax}$ mapping color at $x$ to $a$, the transport from $a$ to $x$ is $v_a(x)=G_x^{-1}P_{ax}^{-1}G_a$. Thus

$$
 |v_a(x)-G_x^{-1}U_{xy}G_y v_a(y)|=|P_{ax}U_{xy}-P_{ay}|.
$$

The latter chord costs at most three thin strips. The four segment bounds in (2) place every contributing quaternion near one. The inward half of each one-dimensional bump has total weight at least $r/2$, so the product denominator is at least $r^4/16$. The unnormalized weight changes on at most $C r^4$ centers by at most $1/r$ each. Normalization therefore gives total variation bounded by $C/r$. The common parts of the weights use the thin strips, and their unmatched parts cost this variation. Since the mean has modulus at least $1/2$, normalizing it preserves (3). The strip exponent $-73/200$ absorbs the square root of the logarithm relative to $-27/100$.

## Open integral and reflected joins

The auxiliary periods are all at least $2q$. In a period of length $n$, at least $(\lfloor n/q\rfloor-1)q\ge n/3$ sites are in full intervals after absorbing the remainder. Thus $M q^4\ge V'/81$. Dropping crossing factors of normalized weight at most one and applying the fan open comparison gives

$$
 -\log a\le\frac{\log 2+C V'(1+\log\beta)/q}{M}
       \le C' q^3(1+\log\beta).
$$

Only internal tests occur in this estimate. There are at most $C q^3$ boundary tangents with at most $C\beta^3$ bins per tangent. The largest common good bin therefore costs the same order in negative log. Alternate reflections match both tangents of a face crossing one seam in opposite traversal directions. A face crossing two seams uses four crossing links. The even quotient gives the same matches at the wrap. Conditional on the interiors, each crossing ball has Haar mass at least $c\beta^{-3}$ by left and right invariance. Each crossing face stays within $C/\beta$ of identity and contributes a weight bounded below. Deleting the crossing factors again for the unrestricted upper bound proves (4). The use of reflected pullbacks fixes each box frame without changing the thermal spin seam.

## Full-coordinate dilation

Averaging path products costs $Cd$ in the maximum link metric and normalizing the means costs a constant. Thus $G_x$ costs $Cqd$. In $v_a(x)$ the two frame factors occur at the ends of the raw path. Its Lipschitz cost is bounded by $C(qd+r)$. The same bounds apply to the normalized bump frame, principal logarithms and their differentials. These pairwise estimates hold across different components of the tested set.

On the logarithm ball, both $\exp(zX)-\exp X$ and its derivative in $X$ have size at most $C|1-z|$. Applying the product rule also to the outer frame factors gives

$$
 \operatorname{Lip}_{\mathcal G}(U(z)-U)
 \le C\beta^{-6}qd\le C\beta^{-477/100}.
$$

The reverse triangle inequality proves injectivity. The tangent-space estimate after right translation has the same power because the translations themselves change by at most $C\beta^{-6}$. The spectral radius of the differential error is bounded by this maximum norm via powers. Multiplying over all $12V$ real tangent eigenvalues bounds the absolute log Haar Jacobian by $CV\beta^{-477/100}$. Smooth local extensions exist at every tested field by the strict lower bounds on the means and the regular log chart. Injectivity on the measurable set suffices for change of variables there.

Every face has chord tending uniformly to zero on these fields and on the short real deformation. The collar log derivative is bounded on a common compact neighborhood of identity. The original gauge weight therefore changes in log by at most $CV(\beta+1)\beta^{-6}$. These two costs give (5) at the stated weaker power $-4$.

## Analytic radius and the common mass event

The free Wilson square is between $1$ and $49$. For example, the circle of center $4$ and radius $7/2$ encloses its positive cluster and stays at least $1/2$ from the free spectrum. The fixed stencil, principal logs of size at most $C\beta^{-27/100}$ and inverse backward hops give Wilson perturbation bounded by $C'\beta^{-27/100}$ throughout a neighborhood of $|z|\le4$. For large $\beta$ this is below $1/4$. The resolvent series on that circle then gives an analytic Riesz projection and the claimed bound on $A(z)-A(0)$. This uses the Wilson gap. The overlap may have zeros away from the origin.

The free temporal grid is shifted. The free symbol obeys $q_0(k)^2\ge1/2$ when the Wilson scalar numerator is nonnegative and $q_0(k)^2\ge\sum_{\mu\ \mathrm{axes}}(1-\cos k_\mu)/2$ otherwise. Thus the free count through $u$ is at most $CVu^4$ including all spin and color coordinates. At zero the count is zero. Clipping the signed free eigenvalue moduli to $D_0$ gives

$$
 \operatorname{Tr}|B|^{-4}\le CV(1+\log(1/D_0)),\qquad
 \|Y_s\|\le3,\qquad
 \|Y_s\|_4^4\le C V D_0^4(1+\log(1/D_0)).
$$

The scalar log after three subtractions has an upper bound by a constant times the fourth power of the modulus. Schur triangularization transfers it to the Schatten bound. At $s=z=0$ only clipped slots contribute. Integrating the free count against $du/u$ through $D_0$ bounds their logarithmic loss by $CVD_0^4$. Jensen now bounds the zeros through radius three. Removing zeros on a disk of radius between two and three with zero-free boundary increases the center modulus and preserves the boundary modulus. Harnack bounds the remaining harmonic log below on $I$. The mean of $\log|z-\alpha|$ on an interval of length $\beta^{-6}$ is at least $-6\log\beta-\log2-1$, by projecting $\alpha$ onto the real axis and minimizing at the midpoint. This controls every removed factor, including real zeros on $I$.

The three traces at $s=\beta^{-2}$ differ from their zero-shift values by at most $CVs/D_0$ by telescoping. This proves (6). In the full list of real-axis singular values, each slot below $u=\beta^{-1}$ contributes at most $\tfrac12\log(u/s)$ to the remaining comparison with the shifted determinant square root. The number of such slots is at most $CV(u+D_0)^4$ by singular-value perturbation. Higher slots cost no positive logarithm. The mean clipping loss is therefore bounded by $C V\beta^{-27/25}(1+\log\beta)^2$, since $s/D_0$ has power $-173/100$.

The Markov estimate at zero mass retains at least half of $I$ for every input, excluding isolated zeros. The circle identity gives $D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$, with $0\le D^\dagger D\le1$. Each clipping ratio is nonincreasing in $m$. The positive Pfaffian orientation supplies one factor per skew pair, so the same event works for every mass including both endpoints. Equations (4)–(5) give its pure probability at least $\tfrac12\exp[-CV((1+\log\beta)/q+\beta^{-4})]$. Both this log cost and the clipping loss fit $CV\beta^{-51/50}$.

## Checks executed

All **14,992** submitted assertions passed. My separate exact calculations passed **21,973** assertions.

* **13,291** checked full open path containment, adjacent-slice cube choices, color direction and short segments in a quaternion pure gauge on $3^4$ sites. Separate noncommuting tangent assignments checked one- and two-seam faces including the wrap.
* **93** checked the tangent map of the averaged frame at identity in a periodic single-box model with $3^4$ sites, $d=r=2$. The frame contribution is a projection of rank $V-1$ per color. Direct elimination modulo three primes at $z=19/20$ gave the full Jacobian $z^{3(3V+1)}$ in this model and rejected the fixed-frame value $z^{12V}$.
* **3,130** used Clifford blocks satisfying the half-overlap circle identity, the oriented charge pairing, an exact massless kernel, two-block determinants, mass monotonicity and the three subtractions on nonnormal matrices.
* **5,459** checked the free gap and contour on rational circle data, shifted-grid counts, open-box volume fractions, even tilings and the rational exponents.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
