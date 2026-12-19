# Review: `overlap_cut_slabs_dec19.md`

Reviewed source at full commit pin
`ce44bcae3ac34756c31c2f4cf917063196fcf4fe`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_slabs_dec19.md`.
The note uses input main `859831affc8a35d4a4a461713a7fb379eba04ca4`,
the two-half integral `7aa17125a5370687a0aec531ac6e736c23cac1b6`, and
the mixed Schur source `7f042502578332a56505dbca857b0eb9fd1502ba`.

## Verdict

The slab boundary permutation and its signs are consistent with the
forward right-end and backward left-end Wilson hops, including the one
antiperiodic thermal seam. Direct-sum Schur and graph ranks scale as
claimed, and the Haar measure is not squared. The exceptional-rank
argument in §2 is conditional: the heat-trace bound and the construction
of the simultaneous homogeneous constraints on all propagated vectors
must be supplied in the cited four-axis estimate. The note itself stops
before a completed circle integral, so it is not a closure of the later
milestones.

## Boundary signs and ranks

At a right end the forward hop contributes `-chir Pi_-`; after the
reflected spin identification `chir gamma_4` it gives `-Pi_+`. At a left
end the backward hop gives `+Pi_-`, except at the thermal seam, where the
antiperiodic sign gives the displayed minus. Thus the table

\[
A_i\text{ right}\to B_i\text{ right}:-1,
\qquad A_{i+1}\text{ left}\to B_i\text{ left}:+1,
\qquad A_1\text{ left}\to B_s\text{ left}:-1
\]

has one signed boundary identification per actual join. The direct sums
`L_A,L_B` therefore have matching domain dimension and produce
`H_AB=[[H_A,L_A L_B^dagger],[L_B L_A^dagger,-H_B]]` with no extra factor
of the slab count in the resolvent norm estimate. The permutation is
unitary, so it preserves exterior norms, graph positive/negative bases,
and determinant absolute values. The direct-sum boundary dimension is
`sD_* <= C N^5` when `l >= C log N`.

## Exceptional rank

The claimed `O(l^2)` exceptional slots is consistent if the cited heat
trace estimate uniformly bounds the number of spatial Laplacian modes
below `N^{-2}` on every admitted slice. The recurrence argument then
uses a high-eigenspace inverse with cost `C N^2` per propagated step.
However, saying that the input is imposed to have zero projection of all
`u_{k,j}` does not by itself prove the required codimension and
compatibility: one must explicitly show that these are homogeneous
linear conditions on the original `v` and that the projected recurrence
closes after each slice. With that construction, at most `C l^2`
conditions and the bound `n_{b_X}(e^{-C_3 l log N})<=C l^2` follow by
the link lower-bound argument. Without it, (2) is an imported lemma,
not a completed proof.

## Exterior contraction and measure

The graph/exterior estimate on each slab uses a unit wedge, so the
contraction/parity step introduces no sign in squared norms. The number
of negative slots and omitted positive slots is the same; the Hölder or
subset counting cost is therefore an entropy cost, not a Pfaffian sign.
The original internal Haar factors remain one copy per slab. Removing
crossing links uses endpoint Haar translations of Jacobian one; no gauge
factor is duplicated. The note's final sentence correctly leaves the
thermal-sign sewing across the circle as the remaining step.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
