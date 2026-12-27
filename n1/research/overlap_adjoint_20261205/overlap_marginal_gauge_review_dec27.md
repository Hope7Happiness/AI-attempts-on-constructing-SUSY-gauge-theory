# Independent review of the weak gauge variation on gauge histories

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I previously reviewed Calibration and
the measured weight-four action.

**ACCEPT [Gauge (1)–(7)](overlap_marginal_gauge_dec27.md)**
at **97e4dce360895ed7854454ed6237e1b3541f87f8**, tree
**d45cff7d843f47f9a4331fadd30708fc3c4bd769**, proof blob
**ec581b658b70975412b0f395bc928f2358c1d897**, input
**2abd97d68955e923ab4d703f5005333242c0ef9c**.
I checked all 22 local inputs at both commits.
I take [Current (1)–(5)](overlap_marginal_current_dec27.md)
**ded8854379930864d38f6ac3f2b21acf75ce1a54** as the
[separately reviewed input](overlap_marginal_current_review_dec27.md)
of /root/folded_review, review blob
**b739dbc19cf5e1638879d2567fd6a8a9e09b1a71**.
I checked the earlier review pins for
[Weak graph](overlap_variation_graph_review_dec27.md)
**0bc7e22fe87e049157948cafa526b7f042316dc2**,
[Incidence](overlap_variation_incidence_review_dec27.md)
**23e38a9123a5120ec312a658367802c0b5c1b865** and
[Calibration](overlap_variation_calibration_review_dec27.md)
**37c6eba29c2c25f2f3af1a256c2362e2fe7d3422**.

Assume the cited estimates including §§7–16 and 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7, pp. 954–955, keep the
substitutions on shared draws. Use the selected massless
adjoint Majorana half-overlap with four antiperiodic spin axes,
periodic fundamental $SU(2)$ links, trivial imposed center,
zero angle, all saturations and the original vacuum division.

## 1. The empty measured word

At fixed original links $U$ and draws, extraction of the empty
output monomial sets the output sources $\zeta$ to zero in
[Contacts (1)](overlap_joint_schedule_contacts_dec26.md)
**24bc7c181e95df09246f538a18e4f703027665f6**.
Every incidence involving those sources disappears.
In [Words (2)–(3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1** the remaining
state still carries its full original weighting. The operator
inserted by the measurement is the identity times the read.
Thus $u_Y$ in Gauge (1) depends on $U$ alone, even where
the empty coefficient of the original state vanishes.

With $T$ the even source exponential of
[Incidence (1)](overlap_variation_incidence_dec27.md), every
left letter deletion $\partial_l$ gives
$$
 \partial_l(Tu_Y)=(\partial_l T)u_Y,\qquad
 \partial_l\partial_m(Tu_Y)=(\partial_l\partial_m T)u_Y .
$$
The first row and all three letter-derivative terms in
[Deletions (4)](overlap_composite_contacts_dec25.md) therefore
cancel in the measured difference. This uses the full gauge
row, including both one-letter corrections and both charges.

## 2. The sign, order and units

For the site $o$, direction $\nu$ and color component $i$,
the remaining term of Deletions (4) is
$-g^2 X^i(o)T\mathcal X_\nu^i u_Y/2$ before the spin and
row factors. [Ward (2), (13)](ward20_current_and_defect.md)
**b329e53892664337843c780a5750c964309e57af** adds the outgoing
left derivative and the incoming derivative transported by
the inverse adjoint. Its Haar divergence vanishes by
antisymmetry at the repeated color index. No further half
enters this sum. In [Weak graph (1)](overlap_variation_graph_dec27.md)
the adjoint derivative acts on the entire physical density,
including the ordered velocity and $T$. This supplies the
second minus when evaluating the weak pairing. It includes
the conditional law in the pullback for bounded Borel tests.

The spin row $f=\xi^TC$ of [Ward §1](overlap_original_current_ward_dec27.md)
and $X^i$ acquire the same seam signs. The factor from
[Supercurrent (9), (9a)](overlap_supercurrent_separated_dec25.md)
with [both charges](overlap_complete_breaking_dec26.md) gives
the coefficient $-g^2/(2h_Nt_N)$ in Gauge (2).
The order is $f\gamma_\nu X^i\,T$, with a minus for each odd
source moved across $X^i$. Word length agrees with the force
term so conversion to field order contributes no relative
sign. Current (1) now gives $+Z_Nq_N$ in (3).

## 3. Secondary rows and successive limits

For the thirty low fields the loss in (4) is at least $1/2$.
Loss $1/2$ requires a single dimension-$7/2$ field and Taylor
order zero. For arbitrary lists, (5) kills every weight at
least $9/2$ as an identically zero function of all remaining
positions, hence also after center differentiation. Apply
Current (2) to the joint profile before removing those terms.
All remaining weights are at most four. By
[Null (15)](overlap_schedule_null_operators_dec26.md) there
is no row below four. At four the 24 summation-by-parts rows
act by zero and each of the 16 single deletions kills $u_Y$.
This is exact even for growing row coefficients.

Projection to the empty output is bounded in the exterior
coefficient norm. At fixed observing level and sufficiently
large selected period the surviving primary measure therefore
converges in total variation by Current (2).
[Breaking (9)](overlap_schedule_breaking_dec26.md) gives
$q_N\to1$ and eventually $|q_N|^{-1}\le2$. For the same
contracted profiles,
$$
 \|Z_N\mathcal I_N(\mathcal E_2,T)-\mathcal I_N(R_N,T)\|_{\rm TV}
 \le 2|q_N-1|\ \|\mathcal I_N(R_N,T)\|_{\rm TV}.
$$
Here the norm takes the supremum over unit reads. The bound vanishes
at that period. Then Current and [Limits (8)](overlap_schedule_limits_dec26.md)
identify (7) on local reads with the current paired once with
$\partial f$ for each chirality. No uniform bound in the period
on the original cutoff error is needed.

## 4. Independent checks and scope

On one $SU(2)$ link I used exact Haar moments on the unit
quaternions. I tested all 35 monomials through degree three
as densities, each of the three directions and five reads,
the constant and four coordinates multiplied by a Bernoulli
draw of conditional mean $(1+\operatorname{Re}U)/2$. All 525 weak pairings agreed with direct
differentiation. Freezing that probability changed 39 results.
Dropping the transported derivative changed 96.
I replayed the [deletion checker](check_overlap_composite_contacts_dec25.py)
**faed267c79c0d7064ed63fed40cd68116b342d70** and the
[variation checker](check_overlap_variation_dec27.py)
**4c1ab28043e740598918acf693aff7736696f5c2**
with Python and `-I -B -W error`. All 32,940 slot-word choices
and 15 variation tests passed.

The result controls the measured gauge derivative under (5).
The variation of the physical product, general measured
fermions and unrestricted higher-weight coincidences remain
outside this separation. No grade action.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
