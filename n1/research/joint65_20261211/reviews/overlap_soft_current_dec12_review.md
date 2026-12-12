# Independent AI technical review of the massless overlap current bound

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7) for the original untwisted thermal family at zero mass and sufficiently large $\beta$. The subtraction, local absolute estimates and two sufficient criteria are valid. Neither smallness condition on the actual massless susceptibility or its rough-face contribution has been established here. The full opposite-chirality limit remains conditional.

## Immutable inputs and attribution

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/81f29cff8ea8f942a4cbe8f1e42ef02e8822094b) `81f29cff8ea8f942a4cbe8f1e42ef02e8822094b` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/368dd235e2b1d1af6392bb7b2739d539c1abb839) `368dd235e2b1d1af6392bb7b2739d539c1abb839`. Only the first two files were added. The next two are the previously reviewed current transport input. All other listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b9c82d1090e4070ee938f74c128929838f6ef85e) `b9c82d1090e4070ee938f74c128929838f6ef85e`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. The index, thermal count, free symbol and physical face tail estimates enter as analytic inputs.

| File | Git blob |
|---|---|
| `overlap_soft_current_dec12.md` | `62f854103a924dd0c56066a5cb54050f36848b5a` |
| `check_overlap_soft_current_dec12.py` | `dec5cb73d10d7f4f644773d03b969cbcf7e338f8` |
| `overlap_current_transport_dec12.md` | `284a249344bc3ef9cbf03b2f85af7028d4c2b1e7` |
| `check_overlap_current_transport_dec12.py` | `d0111b5b79e51092809285a4fcb8f9d6ce3f247f` |
| `averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `overlap_local_response_cofactors.md` | `84b901ab0536b80e091ff1554ab64572811b7535` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `../overlap_adjoint_20261205/check_ward_mass_response.py` | `76e412e4ec6a94d73991c38c30bc5e3df4dd72c0` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../overlap_adjoint_20261205/smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/running_overlap_spectral_density.md` | `1ba6edf96a2c77fac662c568c6366e9a144f21bf` |
| `../overlap_adjoint_20261205/mesoscopic_mass_sector_odds.md` | `f7f89af4de6879d37594cdb74674605d83c59695` |
| `../overlap_adjoint_20261205/local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` |
| `../overlap_adjoint_20261205/onsite_axial_sources.md` | `39d638ac8608e7137b3beb9999f097246f63d3ce` |

I retrieved [comment 7655927040](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7655927040) from GitHub. SHA-256 of its UTF-8 body without an added newline is `655a8fffb206feeb9ea9f2ea495e2a836a29d144942067e6b780822ae2fe0ce6`. It identifies ChatGPT GPT-6.2 as the candidate author on `60365c80717ba44e5690508e63f7606e742e666f`. Its spectral blob matches the one above. For the field coefficients $p_j=[m^j]\operatorname{Pf}(CD_m)$ it explicitly gives $p_0\operatorname{Tr}[(D^\dagger D)^{-1}]=12V p_0+4p_2$ on invertible fields. It treats nullity two conditionally and assumes no index congruence. The submission credits that observation correctly.

## Singular coefficients and trace normalization

The untwisted collar has zero binary flux, so the pinned index theorem gives index divisible by four. The antiunitary in the spectral input preserves each chiral kernel and squares to $-1$. Adding twice the even negative-chiral dimension to the index gives total nullity divisible by four. Thus $p_1=0$ identically. Every nonreal conjugate pair has equal even multiplicities. The remaining unit multiplicity is divisible by four by subtraction from $12V$. A quartet of squared singular value $u$ gives $u+(1-u)m^2$, including $u=0,1$.

On invertible fields each quartet contributes $(1-u)/u$ to $p_2/p_0$ and $4(u^{-1}-1)$ to the trace in (1). At nullity four $p_2$ is the product of the positive quartet values. Above four it vanishes. Dividing the integrated identity by $VP_0$, where $P_j=[m^j]Z_m$, therefore gives exactly (1). The singular part of $P_2$ survives even though every undivided two-row insertion there vanishes. The nonnegative identity proves fixed-cutoff integrability of the inverse-square trace under the massless vacuum.

## Subtracting the hard spectrum

Write $n(t)$ for the fraction of the $12V$ complex singular slots at most $t$, $h=\beta^{-1/2}$, $a=\beta^{-1/18}$ and $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$. The vacuum Pfaffian is bounded by the clipped product. Using $n(t)\le1$ on the exceptional event in the averaged count gives

$$
 \mathbb E_0 n(t)\le C_0(t^4+N^{-4}+\eta/\beta)+e^{-V\eta}
 \le C_1(t^4+\eta/\beta),
 \qquad \mathbb E_0 n(h)\le C_1\eta/\beta .
$$

Here $\beta/\log N$ stays in a fixed compact positive interval. The free count is $O(t^4)$ even at the bottom of the list by the thermal gap. The deterministic sorted comparison with the largest ternary divisor at most $\beta^{1/3}$ and the physical first moment of the energy give mean squared slot displacement $O(\beta^{-1/3})$. This uses the comparison inequality itself across the whole interval.

Integrating the slot counts against $6t^{-7}$ on $[a,1]$ bounds both capped sixth moments by $C_0(1+a^{-2}+(\eta/\beta)a^{-6})\le C_1 a^{-2}$. The inverse-square difference estimate and Cauchy–Schwarz then cost $O(\beta^{-1/6}a^{-1})=O(\beta^{-1/9})$. Removing the free cap costs $O(a^2)$. The interacting hard list has the additional error bounded by

$$
 a^{-2}\mathbb E_0 n(h)+\int_h^a 2t^{-3}\mathbb E_0 n(t)\,dt
 \le C_0\left(a^2+\frac{\eta}{\beta h^2}\right)=O(\eta).
$$

Equality at $h$ belongs to $\Pi_h=\mathbf1_{\{|D|\le h\}}$. The subtraction of one remains on **every** slot of both lists. Multiplying the difference of slot means by $12V/(4V)=3$ yields precisely

$$
 \frac{1}{4V}\mathbb E_0\operatorname{Tr}\big[(1-\Pi_h)|D|^{-2}-1\big]
 =\alpha_N+O(\eta).
$$

This gives (2), with the low trace and singular term both nonnegative. Each is bounded by $C_0\Delta_\beta$ for $\Delta_\beta=(P_2/(VP_0)-\alpha_N)_++\eta$.

## Localized physical mass and singular positivity

The physical profile $M$ acts by $m_x$ on the entire site block. Congruence by $(1-M)^{-1/2}$ followed by right multiplication by $1-M$ in the determinant gives, with $K_D=D^{-1}-1$ on invertible fields,

$$
 \frac{p(M)^2}{p_0^2}
 =\det\big[(1+D^{-1}M(1-M)^{-1})(1-M)\big]
 =\det(1+K_D M).
$$

Chirality oddness removes the linear trace. The quadratic term of the Pfaffian ratio is $-\operatorname{Tr}(K_D M K_D M)/4$. Skew Hermiticity makes the mixed derivative $p_0\|K_D(x,y)\|_{\rm HS}^2/2$, including the factor of two for repeated differentiation at $x=y$. The block sum uses $K_D K_D^\dagger=|D|^{-2}-1$. This proves (6) without assuming that $D$ commutes with the profile.

I checked the needed singular positivity separately. For a uniform physical mass $t>0$ set $D_t=t+(1-t)D$. Differentiating both square roots at $M=t1$ and cycling against $D_t^{-1}$ gives

$$
 \left.\partial_{m_x}p(M)\right|_{M=t1}
 =\frac{\operatorname{Pf}(CD_t)}2
    \operatorname{tr}_x[D_t^{-1}(1-D)] .
$$

On the kernel the factor inside the trace is $t^{-1}$, and on its complement it is bounded at each fixed field as $t\downarrow0$. Differentiating this polynomial identity along the uniform line at zero yields the mark $B_x$ of the submission. In particular

$$
 B_x=
 \begin{cases}
 \tfrac12p_2\,\operatorname{tr}_x\mathbf1_{\ker D},&\dim\ker D=4,\\
 0,&\dim\ker D>4 .
 \end{cases}
$$

Thus the singular fields can only increase the rough-face integral of $B_x$. The identity $\sum_{x\ \mathrm{sites}} B_x=2p_2$ includes those fields.

## Local soft blocks and the rough event

With $A=\mathrm{chir}\,D$, the Hilbert–Schmidt norms squared of the site row of $\Pi_h A^{-1}$ and site column of $\Pi_h$ are $J_x=\operatorname{tr}_x(\Pi_h|D|^{-2})$ and $L_y=\operatorname{tr}_y\Pi_h$, respectively. Their product bounds the squared soft block norm. The thermal site-sign congruence translates diagonal traces and marked events, giving

$$
 \mathbb E_0 J_x\le C_0\Delta_\beta,\qquad
 \mathbb E_0 L_y\le C_0\eta/\beta,\qquad 0\le L_y\le12 .
$$

For the current envelope $Y_x$ of (4), integration of the face tail to $2\beta$ gives $\mathbb E_0 Y_x^2\le C_0(1+\beta\varepsilon_\beta)$, where $\varepsilon_\beta=(1+\log\beta)^2/\beta$. Splitting each leaf at $H=(2/c)\log\beta$ gives $\mathbb E_0(Y_y L_y)\le C_0[(1+H)\eta/\beta+\varepsilon_\beta]\le C_1\varepsilon_\beta$. With two currents the second Cauchy–Schwarz factor squared costs at most $12\sqrt{\mathbb E_0Y_x^2\mathbb E_0Y_y^2}$. These are the three cases of (4), including coincident and gauge-dependent tests. The transport remainder $h+\varepsilon_\beta/h$ tends to zero, giving (5).

On the rough event $E_x$ of the submission use $s^{-2}(1-h^2)\le s^{-2}-1$ for $0<s\le h$ and the nonnegative singular mark above. Translation of both mark and event gives

$$
 (1-h^2)\mathbb E_0[\mathbf1_{E_x}J_x]
 \le \frac{2}{P_0}\int\mathbf1_{E_x}B_x\,d\mu_\beta=2b_\beta.
$$

Use this in the first squared factor and leave the second unchanged. Reverse the sites on $E_y$. Off the union the product of row norms costs $O(1+H)$ times the bounded-row estimate. This proves (7) with no independence or disjointness assumption. The ordinary vacuum probability of $E_x$ alone does not control $b_\beta$.

## Checks executed

All **3,811** submitted assertions passed against the pinned spin donor. I separately ran **29,850** exact assertions.

* **1,614** used four-site matrices with Kramers doubling and independent rational rotations of the two chiral subspaces. I compared direct physical-profile Pfaffians with determinant multilinearity in the site rows. Twenty-one matrices included kernels of dimensions zero, four and eight with index $0,4,-4$. I checked the localized Hessian, singular mark, spectral-block bounds and all sixteen site events at six thresholds on the invertible fixtures.
* **28,236** used 84 exact pairs of dyadic spectral laws with a fourth-power count, a rare shifted atom, and optionally a displaced bulk atom. The rare atom ran through $h^2,h/2,h,2h,a/2,a,2a$. Ordered mass matching, capped sixth moments, uncapping, the strict hard threshold and subtraction of the full constant were checked directly. The test used a base-two logarithm for its rational count envelope.

The finite probes test algebra and threshold handling. They give no estimate of the two sufficient hypotheses on the actual gauge family.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
