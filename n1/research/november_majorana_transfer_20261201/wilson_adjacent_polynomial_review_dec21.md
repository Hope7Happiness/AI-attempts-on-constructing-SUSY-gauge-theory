# Independent review of the Wilson adjacent-polynomial proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `b8f14dc898c73b9f4e04be77892b9c2a38876fa3`.

Proof input main: `d3529c68751f59cd7086b320c8e428fb224bf428`.

Proof blob: `4a9f49bd18e8a477308fe156858796117ff99be2`.

Checker blob: `f7354f631082961f748b8fbbb24b4d920a3d34c8`.

The checker was extracted from the pinned commit into a scratch directory and
replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_adjacent_polynomial_dec21.py
PASS 42382 exact assertions
```

The finite replay checks the Bessel shift series, Casimir jumps, product-rule
identity, spherical harmonics, left-field signs, projected signs, ordered
Taylor-product truncation, tail accounting, adjoint path reversal, maximum
label shift, noncommuting two-sector trace identity, two-cut Holder bound, and
the radial input domain.

The complex interpolation is structurally correct under its stated small disk
hypothesis. The integer Fourier integral gives `R_beta(n/beta)=I_n'/I_n`.
Contour displacement by `i arsinh(z)` leaves the endpoint joining segments
exponentially suppressed and gives a uniform Gaussian denominator on a fixed
small disk. Evenness then supplies the even Taylor series and Cauchy bounds.
The argument requires the claimed uniform real-part estimate on the joining
segments for complex `z`, which is an analytic input rather than a finite
checker consequence.

The ordered truncation uses the exact identity
`-2[C,X]+X/2=-X+4 sum_i (D^i X)D^i`, with the adjoint metric. The two
shift ratios and Casimir jumps in equation (3) give equation (5) with the
correct signs. Taylor order is accumulated in the ordered product without
commuting derivatives through later link factors. The checker verifies the
list count, product reconstruction, truncation prefix, tail price, and reverse
path for many label sequences.

The two thermal-cut estimates keep the input and output sectors distinct.
The low-label input estimate uses the tail bound only after all intermediate
labels are bounded by `u+d`. The high-label output estimate uses the static
multiplicity tail and follows shifts backward for the adjoint. The stated
small choices of `theta` and `eta` can reserve the exponential tail against
the polynomial operator growth. The final two-cut Holder inequality has the
correct eigenvalue ratio and trace-factor structure. No background fermion
inverse is introduced.

The intertwiner assumptions are essential and are stated: `A` maps sector one
to the fixed output sector `R`, is a bounded-charge sum of link words, and the
extra slots are bounded in number, degree, and separation. The kinetic
eigenbasis argument is valid on the positive-eigenvalue domain, with the
zero-dimensional output treated separately. The direct-sum charge and Fock
maps remain outside the link differentiation, and the operator order is
preserved.

No finite interpolation, truncation, thermal-cut, adjoint, intertwiner, sign,
or Holder defect was found. The exponential estimate remains conditional on
the cited one-link kinetic bounds, all-period label tails, static multiplicity
estimate, and critical-product ratio. It does not cover word degrees outside
the stated `d <= eta beta` regime,
large charge without the stated linear scaling, arbitrary sector maps, or a
continuum renormalization statement.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
