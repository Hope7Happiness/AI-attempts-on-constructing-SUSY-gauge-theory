# D04 genuine Lean common hierarchy proof receipt

Issue #285, task november-d04-common-hierarchy-interface-20261202, Wilson–Majorana, target D04 interface only. Base main 2bc49aaff6fcbe8e9540c05a3938772989327073; D04 frozen criterion 82be13a88f2fc0b8f30fa39f2201da0fc538b63f. Operator Renko6626; independent OpenAI ChatGPT Astra subagent authored mathematical formalization. Live Issue #285 assignee and exact AGENTS/NOVEMBER-CONSTRUCTION-PRIORITY/COORDINATION/CONTRIBUTING at base read. Intended task output n1/research/november_d04_common_hierarchy_20261202/. No GH writes from this lane. Actual physical source common seminorm bounds/tightness D01–D03 are missing scientific inputs, not premises supplied in Lean from donor.

## Exact compiled theorem

CommonHierarchy.lean SHA-256 0da3b77d9559f41ec6180e708db4cbffd01445eb69dc53dd943e1f18f05cc07e, 12728 UTF-8 bytes. Actual strict cloud Lean v4.36.0, Linux x86_64 commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, actual Mathlib git HEAD fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Used existing local cached dependencies at pinned toolchain; no donor-specific axioms. Replayed exact module text through stdin with `lake env lean -DwarningAsError=true --stdin`. Exit0, 18 #print axioms reports standard three (propext, Classical.choice, Quot.sound), no sorryAx, warnings or errors. This is an independent modern Mathlib proof, not a replay of the donor's original toolchain or proof.

Main declaration family_linear_seminorm_subseq: assume countable family W of chart/word/grade types, each I_w countable, each test module X_w an arbitrary complex module with a genuine Seminorm ℂ (X_w), and F_n^w a genuine complex linear map X_w→ℂ, with ||F_n^w(x)||≤C_w p_w(x) all n,w,x. For each x and ε>0 assume some I_w dense index approximates x in p_w. Then existence of one φ:ℕ→ℕ strictly monotone and complex-linear maps L_w on every entire test module X_w, with F_{φ(n)}^w(x)→L_w(x) for ALL w,x and ||L_w(x)||≤C_w p_w(x). Degree-dependent/chart-dependent constants permitted, no uniform all-degree radius or compactness in an uncountable product assumed.

Proof: combine all dense coordinates into one dependent countable Sigma type. Closed balls in ℂ compact (proper metric space); product compactness by Tychonoff; countable product of first countable spaces is first countable. Mathlib IsCompact.tendsto_subseq therefore yields one strict φ, all coordinate limits by tendsto_pi_nhds. Dense extension is genuine Cauchy argument on this same φ: for given x and ε choose dense index uniformly approximating every n via common p_w. Triangle with the dense coefficient Cauchy difference at large n proves Cauchy for arbitrary x; completeness of ℂ supplies L. Limits linear by sum/scalar continuity, original bound passes by closedness. This proves extraction and entire-test extension, not merely formal implication assuming convergence, and no re-extraction by degree.

Other declarations cover arbitrary finite ordered tuple countability (Σ n:ℕ, Fin n→ℕ), strict regulator cofinality, normalization, addition, multiplication by converging scalar weights (including fixed signs), conjugate adjoints with a given sign, exact overlap and vanishing error, finite fixed roster weighted sum and relation with vanishing residual, moving tests if scalar error→0. Actual Koszul signs, adjunction/contact rules, actual joint common test spaces and continuity/seminorm approximation for cutoff-varying source maps must be independently verified on physical hierarchy. The common sequence makes every supplied finite relation pass; no assumption of representative-independent coincident limit from separated tests, no all-possible-regulator uniqueness, no nonzero interacting witness or D07/D10. Source tests may be indexed by separate separated/full/contact chart types, and relations between them must be actual specified finite-cutoff compatible maps; formal theorem does not invent those maps.

Exact axiom report outputs (all same list):
'D04.common_compact_subseq' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.common_bounded_subseq' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.arbitrary_degree_countable' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.common_subseq_cofinal' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_normalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_addition' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_scaling' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_adjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_vanishing_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.extend_common_limits' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_test_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_moving_tests' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.linear_seminorm_subseq' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.linear_extend_on_subseq' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.family_linear_seminorm_subseq' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.tendsto_finite_weighted_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'D04.pass_finite_relation' depends on axioms: [propext, Classical.choice, Quot.sound]
