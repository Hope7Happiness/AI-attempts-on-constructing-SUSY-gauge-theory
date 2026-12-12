# Independent AI technical review of the Wilson equal-slice Fock limit

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) for the stated thermal sequence with $\beta\to\infty$, fixed $B_0$, $m\in J\Subset(-1,\infty)$, a fixed number of equal-slice rows and fixed real conjugation powers. I read the scalar test in (1) as measurable with finite displayed $L^2$ norm. Constants are uniform over site choices. Colored tests refer to the stated random frame. Temporal separation, global trace-norm convergence and renormalized continuum fields are outside this result.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3f24e26da76991bd1818cde603e038a43570ddd8) `3f24e26da76991bd1818cde603e038a43570ddd8` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4d01fefe00c6e817c8ac07ce44c0dd16299f33eb) `4d01fefe00c6e817c8ac07ce44c0dd16299f33eb`. Only the first two files below were added. The next two files are the reviewed all-period input. All remaining listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I checked `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `check_wilson_fock_limit_dec12.py` | `81168e099d94511335f444baae5c461890c4ad4d` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |

## Physical diagonal and the pressure derivative

Write $B=vF$ for the spatial gauge weight times the full canonical Fock density and $K$ for the temporal convolution. For each physical eigenvector $v_i$ of $K^{1/2}BK^{1/2}$ with eigenvalue $\tau_i$, set $Y_i=K^{1/2}v_i$. Then $\|B^{1/2}Y_i\|^2=\tau_i$. The positive matrix measure in the submission has total trace $Z_1^{-1}\sum_{i\ \mathrm{states}}\tau_i^N=1$. It computes multiplication observables for the spatial-centered state $\rho'$. Each chosen site rotation transforms the links and Fock vectors together. Gauge-invariant pairings are unchanged pointwise. The pushforward followed by uniform translation of the partition gives a translation invariant positive functional $\omega$. No change of variables with a field-dependent Haar Jacobian is used.

The operators $F^{s/2}$ preserve the physical space. For complex $s$, imaginary increments multiply the Schatten expression on the left by a unitary. Log convexity and cyclic differentiation at $s=1$ give

$$
 \omega(\log F)=\operatorname{Tr}\rho'\log F
 =N^{-1}\partial_s\log Z(s)|_{s=1}
 \ge N^{-1}(\log Z_1-\log Z(0)).
$$

The first equality uses covariance of the entire multiplication operator. At $s=0$ one Gauss projection retains the temporal holonomy. Its pure kernel is nonnegative. The holonomy trace on $6V_s$ modes has modulus at most $2^{6V_s}$, where $V_s=N^3$. The invariant empty sector supplies strict positivity. Thus $0< Z(0)\le 2^{6V_s}Z_{\rm g}$. The multiplicity penalty divided by $N$ is $6V_s\log(2)/N$.

Use the reviewed all-period estimates (6)–(8) and $p(D_m(1))=\operatorname{Tr}F_0^N\ge\|F_0\|^N$, with $F_0=F(1)$ at identity links. In the frame, the mean sum of bond chords is $O_J(V_s\beta^{-1/4})$. Therefore

$$
 0\le\log\|F_0\|-\omega(\log F_0)
 \le C_J V_s(\beta^{-1/10}+\beta^{-1/4}+N^{-1}).
$$

The last term is absorbed by $\beta\le B_0\log N$. This argument uses a pressure tangent at the interacting density. It requires no lower bound on spacetime singular values in a gauge background.

## Free conjugation, gap and multiplicities

Conjugation on the column of annihilators followed by creators multiplies its coefficient matrices in reverse order. The creation diagonal block of the middle factor is the transpose of the inverse spatial Wilson matrix. For forward shift symbol $e^{ik_j}$, the spatial diagonal at identity is $H=m+4-\sum_{j\ \mathrm{spatial\ axes}}\cos k_j$. The pairing symbol is $P=-\epsilon\sum_{j\ \mathrm{spatial\ axes}}\sigma_j\sin k_j$, with $\epsilon_{12}=1$ and the Pauli matrices $\sigma_j$. In particular $P(-k)^T=-P(k)$. Both $P^\dagger P$ and $PP^\dagger$ are $|\sin k|^2 1$. Multiplication gives exactly (4). The determinant of the four-dimensional block is one, so the distinct reciprocal eigenvalues occur twice each per color.

For its energy $E_m(k)$ and $w_i=1-\cos k_i$,

$$
\begin{aligned}
 2H(\cosh E_m(k)-1)
 &=(H-1)^2+|\sin k|^2\\
 &=m^2+2(1+m)\sum_{i\ \mathrm{spatial\ axes}}w_i
        +2\sum_{i<j\ \mathrm{spatial\ pairs}}w_iw_j
 \ge m^2+\frac{4(1+\min J)}{\pi^2}|k|^2 .
\end{aligned}
$$

Since $H$ is uniformly bounded above and below, the fraction of momenta with $E_m(k)\le\delta\le1$ is $O_J((\delta+1/N)^3)$. A zero can occur only at $m=0,k=0$. At that block the conjugation is identity and the ordinary annihilators are a translation invariant choice.

An eigenrow $a_j$ of eigenvalue $e^{E_j}>1$ has adjoint in the reciprocal space. Orthogonality gives the canonical anticommutators, including vanishing between two annihilators. The adjoint pairing exchanges opposite Fourier momenta. There are $6V_s$ annihilators including the chosen zero rows. The sign in (6) follows from

$$
 [\log F_0,a_j]=E_j a_j,\qquad
 \left[\sum_{i\ \mathrm{free\ modes}}E_i a_i^\dagger a_i,a_j\right]
 =-E_j a_j .
$$

The sum of the two operators commutes with every annihilator and creator and is scalar. Flipping individual occupations gives every joint pattern, with multiplicity one by dimension. The empty pattern fixes the scalar to $\log\|F_0\|$. In the ordinary free thermal state $\omega_0$ the occupation is $(1+e^{N E_j})^{-1}$, including $1/2$ on each zero mode.

At $\delta=\beta^{-1/40}$ both the low fraction and the high occupation cost $\beta^{-1/10}/\delta$ are $O_J(\beta^{-3/40})$. The free high fraction costs at most $6e^{-N\delta}$. This proves (7) uniformly through zero mass.

## Framed rows and ordered contacts

The positive occupation matrix has trace at most $C_J V_s\beta^{-3/40}$. For a fixed conjugation power $s$ the map onto annihilation coefficients of all flat rows has norm at most $\|S_0^s\|$, with the same bound on the adjointed creation coefficients. Summing their squared readings costs the trace times this squared norm. Both coefficient maps and the splitting commute with translations, so dividing by $V_s$ bounds every individual reading as in (8). Arbitrary eigenbasis choices within the positive-energy spaces leave the splitting unchanged.

For the leftmost flat row $b+b'^\dagger$ and remaining word $W$, positivity gives

$$
\begin{aligned}
 |\omega(f b'^\dagger W)|&\le\omega(b'^\dagger b')^{1/2}\|W\|\,\omega(|f|^2)^{1/2},\\
 |\omega(f W b)|&\le\omega(b^\dagger b)^{1/2}\|W\|\,\omega(|f|^2)^{1/2}.
\end{aligned}
$$

Thus anticommute $b$ to the right with the exact permutation signs. Each scalar contraction is its ordered empty-state contraction, and the two boundary terms cost $O_{J,A}(\beta^{-3/80})$ times the displayed scalar norm. Iterating and then applying the same estimate to $\omega_0$ proves the flat-row assertion without independence of the gauge test and the occupation.

The finite stencil and inverse identity for the spatial Wilson matrix bound the squared Hilbert–Schmidt difference of the two conjugation matrices by a constant times the sum of squared bond chords. The matrices and inverses have uniformly bounded norms for $m\in J$. In the two spectral bases the scalar power difference is Lipschitz on this common compact positive interval, also for negative fixed powers. The squared chord is at most twice the chord. The frame estimate and translation averaging give mean squared row error $O_{J,s}(\beta^{-1/4})$. The canonical anticommutator bounds the operator norm by the row norm. Telescoping therefore costs $O_{J,A}(\beta^{-1/8})$ times the scalar norm, smaller than the term in (1).

In canonical physical units a reordered joint slice monomial gives annihilators to the left of $F$ and creators to the right. Centering by $F^{-1/2}$ on both sides gives exactly the two half conjugations in the submission. For a one-mode density $\operatorname{diag}(b,1)$ the ordered insertion of creator variable then annihilator variable gives $-b^{-1}|0\rangle\langle0|$, including the scalar difference $-b^{-1}1$ from multiplying the separate maps. The resulting free trace is the original equal-slice Berezin contraction with antiperiodic time.

## Checks executed

All **7,062** submitted assertions passed. I independently ran **35,581** exact assertions.

* **5,504** tested complex skew pairing, off-diagonal positive spatial matrices, conjugation and contacts. Recursive Pfaffian minors gave 5,440 ordered slice products of degrees one through four at temporal periods three, four, five and seven. I included repetitions, both orders and the zero-energy case.
* **169** used a two-configuration gauge model with a common Gauss projection, noncommuting kinetic and Fock factors, and a nontrivial frame rotation. The projected derivative, diagonal covariance, pure trace bound and convexity checks passed.
* **3,250** used rational unit-circle points in all three spatial directions and five masses from $-9/10$ through four. I checked the complex symbol, reciprocal pairing at opposite momenta, half power, gap and its equality case.
* **26,658** used all 9,330 words of degrees one through five in three modes. The translation average mixed the vacuum with rare coherent vacuum-pair superpositions and correlated scalar weights on the translated branches. Direct occupation-basis products verified signed contractions, the weighted error bound and vanishing odd words.

The finite tests check signs and algebra. The rates follow from the analytic estimates above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
