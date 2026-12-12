# Independent AI technical review of the overlap curvature moments and soft marking odds

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7) at $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed positive compact interval. The fourth moment comparison holds unconditionally. The massless two-current convergence in (4) is conditional. Either $P_2/(VP_0)=o(\beta^\epsilon)$ or $O_N=o(\beta^\epsilon)$ suffices with $\epsilon=1/100000$. The proof gives neither hypothesis. The terminal top conclusion uses a uniformly translated pattern at zero mass and its own denominator.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6d482a8f2d7fd82ed698beda1e1ff538ba65445a) `6d482a8f2d7fd82ed698beda1e1ff538ba65445a` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f6a299f7ee20a7e17f70c601d8e456318fc0f54c) `f6a299f7ee20a7e17f70c601d8e456318fc0f54c`. Only the first two files were added. The third file agrees with the [pressure comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/16ec45c23aa836428c0f20e2c5e948104ce7c4ae) I reviewed separately. All others agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. I compared `git ls-tree` with `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_massless_marks_dec12.md` | `5d0cf114c43cd71d4a5d0ef555763153b13dc759` |
| `check_overlap_massless_marks_dec12.py` | `5fa638ef5d6a26998096594bd48070293b82b903` |
| `overlap_quadratic_pressure_dec12.md` | `4bc500ff62b9341f393e884095f4fc19c1f15b34` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `overlap_current_transport_dec12.md` | `284a249344bc3ef9cbf03b2f85af7028d4c2b1e7` |
| `overlap_soft_current_dec12.md` | `62f854103a924dd0c56066a5cb54050f36848b5a` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `../overlap_adjoint_20261205/mesoscopic_mass_sector_odds.md` | `f7f89af4de6879d37594cdb74674605d83c59695` |
| `../overlap_adjoint_20261205/running_overlap_spectral_density.md` | `1ba6edf96a2c77fac662c568c6366e9a144f21bf` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |

## Physical tails and moments

In the pure gauge probability the normalized integrand for (2) is $(Z_{\rm g} C_m(u)/Z_m)e^{aH_h}$. At $a=1/16$ the log of its Cauchy–Schwarz bound is at most

$$
 \frac12 C V d_\beta
 +3V\log(1+2^{3/4}e^{-2ah})
 \le C' V(d_\beta+e^{-2ah})
$$

by the second moment in the pressure comparison and (4) of the physical tails proof. The vacuum density is pointwise dominated by the clipped density. The fixed terminal rank contributes only a fixed additive log through $T_b\le C_r C_0(u)$ and the lower terminal mass $2^{-r/2} Z_0$. Dividing it by $V$ absorbs it into $d_\beta$. Jensen therefore bounds the mean of $H_h/V$. A single chosen orientation occupies exactly $V$ faces. In the vacuum the site signs moving the seam preserve this average. In the terminal law the prescribed uniform translation gives the same argument.

For $1<p\le2+\epsilon$ the boundary term is $h^{p-1}\mathbb E_m[X_f\mathbf1_{X_f\ge h}]$. Integrating the remaining first moment against $(p-1)s^{p-2}ds$ from $h$ to $2\beta$ makes the constant part at most $C(2\beta)^{p-1}d_\beta$ including the boundary. For the exponential part one can extract $e^{-ch/2}$ and integrate $s^{p-2}e^{-cs/2}$ over the positive half-line. The constant part has exponent $p-2-\epsilon$. This is zero at $2+\epsilon$ and $-\epsilon$ at $2$. Thus the scaled chords have bounded moment $4+2\epsilon$. Truncating a product of degree $q<4+2\epsilon$ costs $C R^{q-4-2\epsilon}$ on both sides. The bounded Lipschitz theorem applies at arbitrary positions to the distinct faces, grouping any repeated powers. It gives convergence at degree four without claiming convergence at the endpoint.

## Soft spectral term

At $h=\beta^{-1/2}$ the count applies to $|D_m|$ since $|D_m|^2=m^2+(1-m^2)|D|^2\ge |D|^2$. Translation gives $\mathbb E_m L_x\le C(h^4+N^{-4}+\eta/\beta+e^{-cV\eta})\le C'\eta/\beta$. The exceptional integral uses the clipped product at the same mass. At $H=(8/c)\log\beta$ and below, the two weighted means in (5) cost $C(1+H)\eta/\beta$ and $C(1+H)^2\eta/\beta$. On the complementary events use $L_y\le12$. For one list, (1) costs $C(d_\beta+\beta^{-8})$. For two lists the product $Y_xY_y$ is bounded by a constant times the square of the largest face on that event. Sum (3) at $p=2$ over its possible locations to obtain $C(\beta d_\beta+\beta^{-4})$. This covers common leaves and coincident endpoints without any factorization.

The massive soft matrix element costs at most $C m^{-1}\sqrt{Y_x L_x Y_y L_y}$ before averaging. At zero mass the untwisted index is a multiple of four and the chiral nullities are even, so any singularity requires at least four rows for saturation. Two rows give zero on every such field. The coefficient $P_2$ still contains the nonnegative contribution of nullity four. The already proved hard comparison consequently gives $\mathbb E_0 J_x\le C\Delta_\beta$ on the vacuum. Applying Cauchy–Schwarz to the projected inverse and then to the gauge expectation costs

$$
 C\sqrt{\mathbb E_0 J_x}\sqrt{\mathbb E_0(Y_xY_yL_y)}
 \le C\beta^{-\epsilon/2}\sqrt{\Delta_\beta}.
$$

The hard error $h+(1+\log\beta)^2/(\beta h)$ vanishes. The order and minus sign of the positive-exponent two-source term are unchanged. The hypothesis on $P_2/(VP_0)$ makes this soft bound vanish because $\alpha_N$ is bounded and $\eta$ tends to zero.

## Zero and one soft marks

At $m^2=1/V$ a quartet of squared singular value $v$ has two unnormalized alternatives $v$ and $m^2(1-v)$. Summing both on all hard quartets gives precisely $H_m$ relative to their zero-mass product. No soft marks therefore give $p_0 H_m$. One soft mark on invertible fields adds $m^2(v^{-1}-1)$ for the selected quartet. The complex trace counts each quartet four times, so the density becomes $p_0 H_m B$ with the factor $1/(4V)$ in the submission. A field with one zero quartet would instead contribute $m^2 p_2 H_m$ to the unrestricted one-soft event. This explains the invertibility restriction. More zero quartets force multiple marks. The denominator is positive since $H_m\ge1$ and $Z_0>0$.

The energy shell in (7) of the averaged count and the sorted-distance theorem give the squared list distance $C\beta^{-1/3}$ fieldwise. For the cap $\beta^{-1/18}$ the sixth inverse moment is bounded by $C\beta^{1/9}$ by integrating the count. Thus the capped mean difference is $C\beta^{-1/6+1/18}=C\beta^{-1/9}$. The hard uncapping cost is $C(\beta^{-1/9}+\eta/(\beta h^2))$, and deleting the soft slots from the subtraction of one costs $C(h^4+\eta/\beta)$. The log remainder is bounded by $C V m^4 h^{-4}=C\beta^2/V$. All are $O(\eta)$. This derives (7) at the new threshold on the full coupling interval.

On the exception $1\le H_m\le e^{3\beta}$ because $3V$ quartets remain at most. Deleting one quartet from $p_0$ costs at most $u^{-2}C_0(u)$, hence $p_0 B\le3u^{-2}C_0(u)$. The count exception absorbs even $3\beta^2e^{3\beta}$ since $u=\beta^{-1}\le\eta^{1/4}$ and $V\eta$ dominates $\beta$. Thus the hard weight is $e^{\alpha_N+O(\eta)}$ on the common good set, with exponentially small absolute tails in both expectations. The resulting comparison is relative to $O_N$, leaving an additive $e^{-cV\eta}$. Translation multiplies $\mathbb E_0 B$ by four for the site trace in (6). Finally $\mathbb E_0 J_x\le4\mathbb E_0 B/(1-h^2)$ gives the stated replacement.

## Checks executed

All **8,845** submitted assertions passed. My separate exact calculations passed **16,961** assertions.

* **10,256** used generating polynomials on 1,200 rational spectra grouped into 16 weighted ensembles. They tested hard reweighting, soft thresholds including equality, zero through three forced marks, the deleted-quartet bound and the change in the odds on admitting one zero quartet.
* **3,500** used rational orthogonal conjugations of signed spectra, checking the projected inverse and block estimates in both directions including identical endpoints.
* **3,205** checked the layer endpoints, shared-face estimates and rational exponents.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
