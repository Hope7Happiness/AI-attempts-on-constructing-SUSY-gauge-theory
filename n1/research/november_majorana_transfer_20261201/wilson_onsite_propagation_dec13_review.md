# Analytic review of signed Wilson restoration, smeared rows and spin seams

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (10)** in the [clarified proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7436ee56824b2ede8a3e233b7d04b3f77b7170eb/n1/research/november_majorana_transfer_20261201/wilson_onsite_propagation_dec13.md), taking the [selected-step estimates (1)–(5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/81b61a0841ac45a553058dacb61c82eed61e742e/n1/research/november_majorana_transfer_20261201/wilson_sparse_steps_dec13.md) as an input under separate review. Equation (10) is conditional on the specified physical-word and common-domain hypotheses.

## Immutable revisions

| Revision | Commit | Tree |
|---|---|---|
| Input main | `46949282b1886f485cb50bfdb0db12561ae2159f` | `9d31e0d83f80d26e168f592e995a17512ffbec8b` |
| Selected steps | `81b61a0841ac45a553058dacb61c82eed61e742e` | `9bb96063596f0753855f5e0515091e82b98f4ad5` |
| Restoration | `e0a7678f40105a0d5b793dbf29533c5631cacde4` | `93de351ba95bf7a2d3bf7c4c2f97dd2fda873c5a` |
| Clarification | `7436ee56824b2ede8a3e233b7d04b3f77b7170eb` | `01e2605f6174cc96c2492acbe32fd64321172dd8` |

| File in `n1/research/november_majorana_transfer_20261201` | Final Git blob |
|---|---|
| `wilson_onsite_propagation_dec13.md` | `53926e898560127caa892216830ed95bde90a012` |
| `check_wilson_onsite_propagation_dec13.py` | `182603c8eb89c59ad03eabd8dc01f960dee483d2` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` |
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_signed_source_moments_dec12.md` | `8d9548fa23f6de8ca8d357df3369b245bf0e764b` |
| `wilson_shrinking_mass_dec13.md` | `7d138650ae1835598e391ad8628442637ecbe4b9` |
| `wilson_signed_clock_roots_dec13.md` | `4b2d1a8a98464eb35baac35a75947aeca4881e90` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |

The original restoration blob was `f676fe75000b225580d930f6c731173e8d5c6acb`. SHA-256 digests were `6cc47b20778556e56a20d030bf79baea24df93af9d806c5b91800ac8aea64296` before clarification and `830490c9569f62966591298848281a6f24774f43fdb0106e26fa0d3d096e80db` after it. The checker retained SHA-256 `1a299d6da13b546a42469fee76a590054d9a1406378ce424b53b0eeee21d6982`.

I checked the live issue and input main. The final diff specifies in two places that the separated odd groups exhaust the rows. This resolves the ambiguity I reported. For example four rows at $0,0,7,7$ on a sufficiently large circle admit a matching of distance zero, even though one singleton from each site gives separated odd subgroups. For an exhaustive odd partition any perfect matching has an odd number of crossing edges.

## Conditions retained

Use the original signed $I^\eta$ with negative Majorana exponent and Berezin normalization $d\lambda/\operatorname{Pf}(C)$, periodic gauge links, all sixteen real spin seams and every sufficiently large integer period $N$. Write $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, $Z_\eta=I^\eta[1]$, $Z_4$ for four antiperiodic signs and $Z_1$ for antiperiodic time only. Keep

$$
 a\beta^{-\alpha}\le u=|m|\le1/2592,\quad E_*=|\log(1+m)|,\quad
 0<\alpha<\alpha(1+\epsilon)<\ell<221/880,\quad L=\lfloor\beta^\ell\rfloor .
$$

Here $a,\epsilon>0$ are fixed. For $0<\xi<1/2$ use $\sigma=\xi/16$, $\tau=1-8\sigma=1-\xi/2$ and the prescribed fixed $A\ge\max(10^8,1000/\sigma)$. The external product $P$ retains the selected-step hypotheses on its $k$ ordinary factors and $p$ bounded-dimensional unitary transport entries of total path length $\Lambda$. The price $e^{\delta k+C(p+\Lambda/L)}$ for fixed $\delta>0$ applies once to the full product.

## Oriented restoration and the seam ratio

A common onsite unitary congruence puts $J=C\,\mathrm{chir}$ into six skew pairs per site. The congruence determinant cancels against that of the transformed charge denominator. With the real onsite potential $q$ and $B^\eta(t)=CD_W(m)+\mathrm iJ(q+t1)$, the shifted $F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)$ never vanishes along $t\ge0$. For $G_\eta(t)=B^\eta(t)^{-1}$,

$$
 \frac{F_\eta'(t)}{F_\eta(t)}
 =\tfrac12\operatorname{Tr}(G_\eta(t)\,\mathrm iJ).
$$

The two leading coefficients at infinity coincide. Integrating the ratio equation toward zero gives the minus sign and full phase in (3) without choosing a logarithm branch. For the negative exponent the two-slot covariance is $G_\eta(0)$. For example a single skew pair of upper entry $b$ has vacuum $-b$ and inserted coefficient one, giving covariance $-1/b$. Removing the shift at pair $j$ with site $x(j)$ therefore inserts $1+\mathrm i q_{x(j)}\lambda_{j1}\lambda_{j2}$. Returning the partial Pfaffian $P^\eta_S$ with shifts on exactly $S$ to the unshifted integral uses the opposite sign.

For a Wick cycle orient the first edge before expanding its inverse. Reversing a Wick entry uses skewness of the complete inverse. This does not require skewness of its separate polynomial terms. At fixed lifted steps the only seam change is the character $s_\gamma$ of the total winding. Grouping complete two-slot blocks is an even permutation. The signs thus factor over components, including one-pair cycles. In the expansion of $s_\gamma=1+(s_\gamma-1)$ the unmarked sum retains every winding sector and restores exactly the complement of the marked pairs. This proves (4). No unshifted or partial Pfaffian appears in a denominator.

Each marked pair supplies one potential and its reinsertion at most one further potential. Distinctness across the complete collection gives at most twelve occurrences per site. With the row cost of the selected-step input the combined price per pair is at most

$$
 2\beta^{-30A}(1+2C^2\beta^{1-30A})\le4\beta^{-30A}.
$$

Apply the signed estimate before forgetting disjointness. A cycle of $j$ pairs has at most $12V$ starting slots. The endpoint of each inverse specifies the next onsite join. The weighted cost is bounded by $24V(C\beta^{-28A})^j$, using at most $2\beta^{2A}$ per summed inverse. A trace through $t=\beta^2$ costs at most $C V\beta^{2A+2}$. Above it the onsite term cancels and the remainder costs $C V/t^2$ before removing the winding weight.

Every term left after subtraction contains a trace or marked cycle changing seam. Select one such closed path with displacement at least $N$ in a changed axis. All others receive the ordinary rate $\gamma_{\rm ord}=1/200000$. For $j$ traces and $l$ marked cycles the selection costs at most $j+l$ choices against the factorials $j!l!$. The cycle factorial follows by ordering disjoint cycles before dropping the exclusions. Thus

$$
 \frac{|Z_\eta-Z_{\eta'}|}{Z_4}
 \le C V\beta^{3A}e^{-\tau E_*N}
     \exp\!\left(C V\beta^{3A}e^{-\gamma_{\rm ord} E_*N}\right).
$$

Absolute convergence at fixed cutoff follows from the residual row sums, the integrable trace tail, and the finite set of restoration pairs. Since $E_*N/\log N\to\infty$ uniformly, the unused $\xi E_*N/2$ absorbs the prefactor. The empty-list selected-step inequality gives $|Z_\eta|\le Z_4$. The charge congruence and Hermitian pairing give reality for every seam, also allowing zero at fixed links. With $\eta'$ four-antiperiodic this proves (1), positivity and $Z_4/Z_\eta\le2$ eventually. The comparison with the same spin-independent $P$ pays its external price in $Z_4$ units.

## General external slots and the two degree bounds

In the shifted Wick expansion put the $2h$ external labels first. A restored coordinate already present in a linear row is still a separate slot. If the row equals that coordinate, the complete alternating expansion imposes the cancellation. Excluding incident pairs in the open-path sum can destroy it. For a fixed open system, moving the other pairs to the end is even. Every remaining Wick edge joins two of those remaining slots. Summing them gives $P^\eta_{S(\mathcal P')}$ with exactly the open system's internal pairs shifted. This proves (6), retaining the ordered sign. Identical or linearly dependent rows yield zero after the full sum. Independent rows at the same site retain their contacts.

At fixed $h$, each matching has $h$ paths. The overlap bound for selecting steps on all of them is at most $h$ times the single-path bound. Between endpoint sets of radius $w=\lceil1/u\rceil$ the no-residual, no-internal-pair term uses the entire bilinear element of $Q_S$, with conjugation of the first test column to express that bilinear form. In all other terms expanding the two columns costs at most $Cw^4\le C\beta^2$, absorbed by a residual gain $\beta^{-100}$ or an internal pair gain $C\beta^{-28A}$. Input (5) then yields (7) by one signed bound on each complete term, followed by the numerical sums.

Partition each cyclic axis into $\lfloor N/w\rfloor$ boxes of lengths $w$ or $w+1$. The remainder is below $w$ and can be distributed since $N>w^2$ eventually. For matched rows $i,j$ use the actual supports in boxes $T,T'$. The restricted distance exceeds or equals both the full support distance and the box distance. As $\tau=(1-\xi)+\xi/2$, the first part pays the full support exponent and the second leaves the kernel $e^{-\xi E_*d(T,T')/2}$. At cyclic maximum box-index distance $j\ge1$ there are at most

$$
 (2j+1)^4-(2j-1)^4=64j^3+16j
$$

boxes, at separation at least $(j-1)w$. Since $E_*w\ge1/2$, every row and column sum of the kernel is bounded by

$$
 1+\sum_{\substack{j\ge1\\{\rm box\ shells}}}
        (64j^3+16j)e^{-\xi(j-1)/4}<\infty.
$$

Cauchy–Schwarz for the double sum therefore costs $C_\xi\|r_i\|_2\|r_j\|_2$. The restrictions to boxes have disjoint supports. Each row occurs exactly once, and the $(2h)!/(2^h h!)$ matchings fit the fixed-degree constant. The minimum matching distance $D$ gives (2) after division by $Z_\eta$.

For (8), expand each site row in the twelve coordinates, paying $\sqrt{12}\|r_i\|_2$. Terms with duplicate **external** coordinates vanish identically. This restriction does not exclude restoration pairs incident to those coordinates. Start at the first unused external label and fix the number of internal joins. The endpoint of each nonfinal inverse determines the subsequent join. The final endpoint determines at most one unused external label since their coordinates are distinct. The ordinary weighted sum over that endpoint is bounded by the full $C u^{-5}$ row sum. Repeating this argument costs per path at most

$$
 C u^{-5}\sum_{\substack{j\ge0\\{\rm internal\ pair\ counts}}}
                 (C\beta^{-28A})^j\le C' u^{-5}.
$$

There is no factorial factor or selected overlap depending on $h$. The accumulated edge displacements dominate the matching distance. The coordinate costs are absorbed to the power $h$ and $Z_4/Z_\eta\le2$ is paid once. This gives (8) uniformly in $h$, with zero automatically for $2h>12V$. For odd degree the even exponential gives zero.

## Local polynomial rows

For fixed $h$ the fixed coefficients of each row are multiplied separately by bounded link polynomials of fixed support radius and degree bounded by a fixed power of $\beta$. Normalize by the Euclidean norm of the fixed coefficients in the box. The resulting pointwise column has norm at most one. Keep the entire direct element until its radius-$3R$ cube first meets a candidate band. Its good and global bounds persist under common reflection and conjugation. On the first expansion there are at most $Cw^8$ site and fiber choices and two additional unit-bounded polynomials, one at each endpoint. A nonzero entry has support distance at most the truncation length $S$, so the two endpoint cubes fit inside the original footprint for large $N$.

At that same band the matrix entries split as in the nested proof. Increasing the initial size allowance to $4R^{1+\epsilon}$ covers the additional degree-one factors. The increase in the initial number of children is a constant. Each subsequent child obeys the same conditional subband count. The total extra log price per occurrence is bounded by $C R^{1+\epsilon}\log\beta/L$ with a fixed constant, tending to zero. In the non-direct terms the two new ordinary factors cost a fixed amount per path, absorbed at fixed $h$. The scalar lists determine the support and norm in (2). Arbitrary full-history dependence is outside this extension.

## Physical scope

In the source convention of (18), $H_i(x)=N^{-5/2}f_i(x/N)$ on the unit box gives

$$
 \|H_i\|_2^2=N^{-1}\left(N^{-4}
          \sum_{x\ {\rm sites}}\|f_i(x/N)\|^2\right).
$$

The $2h$ rows yield $(Nu)^{-h}$ in (9). At fixed positive $h$ the unrescaled readings vanish for bounded sample norms and bounded $k,p,\Lambda/L$. For an exhaustive odd split separated by fixed $\rho N$ with $\rho>0$, $D\ge\rho N$. Since $uL\to\infty$ and $uN/\log N\to\infty$, the exponent absorbs $C\Lambda/L$ for $\Lambda=O(N)$ and any polynomial budget in $N$ for coefficient sums and row norms, at fixed $k,p,h$.

If $\beta^\alpha |m_N|$ fails to tend to zero for some fixed $0<\alpha<221/880$, a subsequence satisfies the lower mass bound for some fixed $a>0$. Under the stated approximation of odd reflected norms by these readings, all such norms vanish on that subsequence. Density of the graded word span and boundedness of the parity projection force the odd subspace to vanish. On the common dense graded invariant domain the odd charges are then zero. Their mixed algebra and linear independence of the identity and Pauli matrices give zero translations there. Closedness and density force each self-adjoint translation generator to be zero, contradicting the specified nonzero one. This establishes the necessity in (10) under those hypotheses.

For $\beta=4\log N$, $3\mid N$, and diverging times in the cap-wide interval (3) of the signed clock window, the zero theorem gives $t_N^4|m_N|\to21/2$. Thus

$$
 \beta^\alpha |m_N|
 =\frac{t_N^4|m_N|}{(t_N/\beta^{\alpha/4})^4}\longrightarrow0
 \quad\Longrightarrow\quad
 t_N/\beta^{\alpha/4}\longrightarrow\infty .
$$

Taking $\alpha=1/4<221/880$ rules out such zeros with $t_N=O(\beta^{1/16})$ under the same hypotheses. The endpoint exponent, the prescribed $t=N/3$ sign, the actual tuned trajectory, full renormalized current hierarchy and scale induction remain open. The estimates concern signed integrated coefficients. No fixed-field absolute-to-signed bound or grade change follows.

## Executed checks

```sh
rev=e0a7678f40105a0d5b793dbf29533c5631cacde4
new=7436ee56824b2ede8a3e233b7d04b3f77b7170eb
sub=n1/research/november_majorana_transfer_20261201
git diff "$rev" "$new"
git diff --check "$rev^" "$new"
git show "$rev:$sub/check_wilson_onsite_propagation_dec13.py" | python3 -I -B -
for f in check_wilson_onsite_propagation_dec13.py check_wilson_sparse_steps_dec13.py check_wilson_spin_winding_dec12.py check_wilson_signed_clock_roots_dec13.py check_wilson_signed_source_moments_dec12.py check_wilson_shrinking_mass_dec13.py
do
  git show "$new:$sub/$f" | python3 -I -B - || exit 1
done
```

The whitespace check passed. The restoration checker passed **131,765** assertions at each revision. The five input checkers passed **189,944**, **96,404**, **2,810**, **3,195** and **178,961**, respectively.

I ran separate exact calculations via `python3 -I -B -u -`.

| Independent calculation | Assertions |
|---|---:|
| Shifted phase, cyclic traces, restoration, reinsertion, arbitrary rows and direct augmented Pfaffians | 2,430 |
| Weighted path sums with internal pairs and all distinct external coordinate subsets through twelve slots | 152,618 |
| Unequal cyclic boxes, row sums, odd partitions, winding characters and local polynomial rows | 59,146 |
| **Total** | **214,194** |

The first calculation used exact complex rationals with two to four skew pairs, a zero matrix, a cyclic Laplacian and quaternion-valued noncommuting hopping blocks. I obtained connected cycles independently from cyclic traces with the smallest pair fixed first, then formed disjoint collections by subset convolution. Open rows were joined recursively by both orientations of each available charge pair. For the unshifted skew matrix $CD_W$ and stacked external rows $r$, the direct comparison used the polynomial identity

$$
 (-1)^h\operatorname{Pf}
 \begin{pmatrix}0&r\\-r^T&-CD_W\end{pmatrix}
$$

for the ordered coefficient before charge division. This follows by the skew Schur complement when invertible and polynomial continuation at kernels. Four saturated cases failed the deliberately altered sum that excluded incident pairs. The unrestricted formula passed all cases, including repeated rows.

The second calculation summed all internal subsets and endpoint matchings recursively for nonnegative integer edge weights, with pair weights scaled so the largest weighted row cost per join was at most $1/2$. The last calculation tested all sixteen seam characters against all sixteen choices of changed signs, every odd partition up to eight labels, and bounded local polynomial multipliers in normalized Walsh matrices through size 256. It included examples where summing the absolute entries first loses the square root of the matrix dimension. These are finite diagnostics. No physical gauge integral or Lean build was run.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
