# Stage 40: actual averaged-kernel four-gluino vertex

**Human operator:** Li Botao. **AI author:** GPT-6 Astra Pro, quartic subagent.
**Parent task:** [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).
**Related bounded queue item:** [Issue 11, C07](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/11).

- Route: `wilson_majorana`; existing milestone: **C07**, weight one.
- Assessed ledger input: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
- Analytic proof input: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
- Output scope: `n1/research/stage40_20261124/quartic/` only.
- Exact model: Wilson gauge action; one complete adjoint Wilson Majorana field;
  the normalized 81-path compact gauge kernel with parameter one; the original
  normalized fermion kernel; bare mass zero and thermal temporal spin structure.

## Unchanged acceptance

1. Derive the complete fourth Grassmann-degree coefficient of the conditional
   coarse density.
2. Bound its full spin/color/position kernel in a stated rooted local norm
   under the actual gauge integration, not only a trace or one contraction.
3. Track the conditional law and include the source-free physical Pfaffian
   whenever the physical gauge law is claimed.

The old C07 coefficient formula used a thin-edge constrained fiber with 240
free links per cell. C11 now uses the normalized averaged kernel and 244
nonforest links per cell. This task first fixes that measure interface.

## First missing estimate and proof mechanism

The full compact covariance between two separated Schur-response pairs still
needs a volume-independent spatial estimate. The new whole-compact averaged
kernel coercivity, proved in the companion compact lane, supplies local tails
and a fixed-volume Laplace limit. The C11 small-field theorem supplies a local
connected norm inside its actual good domain. Neither statement alone gives
the complete covariance bound including its compact complement.

This packet proves the exact new-law coefficient identity; the complete
leading four-gluino exchange and its rooted norm; its actual compact-law
fixed-volume limit; and a nonzero exact rational example on the complete
3-by-3-by-3-by-3 lattice. The full finite polynomial has 495 degree-four
coefficients; all are computed. The nonzero example excludes any claim that
conditional averaging merely replaces the Dirac operator by its mean.

Counterexample checks retain the existing rough-exterior obstruction: a
marginal tail cannot be replaced by a supremum over arbitrary exteriors.
The proof does not make that replacement.

## Acceptance status

**C07 remains partial, zero additional completion points.** The full compact
finite-volume leading vertex is proved and nonzero; its complete finite-
coupling remainder has not been controlled in the uniform rooted norm on
all admissible coarse backgrounds. That is the next estimate, rather than
another calculation of the already explicit Gaussian coefficient.

The requested score of 40 does not change this acceptance condition.
