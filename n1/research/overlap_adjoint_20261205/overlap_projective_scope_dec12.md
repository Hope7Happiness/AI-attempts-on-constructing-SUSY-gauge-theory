# Scope assessment: #305 overlap proofs

Input main: `a12e81edfbcd431d654f358c5e98c66e9dcae058`.
Assessment date: 12 December 2026.

## Reproducible source pins

Cell-covariance proof and checker:

- Commit `ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1`.
- Proof blob `2c920e6a003d6610950c14e98af1182521cee77f`, 11,577 bytes.
- Checker blob `4d6032aa660623a2115853e958e22ff4d8e10cb7`, 4,251 bytes.

Projective-source proof and checker:

- Commit `1ff26e5b21197499913ac969aeee2fba7d334e4d`.
- Proof blob `48178991b0362a71398f6f924e93c0cb01e5c857`, 11,363 bytes.
- Checker blob `d86165a1d02f44ca86072254692cd0fb64d63629`, 3,477 bytes.

The proof records also pin `aligned_terminal_sources_dec12.md` at
`1f16729e649c301c792d1d18f56cf4205ca50539` and
`overlap_arbitrary_rows_dec12.md` at
`58aa2ee6366091a50d1654a9fca5940d8cb8df5f`.

## Checker replay

Run from the repository root:

```sh
python3 -I -B - < <(git show ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1:n1/research/overlap_adjoint_20261205/check_overlap_cell_covariances_dec12.py)
```

Result: `113865 finite assertions passed`.

```sh
python3 -I -B - < <(git show 1ff26e5b21197499913ac969aeee2fba7d334e4d:n1/research/overlap_adjoint_20261205/check_overlap_projective_sources_dec12.py)
```

Result: `58909 finite assertions passed`.

## What the proofs establish

The cell proof assumes \(N=32\cdot3^j\), fixed \(n=32\cdot3^i\),
\(b=N/n\), \(0<m\le1\), and an intermediate refinement \(k\) with
\(M=k^4\). For an ordered word of degree \(h\), its fixed-resolution
measure differs in variation mass from the site-diagonal Pfaffian mixture by

$$
C_{n,h}\bigl(1+(bm)^{-1}\bigr)^{h/2}
\left(k^{-2}+\frac{k^{2h+4}}{\sqrt{\log\log\beta}}\right).
$$

The mixing matrices satisfy the displayed contraction, accretivity,
chirality, and reality constraints in the proof. If any observed site has
odd multiplicity, the displayed diagonal Pfaffian is identically zero.
Even words at distinct sites can still correlate through the law of the
mixing matrices. The stated positive trajectory with \(Nm\to0\) requires
\((Nm)^{-1}=o((\log\log\beta)^\epsilon)\) for every positive \(\epsilon\);
the error bound does not bound the even coefficients on that trajectory.

The projective proof chooses

$$
t=\log\log\log\beta,
\qquad n_*=32\cdot3^{\lfloor\sqrt t\rfloor},
\qquad \ell=N/n_*.
$$

It constructs, for every sequence after passage to a subsequence, one
stationary measurable spin field \(H(x)\) whose cell averages drive all
fixed nested-grid source coefficients. For \(Nm\to\mu\in(0,\infty)\),

$$
K_X=-\left(\frac12 1+\frac n\mu H_X\right)C^{-1},
\qquad H_X=n^4\int_XH(x)\,dx.
$$

The projective estimate uses \(k=n_*/n\). For \(n\le t\), its moving-grid
bound reduces to the two required limits

$$
\frac{n^{2h+6}}{n_*^2}\to0,
\qquad
n_*^{2h+4}e^{-t/2}\to0,
$$

and hence the stated physical smearing result for the transported fields.
Two disjoint physical supports have zero limiting pair coefficient. Odd
readings vanish for the displayed diagonal Pfaffian mixture.

## Scope boundary

The projective statement is subsequential. It says that every sequence has
at least one subsequence with a common field \(H(x)\); it does not establish
that different subsequences give the same law. Uniqueness across subsequences
is explicitly open. The result also does not give a massless normalized limit
or identify the renormalized current family. The odd-site algebraic result
does not by itself settle every renormalized odd physical correlator with
contact terms and source normalization.

## Milestone ledger

- **C14 — partial.** The positive-mass transported-source mixture is controlled
  on the stated subsequences. Massless normalized source integrability,
  near-zero control, and top-sector normalization remain unproved.
- **C15 — partial.** The overlap covariance reduction is proved for the
  selected source families. The exact blocked interaction, the generated
  interaction envelope, and membership of the next input in the required
  class are not established.
- **D01 — partial.** The proofs do not provide the complete specified
  renormalized two-point family, low-energy control, exact contact terms, and
  one common physical trajectory with a unique continuum law. They establish
  selected transported overlap source families and subsequential mixing-field
  limits.
- **D02 — partial.** The proofs do not establish the catalogued test-space
  statement for every higher joint source coefficient, the full
  Pfaffian-minor polynomial, zero-mode saturation, physical normalization,
  or convergence and tightness of the resulting source measures. The
  surviving even mixing correlations and the odd-reading statement are
  insufficient for closure.

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
