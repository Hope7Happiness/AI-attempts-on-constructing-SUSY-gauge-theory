# Independent review of complete overlap source amputation

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
Human operator: Li Botao. Date: 7 December 2026, Asia/Shanghai.
Author: ChatGPT GPT-6 Astra Pro, `/root/overlap_research`.
Issue #305; route `adjoint_overlap`; input main
`4a44491034477a2b1404d98f186662b70334cb5a`.

This is a separately tasked internal AI review. The reviewer identified
the unassessed B08.5 gate, discussed the boundary between amputation and
local mass identification, and requested explicit treatment of the
complete gauge-source body and vacuum-null higher-source sectors. The
author developed the theorem and exact checker. This is not external
human refereeing, a different-model-family review or formal verification.

## Exact artifacts and inherited inputs

| Artifact | Git blob |
|---|---|
| [Proof](full_source_legendre_axial_dec07.md) | `6bf054b919411cb4bde43e428df8ca2a752c26c7` |
| [Checker](check_full_source_legendre_axial_dec07.py) | `394152980e48d91ff013443d881c3150be2de82a` |
| [Author receipt](full_source_legendre_axial_dec07_checks.json) | `93212e10dbe23d0e2a0bf9f70dd4501ded55ae85` |

The reviewer read the merged full-source axial and block-contact
identities and the calibrated Ward-family construction at the input
main. The reviewer also independently read
[the PR #340 mass-insertion note at its cited commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce7c5bb3e4bae2d072b1083b7eec20d1a5a9166b/n1/research/overlap_adjoint_20261205/b085_local_mass_insertion.md).
Its elementary mass derivative is checked below; its unproved
fine-block-gap and local-output hypotheses are not imported.

## Analytic findings

**No loss of singular source sectors.** The existing quaternionic
symmetry makes both chiral nullities even, and the untwisted index is
divisible by four. Total nullity two is therefore impossible. At zero
index, a nonempty kernel also has at least four coordinates. Consequently
vacuum and two-source coefficients vanish on a singular fine field,
but charge-four and higher coefficients can survive there. The proof
uses this distinction correctly: only the two-source coefficient is
represented by a vacuum-weighted inverse. The complete integrated
polynomial is defined before any division and retains all higher
saturated coefficients.

The real bounded gauge tilts preserve a positive scalar body. That
body is retained as a separate function of the gauge sources. The
pair consisting of the body and the Legendre functional reconstructs
the original full source polynomial, so subtracting the pure-gauge
logarithm in the definition of the normalized connected polynomial
does not remove pure-gauge information.

**Uniform quantum quadratic inversion.** On the invertible fine locus
the half-overlap circle identity gives a constant Hermitian part for
the fine inverse. Its Pfaffian-weighted expression is an actual
two-source minor. Applying the original real coisometry and block
noise, and then integrating with the positive tilted gauge law, gives
`Re G_b=s_b 1`, where `s_b=(1+b^{-1})/2`. Charge transposition and
chirality Hermiticity pass through the same integration. A full
real orthogonal tree frame preserves these equalities and is explicitly
invertible; it does not restrict the field column.

Because `G_b-s_b 1` is anti-Hermitian, the norm identity (8) is exact.
It proves `||G_b^{-1}||<=2b/(b+1)` without an estimate on a fine
inverse eigenvalue. Multiplying the integrated identity by its two
inverses gives the half-overlap circle relation for `s_b G_b^{-1}`.
This is an identity for the actual integrated covariance; replacing
the non-Gaussian theory by a Gaussian is not used.

The bound does not control `G_b`, its mass or gauge-source derivatives,
or higher connected coefficients. The proof explicitly retains these
limitations. Its tree frame can be nonlocal, and the inversion theorem
does not turn that frame into a local field prescription.

**Full Legendre transform and axial signs.** An odd polynomial map
with invertible linear coefficient has a unique inverse in the same
finite exterior algebra. The degree-by-degree construction in the
proof is valid because correcting degree `2k+1` changes nonlinear
terms only at degree `2k+3` or above. Every higher interaction remains.

For the positive Gaussian exponent and left odd sources, the correct
Legendre convention is `Gamma=W-eta^T varphi`. Its variation is
`(delta varphi)^T eta`, so the inverse source is the left derivative
of `Gamma`. The reviewer independently derived this sign and the
quadratic coefficient `C G_b^{-1}`.

The centered order-four axial identity gives
`W(R^T eta)=W(eta)-s_b eta^T C^{-1}eta`. Differentiating with respect
to the original sources gives exactly (15). Substitution in the
Legendre relation gives the **positive** correction in (16), with
the full nonlinear inverse source on both sides. Applying the
transformation twice gives minus the full odd field, and its fourth
power is the identity. No continuous axial symmetry, local linear
coarse transformation or truncated-action symmetry is inferred.

**Mass insertion.** For mass-independent sources and physical kernels,
`partial_m D_m=1-D` gives the original insertion
`lambda^T C(1-D)lambda/2`. At fixed classical field the variation of
the inverse-source map cancels from the Legendre derivative. This
proves (13a), including its vacuum subtraction and all higher-source
terms. The matrix inverse derivative then gives (13b). The factor
`s_b^{-2}` bounds only the amplification of the original response;
the proof does not assume a uniform bound for that response. A fixed
physical-coupling mass derivative still needs its stated Ward
calibration and gauge-action response.

**Actual physical family and scope.** The cited calibrated-domain
proof selects one computable `K_0` in `[1,2]`, with
`beta_N=4 log(N)/K_0`, exact massless Ward numerator and nonzero
original determinant at every required cutoff. The new theorem holds
for all admitted couplings, so its application to that already
constructed family is direct. It does not replace that family by a
free or arbitrarily retuned one. The original terminal field scaling
converts the quadratic kernel to `C G_b^{-1}/(ab)`, giving exactly
the bound `2/ell` when `ab>=ell>0`.

The pure-contact example `G_b=s_b 1` satisfies the same circle and
axial identities. It correctly prevents inferring a physical pole,
wavefunction normalization, local soft-mass coefficient or terminal
spacing removal from this theorem. The new proof supplies a missing
amputation step, not the full critical local output.

## Exact independent replay

The reviewer inspected and executed:

```sh
python -I -B n1/research/overlap_adjoint_20261205/check_full_source_legendre_axial_dec07.py
```

All four complete exterior-polynomial fixtures passed in exact
rational-complex arithmetic. They use four and eight odd coordinates
at block widths one and nine. The mixtures have nonzero connected
quartics and nonzero Legendre quartics. The eight-coordinate fixtures
also include a vacuum-zero summand with a nonzero charge-four source.
Its contribution survives both transformations. For example the
unblocked four-coordinate connected quartic is `390/1681`, whereas
the corresponding Legendre quartic is `161376/2129465`; they are
not replaced by a quadratic effective theory.

The checker compares every exterior coefficient, both inverse-map
compositions, the Legendre derivative, the nonlinear axial identity,
its order four and the quadratic circle relations. These abstract
finite fixtures are not simulations of the physical lattice and do
not establish analytic uniformity. The dimension-independent bounds
and actual-family application are the written proof reviewed above.

**Verdict:** accept the full finite-source amputation theorem and its
fixed-terminal physical quadratic bound at the reviewed bytes. The
accompanying scope assessment recommends only default partial B08.5.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
