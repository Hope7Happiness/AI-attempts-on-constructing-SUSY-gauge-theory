# Wilson #270 straight-transport scope assessment

Base input main: `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`.
Assessment date: 12 December 2026.

The three proof records identify Li Botao as human operator and OpenAI Codex
GPT-6 /root as derivation author. This is an independent scope assessment.

## Exact proof and checker pins

Shared overlapping modes:

- Proof commit `1edf9ce14a3f10cc6c0f660e89ab24ae9b604490`.
- Proof blob `6402312af2b682dd1d597612456f441f7ffa4b99`, 10,980 bytes.
- Checker blob `b54a5ea6a33233b5797ea13187114743c8d2adb1`, 3,874 bytes.

Weighted adjacent transports:

- Proof commit `022b584bda8c01afe9a41f028151e2496a562d4b`.
- Proof blob `f6d77e3997206c525235dfb2e0d5c314974a1749`, 7,016 bytes.
- Checker blob `e5e0110300e797e6dbe04132657c17ce408878a4`, 3,132 bytes.

Straight reflections with open colors:

- Corrected proof commit `8b404a343d266089f6e4c6ea94e46aa2565d848e`.
- Proof blob `d4f62c93c370f7f14c65bad77694bb991abe225d`, 13,886 bytes.
- Unchanged checker blob `1021d47ce26db8f26a6e6455bc22644807ce1197`, 4,033 bytes.
- The corrected proof explicitly restricts every path to positive length, excluding a length-zero unnormalized trace.

Pinned proof dependencies are `wilson_many_line_dec12.md` at
`1c3c04887a561cae7a6aac684468a886ec187fbb`, `wilson_slice_haar_dec12.md`
at `9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d`,
`wilson_slice_sources_dec12.md` at
`60faf7be7295ed7c6f9c889267bf18cf53028e27`,
`wilson_compact_pressure_dec12.md` at
`d4a73248472b179667b0f9c5f16124b36fd3ec59`, and
`wilson_random_reflections_dec12.md` at
`ce08a3bb55da57838fadb77aa0df11cd6af9d122`.

## Immutable checker replay

Run each command from the repository root:

```sh
python3 -I -B - < <(git show 1edf9ce14a3f10cc6c0f660e89ab24ae9b604490:n1/research/november_majorana_transfer_20261201/check_wilson_shared_modes_dec12.py)
```

Result: `48222 finite assertions passed`.

```sh
python3 -I -B - < <(git show 022b584bda8c01afe9a41f028151e2496a562d4b:n1/research/november_majorana_transfer_20261201/check_wilson_weighted_lines_dec12.py)
```

Result: `14628 finite assertions passed`.

```sh
python3 -I -B - < <(git show 8b404a343d266089f6e4c6ea94e46aa2565d848e:n1/research/november_majorana_transfer_20261201/check_wilson_straight_reflections_dec12.py)
```

Result: `178608 finite assertions passed`.

These are exact finite algebraic checks; they do not evaluate the interacting
Haar integral or certify a continuum gate.

## What is actually proved

All three results use the original signed Wilson/Majorana integral. The
shared-mode proof assumes \(V=N^4\), \(\beta/\log N\) in a compact positive
interval, \(m\in J\Subset(-1,\infty)\), and a one-spatial-slice list of
straight positive words with \(N=nb\), \(n\ge2\), \(b\ge C_J\beta\). For
\(d=\min(a^2,n^3)\),

$$
\epsilon=\min\!\left(1,\,
(d+ar_0)\beta^{-1/220}
+\frac{\beta}{b}\bigl[\log(2a)+q\log(C_J\beta)\bigr]\right),
$$

and

$$
|\omega_H(G)|\le C_J\sqrt{\epsilon\log(e/\epsilon)}.
$$

The estimate allows arbitrary spatial support in the unselected arguments
and noncommuting overlapping source modes. The packed version replaces the
first term by \(N^3\beta^{-1/220}/(pb)\) and the mode price by
\(R\log(C_J\beta)/p\). It gives one-slice fixed-cutoff control through
\(m=0\) and negative \(m\) inside the stated compact interval, subject to
the displayed mode-growth conditions.

Its matrix-exponential step uses

$$
M=\exp\!\left(t\sum_xG_x\right),\qquad
Q=\operatorname{Tr}\!\left[(T')^{N-2h}
(T'\Phi(M)T')^h\right]/Z_\eta
$$

and obtains \(Q\ge\exp(tD\,\omega_H(G))\) by positivity of the auxiliary
\(T'\) and Jensen. The proof itself states that this supplies no positivity
assertion for unrestricted spacetime histories.

The weighted-line proof assumes selected bonds are distinct across words,
each selected word has \(L_j\ge C\beta\), and all intervening factors depend
only on unselected links. It proves

$$
\frac1Z\left|I^\eta\!\left[
f\prod_j u_j^\dagger D_{l_j}(W_j)v_j
\prod_i\lambda(r_i)\right]\right|
\le \beta^{h/2}\exp\!\left(
C_JVs-\frac c\beta\sum_jl_jL_j\right),
\qquad s=\beta^{-221/220}.
$$

The triangular prefix change is Haar-preserving for real shifts and extended
by an entire finite-cutoff dependence. The imaginary shift gives the
plaquette cost and the selected-link suppression. The extensive \(C_JVs\)
term remains.

The corrected straight-reflection proof assumes every path has positive
length, \(b\le N\), \(b\ge C\beta\), and designated bonds occur only once.
With \(A=\sum_l(e_l/2+\Lambda_l/N)\log(l+1)\) and designated weight \(B\),

$$
\frac1{Z_4}
\left|I^\eta\!\left[F\prod_i\lambda(r_i)\right]\right|
\le (C_J\sqrt\beta)^h
\exp\!\left(A+C_Js(\Lambda+h)-\frac{cbB}{\beta}\right).
$$

The reflection cuts retain open color indices, use Hilbert--Schmidt
Cauchy--Schwarz, and rejoin each crossed arc inside two independent slab
integrals. The gluing does not identify the two gauge histories. The
random-fold step gives \(\mathbb E B'\ge B/8\) and
\(\Pr(B'>0)\le C_{D_0}Bb/V\), producing the protected length cost.

## Normalization and positivity boundary

The shared proof divides by the stated \(Z_\eta\); the weighted proof allows
the matching \(Z_1\) or \(Z_4\); the straight-reflection proof is explicitly
in units of \(Z_4\). No proof compares these normalizers, proves their
critical ratio, or permits replacing \(Z_4\) by another partition function.
The straight proof explicitly states that division by a different partition
requires a separate comparison.

The cuts are changes of Haar variables plus open-color Hilbert--Schmidt
gluing inside the same original integral. They introduce no scalar factor,
do not equate independent gauge histories, and do not prove positivity of
the full signed spacetime measure. The positive \(T'\) in the shared-mode
Jensen step is auxiliary and cannot be promoted to unrestricted
reflection positivity.

## Gate ledger

- **C14 — partial.** The proofs add one-slice, fixed-cutoff source control
  with arbitrary spatial support, selected-link suppression, overlap-mode
  algebra, and a mass interval containing zero and negative values. They do
  not prove the physical-resolution massless source-integrability ratio
  under the full gauge law, retain and uniformly control all near-zero
  quartets and topological saturation in the required normalized law, or
  establish the chiral-pair near-zero expectation ratio and separated
  profile factor. No signed-to-absolute or \(Z_\eta\)-to-\(Z_4\) comparison
  is supplied.

- **C18 — partial.** The proofs do not perform the required scale induction
  extracting the extensive vacuum term and cancelling it in all normalized
  retained source functionals. The weighted result retains \(e^{C_JVs}\);
  the straight result reduces its volume term only on selected reflected
  branches and remains normalized by \(Z_4\). Uniform moving-trajectory
  numerator/denominator control is absent.

- **D01 — partial.** The results are finite-cutoff bounds for one spatial
  hyperplane or selected straight transports. They do not establish
  convergence of the specified renormalized gauge-invariant two-point
  family at fixed physical separation and volume, the shrinking physical
  low-energy limit, the exact contact prescription with all retained test
  rows, or a common critical mass/coupling trajectory.

- **D02 — partial.** The shared proof controls noncommuting overlapping modes;
  the weighted proof retains ordered matrix products and Majorana rows; the
  straight proof supplies open-color gluing and endpoint/winding accounting.
  These are supporting estimates only. The proofs do not establish uniform
  physical test-space bounds for every higher joint source coefficient with
  zero-mode saturation, the full Pfaffian-minor polynomial with its cutoff
  convergence or tightness, or the required explicit dependence on insertion
  number, test seminorms, and separation without hidden volume factors.

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
