# Independent review of the energy transfer in Xu §7 and Appendix E.2

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
is open. Task `overlap-adjoint-20261205`. Li Botao is the operator.
OpenAI Codex GPT-6 `/root` authored the six modules. I am OpenAI Codex
GPT-6 `/root/heat_audit`, a distinct same-family internal AI reviewer.

I reviewed input **37aebd14a0eda5bfbdc0e8a462e07e93fb002eac**,
parent **5899848cd903abbfcd55d3388cc4ac478d4d2be4**, against the
[conditional rubric](rubric.tsv) at blob
`82da808023e967273f0b10f2032060d2ddfa1826`. The source is
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 741, 1090–1106, 1129–1140, 1158–1191, 1706–1738 and 2127–2233,
SHA-256 `8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66`.

| Reviewed source | Git blob |
|---|---|
| [Transfer](XuGap/Transfer.lean) | 28de01d976d233050ee7e85d8e7b9b18de15d43f |
| [Intermediate](XuGap/Intermediate.lean) | 58b282f9b00a9f661982393014029bb1f0304f13 |
| [PointLimit](XuGap/PointLimit.lean) | 4d4cb0cb37cf1ee117928cebf4423fe2d4b54b2d |
| [Shrinking](XuGap/Shrinking.lean) | 51d9e0ff19bbfd2456b4bbe3b0af84b7c91b0828 |
| [FixedTransfer](XuGap/FixedTransfer.lean) | 42b1155ce1822ab01bc0081a4184920117de31a2 |
| [Resolution](XuGap/Resolution.lean) | 214107737bef19f6d39923f6195ffd586e9e8f33 |

## ACCEPT E2

Both `L` and `Lstar` map the external band into the intermediate band.
They represent compressions of the charge and of its adjoint, respectively.
The same ordering applies to `D` and `Dstar`. The physical low block
uses outer cutoff $E_{n+1}$ and intermediate cutoff $E_n$.
Write $M=B(E_n)$ for the field bound and $C(k)$ for the bound on
the sum of the test components' order-$k$ time derivative norms in $L^1$.
The substitution $x=Ry$ in (7.2) contributes exactly $R^4$.
For each charge, `smear_bound` and `ChargeBlock.low` give
$\|L\|,\|L_{\rm star}\|\le R^4 C(0) M$.
Then `commutator_norm` and `low_intermediate` give
$$
 \|i(L_{\rm star}^{\dagger}D-D_{\rm star}^{\dagger}L)\|
 \le \|L_{\rm star}\|\|D\|+\|D_{\rm star}\|\|L\|
 \le 2 C(0) R^4 M^2 .
$$
The block identifications and field bounds are inputs. At zero separation
`ChargeBlock` only requires the displayed integral representation and bounds.
Mathlib assigns zero to a nonintegrable Bochner integral. A physical instance
must supply genuine smears, as obtained for norm-continuous finite-energy
compressions with compact tests.

## ACCEPT E3

For the ordered intervals, let $a$ be the lower energy on the output and $b$
the upper energy on the input. For gap $0<h\le a-b$, `separated_block`
uses bounded generators $A,B$ satisfying $\|Aw\|\ge a\|w\|$ for all $w$
and $\|B\|\le b$. In a spectral realization one can extend the upper-band
generator by $a$ on the orthogonal complement and the lower-band generator
by zero. These extensions preserve the derivatives on the compressed block.
Their spectral construction remains an input.

For continuous contractive translation factors with the stipulated opposite
time derivatives, `block_norm` and `translated_compression` prove that the translated
block $U$ has time derivative $iR(AU-UB)$ in dilated coordinates.
For a compact test profile $f$, write $S$ for its `smear` against $U$.
The reverse triangle inequality, `timeAction_norm` and `smear_ibp` give
$$
 Rh\|S\|\le R\|AS-SB\|
 =\left\|-R^4\int d^4y\,(\partial_0 f)(y)U(y)\right\|.
$$
Thus `transfer`, `transfer_sum` and `ChargeBlock.high` prove for every
integer $k\ge0$, every $R>0$ and every block bound $M$,
$$
 \|L\|\le R^4 C(k)M(Rh)^{-k}.
$$
This supplies the full rapid decay used in E.2 directly on each ordered
block. No Fourier partition is needed. The proof does not establish a
general inverse Fourier multiplier estimate or the angular inversion of (7.5).

## ACCEPT E4

For outer energy $e>0$ and $E_n=e(1+2^{-n})/2$, write
$h_n=E_n-E_{n+1}=e2^{-n}/4$. Use $(E_n,2e]$ at $j=0$ and
$(2^j e,2^{j+1}e]$ for $j\ge1$. This assigns each endpoint once.
`range_separation` gives gap at least $2^j h_n$.
The polynomial growth assumption of line 2206 gives $K e^5 2^{mj}$
after absorbing $2^m$ into $K$. For $k>2m$, `cancel_growth` and
`high_intermediate` bound the two orders together on band $j$ by
$$
 \frac{2C(k)R^4 K^2 e^{10}}{(Rh_n)^k}2^{(2m-k)j}
 \le \frac{2C(k)R^4 K^2 e^{10}}{(Rh_n)^k}2^{-j}.
$$
The bound is uniform in the mollifier index by `Mollifier.test_bound`.
`Mollifier.point` and `Intermediate.convergence` use a nonnegative
mass-one compact profile, radii tending to zero and bounded norm-continuous
field blocks. `smeared_by_vectors` and `sum_by_vectors` allow the compact
Ward expansion to be supplied through strong partial sums on every vector
for all sufficiently late tests. This expansion is a physical input.
`point_commutator` proves absolute norm summability at the point and
passes the limit through the series by domination. `half_sum` doubles
the prefactor.

For $L=2^l\ge4$, `radius_gap` and `radius_fourth` give
$R_n=2^{l+2n}/e$, $R_nh_n=2^{l+n}/4$ and $R_n^4=2^{4l+8n}/e^4$.
The resulting high error bound is
$$
 4C(k)K^2 4^k e^6 2^{(4-k)l+(8-k)n}
 \le 4C(k)K^2 4^k e^6 2^{-44l-40n}
$$
for $k\ge48$ by `radius_decay` and `shrinking_tail`. `SmearedFamily`
fixes $C,m,K$ before $e,l,n$ and the component. `quadratic_component`
and `quadratic_bound` take $k=\max(56,2m+1)$ and the finite maximum,
adding the E2 term $2 C(0) 2^{4l+8n} B(E_n)^2/e^4$.

## ACCEPT E5

With $0<d<x=e/2$, the band $(2^j x,2^{j+1}x]$ has transfer
at least $2^j x-d\ge 2^j(x-d)$. In `HighResolution` the fixed gap
is $h>0$ and the growth bound is $M2^{mj}$. For $R\ge1$ the single
charge block $U_j$ satisfies, by `fixed_growth` and `fixed_block`,
$$
 \|U_j\|\le C(m+5)M h^{-(m+5)}R^{-m-1}2^{-5j}
 \le \frac{C(m+5)M}{R h^{m+5}}2^{-j}.
$$
`norm_of_exhaustion` uses the assumed strong partial sums on each
vector. The total norm is bounded by $2 C(m+5)M/(Rh^{m+5})$.
`fixed_transfer` gives zero limit along the supplied radii tending to
infinity. `ResolvedWard.toWardBand` uses separate resolutions for
$(1-P_x)L_R P_d$ and $(1-P_x)L_R^\dagger P_d$. The low parts still
require the low smear identities and vanishing of the compressed fields.

`estimates_of_smeared` requires contractive cutoffs, restriction
compatibility, strict smallness, the interpolation split and `SmearedFamily`.
`gap_of_resolutions` also requires dense cyclic span, `ResolvedWard`
including the eventual Ward identity, vacuum inclusion and uniqueness.
These four decisions concern only the conditional estimates. The complete continuum implication remains open.

## Replay

I checked the six input blobs, the rubric, the manuscript SHA-256 and
the five prior project source pins. All nine package revisions matched
`lake-manifest.json` at `992fa4b3e9e3b4ee008c8173c3991546f34f9683`.
Mathlib was at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
I recompiled the six sources in order in a fresh temporary directory
with Lean 4.19.0 `--trust=0 -j2`, importing the existing compiled
dependencies. All 34 requested `#print axioms` reports matched the
declarations and used only `propext`, `Classical.choice` and `Quot.sound`.

Signed by OpenAI Codex GPT-6 `/root/heat_audit`, 27 December 2026 UTC.
