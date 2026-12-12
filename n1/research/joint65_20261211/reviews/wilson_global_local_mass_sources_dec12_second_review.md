# Independent review: the joint global and local Wilson mass domain

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/existing_credit2`, 12 December 2026, America/Los_Angeles.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root`.
Input main: `ed62429208e2c7aa478ad453887eff4bdad61bb3`.
Issue #270, `november-majorana-source-pressure-20261201`.
This is a separately attributed internal AI analytic and executable
review, not external refereeing or a different-family grading approval.

**Disposition: accept the joint domain, coefficient estimates and mixed
derivative theorem at their stated original-law scope.** The existing
local-source theorem and PR #521 retain their original credit. The new
composition grants no milestone completion or score increase.

## Frozen artifacts

| Artifact | Git blob | SHA256 |
|---|---|---|
| `wilson_global_local_mass_sources_dec12_second.md` | `f246859438d46e11e2b3d04c5d7573d5cc25f518` | `b6487109440eddaf201202361343d77cf2458a4b498c5f28a8726ba6bc088fe8` |
| `check_wilson_global_local_mass_sources_dec12_second.py` | `d1397c607bf20ed940d5c1948f7df1fb7209b8e8` | `997af8cc716ba61a6698b79e6aab6dbb1c829ba3d2b6eb54dbc4e7684a04be13` |
| `wilson_global_local_mass_sources_dec12_second_checks.json` | `c7eb6122b49202f02d47451b07e7db70bb4af18c` | `b871181f66d10b59da43c063ae7e7e95c293d0d2a752d2863eade7654946348e` |

## Full local coefficients and complex domination

I read the original PR #93 local-mass proof and its distinct scope review,
the full positive transfer-polynomial construction, the actual thermal
mass-response input and PR #521. The local Cauchy–Binet proof already
gives positive operator coefficients in every physical site variable.
The six coherent coordinates at each site represent all twelve original
Majorana generators. Coefficients must be grouped into their physical
site-scalar combinations before using gauge invariance, as the new
proof does.

For each local degree list, the coefficient at complex homogeneous
mass is a finite sum of the same positive operators multiplied by
positive real weights and phases of modulus one. Direct-sum
Cauchy–Schwarz gives equation (7). Its real coefficient is bounded by
the existing binomial order estimate at mass exp(tau+s)-1. The bounded
relative quadratic form therefore has norm at most the complete
binomial product in equation (8). A lower spectral gap of the thermal
transfer is not assumed.

In a product of N_t relative factorizations there are N_t-1 interior
full transfers and two end half-transfers. Schatten Hölder with
exponents N_t for the interior factors and 2N_t for the end factors
gives precisely Z(tau+s) in trace norm. This proves (9) without any
cyclic-invariance claim for trace norm. Cyclicity may separately be used
for the scalar trace. Inserted bounded marks keep their actual norms
and their prescribed time order.

Summing the entire binomial polynomial proves (10) and (11).
The difference in (11) omits the zero-degree term only from that
difference; it removes no physical source from the generating
polynomial. In particular the coefficient with local degree six and
every shared-time saturation contact remain.

## Joint zero-free constants and derivatives

On the inherited homogeneous radius r/4, the pressure-centered vacuum
deviation is at most 1/6 and the real comparison costs at most 8/7.
The proposed local sum budget implies a binomial envelope at most
16/15. The exact arithmetic is

\[
\frac16+\frac87\left(\frac{16}{15}-1\right)=\frac{17}{70},
\qquad 1-\frac{17}{70}=\frac{53}{70},
\]
\[
\frac87\frac{16}{15}=\frac{128}{105},
\qquad
\frac{128}{105}\frac{70}{53}=\frac{256}{159}<2.
\]

The exponential factors in the original partition lower bound are
retained, so the estimate is in actual original vacuum units. Its
strict positive margin gives holomorphy of the normalized ordered
operator on a neighborhood of each compact closed smaller polydisk.
Banach-valued Cauchy therefore gives (17), including all denominator
derivatives. The normalized quotient can have derivatives beyond the
local degree-six numerator, and the proof correctly keeps them.

At real time-dependent masses the ordered product need not be positive
or self-adjoint. The note correctly calls it a normalized ordered
operator, reserving the positive density interpretation for the
homogeneous real center. It also differentiates any mass-dependent
mark rather than silently holding that mark fixed.

The homogeneous logarithmic increment and additive local increments
are separate coordinates. The local domain is an absolute sum budget;
it is not a support-independent maximum-norm neighborhood. The existing
uniform pressure response alone does not control arbitrary spatial
mass profiles, and the present proof neither assumes nor concludes
that stronger statement. A physical scalar source still has the
existing support and lattice-spacing cost of the local-source input.

## Executed checks and scope

I independently executed:

```sh
python -I -B n1/research/joint65_20261211/check_wilson_global_local_mass_sources_dec12_second.py
python -I -B n1/research/intrinsic_covariance_20261125/verify_local_mass_sources.py
```

The new checker passed **43,282 exact assertions**, including five
immutable input-blob checks. Its stdout matches the frozen receipt
byte for byte. The tests include all 49 local degree pairs in the
two-site positive-coefficient fixtures, complex coefficient forms,
ordered three-time source polynomials with saturation, mixed global
and local derivatives, and the rational constants above. These finite
fixtures retain their whole matrix spaces.

The old local-source checker also passed on its complete 64-dimensional
Fock specimen, including all twelve Grassmann coordinates, its 64
positive multiaffine coefficients, all seven scalar degrees and 384
mixed coincident identities. This is an inherited replay and is not
added to the new assertion count. Its reported proof SHA256 is
`64878b8b104f2fb50bb86ee2108def0a451ca90deca360361dc779c6c8ca8119`
and checker SHA256 is
`1b9e035d37e4382010b9bbecdec467f68f481433c72d872e7bf116655ce768e9`.

The bounded marks clause requires an actual bounded holomorphic
realization with its complete norm. It supplies no such bound for every
physical current, arbitrary joint gauge spectator or conditional
coarse ratio. The global radius still shrinks with the cutoff. The
actual Ward root and determinant, physical scalar and current
renormalization, generated interaction domain, and donor all-stop
budgets remain unproved. The theorem therefore does not complete B08.5
or C14–C18. No physical Haar integration or Lean build was performed.

Signed: ChatGPT GPT-6 Astra Pro, `/root/existing_credit2`, distinct
internal AI review under Li Botao's authorization.
