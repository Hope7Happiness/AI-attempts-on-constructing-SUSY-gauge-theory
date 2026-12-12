# Independent AI technical review of adjoint-overlap physical tails

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) in the stated thermal family. The local top-law statements use a common uniform translation of the pattern. The localization conclusions apply to the selected positive chiral pairs meeting the stated norm hypotheses. Both restrictions matter.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/2ae75ebcecaca8d8c61a55db03d07fb877f14cd3) `2ae75ebcecaca8d8c61a55db03d07fb877f14cd3` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5c9c774fbc2d5a9110144b0636fcf9f18e54e9cd) `5c9c774fbc2d5a9110144b0636fcf9f18e54e9cd`. The first two files below are its only additions. The third is the pressure theorem reviewed at that parent. The remaining files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/596e349550ee9921d83db491597bdb181b0ce8cb) `596e349550ee9921d83db491597bdb181b0ce8cb`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. The previous bounded-test comparison and the untwisted index theorem are inputs.

| File | Git blob |
|---|---|
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `check_overlap_physical_tails_dec12.py` | `3df1f55fec8dfa742d161986ccc8f138ea0230d9` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `physical_1212/terminal.md` | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `../overlap_adjoint_20261205/translated_localized_quartets.md` | `96c96cddefce32c98f513cf60a13877b7988f41e` |
| `../overlap_adjoint_20261205/terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` |
| `../overlap_adjoint_20261205/terminal_filtered_degree_law.md` | `faa323d71cdb667cb71c2785a455c530930e0ea8` |
| `../overlap_adjoint_20261205/terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |

## Marked pure transfers

With the same constants removed on every face, multiplication by $e^{X_f/2}$ halves the Wilson coefficient and preserves the full collar. For fixed transfer axis $i$, the one-bond comparison in positive-operator order tensors over the distinct marked bonds of transition $j$. The transverse multipliers and gauge projection preserve this order. On the gauge-invariant space the marked transfer satisfies $0\le T_j\le2^{3|S_{ij}|/2}T$. Eigenvalue min–max bounds each Schatten norm. The trace of the ordered product is nonnegative by its gauge integral. Hence

$$
 \frac{\operatorname{Tr}(T_1\cdots T_N)}
      {\operatorname{Tr}T^N}
 \le\prod_{j\ \rm transitions}\frac{\|T_j\|_N}{\|T\|_N}
 \le2^{3|S_i|/2}.
$$

This uses no commutation among marked steps. Each face lies in exactly two axis sets. Taking the product of the four one-quarter powers yields the mark $e^{\sum_{f\in S\ {\rm faces}}X_f/4}$ and costs $2^{3|S|/4}$ by scalar Hölder, proving (3). At $a=1/16$ each nonconstant factor obeys

$$
 (e^{2aX_f}-1)\mathbf1_{\{X_f\ge h\}}
 \le e^{-2ah}e^{X_f/4}.
$$

Expansion over subsets gives (4) with exponent $6V$ and no independence assumption on the faces.

## Density and simultaneous exterior events

At $u=\beta^{-1}$, the transported estimate and the same-mass pressure lower bound give

$$
 \log\!\left(\frac{Z_{\rm g}}{Z_m}C(u)\right)
 \le CV\varepsilon_\beta+C\varepsilon_\beta
               \sum_{f\ \rm faces}X_f .
$$

Here $V\ge\beta$ eventually. At the second moment, the coefficient $2C\varepsilon_\beta$ equals $1/4$ times $8C\varepsilon_\beta\le1$ for large $\beta$. Concavity and (3) therefore yield

$$
 \log\mathbb E_{\rm g}
 \left[\left(\frac{Z_{\rm g}}{Z_m}C(u)\right)^2\right]
 \le 2CV\varepsilon_\beta+
       8C\varepsilon_\beta\,\frac34(6V)\log2 .
$$

Cauchy–Schwarz with (4) bounds the log integral in (1) by $C'V\varepsilon_\beta+3V\,2^{3/4}e^{-2ah}$.

Completing the row wedge to a unitary basis leaves a complementary skew compression, maximized by discarding the smallest $k$ skew pairs. This retains $W_k$ also on singular fields. With $e^{-\infty}=0$ the exact identity

$$
 W_k=e^{-L_k}\prod_{i>k\ \rm pairs}\max(u,\sigma_i)
$$

avoids a zero times infinity. Multiplying the remaining product by $u^k$ gives at most $C(u)$, with equality at $k=0$. For each $k$ this proves

$$
 u^kW_k\mathbf1_{\{aH_h+L_k\ge t\}}\le e^{aH_h-t}C(u).
$$

It survives the maximum inside the integral. Truncating the mark at a finite $M$ always gives the corresponding upper estimate. Taking $M\ge\max(0,t)$ also preserves the original event since $H_h\ge0$.

For every grid origin, the top expansion has $k\le r/2$, so $L_k\ge L_{r/2}$. Summing absolute coefficients gives

$$
 T_b\le c_b^{r/2}(1+t_b/u)^{r/2}e^{-L_{r/2}}C(u),
 \qquad t_b/u=\frac{2\beta}{b-1}\longrightarrow0 .
$$

This proves (2), including invisible kernels. The pointwise terminal bound $2^r3^{r/2}T_b$ per coordinate and finite-dimensional norm comparison permit the supremum over origins and tests of fixed bounded exterior norm. No union over the number of origins is needed.

## Local face bounds and Gaussian comparison

For the vacuum, translation moves the spin seam by conjugation and preserves the Majorana orientation. For the normalized top law, averaging the entire pattern over one independent uniform site gives the same orientation average of its face statistic at fixed field. In either case this average is at most $H_h/V$. Jensen applied to the stronger bound above, using $\int T_b\,d\mu_\beta\ge2^{-r/2} Z_0$ on the top route, gives (5). The fixed extra log cost divided by $V$ is absorbed. A pinned face relative to the top grid has no such translation argument.

For fundamental links $|1-U_f|^2=2X_f/\beta$. Taking $h=\beta\rho^2/2$ in (5) and dividing by $h$ proves (6) for fixed $\rho>0$. The loop consequence uses a bounded plaquette filling in the ordered sense used in the proof. A disk filling with $m$ faces, counting repetitions, expresses the boundary by $m$ conjugated signed face factors. A boundary chord at least $\rho$ requires one face chord at least $\rho/m$. Ordinary abelian chain cancellation alone would not give this implication.

For total degree $q<4$, choose $\max(1,q/2)<p<2$. Then

$$
 \mathbb E X_f^p\le C_{r,p}
 \left[(2\beta)^{p-1}\varepsilon_\beta+
  (p-1)\int_0^\infty h^{p-2}e^{-2ah}\,dh\right].
$$

The integral is finite for $p>1$. The first term is bounded because $\beta^{p-2}(1+\log\beta)^2\to0$. The maximum of the finitely many $Y_i$ has bounded $2p$ moment, as does the Gaussian maximum since the periodic curl projection has norm at most one. Capping at $R$ costs at most $C R^{q-2p}$. Uniform approximation on the compact cube by Lipschitz functions and rescaling each fixed test allow the bounded-test input at the same $N$, mass and list of faces. Taking $R\to\infty$ gives (7). The covariance is the curl projection itself for these observables. This argument does not establish the endpoint $q=4$.

## Bottom count and localized positive quartets

Each skew pair accounts for two complex coordinates. On the event (8), for large $N$ the log mark obeys

$$
 L_k\ge (K_{1/N}/2-k)_+\log(N/\beta)
      >\tfrac12 c A V\varepsilon_\beta ,
$$

using the fixed compact bounds on $\beta/\log N$. At $h=2\beta+1$, $H_h=0$ and the remaining exponential term in (1) is absorbed into $\varepsilon_\beta$. Taking $A$ large proves the stated exceptional cost in original units. For fixed $k$ the extra $k\log\beta$ costs a vanishing fraction of $V\varepsilon_\beta$. The event with $k=r/2$ works for every origin and is contained in the event with $k=0$. The top lower contact transfers the result to that law's own probability.

In the massless untwisted law the chiral kernel dimensions are both even and their difference is divisible by four. Hence their sum is divisible by four. Nonreal conjugate eigenvalues contribute equal even multiplicities. This identifies the quartet count with one quarter of the complex count in the bottom window.

For one selected positive quartet the two spin partners and the two opposite blocks cost at most

$$
 4x_b N\beta^\delta\|Q_b\psi_-\|_2\|Q_b\psi_+\|_2 .
$$

The kernel-image projection is contractive. The row bound is $b^{-2}\|\psi\|_1$, with the site norm of the cited localization input. Write $M$ for the quartet count. On the common good event $M\le C_r V(1+\log\beta)^2/\beta^2$. With $x_bN<64$ the two bounds before simplification are respectively

$$
 C\beta^\delta b^{-4}M B_N,
 \qquad
 C\beta^\delta b^{-2}\sqrt{Mr}\,B_N .
$$

The second follows by splitting according to which chirality is localized, then using orthonormality and coisometry on the opposite side. Substituting $V/b^4=32^4$ gives (9). On the complement the two sums of squared projected norms are each at most $r$, leaving $C_r\beta^\delta$. This gives the claimed additional $L^p$ term for each fixed finite $p$.

The detected kernel factor is common to both terminal polynomials. For a terminal singular value $k\ge0$,

$$
 \frac{2x_b^2k}{(1+x_b^2 k^2)^2}
 \le\frac{2x_b^2k}{1+x_b^2 k^2}\le x_b .
$$

These are the derivatives of the occupation probability and the log factor. Sorting the singular lists counts each slot four times, giving the common bound $x_b\|K-\widehat K\|_1/4$ by trace-norm comparison. Using the same uniform draw for matched occupations controls conditional disagreement, including the unchanged kernel degree. If the good-event estimate tends to zero, exponentiation there costs at most a fixed multiple of it. On the complement $C_r\beta^\delta/(V\varepsilon_\beta)\to0$ for fixed $\delta$. The density multiplier can thus be absorbed into the exceptional bound. Integration and normalization give the asserted relative partition and joint total variation conclusions. On the good event an absolute error measured in vacuum units would still carry the top-to-vacuum ratio.

## Finite tests and scope

I ran the pinned checker via `python3 -I -B -`. All 162,744 assertions passed. I also ran 107,677 independent exact assertions.

* **23,375 transfer checks.** On the eight-element quaternion group, two loop variables modulo simultaneous conjugation give 28 gauge orbits. I used a commutator spatial multiplier, crossing weights $2^{-16E}$ with $E=0,1,2$ at identity, imaginary units and negative identity, and a positive-type collar equal to one at identity and $1/4$ elsewhere. Halving the exponent at either loop gives noncommuting marked steps. All 4,352 words of lengths four and six passed positivity, trace Hölder and subset bounds. The marked-energy tests used five thresholds at each length.
* **81,344 event and translation checks.** Lists with exact zeros and positive subthreshold values tested the common envelope, degree-specific event indicators and finite truncation. A nonuniform mixture of three anchored patterns on a periodic square tested translating both positions by one common site.
* **2,958 quartet checks.** Sixteen-dimensional circle matrices compressed to eight coordinates tested the kernel residue, the common top mark, retained degree shifts, trace cost, density ratio and occupation-law total variation. The 528 deletion comparisons included 168 with noncommuting compressed matrices. I included detected and undetected exact kernels.

These finite models check the identities. The $SU(2)$ estimates and limiting moments use the analytic comparisons. The result supplies no general localization theorem, cutoff-independent full terminal ratio or exponential single-face tail under the interacting law.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer under Li Botao.
