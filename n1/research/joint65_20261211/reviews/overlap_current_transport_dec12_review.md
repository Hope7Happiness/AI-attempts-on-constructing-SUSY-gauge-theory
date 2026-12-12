# Independent AI technical review of overlap current transport

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(10) in the original untwisted thermal family for sufficiently large $\beta$, with $\beta/\log N$ in the stated compact positive interval. The error is absolute, including coincidences, both relative chiralities and arbitrary lattice separations. Equation (2) gives convergence when $m/\varepsilon_\beta\to\infty$, where $\varepsilon_\beta=(1+\log\beta)^2/\beta$. Equation (3) retains a signed low-spectrum term at zero mass. Its vanishing, a relative large-distance estimate, higher singular insertions and a renormalized continuum current remain open here.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/368dd235e2b1d1af6392bb7b2739d539c1abb839) `368dd235e2b1d1af6392bb7b2739d539c1abb839` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8006c7b7c4eead04351542e97c9c6fb4880eeac8) `8006c7b7c4eead04351542e97c9c6fb4880eeac8`. The first two files below are the only additions. All remaining listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b9c82d1090e4070ee938f74c128929838f6ef85e) `b9c82d1090e4070ee938f74c128929838f6ef85e`. Paths are relative to `n1/research/joint65_20261211/`. I compared `git ls-tree` with `git hash-object`. I use the pinned spectral, index, thermal tail, contour and polarized gauge estimates as inputs.

| File | Git blob |
|---|---|
| `overlap_current_transport_dec12.md` | `284a249344bc3ef9cbf03b2f85af7028d4c2b1e7` |
| `check_overlap_current_transport_dec12.py` | `d0111b5b79e51092809285a4fcb8f9d6ce3f247f` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `signed_clover_contact_dec12.md` | `f566f9ef90c558fc077c7107b8b479861d59cf65` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `../overlap_adjoint_20261205/check_ward_mass_response.py` | `76e412e4ec6a94d73991c38c30bc5e3df4dd72c0` |
| `../overlap_adjoint_20261205/ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/chiral_supercurrent_contact.md` | `390a645bc9854d92fbb273236efeeeacede9a281` |

## Ordered coefficient and nullity

For the positive exponent with charge form $C=\mathrm{spinJ}^{-1}\mathrm{chir}$, inserting coordinates $i<j$ in that order, with numbering starting at one, gives $(-1)^{i+j-3}$ times the Pfaffian deleting the two coordinates. This is the derivative of the Pfaffian with respect to the independent upper entry of $CD_m$. Antisymmetry gives the negative inverse entry. With the tested current rows $F_x,F_y$ of §1, $A=\mathrm{chir}\,D_m$, $u=F_x^\dagger$ and $v=\mathrm{chir}\,C^{-1}F_y^T$,

$$
 -p_m F_x(CD_m)^{-1}F_y^T
 =-p_m F_x A^{-1}\mathrm{chir}\,C^{-1}F_y^T
 =-p_m\langle u,A^{-1}v\rangle .
$$

The second row has an ordinary transpose. At zero mass the antiunitary acts within each chiral kernel and squares to $-1$. Twice the negative chiral dimension is therefore divisible by four. Adding the untwisted index gives total nullity divisible by four. A nonzero kernel kills the undivided coefficient of two rows. On invertible fields $p_0\|D^{-1}\|$ omits the least of the singular skew pairs from their product and is bounded by one. This gives absolute integrability at fixed cutoff, also with spectral projections and finite current rows. No interpolation across a singular background is involved.

## Correlated curvature at a column base

The free inverse bound follows at fixed cutoff by taking the imaginary regulator to zero on the antiperiodic thermal grid. The uniform $r^{-3}$ bound, $r=1+d(z,y)$ in periodic graph distance, is summable after squaring in four dimensions. The row norm squared is bounded by a fixed multiple of the sum of the scaled face deficits $X_f$ from (6). This proves the first estimate in (5), including the transported column $K$.

In the frame of the column based at $y$ each adjacent step requires at most $r$ interchanges for $d(z,y)\le N/3$. The union over the eight hops preserves linear growth, with multiplicities. Unitary telescoping, squared Cauchy–Schwarz and the bounded adjoint chord give (7). For $H=(2/c)\log\beta$ the part $X_f\ge H$ in $\mathbb E_m[(1+X_f)b_y(z)^2]$ costs $O(\varepsilon_\beta)$ by chord saturation. For each swap face $p$ on the complementary part, (6) gives

$$
\begin{aligned}
 \mathbb E_m[(1+X_f)X_p\mathbf1_{\{X_f<H,\ X_p\ge H\}}]
 &\le C_0(1+H)(\varepsilon_\beta+\beta^{-2}),\\
 \mathbb E_m[X_p^2\mathbf1_{\{X_p<H\}}]
 &\le\int_0^H\mathbb E_m[X_p\mathbf1_{\{X_p\ge t\}}]\,dt
 \le C_0(1+H\varepsilon_\beta).
\end{aligned}
$$

Truncated Cauchy–Schwarz bounds the remaining product uniformly even if $p=f$. Multiplication by $r/\beta$ and the number of swaps costs $O(r^2/\beta)$. The independent bound from the chord and first moment is $O(1)$. Their minimum gives (8). Using the full second moment before saturation would lose this estimate.

For $R=AK-1$ the cutoff commutator has squared column cost $O(N^4 N^{-8})$ plus exponential tails. In the other term the two Wilson contour resolvents enclose one changed hop. Their exponential decay absorbs the polynomial loss moving the free inverse bound to $z$. In the weighted square of the resulting convolution, $1+d(z',y)\le r(1+d(z,z'))$ transfers (8) to $z$, with the square of $1+d(z,z')$ still exponentially summable. Sites beyond $N/3$ in the convolution cost an exponential for $d(z,y)\le N/4$. Outside $N/4$ the cutoff support itself is separated. The shell sum left over besides $O(\varepsilon_\beta)$ is bounded by

$$
 \frac{C_0}{\beta}\sum_{\substack{1\le r\le\sqrt\beta\\\mathrm{distance\ shells}}}\frac1r+
 C_0\sum_{\substack{r>\sqrt\beta\\\mathrm{distance\ shells}}}r^{-3}
 \le C_1(1+\log\beta)/\beta .
$$

This proves (5) for both endpoint columns under the actual joint law.

## Residual order and sign of the subtraction

Direct expansion with Hermitian $A$ gives

$$
 R^\dagger A^{-1}R=K^\dagger AK-K^\dagger-K+A^{-1},
 \qquad K^\dagger R=K^\dagger AK-K^\dagger .
$$

Thus the two errors from (9) have absolute means bounded by $C_0\sqrt{\varepsilon_\beta}$ and $C_0\varepsilon_\beta/m$ for $m>0$. Above the threshold $h$ the latter bound uses $h$ in the denominator. For $\Pi_h=\mathbf1_{\{|A|\le h\}}$ the ordered coefficient has low part

$$
 -R^\dagger A^{-1}\Pi_h R
 =-\Pi_h A^{-1}\Pi_h+K^\dagger\Pi_h+\Pi_h K-K^\dagger A\Pi_h K .
$$

The last term costs $O(h)$. The middle two cost $O(h+\sqrt{\varepsilon_\beta})$ by $\Pi_h v=A\Pi_h Kv-\Pi_h Rv$ and the same relation for $u$. Twice $\sqrt{\varepsilon_\beta}$ is at most $h+\varepsilon_\beta/h$. These absolute estimates allow a bounded gauge spectator throughout, retaining the field-dependent leading term.

## Plane orientation, spin and uniformity

In the specified color basis $U_f-U_f^{-1}$ has components $4\boldsymbol q_f$. Multiplying by $1/8$ and $1/g$ gives $\sqrt\beta\,\boldsymbol q_f/4$ per positive leaf. The adjoint $g_y(x)^*$ in $K$ sends the second color to the first base. Moving it across the real dot product transports the first clover by $g_y(x)$ to the second base. Polarization of the quadratic patch law gives $3w_{p,x}Pw_{q,y}^T$ for the two clovers. If the same face occurs along different stems, each bounded word cancels its own stem at linear order and the bounded overlap estimate counts both occurrences. The sign of a seam crossing stays in the free spin inverse. Translating the vacuum gives a site-sign congruence of determinant one.

For each fixed radius there are finitely many displacements, so the polarized error is uniform there in mass and location. Outside radius $R_0$ each leading expression is bounded by $C_0(1+R_0)^{-3}$ using the endpoint second moments, orthogonal transport and $\|P\|\le1$. Taking the cutoff limit first and then $R_0\to\infty$ proves uniformity without a growing patch estimate.

With $\Gamma_{p\mu}=\gamma^{ij}\gamma_\mu$ for $p=(i,j)$, $C^{-1}\Gamma_{p\nu}^T=\gamma_\nu\gamma^{ij}C^{-1}$. Each current flips chirality. At $m=0$, $D^{-1}-1$ anticommutes with chirality, leaving the exact same-output-chirality contact and a propagating opposite-output channel. At $m=1$ reflection makes the coincident curl covariance diagonal in planes. The diagonal limit is the integral $I$ of the cited contact proof. The six-plane spin sum is $2\gamma_\mu\gamma_\nu-8\delta_{\mu\nu}1$ before multiplication by $-3I$ and $C^{-1}$, giving the stated $24I$ projector.

## Checks executed

I replayed the submitted checker with its pinned spin donor. All **4,646** assertions passed. My separate exact calculations passed **2,255** assertions.

* **927** used the antiperiodic four-site time shift at masses $0,1/19,1/2,1$. Direct Pfaffian recursion on all 480 deleted pairs tested the ordered sign. Weighted six-plane current matrices checked transposed exchange, the seam, both chiralities and endpoint contacts. Singular fixtures of nullities two, four and eight showed precisely the two-row saturation distinction.
* **988** used complex rational Householder rotations, nonsymmetric column matrices, thresholds at and between singular values, vector bounds, and a deliberate wrong residual order which failed in all twelve matrix cases. Seven dyadic couplings also tested a rare face of value $\beta/2^{16}$ repeated at every swap and at the base, with probability chosen so its first-moment contribution was $(1+\log_2\beta)^2/\beta$. The second moment grows while the saturated estimate and dyadic shell bounds held.
* **340** used all 256 momenta of the periodic $4^4$ curl projection. The four-leaf covariance at coincidence was $21/256$ times the six-plane identity. At displacement $(1,1,0,0)$ its $(1,3),(2,3)$ entry was $-49/2560$. Pairing these and axial displacements with the separate temporal spin test checked exchange and both opposite blocks. The contact sum passed in every spin direction pair.

These finite probes test signs and algebra. The uniform estimates above use the stated thermal inputs.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
