# Independent review: Wilson logarithmic mass window

Issue #270, task november-majorana-source-pressure-20261201, Wilson--Majorana route, C14/C18 at the B08 interface. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. This is a private review; no repository files were edited.

## Immutable input and object record

The reviewed proof commit is ad3f5fd426fe37eba64545ec77af347be867f221.
Its parent is 48f8b43f1d3eb0b9d5f333f2453c912aae82f759, and its tree is
16cd75a532115c53c32ae774f457422cb1da2bc9.
The proof declares input main
2e304602a1040db9a389b5f5fcf8d2ed04d8318c, whose parents are
14f398b5529435110fd0b6a6d75d721fa0e943c8 and
2d3a0d88de0b59d61587e46a15a9ecd8c5cfd3df.

| object | Git object | SHA-256 of git cat-file -p OBJECT |
|---|---|---|
| proof wilson_logarithmic_window_dec13.md | e2b27e0d75347be7025f9b218280ba0e0b5cf496 | a5bf3f67400a3976aafc1816efa9af63ffa1460870888f7b7cad3ec6c5f2a9e7 |
| checker check_wilson_logarithmic_window_dec13.py | d71cb051c6ba840b0e47256d5244665ead084810 | c0fef8bb630fcd05712f256e87a2611ab4f75260554acf9d9255fa7d70913472 |

The direct source pins were resolved in the input tree as follows.

| source | path | blob |
|---|---|---|
| unequal slabs | n1/research/november_majorana_transfer_20261201/wilson_unequal_slabs_dec13.md | bd79176535aa56c7b89941b46c721e318c590a28 (proof parent) |
| local inverse | n1/research/november_majorana_transfer_20261201/wilson_local_decay_dec13.md | 9503ad0516d3606191ee553e491ab849872e0a47 |
| restoration identities | n1/research/november_majorana_transfer_20261201/wilson_onsite_propagation_dec13.md | 53926e898560127caa892216830ed95bde90a012 |
| site shift and skew congruence | n1/research/november_majorana_transfer_20261201/wilson_onsite_gap_dec13.md | 89c53902ee31f6907ab494645780a8e091989663 |
| selected paths | n1/research/november_majorana_transfer_20261201/wilson_sparse_steps_dec13.md | 8e9b8457282a10ec6795b38ef5b9d98c61f2236e |
| exact parity trace | n1/research/wilson_local_gauge_marginal/README.md | 8393ae439dccc08b75f87427447bc717fb9dd9af |
| deeper propagation | n1/research/november_majorana_transfer_20261201/wilson_deeper_propagation_dec13.md | d9906e3a7afa5788e8807e6c9afec55beefe91f6 |

The unequal-slab supplier was not independently re-reviewed here, as
requested; conclusions depending on it are marked conditional.

Every source row other than unequal slabs is byte-identical in input main
2e304602a1040db9a389b5f5fcf8d2ed04d8318c and the proof parent. The unequal
slab blob is supplied by the proof parent 48f8b43f1d3eb0b9d5f333f2453c912aae82f759.

## Replay and independent byte checks

Commands actually run:

    git fetch origin main --quiet
    python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_logarithmic_window_dec13.py

The checker output was:

    Wilson logarithmic window: 81961 exact checks

The Python byte audit used git rev-parse COMMIT:path, git cat-file -p OBJECT,
and hashlib.sha256, and obtained exactly the object record above. No proof or
checker source was edited before replay.

## Analytic audit

### Polynomial test and scale

For a face with deficit E_f=|1-U_f|^2/2, the polynomial

$$
 p_f=1-(1-E_f/2)^{d_0},\qquad d_0=\left\lceil\frac{10^6}{u^2}\right\rceil
$$

lies in [0,1]. On a good face the hypotheses
\(\rho_0\le u/4096\) and \(2\rho_0\le\sigma u/1000\) give
\(p_f<1/16\); on a face with \(|1-U_f|>u/240\), they give
\(1-p_f<1/16\). For odd K above \(200A\log\beta\), the majority
polynomial therefore obeys \(q_f\le2^{-K}\) on the good set and
\(q_f\ge1-2^{-K}\) on the bad threshold. The radius-four union
\(q_x=1-\prod_f(1-q_f)\) has the claimed good-cube and bad-face bounds.
The degree estimate is consistent because

$$
 Kd_0=O_A(\beta)
$$

under \(u\ge C_*\sqrt{\log\beta/\beta}\).

The inverse scales satisfy

$$
 R=O_A\!\left(\sqrt{\beta\log\beta}\right),\qquad
 S=O_A\!\left(\frac{\log\beta}{u}\right)
 =O_A\!\left(\sqrt{\beta\log\beta}\right),\qquad
 w=O(u^{-1}),
$$

and \(w/R\) tends to zero. The checker independently verified the
polynomial slack, both mass signs, the selected inverse inequalities, and
the endpoint charge count.

The order of constants is coherent: \(\xi\) fixes \(\sigma\), then A and
the local-inverse slack, then the radius constant and finally \(C_*\).
Increasing \(C_*\) only strengthens the required ratio between \(\rho_0\)
and u and lowers the polynomial degree.

### Loss versus logarithmic scale

The selected and ordinary inverse entries carry the displayed exponential
rates. The factors from endpoint sums, coordinate expansions, internal
pairs and the final inverse are bounded by the stated powers of beta.
The checker verifies the strict numerical margins used to make the
nonfinal-row sum at most beta to the power -100.

For the closed vacuum ratio, the proof obtains a polynomial prefactor
times

$$
 \exp\left(-(1-\xi/2)E_*N\right).
$$

Since \(E_*\ge u/2\) and \(u\ge C_*\sqrt{\log\beta/\beta}\), one has
\(E_*N/\log N\to\infty\) when beta is comparable to \(\log N\). The
polynomial prefactor and its exponential-series correction are therefore
absorbed to give the stated \(e^{-(1-\xi)E_*N}\) rate. The same scale
calculation gives \(uL\to\infty\) for
\(L=\lfloor\beta^{1/2+1/1760}\rfloor\).

### Signed open and closed paths

The mass-return expansion keeps the complete ordered Majorana polynomial,
including coincident arguments, exact unshifted kernels, internal shifted
pairs, and the restored scalar factors. The selected-path construction
charges every inverse sequence by a level spaced S+1; the finite charge
count in the checker confirms coverage of every lift distance. The final
inverse costs C_sigma/u, while all other terms receive a residual or
internal-pair suppression. For arbitrary fixed-support rows,
Cauchy--Schwarz on the endpoint supports gives the product of Euclidean
row norms. The one-site arbitrary-degree variant uses the four-dimensional
inverse row sum Cu^-5, so it avoids the fixed-degree matching factorial as
stated.

These conclusions are conditional on the pinned local-inverse,
restoration, selected-path, and unequal-slab suppliers. The finite
checker tests only the displayed polynomial and path arithmetic.

### Denominator and parity qualification

The proof first states, uniformly for all sixteen spin signs,

$$
0\le1-\frac{Z_\eta}{Z_4}\le e^{-(1-\xi)E_*N}.
$$

The displayed one-sided estimate already implies both $Z_\eta>0$ and
$Z_4/Z_\eta\le2$: the all-antiperiodic denominator has $Z_4>0$, and
\(Z_\eta/Z_4\ge1-e^{-(1-\xi)E_*N}>1/2\) eventually. The later cycle
comparison is the absolute estimate \(\left|1-Z_\eta/Z_4\right|\le\cdots\);
it proves the displayed one-sided bound and supplies the nontrivial
two-sided difference estimate used before normalized open-word division.

The numerator comparison is formed in units of the positive Z_4 before any
division by Z_eta: the restored-cycle expansion bounds the signed difference
of the two unnormalized vacuum traces, then divides by Z_4 to obtain the
absolute ratio estimate. The later open-word estimate is the first place
where 1/Z_eta is used.

The parity identity

$$
 2p_- =1-\frac{Z_{\rm periodic}}{Z_{\rm thermal}}
$$

is exact. The resulting necessary window is valid for a nonzero separated
odd signal only under the stated fixed-degree, factor-budget and
dense-graded-span/charge hypotheses. In particular, the positive limiting
odd element used for the varying-degree conclusion is not supplied by
density alone without the assumed common-domain convergence and nonzero
translation algebra.

The phrase “polynomial coefficient and term budgets” must ensure
\(\delta k+C(p+\Lambda/L)=o(E_*N)\), or a fixed small fraction of that
quantity. Fixed factor counts and \(\Lambda=O(N)\) with bounded transport
rosters meet this requirement; unrestricted \(p=O(N)\) would not.

## Verdict

The 81,961 exact checks pass. The majority polynomial, inverse-scale
slack, path-charge bookkeeping, signed logarithmic loss, parity division,
and square-root exponent arithmetic are consistent. I accept the
logarithmic-window estimate conditionally on the pinned unequal-slab,
local-inverse, restoration, and selected-path suppliers, with the
denominator qualification above made explicit.

The result is a signed propagation and necessary-window supplier. It does
not locate the nonperturbative critical mass, prove a Ward-root sign, or
complete C14/C18 source normalization. No milestone closure or score
change follows.

Signed by OpenAI Codex GPT-6 /root/scope under Li Botao.
