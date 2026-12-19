# Independent scientific scope review: site-transfer obstruction

## Revision and inputs

The checked repository revision is exactly
`fac9e87d951ac030e2681b6051b8574edbedd61f` (`git rev-parse HEAD`), titled
“Specify complex pulse contour margins and finite-coupling neighborhoods”.
Relative to `d2096f3822bf942bbb0654e51d04a78d1d9066fe`, the new
`n1/research/overlap_adjoint_20261205` research packet contains the site flux,
quotient, source, Hessian/cubature, twist/layer/fiber, and obstruction notes
and their finite checkers. The present review focuses on
`overlap_site_obstruction_dec19.md` and compares its claims with the live
`n1/milestones/ledger.json`.

No repository file was modified. No grade or score is changed here.

## Scientific disposition of the new obstruction

The obstruction is a finite-cutoff site-reflection result for the massless
adjoint-overlap law, not a statement about every source form or a continuum
limit.

The mixed-Hessian input gives a negative cross curvature at the identity
background. The simultaneous colour reversal and time reflection imply that
the quadratic difference between the `(a,-a)` and `(a,a)` pulse choices is
`-2 a^2 partial_s partial_t log p(0,0)`. The negative curvature therefore
gives a fixed small `a` and an extensive ratio
`p(a,-a) >= exp(c_0 N^3) p(a,a)`. The angle sign and factor of two are
consistent.

The singular mixed join uses `R=i sigma_1`. Its action on the third adjoint
colour cancels the thermal spin sign, leaving a constant spinor in the
zero-eigenvalue sector of the half overlap. Thus the mixed physical vacuum is
exactly zero, while the terminal top coefficient is bounded below by the
ordinary mixed vacuum after the projection-path estimate. The localization
with stabilizer-breaking boundary perturbations, invariant orbit bumps,
conditional normalization, and Stone–Weierstrass approximation is sufficient
for the two finite-cutoff half tests stated in the note.

The last edit makes the inherited contour margin and finite-coupling
neighborhood quantifiers explicit. The result is therefore accepted as a
conditional site-reflection obstruction with these boundaries:

- it applies to the site-reflected source form with spatial boundary links
  allowed;
- the contour, layer, and terminal-normalization estimates are imported
  hypotheses of the packet;
- for each finite beta, the sufficiently-large-cutoff threshold and local bump
  neighborhoods may depend on beta, while the exponential rate is claimed
  independent of beta;
- the complement of the localized neighborhoods and the unrestricted test
  `f=1` are not controlled;
- no link-reflected source theorem, continuum theorem, or supersymmetry claim
  follows.

## Comparison with the live ledger

The current ledger disposition is compatible with the obstruction and is not
altered by it.

### B02

For `adjoint_overlap`, B02 is recorded complete only via the asymptotic
alternative: the normalized reflected form has a negative defect bounded by
`exp(-N^2)` in the stated weighted coefficient budget, while exact positivity
fails. The present site obstruction is a concrete finite-cutoff massless
site-reflection witness and supports that “exact positivity fails” clause. It
does not replace the recorded complete asymptotic alternative, and it does
not transfer to the `wilson_majorana` route. The Wilson B02 exact-transfer
closure remains a separate route-specific result.

### B08.5

B08.5 remains partial for `adjoint_overlap`. Its acceptance requires the actual
critical trajectory to remain in the complete physical-source/locality domain
and requires identification of the physical zero-soft-mass condition with the
full renormalized local soft-mass coefficient, including induced higher
fermion terms and physical normalization. A site-reflection obstruction at a
free/identity local test does not address these requirements. No B08.5 credit
or downgrade is justified.

### C14

C14 remains partial. The obstruction is not a bound on the complete massless
source sectors under the full gauge law; it actually exhibits a negative site
reflected form and a separate terminal-top amplification. It does not prove
the physical source normalization or the missing complete physical-resolution
integrability. The ledger's remaining C14 condition is unchanged.

### C18

C18 remains partial. The new construction does not provide a uniform vacuum
normalization or normalized source-ratio estimate through the multiscale
induction. A zero mixed vacuum and a large terminal coefficient are local
counterexample data, not a replacement for the missing common-history
normalization theorem.

### D01 and D02

D01 remains partial: the obstruction does not control the opposite-Weyl
propagating block or the other renormalized gauge-invariant two-point
functions. D02 remains partial: it does not address the unmodified charge-four
kernel, physical normalization, the zero-valence-mass limit, or a separated
continuum four-point function.

### D07

D07 remains partial. The site witness is finite-cutoff and does not pass a
complete reflected hierarchy through the continuum limits. Arbitrary
positive-time histories, independent time profiles, odd gluino signs, and the
full contact/zero-mode source family remain outside the result.

## Final verdict

**Accepted as scope evidence, with no ledger conflict and no grade change.**
The packet establishes a technically coherent finite-cutoff obstruction to
exact site reflection positivity for the massless adjoint-overlap law, under
the imported contour/layer hypotheses and explicit finite-beta neighborhood
quantifiers. It supports the ledger's existing adjoint-overlap B02
asymptotic-negative-defect status and leaves B08.5, C14, C18, D01, D02, and
D07 at their recorded partial/open scopes. It does not establish a global
continuum obstruction, a Wilson-route obstruction, or an unrestricted
physical source theorem.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
