# Independent AI technical review of the overlap pressure integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7). The double integral is absolutely convergent, including at zero mass. The free Gaussian coefficient has the factor $1/(4V^2)$ and both second-variation contributions. The result concerns the original pressure relative to the original pure integral and same-mass free Pfaffian. Its error estimate does not control a mass derivative.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f6a299f7ee20a7e17f70c601d8e456318fc0f54c) `f6a299f7ee20a7e17f70c601d8e456318fc0f54c` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/16ec45c23aa836428c0f20e2c5e948104ce7c4ae) `16ec45c23aa836428c0f20e2c5e948104ce7c4ae`. Only the first two files were added. The third file agrees with the pressure comparison I reviewed separately. The remaining inputs agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. I compared `git ls-tree` with `git hash-object` on each blob relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` |
| `check_overlap_pressure_integral_dec12.py` | `80307908c9034188378694d0a68ce34b2092061e` |
| `overlap_quadratic_pressure_dec12.md` | `4bc500ff62b9341f393e884095f4fc19c1f15b34` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |

## Two variations

In the Wilson matrix at height one the four unit diagonal terms and the negative unit mass leave $3$. The forward edge carries $-P_\mu^-$ and the reverse edge $-P_\mu^+$. For a link with periodic momentum $q$, an incoming thermal wave of momentum $p$ gives outgoing momentum $p'=p+q$. The first forward derivative carries $e^{ip_\mu}L_j$. The reverse derivative carries $-e^{-i(p_\mu+q_\mu)}L_j$ since the marked link is based one step back. For opposite insertions the phase on that link cancels, and the generator squared has the same sign on both hops. This proves (2), keeping the seam. The fundamental logarithm uses $-i\sigma_j=2T_j$. The adjoint action has eigenvalues $0,2i,-2i$, so its quadratic trace is $-8$ per generator.

By the free Wilson square the contour enclosing the positive spectrum can be held fixed through both variations. Differentiation of the contour resolvent gives

$$
 R'=R H'R,\qquad
 R''=R H''R+2R H'R H'R .
$$

The factor of two in the sign cancels the half in the variable part of $A$. The real Gaussian inverse Fourier coefficients contract at $q,-q$ with weight $1/(V\lambda(q))$ including the normalization of the two waves. The constant mode is absent. A self-paired nonzero mode receives exactly this same weight. The second derivative already contains both insertion orders on the one real ray, so the coefficient two in (3) survives the entire periodic sum.

The shifted trace is $F=\tfrac12\log|\det(A-it)|$. Along the real ray its Taylor coefficient of order two is

$$
 \tfrac14\operatorname{Re}\operatorname{Tr}
   (G A''-G A'G A').
$$

Taking the covariance just computed and dividing by the volume yields (4). In particular the minus sign is required by $G'=-G A' G$. The contact term with $W$, the two linear Wilson insertions within the same sign, and the pair from differentiating the logarithm all remain.

## Three poles and the grid comparison

At zero mass the free overlap square is bounded below by $c|p|^2$. Indeed, when the real Wilson numerator is negative, dividing by the Wilson norm raises that numerator, and the free square is at least half the sum of the four $1-\cos p_\mu$. Otherwise it is at least $1/2$. The massive identity $q_m^2=m^2+(1-m^2)q_0^2$ preserves this bound. Thus $G$ costs $C/|p|$ and a first derivative costs $C/|p|^2$, uniformly in both parameters. All projection and vertex derivatives are bounded on the fixed contour.

For fixed $q$ a translation by $q$ preserves the thermal grid and the continuous torus in their respective calculations. The $p$ mean of $|p|^{-2}|p+q|^{-1}$ is bounded by Hölder at exponents $3/2$ and $3$, using the third inverse moment on each translated grid. The reversed product has the same bound. Each third moment is uniformly finite since a ball of radius $s$ has normalized count at most $Cs^4$ down to the first thermal point. In the continuous case integrate the same shell bounds to zero. The remaining $|q|^{-2}$ is integrable on the four-dimensional torus, with the constant mode omitted in the sum. This justifies integration in both $t$ and $m$ through the endpoints.

For $\delta=N^{-1/20}$ the omitted $q$ ball of radius $2\delta$ costs $C\delta^2$. At the $p$ pole the restricted second inverse moment costs $C\delta^2$. Pairing its square root with the unrestricted second inverse moment at $p+q$ costs $C\delta$. The interchange of the two thermal arguments gives the same estimate at the third pole. The diameter bound handles the single-resolvent term. After linear cutoffs the integrand costs $C\delta^{-4}$ and its Lipschitz constant costs $C\delta^{-5}$. Comparing the exact cells with the shifted and periodic samples costs

$$
 C N^{-1}\delta^{-5}=C N^{-3/4}\le C N^{-1/20}.
$$

The periodic zero sample is now zero. This proves (6) without separating coincident poles by a lower bound depending on $q$. In (7) the pressure error after multiplying by $\beta$ costs $C\beta^{-1/100000}$. Both $t=\beta^{-1/1000}$ and $N^{-1/20}$ are absorbed under the fixed positive compact condition on $\beta/\log N$. At $m=1$ every overlap variation vanishes as required.

## Checks executed

All **16,307** submitted assertions passed. My separate exact calculations passed **7,802** assertions.

* **2,756** used the full side-two thermal momentum grid and all nonzero periodic transfers. There are 196 distinct ordered spin computations after grouping equal axis data. The exact arithmetic used the field generated over the rationals by $i,\sqrt5,\sqrt{17},\sqrt{37}$. I independently differentiated the square root through $((H^2)^{1/2})^2=H^2$, then used $(\operatorname{sign} H)(H^2)^{1/2}=H$ for both sign variations. The resulting derivatives agreed with the two- and three-resolvent residues. The direct second variation of $\tfrac14\operatorname{Tr}\log(A^2+t^2)$ agreed with (4) at $(m,t)=(0,0),(0,1/3),(2/5,1/7),(1,1)$. All three integrated terms were separately nonzero in the first three fixtures and zero in the last.
* **4,768** used integer cyclotomic polynomials on sides four and eight to check both Wilson hops, temporal and periodic seams, and opposite-mode covariance including non-self-paired modes.
* **278** checked exact four-dimensional shell and ball counts on both grids at sides two through thirty-two by powers of two.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
