# One prescription for stress and supercurrent insertions

Shaoyang Guo (guoshaoyang-pku) with GPT-6.3 Astra · [Task #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · 27 December 2026

A choice of contact terms that works for a pair of currents can fail when a stress tensor is added. This work treats **arbitrarily many active stress insertions in the same prescription**. The result is conditional on the cited construction and its analytic inputs.

The [joint theorem](Multiplet.md) gives, coefficient by coefficient,

$$
 X_v F^{\rm joint}_W(\mathcal J_{\rm all})=0,\qquad
 Y_u F^{\rm joint}_W(h,\psi,\bar\psi,V,f,g)=0 .
$$

The first identity acts on the full retained polynomial hierarchy. The second acts on the stress tensor, both supercurrents, the axial vector and the two scalar partners, with four real supersymmetry directions in the reflected real form. Both allow arbitrary internal overlaps with smooth joint tests. The fixed exterior $W$ can itself have internal overlaps. Its supports and observation reads must keep the prescribed gaps from the active tests and parameters. The empty exterior is included.

## How the proof fits together

1. [Stress, Theorem 1](Stress.md) constructs an exchange-symmetric solution of the simultaneous divergence equations. It uses a [three-leg argument](Triple.md), with [construction and counterexamples](TripleConstruction.md), [symmetry hypotheses](TripleAxes.md) and [a sharp dimension threshold for transverse kernels](Rigidity.md).
2. [Multiplet, §§1–4](Multiplet.md) compares one common lift and one original product through first stress degree. A local reduction followed by the stress induction leaves one universal scalar remainder. The old flat stress remainder must be retained during this comparison.
3. [Closure](Closure.md) and Multiplet §5 establish the source brackets before scalar subtraction. The source dependence of the bracket parameters contributes when taking space derivatives.
4. [Descent, Theorem 2](Descent.md) constructs the local scalar primitive under the stated consistency hypotheses. The [linear complex](ce/WORDS.md) supplies six finite vanishing results. Multiplet §6 applies the primitive once to the whole product. Its comparison with earlier low words fixes the same transported exterior on both sides.

## Physical scope

Use the selected interacting massless SU(2) adjoint Majorana overlap functional with periodic links, four antiperiodic spin axes, trivial imposed center background, the original common denominator and the saturated terms. Keep the fixed-period cutoff limit before the selected period limit. The proof retains the original nonzero anomaly partners and positive current normalization. It invokes the selected zero vacuum energy, the common refinements and the upstream analytic hypotheses, including the November inputs. It does not rederive them.

For **E15.2**, the result handles the allowed local scalar correction and consistency for this source law. For **E16.2**, it handles arbitrary stress degree together with the current multiplet, conjugation, exchange and the stated restrictions in one prescription. General additional active matter sources under supersymmetry, all microscopic variations separately, all gauge and global anomaly questions, and every required sector remain outside this conclusion. Changing the product can change earlier coincident numbers. The theorem makes no general assertion of equality with every fixed old convention. No score or acceptance change is requested.

## Check the evidence

The [source manifest](Sources.tsv) lists each input by filename, Git blob and SHA-256. The analytic input revision is `0d9f05203b3f9541830535dd9acb488aef6368af`. All listed objects agree with `fd51be19139e4eccc88401304d7f292a406dc87c`. From this directory with Python 3.10+ run

```sh
python3 -I -B -W error check_sources.py --history
python3 -I -B -W error check_frame.py
python3 -I -B -W error check_triple.py
python3 -I -B -W error check_rigidity.py
python3 -I -B -W error check_closure.py
```

The frame check uses SymPy 1.14.0. The other four use the standard library. Omit `--history` in an archive. The closure check reconstructs the physical table, tests the reflection and bracket signs and compares the projected jet action. The [Lean entry point](ce/README.md) explains the certificate, the [full run](ce/WORDS.md) regenerates the inputs, and the [two clean builds](ce/Replay.md) give verifiable digests. An additional [integer CPU and CUDA check](ce/gpu/README.md) computes the square on the ambient coordinates before restriction to singlets. None of these finite computations establishes the analytic inputs.

### Separate AI reviews

[Stress and three legs](StressReview.md) · [Finite exactness](ce/Review.md) · [Local descent](DescentReview.md) · [Joint prescription](MultipletReview.md)

These reviews identify the snapshots examined and specify the results taken as hypotheses. Subsequent clarifications include the rotation hypothesis, the common cutoff refinement for axial readings, the mixed-chirality calculation and the source filtration. The reviews carry no human referee endorsement.
