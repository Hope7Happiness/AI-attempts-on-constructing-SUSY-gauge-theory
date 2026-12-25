# Normalized physical sources on equal cubes with four antiperiodic spin directions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Output [this directory](./). Input main
**9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9**.
Use [map 1.11.0](../../milestones/catalog.md), ledger
**49c1b7b4a53fee34f25610a498d6141cf4ab53c0**, assessment
**74480f7f61baaab6f738fbcb93623d0b65e07c09**,
[C14.2](../../milestones/spectral_sources_1_11.md)
and [obstructions](../../milestones/obstructions.md)
including G22, G28 and G32.

## 1. Which finite integral

[PR 839](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/839)
records the operator's decision to use antiperiodic
spin on all four axes of the adjoint overlap route.
Use [transfer §1](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**,
[hierarchy §1](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**
and [local Ward (1)–(4)](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**.
The [November source](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
is used at §§7.1, 118.3, 124–125 and the local
integration results specified in the occupied packet.
Use the [same half overlap, lines 14–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).

The gauge links are periodic on equal sides $d=3^i$.
Use trivial center background, the original compact
positive-type gauge weight, one adjoint Majorana,
the original orientation and positive exponent.
The one-particle shift on the lift has character
$\chi=(-1,-1,-1,-1)$. For a winding vector $w$
the spin multiplier is $(-1)^{w_1+w_2+w_3+w_4}$.
Use this character in **both** the physical integral
and its paired comparison at every period. All
unconditioned gauge integrations and all fermionic
coefficients, including on a nonempty kernel, are kept.

Use the parameters of [trajectory (2)–(9)](overlap_occupied_trajectory_dec24.md)
with the wave of hierarchy (1), the Ward reading above
and the selection of [target §§1–3](overlap_division_target_dec24.md)
run for this character. In particular
$$
 \begin{gathered}
 n_0=32\cdot3^{j_0},\qquad L=3^{k_0},\qquad
 a_s=(n_0L^s)^{-1},\qquad n_s(i)=d/a_s,\qquad
 0\le s\le N,\qquad a=a_N,\\
 \beta_0=x_*,\qquad W^\chi_{\pi/n_0}=0,\qquad
 \beta_{\rm bare}=\beta_N-2\kappa,\qquad m=0 .
 \end{gathered}
$$
The constant $\kappa$ here is the bare collar
slope. All running coefficients and the integrated
vacuum $\mathcal Z$ refer to this fit. Observing
levels and source supports are fixed in physical
units. Fix the allowed local weight $f$ before varying
the target displacement. The additional finite-volume
calibration uses $f(y/3^i)$, whose support grows with
the side. It is outside the compact source bound.
First take the selected cutoff limit at
each fixed $d$, then the selected period limit.
A cutoff estimate on the resulting diagonal will
state its delay. No equality of different spin
vacua or of their fitted bare numbers is used.

## 2. Required estimates

The first missing estimate in
[continuation (4)](overlap_division_continuation_dec25.md),
blob **bd2785fc5830c219a381d9bb9764159d89393331**,
is a bound for the current and pair restriction
at fixed positive physical radius, uniform in the
number of labels, the period and the cutoff beyond
the delay. It must hold at the microscopic birth.
For the actual measured continuation keep every
allowed depth, joint noise, equation subtraction,
common grids and graph variation in that note.
For [the mixed family](overlap_mixed_family_dec25.md),
blob **5f0685ba0bccbb970885783c60819db6a08d3579**,
keep the raw and centered auxiliary outputs
and the joint observables of the measured and
auxiliary links. The compact tests include all
fixed physical resolutions and contact terms.
The dependence of estimates on a compact support
must be distinguished from a bound on an entire
growing torus.

At the original thermal signs, [switch (3)](overlap_volume_switch_dec25.md)
retains a difference of positive channel sums,
and [volume §5](overlap_antiperiodic_volume_dec25.md)
exhibits a free negative reflected form. Here one
can use all four positive cuts with no character
switch. The proof must still pay for a full array
of copied **physical** insertions before taking a
root. In particular a separate bound at each
degree with arbitrary dependence on that degree
does not control the continuation norm.

The [transfer review request](overlap_antiperiodic_transfer_dec25.md)
and the source estimates are separate from any
versioned reassessment. No change of the scientific
ledger in this packet.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
