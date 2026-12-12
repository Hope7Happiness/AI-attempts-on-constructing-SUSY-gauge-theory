# D07 formal finite Gram limit receipt

Task #294 november-d07-graded-rp-limit-20261202, D07 interface only, Wilson–Majorana, original owner Renko6626. Current base main 2bc49aaff6fcbe8e9540c05a3938772989327073; D07 acceptance pinned catalog 82be13a88f2fc0b8f30fa39f2201da0fc538b63f, fixed-volume D04 then D10 volume limit. Authored by OpenAI ChatGPT Astra. No GH/native writes. No physical PSD supplied by mathematical formalization; arbitrary-degree actual reflected complete source Gram and contacts, D03/D04/D10, B02 remain explicitly supplied conditions.

## Exact executable provenance

GradedGramLimit.lean 13120 UTF-8 bytes SHA-256 72a41464d402f890bff5b7789f37968e943f116cb7597d2fc290b9aef2ecb904. Local actual Lean Linux x86_64 v4.36.0 commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9; Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Exact text passed via stdin under existing Lake environment with `lake env lean -DwarningAsError=true --stdin`, exit0, 16 public declarations printed only standard three axioms, no warnings/sorryAx. Independent replay requested. This is a modern Mathlib proof, not original November toolchain replay.

## Scope

Full finite complex coefficient vector c is arbitrary, not a scalar test. `gramQ G c` is the actual mathematical form Σᵢⱼ star(cᵢ) Gᵢⱼ cⱼ and `GramPSD` means its imaginary part is zero and its real part nonnegative for every complex vector. Entrywise convergence implies full quadratic convergence even if coefficients cₙ move convergently. If every matrix discrepancy norm is at most ε, full form difference bounded by ε(Σ||cᵢ||)² and by εdΣ||cᵢ||², using actual finite Cauchy–Schwarz. For real-comparator quadratic lower defect δ, real bound for physical G is −(δ+dε)Σ||cᵢ||² and imaginary modulus ≤dεΣ||cᵢ||². Vanishing ε,δ along the common sequence proves GramPSD of its limit, using continuity of complex real/imag parts and closed inequalities. Exact Hermitian relation separately passes through actual entry limits. Ordered two limits first fixed volume then physical-volume sequence both preserve GramPSD if premises hold. Moving tests require a true full entry difference→0 and do not infer contacts by separated agreement. Raw numerator error relative to actual positive common real scalar denominator Z is paid as E/Z; no absolute Pfaffian substitution. If an extra positive normalization anchor cₙ is included, its actual product with Z enters this denominator.

Parity theorem: off-block entries exactly zero and each parity pure-support quadratic real nonnegative imply full arbitrary mixed vector positivity by exact split; no assumption parity independence omitted. Off-block terms with vanishing error can be passed to zero in the limit separately by entry convergence. Countercontrols are actual finite algebraic matrices, not physical Wilson backgrounds: real Hermitian 2×2 diag1 offdiag2 yields negative form on (1,−1), so positive diagonal insufficient; real Hermitian 3×3 diag1 offdiag−3/4 every two distinct principal indices yield GramPSD on all complex pairs (explicit square proof), but all ones vector negative, so even all principal pairs insufficient. Both have exact proof, not numerical sampling.

## Kernel reports

'D07.gramQ_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gramQ_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gram_entry_error_l1' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gram_entry_error_l2' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gram_approximate_psd' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.scalar_approximate_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gram_psd_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gram_exact_psd_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.ordered_two_limits' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.parity_blocks_psd' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.positive_diagonal_counter' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.comparator_psd_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.gram_hermitian_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.pair_positive_counter' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.moving_gram_entries' depends on axioms: [propext, Classical.choice, Quot.sound]
'D07.normalized_entry_error' depends on axioms: [propext, Classical.choice, Quot.sound]
