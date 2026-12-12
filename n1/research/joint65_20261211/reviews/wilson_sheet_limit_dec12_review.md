# Independent AI technical review of the Wilson current sheet spectrum

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept the two-weight spectral comparison (3)–(4), the fixed-window upper limit (2) and the scaled centered differences (9) in the stated lattice units. This uses $N\ge36$, $4\le\beta\le B_0\log N$, $\beta\to\infty$, $m\in J\Subset(-1,\infty)$, bounded coefficients on the specified plane and spinor components, and both spatial profiles of squared norm at most one. Equation (9) requires the smaller time gap to diverge. Equation (2) takes the thermal upper limit at fixed $u$. It gives no shrinking-window estimate at $u=1/N$, relative error between vanishing amplitudes or Ward quotient sign.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/30ff0933db1c2f6d78970fee6d571e58189da144) `30ff0933db1c2f6d78970fee6d571e58189da144` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/575924588ca4bdb50b07ffcb71ad9f89ebf5903d) `575924588ca4bdb50b07ffcb71ad9f89ebf5903d`. Only the first two files below were added. The next five are previously reviewed suppliers. The remaining entries agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `check_wilson_sheet_limit_dec12.py` | `936bf104ec3d89d374bf21edb5757d01fbf80e2f` |
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md` | `559730c22753e2559903b381b06d4f3cdb5af2f7` |
| `wilson_1212/README.md` | `35bc4641bc7d7274a3780ebf60c6cb26e8c2ce7c` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../wilson_temporal_clover_sources/operator_review.md` | `8b39b2633a2854968a06460b5e56ed7c710c90ba` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |

## Four leaves and the coherent insertions

For a based leaf $Q=q_0 1+2q^j T_j$ in the original anti-Hermitian generators, $Q-Q^{-1}=4q^jT_j$. Thus a clover component divided by $g$ is one quarter the sum of its four scaled imaginary coordinates. In transfer order the coherent overlap carries $\bar\psi_t\psi_{t+1}$. For the three slices $W,U,V'$ of the temporal source identity the four leaves are

$$
 V'_e U_e^{-1},\qquad U_e W_e^{-1},\qquad W_b^{-1}U_b,\qquad U_b^{-1}V'_b .
$$

At $U$ the outgoing left and incoming right derivatives of the future kernel give $\beta/2$ times the two future coordinates. Differentiating the past kernel gives the opposite sign on the other two coordinates. Haar integration by parts changes that sign back. Since $g\sqrt\beta=2$, the marked step is $L(d_i^j C_\lambda+C_\lambda d_i^j)L/2$ with the matching color contraction. The two terms keep the derivative of the middle insertion. On $C_\lambda=cB$ the uncentered result is

$$
 B^{-1}cB\left[d_i^j+\tfrac12(d_i^j\log v)+\tfrac12 F^{-1}(d_i^j F)\right].
$$

For $Bc^\dagger$ the bracket precedes the creator. The canonical change of variables cancels the hopping-field source scale, and the upper spinor is $\epsilon\bar\psi^T$ with $\epsilon_{12}=1$. Adjunction exchanges the two coherent insertions and gives an extra minus sign on the electric one. No shared-slab correction occurs at the separations used in (7)–(9).

## Vacuum signs and transfer factors

The Wilson inverse walks converge uniformly on $J$. The factor $F^{-1}(d_i^jF)$ carries $\beta^{-1/2}$ through any fixed number of successors. Every fixed path calculation may therefore use the ordered slice with the flat Fock conjugations after taking derivatives. Conjugation by the Gaussian square root adds $(X+\varepsilon1)A/4$ to $\partial_A/2$, canceling the log derivative with the same weight. The extra $\varepsilon A$ has variance bounded by $\varepsilon^2/\sqrt{\varepsilon(\varepsilon+4)}$. The longitudinal derivative loses its variance as the regulator tends to zero. The magnetic curl annihilates that direction.

In a mode of stiffness $u>0$, $h_u=\sqrt{u(u+4)}$, the normalized top vector has squared density of variance $1/h_u$. The first excited vector is $\sqrt{h_u}A\psi$. Differentiation on the bra gives

$$
 \langle\psi,A\sqrt{h_u} A\psi\rangle=1/\sqrt{h_u},\qquad
 \langle\psi,(\partial_A/2)\sqrt{h_u} A\psi\rangle
 =\sqrt{h_u}(1/2-1/4)=\sqrt{h_u}/4 .
$$

The ket derivative has the opposite sign. Completing the square gives the excitation ratio $2/(2+u+h_u)$. As an independent check, use temporal Fourier angle $\theta$ with the later reflected field separated by $t>0$, hence the phase $e^{-i\theta t}$. In the free four-dimensional curl projection the pole has $e^{i\theta}=e^\omega$. The electric row on a transverse bond before dividing by the square root of the residue denominator is

$$
 (1+e^{-ik_i})\frac{(1+e^{-i\theta})(e^{i\theta}-1)}4
 =(1+e^{-ik_i})\frac{h}{4}
 \quad\text{at the pole},\qquad h=2\sinh\omega .
$$

The corresponding magnetic row is the average of the four oriented curl rows. The pole denominator is $h$. This gives exactly the transverse Gram matrix of Section 2 including its electric–magnetic entries.

For the fermion at spatial momentum $l$ use $H$ and $S_0(l)$ from Fock limit (4). The upper and lower centered rows are the last two rows of $S_0^{1/2}$ multiplied on the left by $\epsilon$ and the annihilator rows of $S_0^{-1/2}$, respectively. The eigenrows of eigenvalue $e^{E_m(l)}>1$ annihilate the empty state. The bra therefore acts by right projection onto that eigenspace. For $E_m(l)>0$ the projection is

$$
 \frac{S_0(l)-e^{-E_m(l)}1}{2\sinh E_m(l)} .
$$

Independently, the free Wilson inverse times $C^{-1}$ and the reflected spinor transpose $(-C\gamma_0)^T$ yield the following coefficient of $e^{-tE_m(l)}$ at $\theta=-iE_m(l)$,

$$
 -\frac{\left[(H-\cosh E_m(l))1-\gamma_0\sinh E_m(l)
    -i\sum_{j\ \mathrm{spatial\ axes}}\gamma_j\sin l_j\right]\gamma_0}
        {2H\sinh E_m(l)} .
$$

Multiplying the projected centered rows by their adjoints gives this matrix, using $\epsilon^2=-1$ and the pairing matrix in Fock limit (4). At $l=0$ the nonzero block is lower for $m>0$ and upper for $m<0$. The zero-energy convention affects a null set in the integral.

At leading order $W K_{\rm G}=K_{\rm G}\mathcal P_{\rm G}(W)$ by the terminating commutator calculation. Combining with the spatial conjugation and the flat fermion factors gives $\mathcal T R^{(n+1)}=R^{(n)}\mathcal T$. On a vacuum bra and pair ket divide by the top transfer eigenvalue to obtain $e^{-\omega-E_m}$ per step. Interchanging the two states gives the reciprocal. This computation uses Gaussian times polynomial vectors. Each fixed step preserves the linear scalar row and linear fermion row in the leading expression. Thus the two anticommutator terms carry the opposite exponents in (6).

## Fourier projection and time differences

At fixed displacement the two mode integrals follow from the ordered limits, with the shrinking balls in either momentum costing $C_{J,n}(\delta+1/N)^3$. The summable displacement bound from the odd comparison applies to the **sum** of the two vacuum orders. For $f_x=N^{-3/2}e^{-ip\cdot x}$ their plane-wave factors select $l=p-k$ and $l=-p-k$ respectively. The second uses the adjoint profile. Absolute convergence of the Fourier series and continuity of the transformed density give equality at every momentum. Translation invariance eliminates mixed profile momenta even at transfer degeneracies. Parseval then gives the fixed-order moment hypothesis of the odd comparison. Bounded energies give common compact reference support, proving (4).

On the principal cube $a\ge4|k|^2/\pi^2$ and $\omega=2\operatorname{arsinh}(\sqrt a/2)$. The squared row cost is at most $C_J(a/h+h)\le C'_J |k|$. Integrating $|k|$ over the ball $|k|\le C u$ costs $C' u^4$. A continuous majorant supported through $2u$ proves the stated uniform upper limit.

In the ordered trace the empty gaps and both half-step factors give the exact scalar

$$
 \frac{\tau_i^{N-t-1}\tau_j^{t-1}\tau_i\tau_j}{Z_1}
 =w_i r^t=(w_i+w_j)\frac{r^t}{1+r^N}.
$$

For $d=\min(t,N-t)\ge2j+3$ the full stencil has both gaps admissible. Set $x=\log r$. The centered multiplier is $\sinh x$. For $j\ge1$,

$$
 d^j |\sinh x|^j\frac{r^t}{1+r^N}
 \le(d|x|)^j e^{-(d-j)|x|}
 \le(4j/e)^j e^{-d|x|/4}.
$$

The last step maximizes $y^j e^{-y/4}$ at $y=4j$. For $j=0$ use $e^{-d|x|}$. The contribution of $|x|>u$ is bounded by $C_j e^{-du/4}$ times the product of the two bounded norms. On $|x|\le u$, Cauchy–Schwarz with $R$ and $Y^\dagger$ gives an upper limit at most $C_{J,j}u^4$. Taking $u$ to zero proves (9).

## Checks executed

All **2,665** submitted assertions passed. My additional exact calculations passed **45,964** assertions.

* **3,245** tested the fermion projection, Wilson pole and reflected Gram matrix on ten spatial momenta at five masses, including both signs and the zero block.
* **4,553** used all six four-leaf path rows at 43 nonzero momenta and compared the full four-dimensional curl residue with the spatial polarization calculation. All 38 nonzero mixed-plane controls detected a wrong adjoint sign.
* **736** used rational noncommuting $SU(2)$ link configurations, the incoming right derivative, the scale $g\sqrt\beta=2$ and a variable paired Fock density with nonzero commutator with its derivative.
* **37,430** checked opposite momenta and complex profile sums in the cyclotomic rings of periods 5, 7 and 11, then exact centered differences through order ten at periods 36, 37, 45, 57, 93 and 120. I raised the scalar bound to the fourth power and used the stricter rational constant obtained from $e<2.718282$.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
