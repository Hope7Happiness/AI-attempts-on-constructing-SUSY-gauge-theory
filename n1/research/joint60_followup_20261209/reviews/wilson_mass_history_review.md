# Independent review of complete scalar-mass and gauge-history bounds

Reviewer: OpenAI assistant `/root/score_audit`, distinct from authors
`/root/wilson_construction` and `/root`. Date: 2026-12-09. This is an
internal AI analytic review, not an external human report or a
different-model scoring review.

## Reviewed files

Input main commit: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
Input tree: `e4852d420cb2baca041978d3710957623b5ae9a2`.

| File in `../wilson/` | SHA-256 |
| --- | --- |
| `local_mass_history_bound.md` | `d8669d845bdf53e6647253252d9accd57028876b20cea7de4d1923e0a7a64778` |
| `check_local_mass_history.py` | `757a63b27d8b7453c9abfa4690e6175c3858b826167e25398be669acc7a9f1e5` |
| `local_mass_history_sources.json` | `4ca1a4cfa0804c538446572e7d4898d5fc94026d344abcf3a1d39722c3c923e0` |
| `local_mass_history_checks.json` | `d702927836f7da0b7c7da673dcba746be1070713f58f59fb9a80864cc9af5139` |
| `joint_complex_scalar_gauge_sources.md` | `05f0d2e163849f9576286e292a7ae7741e040adb6e71bfa9c306e3d28084cc27` |

## Pointwise complete mass polynomial

The charge relation remains valid for a different scalar mass at every
spacetime site. Accretivity of the complete Wilson operator gives a
strictly positive Hermitian part whenever every mass has positive real
part; consequently its determinant and its undivided normalized
Pfaffian are nonzero on that product of half-planes.

For real profiles, gamma-five Hermiticity makes the determinant real.
Equality of the squared Pfaffian polynomial and its coefficientwise
conjugate is a polynomial identity, since it holds on the real open
orthant. The integral-domain property and the coefficient one of
`product_y delta_y^6` fix the real sign of the whole polynomial. Its
sign on the positive real orthant is positive by connectedness and its
positive leading value on a uniform large mass. I requested that this
last sign argument be stated explicitly; the reviewed version does so.

The included differentiation argument is sufficient to establish the
needed coefficient theorem without treating it as an empirical
property of the fixtures. A leading coefficient is a locally uniform
zero-free limit, and hence is either nowhere zero or identically zero.
Choosing the actual highest degree excludes the latter. This prevents
degree drops on the domain. Gauss--Lucas then preserves the zero-free
domain under nonzero derivatives. At positive real values of the other
variables, all real linear and conjugate quadratic root factors have
nonnegative coefficients. Successive derivatives are therefore
nonnegative on the positive orthant. Their boundary values at the
origin give every coefficient, with its factorial. The proof covers
all site variables jointly, including zero vacuum coefficients and
complete saturation.

The review does not infer positivity of a trace of three or more
positive time-dependent factors. The all-time coefficient sign here
comes from the complete spacetime polynomial, while the earlier local
mass transfer theorem supplies its absolute integrated coefficient
bound. These are separate arguments.

## Absolute source norm and the negative tube

The triangle inequality applied to each translated polynomial
coefficient gives the majorant at `|m|`. Summing all degrees with
nonnegative radii gives exactly the positive-profile polynomial; it
does not divide by an individual vacuum Pfaffian. The earlier
local-mass theorem bounds its gauge integral by
`Z_|m| product_y (1+r_y/(1+|m|))^6`. The inherited mass comparison
then divides by the original positive physical partition `Z_m` with
the factor `((1+|m|)/(1+m))^(6V)`. A bounded measurable function of
the full gauge history can be included before this integration with
only its supremum norm. Thus the stated improvement is stronger than
the earlier absolute value of an already integrated coefficient.

The empty coefficient yields the actual total variation budget. Its
strict finite-volume estimate follows from
`12/11 < 263/240 < log(3)` and is valid throughout
`-1/(12V) <= m <= 0`. The earlier charged-sector bound has loss below
two there and is already stronger for that different purpose. The
reviewed note explicitly attributes it to prior work and requests no
credit from repeating it.

## Joint complex scalar and gauge variations

I separately checked the companion note's deductions. Each plaquette
energy is in `[0,2]`, so its complete exponential coefficient costs
`2^j/j!`. Combining that bound with the pointwise positive scalar
coefficients gives the complete mixed series budget. Removing only
the common constant coefficient gives the displayed difference from
one and its zero-free neighborhood. The bounded gauge-history
function is assumed independent of the source parameters, as needed.

There are `6V` plaquettes with the original multiplicity. Consequently
the simultaneous radii `1/(12V)` and `1/(192V)` give the budget
`exp(1/2+1/16)`. The strict comparison
`9/16 < 4/7 < log(9/5)` proves the stated constants `4/5`, `1/5`,
and `9`. Cauchy's formula on this closed polydisc gives both mixed
response bounds with the factorials and radii shown. The power-series
logarithm fixed at the undeformed point has modulus at most `log(5)`;
the partition is zero-free on the whole domain, so this branch is
well-defined. These statements concern the original scalar and gauge
responses, not a Ward probe determinant or a continuum normalization.

## Reproduction and limits of the checker

I independently ran the final command from the repository root:

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_local_mass_history.py
```

It passed **1,135 exact assertions** and verified the **seven** input
source files against their immutable Git blobs, byte counts, and
SHA-256 hashes. I read the checker as well. The complete dimensions are
12, 24, and 24; the independent mass coefficient counts are 7, 49, and
49. The last thermal-holonomy fixture has zero vacuum coefficient,
39 positive coefficients, and full-saturation coefficient one.
Independent off-grid Pfaffians and determinants check the interpolation.
All spin and adjoint-color coordinates are retained. These finite
checks are algebraic fixtures, not interacting Haar integrations.

An earlier replay stopped at a SymPy Boolean-to-integer reporting
conversion. The author corrected that ordinary implementation error
before the successful independent replay. The final source replay also
uses the exact repository bytes, rather than locally altered trailing
whitespace. Neither issue changes the analytic argument above.

The companion complex-source inequalities were checked analytically
here; the local-mass checker is not represented as an independent
numerical verification of complex Haar integrals or Cauchy estimates.

## Disposition

Accepted for the complete local scalar-mass source family, arbitrary
bounded whole-history gauge spectators, the explicit original signed
normalization budget, and the stated joint complex neighborhood.
The complete ordinary-gluino and current hierarchy, conditional source
norms, physical composite renormalization, tuned critical trajectory,
and the remaining C14/C18 clauses are not supplied. This is stronger
evidence for already partial gates and earns **no additional score**.
