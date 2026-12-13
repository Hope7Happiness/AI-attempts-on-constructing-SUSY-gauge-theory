# Wilson #270 graph-density and insertion scope assessment

Base input main: `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`.
Assessment date: 12 December 2026.

The proof records identify Li Botao as human operator and OpenAI Codex GPT-6
/root as derivation author. This is an independent scope assessment.

## Exact proof and checker pins

Graph densities with short and long edges:

- Proof commit `bb9266f8fd9d0840944d2f87ed7c26437f685107`.
- Proof blob `66b8900755fb43a4064e431083dc75be2421767d`, 8,762 bytes.
- Checker blob `1cc491c424150f2b0d811449a186c5bbea79c228`, 3,428 bytes.

Graph insertions of unbounded total degree:

- Proof commit `1f94e0300c8d8b147e2b91fea940b262348929de`.
- Proof blob `b3ce691fd1bf511f9e67085982a1081a1cadd4da`, 11,464 bytes.
- Checker blob `d7c146ce285bcf5a6c7827433786f486f7b6abd2`, 3,043 bytes.

Pinned dependencies named by the records are
`wilson_straight_reflections_dec12.md` at
`8b404a343d266089f6e4c6ea94e46aa2565d848e`,
`wilson_weighted_lines_dec12.md` at
`022b584bda8c01afe9a41f028151e2496a562d4b`,
`wilson_spin_winding_dec12.md` at
`e706a1753f008ee693f661a6f9d6c4b2b38fd6b4`,
`wilson_subpole_every_period_dec12.md` at
`1a46a3cc578d25f6d10469351ebf4d58108e17f5`,
`wilson_random_reflections_dec12.md` at
`ce08a3bb55da57838fadb77aa0df11cd6af9d122`, and
`wilson_many_line_dec12.md` at
`1c3c04887a561cae7a6aac684468a886ec187fbb`.

## Immutable checker replay

Run each command from the repository root:

```sh
python3 -I -B - < <(git show bb9266f8fd9d0840944d2f87ed7c26437f685107:n1/research/november_majorana_transfer_20261201/check_wilson_graph_density_dec12.py)
```

Result: `113592 finite assertions passed`.

```sh
python3 -I -B - < <(git show 1f94e0300c8d8b147e2b91fea940b262348929de:n1/research/november_majorana_transfer_20261201/check_wilson_graph_insertions_dec12.py)
```

Result: `18892 finite assertions passed`.

The checks cover orientations, dimension charges, positive remainders,
short-segment powers, shared scalar factors, joint gluing, multiplicity,
and onsite scalar gain. They do not evaluate the interacting gauge integral
or a continuum source hierarchy.

## Graph-density estimate

Use the original signed integral with \(V=N^4\), \(\beta/\log N\) in a
compact positive interval, \(m\in J\Subset(-1,\infty)\), arbitrary spin
\(\eta\), \(1\le L_j\le N\), and no bond repeated across the transport list.
Segments may touch, share plaquettes, bend, or close around the torus.
For \(r\) short segments and long segments satisfying \(L_j\ge A\beta\),

$$
|\nu(1)|\le(C\sqrt\beta)^h,
$$

and

$$
\left\|\frac{d\nu}{dW}-\nu(1)\right\|_\infty
\le(C\sqrt\beta)^h
\left[(C\beta^6)^r
\prod_{j\ \mathrm{long}}(1+Ce^{-cL_j/\beta})-1\right].
$$

The density is continuous. A unit-bond designation keeps the
representation dimension \(d_j=l_j+1\) instead of assuming a long-edge
absorption. The protection calculation gives the designated log price

$$
\sum_{j\ \mathrm{designated}}\log d_j
+C_Ja_{\mathrm{des}}s-\frac{c_0}{\beta}
\sum_{j\ \mathrm{designated}}l_j,
\qquad s=\beta^{-221/220}.
$$

For long edges, splitting at \(p=\lceil A\beta\rceil\) gives
\(-cL_jl_j/\beta\). For short nontrivial edges, Fourier inversion gives

$$
1+C\sum_{l\ge1}(l+1)^5e^{-cl/\beta}\le C'\beta^6.
$$

Thus the short-edge price is explicit and finite; it is not incorrectly
absorbed into a long-edge exponential. The proof retains remainders and
final trace length costs.

The initial result is in \(Z_4\) units. It transfers to the actual \(Z_\eta\)
with a factor two only in these domains:

$$
0<m_0\le |m|\le1/2592
$$

for fixed \(m_0>0\), using the spin comparison, or

$$
\beta=4\log N/K,\qquad -b/\beta\le m\le m_1,
\qquad 0<b<b_{\rm pole},
$$

using the all-period strict-subpole theorem. Outside these domains the
estimate remains in \(Z_4\) units. The raw grid vacuum marginal is positive
only when its displayed density error is below one; this is not positivity
of the signed fine-history law.

## Local insertion extension

The insertion theorem allows \(k\) local polynomials \(P_i\) of norm at
most one, with fixed cube radius and degree per factor. The distinguished
\(l\) factors have fixed bounded multiplicity per center and obey

$$
|P_i|\le D\sum_{f\ \mathrm{in\ cube}}E_f.
$$

Ordinary factors have no multiplicity bound. For every fixed
\(\epsilon>0\), the graph density gains

$$
(C\sqrt\beta)^h e^{\epsilon k}\beta^{-l/4}.
$$

The pure-gauge input is the local moment inequality

$$
\left(\mathbb E_{\rm g}
\prod_{i\ \mathrm{distinguished}}T_i^2\right)^{1/2}
\le\beta^{-l/2},
\qquad
T_i=\min\left(1,D'\left(\beta^{-1}
+\sum_{f\ \mathrm{in\ cube}}E_f\right)\right).
$$

The cut argument preserves bounded distinguished multiplicity and uses the
pure measure only. It yields the \(\beta^{-l/2}\) gain without a signed
measure assertion.

The polynomials may use bonds in the transport segments, including bonds
touched by scalar marks. At an imaginary transport shift, ordinary factors
cost \(1+C/\beta\), while distinguished factors cost
\((1+C/\beta)T_i\). In the reflection/protection step the scalar factors
may touch protected entry interiors; the transport bonds themselves remain
nonrepeated in the transport union. Free cut colors are rejoined before
taking the auxiliary Haar supremum, so a shared scalar factor adds no
dimension cost.

The terminal bound has

$$
C_JVs+\frac12h'\log\beta+\frac{Ck'}{\beta}
-\frac12l'\log\beta
+\sum_{j\ \mathrm{protected}}
\left(\log d_j-\frac{c_1L_jl_j}{\beta}\right),
$$

apart from trace dimensions. Hence the local insertion price and the
long-edge angular gain survive the joint scalar and open-color cuts.
The proof is an integrated \(Z_4\)-unit estimate. Transfer to another
denominator or to an infinite inverse expansion requires its own spin and
convergence hypotheses.

## Scope boundaries

The two proofs validly combine unit-segment prices, long-edge splitting,
short-edge Fourier sums, scalar marks, bounded distinguished multiplicity,
and pure-gauge reflection inequalities. They do not remove the
strict-subpole and fixed-cutoff restrictions. Constants may depend on the
fixed local choices and the long-edge threshold; the insertion theorem does
not bound \(k,h,a\) through those constants.

## Gate ledger

- **C14 — partial.** The results add four-dimensional signed source control
  for both short and long transports, including singular restoration,
  scalar marks, top-row insertions, and the pure local \(\beta^{-l/2}\)
  moment gain. They do not provide the full physical massless
  source-integrability and near-zero/topological normalization on the
  interacting critical trajectory, nor a pole-uniform estimate.

- **C18 — partial.** The graph density has explicit normalized-unit
  versions in the two stated spin domains, but outside them it remains in
  \(Z_4\) units. The insertion estimate retains \(C_JVs\), fixed local
  multiplicity assumptions, and finite-cutoff order of limits. No
  all-scale critical numerator/denominator induction is proved.

- **D01 — partial.** These are fixed-cutoff graph and transport estimates.
  They do not prove convergence of the specified renormalized two-point
  family, its complete low-energy contribution, exact contacts, or a common
  critical trajectory.

- **D02 — partial.** The extension controls selected products of local
  polynomials and arbitrary finite transport lists with explicit
  short-edge and long-edge prices. It does not establish every physical
  higher joint source coefficient, full Pfaffian-minor convergence or
  tightness, or bounds independent of the stated local radius, degree,
  multiplicity, denominator, and finite-cutoff hypotheses.

- **B08 — open.** The graph estimates do not specify or solve the
  gauge-invariant critical mass condition, prove the interacting critical
  trajectory, or identify its full signed Ward numerator.

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
