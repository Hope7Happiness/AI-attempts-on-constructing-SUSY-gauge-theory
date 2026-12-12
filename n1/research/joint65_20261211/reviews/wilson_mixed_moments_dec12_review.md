# Independent AI technical review of the mixed angular and magnetic moments

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(10) for the stated fixed orders and spatial paths with the stated summable coefficient bounds. The thermal average uses physical external states and unrestricted intermediate states. The decay exponent may decrease under multiplication and conjugation. Uniform control of growing derivative orders or of a continuum-rescaled current remains outside these estimates.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e8d2073ff18278934a85d0e9449c417afd1ec9a) `3e8d2073ff18278934a85d0e9449c417afd1ec9a` has sole [parent and input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b9c82d1090e4070ee938f74c128929838f6ef85e) `b9c82d1090e4070ee938f74c128929838f6ef85e`. The first two files are its only additions. Every other listed blob agrees with that input main. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. I use the preceding Wilson transfer, canonical source map and thermal tail theorems as inputs.

| File | Git blob |
|---|---|
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `check_wilson_mixed_moments_dec12.py` | `76d2ccf0891f53f83f187eca2002cd4d58dbb593` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_physical_flux_current/README.md` | `c2a84bc917f15cd111be9e6de3195f445fdcfe12` |
| `../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md` | `dcd0d43e7e1cd4db97a6b1d91143fac2a4424d17` |
| `../wilson_temporal_clover_sources/chessboard_review.md` | `ef236c2a48934eee5ab0c626a53b3e62c9bc5ff0` |
| `../wilson_spin_winding/operator_review.md` | `2880005bec5bd35c38bcb65a043be021f2619e9f` |

## Transfer and domains

The negative Majorana exponent, division by $\operatorname{Pf}(C)$ and ordinary thermal trace keep the original antiperiodic time spin and temporal holonomy. The canonical density differs from the coherent hopping density by the gauge-independent factor $(2\kappa)^{-6V_s}$, where $V_s$ is the spatial site count. This factor stays in the transfer and cancels in relative derivatives and similarities. The one-particle spatial Wilson matrix has spectrum in $[1+m,7+m]$. On a compact $J\subset(-1,\infty)$ this gives the uniform row bounds used here.

At fixed cutoff $B$ and its half powers in both directions are smooth bounded multipliers by compactness and strict positivity. The one-bond kinetic multiplier $2e^{-\beta} I_{l+1}(\beta)/\beta$ is positive. The power series for the modified Bessel function bounds it at fixed $\beta$ by a constant times $(\beta/2)^l/(l+1)!$. The square root, after any fixed polynomial in the label and its multiplicity, is still summable. Tensoring finitely many bonds and the finite Fock factor proves the smoothing and trace-class assertions. Both factors commute with the Gauss projector and remain injective with dense range on its range. Thus $Gv_i/\sqrt{\tau_i}$ is a complete spatial-centered physical eigenbasis. No inverse of the compact kinetic convolution is needed.

All differential identities can first be read on smooth vectors in the unrestricted Hilbert space. Smoothing gives smooth physical eigenvectors. For a fixed differential word $W$, the operator $B^{1/2} W K^{1/2}$ is Hilbert–Schmidt at fixed cutoff. This bounds the absolute quadratic sums in (1) after multiplication by $\|T\|^{N-1}/Z_1$ and justifies the mixed sums by Cauchy–Schwarz. Neither this preliminary estimate nor the norm of $B^{-1/2}$ at fixed cutoff is used as a uniform bound.

## Relative differentiation and the two endpoints

Take $d=D/\sqrt\beta$ with constant real coefficients as in section 2. The imaginary part of a fundamental face quaternion has squared length $E_f(2-E_f)$. A differentiated half trace therefore costs $C\sqrt{E_f}$ at first order. Higher fixed orders cost constants. In the enlarged list this gives $|dM|\le C$ and $|d\log v|\le CM$, with higher derivatives of $\log v$ bounded by $C_j\beta^{1-j/2}$ for $j\ge2$.

Differentiation of the coherent exponential inserts bounded sums of pairs supported on the marked hops. The degree is at most twice the derivative order. The complete polynomial goes through the source map once, preserving all contacts. The canonical Gram bound applies before Gauss restriction to each such relative matrix. Together with the scalar Leibniz rule and $M\ge1$ this proves (3), including mixed orders.

For $8\mid N$, $4\le\beta\le B_0\log N$, the inherited exponential tails are on precisely the two required slices. Their high-label extension to $J$ uses the two-row estimate during partial hop deletion, where the shifts stay contractions and the spatial matrix still has lower bound $1+m$. The detached multiplicity and boundary argument retains the same local spin bound two. Spatial repetitions in $M^{2n}$ cost at most a fixed list factor. On a tuple of electric labels, the angular generators have norm at most $l_e/2$ and preserve the tuple. For $l\le\beta$ one has $l\log(1+l/\beta)\ge l^2/(2\beta)$. For $l>\beta$ the lower bound is $l\log2$. These inequalities give (4) for each fixed order, including repeated links.

## Interpolation and the highest derivative

In $I_a$ use $p=n-a$. Moving one skew derivative across the Haar pairing puts $M^{p+1}$ and $M^{p-1}$ on the two outer derivative orders. The differentiated coefficient satisfies
$$
 \|B^{-1/2}d(M^{2p}B)B^{-1/2}\|
 \le 2p M^{2p-1}|dM|+C M^{2p+1}\le C_n M^{2p+1}.
$$
Its weights split as $M^{p+1} M^p$. Consequently
$$
 I_a\le\sqrt{I_{a-1}I_{a+1}}+C_n\sqrt{I_{a-1} I_a}
 \quad\Longrightarrow\quad
 I_a\le t I_{a+1}+(t^{-1}+C_n^2) I_{a-1}
$$
for every $t>0$. At step $a$ use the preceding one-step bound for $I_{a-1}$ with coefficient $1/[2(t^{-1}+C_n^2)]$ on $I_a$. Absorbing gives coefficient $2t$ on $I_{a+1}$. Iteration from $a=1$ proves (5).

An independent expansion of (6) gives
$$
 c_{na}=-\frac{n}{2n-a}\binom{2n-a}{a},\qquad 0\le a<n .
$$
These coefficients follow from the recurrence for $x^{2n}+y^{2n}$ with $(x-y)^2$ and $xy$ as variables. Left and right multiplication by the same $d$ commute on the common domain. Central convolution commutes with $d$ on the unrestricted space. Thus $\operatorname{ad}_d^j T=K^{1/2}(d^j B)K^{1/2}$ with coefficient derivatives only. After the factor $(-1)^n$ the middle diagonal is $\|B^{1/2}d^n Y_i\|^2$ and each pure endpoint diagonal is $\tau_i\|d^n v_i\|^2$. The $a$th remaining contribution has modulus bounded using (3) with $j=2(n-a)$. Its sum costs $C_n I_a$. Taking the coefficient in (5) sufficiently small absorbs half of $I_n$. For $n=1$ only the already bounded $I_0$ enters, and for $n=0$ the normalized value is one.

Polarization uses the Hilbert norm $\mathcal I^{1/2}$ of the family of vectors in (1). One may scale all subset sums by $1/a$ before polarization to keep coefficients bounded even for repeated derivatives. A common enlarged face list works for every term. Interchanging neighbors gives zero or a signed single scaled derivative times $\beta^{-1/2}$. Ordered products follow by induction at the same magnetic exponent and division by $a!$.

## Path expansions and adjoints

A positive-order hit on $\sqrt\beta(U_f-1)$ costs at most a fixed constant. At most $C_j(1+h)^j$ terms occur for $j$ hits on a path. Unitary products remain intact between the fixed number of marks. Move $B^{1/2}$ through canonical factors using the uniform half similarities. The remaining $p$ unhit faces cost at most $C_p M^p$, and (2) bounds the rightmost ordered derivatives. The triangle inequality gives (7), including the tail after absorbing a fixed polynomial into a smaller positive decay rate. At fixed cutoff this argument for every additional fixed derivative gives smooth coefficient sums.

The identity (8) follows by the product rule. The scalar derivative uses only incident transported imaginary face components. For the other term the joint insertion rule puts annihilators to the left of $F$ and creators to its right. Left multiplication by $F^{-1}$ requires its inverse conjugation on the first group. The source block inverse keeps the order of the pairing matrices, the spatial inverse and its transpose. Each walk length $j$ in (9) costs at most
$$
 \frac{1}{m+4}\left(\frac{3}{m+4}\right)^j
$$
per specified row, since the six hops carry intact color rotations. The ratio is uniformly below one on $J$. Fixed products convolve the length bounds and preserve exponential summability with some positive rate. This also controls the scalar contacts and coefficients in the formal adjoints.

On smooth vectors $\mathcal X^\dagger=B^{1/2}(B^{-1}W^\dagger B)B^{-1/2}$. In the spatial-centered eigenbasis,
$$
 \mathcal X\,\frac{Gv_i}{\sqrt{\tau_i}}
       = \frac{B^{1/2} W Y_i}{\sqrt{\tau_i}} .
$$
This proves the first quadratic trace in (10) by (1). Applying the same equality to the displayed adjoint proves the second. Open color components are read componentwise with the stated bounded finite sums. The unprojected products telescope on smooth vectors. The normalized single trace of $G^\dagger\mathcal X G$ against $T^{N-1}$ is bounded in modulus by $\mathcal I(W)^{1/2}$ since $\mathcal I(1)=1$.

## Finite attacks

The pinned checker passed **822** exact assertions. Independent fixtures passed **918** additional assertions.

* **254** used two quaternion blocks with left and right generators, a nontrivial physical projection, positive noncommuting spatial and kinetic factors and period eight. I tested the diagonal identity through order eight, the commutator, adjoint and trace identities, and polarization with repeated labels. Inserting the physical projection between derivatives changed the first-order answer in all four tested directions.
* **392** used exact Haar moments of unit quaternions, four angular vector fields, $M^2=5-4x_0$ for real quaternion coordinate $x_0$, and a positive two-by-two polynomial weight. The integration-by-parts identity, both mixed terms and the Young bounds held through total order six.
* **162** used a three-mode Fock density built from complementary minors and complex skew pairing. Direct first and second derivatives agreed with the joint coherent insertions, including coincident terms. Both conjugation orders and the relative derivative in (8) agreed. Multiplying the individual first insertions instead changed the quadratic coefficient.
* **110** used noncommuting orthogonal hops, complete walk enumeration through length five and exact inverse remainders through length twelve at four masses including $-7/8$.

These fixtures test the algebra, Haar identities and domain-sensitive ordering. The uniform estimates use the analytic argument and inherited thermal tails.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
