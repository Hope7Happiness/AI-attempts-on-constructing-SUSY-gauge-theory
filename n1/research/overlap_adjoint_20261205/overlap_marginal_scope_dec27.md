# Scope of the weight-four equation action and the measured gauge variation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the four proofs and checker.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. I reviewed Hits and Current. OpenAI Codex
GPT-6 /root/heat_audit reviewed Action and Gauge.

**Research ACCEPT** conditional on the inputs below. **HOLD** full
E10.2, E08.2 and E12.2 on [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b**. No grade action.

## Reviewed evidence

Branch `work/305-overlap-marginal-deletions-20261227`, commit
**7d371251b3314c436d1a74d8291edb6ee8d1d13e**, tree
**50eadabf01ba206ca61ad51f93967fdc3e8ca5f0**.

| Proof | Proof blob | Signed review blob |
| --- | --- | --- |
| [Hits (1)–(8)](overlap_marginal_hits_dec27.md) | **040b0ea1ceb9c61557941c00b36f3505e49a0d6d** | [7f3340d4fc6b7c53672ee80be330f038d901dcb3](overlap_marginal_hits_review_dec27.md) |
| [Action (1)–(8)](overlap_marginal_action_dec27.md) | **66598fccb82da60918af05e0fa2f2da9ce6daeb5** | [3bf337e9fbb5363bd47469b9c9dc8c70b782eb88](overlap_marginal_action_review_dec27.md) |
| [Current (1)–(5)](overlap_marginal_current_dec27.md) | **ded8854379930864d38f6ac3f2b21acf75ce1a54** | [b739dbc19cf5e1638879d2567fd6a8a9e09b1a71](overlap_marginal_current_review_dec27.md) |
| [Gauge (1)–(7)](overlap_marginal_gauge_dec27.md) | **ec581b658b70975412b0f395bc928f2358c1d897** | [952e63de9bcf6ff0ee83ab39d1df37b6df4788ea](overlap_marginal_gauge_review_dec27.md) |

I verified the eight blobs and 146 adjacent local link and hash pairs
across 60 files. Assume the cited adjoint estimates and §§7–16,
118–120 of the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**, including the
shared substitutions of Proposition 118.6 and Lemma 118.7, pp. 954–955.
Keep the selected massless adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic fundamental $SU(2)$ links, trivial
imposed center, zero angle, all saturations and original vacuum.
Take the cutoff limit at fixed observing level and selected period
in total variation, then the selected period limit on local reads.

## Composition and scope

* **E10.2.** Hits restores each positive raw letter on the entire
  complementary product. In Action only pure weight-four sublists
  at relative order zero can induce rows. With $M_{0,N}$ the spacing
  ratio to cutoff $N$, the deletion error times the row bound costs
  $M_{0,N}^{-1/3+1/12}=M_{0,N}^{-1/4}$. Keep the empty hit correction,
  subtract proper sublists and invert the six-bilinear response on
  the left. This recovers the net matrices on products through four.
  Their growing summands and the rank of the physical null map remain
  uncontrolled. Current (2) retains both charges, the central derivative
  correction and the secondary equations for arbitrary fixed products.
  Separate gauge and gluino contacts beside arbitrary composites and
  the resulting general current-channel replacement remain open.
* **E08.2.** Current (4)–(5) controls the subtracted error in this
  channel. Gauge (6) removes the factor $q_N$ only after bounding
  the measured response. It leaves the variation of the physical
  product uncontrolled separately. The full fluctuating quantum
  defect still needs common relevant, marginal, equation and contact
  coefficients with a uniform remainder on the physical coarse fields.
* **E12.2.** On a gauge history with no measured fermions all letter
  deletions on the pullback vanish. For the six bilinears and 24
  dimension-$7/2$ fields only a single dimension-$7/2$ hit at order
  zero can reach secondary weight four. Its row acts by zero.
  Gauge (5) gives the wider test domain by killing all jets of
  residual weight at least $9/2$. This isolates the normalized weak
  gauge derivative including the draw law. With measured fermions
  the mixed hits return. The physical supersymmetry action on every
  generator and product, its exact signs, coefficients and mixing,
  and preservation of its normalization under improvement and contact
  scheme changes remain open.

## Finite checks

I ran the [checker](check_overlap_marginal_dec27.py)
**c8484e9d45349ad69883b960e3e812a106ff97cf** with Python 3.13.2
and 3.14.3 using `-I -B -W error`. Its [matrix input](check_overlap_variation_dec27.py)
is blob **4c1ab28043e740598918acf693aff7736696f5c2**. All six tests
passed on both runs, including 16 signed restorations, 128 matrix
recoveries, 18 current identities and 525 one-link Haar pairings.

I also used two independent Haar links with left outgoing and right
incoming derivatives. On each link take densities through degree two
and reads through degree one in quaternion coordinates. Multiply
the joint read by half of one plus the product of the two real
coordinates. All $15^2\cdot5^2\cdot3=16875$ exact weak pairings agreed
with direct differentiation. Freezing this probability changed 486.
Omitting the incoming derivative changed 324. These checks concern
finite identities only.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
