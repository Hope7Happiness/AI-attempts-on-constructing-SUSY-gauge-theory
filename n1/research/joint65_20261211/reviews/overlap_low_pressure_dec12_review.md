# Independent AI technical review of overlap infrared pressure subtraction

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(8) in the stated original pure probability, with (1) holding simultaneously on $0\le m\le1$ at $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval. The error compares the clipped product and the shifted trace after subtracting each free value at the same mass. It does not bound the change of the free determinant itself by the claimed small error. The patch moment bound is for each prescribed test and supports the stated finite or polynomial unions.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/78868f967934a0407dc517ed4331fd2424d14520) `78868f967934a0407dc517ed4331fd2424d14520` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5e004b513c8b770cb243f12080a55533bebfed5e) `5e004b513c8b770cb243f12080a55533bebfed5e`. Only the first two files below were added. The third is the previously reviewed large-frame theorem. All remaining entries agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_low_pressure_dec12.md` | `30ce1de85f69981e1420aa98f6262a5bd2394123` |
| `check_overlap_low_pressure_dec12.py` | `56924ef8db89a9ddd96ca0e977e481984cbf90af` |
| `overlap_large_frames_dec12.md` | `2329ed4ed2b03197588092f2a03a57d37b38b7fb` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `signed_clover_contact_dec12.md` | `f566f9ef90c558fc077c7107b8b479861d59cf65` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |

## Growing patches and the pure exceptional set

A cut hits the bounding box of a marked patch with probability at most $Cl/\ell$ over translations. Dividing both the quadratic and its Gaussian centering by the same retained fraction restores the exact sum before Jensen. A given face appears at most $C l^4$ times. The retained quadratic matrix on the joint face space therefore has operator norm at most $C M$, $M=a l^4$. Its uncentered absolute tilt is bounded by $C|z|M\beta E_{\rm box}$, so the open bad-box comparison still retains three quarters of the action.

On good boxes the frame rotation at each base cancels by invariance of its quadratic test. The face expansion and rebasing cost $C\sqrt\beta D_0^2(1+l)\le Cl/\ell$ per scaled entry. Cauchy–Schwarz over the patch arrays bounds the quadratic tilt error by $C|z|M(l/\ell)(v+\|w\|^2)$. In the precision loss,

$$
 2|z|Ml/\ell\le z^2M^2+l^2/\ell^2\le z^2M^2+1/\ell .
$$

The enlarged Gaussian is on the open curl range. Its linear log-moment term is the trace of the compressed quadratic matrix times the adjusted variance and $z$. Its higher orders cost at most $C v z^2 M^2$. Deleting crossing rows changes the periodic curl by rank at most $CV/\ell$. The common internal row map is onto the direct sum of the open curl ranges, since assignments on internal edges extend to periodic ones. This gives the stated trace norm bound on projection differences. The retained Gaussian centerings thus cancel the linear term up to $C V |z|M(\delta+1/\ell)$. Jensen bounds the centered enlarged integral below by the reference mass times $e^{-Cv}$ uniformly for large $\beta$. This allows the bad-box term to be absorbed by choosing the fixed energy threshold large enough. Restoring the pure partition proves (2).

For the singular count I checked the pure exponential moment in Section 3 of the averaged curvature proof before any density change. The log cost is $CV\eta$ for each partition. Exponential Markov and $\log V=o(V\eta)$ permit all translated partitions at once. The form and heat bounds there then give the full complex count through every threshold. The term $N^{-4}$ is absorbed by $\eta/\beta$. Monotonicity in $m$ gives the same event throughout the interval. In the rough-face moment the threshold $\beta^{1/5000}$ gives $e^{-\beta^{1/5000}/8}\le C\eta$ eventually, and the zero threshold gives the energy shell.

## Strips and the two residual norms

In a strip the ordered face product must retain the conjugations along the long side. Its linear imaginary sum has test norm at most $R$ and three-color Gaussian mean at most $3R$. Applying (2) costs $C_B R^5\sqrt\eta$ per site, bounded by $C_B R$. If the small-face chord sum is larger than the rough sum, the quadratic product remainder gives $C a_1^2$. In the other case the linear bound gives $C a_2$. Translated incidence and Cauchy–Schwarz thus add at most

$$
 C_B V\big(R^4\beta^{-2+1/2500}+R^2\eta/\beta\big)
 \le C'_B VR/\beta .
$$

At fixed displacement, each changed hop involves at most three strips. For $r\ge R$ split them into at most $C r/R$ pieces. Every piece has squared sum at most $C_B VR/\beta$ by (4). Cauchy–Schwarz costs one further factor $C r/R$, giving (5). The return-frame error still uses the earlier $r^4$ bound.

For $r\ge2R$, any changed hop starting within distance $R-1$ of the column base incurs exponential decay over at least $r/2$ in the contour estimate. Elsewhere (5) supplies the gain. In the one-hop squared cost the shell sum is bounded by

$$
 \frac{C_B V}{\beta R}\sum_{r\ge2R\ \mathrm{shells}}
        \frac{(1+sr)^{-2k}}{r}
 \le \frac{C'_B V}{\beta R}(1+\log\beta).
$$

Short blocks may be divided in proportion to their two positive majorants. The smooth part has row and column sums bounded by $C R^2\beta^{-1/2+1/10000}$, giving the Schur bound. The rough squared cost is at most $C_B V\eta(1+\log R)/\beta$. The annular commutator adds bounded squared cost. This proves both residual norm bounds.

In the trace pairing the free factors are color scalars. For a real orthogonal hop the trace of its difference from identity is minus half its squared Hilbert–Schmidt chord. The remaining product with the return-frame error gains $R^{-1/2}$ by Cauchy–Schwarz. The two-hop term gains $R^{-1}$, with the contour distance through the second hop sufficient if either starts close to the base. The trace shell factor $r^6 g_s(r)^2=(1+sr)^{-2k}$ sums to at most $C R$ on short shells and $C/s$ on long ones. The commutator contribution $C/s$ is absorbed because $V/\beta$ dominates $\sqrt R$.

## Integration and multiplicity

The count gives $\|G\|_1\le C_B V$ since $\eta/(\beta s)\le\eta$. From $(A-is)K=1+L$ one obtains

$$
 G=K-KL+GL^2,\qquad L^2-L_1^2=L_2L+L_1L_2 .
$$

Both identities preserve order and allow singular $K$. The diagonal of $K$ is free. The short quadratic term costs $\|G\|_1\|L_1\|^2$. The remaining quadratic term costs at most $s^{-1}\|L_2\|_{\rm HS}(\|L\|_{\rm HS}+\|L_1\|_{\rm HS})$. Integrating $\tfrac12\operatorname{Im}\operatorname{Tr}(G-G_{\rm f})$ from $u$ to $t$ gives the three powers in (8). After factoring $V/\beta$ these are $-19/20000$, $-3/5000$ and $-1/40000$. The last retains enough margin for both logarithms at the target $-1/100000$.

One quarter of the full trace of $\log\max(A^2,u^2)$ is $\log C_m(u)$. At a zero slot the difference from the shifted log is zero. Integrating the count on $[u,1]$ against $2u^2v^{-3}dv$ and adding the endpoint contribution gives $C_B V(u^2+\eta/\beta)$. The free inverse-square sum costs $CV$ by the thermal count. This proves the claimed subtraction with all slots included and no lower bound on an interacting singular value.

## Checks executed

All **5,816** submitted assertions passed. My separate exact calculations passed **14,396** assertions.

* **1,986** used periodic and open four-dimensional curl matrices on sides $(2,2,2,2)$ and $(3,2,2,2)$. They tested ranges, rank loss, Gaussian compressions and translated retention for patch sizes varying with the site.
* **7,764** used noncommuting rational quaternion strips, both rough and smooth chords, translated incidence, segmented products and adjoint color traces.
* **336** used complex Hermitian systems with an exact kernel, inverse-order controls, the two-norm split, shifted derivatives and all-slot clipping costs.
* **4,310** checked piece counts, distant-hop separation, precision losses and the exponents.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
