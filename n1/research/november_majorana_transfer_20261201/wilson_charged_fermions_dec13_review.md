# Independent technical review of conditional Wilson fermion contractions

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and the two integer midpoint placements within their stated scope. No blocking, major or minor error found.** The inverse-density bound retains the full Fock dimension and the signed partition. The local estimate includes the zero block, coincident scalar terms and arbitrary square-integrable scalar spectators in the translated tree frame.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` | `1657ca141448994c46040807f3aa255dc951718a` |
| Sole direct parent | `6554b1f9bf7bc32f518f14969bc923be7bdf8526` | `75ef4955cb3e90dc47ed7a088d7e337f3f82e81a` |
| Charged fermions | `3880a04997dd5595c34efccc9684b27e5aebaf99` | `0bda2e7802c5203e06c4589de28e8423bc000bf5` |

The input main has parents `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` and `607a242bd5ef199f061b32c87722b5e0e9a057b8`. The reviewed revision descends from input main. Its sole-parent diff adds exactly the two reviewed files. All six direct pins agree with the parent. Except for charged tails, the direct suppliers also agree with input main.

| Proof, direct suppliers and checkers relative to `n1/research/november_majorana_transfer_20261201` | Git blob | SHA-256 |
|---|---|---|
| `wilson_charged_fermions_dec13.md` | `a4fcdda233a77c6d923fda73f188f38baf9b7250` | `08da6fa0a79a18c717fb46def3e8d84ee500fd84bc9f684e47883c471c3071aa` |
| `check_wilson_charged_fermions_dec13.py` | `20825ec8197b584d0476de57ac7e490583982c5a` | `3dd5e2372707afeffa41b3a1db9efc7b10260cfa2f13564d8e80b7f459d9766c` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `check_wilson_charged_tails_dec13.py` | `45553eea330af61bfcaef273601b3e4e0bbf9fe3` | `9b32826ba6eff6ad916fed8d28ea9e7d32b197da026c88c5c54a93bb1c276d57` |
| `../joint65_20261211/wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `../joint65_20261211/check_wilson_fock_limit_dec12.py` | `81168e099d94511335f444baae5c461890c4ad4d` | `4469c9d2e828b2dac928a62ccb0078473505f2f13f079fa5cd71fb4100d65622` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` | `b0dc687b8ba6bc0489baea243d90371ab95b58bbcc9953efb758b5e336a89d67` |
| `check_wilson_compact_pressure_dec12.py` | `1c78fb74d24a802d688e0911c70f0270b19212ef` | `252863e4ccb43193f2e1b177aba32609c4a7622067d407927ae6cfeb339c9d1c` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `../joint65_20261211/check_joint_pressure_integral_dec12.py` | `f88a44bdf296480fe656a80fccf2b5f16eb6b58b` | `e18a9cc15b9b9dc185eb1aefce90e2b2b35af0c05e382b73538b5a05cab66af8` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` | `0cafd469138652299021950663506ecf7763b14c527b0cd6fa04e1c5731b692c` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |

| Additional threshold, placement and canonical inputs relative to the same directory | Git blob | SHA-256 |
|---|---|---|
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` | `cbf0c38fe30cd76992379b48b78b6184f609a34e619b64411173796644d6ab72` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/check_wilson_sheet_rosters_dec12.py` | `1407033673e5a7d50054a32c88b2593b7888f91d` | `71f565c3a3fd59fdb20e4df44c582ccd83871fbdd9e4c73de201fac092182edb` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `../joint65_20261211/check_wilson_sheet_limit_dec12.py` | `936bf104ec3d89d374bf21edb5757d01fbf80e2f` | `130353b62d4c3bc4b9ec84df367d9ab1ff8886fff46c81bf23249b005b6e9dee` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |
| `../team_20261124/c14/canonical_source_metric_20261125/verify_transfer_car.py` | `176aec802f64ad0558debf3880ee862143e80fb6` | `1686c2f58b6ce2276e8645c6537955051f26940d3c595bfa9d1b5fbdfb2b314f` |
| `../team_20261124/c14/canonical_source_metric_20261125/verify_transfer_complex.py` | `bd89b8afd066d950e423d9e7ff4f4eaaee3b7939` | `0386c8a99abe9ba36b069920ecf03713a8ae126ad5f47807c0cc620551f2f37c` |

## Charged columns and the inverse tilt in (2)

Use $V_s=N^3$, $V=N^4$, $|m|\le1/2592$ and $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval. The results apply eventually along this family. Retain periodic spatial spin and gauge links, antiperiodic spin time, the physical Gauss projection, temporal holonomy and signed thermal partition $Z_N$.

For the canonical Fock density $F=F_m^{\rm can}$, spatial gauge weight $v$ and temporal convolution $K$, put $B=vF$, $T'=B^{1/2}KB^{1/2}$ and $\rho'=(T')^N/Z_N$. Here $v$ denotes the weight only in the transfer formulas. For the charged potential column $\Psi$, the state $\omega_\Psi$ uses $\Psi(U)\Psi(U)^\dagger dU/\|\Psi\|_2^2$ with full right indices contracted, product Haar measure and Hilbert–Schmidt norm. The tree-frame average rotates the links and Fock vectors together.

Charged tails (3) gives

$$
 \|(\rho')^{-1/(2N)}\Psi\|_q\le C\|\Psi\|_2,\qquad
 q=\frac{2N}{N-1}.
$$

I checked the scale of this input. On a fixed interior arc the two positive powers around the full current sheet retain exponents at least $2/N$ after removing a sufficiently small fixed power $a>0$ on the left, also for the adjoint. Sheet rosters (6) applies. The threshold lower bound survives bounded real shifts by its fixed exponential moment estimate. For interval columns supported on a fixed compact energy range, the shift multiplier $e^{-r E_{ij}}$ for bounded $r$ preserves the lower bound up to a fixed factor and the interval multiplier still costs at most $C e^{CN}$ in variation. Parity commutes with the density. With the stated lower bound $\|\Psi\|_2^2\ge e^{-C_0N}$ where required, the interpolation parameter $\theta=1/(2Na)$ satisfies

$$
 (1-\theta)/2+\theta(1/2-a)=1/q,\qquad
 (C e^{CN}/\|\Psi\|_2)^\theta\le C' .
$$

This controls the inverse power on the column. For bounded positive $W$ preserving the physical space, Schatten Hölder with $1/(2N)+1/q=1/2$ then gives

$$
 \omega_\Psi(W)
 =\frac{\|W^{1/2}\Psi\|_2^2}{\|\Psi\|_2^2}
 \le C\left[\frac{\operatorname{Tr}_{\rm phys}
         [(W^{1/2}T'W^{1/2})^N]}{Z_N}\right]^{1/N}.
$$

At each fixed cutoff $F$ is continuous, gauge covariant, positive and invertible on the compact spatial link space. The multiplier $W=F^{-1}$ is bounded there, with no need for a volume-independent bound on its norm. Since the spatial gauge weight is scalar,

$$
 F^{-1/2}T'F^{-1/2}
 =F^{-1/2}(vF)^{1/2}K(vF)^{1/2}F^{-1/2}
 =v^{1/2}K v^{1/2}\otimes1 .
$$

No inverse crosses $K$. The equality restricts to the same invariant subspace. In the thermal trace, retain one Gauss average at the seam. The pure gauge integrand with the holonomy is pointwise nonnegative, and the Fock factor is the trace of a unitary on all $2^{6V_s}$ states. Thus the numerator is at most $2^{6V_s} Z_{\rm g}$ with $Z_{\rm g}$ the original pure integral. The right spectator dimension has already disappeared in the Schatten norm estimate.

For $F_0=F(1)$ the identity-link Pfaffian is $\operatorname{Tr}F_0^N$. Compact pressure (1) applies on the entire mass cap. The Wilson integral $a(m)$ is bounded there by joint pressure integral (6). In particular

$$
 \log Z_N\ge\log Z_{\rm g}+\log\operatorname{Tr}F_0^N-CV/\beta .
$$

Jensen in the spectral law of $F$ gives $-\omega_\Psi(\log F)\le\log\omega_\Psi(F^{-1})$. Combining,

$$
 \begin{aligned}
 \omega_\Psi(\log F)
 &\ge \frac{\log Z_N-\log Z_{\rm g}-6V_s\log2}{N}-C\\
 &\ge\log\|F_0\|-CV_s/\beta-6V_s(\log2)/N-C
 \ge\log\|F_0\|-C'V_s/\beta .
 \end{aligned}
$$

Here $\operatorname{Tr}F_0^N\ge\|F_0\|^N$. The pressure bound uses the compact signed result even at fixed negative mass.

## Spatial comparison, rank and exponents in (3)–(4)

Charged tails (1) bounds $\omega_\Psi(e^{c\beta E_f})$ uniformly for each spatial deficit $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$. Thus $\omega_\Psi(\sqrt{2E_f})\le C/\sqrt\beta$. For tree side $R=\lfloor\beta^{1/4}\rfloor$, the translated tree estimate and logarithm comparison of all periods (7)–(8) give

$$
 \begin{aligned}
 \omega_\Psi\left(\sum_{e\ \mathrm{spatial\ bonds}}\|1-U^{\rm tr}_e\|_{\rm op}\right)
 &\le C V_s/R+C R\sum_{f\ \mathrm{spatial\ faces}}\omega_\Psi(\sqrt{2E_f})
 \le C V_s\beta^{-1/4},\\
 0\le \log\|F_0\|-\omega_\Psi(\log F_0)
 &\le C V_s(\beta^{-1}+\beta^{-1/4}).
 \end{aligned}
$$

The lower bound uses the operator maximum of $\log F_0$. The upper bound uses the pointwise operator norm of the log difference. The charged column's left marginal is translation invariant because the constant spatial profiles, transfer powers, parity, energy masks and shifts respect simultaneous translation. Averaging the tree origin restores that invariance in the framed state.

The linear conjugation matrix $S_0$ for $F_0$ acts on $12V_s$ annihilation and creation coordinates. At spatial momentum $k$ each color gives the two eigenvalues $e^{\pm E_m(k)}$, each of multiplicity two away from zero energy. For $w_i=1-\cos k_i$ and $H=m+1+\sum_{i\ \mathrm{spatial\ axes}} w_i$, the exact gap identity is

$$
 2H(\cosh E_m(k)-1)
 =m^2+2(1+m)\sum_{i\ \mathrm{spatial\ axes}}w_i
 +2\sum_{i<j\ \mathrm{spatial\ pairs}}w_i w_j\ge m^2+c|k|^2
$$

in the principal cube with its Euclidean metric. Only $m=0,k=0$ can give a zero block. There the ordinary annihilators supply six modes. All other momenta supply six annihilation modes each, including three colors. In the flat energy basis the canonical annihilators $a_j$ therefore give thermal Fock (6),

$$
 \log\|F_0\|\,1-\log F_0
 =\sum_{j\ \mathrm{free\ modes}} E_j a_j^\dagger a_j,\qquad
 \#\{\mathrm{free\ modes}\}=6V_s .
$$

For $r=\beta^{-1/16}$ the count with $E_j<r$ is at most $C(1+Nr)^3$. Each number projection costs at most one below $r$. Above it use (3) divided by $r$. Hence

$$
 \frac1{V_s}\sum_{j\ \mathrm{free\ modes}}\omega_\Psi(a_j^\dagger a_j)
 \le C[(r+1/N)^3+\beta^{-1/4}/r]\le C'\beta^{-3/16}.
$$

For $\omega_0$ with density $F_0^N/\operatorname{Tr}F_0^N$, the occupations are $(1+e^{NE_j})^{-1}$. The upper band costs at most $6e^{-Nr}$ and the zero modes have occupation $1/2$. When $|m|\ge m_0>0$ the uniform positive gap permits $C_{m_0}\beta^{-1/4}$ in both states without a split.

## Ordered rows and arbitrary scalar spectators in (1)

For fixed real $s$, a flat conjugated row of the ordered product $A_0$ splits into $b+b'^\dagger$ in the $a_j$ modes. The annihilation and creation coefficient matrices over the complete site list are orthogonal compressions of $S_0^s$ up to unitary basis changes and conjugation. Both have operator norm at most $C_s$ by the compact positive spectrum. The positive occupation matrix with entries $\omega(a_i^\dagger a_j)$ has the trace just bounded, for $\omega=\omega_\Psi$ or $\omega_0$. The trace against each coefficient Gram matrix is at most $C_s^2$ times that trace. Translation invariance and division by $V_s$ give for each row

$$
 \omega(b^\dagger b)+\omega(b'^\dagger b')\le C_s\beta^{-3/16}.
$$

This needs only positivity and the total occupation bound. For a scalar spectator $f$ and a remaining word $T$ of bounded rows, Cauchy–Schwarz gives

$$
 \begin{aligned}
 |\omega_\Psi(f b'^\dagger T)|
 &\le\omega_\Psi(b'^\dagger b')^{1/2}
             \|T\|\omega_\Psi(|f|^2)^{1/2},\\
 |\omega_\Psi(f T b)|
 &\le\omega_\Psi(b^\dagger b)^{1/2}
             \|T\|\omega_\Psi(|f|^2)^{1/2}.
 \end{aligned}
$$

Anticommuting $b$ to the right gives the second error and all pairings with the first row. Pairing with row $j$ crosses $j-2$ rows and costs the sign $(-1)^{j-2}$. Each scalar pairing equals the corresponding flat empty-state contraction. Induction at fixed degree gives the empty-state answer times $\omega_\Psi(f)$ with error at most $C_A\omega_\Psi(|f|^2)^{1/2}\beta^{-3/32}$. Repeating in $\omega_0$ with spectator one restores the finite-temperature answer since $|\omega_\Psi(f)|\le\omega_\Psi(|f|^2)^{1/2}$. The gapped error exponent is $1/8$.

For the actual conjugation matrix $S$, the finite stencil and inverse difference in thermal Fock (9), followed by the scalar Lipschitz bound for fixed powers on the compact positive spectral interval, give

$$
 \|S^s-S_0^s\|_{\rm HS}^2
 \le C_s\|S-S_0\|_{\rm HS}^2
 \le C'_s\sum_{e\ \mathrm{spatial\ bonds}}\|1-U_e^{\rm tr}\|_{\rm op}^2 .
$$

The first inequality follows in the two eigenbases by weighting each squared scalar difference by the squared eigenvector overlap. Since each chord is at most two, the expected right side is bounded by $C_s V_s\beta^{-1/4}$. Translation averaging gives a squared row cost $C_s\beta^{-1/4}$. The canonical anticommutation relations bound the operator norm of a linear row by its coefficient norm. Telescoping the fixed product and applying Cauchy–Schwarz costs $C_A\omega_\Psi(|f|^2)^{1/2}\beta^{-1/8}$. This proves (1) in both mass ranges, also at colliding sites. Truncation in the scalar $L^2$ norm covers unbounded square-integrable $f$.

## Joint contacts and polarization in (5)

Use the canonical Majorana field $\lambda=\sqrt{2\kappa}\chi$ with $2\kappa=(m+4)^{-1}$. Every $\sqrt{2\kappa}$ cancels its coherent factor $(2\kappa)^{-1/2}$ in the source map (8). The density rescaling $F_\kappa=(2\kappa)^{6V_s}F$ cancels in centering. In any one ordered onsite term retain the Grassmann permutation sign and the order within each block. For $r$ annihilators and $s$ creators the centered coefficient after this permutation is

$$
 F^{-1/2}c_{i_1}\cdots c_{i_r} F c_{j_1}^\dagger\cdots c_{j_s}^\dagger F^{-1/2}
 =\prod_{\substack{1\le k\le r\\\mathrm{ordered\ annihilators}}}
      (F^{-1/2}c_{i_k}F^{1/2})
  \prod_{\substack{1\le k\le s\\\mathrm{ordered\ creators}}}
      (F^{1/2}c_{j_k}^\dagger F^{-1/2}).
$$

For the reversed Grassmann pair the minus sign produces the reversed operator product minus its anticommutator. Canonical source metric (5) gives the latter as $(B_m^{-1})_{ij}1$ in its matrix convention, with $B_m$ the full spin-independent spatial Wilson matrix. This includes every offsite and color entry. The free reference $A_0$ uses the same joint rule with $F_0$.

Now let $v$ denote the common separation of the two first-class columns, $\delta N\le v\le(1/2-\delta)N$, $0<\delta<1/6$, with bounded shifts absorbed into the separation. The unit list $z$ selects the full sheet $R(z)$ and

$$
 \Psi_z=(\rho')^{v/(2N)}R(z)(\rho')^{(N-v)/(2N)},\qquad
 \|\Psi_z\|_2^2=z^*M(v)z>0 .
$$

For a bounded gauge-invariant spectator and fixed gauge-invariant joint insertion, the quadratic form in (1) is homogeneous in the column. Normalize two nonzero columns $X,Y$ separately. Each nonzero $X+wY$ for $w\in\{1,i,-1,-i\}$ is a scalar times a unit-list column with the same orientation and separation. For any sesquilinear form $D$ conjugate-linear in its first entry,

$$
 \begin{aligned}
 4D(X,Y)&=\sum_{\substack{w\in\{1,i,-1,-i\}\\\mathrm{polarization\ phases}}}
        \overline w\,D(X+wY,X+wY),\\
 \sum_{\substack{w\in\{1,i,-1,-i\}\\\mathrm{polarization\ phases}}}\|X+wY\|_2^2
 &=4(\|X\|_2^2+\|Y\|_2^2)=8 .
 \end{aligned}
$$

Take $D(X,Y)=\operatorname{Tr}[X^\dagger f(A-\omega_0(A_0)1)Y]$. Equation (1) therefore costs at most $2C_A\beta^{-3/32}\|f\|_\infty$ on the normalized pair, without Hermiticity. Restoring the norms gives (5). For the adjoints use the adjoint row list with conjugated coefficients as the linear parameter. The argument needs the common first-class family. No interval lower bound on arbitrary superpositions is invoked.

## The two physical midpoints

For the direct and adjoint choices, cyclicity gives respectively

$$
 \begin{aligned}
 \operatorname{Tr}[\Psi_y^\dagger fA\Psi_z]
 &=Z_N^{-1}\operatorname{Tr}
 [R(y)^\dagger(T')^{v/2} fA(T')^{v/2}R(z)(T')^{N-v}],\\
 \operatorname{Tr}[\Psi_y fA\Psi_z^\dagger]
 &=Z_N^{-1}\operatorname{Tr}
 [R(y)(T')^{(N-v)/2} fA(T')^{(N-v)/2}R(z)^\dagger(T')^{v}].
 \end{aligned}
$$

The direct midpoint requires even integral $v$ and the adjoint midpoint even integral $N-v$. The centered sheet mark includes one transfer on either side by current threshold (2) and sheet limit (1). The joint insertion requires one slice by source transfer (22)–(23). All adjacent gaps exceed these supports eventually. The direct unmarked gaps are $v/2-1,v/2-1,N-v-2$ after restoring both two-step marks. For the other ordering replace $v$ by $N-v$. Their sums are $N-4$ in both cases. The ordered coherent kernels keep the original signed history and ordinary antiperiodic trace. An odd joint insertion gives zero by parity between the two odd sheets. The spatially constant profiles on both current sheets remain essential with a fixed local spectator.

## Exact replay

From the repository root I ran the following commands. The first two hashes in the output resolve the historical all-period and joint-pressure references in the Fock and compact-pressure suppliers, respectively.

```sh
rev=3880a04997dd5595c34efccc9684b27e5aebaf99
base=0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
metric=n1/research/team_20261124/c14/canonical_source_metric_20261125
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = 6554b1f9bf7bc32f518f14969bc923be7bdf8526
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
git rev-parse "4d01fefe00c6e817c8ac07ce44c0dd16299f33eb:$joint/wilson_all_periods_dec12.md"
git rev-parse "d60c961bd7e1dedecddad16c665f0a551599f147:$joint/joint_pressure_integral_dec12.md"
for f in "$sub"/check_wilson_charged_{fermions,tails}_dec13.py "$joint"/check_wilson_fock_limit_dec12.py "$sub"/check_wilson_compact_pressure_dec12.py "$joint"/check_{joint_pressure_integral,wilson_all_periods}_dec12.py "$sub"/check_wilson_current_threshold_dec12.py "$joint"/check_wilson_{sheet_rosters,sheet_limit}_dec12.py; do
 git show "$rev:$f" | python3 -I -B - | tail -1
done
for f in "$metric"/verify_transfer_{car,complex}.py; do
 git show "$rev:$f" | python3 -I -B - | python3 -I -B -c 'import json,sys; d=json.load(sys.stdin); print(d.get("checks",d))'
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_charged_fermions_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_charged_fermions_dec13.md
8440d56b7047d69a404e39a63de49972ff562650
06912f0508a715ed4c2645317eab7a615b5f79be
Wilson charged fermions: 12636 exact checks
Wilson charged local tails: 6151 exact checks
Total 7062
Total 18036
Total 25925
Total 26503
Total 6551
Total 34740
Total 2665
{'all_annihilator_anticommutators': True, 'coincident_source_sign': True, 'full_mixed_source_gram': True, 'ordered_block_inverse': True, 'physical_spacing_identities': True, 'positive_density_square_root': True, 'scalar_vacuum_eigenvector': True}
{'all_canonical_anticommutators_exact': True, 'filled_eigenvalue': '0', 'full_source_gram_equals_diag_metric_and_transpose': True, 'metric': [['5/4', '3/4'], ['3/4', '5/4']], 'metric_and_pairing_commute': False, 'pairing_12': '3*I/2', 'scalar_spectrum': ['0', '1/2', '2', '5/2'], 'scope': 'auxiliary complete two-mode Fock algebra', 'vacuum_eigenvalue': '5/2'}
```

The submitted script has 9,216 six-mode anticommutator checks, 1,296 fourth-order empty-state checks, 1,896 split and count checks, 12 polarization checks and 216 midpoint checks. Its complex polarization fixtures use exactly representable small Gaussian integers. The midpoint matrices are real, so their transpose is their adjoint. The adjoint identity for general complex rows follows from the trace calculation above.

The submitted 12,636 checks and five direct checker totals give 96,313 counted assertions. The three additional threshold and sheet scripts bring this to 140,269. Both two-mode canonical verifiers also passed and are excluded from the count. These finite diagnostics cover algebraic fixtures. The asymptotic conclusions use the indicated analytic suppliers.

## Scope

The error in (5) is scaled by the two separate column norms. The proof gives no relative error after division by an arbitrary mixed trace, no trace-norm approximation for the complete Fock state, and no uniform conclusion for growing degree or vanishing-signal intervals outside the hypotheses. The original two-current sign, mass tuning and interacting trajectory remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
