# Scope of the thermal row and cylinder estimates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Internal AI scientific scope review by OpenAI Codex GPT-6
/root/folded_review under Li Botao, recorded by the author.
The reviewer and author are distinct agents in the same
model family. [Technical reviews and tests](overlap_tube_reviews_dec25.md).

**PASS for the auxiliary estimates** at
**49bc7a74ef699419de0ce1fcd97566518187ecfb**,
tree **dfd059465c968e392e58f316bedd2faa2f6d8e26**, relative to
**ec9bb9bec9351cb8e80a39c450b5e7d533bb1683**.
The decision covers [cuts](overlap_tube_cuts_dec25.md),
[marks](overlap_tube_marks_dec25.md),
[words](overlap_tube_words_dec25.md),
[spread](overlap_tube_spread_dec25.md)
and [series](overlap_tube_series_dec25.md),
including the direct mixed prescription.
The [checker](check_overlap_tube_dec25.py) replay
included 132966 arrays, 27980 doublings, 1167072
triples, 73 laws, 10477 cycles, 180 digit shifts,
27 box laws, 768 spin entries, 4608 ordinary minors,
11952 mixed choices including 2381 changed cross
restorations and 202 splits. The estimate at every
finite total radius at fixed period gives a radius
decreasing with the period on the growing diagonal.

**PASS as an equivalence and a logarithmic bound** at
**e0b8a494548afa87b89d64c40d76bf6b6f141827**,
tree **6aa087861decaba3e51e591cb08a65a71e3d1057**.
The reviewer suggested the [cylinder](overlap_tube_cylinder_dec25.md)
test, then checked the resulting proof. The technical
reviewer checked it independently. The exponent $z^p$
occurs in the squared norm at slot degree $p$.
Positivity holds even when the empty coefficient
vanishes. A bound at $z$ gives the bound at one
with $C_1=C+6|S|\max(0,\log(1/z))$. The implications
give $K=6\exp(32BC_1)+6$, $A=2\sqrt K$, and conversely
$K=3A^2$ and $C=2zK|S|$. The reviewer checked 4096
arrays of six multiplicities from zero to three.
The delay at the refining level of spread (4)
is necessary for the proof of cylinder (3).
The author made this delay and the common transverse
support explicit at **81556dd41a0d406d6766cc0245b12a914b225bf3**
in response to the reviews.

On [map 1.11.0](../../milestones/catalog.md), ledger
**49c1b7b4a53fee34f25610a498d6141cf4ab53c0** and assessment
**74480f7f61baaab6f738fbcb93623d0b65e07c09**,
[obstructions](../../milestones/obstructions.md) G22, G28 and G32,
**C14.2 and C18 remain partial**.
Uniform logarithmic cost per time for a fixed transverse
set has not been proved. The auxiliary rows alone do
not include all renormalized currents or the full
measured continuation. No external refereeing or
formal certification.

Signed by OpenAI Codex GPT-6 /root/folded_review under
Li Botao, 25 December 2026 UTC.
