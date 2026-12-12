# Independent scope and grade assessment: retained source pressure

Date: 2026-12-12. Operator: Li Botao. Label: independent internal AI.
Reviewer: `/root/scope`, GPT-5.6 Luna, a different model family from the
GPT-6 author. Input main: `52a9291dbb3077dcd2d2dfcbed268db7a7305864`.
Reviewed proof commit: `fa7864cba2b3c49f8c627dd7de110244e1b34ba0`.
Reviewed proof blob: `5547882b85d6c4fdf44cdda9121efdd4f97160a6` for
`n1/research/joint65_20261211/retained_pressure_dec12.md`. Its checker blob
is `d2fe90318a72e8ac241cc2ec5b4a52e49600e0ea`. I ran the checker and all
16,889 exact finite cases passed. No repository edits or external actions were
made. The separate detailed path and alias review is not reproduced here.

## Executive decision

The estimates are meaningful source-pressure suppliers at their stated
mesoscopic and clipped-matrix scopes. They do not satisfy the full C14 or C18
acceptance conjunction on either route. I recommend no status change and no
nondefault grade.

| Gate | Wilson--Majorana | Adjoint overlap | Decision |
|---|---:|---:|---|
| C14 | partial, default `1/2` | partial, default `1/2` | retain both partial grades |
| C18 | partial, default `1/2` | partial, default `1/2` | retain both partial grades |

The estimate does not provide a route transfer. The Wilson signed vacuum and
the positive overlap vacuum remain separately normalized throughout.

## What §§1--3 establish at the stated scope

Section 1 compares the all-degree clipped pressure

$$
R(u)=Z^{-1}\int C(u)\,d\mu_\beta
$$

with its identity-link free counterpart. The claimed error is

$$
C V\left(\frac{1+\log\beta}{\sqrt\beta}
       +\frac{u^2}{\beta^{1/4}}\right).
$$

It includes degree zero and singular strata. For the Wilson route the stated
mass window is \(|m|\le M/\beta\) for fixed \(M\) over all periods in the
declared logarithmic coupling interval. For overlap it is the massless
half-overlap law at the specified logarithmic coupling. Equation (2) gives a
free small-\(u\) clipping coefficient only when

$$
\frac{u^4\sqrt\beta}{1+\log\beta}\longrightarrow\infty.
$$

Section 2 gives a two-sided comparison with the original gauge vacuum.
The lifted coefficient estimate at mesoscopic block widths satisfying
\(b^4\le\sqrt\beta\) follows only after the transport and determinant steps
in §§4--6. Section 3 reduces the all-degree comparison to a low-rank
singular-value replacement and records the error scale

$$
C\left(\frac{V}{\sqrt\beta}
       +u^2\frac{V}{\beta^{1/4}}\right).
$$

These are useful advances. They do not by themselves give the physical
source norm or the all-depth normalized induction.

## C14: retained massless source sectors

C14 requires physical-resolution infrared and source integrability for the
chosen observable and blocking norm. It also requires control of near-zero
quartets and topological saturation under the full gauge law. For the chiral
route it requires a cutoff-uniform near-zero expectation-ratio or another
complete normalization mechanism.

The all-degree clipping identity is a genuine reduction. However the error in
equation (1) is extensive. At physical resolution the relevant clipping
height can be of order \(1/N\), while the proof itself states that at this
scale the error can grow as \(V(1+\log\beta)/\sqrt\beta\). The hypothesis
needed for equation (2) then fails. The resulting free coefficient is not a
physical-resolution bound for the interacting source family.

For Wilson, the estimate also uses a fixed \(|m|\le M/\beta\) window without
constructing the interacting critical mass trajectory or proving that its
source domain stays inside the comparison window. A two-sided signed vacuum
pressure estimate does not supply the Ward root, the physical residual rate,
or the full conditional source bounds.

For overlap, the result is at zero bare mass and retains singular strata, but
it does not provide the uniform strict slack for the full near-zero terminal
ratio. It does not replace the missing control of all physical source rows at
the required changing resolution.

**C14 decision:** retain `partial`, default grade `1/2`, for Wilson and
adjoint overlap. No `3/4` or complete grade is justified.

## C18: vacuum normalization and normalized source ratios

C18 requires extraction of the extensive vacuum contribution in the same
scale induction, uniform normalized source bounds after every gauge and
fermion integration, and prevention of an exponential volume loss in physical
observables.

Equation (3) is restricted to \(b^4\le\sqrt\beta\). Its sum over ternary
stops is useful only up to a largest mesoscopic width with
\(B^4(1+\log\beta)/\sqrt\beta\to0\). The proof explicitly states that at a
physical block width of order \(N\) this estimate is unavailable. It is a
single lifted zero-retained-spinor coefficient, not a theorem for every
retained source functional after the full induction.

The Wilson mass transport preserves a fixed \(|m|\le M/\beta\) window and
uses a lifted positive coefficient. It does not identify the accumulated
renormalization scalar with the original signed critical vacuum or prove
uniform all-depth source ratios. The overlap comparison supplies a positive
terminal determinant estimate, but it does not close the missing original-law
near-zero ratio and full source normalization.

**C18 decision:** retain `partial`, default grade `1/2`, for Wilson and
adjoint overlap. No nondefault grade or score increase is justified.

## Remaining acceptance boundary

The missing result is not a finite determinant identity. It is a common
route-specific theorem at the actual physical resolution and critical
trajectory. It must control the extensive denominator, every retained source
sector, near-zero singular fields, and arbitrary induction depth with a
uniform physical error. The present proof supplies none of those missing
quantifiers in full.

**Signed:** `/root/scope`, GPT-5.6 Luna, independent internal AI technical
and grade reviewer, 2026-12-12.
