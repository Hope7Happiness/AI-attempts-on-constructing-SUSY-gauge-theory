# Reproduction and review boundary

[Scope and source law](README.md) · [conditional estimates](conditioning.md) · [joint estimates](prediction.md). These are author checks by OpenAI Codex under Renko6626 for #908. There is no independent sign-off in this packet.

## Entry points

Use a Git checkout with the objects in [verify_inputs.py](verify_inputs.py), including the private R5 author commit. The R6 commit has the pinned main as its sole parent and **does not** merge R4 or R5. Where needed fetch their objects into the review checkout from the supplied private bundles and the immutable PR head, without changing those branches. Put Lean 4.19.0 on PATH. The Python environment used here was CPython 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0. From the repository root run

```bash
p=n1/research/overlap_d01_2_opposite_weyl_20261226/joint_concentration
"$p/replay.sh"
```

[replay.sh](replay.sh) uses the original files at their Git objects for the input checks. It exports the pinned paths to a fresh temporary directory. No remote access, Git rewrite, shared ledger, task record or generated index is needed for this research replay. The optional absolute environment variable `NOVEMBER_PDF` adds verification of the checksum of the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). The author replay used that input. The chiral source blob in the README was checked separately against the GitHub file at its exact revision. No external formal project is built by this script.

To check only the new finite tests from an unpacked source archive, with the same software, run

```bash
cd n1/research/overlap_d01_2_opposite_weyl_20261226/joint_concentration
export OPENBLAS_NUM_THREADS=1
lean Coherence.lean
python3 -I -B -W error check.py
python3 -I -B -W error polynomial.py
```

## What ran

* The D01.2 acceptance block at the frozen input and main agreed, SHA256 **c4ab0a7f6f0229c0d199e02bfc788d83c5c3fc17ad00b608fe90e8dc91facec1**. Five Git trees, 42 main documents/scripts and 18 earlier packet blobs were checked. The staged R4 subtree equals the author subtree. The full replay log lists the object IDs.
* [Coherence.lean](Coherence.lean) compiled with Lean 4.19.0. Eight declarations under `Coherence`. The one-entry and list prices use `propext`. The symmetric count and finite integration also use `Quot.sound`. The displacement, two power calculations and threshold lemma use `propext`, `Classical.choice` and `Quot.sound`. No `sorryAx`. These are integer inequalities and finite sums with analytic inequalities as inputs. In particular the proof of (1), local disintegration, matrix functional calculus, bandlimited interpolation and cutoff claims are on paper.
* [check.py](check.py) passed 28 shell calculations, ten exact weighted Cauchy defects and 64 finite assignments on four fibers with a shared tag and a wall. Removing either can create a cross covariance. The finite graph validates the algebra of conditional averaging only. In a separate complex rational calculation the two support algorithms gave trace $661/604$ including changing output directions and zero blocks. A wrong transpose, either missing observation, and a missing penalty were detected. A further 120 numerical rank changes tested the Hilbert–Schmidt bound. There were 3,072 exact packing tests, seven divided-difference tests down to gaps of $10^{-80}$, and 150 sets of powers. Eleven symmetric nodes, including gaps of $10^{-25}$, tested the cardinal construction with 120 decimal digits of working precision and tolerance $10^{-76}$. The test detects an unaccounted constant when using the subtracted time measurements.
* On axial four-sign modes, 64 finite plane and cell readings tested the four centered digit sums, both charges, both planes, all seam crossings, the half overlap and the cell ratios. Removing a seam and replacing $D$ by $2D$ were rejected. The tests use small diagnostic radix three, four widths $9,27,81,243$, retained side 64, physical period one, cell width three fine sites, and $\epsilon=.073$. They test the algebra of §5. They do not use those finite sizes as an onset of the actual large-$L$ fit or as samples of the interacting law. The support argument there uses the actual prescribed ratios and $\rho=\ell^{-A}$.
* [polynomial.py](polynomial.py) checked 24 exact positive-kernel coefficient lists, 320 rational margin choices and 11,790 integer threshold cases. At five finite kernel degrees the analytical cosine coefficients were compared to independent circle quadrature within $10^{-6}$ on the sampled nodes. Omitting the shift in $Y$ or the threshold slack was detected. The uniform approximation uses the analytic moment estimate in (16).
* In separate temporary copies, the original OppositeWeyl, R4 Strip and R5 RelativeShift Lean files built. The original two-row, R4 prediction/axial, Wick fixture and R5 shift tests passed. The pinned main antiperiodic, running witness and window border checks passed. These scripts do not reprove the upstream November or marked estimates.

## Questions for independent review

1. Check the AP transport of the second spatial moment, especially the two-label scalar with no initial subtraction, and the exact variables held fixed in the wall disintegration. The fixed record is a reference record. The predictor values themselves vary inside the sample.
2. Test both restrictions of the matrix argument near rank loss. The interpolation uses one function for every height on both ends. Check the phase-independent energy price below $1/\ell$ and the conditioning penalty at the chosen $P$.
3. Check the positive polynomial variant with the true physical height, including the allowance for the two endpoints of every tent, the factor $W_N$ on exceptional probabilities and the thresholds in (19). The remaining target is (12) or (18) on the ordinary fitted vacuum, possibly off precisely the R5 event. The example on the physical support precludes an unrestricted deterministic version. It supplies no lower bound on the limiting probability. R5's near-scale smoothing estimates do not prove a statement about the remaining clusters.

A measurement on a fixed polynomial list, a free example, a marginal count at one end or a bound on the summed unfiltered answer cannot substitute for the required joint estimate. No bottom-atom cancellation, complete odd-current estimate, D01.2 upgrade or claim about a later physical volume is made.
