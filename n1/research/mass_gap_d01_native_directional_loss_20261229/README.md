# Low modes missed by two stable observations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) ·
[opposite-Weyl question 908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908) ·
adjoint overlap D01.2 and XuGap U08–U09 ·
[pinned main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/60696a973e8ccd5eaf837e1c178c900ed78f16a6)
· human operator Li Botao · OpenAI Codex GPT-6 /root · 29 December 2026 UTC.

The target is the low, opposite-Weyl contribution to the
original physical two-point function with all the prescribed
transport and contacts. A smooth observation on the original
links has been proposed as a way to isolate its high complement.
We test that proposal on the original all-axis antiperiodic
torus of side $n=32b$, $b=3^j$, with one massless adjoint
Majorana field and the half-overlap. The two observations are

* $Q$, the measured coisometry on the actual concatenated
  ternary paths, before multiplying by $b^{-1/2}$, and
* $N=\sqrt b\,S$, the comparison using four centered boxes
  and the 24 coordinate orders **directly on the same links**.

The second is an auxiliary single step at this width. It is
not a model for the full composition on generated gauge
histories. Neither the measured observable nor the regulator
is changed.

## What is proved

| Question | Result |
|---|---|
| Can the two columns be interchanged on the low spectrum? | [Spokes](spokes.md) constructs three families at strictly positive Pfaffian. On the eight constant charged directions the smooth column can vanish while the measured one has lower bound $1/2$, the roles can reverse with lower bound $9/10$, and both can vanish together. |
| Are these actual overlap modes? | [Spectrum](spectrum.md) proves the eight true low singular values are $(1+O_B(1/b))/(2b^4)$, four in each chirality for the singular projection, with the rest at least $c_B/b$. Its angle from the trial space costs $O_B(b^{-5/2})$. The proof uses a three-dimensional transverse Fourier sum on the sparse lines. |
| Is the joint failure a row-rank defect? | [Joint](joint.md) gives a uniform right inverse for the pair of observations in all three families. In the last, eight joint-kernel trial directions have squared energy $O_B(b^{-5})$. |
| What is the physical difference? | [Readout](readout.md) gives a separated gauge-invariant opposite-Weyl sharp pair of order $b^3$ with the measured transport, versus $O_B(b^{-2})$ with the smooth one on the same window. It includes the contact check, the undivided coefficient, stability under perturbation and both exponential probability bounds on the resulting neighborhoods. |
| Is there a bounded alternative test? | [Directional](directional.md) sandwiches the loss between $F+V_o$ and $4F/3+V_o$ on every field, with the sharp one-axis factor. The tests keep all intermediate restrictions and the variance across orders. |
| What high control would this give? | [Penalty](penalty.md) gives sharp kernel and soft-penalty gaps, counts including poor directions, and inverse-power bounds on arbitrary source columns. |
| Can the earlier sufficient curvature conditions be imposed at physical width? | [Pressure](pressure.md) shows on a common event with exponentially small exceptional weight that the signed upper test of #1449 would require an empty low window. The least smooth loss and the least single-order rooted transport error squared both have lower bounds of order $1/\beta$ and lower tails to zero. |
| What remains in a screened estimate? | [Screening](screening.md) tests the signed inverse trace of #1452, keeps the actual kernel quotient, and derives two-sided response counts on a fixed finite source space. Equations (6)–(8) give a sufficient projected moment for the repeated quaternion line. |

**Limit of these results.** A family of actual support
counterexamples rules out a uniform high gap from row
stability alone. Its small weight is compatible with an
integrated bound. The gauge-invariant example retains a
connecting Wilson path. No lower bound on a correlation of
two local singlets, no typical nonempty low window, and no
identification of $N$ with the measured row is assumed.
The unrestricted source-weighted moment in Screening and a
two-cutoff convergence estimate for the full normalized
physical family are open. This is a bounded research result
with no score or rubric change.

## Replay

The [input table](sources.txt) pins the original blobs. Run
from this directory in a Git checkout containing the stated
main and the pinned Lean 4.19.0 dependencies of the adjacent
XuGap project.

```sh
python3 -I -B -W error verify.py --sources-only
python3 -I -B -W error verify.py --finite-only
python3 -I -B -W error verify.py --numerical
```

The default runs the exact tests and Lean. The last command
adds the two numerical diagnostics. It is also possible to
run the Lean checks alone with `--lean-only`.

* [Paths](check_paths.py) checks the two fast reductions
  against literal edge walks in an integer cyclic group
  algebra. It covers negative displacements, the two seam
  factors, all orders, ternary turns, the cell Fourier
  formula, and exact four-box counts.
* [Geometry](check_geometry.py) uses exact rational
  noncommuting adjoint shifts on a common $6^4$ torus
  with all spin signs. It checks all intermediate spaces,
  the pairwise variance, one-axis sharpness, the corner
  estimates and attaining two-dimensional penalty blocks.
* [Examples](check_examples.py) solves for the phase means
  at widths 6,561, 19,683 and 59,049. It retains the
  uniform tilt. A first turn in the ternary digit stream
  fixes the extra measured angle, with all subsequent
  uniform phases factored exactly in the formula. On a
  smooth path each displacement divisible by $b$ keeps
  the path on the lines, and the first other displacement
  leaves them. These recursions cost linear work in $b$.
  The small-width literal tests above check their counting.
  These widths test the phase-mean equations **only**. There
  $r=\lfloor b/4096\rfloor$ is 1, 4 and 14, the largest plaquette
  chords are 9 to 222 times the $1/120$ support bound, and the
  original weight vanishes on all nine fields.
* [Admission](check_admission.py) solves the same equations
  by a separate prefix count and measures the largest
  fundamental plaquette chord. The first ternary widths with
  admitted centers are $3^{12}$ for B and $3^{13}$ for A and C,
  with chords 0.995, 0.727 and 0.727 times the bound. It drops the
  uniform tilt, which changes a phase mean by $O(b^{-3})$ and
  no plaquette. The spectral estimates still need their own
  sufficiently large width, for which no value is given.
* [Symbol](check_symbol.py) forms the Wilson polar matrix
  numerically on each charged zero coarse-momentum fiber
  at $b=3$ for two small common angle parameters. It checks
  the sign, first derivative, opposite-Weyl inverse and
  two projections per chirality and charge. This test
  concerns just these fibers, outside the asymptotic claim.
  The numerical programs use NumPy. Examples and Admission also
  use SciPy. Admission is run on its own, outside `verify.py`.

[Residual](Residual.lean) and [Alias](Alias.lean) prove the
single-row inequality from the real signed box multipliers
with unit squared sum, for vector-valued data of arbitrary
multiplicity. [Orders](Orders.lean) proves the variance
identity and averaging of the intermediate estimates.
[Penalty](Penalty.lean) proves both gap inequalities from
the low-part observation, including the square completion.
[Pressure](Pressure.lean) proves the kinetic, signed and
counting implications from the stated form hypotheses.
[Frame](Frame.lean) verifies the pair determinant arithmetic
and its lower frame implication. The verifier checks all
public declarations again under one import with
`--trust=0`. It permits only `propext`, `Classical.choice`
and `Quot.sound`. The path identifications, spectral
perturbation, analytic estimates and conditional source
argument are written proofs. The numerical checks and
finite Lean implications do not certify those proofs.

Independent scientific scope review remains separate.
