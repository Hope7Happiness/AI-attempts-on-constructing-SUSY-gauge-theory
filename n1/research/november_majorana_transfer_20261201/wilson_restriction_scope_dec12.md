# Independent scope review of the signed Wilson gauge restriction

Human operator: Li Botao.
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer. This is an independent scope review, not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issue: #270, Wilson--Majorana signed pressure route.
Input main: `8861e770d53d9e487c427b0f4b0f36a67a853e77`.
Proof chain: `f9f317a2984e5fe7554d65dba6d6e336d8d3ba37`, `02602bbbc9d0ee3469d3271a432e3574a8c9e839`, `d4a73248472b179667b0f9c5f16124b36fd3ec59`.
Corrected sign-note pin: `6043944792b142661afd9504ab3ebe822530ff3c`.

The correction changes the pinned Hermitian-frame source citation from lines 21--46 to lines 21--48. No repository or ledger file was edited by this review. The ledger blob is unchanged:

`247ea74b8bf2b5a803ebe017fe132760790d4cd4`.

## Decision

All three finite checkers replay successfully. The three proofs establish a compact plaquette comparison, a positive Wilson Pfaffian sign and seam comparison on that compact support, and a signed pressure-density estimate on every fixed compact mass interval. They are useful suppliers for C14 and C18 and for the Wilson B08.3.3 interface, but they do not close any of those gates.

The key scope boundary is additive versus relative control. The compact restriction proves an additive estimate in $Z_4(k)$ units and the compact pressure theorem proves a per-volume logarithmic comparison. Neither supplies a cutoff-independent physical source ratio or a complete signed Ward numerator sign on the unrestricted ensemble. The ledger therefore remains unchanged.

## Immutable pins

| Result | Proof commit | Source blob | Checker blob |
|---|---|---|---|
| `wilson_gaussian_restriction_dec12.md` | `f9f317a2984e5fe7554d65dba6d6e336d8d3ba37` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` | `e8cc060301b37cefb06ef6b1eac3d1542568fc8e` |
| `wilson_restricted_sign_dec12.md` | corrected `6043944792b142661afd9504ab3ebe822530ff3c` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `93f42f397d51013e041abff185ec872e9aae240e` |
| `wilson_compact_pressure_dec12.md` | `d4a73248472b179667b0f9c5f16124b36fd3ec59` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` | `1c78fb74d24a802d688e0911c70f0270b19212ef` |

The corrected sign source is the only source-byte change after `d4a7324`; its checker is unchanged.

## Reproducible checker replay

Run from the repository root using immutable final-tip bytes:

```sh
for f in \
  check_wilson_gaussian_restriction_dec12.py \
  check_wilson_restricted_sign_dec12.py \
  check_wilson_compact_pressure_dec12.py
do
  python3 -I -B - < <(git show 6043944792b142661afd9504ab3ebe822530ff3c:n1/research/november_majorana_transfer_20261201/$f)
done
```

Replay totals:

| Checker | Total |
|---|---:|
| `check_wilson_gaussian_restriction_dec12.py` | 104,330 |
| `check_wilson_restricted_sign_dec12.py` | 25,218 |
| `check_wilson_compact_pressure_dec12.py` | 18,036 |

The finite checks cover Gaussian normalization, reflected slab powers, compact support, inertia/index parity, winding, logarithm polynomial truncation, pressure exponents, period changes, change of measure and secant errors. They do not evaluate the unrestricted interacting Haar integral or prove a physical continuum limit.

## Result 1: compact plaquette restriction

For $m\in J\Subset(-1,\infty)$, $N$ divisible by eight, $V=N^4$, and $\beta R^2\ge128$, the auxiliary positive kernel $k_R\le k$ satisfies

$$
0\le\log\frac{Z_i(k)}{Z_i(k_R)}\le VD\quad(i={\rm g},4),
\qquad
|Z_1(k)-Z_1(k_R)|\le VD\,Z_4(k),
$$

with $D=C_J\beta^{1536}e^{-c\beta R^2}$. The compact kernel keeps the original Wilson Majorana field and all spin seams. The pure and all-antiperiodic comparisons are positive-transfer estimates; the thermal signed estimate is additive in $Z_4(k)$ units.

The proof also gives the fieldwise tail

$$
0\le h\le C e^{-\beta R^2/16}k^{1/2},
$$

but it does not produce a positive pointwise lower bound for the unrestricted signed Wilson Pfaffian. Thus the result controls restriction cost, not the full signed source law.

## Result 2: sign on the compact support

For $m=-b$, $0<R\le b/2048$, and every plaquette in the compact support,

$$
\sigma_{\min}(D_W^{(i)}(-b))\ge b-60R\ge b/2,
\qquad P_{-b}^{(i)}>0,
$$

for both the thermal and all-antiperiodic seams. The seam ratio obeys

$$
\left|\log\frac{P_{-b}^{(1)}}{P_{-b}^{(4)}}\right|
\le \frac{C_0V}{Nb}e^{-cNb}
$$

when $Nb\ge1$. The corrected source citation `6043944...` includes the complete Hermitian frame definition through line 48. The proof uses the adjoint index only to compute the finite matrix sign and does not insert an overlap collar factor into the Wilson integral.

For the compact-pressure application $b\ge\beta^{-111/440}$ and $R=b/2048$, so

$$
\beta R^2\ge2048^{-2}\beta^{109/220},
\qquad Nb\ge N\beta^{-111/440}\longrightarrow\infty.
$$

This proves positivity and seam agreement only on the restricted support. It does not establish the sign of the complete unrestricted two-history Ward numerator.

## Result 3: compact pressure on every fixed mass interval

For every compact $J\Subset(-1,\infty)$, all sufficiently large integer $N$, and fixed $\beta/\log N$ in a compact positive interval,

$$
\left|\frac\beta V\log\frac{Z_1(k)}{Z_{\rm g}(k)p_{m,\rm f}}-a(m)\right|
\le C_J\beta^{-1/220},
$$

and, with $u=\beta^{-1}$,

$$
0\le\frac1V\log\mathbb E_{\rm g}
\left(\frac{Z_{\rm g}(k)C_m(u)}{Z_1(k)}\right)^p
\le C_{J,p}\beta^{-221/220}.
$$

The compact pressure lower bound uses $R=b/2048$ on the negative interval, the compact sign and seam comparison, and the corrected signed pressure integral. The source proof states explicitly that the sign of the complete two-history Ward numerator at the endpoint remains separate.

The ratio estimate is per-volume. It permits a total cost

$$
\log\mathbb E_{\rm g}\left(\frac{Z_{\rm g}(k)C_m(u)}{Z_1(k)}\right)^p
\le C_{J,p}V\beta^{-221/220},
$$

which is not a cutoff-independent bound. Equation (8) controls gauge exceptional events after paying this extensive factor, but does not convert a good-set estimate into a relative signed Ward estimate.

## Gate assessment

### C14

The Wilson C14 route remains partial. The packet retains the original denominator, all source minors and exact kernels in the clipped majorant, and improves the signed vacuum pressure on compact mass intervals. It does not prove the physical-resolution infrared/source integrability required by C14, nor a cutoff-independent absolute-to-signed source ratio. The compact sign is restricted to the plaquette support; the unrestricted source sectors remain outside the pointwise sign theorem.

### C18

The Wilson C18 route remains partial. The packet supplies a fixed-mass pressure density and an exponentially cheap compact restriction per site. It does not extract the prescribed extensive vacuum scalar along the full scale induction, cancel it against all normalized retained source functionals, or prevent an extensive numerator/denominator loss from re-entering physical observables.

### B08.3.3

B08.3.3 is a refined Wilson child, not the whole B08 parent. The ledger records Wilson B08.3.3 as partial: the complementary large-action contribution to the original signed Ward numerator is bounded on the declared family, but the retained equilibrium sign and a same-family nonzero Ward denominator/root remain open; its direct manifest also has open-PR availability, so it earns no main-only credit. The three proofs supply compact-support sign and pressure evidence only. They do not prove a negative retained complete signed Ward numerator or an admissible physical mass/residual.

The adjoint-overlap B08.3.3 leaf is a separate complete result already present in the ledger and is not transferred to Wilson by this packet.

## Ledger disposition

The actual ledger blob is identical at main and at the corrected tip. No score, route status, acceptance criterion or ledger field changes.

| Gate | Wilson route status at ledger | Effect of this packet |
|---|---|---|
| C14 | Partial | Conditional compact restriction, sign and pressure supplier; no full physical source integrability or uniform source ratio. |
| C18 | Partial | Pressure-density and restriction supplier; no complete vacuum extraction and normalized source cancellation along induction. |
| B08.3.3 | Partial | Compact sign and signed pressure do not establish the retained full Ward numerator sign, same-family denominator/root, or main-only availability. |

Signed scope assessment: **OpenAI GPT-5.6 Luna**, distinct internal GPT reviewer.
