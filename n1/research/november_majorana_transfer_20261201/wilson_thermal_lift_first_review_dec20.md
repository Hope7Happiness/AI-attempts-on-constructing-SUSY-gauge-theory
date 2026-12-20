# Independent technical audit of the Wilson thermal lift

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `7afaa9bb045e70cb215c713b53ff45d7255400f2`
Proof blob: `7c05b0d40beb35234519b51e35bd699363265836`
Checker blob: `bdea0b0a31343d66ccb2a4904877811f8b151fa6`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_thermal_lift_dec20.py
```

Output:

```text
PASS 6950
```

## Positive lift and deconvolution

The square-zero quadratic directions are algebraically consistent. Even exterior quadratics commute, the diagonal/pairing basis spans the stated real symmetric and complex-skew local directions, and the signed product average reconstructs the finite polynomial inverse convolution. The checker verifies the square-zero identities, sign-character orthogonality, finite convolution inversion, saturation words, and positive finite Fock contacts.

The uniform positivity estimate in (3) is plausible under the stated local norm and bounded-incidence argument: restrictions of a one-body vector to the six incident bonds control the global perturbation without a volume factor. The triangular positive-factorization and the $W^\dagger W$ representation remain conditional on the cited signed-pressure positivity theorem and its exact coherent-variable normalization. The finite checker does not establish those analytic operator statements.

## Concrete error in the spatial-square bound

Equation (5) claims

$$
\left|\log\frac{|v(U')w(U',Y)|}{v(U)w(U,Y)}\right|
\le C_J\beta\sum_e u_e^2
$$

and justifies the absence of a linear term by saying that every SU(2) half-trace is real along the real rotation path. Reality does not imply a zero first derivative. For example, with one plaquette factor and $X=\sigma_3$,

$$
\frac12\operatorname{tr}\bigl(e^{\mathrm{i}u\sigma_3}e^{\mathrm{i}\theta\sigma_3}\bigr)
=\cos(u+\theta),
\qquad
\left.\frac{d}{du}\log|\cos(u+\theta)|\right|_{u=0}=-\tan\theta,
$$

which is nonzero for generic $\theta$. The same issue applies to the kernel factor $w(U',Y)$ when $U_eY_e^{-1}$ is not at a stationary point. Thus the asserted quadratic-only estimate is false for arbitrary $U,Y$ and arbitrary link directions.

The concrete repair is to add a linear term, for example

$$
|\log(|v(U')w(U',Y)|/|v(U)w(U,Y)|)|
\le C_J\beta\sum_e(|u_e|+u_e^2),
$$

or to state and prove a genuine stationarity/cancellation condition eliminating the first variation. Subsequent uses that require a purely quadratic spatial source cost cannot use (5) unchanged. The checker does not test first derivatives of the gauge or kernel action and therefore misses this defect.

## Gauge normalization and contact scope

The coherent rescaling and cancellation of the $(2\kappa)^{6N^3}$ Berezin factor are stated consistently, and the contact calculation preserves the original coherent order under the positive $W$ factor. The final paragraph correctly does not infer a pointwise sign of the spacetime Pfaffian. It also does not establish that the spatial-square estimate survives after adding the necessary linear term.

The result is a finite-cutoff positive spatial representation retaining coherent insertions. It does not by itself provide a volume-uniform normalized source comparison, a physical continuum limit, or completion of C14/C18/B08.5/D01/D02. Those scope limits remain explicit in the packet.

## Finding

`PASS 6950` for the submitted finite checker, but the proof has a concrete analytic error in Eq. (5): the claimed absence of the linear displacement term does not follow from reality of SU(2) traces and is generically false. The bound requires a linear term or an additional stationarity/cancellation hypothesis. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
