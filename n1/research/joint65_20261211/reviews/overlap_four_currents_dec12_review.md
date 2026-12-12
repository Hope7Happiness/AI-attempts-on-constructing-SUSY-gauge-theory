# Independent AI technical review of the original four-current coefficient

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7) at $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed positive compact interval. The comparison is uniform in the four positions in absolute units, with convergence for $m\beta^{\epsilon/2}\to\infty$. At zero mass it is conditional on $b_0\to0$. The marked formula includes nullity four. No estimate implying the stated zero-mass condition or controlling continuum test rows of growing norm follows.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b9cc7ddd06a9481f6720a9bb77d3bdda101db671) `b9cc7ddd06a9481f6720a9bb77d3bdda101db671` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6d482a8f2d7fd82ed698beda1e1ff538ba65445a) `6d482a8f2d7fd82ed698beda1e1ff538ba65445a`. Only the first two files were added. The next two agree with the separately reviewed parent and [infrared estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/78868f967934a0407dc517ed4331fd2424d14520). All others agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. I compared `git ls-tree` with `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_four_currents_dec12.md` | `76db072f6aa57ef84d36511481959580be62b23d` |
| `check_overlap_four_currents_dec12.py` | `d4e8cf22febeb1bd8eaa2457f037b1b41de4e993` |
| `overlap_massless_marks_dec12.md` | `5d0cf114c43cd71d4a5d0ef555763153b13dc759` |
| `overlap_low_pressure_dec12.md` | `30ce1de85f69981e1420aa98f6262a5bd2394123` |
| `overlap_current_transport_dec12.md` | `284a249344bc3ef9cbf03b2f85af7028d4c2b1e7` |
| `overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/ordered_source_minors.md` | `ad4dc562764f1f00d01a79c71ce5d4ddd291d3f8` |
| `../overlap_adjoint_20261205/ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |

## Mass derivative and marked projector

On invertible fields $[m]p_m=0$ and $[m]D_m^{-1}=D^{-1}-D^{-2}$. The half-overlap circle gives $D^{-1}+(D^{-1})^\dagger=2$. Thus the cofactor combination is

$$
 M=p_0(2D^{-1}-D^{-2}-1)
   =p_0(D^{-1}-1)^\dagger(D^{-1}-1)
   =p_0(|D|^{-2}-1).
$$

The untwisted index and even chiral dimensions force nullity divisible by four. At nullity four $p_m$ starts with $m^2 p_2$, while $D_m^{-1}$ has pole $1/m$ on the kernel and is bounded at each fixed field on the complement. Hence $M=p_2 P_0^{\rm ker}$. At higher nullity $p_m$ has order at least four and the linear cofactor term vanishes. All cases give $M\ge0$ commuting with the massless spectral projection $\Pi_h$.

For the marked law one must count **all** marks. At $m_*^2=1/V$ the unnormalized quartet alternatives are $v$ and $m_*^2(1-v)$. Zero total marks have density $p_0$. On an invertible field the contribution of a single specified mark has density $m_*^2 p_0(v^{-1}-1)$. Summing the corresponding rank-four projectors for $v\le h^2$ gives $m_*^2\Pi_h M$, including a degenerate eigenvalue because the equal coefficients multiply the sum of the projectors. At nullity four the unique forced kernel mark gives $m_*^2p_2 P_0^{\rm ker}$ and all other marks must be absent. At larger nullity the event is empty. Thus the same identity holds everywhere. Translation of the weighted site trace gives $V$ equal integrals with the seam carried by site signs. This cancels $m_*^2$, and the probability of zero total marks is $Z_0/Z_{m_*}$. This proves (4). Leaving hard marks unrestricted here would introduce an extra field-dependent factor.

## Two lines and the singular stratum

The positive fermion exponent gives $-F_iD_m^{-1}C^{-1}F_j^T$ for each ordered line. Four ordered rows give the Pfaffian signs $+,-,+$. The transported $K$ has uniformly bounded site-column Hilbert–Schmidt norm by summing the squared free decay $C(1+d)^{-6}$ in four dimensions. Hence $R=AK-1$ has bounded site-column norm, and the earlier current transport bound applied to the twelve site units yields (5).

At $h=\beta^{-\epsilon/3}$ the count gives $\mathbb E_m L_x\le C(h^4+\eta/\beta)$. For any $T$ in (6) use deterministic boundedness above $H=(8/c)\log\beta$ for the maximal face in either list. The preceding moment theorem at $p=2$ costs $C(\beta^{-\epsilon}+\beta^{-4})$ there. Below threshold the weighted cost is at most $C(1+H)^2\mathbb E_m T$, and $-4\epsilon/3<-\epsilon$. This proves (6) also for repeated positions.

From $R=AK-1$ the difference of the hard line operator and $K$ is $-(1-\Pi_h)A^{-1}R-\Pi_h K$. Its mean square between the two current rows costs $C(h^{-2}+1)\beta^{-\epsilon}\le C'\beta^{-\epsilon/3}$. On the massive soft spectrum the additional square costs $C m^{-2}\beta^{-\epsilon}$. At zero mass on invertible fields the squared soft block is bounded by both $J_x L_y$ and $J_y L_x$. Their geometric mean and Cauchy–Schwarz give the mean square line bound

$$
 C\sqrt{\mathbb E_0(Y_x^2 J_x L_x)\,\mathbb E_0(Y_y^2 J_y L_y)}
 \le C b_0^2/(1-h^2).
$$

Indeed on each soft slot $1-\sigma^2\ge1-h^2$, and (3) also includes a nonnegative singular contribution. The transported terms have bounded second moments by the face moment at $p=2$. Expanding the product with one and two errors and using Cauchy–Schwarz gives the cost in (2) on the invertible locus.

At nullity four split the columns by a unitary basis of the kernel and its orthogonal complement. Congruence of the skew form gives zero blocks on the kernel and a complementary Pfaffian of modulus $p_2$. The four rows must supply the full kernel determinant, bounded by the product of their restricted norms. Each squared norm is at most $C Y_x l_x$. Hölder at four in the measure $p_2\,d\mu_\beta/Z_0$ on this stratum uses $Y_x^2 l_x^2\le Y_x^2 L_x l_x$. Each fourth-power integral is bounded by $C b_0^2$ from (3), so the contribution costs $C b_0^2$. This is an undivided estimate on a vacuum-null set. More than four zero modes give zero by saturation.

## Joint clover comparison

Each transported line has second-moment norm bounded by $C(1+d)^{-3}$. Discarding a pairing with either distance above $D_0$ therefore costs $C(1+D_0)^{-3}$ on each side. For the other terms each individual pair of clovers can be rebased in a patch of bounded diameter. The separation between the two patches remains arbitrary. The factor $1/8$ of the clover, the generator $-i\sigma_j/2$ and $1/g=\sqrt\beta/2$ produce the exact vector $\sqrt\beta$ times the average of the four imaginary face vectors.

The product of the two color dots is invariant under an independent rotation of each whole pair. Radial truncation preserves this property. Translate both lists by the same site. A partition boundary loses at most $C_{D_0}V/\ell$ translates, and a bad volume $v_{\rm bad}$ loses at most $C_{D_0}v_{\rm bad}$. Each face is repeated a bounded number of times among translates even when the two lists overlap. In a retained patch the common frame rotation drops out, and each scaled face differs from its linear curl by $C_{D_0}/\ell$. The sum of the retained bounded Lipschitz tests has Lipschitz constant $C_{D_0,R_0}\sqrt V$ in the projected normals. Thus the centered Gaussian log cost is $CVs^2$. Using the **same** normals in both projections gives a mean substitution cost $CV/\sqrt\ell$ by the squared Hilbert–Schmidt bound $CV/\ell$ and bounded incidence. This handles a face repeated across the two patches without resampling it.

At $s=\pm\sqrt\eta$ the bad-volume factors are absorbed in the open-box comparison. The fieldwise clipped bound and the original denominator cost $CV(1+\log\beta)^2/\beta\le C'V\eta$ on the energy shell. The pure tail absorbs the bounded tilt outside it. Jensen in the positive normalized law yields the claimed $O(\sqrt\eta)$ at fixed diameter and radial cutoff. The omitted fourth moment costs $C R_0^{-2\epsilon}$ on both sides. Taking the lattice limit first, then removing the radial cutoff and the distance cutoff, gives uniform absolute convergence of the transported part. All three positive Gaussian pairings remain for each signed fermion pairing. In particular cross correlations survive even at identical clovers.

## Checks executed

All **8,321** submitted assertions passed. My independent exact calculations passed **1,534** assertions.

* **357** used 18 rational 24-coordinate algebraic overlap examples, with non-diagonal spectral projectors, degenerate quartets, both signs of index four, neutral nullity four, larger kernels and invertible matrices. They tested the marked projector, the local weight and translation factor, and direct Pfaffians augmented by four ordered rows. Nonzero kernel determinants occurred in all nine nullity-four examples. These are algebraic checks with general site rows, without any claim of positive gauge probability.
* **1,173** used exact periodic lattice Green functions on sides four, six and eight. Applying the adjoint curl to the clover weights gave the covariance through the scalar Green function. I evaluated the fourth moments independently by rational triangular factorization and polynomial integration, including singular covariance, repeated leaves, common translations and separated pairs. All 324 evaluations of the two color dots agreed with the shared Gaussian formula.
* **4** checked the count, hard and soft powers and truncation exponent.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
