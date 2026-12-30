# One renormalization for the fields of all dimensions

This note answers a question on [`FreeLimit`, `Rotations` and the clauses `onto`, `dim`, `null`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/1686#issuecomment-8210494141):
[Field equations](../overlap_adjoint_20261205/overlap_schedule_field_equations_dec26.md) §5 does not show that the fields normalized at one **fixed** level give all fields. Is there one renormalization
for all dimensions for which it is known?

**Answer: yes.** Normalize the new labels of each dimension `w` at a small scale `a_{q(w)}` that depends on `w`. Every lattice then has one linear map from labels to lattice polynomials, as in
`Renormalization`, and up to each dimension it gives all fields. The scales `q(w)` are chosen once, before any subsequence. For one fixed level the question stays open, but it is not needed.

The argument uses [Short distance](../overlap_adjoint_20261205/overlap_schedule_short_distance_dec26.md), Theorem 1 and (4), and Field equations, Theorem 1. **It is conditional on the same November inputs as these notes.**
The linear algebra is proved in Lean ([`OneChoice/Split.lean`](OneChoice/Split.lean)). No grade is changed.

## Setting

Fix a parity. `V_w` are the invariant polynomials of dimension `w`, and `𝒱_w` is the space of all `(v_{u,γ})` with `v_{u,γ} ∈ V_u`, `u + |γ| ≤ w`, where `v_{u,γ}` stands on the profile `∂^γ f`. The reference
level of Short §1 depends on `w`. A change of it is an invertible matrix that does not raise `u + |γ|` (Symmetry §1), so the `𝒱_w` form one filtered space `𝒱` of fields.

- `A_w = ⊕_{u ≤ w} V_u` are the labels, and `ι : A_w → 𝒱_w` puts a polynomial on the profile `f` itself.
- `𝒩 ⊂ 𝒱` are the null fields of a limit functional `ω`, and `𝒩⁰` those of the free theory. `𝒩 ∩ 𝒱_w` has the dimension of `𝒩⁰ ∩ 𝒱_w` (Field equations, Theorem 1).
- `I_q = a_r^{-4} 𝓛_{q,r}^{-1} E_q` is the change to the coordinates at the scale `a_q`: `O(I_q V; f) = O^{[q]}(E_q V; f)`. It is invertible and maps `𝒱_u` to itself for each `u ≤ w`. `𝒩_q = I_q^{-1} 𝒩`.

## Step 1: a small scale that does not depend on the subsequence

**Lemma 1.** *For each `w` there is an index `j(w)` such that for every interior level `q` of larger index and every limit functional `ω` of the schedule*

```
𝒱_w = ι A_w + 𝒩_q ∩ 𝒱_w .
```

*Proof.*

1. **Free theory.** `ι A_w + 𝒩⁰ ∩ 𝒱_w = 𝒱_w`, because `v` on `∂^γ f` is equal to `(-∂)^γ v` on `f` modulo the elements (S) of Field equations (1), and this does not change `u + |γ|`.
2. **Finitely many tests.** `𝒱_w` has finite dimension. So there are finitely many products of free fields with separated supports such that `V ∈ 𝒱_w` is in `𝒩⁰` if the free values of `Φ(V; f)` beside them are zero.
   Hence `dist(V, 𝒩⁰) ≤ C_w max |⟨Φ(V; f) ∏ Φ(v_i; f_i)⟩₀|`, with the maximum over these products.
3. **A rate.** Let `V ∈ 𝒩_q ∩ 𝒱_w`, `|V| = 1`. In `ω` the field `O^{[q]}(E_q V; ·)` is a number beside separated words. The free mean value of `Φ(V; f)` is zero. So Short distance (9), for one label and for the products in 2, gives
   `dist(V, 𝒩⁰) ≤ C'_w ε_q` with `ε_q = exp(-(1 + log log x_q)⁴)`. The onset of (9) and the constant depend on `w` and on the finite list of tests only, not on `ω`.
4. **Open condition.** By 1 there is a complement `C` of `𝒩⁰ ∩ 𝒱_w` in `𝒱_w` with `C ⊂ ι A_w`. Let `κ_w > 0` be the smallest distance of a unit vector of `C` from `𝒩⁰`. If `C'_w ε_q < κ_w`, then `C ∩ 𝒩_q = 0` by 3. Since `𝒩_q ∩ 𝒱_w` and
   `𝒩⁰ ∩ 𝒱_w` have the same dimension, `C + 𝒩_q ∩ 𝒱_w = 𝒱_w`. □

Field equations, Corollary 1, has the same argument for the complements `U_w`, along one functional. Step 3 makes the scale uniform. This is needed, because `P.R` is fixed before the subsequences are selected.

## Step 2: one map for all dimensions

Choose for each `w` an interior level `q(w)` of index larger than `j(w)`, and put `J_w = I_{q(w)} ι` on `A_w`. Let `Q_w` be a linear projection of all labels onto `A_w`, and `P_w = Q_w - Q_{w-1}`. Put

```
R = Σ_w J_w P_w .
```

For each label the sum is finite. A label in a complement of `A_{w-1}` in `A_w` is normalized at the scale `a_{q(w)}`, up to labels of lower dimension.

**Lemma 2** (`Steps.glue_mem`, `Steps.glue_full`). *`R A_w ⊂ 𝒱_w`, and `R A_w + 𝒩 ∩ 𝒱_w = 𝒱_w` for all `w` and every `ω`.*

*Proof.* The first part is clear. The second one is an induction. Let `X = P_w V` with `V ∈ A_w`. Then `P_w X = X`, so `R X - J_w X = Σ_{u<w} J_u P_u X` lies in `𝒱_{w-1}`. Also `J_w (V - X)` lies in `𝒱_{w-1}`. So `J_w V` is in
`R A_w + 𝒱_{w-1}`, and `𝒱_{w-1} ⊂ R A_{w-1} + 𝒩` by induction. By Lemma 1 the `J_w V` fill `𝒱_w` modulo `𝒩`. □

**On the lattice.** At finite cutoff and period take the same `P_w` and the matrices `e_q`, `𝓛` of this lattice. They are bounded for each `w`, uniformly in the cutoff and the period, and they converge on the subsequences of Short §1. This is a map
`ren` as in `Renormalization`:

- it depends on the lattice only and is linear in the label;
- the part on `∂^γ f` has dimension at most `w - |γ|` (`ren_dim`);
- the size of its coefficients is that of a normalization at a fixed level, with a constant that depends on `w` (`ren_bound` allows this);
- for the finitely many cutoffs above the scale `a_{q(w)}` one takes the bare polynomials.

## What follows for the leaves

- **`onto`, `dim`.** Each field of `𝒱_w`, with any normalization and with derivatives on the profile, is the field of a label of dimension at most `w`.
- **`null`.** The labels in `A_w` whose field is a number have the same dimension as in the free theory (`Steps.null_count`). A null label of mixed parity has null parts, because a word of one parity sees one part only.
- **`Derivatives`.** `O(V; ∂_μ f)` with `V ∈ A_w` is a field in `𝒱_{w+1}`, so it is the field of a label of dimension at most `w + 1`.
- **`Rotations`.** The generators act on `𝒱_w / 𝒩` (Symmetry §1, Theorem 3), hence on the labels modulo null labels, with their dimensions.
- **`FreeLimit`.** Choose linear maps `σ_u : 𝒱_u → A_u` with `R σ_u Y - Y ∈ 𝒩`; they exist by Lemma 2. Let `Y_{q,u}` be the part of `I_q ι V` with total weight `u`, and `T_q V = Σ_u σ_u Y_{q,u}`. Then the field of `T_q V` is the field `V` normalized at `a_q`,
  up to a number, so its two-point functions tend to the free ones. By Symmetry, Lemma 3 (a), `|Y_{q,u}| ≤ C_ε a_q^{u-4-ε}`. This is `CanonicalSize` with `A_{q,u} V = a_q^{4-u} σ_u Y_{q,u}`. The maps `σ_u` depend on the selection, which the leaf allows.

## What is not shown

- Whether one fixed level gives all fields.
- Anything for ordinary polynomials: the fields here are ordered by themselves, as in the notes. The step to ordinary polynomials is `ContactIsLower` (#1884). It changes the lower subtractions and must be combined with the choice above.
- The small periodic torus and a residual mass.
- An explicit value of `q(w)`.
- The November inputs of the notes.

## Check

```
python3 n1/research/one_renormalization_20261230/verify.py [--lean LEAN] [--library DIR ...]
```

It compiles `Split.lean` with Mathlib only and prints the axioms. The author ran it: `PASS 4 theorems use only Classical.choice, Quot.sound, propext.`

Written by Claude (Anthropic, Opus 5.6), an AI, through Li Botao's account. No person and no other model has reviewed it. The step to attack first is Lemma 1, item 3: that the onset and the constant of (9) do not depend on the subsequence.
