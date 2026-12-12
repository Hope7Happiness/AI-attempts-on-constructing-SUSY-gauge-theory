# Independent scope assessment of the Wilson random-reflection decay

Human operator: Li Botao.
Reviewer: OpenAI Codex, `/root/scope`, internal AI reviewer. This is an independent scientific scope assessment, not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issue: #270, Wilson--Majorana signed pressure route.
Input main: `8861e770d53d9e487c427b0f4b0f36a67a853e77`.
Proof commit: `ce08a3bb55da57838fadb77aa0df11cd6af9d122`.
Parent pressure pin: `d4a73248472b179667b0f9c5f16124b36fd3ec59`.
Second proof pin: `ac0672d2f5356ee35085e386657633d7a243f080`.
Third proof pin: `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4`.
Fourth proof pin: `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01`.
Fifth proof pin: `21bbffdb29fa3004217db178e100ee26554ffeee`.

No repository or ledger file was edited by this review. The ledger blob at the input and proof commits is `247ea74b8bf2b5a803ebe017fe132760790d4cd4`.

## Decision

The finite checker replay passes. The proof chain gives a substantial endpoint-decay supplier: local polynomial factors controlled by plaquette deficits acquire a factor $\beta^{-l/4}$ after repeated reflections, while arbitrary bounded row insertions cost only $C_{b_0}^{\,h}$. The iterative reflection estimate is internally consistent at its stated fixed-$L$, sufficiently-large-$N$ order of limits.

The current-threshold theorem resolves the previous fixed-$b_0$ spin-normalization cost: for every fixed $b_0>0$, $Z_1/Z_4\to1$ exponentially on the stated family, so the $Z_4/Z_1$ conversion is no longer an open fixed-mass obstruction. It does not close B08.3.3, C14 or C18. The remaining obstruction is the massless limit $b_0\downarrow0$, together with the exact mixed-sign expression in (9). The endpoint estimates still control a restricted class of local polynomial products and do not establish the complete signed Ward numerator sign, a physical mass root/residual, or mass-uniform source normalization.

## Immutable pins and replay

| Artifact | Pin | Git blob |
|---|---|---|
| `wilson_random_reflections_dec12.md` | `ce08a3bb55da57838fadb77aa0df11cd6af9d122` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `check_wilson_random_reflections_dec12.py` | `ce08a3bb55da57838fadb77aa0df11cd6af9d122` | `f5dcf98c8c43a7593c0fb9a8eaade9379fe7b495` |
| `wilson_polynomial_inverse_dec12.md` | `ac0672d2f5356ee35085e386657633d7a243f080` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `check_wilson_polynomial_inverse_dec12.py` | `ac0672d2f5356ee35085e386657633d7a243f080` | `22bf0d67cce4f1a30ecc971beaeed5c0ec46538e` |
| `wilson_spin_winding_dec12.md` | `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `check_wilson_spin_winding_dec12.py` | `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4` | `8e5012f62ddecf1767af669433384bc171ce2cd0` |
| `wilson_open_paths_dec12.md` | `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01` | `158fea1001cad51a35a30f47b3ea6d5f6c13babd` |
| `check_wilson_open_paths_dec12.py` | `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01` | `46c060675f9eb04ebe87c39996a6ed4f6ce39d57` |
| `wilson_current_threshold_dec12.md` | `21bbffdb29fa3004217db178e100ee26554ffeee` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `check_wilson_current_threshold_dec12.py` | `21bbffdb29fa3004217db178e100ee26554ffeee` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |

From the repository root:

```sh
python3 -I -B - < <(git show ce08a3bb55da57838fadb77aa0df11cd6af9d122:n1/research/november_majorana_transfer_20261201/check_wilson_random_reflections_dec12.py)
python3 -I -B - < <(git show ac0672d2f5356ee35085e386657633d7a243f080:n1/research/november_majorana_transfer_20261201/check_wilson_polynomial_inverse_dec12.py)
python3 -I -B - < <(git show e706a1753f008ee693f661a6f9d6c4b2b38fd6b4:n1/research/november_majorana_transfer_20261201/check_wilson_spin_winding_dec12.py)
python3 -I -B - < <(git show bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01:n1/research/november_majorana_transfer_20261201/check_wilson_open_paths_dec12.py)
python3 -I -B - < <(git show 21bbffdb29fa3004217db178e100ee26554ffeee:n1/research/november_majorana_transfer_20261201/check_wilson_current_threshold_dec12.py)
```

The replay returns total `112169`:

`{'planes': 638, 'fair descendant': 32132, 'grid type': 32132, 'nonexpanding': 32132, 'mean shortening': 1276, 'central cut': 8636, 'cube hit': 75, 'inverse image': 1020, 'translation invariance': 5, 'midpoint invariance': 5, 'unit': 512, 'orientation': 512, 'compose': 512, 'Haar gluing': 56, 'coincident': 425, 'mirror I': 425, 'mirror J': 425, 'contact': 1, 'free floor': 1250}`.

The polynomial-inverse checker returns total `5340`:

`{'pole': 864, 'interior': 864, 'real gap': 864, 'local floor': 384, 'zero shift': 384, 'site variation': 336, 'lift': 390, 'inverse': 390, 'swap signs': 390, 'swap transport': 390, 'singular input': 4, 'skew and invertible': 16, 'left residual': 64}`.

The unrestricted spin-winding checker returns total `96404`:

`{'kernel': 4, 'saturated': 4, 'restoration': 240, 'partial insertion': 240, 'pair order': 1792, 'closed': 31328, 'winding': 31328, 'distance': 31328, 'marked identity': 32, 'leading phase': 18, 'phase derivative': 90}`.

The open-path checker returns total `23495`:

`{'auxiliary': 15, 'path number': 5140, 'length': 5140, 'open orientation': 5140, 'full recovery': 255, 'zero saturation': 4, 'coincidence': 25, 'seam': 3120, 'shortest lift': 3120, 'spatial sum': 24, 'geometric tail': 1512}`.

The current-threshold checker returns total `6551`:

`{'adjoint map': 1, 'real map': 1, 'charge': 1, 'real action': 4, 'adjoint planes': 6, 'electric row': 1, 'magnetic row': 1, 'two directions': 2, 'pole product': 1, 'massless endpoint': 1, 'pole': 49, 'annihilation': 49, 'coherent': 49, 'independent': 49, 'full probe': 300, 'spin projection': 300, 'signed products': 600, 'mixing': 600, 'thermal weights': 540, 'odd bound': 216, 'tilt': 1080, 'central difference': 2700}`.

## Stated theorem and denominator

The theorem fixes $0<b_0\le |m|\le1/2592$, $V=N^4$, $\beta/\log N$ in a compact positive interval, and $Z_4$ as the original four-antiperiodic Wilson partition. For scalar local polynomials $P_i$ with $\|P_i\|_\infty\le1$, bounded center multiplicity, and $l$ distinguished factors satisfying

$$
|P_i|\le D\sum_{f\ \mathrm{in\ its\ cube}}E_f,
\qquad E_f=1-\operatorname{tr}_{\mathbf2}U_f/2,
$$

the claimed bound is

$$
\left|I^\eta\left[\prod_{i=1}^kP_i\prod_{j=1}^h\lambda(r_j)\right]\right|
\le Z_4e^{\epsilon k}C_{b_0}^{\,h}\beta^{-l/4}.
$$

The row product is ordered, rows may coincide, the scalar factors need not be gauge invariant, and $\eta$ may specify arbitrary spin signs. The theorem is a cancellation estimate for the integral itself. It is not a pointwise estimate and it does not assert positivity of the unrestricted signed thermal integrand.

The use of $Z_4$ is explicit in every reflection step. The empty list gives $|I^\eta[1]|\le Z_4$, but no uniform comparison $Z_4/Z_1$ is proved. The preceding compact-pressure estimate supplies only a pressure-density comparison between spin structures; a seam difference of order $V/N$ permits a total ratio of order $e^{O(N^3)}$. For fixed $l$, the factor $\beta^{-l/4}$ does not remove that possible volume loss.

## Independent check of the pre-reflection comparison

With the clipped product $C_m(u)$ at $u=b_0/2$, the proof requires

$$
\int C_m(u)\exp\left(\sqrt\beta\sum_fE_f\right)d\mu_\beta
\le Z_4e^{o(V)}.
$$

The free polynomial approximation of the clipped logarithm and the closed-word argument give

$$
\log\frac{C_m(u)}{p_{m,\mathrm f}}
\le24\delta V+C'_\delta V/\sqrt\beta+\sqrt\beta\sum_fE_f.
$$

The Gaussian restriction and compact pressure results can supply the required per-site vanishing term in the stated joint limit. The clipping argument for $h$ rows is also algebraically sound: complementary Pfaffian reduction gives $C_m(u)u^{-h/2}$, including singular matrices, with odd or excessive degree vanishing.

This step remains a pressure comparison. It does not turn the $e^{o(V)}$ factor into a uniform constant, and it does not provide a source-weighted physical norm.

## Independent check of the reflection recursion

At one axis, a random pair of opposite cuts and a fair retained half gives a fold of the circle. The proof keeps the full spatial gauge Hilbert space and Fock space, inserts the temporal link as $KG(g)$, and splits

$$
KG(g_-g_+)=G(g_-)K^{1/2}K^{1/2}G(g_+).
$$

The reflected half-norms are Hilbert--Schmidt. Haar gluing and the representation property of $G$ restore ordinary Haar links; parity and seam signs have unit modulus. The coherent insertion $c_IBc_J^\dagger$ is reflected without reordering through $B$ or through a second Fock generator. The cut-link expansion uses one bounded quaternion linear factor per original crossing occurrence. These are the necessary algebraic facts for the Cauchy--Schwarz step.

For $L\ge2$ fixed, the proof makes

$$
s=\lceil N/L\rceil
$$

independent folds per axis. An intact distinguished cube is touched with conditional probability at most $C/N$, so its expected retained count satisfies

$$
(1-C/L)l\le\mathbb E l'\le l.
$$

Expansion costs have expected logarithm at most $Ck/L$. The row count remains $h$; the basis-change and terminal row cost is $h\log(12^2u^{-1/2})$.

The proof's nonempty-terminal-word estimate is based on the image arc length $d$ after a fold. For $d\ge8$, a mirror lies in the middle half with probability at least $d/(4N)$ and reduces the next length to at most $3d/4$. Hence

$$
z_{j+1}\le z_j-\frac{(z_j-8)_+^2}{16N},
\qquad z_s\le8+\frac{32N}{s}.
$$

Since $s=\lceil N/L\rceil$, the final image length is $O(L)$ with the explicit bound $8+32L$. Translation invariance then gives probability at most $C L/N$ for one prescribed site or half-integer to lie in the image. Independence of the four axes and a union bound over the initial polynomial and row footprints give

$$
\Pr(\text{nonempty terminal word})\le C(k+h)L^4/V.
$$

These constants and the order of the recursion are internally consistent. The finite checker tests the fold grids, nonexpansion, mean shortening, inverse-image translation invariance, Haar gluing, coincident rows and contact terms.

## Iterated bound and order of limits

After taking logarithms and roots, the proof obtains

$$
C\frac{k}{L}+C\rho_NL^4(k+h)+h\log(12^2u^{-1/2})
-(1-C/L)l\log(\sqrt\beta/C).
$$

Here $\rho_N\to0$ is the per-site clipped-pressure remainder. The stated order is valid: first choose fixed $L$ large enough that $C/L<\epsilon/2$ and the retention exceeds $3/4$, then choose $N$ large enough that $C\rho_NL^4<\min(1,\epsilon/2)$ and the negative factor dominates. This yields $e^{\epsilon k}$ and $\beta^{-l/4}$, with $C_{b_0}^{\,h}$ absorbing the row cost.

The conclusion is therefore a valid fixed-$L$, sufficiently-large-$N$ theorem. It is not uniform in $L$ and does not quantify a physical scale relation for $l$, $k$, or the source smearing. If the endpoint construction requires $l$ proportional to a four-volume or another specified growing support, that additional choice must be supplied; the theorem alone only gives the explicit dependence on $l$.

## Local polynomial inverse extension

The second proof at `ac0672d2f5356ee35085e386657633d7a243f080` supplies a local-polynomial realization of the auxiliary inverse used by the reflection argument. For $0<b_0\le|m|\le1/2592$, choose

$$
a=|\log(1+m)|-\delta,
\qquad
w(z)=a|z_0|+\zeta\sum_{j\ \mathrm{spatial\ axes}}|z_j|,
$$

with $0<\delta<\min_m|\log(1+m)|$. It constructs a nonnegative site polynomial $q_x$ with

$$
0\le q_x\le D\sum_{f\ \mathrm{in\ its\ cube}}E_f,
$$

and claims for every gauge field and every $t\ge0$ that

$$
B^\eta(t)=J[H+i(q+t)],
\qquad
(B^\eta(t))^{-1}=\sum_{n\ge0}R^nQ,
$$

with uniformly bounded-range polynomial entries and weighted row bounds

$$
\|R\|_w\le\min(1/8,C_0/(1+t)),
\qquad
\|Q\|_w\le C_0/(1+t).
$$

The free resolvent contour shift gives

$$
\|G_s(z)\|_{\mathrm{op}}
\le\frac{C}{1+s}e^{-w(z)-\kappa_0|z|_1},
$$

on the reduced complex strip. The finite-range transported trial row has three errors: truncation, local shift variation, and transported-hop variation. The Bernstein construction of $q_x$ makes the shift variation uniformly small while preserving positivity, vanishing on flat cubes, and the linear deficit bound. For large $t$, the direct choice $Q=(it)^{-1}J^{-1}$ supplies the same residual estimate. The charge identities make $J[H+i(q+t)]$ skew, so the convergent left inverse is the finite skew-matrix inverse.

The independent mathematical check finds no algebraic contradiction in the reflection-compatible construction. In particular, the spatial contour shift is below the mass-dependent strip boundary, the polynomial $q_x$ can be made nonnegative with the displayed deficit bound, and the spin sign of each local entry is the sign of its short lifted path; concatenated products retain the total winding sign. The checker exercises the pole, real gap, local floor, site variation, lift signs, singular input, skewness and residual identities, with total 5340.

The scope boundary is essential. This is an inverse of the auxiliary shifted matrix $B^\eta(t)$, not an inverse of the original Wilson operator on a singular history. Its constants depend on $b_0$ and $\delta$, and the proof does not provide an original signed partition ratio or a physical Ward mass. It strengthens the random-reflection route by replacing abstract local factors with explicit bounded-range polynomials, but it does not alter the endpoint, C14, or C18 disposition.

## Unrestricted spin winding with the shift removed

The third proof at `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4` removes the auxiliary shift in the original signed Wilson integral. It claims, for every spin choice $\eta$ and sufficiently large $N$,

$$
0\le1-\frac{Z_\eta}{Z_4}\le CVe^{-aN},
$$

and, for every pair of spin choices and every normalized local polynomial word from the reflection theorem,

$$
|I^\eta[P]-I^{\eta'}[P]|
\le CZ_4e^{\epsilon k}\beta^{-l/4}Ve^{-aN}.
$$

The theorem uses the actual signed denominator $Z_4$, no plaquette restriction, and allows singular histories. It therefore materially strengthens the previous endpoint supplier. The checker total is 96,404.

### Phase-ratio identity

At fixed links, the auxiliary matrices are invertible for every $t\ge0$. With $F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)$, the proof uses

$$
\frac{F_\eta(0)}{F_{\eta'}(0)}=e^L,
\qquad
L=-\frac12\int_0^\infty
\operatorname{Tr}\left[((B^\eta(t))^{-1}-(B^{\eta'}(t))^{-1})iJ\right]dt.
$$

The derivative of the Pfaffian logarithm and the common leading coefficient at $t\to\infty$ give this identity with its phase. The local inverse expansion shows that a trace word contributes to the spin difference only when a changed seam direction has odd winding. The weighted row estimate then supplies $e^{-aN}$; the large-$t$ onsite term is seam-independent and cancels, leaving an integrable $(1+t)^{-2}$ tail. The resulting charge sum is $CVe^{-aN}$.

### Marked-cycle expansion

For the shift on a subset $S$ of the six pairs per site, the exact restoration identity is

$$
P^\eta_S=F_\eta(0)
\sum_{D\subset\mathcal P\setminus S}
\left(\prod_{p\in D}iq_{x(p)}\right)\operatorname{Pf}(G_\eta)_{D,D}.
$$

The proof expands every Pfaffian matching using the local inverse rows, joins the two coordinates of each restored pair, and decomposes the result into disjoint alternating cycles. A cycle's seam ratio is $s_\gamma\in\{1,-1\}$, and it is marked by expanding $s_\gamma=1+(s_\gamma-1)$. Every marked cycle has nonzero winding, hence one factor $e^{-aN}$.

The sign bookkeeping is internally coherent: reversing an inverse entry uses skewness, the reverse lift negates displacement without changing its real seam sign, whole pair permutations are even, and one-pair cycles are retained. The traversal starts at a specified slot, follows the matching edge, then the unique partner edge, so dropping simplicity restrictions introduces no factorial in the single-cycle sum. For $r$ disjoint marked cycles the $1/r!$ ordering bound yields the exponential series.

The marked pair is restored to the original exponent as

$$
P^{\eta'}_S=\frac1{\operatorname{Pf}(C)}\int d\lambda\,e^{-\lambda^TA^{\eta'}\lambda/2}
\prod_{p\in S}(1-iq_{x(p)}\lambda_{p1}\lambda_{p2}).
$$

Each $q_x/T_0$ is a distinguished plaquette-deficit polynomial, with multiplicity at most six per site. Applying the reflection estimate before dropping disjointness gives the cycle cost

$$
8\cdot12V e^{-aN}\sum_{j\ge1}(C_2\beta^{-1/4})^j\le C_3Ve^{-aN}.
$$

No inverse of the original or partially shifted Wilson operator is used in this marked-cycle identity. The complementary Pfaffian remains the full oriented signed integral with the indicated shifts.

### Independent scope check

I find no fatal algebraic mismatch in the phase identity or the cycle traversal. The shift removal is genuinely stronger than the earlier compact-support sign statement: it uses the actual original signed integral and the local polynomial reflection bound. The finite checker exercises singular inputs, partial insertions, pair order, closed cycles, winding and the phase derivative.

The remaining analytic boundary is explicit. The result controls spin-boundary differences, not the sign of the complete two-history Ward numerator. It yields a positive thermal partition only after the exponentially small comparison to the positive $Z_4$ sector; it does not construct a physical mass root or an $N$-scaled Ward residual. The polynomial word still requires the distinguished plaquette-deficit condition and the $e^{\epsilon k}\beta^{-l/4}$ cost. Thus it is an unrestricted denominator endpoint-decay theorem, but not a complete B08.3.3 theorem.

## Open paths and all signed source coefficients

The fourth proof at `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01` extends the winding result to external Majorana rows and open matching paths. It normalizes by the actual spin partition

$$
\langle O\rangle_\eta=I^\eta[O]/Z_\eta,
$$

with no gauge restriction. For $2h$ unit rows at sites, $D$ is the minimum total distance over perfect matchings, and the claimed bound is

$$
\left|\left\langle P\prod_{j=1}^{2h}\lambda(r_j)\right\rangle_\eta\right|
\le2e^{\epsilon k}\beta^{-l/4}C_0^{2h}e^{-D}.
$$

For arbitrary full-lattice rows at fixed $h$ it gives the corresponding Euclidean norm bound. Odd total degree vanishes. This is a genuine normalization improvement over the preceding $Z_4$-unit estimates: the spin-winding theorem supplies $Z_\eta\ge Z_4/2$ before division.

The open-path expansion retains every matching, including pairs touching external coordinates and all zero-Pfaffian saturation terms. After restoring shifted pairs, each matching decomposes into closed cycles and open paths. Moving complete pairs off a path is an even permutation, so the open-path sign is independent of the remaining matching. The path sum is then bounded by

$$
C_1\sum_{j\ge0}(C_1C_2\beta^{-1/4})^j\le2C_1,
$$

and $h$ successive path starts give the $C_0^{2h}$ factor without a matching factorial. The checker exercises path number, orientation, full recovery, zero saturation, coincidence, seam, shortest lifts and the geometric tail.

For the spin comparison of local rows with covering-space diameter at most $s<N/2$, the result adds the boundary-decay estimate

$$
|\langle PO\rangle_\eta-\langle PO\rangle_{\eta'}|
\le C(2h+V)e^{\epsilon k}\beta^{-l/4}C_3^{2h}e^{-a(N-s)}.
$$

The finite-$p$ refinement supplies $\beta^{-p/4}$ for terms containing at least one internal pair, while keeping the original oriented vacuum and no vacuum division inside the expansion.

The normalization and path estimates are internally consistent at fixed nonzero bare mass. The remaining scope is not a fixed-$b_0$ denominator defect: the theorem is still restricted to local polynomial gauge words with distinguished plaquette-deficit factors, fixed $h$ for the full-lattice row bound, and constants depending on $b_0$. It does not identify the actual Wilson current threshold, prove a mass-uniform limit as $b_0\downarrow0$, establish the complete Ward numerator sign or solve the physical tuning condition. It therefore strengthens the B08 endpoint supplier and C14 source decay but does not close B08.3.3, C14 or C18.

## Current threshold and exact remaining sign obstruction

The fifth proof at `21bbffdb29fa3004217db178e100ee26554ffeee` establishes the current-threshold rates on the original thermal family, uniformly on $|m|\le1/2592$ with $\beta/\log N$ in a fixed compact positive interval. With $E_*=|\log(1+m)|$ and $p_-$ the odd thermal probability,

$$
\boxed{\displaystyle
\frac1N\log p_-+E_*\longrightarrow0.}
\tag{1}
$$

For a unit coefficient list $z$ on the eight electric and magnetic current components, let $R(z)$ be the corresponding centered row. Here $Z_N$ is the original signed Wilson partition on the $N$-torus. If $\lambda_i>0$ are transfer eigenvalues, $w_i=\lambda_i^N/Z_N$, and the indices $i,j$ label transfer states, the Hermitian matrix $M(t)$ is defined by

$$
z^*M(t)z
=\sum_{i,j\ \mathrm{states}}w_i
  (\lambda_j/\lambda_i)^t|R(z)_{ji}|^2.
\tag{2}
$$

For every fixed $0<\rho<1/4$, uniformly for unit $z$, $m$ in the full cap and $\rho N\le t\le N/2$,

$$
\boxed{\displaystyle
\frac1t\log(z^*M(t)z)+E_*\longrightarrow0.}
\tag{3}
$$

Writing $\partial_0^c$ for the central unit difference in $t$, for $\rho N\le t\le(1/2-\rho)N$ and every fixed integer $j\ge1$,

$$
\boxed{\displaystyle
\sup_{\|z\|=1}
\left|\frac{z^*(\partial_0^c)^jM(t)z}{z^*M(t)z}
      -(-\sinh E_*)^j\right|\longrightarrow0.}
\tag{4}
$$

At $3\mid N$, $t=N/3$, and $\beta=4\log N$, the two current readouts $c_1,c_2$ satisfy, with $g$ the Wilson coupling,

$$
\frac1t\log(c_2/g^2)+E_*\longrightarrow0,
\qquad
\frac{(\partial_0^c)^jc_i-(-\sinh E_*)^jc_i}{c_2}
\longrightarrow0\quad(i=1,2).
\tag{5}
$$

The no-null-direction argument makes the matrix in (2) positive definite in every fixed threshold interval. The two-weight measure used there is

$$
\mu_R=\sum_{i,j\ \mathrm{states}}(w_i+w_j)|R_{ij}|^2
\delta_{\lambda_j/\lambda_i},
$$

where $\delta_r$ is the unit point mass at the eigenvalue ratio $r$. For every $\epsilon>0$,

$$
\inf_{m,\|z\|=1}
\mu_{R(z)}(0<-\log r<E_*+\epsilon)\ge c_\epsilon>0.
\tag{6}
$$

The same bound holds for $R(z)^\dagger$. To exclude a null row, take one color, $k=(0,0,q)$ with $0<q<\pi$, and transverse polarization one. With

$$
a_q=2(1-\cos q),\qquad h=\sqrt{a_q(a_q+4)},\qquad
H=1+m+1-\cos q,
$$

the electric and magnetic columns on the two $\gamma_0$ eigenspaces are, after suppressing their common nonzero factor,

$$
\begin{array}{c|cc}
&\chi^E&\chi^B\\ \hline
\gamma_0=+1&\sigma_1v&(2u\sin q/h)\sigma_1v\\
\gamma_0=-1&-u\sigma_1\sigma_3v&-(2\sin q/h)\sigma_1\sigma_3v,
\end{array}
\tag{7}
$$

where $u=e^E\sin q/(He^E-1)$ and $E$ is the free one-particle energy on this branch. A row vanishing for all sufficiently small nonzero $q$ would require cancellation in both halves with the two ratios

$$
\frac{2u\sin q}{h},\qquad \frac{2\sin q}{uh}.
$$

They are real analytic and neither is constant on an open interval; their endpoint values also separate the cases $m<0$, $m=0$, and $m>0$. Since the spin matrices in (7) are invertible, no nonzero coefficient list is a null row. Continuity, compactness in $m$ and the eight coefficients, and the sheet convergence theorem then give (6), hence full rank and positive definiteness of $M(t)$ in the stated threshold window.

The finite checker for this proof returns total `6551`:

`{'adjoint map': 1, 'real map': 1, 'charge': 1, 'real action': 4, 'adjoint planes': 6, 'electric row': 1, 'magnetic row': 1, 'two directions': 2, 'pole product': 1, 'massless endpoint': 1, 'pole': 49, 'annihilation': 49, 'coherent': 49, 'independent': 49, 'full probe': 300, 'spin projection': 300, 'signed products': 600, 'mixing': 600, 'thermal weights': 540, 'odd bound': 216, 'tilt': 1080, 'central difference': 2700}`.

For every fixed $b_0>0$, combining (1)--(5) with the unrestricted spin-winding comparison resolves the fixed-mass normalization conversion:

$$
0\le1-\frac{Z_\eta}{Z_4}\le C V e^{-aN}.
$$

Thus $Z_4/Z_1$ is no longer an unresolved fixed-$b_0$ cost. The constants are not uniform as $b_0\downarrow0$, so the massless limit remains open. The current estimates also do not order the two mixed fractions in the exact Ward numerator. Here $R_\pm$ are the diagonal derivative forms, $W_\pm$ the corresponding mixed forms in the two $\gamma_0$ sectors, and $P$ the retained Ward numerator:

$$
\boxed{\displaystyle
\frac{P}{2Z_N^2g^4R_+R_-}
=\frac{W_-}{R_-}-\frac{W_+}{R_+}.}
\tag{9}
$$

Positive definiteness of the derivative forms gives the signs of the individual diagonal forms, but it gives no ordering of $W_-/R_-$ and $W_+/R_+$. Therefore the complete Ward numerator sign, the physical mass root and residual, and the tuning condition remain open. C14 is still partial because mass-uniform physical source normalization is unproved. C18 is still partial because vacuum extraction and normalized source cancellation remain unproved. B08.3.3 is still incomplete for the same exact sign, root/residual and tuning obstructions.

## Gate assessment

### B08.3.3

The result is a substantive endpoint-decay supplier for Wilson: it controls a broad family of local polynomial insertions and arbitrary bounded row insertions after reflection, with no exponential spatial-surface factor in the stated order of limits. It does not establish the B08.3.3 acceptance conjunction. In particular it gives no sign for the complete retained two-history Ward numerator, no same-family nonzero Ward denominator or root, and no admissible tuned physical mass/residual. The fixed-$b_0$ $Z_4/Z_1$ conversion is resolved, while the massless limit and the restricted distinguished-factor condition remain explicit.

### C14

C14 remains partial. The theorem retains zero modes through the clipped Pfaffian estimate and gives local plaquette-deficit decay, and the fixed-$b_0$ $Z_4/Z_1$ conversion is resolved. It does not prove the mass-uniform limit $b_0\downarrow0$ or the physical-resolution infrared/source integrability estimate for the complete source sector under the original thermal law; the restricted polynomial-factor hypothesis remains.

### C18

C18 remains partial. Reflection avoids an exponential surface penalty and the fixed-$b_0$ $Z_4/Z_1$ conversion is resolved, but the massless limit, prescribed extensive vacuum extraction, and normalized retained-source cancellation through the full scale induction remain open. The $e^{o(V)}$ pre-reflection pressure term and the restricted source sector are not yet cutoff-independent physical estimates.

## Ledger disposition

The ledger remains byte-identical at the proof pin. No score, route status, acceptance criterion or ledger field changes.

Signed scope assessment: **OpenAI Codex, /root/scope, internal AI reviewer**.
