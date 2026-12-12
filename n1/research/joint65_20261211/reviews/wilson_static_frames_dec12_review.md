# Independent AI technical review of the Wilson static-sector comparison

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana, C14 with C18 and current interfaces.

Operator Li Botao. Derivation by OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(9) for $N\ge8$, integer thermal period $M\ge3$, $\beta\ge4$, real $m$ in a fixed compact interval $J\subset(-1,\infty)$, and the bounded charges, cluster diameters and even cluster parities of the proof. The operator norm version of (1) follows at fixed spatial lattice. The local-word statement requires the stated bounded polynomial data and temporal support condition.

## Immutable inputs

I checked [the submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/79465371a5d961a3e1645a9cab0297e2ad1f219a) `79465371a5d961a3e1645a9cab0297e2ad1f219a` against its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d59f7ea738c37cbe26752c930706c735d6f50430) `d59f7ea738c37cbe26752c930706c735d6f50430`, with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/596e349550ee9921d83db491597bdb181b0ce8cb) `596e349550ee9921d83db491597bdb181b0ce8cb`. Only the first two files below were added at the reviewed commit. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `check_wilson_static_frames_dec12.py` | `024a65cb64cbceec4ac3e9f3d986a8c127a0a2a7` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../wilson_physical_flux_current/ward_sectors_review.md` | `3bd2083dad01695b7132085f25759913261e3f6e` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_physical_flux_current/tube_review.md` | `39562850c9a70b24a20c7101b7ab32d0d982f7fc` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../wilson_physical_flux_current/ward_compression_review.md` | `ce7cc7dca69524f6664e6298ec2a5f0a76ea1c13` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

The transfer copy matches [the historical source](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md) at `dca73e7869c364b5a1a712f1da1ce65a6974ef6a`.

## Sector units and the colored trace

The parity paths and tile singlets give a nonempty invariant space. The kinetic multipliers are strictly positive and $B$ is positive invertible at fixed cutoff, so each sector partition is positive. The use of the parent concerns its extension of screening to $J$. That argument needs neither equal spatial and temporal periods nor the logarithmic trajectory. The relative derivative bound for cutting a bond is $12/(1+m)$ from six unit pairs, also after tensoring with the static identity. In the comparison of a charged sector to itself, all static legs stay in the exterior. The interior spin ceiling rises from two by at most the total static spin. The boundary charge bound, parity replacement and first suitable boundary argument then give (24) and (29) of screening in that sector's own partition units.

Below $A\beta$ the Casimir costs at most $A\beta(A\beta+2)/4$. Above it the kinetic cost is at least $c l\log(1+l/\beta)$, making the weighted tail summable. For the high projection $Q_e$ on one link,

$$
 \|GQ_e\|_{2M}^2=\|Q_eT_RQ_e\|_M
 =\|T_R^{1/2}Q_e T_R^{1/2}\|_M .
$$

The last equality uses the two products of the same operator and its adjoint. Screening (29) controls this repeated norm. Increasing $A$ makes the exponential rate in (3) arbitrarily large with a fixed prefactor. Projection order followed by congruence and the triangle inequality allows a bounded list of links.

The full multiplication derivatives of $B$ include the twice differentiated fermion action and the square of its first derivative. The joint coherent map bounds both by the two- and four-row estimates. The scalar weight contributes at most $C\beta^j$ at order $j=1,2$. For a single colored skew derivative $D$ one has

$$
 [D,[D,\mathcal T]]
 =D^2\mathcal T+\mathcal T D^2+2D^\dagger\mathcal T D
 =K^{1/2}(D^2B)K^{1/2}.
$$

Evaluating on a physical eigenvector $v_j$ of eigenvalue $\tau_j$ gives

$$
 \langle Dv_j,\mathcal T Dv_j\rangle
 =\tau_j\|Dv_j\|^2+
 \tfrac12\langle K^{1/2}v_j,(D^2B)K^{1/2}v_j\rangle .
$$

This proves the sign and factor in (4) without commuting $P$ through $D$. The middle $\mathcal T$ acts on the full space. At fixed cutoff $D^r K^{1/2}$ is trace class for every finite $r$ by the Bessel decay and polynomial label multiplicities. The positive-eigenvalue vectors are in the required derivative domains. The first term sums with weights $\tau_j^{M-1}$ to at most $Z\mathbb E_R[l(l+2)]/4$. The absolute sum of the second is at most $C_J\beta^2 Z$ by relative form order. For the density series the differentiated-vector terms have integrated absolute sum bounded by twice the square root of $Z$ times the square root of the trace in (4). Both sums have vanishing tails. Including $DB$ proves $L^1$ convergence with derivative and (2).

## Small strips and the equivariant rows

After conditioning on the other links the direction $u$ can be fixed measurably. Left and right multiplication and inversion preserve the round metric, so the private-link coordinate obeys $|\nabla f|^2=1-f^2$ and $\Delta f=-3f$. The generators in (2) have round length $1/2$. The clipped integration by parts is valid on almost every fiber by the $L^1$ derivative estimate. The two clip levels have zero Haar measure. The absolute bound after integrating the other links is $h(3+2\sum_{j\ \mathrm{axes}}\|D_jw\|_1)$, where $D_j$ uses the generator $-i\sigma_j/2$. No uniform estimate on a conditional normalization is required.

For $h=c/\beta$ the finite union of failure events has probability at most $1/2$ for small $c$. Each dual row of $F^{-1}$ has length at most $1/h$, so the least singular value of $F$ is at least $h/\sqrt3$. This works even with overlapping frames. Under a site rotation, transport from a charged site to the base acquires the base action on the left and the inverse site action on the right. The integer spin-$j$ embedding into $j$ adjoints intertwines the base action. Each transformed $F^\dagger$ cancels one copy of it, giving $f_i(U^\gamma)R(\gamma)=f_i(U)$ exactly. Keeping multiplicity spaces orthogonal preserves the floor in every summand. Since $h^2/3<1$ and the sum of the selected spins is at most $s$, the worst floor is $(h^2/3)^s$. The reverse row sum is its fiber trace and has at least the same floor.

## Kinetic ratios and powers

The bounded paths and fixed spins give finite link degrees. A multiplication of degree $d$ changes a link label by at most $d$. The half-convolution ratio is $\sqrt{\lambda_l/\lambda_{l'}}$. For $l'\le l$ it is at most one. For increasing labels use the product of at most $d$ adjacent bounds $1+2(l+d+2)/\beta$ before the square root. Since $l\le\lceil A\beta\rceil$, the block row and column sums are bounded independently of the other links. Those other multipliers cancel on finite harmonic sums. The bounded extension gives the factorization

$$
 fG_{\rm in}P_L
 =G_{\rm out}\left(K_{\rm out}^{-1/2} f K_{\rm in}^{1/2}P_L\right).
$$

This uses the intertwining of $B^{1/2}$ on the two spaces. Splitting the positive product through $P_L$ and $1-P_L$ gives (8). Hölder against $(T'_{\rm in})^{M-1}$ then yields, after summing over rows,

$$
 \tfrac12(h^2/3)^s
 \le C_A\frac{\|T'_{\rm out}\|_M}{\|T'_{\rm in}\|_M}
       +C e^{-b\beta}.
$$

First choose $b$ to absorb the last term uniformly for $\beta\ge4$, then choose $A$. The low-label constant $C_A$ may increase freely. Using both directions proves exactly the powers $\beta^{\pm 2s}$. Sending $M$ to infinity at fixed spatial lattice gives the largest-eigenvalue comparison.

## Joint words and finite evidence

Averaging each local polynomial gives invariant site tensors. Central signs on one side of a cut, with a second cut outside that word, enforce even doubled-spin sum per word there. All repeated temporal matrices on one transition enter the same Haar projector, using the dual and reversed indices for backward occurrences. All Grassmann rows of one slice enter one ordered Berezin polynomial with the permutation and thermal seam signs retained. The resulting rectangular maps intertwine the site actions. Each half step contributes $\|G_{R_t}\|_{2M}=\|T_{R_t}\|_M^{1/2}$. There are two such factors per transition. Unmarked neutral steps cancel in the physical normalization and the fixed number of surviving constants costs no factor growing with the period. This gives (9), including contacts. For the shortest periods the current may be expanded into individual gauge-invariant clover leaves with temporal extent at most one.

I piped the pinned checker through `python3 -I -B -`. Its 34,227 assertions passed. I also ran 7,906 independent exact checks.

* **171 colored checks.** A singlet projector on two spin halves with an additional two-dimensional multiplicity space gave the explicit triplet term in all 36 cases. Projecting the intermediate vector back to the singlet erased the positive term in every case.
* **120 sphere checks.** Exact clipped integration by parts and total divergence for weights $(1+t f)^{2k}$ used four clip widths, three coefficients and five degrees under the round marginal.
* **161 frame checks.** Two transported fundamental legs, their singlet and triplet decomposition, dual and coincident actions, reverse rows and all 120 nonempty principal minors of eight Gram differences passed.
* **36 Haar checks.** Ten patterns of two to four fundamental or dual matrices gave orthogonal invariant projectors of ranks one, zero and two at degrees two, three and four. Separate averaging missed the joint projector in all six degree-four cases.
* **168 ordered coefficients.** Direct Berezin minors on paired two-mode histories matched the whole coherent rows at periods three and five, two masses and two holonomies. The fixtures included coincident and repeated rows, adjacent slices and seam crossings. There were 150 nonzero coefficients.
* **7,250 Bessel checks.** Positive series through order 64 with a geometric bound on the rest certified monotonicity, adjacent ratios and both directions of the finite bands at $\beta=4,5,8,13,24$.

These finite tests check algebra and normalization. The proof excludes widely separated odd clusters from the uniform diameter claim. Growing charge strings, physical engineering powers, renormalization and Ward cancellation remain open. No positivity of a spacetime Pfaffian is assumed.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
