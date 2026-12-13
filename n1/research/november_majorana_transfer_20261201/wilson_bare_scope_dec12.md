# Wilson #270 graph-propagation and bare-hierarchy scope assessment

Base input main: `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`.
Assessment date: 12 December 2026.

The proof records identify Li Botao as human operator and OpenAI Codex GPT-6
/root as derivation author. This is an independent scope assessment.

## Exact proof and checker pins

Graph propagation:

- Proof commit `8933f0e28d35a64d058473a63ef193ce1943b246`.
- Proof blob `e4187bf28d422e60640927a12094808d47132540`, 10,831 bytes.
- Checker blob `1adcfaf2a92ebbd8e941903d4d73610e9824ba59`, 3,112 bytes.

Bare hierarchy:

- Proof commit `ee9c991585b43cb8ac3d6d1c97f5bcceaea3b1e9`.
- Proof blob `cf8881eb2095d9bad0d713f5fadfabe2a1e81cc2`, 12,046 bytes.
- Checker blob `3ff29240bc1b8c8ce35f022682df6e8f747554ad`, 3,264 bytes.

Pinned dependencies named by the records are
`wilson_graph_insertions_dec12.md` at
`1f94e0300c8d8b147e2b91fea940b262348929de`,
`wilson_open_paths_dec12.md` at
`bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01`,
`wilson_polynomial_inverse_dec12.md` at
`ac0672d2f5356ee35085e386657633d7a243f080`,
`wilson_seam_sectors_dec12.md` at
`68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744`,
`wilson_exterior_haar_dec12.md` at
`cbcf381f653983200e1e6cbaad3e290ab7fb3751`, and the original
equation/center inputs at `154e3f550b563977d207c7684456a7356dab35a7`.

## Immutable checker replay

Run each command from the repository root:

```sh
python3 -I -B - < <(git show 8933f0e28d35a64d058473a63ef193ce1943b246:n1/research/november_majorana_transfer_20261201/check_wilson_graph_propagation_dec12.py)
```

Result: `62734 finite assertions passed`.

```sh
python3 -I -B - < <(git show ee9c991585b43cb8ac3d6d1c97f5bcceaea3b1e9:n1/research/november_majorana_transfer_20261201/check_wilson_bare_hierarchy_dec12.py)
```

Result: `56031 finite assertions passed`.

The checks cover charged Wilson shifts, spin projections, geometric inverse
series, internal-pair prices, signs, physical powers, graph identifications,
contact order, diagonal strips, and Haar measure factors. They do not
evaluate the interacting gauge integral or prove a critical trajectory.

## Graph propagation and joint inverse summability

The propagation estimate uses \(V=N^4\), \(\beta/\log N\) in a compact
positive interval, \(m\in J\Subset(-1,\infty)\), arbitrary integer periods,
all spins, bond-disjoint straight segments, and local graph insertions.
For \(2h\) rows, \(k\) ordinary factors, and row-pairing distance \(D\),

$$
|\nu(1)|\le4C^{2h}e^{\epsilon k-D},
$$

and

$$
\left\|\frac{d\nu}{dW}-\nu(1)\right\|_\infty
\le4C^{2h}e^{\epsilon k-D}
\left[(C\beta^6)^r
\prod_{j:\,L_j\ge A\beta}(1+Ce^{-cL_j/\beta})-1\right].
$$

The three regimes are:

$$
0<m_0\le|m|\le1/2592,
\qquad
\beta=4\log N/K,\quad -b/\beta\le m\le1,
\qquad
m\ge1,
$$

with \(m_0>0\), \(K>0\), and fixed \(0<b<b_{\rm pole}\). The first
regime has rates depending on \(m_0\); the second is strict subpole; the
third has no upper mass bound. The first and second regimes do not cover
all intermediate negative masses.

For an internal canonical pair, the graph insertion and polynomial inverse
give the fixed-cutoff price

$$
2^8T\beta^{-2}(1+2TC^2\beta)\le C'/\beta.
$$

The row and inverse-path sum is geometric:

$$
C_1\sum_{j\ge0}(C_1C'/\beta)^j\le2C_1
$$

for large \(N\). This is the claimed joint scalar summability: the complete
system is summed after the open-path expansion, with no Wick-matching
factor, while pair restrictions are removed only in the numerical majorant.
The argument is fixed-cutoff and its constants are fixed before summing
paths.

For \(m\ge1\), the Wilson stencil gives \(D_m=(m+4)1-zQ\), \(\|Q\|\le4\),
and

$$
[(m+4)1-zQ]^{-1}
=\frac1{m+4}\sum_{j\ge0}(zQ/(m+4))^j,
\qquad |z|\le9/8.
$$

The proof uses hopping interpolation for positive oriented vacuum and a
maximum-modulus argument for the transport coefficient. This gives a
valid positive unbounded-mass extension, but it is not a statement about
unbounded renormalized physical mass or a critical mass trajectory.

## Bare equation hierarchy and graph diagonal

The hierarchy fixes

$$
a_n=(36\cdot3^n)^{-1},\qquad
L_n=3^n,\qquad
N_n=36\cdot3^{2n},\qquad
\beta=4\log N_n,
$$

and the original signed partition. Its mass sequence is \(m_n=0\) or lies
in

$$
[-1/2592,-m_0]\cup[-b/\beta,\infty).
$$

The interval between the two negative pieces is excluded. No nonzero
renormalized soft mass or interacting coupling is fixed.

The proof applies one common equation subtraction to all odd source tags,
keeps the same Haar matrix on every occurrence of an elementary segment,
uses the inverse on reversals, and retains coincident contacts before
integration. For \(k\) equation sources and \(l\) ordinary gluinos, the
full-sequence limit is zero when \(k\ne l\). For \(k=l\), it is the exact
alternating permutation sum of the mixed contractions \(M_{ij}\) times
the common graph-Haar transport integral. This is a bare equation contact
and transport law, not a renormalized interacting correlator.

For \(l-k=2h>0\), the surplus-row bound is

$$
4 C^{2h}(C'\beta^6)^J e^{-D},
$$

with \(J=P(3P+2)\) for a path list of \(P\) segments. Smearing on the
fixed physical calendar pays the explicit powers of \(a_n,\beta,R\), and
the proof obtains an order-zero distribution bound for each fixed list.

For balanced \(k=l\), the graph is constant off finitely many affine
endpoint hyperplanes. Strips of width \(\sqrt{a_n}\) around those
hyperplanes have vanishing volume, while outside the strips all nonempty
edges have at least \(a_n^{-1/2}\) fine bonds. The graph-density error is

$$
4\left[(1+Ce^{-c/(\beta\sqrt{a_n})})^J-1\right],
$$

and the strip contribution is bounded by
\(16A_\pi\sqrt{a_n}(C'\beta^6)^J\) times the fixed test-volume factor.
Thus the bare graph diagonal and contact limit is controlled on this
specified full sequence.

The consistency under subdivision, reversal, concatenation, and omission
gives one graph-Haar law on the countable fixed grids. Independent
translated cylinder bases factorize away from finitely many hyperplanes;
a common base retains one joint graph. This establishes the stated bare
reading limits, not positivity of finite signed laws, pointwise weak-star
values, relative thermal flux weights, or an interaction witness.

## Scope against D01--D04 and D11

- **D01 — partial.** The propagation bound supplies fixed-list graph decay
  and the hierarchy supplies bare two-point equation/ordinary limits.
  It does not prove the complete renormalized gauge-invariant two-point
  family, its full low-energy contribution, exact contact prescription, or
  convergence on an actual critical Wilson trajectory.

- **D02 — partial.** Joint inverse summability and complete kernel
  saturation support selected higher source lists. The result does not
  establish every physical higher joint coefficient with uniform
  test-space control, full Pfaffian-minor convergence/tightness, or
  unrestricted source degrees outside the stated graph and mass domains.

- **D03 — partial.** The strip calculation gives an order-zero bound for
  fixed bare equation/ordinary lists and controls graph coincidences.
  It does not give the required seminorm bounds for the unrestricted
  renormalized local-field family or a fixed compatible contact scheme.

- **D04 — partial.** A full-sequence limit is obtained for the specified
  bare graph hierarchy, with graded signs and common contacts. It does not
  establish a common physical hierarchy for all source degrees, actual
  critical tuning, uniqueness of the interacting continuum, or full
  normalization and reconstruction data.

- **D11 — partial.** The graph-Haar law preserves the displayed bare
  center/transport identities and contact order on this sequence. It does
  not preserve the full interaction witness, physical renormalization
  conditions, unrestricted four-space source family, or reconstruction
  estimates through a critical scaling limit.

- **B08 — open.** The estimates do not define or solve the interacting
  gauge-invariant soft-mass renormalization condition, prove a critical
  bare trajectory, or identify the full signed Ward numerator. The mass
  union and graph limit remain auxiliary bare domains.

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
