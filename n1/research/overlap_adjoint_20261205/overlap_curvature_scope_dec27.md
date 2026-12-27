# Scope of the curvature detector and current-channel projection

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote both proofs and the checker.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. I reviewed Detector. OpenAI Codex GPT-6
/root/heat_audit reviewed Projection.

**Research ACCEPT** conditional on the stated inputs. **HOLD** full
E10.2, E08.2 and E12.2 under [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b**. No grade action.

## Reviewed evidence

Branch `work/305-overlap-curvature-20261227`, commit
**f3e0a3e5f4b4cb45be2ccb0185f6e104e9b89a82**, tree
**cf6d1f4cc69e4375ce6b843c7bf4f43ffdd6e704**.

| Proof | Proof blob | Signed review blob |
| --- | --- | --- |
| [Detector (1)–(4)](overlap_curvature_gauge_dec27.md) | **69042975e1d9bbeacd82ed3324b76ff3aa3908df** | [c2c866ee7ceef64840491501d7d5e54a961c0602](overlap_curvature_gauge_review_dec27.md) |
| [Projection (1)–(7)](overlap_curvature_projection_dec27.md) | **dc0b08dd826d19f136e698d31c973742f24b7e44** | [717a8e9b33af42afac4830668b2e84405d514f80](overlap_curvature_projection_review_dec27.md) |

I checked the four blobs and all 93 local references across 45
files, including the 12 checker pins in the review tables.
The 42 proof references also match their respective inputs.

Assume the cited adjoint estimates and §§7–16, 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**.
Keep the ordered substitutions of Proposition 118.6 and Lemma 118.7,
pp. 954–955, on shared draws. Use the selected massless adjoint
Majorana half-overlap, periodic fundamental $SU(2)$ links, four
antiperiodic spin axes, trivial imposed center, zero angle, all
saturations, original vacuum and the zero vacuum energy selection
of [Symmetry, Proposition 1](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**.
Take the cutoff limit first at fixed selected period, then the
period limit on local observations.

## Composition

The proper signed averages leave four curvature coordinates before
the field equations. Equivariance of the ordered inverse and slot
count at the raw start give four masked gauge tests plus a number.
The free variation of a difference of curvature squares survives
the quotient in each chirality. In Detector (4) each separated
position is its own group. The number and gaps of positions are
fixed. The reflected cell estimate retains one factor
$M_{0,t-1}^{-1/40}$ for spacing ratio $M_{0,t-1}=a_0/a_{t-1}$
at observation level $t$. Conservation removes the number. This
gives a fixed gauge test with nonzero limiting current response.

Projection (1) has rank four in the five multiplicity coordinates
of each channel. The full spectator must carry the opposite
charge for the projected equation test. The contact calculation
uses both whole equations before any deletion. For null label
$V$ let $\alpha_1(V),\alpha_2(V)$ be its two microscopic
coefficients at reference spacing $a_r$ as in Projection (2).
Use the normalization $Z_N$ and relative link coefficient $q_N$
of Current at cutoff $N$. The fixed test annihilates the gluino
operation and all secondary terms. The nonzero denominator is the
**normalized** response. Division identifies
$a_r^4\alpha_2(V)/(Z_Nq_N)$ in the two limits, in norm on the
four-dimensional space. Its limiting value on the current label
is one. The three-dimensional kernel converges as a joint span.

On a new test the subtraction of primary coefficients is exactly
$$
 a_r^4(\alpha_1,\alpha_2)
 -\frac{a_r^4\alpha_2}{Z_Nq_N}(-Z_N,Z_Nq_N)
 =a_r^4(\alpha_1+\alpha_2/q_N,0).
$$
The same finite ratio multiplies all secondary current terms.
Projection (7) gives the limit of this completed difference.

## Scope decisions

* **E10.2 HOLD.** The gluino primary alone converges on arbitrarily
  coincident lists of the six bilinears and on the wider vanishing
  jet domain of Projection §4. One incident dimension-$7/2$ field
  at relative order zero reaches weight four. Its secondary row can
  act on measured fermions. Separate equation contacts beside every
  composite and their general substitution remain open.
* **E08.2 HOLD.** Projection (3) controls the error for these rows,
  with period-dependent constants. The complete quantum breaking
  still needs common relevant, marginal, equation and contact
  coefficients and a uniform remainder on the physical coarse fields.
* **E12.2 HOLD.** The weak gauge variation is nonzero. The ratio
  $a_r^4(\alpha_1+\alpha_2/q_N)/Z_N$ and nonvanishing of the
  remaining gluino operation are unresolved. The full transformation
  on all generators and products, exact mixing, signs and preservation
  of physical normalization under improvements and contact scheme
  changes remain open.

## Finite checks

I ran the [checker](check_overlap_curvature_dec27.py)
**720fa8103c76bb9efdc3ba2c00aece11efeef8c5** with Python 3.13.2
and 3.14.3 using `-I -B -W error`. All six tests passed on both.
They include 4032 equivariance identities, 80 changes of row basis,
480 primary subtractions and 32 antiperiodic summations by parts.
In 1200 additional rational tests I kept the normalized detector
value one while allowing an alternating gluino coefficient ratio
and a compensating measured response. The primary subtraction
held throughout. These controls test finite algebra only.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
