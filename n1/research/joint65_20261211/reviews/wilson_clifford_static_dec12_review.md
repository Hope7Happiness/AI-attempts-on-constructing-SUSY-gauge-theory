# Independent AI technical review of Wilson static Clifford maps

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14, C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(14) at the revised commit. The revision resolves my objection about the full temporal turn. The lower bound (5) is uniform for bounded even-parity clusters with room for the specified auxiliary sites. The remaining possible loss in the one-adjoint upper comparison is confined as stated in (9)–(10).

## Immutable inputs

[Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4) `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4` is the sole parent of the [initial submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/67de0ba112637e74a574c8baf31c5d81050ff3d9) `67de0ba112637e74a574c8baf31c5d81050ff3d9`. The initial proof blob was `6ef3810bb9dc62a85100b15c267a34327726b662`. The [reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3a18b8aa287b01a13bb543123e87b33fd20d711a) `3a18b8aa287b01a13bb543123e87b33fd20d711a` changes only the cut interpretation in that proof. The checker is unchanged. The first two files below are the only additions from input main. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `check_wilson_clifford_static_dec12.py` | `35eb5c91eb1ca025aa9845f0dfd2b346ba44ea36` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_physical_flux_current/ward_sectors_review.md` | `3bd2083dad01695b7132085f25759913261e3f6e` |

## Full Fock isometry and insertion bounds

The canonical density in the signed pressure proof carries the full Berezin scalar. It is strictly positive on the compact spatial link domain at each finite volume and $m>-1$. Strictly positive Wilson character multipliers make the kinetic convolution injective. These properties survive the invariant restriction for every nonzero input space. All traces below use ordinary antiperiodic thermal closure.

For the three modes of one spin component, the canonical anticommutators give $\xi_i^\dagger=\xi_i$ and $\xi_i^2=1$. The real adjoint action rotates annihilators and creators by the same orthogonal matrix in that color basis. Thus $L^\dagger L=1$, $L$ intertwines the gauge projections and reverses parity. The old static factors are spectators even at the added site. The convolution commutes with $L$ on the full spaces.

The two triangular one-body factors and their inverses have norms at most four. The middle factor and its inverse are bounded by $\max(7+m,(1+m)^{-1})$. The row of $\xi_i$ has squared length two, giving exactly the claimed bound $C(m)$ on the squared operator norm after either half conjugation. The scalar magnetic weight cancels. In particular,

$$
 (B^{1/2}L^\dagger B^{-1/2})(B^{1/2}L B^{-1/2})=1,
 \qquad
 \|B^{1/2}L^\dagger B^{-1/2}\|
   =\|B^{-1/2}L B^{1/2}\|\le\sqrt{C(m)} .
$$

This yields both sides of (3) before min–max, hence (1) and its parity restriction. Summing powers and iterating gives (2) for any finite number of added triplets. The upper inequality in (3) is on the image of $L$.

For (4) the joint spectral weights sum to one by isometry. The lower bound is Jensen applied to the nonnegative eigenvalue ratio, whose first moment is at least $C(m)^{-1}$. The first upper bound is direct rectangular Schatten Hölder. For the second, the bounded map $Y$ defined by $T_{R'}^{1/2}L=YT_R^{1/2}$ exists on the dense range by (3). Cyclicity gives

$$
 Z_R W(d)=\operatorname{Tr}\big(T_R^{M-d+1}Y^\dagger
                          T_{R'}^{d-1}Y\big)
 \le C(m)\|T_R\|_M^{M-d+1}\|T_{R'}\|_M^{d-1}.
$$

Both arguments permit $d=M$.

## Endpoint order and the full temporal turn

At a cut the projected maps intertwine the Haar projections. Move one of the two kinetic half factors through the endpoint on the unrestricted space. A creation sits on the right of the left spatial factor and an annihilation on the left of the right spatial factor. This is the inherited joint coherent map (8) in canonical units. For $1\le d<M$ the $d-1$ interior charged gaps are fixed. The end gaps give the following counts for the added adjoint.

| Left end of $L^\dagger T_{R'}^d L$ | Right end | Charged gaps |
|---|---|---|
| Annihilation | Creation | $d-1$ |
| Annihilation | Annihilation | $d$ |
| Creation | Creation | $d$ |
| Creation | Annihilation | $d+1$ |

At $d=1$ the first line uses $c_i B c_j^\dagger$ on the common charged slice. The last line at $d=M-1$ reaches the common remaining slice across the trace closure. The ordered slice prescription applies there with cyclic slice ordering and the original seam. No sign from a parity-weighted trace is present.

At $d=0$ the contraction is $L^\dagger L$. At $d=M$ the rectangular trace instead gives $\operatorname{Tr}_{\mathcal H_{R'}}(T_{R'}^M LL^\dagger)$. With the static input and output colors kept at that cut,

$$
 3(LL^\dagger)_{ij}
 =\delta_{ij}1+c_i c_j+c_i^\dagger c_j^\dagger
                 +c_i^\dagger c_j-c_j^\dagger c_i .
$$

The identity term contributes $Z_{R'}/(3Z_R)$ to $W(M)$. The last term has crossed indices. If resolved through an extra intermediate triplet, one must exchange the two adjoint factors before contracting. These terms explain why one cannot treat the full turn as the zero-duration identity. The revised ordered cut matrix retains both.

## Bounded clusters

After spatial transport the cluster's central parity makes the base spin $j$ integral. The Fock space of one triplet has two copies each of spins zero and one. The $2n$ triplets therefore have every spin $0,\ldots,2n$ and no higher one. For each input copy of spin $q$, the proposed output spin $|q-j|$ is available and satisfies

$$
 \big||q-j|-j\big|\le q\le |q-j|+j .
$$

The tensor product with $j$ contains a copy of $q$. Each partial map can be supported on a single definite-parity input copy. Reuse of output copies is allowed because the sum in (6) is over the separate maps. The sum of their squared maps at each cluster is the identity. Undoing transports preserves it. In reverse order of composition the inner sums cancel on disjoint auxiliary Fock groups, without commuting odd factors past one another. This also handles intersecting paths.

Local Fock matrix units are bounded-degree polynomials in the canonical modes, with a finite product for the local empty projection. Half conjugation of each mode gives (7) uniformly on $J$. The path coefficient degrees and number of links are bounded by the cluster data. The static finite-band estimate applies to these coefficients on unrestricted spaces, and the total operators between invariant spaces are intertwiners. Therefore

$$
 \|G_1P_L\|_{2M}\le C_{J,A}\|G_R\|_{2M},
 \qquad
 \|G_1(1-P_L)\|_{2M}\le\tfrac12\|G_1\|_{2M}
$$

after increasing fixed $A$ by the neutral repeated-mark tail. The triangle inequality and squaring give (5), also in operator norm by taking $M\to\infty$ at fixed volume.

## Reverse comparison at the two cuts

The component identity in (8) follows from the canonical anticommutator and the two alternating tensors with the stated sign. At Fock spin $q$, coupling to the static triplet gives scalar products $q,-1,-q-1$ at total spins $q+1,q,q-1$, respectively, on the allowed summands. Thus $2\,1-J_{\rm A}\cdot J_{\rm F}$ has kernel exactly $q=2$, total spin three, of dimension $4\cdot7=28$ locally. Its inverse off that kernel has norm at most one. Right multiplication by this inverse after summing $G_R A^\dagger A$ gives the claimed complementary bound. For a physical projection $P$,

$$
 \operatorname{Tr}(P T_R^M)
 \le\|T_R^{1/2}P T_R^{1/2}\|_M\|T_R\|_M^{M-1}
 =\|G_RP\|_{2M}^2\|T_R\|_M^{M-1}.
$$

This proves (9) and the remaining norm criterion by the triangle inequality.

For the spatial state the contraction is instead $A G_R$. The transported site Gram matrices sum to $2n\,1$ minus the static spin paired with the combined transported Fock spin. Its only zero is at $q=2n$, total spin $2n+1$, and the remaining spectrum is at least one. Using the positive insertion $A^\dagger A$ with $T'_R=G_RG_R^\dagger$ gives (11) in this order.

## Degree and charged-sector error

The half-conjugated linear rows are obtained by the one-body matrix powers of the source metric. Its spatial inverse $H^{-1}$ in the notation of (12) has geometric expansion with contraction at most $3/(4+\min J)<1$. The pairing matrix has norm at most three. Choosing $b$ above both metric norm bounds puts the spectrum of $X=1-S/b$ in $[0,1-b^{-2}]$. The two outer binomial series, including the inverse square root, have coefficients bounded by one in modulus after removing their fixed scalar factors. Truncating at order $s$ thus has exponentially small error.

To check the inner truncation without commuting stencil factors, choose $1<z<(4+\min J)/3$. Each inverse stencil contributes at most

$$
 \frac{1}{4+\min J}
 \sum_{\substack{k\ge0\\\rm inverse\ series}}
 \left(\frac{3z}{4+\min J}\right)^k
 =\frac{1}{4+\min J-3z}
$$

to the sum of term norms weighted by $z^k$. Expanding one $X$ therefore costs at most a fixed $C_0\ge1$ in this weighted sum. Discarding terms of total inner order above $Ds$ throughout the retained outer powers costs at most $C(s+1)C_0^s z^{-Ds}$. A fixed $D$ with $z^D>C_0$ suffices. The remaining terms have at most $C s$ stencil factors in addition to the specified paths. With $j$ inverse slots, the number of retained inner orders is $\binom{\lfloor Ds\rfloor+j}{j}$. Bounded nearest-neighbor row coefficient sums then imply the stated exponential coefficient bound independently of volume. Complete stencil products preserve equivariance under this truncation. Conjugating the row error back uses only the bounded one-body half similarity. This proves (12).

For (13), perform the monomial estimate before invariant restriction. Each fundamental entry or conjugate changes one doubled label by one, with at most two bands. The one-link ratios obey

$$
 1\le\frac{\lambda_l}{\lambda_{l+1}}
 =\frac{I_{l+1}(\beta)}{I_{l+2}(\beta)}
 =\frac{2(l+2)}{\beta}+\frac{I_{l+3}(\beta)}{I_{l+2}(\beta)}
 \le1+\frac{2(l+2)}{\beta}.
$$

Here $I_j$ is the modified Bessel function in the kinetic multipliers. Intermediate labels stay below $L+C(d+s)$, including repeated traversals. For $\beta\ge1+d$ and $s\le\beta$ the per-entry bound is independent of $d$. On finite harmonic sums the intermediate kinetic ratios telescope and unchanged bonds cancel. The resulting bounded estimate extends by density. Summing the monomials and restoring the equivariant restriction gives (13). No invariant projection on each individual scalar entry is required.

The charged repeated-mark estimate applies in the sector's own units. There are at most $C_d(1+s)^3$ affected links, even with wrapping or overlapping paths. Congruence of the event bound by the positive transfer square root and the Schatten triangle inequality give the required exponentially small high-label term. Since the sector contains one fixed adjoint, $A_0$ can be chosen independently of the paths and of $n$. For the low part the leading ratio is $\|G_1\|_{2M}/\|G_R\|_{2M}=Q^{-1/2}$, proving (14).

For $s=\lfloor\log Q/[4(1+C_{A_0})]\rfloor$ the first two terms in (14) are bounded by $e^c Q^{-c/[4(1+C_{A_0})]}$ and $Q^{-1/4}$. The input $Q\le C_J\beta^2$ ensures $s\le\beta$ for large $Q$ and makes the exponential high-label term smaller than $C Q^{-1/4}$. Squaring in (11) and summing the $4n$ maps permits

$$
 \delta_J=\min\left\{\frac{c}{2(1+C_{A_0})},\frac12\right\}>0 .
$$

Bounded $Q$ or $\beta<1+d$ is absorbed by the prefactor in (10). This leaves unresolved whether the one-adjoint ratio can diverge. Maximal transported spin in the charged state is a necessary consequence of that divergence.

## Finite checks

I piped the revised pinned checker through `python3 -I -B -`. All 76,076 assertions passed. I also ran 20,791 independent exact assertions.

* **709 cut and trace checks.** A finite model used the 24 proper signed coordinate rotations, six oriented field values and one full fermion triplet with nonzero pairing. Haar projection gave invariant dimensions 4, 8 and 20 with zero, one and two triplets of static charge. The spatial density and convolution did not commute. Periods 3 through 13 tested all four endpoint choices, the full-turn identity and crossed term, parity, form comparisons and both trace bounds.
* **1,413 stencil checks.** For noncommuting symmetric and skew two-mode stencils I compared total inner truncation against the Taylor coefficients of a rational matrix power, then tested weighted remainders, the two binomial series and real frame covariance at six outer cutoffs.
* **1,994 spin checks.** Character recursion through 39 sites tested all spins, dimensions and possible output copies. A two-site calculation in the 243-dimensional subspace with one particle per triplet tested ten spectral moments and the Gram polynomial. The kernel there had dimension 11, with full two-site kernel dimension 176 by multiplicity. Rational rotations tested the transported Gram identity.
* **16,675 kinetic checks.** Positive Bessel series with rigorous geometric remainder bounds tested adjacent ratios at $\beta=4,6,8,12,16$. Repeated fundamental character multiplication on one link tested the lower label wall, support and squared half-convolution factors.

The finite models test identities. The uniform estimates use the analytic arguments and prior charged-sector bounds. The result does not establish a uniform upper comparison for every static sector, a propagating gluino mass gap or a continuum source theorem.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer under Li Botao.
