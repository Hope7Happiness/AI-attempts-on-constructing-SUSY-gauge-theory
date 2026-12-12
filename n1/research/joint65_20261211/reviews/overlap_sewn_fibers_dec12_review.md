# Independent AI technical review of all aligned temporal exchanges

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(4), the raw estimate, the simultaneous ratio event and the finite-tolerance conclusions. For each pair of prescribed fundamental fields $W,W'$ and each stated $k$, one common part has both ordinary vacuum outputs positive at all 32 cuts. For nonzero $k$ a separate event has opposite nonzero output indices at all 32 cuts. Both lower bounds are on the stated logarithmic scale. A cutoff-independent common fraction remains open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/add868e7322eb764382a600e852b4ca1d7e7f591) `add868e7322eb764382a600e852b4ca1d7e7f591` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8e4687ae6dbbbb92b2d4be48399fc76abe91408e) `8e4687ae6dbbbb92b2d4be48399fc76abe91408e`. The first two files are its only additions. The third is the fiber calculation at that parent. The remaining files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d4db7eb9c758fc6c814b2522f24332a9de3128c5) `d4db7eb9c758fc6c814b2522f24332a9de3128c5`. I compared `git ls-tree` with `git hash-object` relative to `n1/research/joint65_20261211/`. I use the previously reviewed fiber estimates and their continuum, lattice index and unique-continuation inputs.

| File | Git blob |
|---|---|
| `overlap_sewn_fibers_dec12.md` | `822606b87adbb7d68f938520629dd6954cc08586` |
| `check_overlap_sewn_fibers_dec12.py` | `3911453a3119a670c59ccced1d08c60f08cd09a5` |
| `overlap_saturation_dec12.md` | `18644d0a58b77a88735fb0717ff143724e6e7bf5` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../overlap_adjoint_20261205/two_copy_source_sewing.md` | `56d0a2892b30f1d400b0a18fa1f75a619c329b22` |
| `../overlap_adjoint_20261205/aligned_sewing_obstruction.md` | `d1bf7f986cd1b434b6c06fc43a5ae21fa494aebc` |
| `../overlap_adjoint_20261205/equal_terminal_sewing_obstruction.md` | `60702f0382210b74fc6cd9d62fe13402bd563bb8` |
| `../overlap_adjoint_20261205/charged_double_vacuum_patches.md` | `79daf1d267518c6ee4f5aa4bb28418d9c2a8f11e` |
| `../overlap_adjoint_20261205/matched_terminal_history_pairs.md` | `090c5536e2036feb5fa31314fda1d502d3c5f514` |
| `../overlap_adjoint_20261205/sources20_temporal_forms.md` | `b556461134bc79ebd40b319440b0d72159e09b34` |
| `../overlap_adjoint_20261205/prescribed_terminal_fibers.md` | `718d246e8b1b3efb296092be155404560c2f35f7` |
| `../overlap_adjoint_20261205/full_chiral_saturation.md` | `8a588c150559a6fea12a66a8c7740a39c4cb06f9` |
| `../overlap_adjoint_20261205/thermal_charge_one.md` | `0fe92b78b7991192b601a93c7a769c1a06405871` |
| `../overlap_adjoint_20261205/smooth_thermal_singular_values.md` | `154a1450f519a8c53060da8484afc4ce9901749d` |
| `../overlap_adjoint_20261205/charge_four_terminal_detection.md` | `226c2a30984370b8a5f80438bb9a01cbb4ee9513` |
| `../overlap_adjoint_20261205/smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `../overlap_adjoint_20261205/terminal_chiral_strength_and_index.md` | `fd1a1bf6106bc8a4d4a3db9e99b877132464ee90` |
| `../overlap_adjoint_20261205/chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

## The reference measure and the seams

At cut $bc$ the reflected spatial edge at time $t$ uses time $2bc-t$. A positive temporal edge uses the inverse at time $2bc-t-1$. Thus the temporal line starting at $bj$ comes from the reversed line starting at $b(2c-j-1)$, with time labels taken periodically. Every positive base time of that chain lies in one assigned half. Spatial lines lie on one slice, including boundary slices. A constrained word $P U S=w$ has solution $U=P^{-1}w S^{-1}$. Switching the free and solved positions at fixed other entries uses translations and inversion. Haar probability is preserved even at either central sign. The unconstrained edges undergo a signed permutation. The map therefore takes product conditional Haar at fixed $W,W'$ exactly onto product conditional Haar of the two resulting terminal arrays. This argument includes $W=W'$ and needs no absolute continuity of an integrated diagonal.

The reflection through a site plane is the source link-plane reflection composed with translation by $2bc-1$. The translation acts on spinors with the antiperiodic lift. The Wilson kernel becomes minus a unitary conjugate, reversing the index. Each output keeps the original thermal signs. The gauge transformation needed for sewing exists when the two site frames at both boundary slices agree. Only an incoming temporal edge there can see an endpoint from the other half.

## The unmodified doubles

With both packets in the same open terminal time slab, one output doubles the occupied half and one doubles the empty half at every cut. For $k=0$ both are flat. At either nonflat double the reflected temporal parallel transport undoes the outward transport. With $H$ the self-adjoint spatial generator of the double argument, the reflected and outward values satisfy
$$
 \frac{d}{dt}\langle g,f\rangle
  =\langle Hg,f\rangle-\langle g,Hf\rangle=0,
 \qquad -\|f(0)\|^2=\|f(1/2)\|^2 .
$$
The minus sign follows from the thermal seam. Both traces vanish. Zero extension creates no distributional boundary term. Elliptic regularity and unique continuation give trivial kernels. Smooth lattice convergence supplies $\|D_*^{-1}\|\le C N$ simultaneously on the finite family of unmodified outputs. The original packets can occupy one cell even at the maximal allowed $|k|$ since the number of clutches is finite and their radii may depend on $k$.

## Relative gap on the changed edges

For $v=D_*^{-1}w$, the smooth plaquette bound in the Wilson form estimate gives
$$
 \|\nabla_*v\|^2\le28\|w\|^2+C N^{-2}\|v\|^2\le C'\|w\|^2 .
$$
With $T$ a single unitary covariant shift and $R=(\zeta-H_*)^{-1}$ on the fixed contour,
$$
 (T-1)Rv=R(T-1)v+R[T,H_*]Rv .
$$
The commutator costs $C/N^2$ by commuting each stencil hop through the shift. Flat seam signs cancel. The second term therefore costs at most $C\|w\|/N$, proving (3).

The scalar length $h(x)=|(Rv)(x)|$ is periodic and satisfies the ordinary difference bound by unitarity. For frequencies outside the centered cube of radius $K<N/4$, one direction has multiplier at least $4K/N$. The low projection has pointwise norm at most $(2K+1)^2\|h\|_2/\sqrt V$. Restricting to the endpoints $S$ of modified edges gives (4), with fraction $f_S=|S|/V$.

Both endpoint columns are included. With $R'$ the changed resolvent, the exact order is
$$
 (R'-R)D_*^{-1}
    =R'(H'-H_*)\mathbf1_S R D_*^{-1}.
$$
The changed Wilson kernel differs by at most $C M/N$, so its contour remains separated. Integrating the sign difference with the half normalization gives $C M(K^2\sqrt{f_S}+1/K)$. At positive $M$ take $K\ge\max(1,4CM)$ and $\sqrt{f_S}\le(4CMK^2)^{-1}$, then $N>4K$. The case $M=0$ is immediate. This proves (2). In particular $D'{}^*D'\ge D_*^*D_*/4$, giving the ordered count at $2t$ for the old operator as an upper bound on the new count at $t$. The old gap absorbs the constant in the smooth plaquette count, and the full dimension suffices for $2t>1$.

## Independent terminal prescriptions and moving frames

Fix the auxiliary grid and the longitudinal length $\tau$ first. The prescribed internal readings survive fixing the final auxiliary edges because those edges are absent from the internal paths. All relative logarithms are bounded by $\pi$, including at the negative central element. The resulting $M$ depends on the grid and $\tau$, uniformly in $W,W'$ and transverse radius $\delta$. At both inputs the continuum $L^4$ change is bounded by $C_{\rm grid}(\delta/\tau)^{3/4}$. The proportion of lower paths affected was already controlled by $\tau$. Reflection, inversion and exchange leave the endpoint fraction bounded by
$$
 C_{\rm grid}(\tau+N^{-1})(\delta+N^{-1})^3 .
$$
At fixed $M$ and $K$ choose $\delta$ small enough both for the input projection margins and for the strict fraction threshold, then increase $N$. This order permits arbitrary independent prescriptions. Mixed faces may have chord $C/N$. The count after modification comes from (2), avoiding any assumption of a uniform smooth output connection.

For positive sewn vacua the same initial bundle frames can be used on the two packets. Cut-open site changes agree on the boundary planes. For the translated obstruction the two different cut-open changes are reconciled by restoring the common exterior frames on all terminal time planes. These changes affect only exceptional incident bonds already covered by reservation. All moving frames are identity throughout the reserved layers. Consequently permutation and algebraic inversion of the input arrays carry the disk bound to all outputs in actual sewn frames. Reserved free links differ from their seeds by at most $C N^{-4}$ there, and reconstructed links by at most $C N^{-3}$ by ordered telescoping. Nonmixed faces are merely rearranged up to conjugation and inversion. At most $C N^3$ faces per cut mix copies. The total weight comparison costs at most $C_r(1+\beta)N^3\le C'_r V/\beta$ eventually, and both output energies obey the required shell.

## One parameter, normalization and the obstruction

The common reference set reserves all 32 planes and adjacent layers. Their combined size costs a fixed multiple of the original surface term. For the two input chiral densities and the 64 output Pfaffians, the mean over $I$ of the sum of positive logarithmic losses is bounded by $C_r V\varepsilon_\beta$. Each relevant product divided by $p_0(1)^2$ dominates the exponential of the negative sum. Jensen therefore applies to the minimum on the same interval. The input top product also dominates the input chiral product times $2^{-r}$. The two input Jacobians apply to the entire minimum at each fixed parameter. Integration on the common reference arrays gives the raw lower bound. The minimum is bounded above by either input product.

Each normalizing integral is within the stated log error of $[p_0(1)Z_{\rm g}]^2$, including each $z_c$ by the exact output Haar calculation. Dividing the raw minimum by the largest denominator proves (1). For its lower bound $m$, the minimum on the region where some ratio falls below $m/4$ integrates to at most $m/4$. Under $P$ the 33 other ratios each have mean at most one on positive $P$. The union above $132/m$ thus costs at most $33m/132$. The remaining common mass is at least $m/2$.

Translating the second packet by 16 terminal slices puts the two in opposite halves before reflection and the same half after reflection. Exchange then leaves separate packets of index $4k,-4k$ in some order. The tube perturbation and both charts preserve the Wilson gap on the connecting paths. For $k\ne0$ both output vacua vanish at every cut on this event. Using just the two input losses yields the lower bound under each input law. No output inverse estimate is needed on this event.

On either input sector the index-matching factor equals one. The remaining kernel depends only on the pair of terminal arrays and has Haar mean at least $v^d$ by the intersection-volume calculation, with the stated angular ball volume $v$ and tree complement size $d$. Integrate the Borel minimum or the obstruction indicator using the pointwise fiber bounds. The finite sector upper bounds control the unrestricted $Z_T^2$. Dividing additionally by the expectation of the matching weight can only increase the weighted probability. No measurable family of successful charts is required.

## Finite attacks

The pinned checker passed **129,010** exact assertions. Independent fixtures passed **78,786** additional assertions.

* **42,371** used binary tetrahedral transports on two periodic $6$ by $96$ arrays, with three distinct links per terminal chain, separate targets, both central signs and all 32 cuts. Inversion, terminal restriction, signed thermal shifts, oriented nonmixed plaquettes and sewing of the site frames held. Deliberately mismatching a single frame at a cut changed exactly two links.
* **69** used the spatially constant free thermal sector at periods $8,12,16$ with a single time layer changed by a rational adjoint rotation. I checked the involutory Wilson kernels, the half overlap, both endpoint columns, the ordered resolvent identity and the relative norm, including a seam perturbation. For a unit quaternion with imaginary length $v$, the squared relative perturbation had four nonzero eigenvalues $Nv^2$ in this sector. The chosen rotations had $Nv^2<1/4$.
* **16,424** used the scalar Fourier split on an $8^4$ torus at $K=1$ in exact arithmetic over $\mathbb Q(\sqrt2)$. The low pointwise, high gradient, orthogonal decomposition and restricted bounds held.
* **466** tested every solved position for all 24 targets in the finite group, root-averaged matching, noncommuting self-adjoint Cayley steps for the double, and minima of 34 separately normalized finite densities with zeros.
* **19,456** tested the support and orientation of signed packets in each open terminal slab, both relative locations, every cut and seven signed multiplicities including the two endpoints of the charge range.

The finite packet and evolution tests check the exchange geometry and signs. The continuum and large-volume conclusions rely on the analytic arguments above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
