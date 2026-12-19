# Independent review: site Hessian certificate

## Identity and scope

Reviewed commit `5b56ade3fd0e9b69eabbd8944ae3db44cc63b59e` (2026-12-19),
paths:

`n1/research/overlap_adjoint_20261205/overlap_site_hessian_dec19.md`

`n1/research/overlap_adjoint_20261205/overlap_site_cubature_dec19.md`

`n1/research/overlap_adjoint_20261205/check_overlap_site_hessian_dec19.py`

`n1/research/overlap_adjoint_20261205/check_overlap_site_hessian_dec19.cpp`

The historical finite site-transfer checker was replayed from commit
`63af9d17462e8e0040cbeb8cf23245aca44dbcc9`.

This is a review of the identity-background local mixed variation and its
finite cubature certificate. It is not a proof of the full interacting source
construction, nor of C14/C18 beyond the quotient obstruction stated in the
manuscript.

## Replays

From `work/susy/`:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_site_hessian_dec19.py
```

Output (Apple clang 17, strict binary64, no fast math):

```text
count 104857600000 sum -61986651.740577832 error 0.006623629771787958
```

The live assertions therefore establish the exact count (160^5=104857600000),
finite interval arithmetic, and the pre-division threshold test. The computed
center is (-61986651.740577832/104857600000), with interval radius
(0.006623629771787958/104857600000). This finite grid lies inside the
claimed ((-600,-580)\times10^{-6}) window.

Historical replay command:

```sh
git show 63af9d17:n1/research/overlap_adjoint_20261205/check_overlap_site_dec19.py \
  | python3 -I -B
```

Output:

```text
{'Hermitian Wilson': 2816, 'pole expansion': 2816, 'oriented trace': 33,
 'physical quotient': 33, 'ordered contacts': 132,
 'reflection symmetry': 18, 'Gram minors': 14,
 'flat sharpness': 18240, 'endpoint norm': 18240,
 'seam cancellation': 800}
43142 exact checks passed
```

The Hessian checker source hashes match the cubature note's pinned commit
`cc16fe42320e14868e85753f80f551f9daeb0e95`.

## Mathematical verification

The following parts are internally consistent on direct inspection:

1. The neutral adjoint color is unchanged. The two charged colors give
   conjugate determinants, and the Majorana factor (1/2) cancels their
   multiplicity two. This is distinct from the two mixed-derivative orders;
   no additional factor two is introduced in (3).

2. Each pulse contributes (N^{-1}), while the five-angle sum has (N^5)
   modes. Hence the finite expression has the stated (N^{-3}) scaling.

3. The signs of the forward and reverse hopping variations, the divided
   differences in (2), and the scalar Clifford reduction (4) are mutually
   consistent. The shifted (k_1+\pi) momentum supplies the stated bounded
   partner near either possible singularity.

4. The contour-strip assumptions, pole separation, residue bounds, and the
   displayed integrated error budget are numerically coherent. The stated
   cubature interval and error (262\times10^{-6}) imply a value strictly
   below (-300\times10^{-6}), provided those analytic bounds hold.

## Required qualifications / repairs

No failing assertion or algebraic sign error was found. The following should
remain explicit qualifications rather than being promoted to stronger claims:

- The contour argument is an analytic certificate, not tested by the finite
  checker. In particular, the claims that all six nonzero second divided
  differences obey the quoted constants, that the seam/midpoint grid excludes
  the smallest pole ball, and that the residue bound is uniformly integrable
  at (mu=0) require the inequalities written in the cubature note; the
  executable does not independently prove them.

- The limit from the finite midpoint means to the five-torus integral uses the
  stated singularity estimate and continuous truncation. It is therefore
  conditional on that convergence argument, not a consequence of the exact
  checker alone.

- The conclusion is local to the free/identity background and to the two
  staggered pulses. It establishes the stated negative mixed curvature and
  the consequent obstruction to the quoted quotient Cauchy--Schwarz step;
  it does not by itself establish the complete interacting construction or
  all C14/C18 milestones.

- The source text labels its authoring model “GPT-6”; this review uses the
  requested independent signature below and does not treat that label as
  mathematical evidence.

## Verdict

**Conditionally verified.** The exact finite checkers replay successfully, the
spin/multiplicity/sign/scaling calculation is internally consistent, and the
reported cubature certificate numerically yields the claimed strict negative
limit. The result is accepted at its stated local, identity-background scope,
subject to the analytic contour, residue, and midpoint-convergence hypotheses
being retained as hypotheses proved by the displayed inequalities rather than
as consequences of the finite checker.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
