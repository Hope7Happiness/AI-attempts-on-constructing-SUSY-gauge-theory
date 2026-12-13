# Wilson #270 seam-sector and exterior-Haar scope assessment

Base input main: `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`.
Assessment date: 12 December 2026.

The proof records identify Li Botao as human operator and OpenAI Codex GPT-6
/root as derivation author. This is an independent scope assessment.

## Exact proof and checker pins

Spin-seam sectors:

- Proof commit `68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744`.
- Proof blob `487c83517fc75e063cb01e180b1bcd294fe2ea0c`, 9,758 bytes.
- Checker blob `43f06cfcccf8b7ab9ea9e5ef75210ce7b48e8269`, 4,143 bytes.

Exterior Haar averaging:

- Proof commit `cbcf381f653983200e1e6cbaad3e290ab7fb3751`.
- Proof blob `34e284740cdd87621dc10e2e04387316e662fa4b`, 9,575 bytes.
- Checker blob `1b85024d3275d3f5c6c4b46fb805de27b35e962b`, 3,689 bytes.

Pinned dependencies named by the records are
`wilson_subpole_every_period_dec12.md` at
`1a46a3cc578d25f6d10469351ebf4d58108e17f5`,
`wilson_pairing_range_dec12.md` at
`af4d7105ce10de3bee88dcba481de306d55a5523`, and
`wilson_band.md` at
`d152e8df3d961f48290fc686910e7206d4c9eae9`.

## Immutable checker replay

Run each command from the repository root:

```sh
python3 -I -B - < <(git show 68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744:n1/research/november_majorana_transfer_20261201/check_wilson_seam_sectors_dec12.py)
```

Result: `35272 finite assertions passed`.

```sh
python3 -I -B - < <(git show cbcf381f653983200e1e6cbaad3e290ab7fb3751:n1/research/november_majorana_transfer_20261201/check_wilson_exterior_haar_dec12.py)
```

Result: `1159 finite assertions passed`.

The checks cover finite character orthogonality, seam path lengths, Chebyshev
series, singular restoration, selected-support rank bounds, complex shifts,
harmonic sums, and group expansions. They do not evaluate the interacting
gauge integral or prove critical-domain induction.

## Spin-sector estimate

Fix \(K>0\), \(\beta=4\log N/K\), \(V=N^4\), a strict
\(0<b<b_{\rm pole}\), and \(-b/\beta\le m\le m_1\), with \(m_1>0\).
For the original undivided minor \(I_m^\eta(H)\), let \(S\) be a subset of
the four seam directions. The proof defines \(L_S\) as the least total
length of row-pairing paths plus closed walks whose odd seam crossings are
exactly \(S\). With \(\rho(H_i)\) the stated sitewise row cost,

$$
\frac1{Z_{\eta'}}\int |f|
\left|\frac1{16}\sum_{\eta}\chi_S(\eta)I_m^\eta(H)\right|d\mu_\beta
\le
4C_1^k\sup_U\left(
|f|e^{-\kappa L_S/\beta}\prod_{i=1}^{2k}\rho(H_i)\right).
$$

The row and spectator functions may depend measurably on the full gauge
field and are common to all spin choices. At zero rows \(L_S=N|S|\).
Character inversion gives the vacuum seam estimate

$$
\frac1{Z_{\eta'}}\int|p_m^\eta-p_m^{\eta'}|d\mu_\beta
\le Ce^{-\kappa N/\beta}.
$$

The proof lifts singular fields by the marked positive mass, constructs a
Chebyshev logarithm for the ratio to a fixed seam, and restores the original
negative exponent through all onsite pair factors. The character average
removes every Taylor term below \(L_S\). The finite checks verify these
algebraic mechanisms, including singular restoration.

This group expansion is valid at fixed cutoff: the sixteen characters are
orthogonal, selected path hops and closed walks carry the seam character,
and the length cost counts the complete ordered paths. It does not supply a
bound uniform as \(b\) reaches \(b_{\rm pole}\), determine the critical Ward
sign, or prove an interacting trajectory.

## Exterior Haar estimate

Keep the same strict-subpole band and select \(L_j\ge1\) bonds in each
Wilson word, each selected exactly once and disjoint across words. Bends,
adjacent selected bonds, and common faces are allowed. Every intervening
factor and every row is a measurable function of the untouched links
\(U_{\rm out}\) alone. If \(R_H\) is the exterior supremum of the row
product, the induced complex measure obeys, for \(L_j\ge C\beta\),

$$
\left\|\nu_H-\nu_{H,\mathrm{out}}\,dW\right\|_{\mathrm{var}}
\le
2C_1^kR_H
\left[\prod_{j=1}^a(1+Ce^{-cL_j/\beta})-1\right].
$$

The selected-bond sets are disjoint, so conditional Haar invariance makes
the word variables product Haar after the exterior links are fixed. The
complex shift changes only endpoint blocks:

$$
\operatorname{rank}P_E\le24L,\qquad
\Delta=P_E\Delta P_E,\qquad
\|\Delta\|\le C|\tau|,\qquad
\|\Delta-i\tau\dot D\|\le C\tau^2.
$$

The weighted inverse and Hilbert--Schmidt bounds give a cost
\(C\beta L\tau^2\), rather than an operator-norm cost
\(C\beta^2L\tau^2\). Fourier inversion over \(SU(2)\) representation
labels costs \((l+1)^3\) per label, and

$$
1+\sum_{l\ge1}(l+1)^3x^l
=\frac{1+4x+x^2}{(1-x)^4}\le1+Cx
\qquad(0\le x\le\tfrac12).
$$

Thus the exterior-variation estimate and its fixed-cutoff continuity in the
prescribed Wilson variables follow. This validates exterior averaging for
the stated disjoint selected bonds and untouched-link spectators, including
bends and common faces.

The later conditional normalization is narrower. For a complete straight
list on \(N=nb'\), the proof obtains

$$
2\left[(1+Ce^{-cb'/\beta})^{4n^4}-1\right]
$$

for the vacuum density deviation. Division at a prescribed \(W\) is allowed
only when this exact vacuum density is bounded away from zero, for example
when the displayed quantity is at most \(1/2\). The estimate is not a
uniform division by an arbitrary exterior marginal. An exact block kernel
or a row probing selected fine links inside a product requires a separate
estimate.

## Scope of the all-period endpoint exclusion

The seam proof transfers the physical-word exclusion from
`wilson_band.md` to all integer periods using the single-minor estimate.
Its conclusion is conditional: under the stated physical-word hypotheses,
no fixed strict-subpole band can be the nontrivial supersymmetric trajectory.
It does not exclude a sequence whose parameter approaches
\(b_{\rm pole}\), prove what happens at the pole, establish a critical Ward
sign, or locate a physical trajectory. The exterior theorem likewise states
that it has no pole-uniform lower bound and no critical-domain or full
conditional induction claim.

## Milestone ledger

- **C14 — partial.** The proofs add all-seam fixed-cutoff minor control,
  singular-field restoration, and exterior source averaging for disjoint
  selected bonds. They do not provide the physical massless
  source-integrability and near-zero/topological normalization on a
  critical trajectory, nor any estimate uniform at \(b_{\rm pole}\).

- **C18 — partial.** Seam ratios and fixed-\(W\) exterior decoupling are
  controlled in the strict band. The fixed-\(W\) normalization requires an
  explicit vacuum-density lower bound, and the results do not provide the
  all-scale normalized source induction or a critical endpoint ratio.

- **D01 — partial.** The exterior theorem controls selected Wilson
  transports against untouched links at fixed cutoff. It does not prove
  convergence of the complete renormalized two-point family, its
  low-energy limit, exact contacts, or a common critical trajectory.

- **D02 — partial.** Character expansion and exterior Haar averaging support
  selected higher source coefficients with explicit representation and
  length costs. They do not establish every physical higher joint
  coefficient, full Pfaffian-minor convergence/tightness, or source bounds
  without the stated disjoint-bond, strict-subpole, and fixed-cutoff
  restrictions.

- **B08 — open.** The endpoint exclusion is conditional and leaves the
  critical renormalization condition, trajectory existence, pole behavior,
  and critical Ward-sign identification unresolved.

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
