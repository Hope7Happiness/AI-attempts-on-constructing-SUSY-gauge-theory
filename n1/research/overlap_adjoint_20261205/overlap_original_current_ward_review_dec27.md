# Scientific review of the combined original Ward contact

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E07.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed several inputs, including
Prescription. I checked the live issue and the three acceptance
statements.

**ACCEPT [Original Ward §§1–4, (1)–(4)](overlap_original_current_ward_dec27.md)**
at **5ebe06f7204ec638758fd011d6a364b08e2ecc68**
in **44c7de5412324a06a4f169154de32234cfc9c72d**.
All 15 direct input pins agree on disk and at
**df5adac6be7f57d68fd258c0a9b23c9eca452002**.
I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955. The transfer
acts linearly on the entire ket with shared substitutions.
Factorization after averaging would need the support hypotheses
there. No such factorization at a contact is used.

Assume the cited adjoint estimates and November §§7–16 and
118–120. Use the massless $SU(2)$ adjoint Majorana overlap,
periodic fundamental links, spin antiperiodic on all four axes,
trivial imposed center, zero angle, all saturations and one
original vacuum denominator. Take the cutoff limit at fixed
selected period before the selected period limit.

## 1. Unmodified identity and weak variation

Use [Ward (4), (11), (13)–(20)](ward20_current_and_defect.md)
**b329e53892664337843c780a5750c964309e57af**.
The spinor parameter and the gluino have equal seam signs.
Their product in each endpoint velocity is periodic and
the centered difference is skew under the signed lattice
pairing. For $f=\xi^TC$ and spacing $a_N$, the site
difference of the row is $a_N\partial_\mu^c f$.
With the smearing and normalization of
[Matrix (1), §3](overlap_original_current_matrix_dec27.md)
**acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**,
multiplying Ward (19) by $-Z_N/(ht_N)$ gives (1).
In particular $B$ enters positively, $gQ_\xi$ negatively
and the link coefficient is one. The factor $2/g$ in
$Q_\xi\lambda$ is that of the literal half-overlap.
[Full rows (1)–(3)](overlap_complete_breaking_dec26.md)
**5a929d45142dc5b2042a37236fb186f63c0bc7cb**
also tracks the change to centered letters. The raw
defect in (1) has no deletion made on just one side.

At fixed cutoff use the original measure on the left
of the Berezin pairing. For an ordered monomial its
ordered complementary monomial, times the sign of their
concatenation, extracts precisely that coefficient.
Thus a functional of the transferred state is multiplication
under the original integral by a polynomial. Inserting a raw
letter first feeds the state times that letter into the same
functional. This argument includes zero vacuum Pfaffians.

Average the polynomial coefficients with their conditional
weights before differentiating. For a left link generator
$X$, a bounded coefficient $u$ and the smooth velocity and
weight coefficient $p$ in their original order,
$$
 \langle Xu,p\rangle=-\int u\,Xp,\qquad
 |\langle X(u-v),p\rangle|\le\|u-v\|_{L^1}\|Xp\|_\infty .
$$
The measure is Haar. The collar supplies the smooth extension
of $p$ at fixed depth. The sum of the velocity divergences
vanishes by Ward (13). This proves the weak rule including
the conditional law. It allows a smooth factor to be split
off by the product rule and needs no derivative bound on a
Borel observation. For $O=S_\nu Y$ the term is
$-g(Q_\xi S_\nu)Y+g S_\nu Q_\xi Y$.
[Two currents (1)–(4), (9)–(19)](double_current_legendre_contacts_dec08.md)
**b7e0a3ef6ad909ba5007fa9b676501a9a087f98a**
gives $+4$ on the stress-shaped tensor in $gQ_\xi S_\nu$,
hence $-4$ in this first term. The odd velocity precedes
the remaining gluino in the four-leaf variation.

## 2. Incidences and support

For [Block (2)](overlap_microscopic_marks_block_dec26.md)
**c59bd402aae03b0d063e9504350be1bb5e587fdd**
let $\theta$ carry just the distinguished odd mark.
The skew charge pairing of two odd columns is symmetric
under their simultaneous interchange. The cross term with
the centered auxiliary column $z_{\rm c}$ therefore has
coefficient one. Deleting that incidence multiplies the
raw generating expression by $1-\theta^TC^{-1}z_{\rm c}$
before extraction. For a deleted equation incidence use
$1-\xi^T F C^{-1}\theta$ on those rows, with $\xi$ now
the equation sources of Block. Any two such selected
terms repeat the distinguished mark and vanish.
The remaining raw and centered cross terms, the joint
equation subtraction and the actual common noise stay
as prescribed in [Contacts (1), §3](overlap_joint_schedule_contacts_dec26.md)
**24bc7c181e95df09246f538a18e4f703027665f6**.
[Mixed starts §§2, 4](overlap_original_current_hybrid_dec27.md)
**447ccfffabbbf4103f96167ce1f398de064e2c30**
places retained extractions on the common incoming ket.
In particular a deleted incidence with a retained slot
is taken before that slot is extracted.

In [Batches §§1–2](overlap_dimension_four_batches_dec27.md)
**ba74552ecbb592d43686ca57ebbec53f13af80ee**
a nonsingleton containing the distinguished label tests
a diagonal of the initial variables. If that label remains
a singleton, each active event touching it meets another
present position. Its close factor or any derivative needs
an original argument there within $C_E a_{q_E}$. If a
required label has been consumed, its event is absent.
Replacing every incident multiplier by one leaves the
restricted operations, even for ordered ties, repeated
arguments and nested mergers. This uses the same numerical
exponential and the same transported choices.

One may multiply raw current rows on the expanded terms
where separation has been lost. Their mutual fine centering
difference is supported at identical sites and vanishes on
the recombined separated singleton test. Hence the empty
close selection yields the raw multiplication in (2) with
the specified incident conversions. No estimate on a single
expanded term as the radii shrink is implied. The physical
support argument precedes the replacements. The centered
difference adds at most $a_N$. Fixed auxiliary columns can
have the full extent of their measuring cells.

## 3. What converges

With $r_N=k_1/(\hat u_1-\hat u_2/2)$ of Matrix,
$$
 Z_NS=r_N(J_N^{u_N})^\sharp,\qquad
 J_N^{u_N}-Z_NS=(1-r_N)(J_N^{u_N})^\sharp+(J_N^{u_N})^\flat .
$$
Use these equalities on the full completed tensor, including
all blocks containing the distinguished slot. Equations
(1) and (2) give (3) by addition. The centered derivative is
the mean of the ordinary derivative over the signed segment.
The odd Taylor term integrates to zero, and the quadratic
remainder costs $a_N^2\|\partial_\mu^3 f\|_{C^k}/6$.
The fixed higher seminorms and the slow common sequence of
[Prescription (1)–(6)](overlap_original_current_prescription_dec27.md)
**ead8c229f462735691838a261f357c34e3747886**
therefore apply to these moving tests also on joint boxes.

At fixed period the **sum** of the raw variation, defect
and incident correction converges in full output variation
to the completed sharp reading. The last line of (3)
converges to the flat reading since $r_N\to1$. After the
channel factor of [Pair (1)–(5), (14)](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**
the positive profile derivative gives the full physical
reading. Matrix (7) has the opposite sign before the
factor $-\kappa$ of Pair (5).

On the vacuum and product of [Applications §§1, 4–5](overlap_dimension_four_applications_dec27.md)
**b489b2071233e84bd24a85cc9af2ab35f85c9fd4**
the polynomial identity uses the one-, two- and three-label
contacts. In field order $\bar J J$ the two stress factors
are $a,-a$. The improvements inside their parentheses have
coefficients $(1/2,\varsigma/4)$ and $(-1/2,\varsigma/4)$
respectively, as clarified in the revision. Pair (2) fixes
the sum of the two derivative coefficients.
[Evaluation (1)–(3)](overlap_joint_covariance_evaluation_dec27.md)
**b05723c06ecd352845b0eed53e1d945ec387f16e**
uses one whole measured coefficient on physical words.
The volume assertion is on the stated local tests.
An arbitrary history observation retains the differentiated
output identity without a separate symmetry at fixed history.

## 4. Direct pair and inversion

For the two original measured currents,
[Marked (6)–(7)](overlap_marked_identity_dec26.md)
**42e7bd87deb31f5a72dc61563e70c0e81b69614a**
adds the fine pairing, subtracts the centered bilinear and
adds the scalar in field order. For $k$ other odd slots the
extra conversion on inserting two odd slots has sign
$(-1)^{(k+2)(k+1)/2-k(k-1)/2}=-1$.
Thus the subtraction in [Readings (3)–(8)](overlap_original_current_readings_dec27.md)
**5664d2ed2b2f56c73257681c776f70dff3fe18a6**
adds the six-test form times the unmarked coefficient in
field order. Project both rows with the actual finite
multipliers, including in the change of readings for a
bilinear shift.

The revised comparison takes the limits of the two whole
corrected pairs. Their common raw term cancels on subtraction.
This proves convergence of the difference of corrections
to zero without separate limits for them. The direct test
has exactly two physical positions. Additional polynomial
marks use (3) on every sublist. Apply the inverse recursion
and restored scalar logarithm to these sums. For transformed
probes use the invertible boxes and stationary restriction of
[Exchange §§2–3](overlap_original_current_exchange_dec27.md)
**1904ba197dab1fed14f0a06c1fde489272d7218d**.
This does not extend the direct six-test comparison to
additional physical probes.

## 5. Independent checks

I used four Grassmann letters with the charge matrix in two
skew blocks and a diagonal kinetic matrix constant on each
block. I included ranks zero, two and four. With two marks,
two auxiliary species, one ordinary and two equation sources,
I compared direct Berezin extraction with the centered form
and restored incidences. All 12,288 coefficients of 96
polynomials agreed. Reversing the deletion sign changed 71
polynomials. All 256 complementary monomial tests passed.

On the unit quaternion realization of $SU(2)$, I tested
the weak derivative of the indicator of $x_0>0$ along
the first left generator in the frame of Ward §1. Here
$x_0,x_1$ are the coefficients of the identity and twice
the first generator, so $Xx_0=-x_1/2$. The weak
boundary term is $-x_1\delta(x_0)/2$. Exact sphere moments
agreed on all 4,096 monomials of individual degrees zero
through seven, including 64 nonzero boundary readings.
On 1,484 histories of three partitions and removals keeping
one singleton, I checked 32,553 incident sets and 44,946
restrictions. All 99 coefficients in polynomial expansions
of up to nine repeated close factors agreed.

I ran the following checks with Python 3.13 and options
`-I -B -W error` on the named files, using Python 3.14
for the last one.

* [Seam controls](check_overlap_ap_ward_dec25.py)
  **1737bf2b58b15876bce72acdba0c0238a31e5e02**
  passed 12,960 summations by parts and 6,912 lift checks.
* [Microscopic checks](check_overlap_microscopic_marks_dec26.py)
  **04f1a27ec11cecd99e46f902e0acb86c1ab9c626**
  and [Coincident checks](check_overlap_coincident_marks_dec26.py)
  **7b16de10f3a0e02c45f50ede8056226d012e404b**
  passed 11 and 12 tests.
* [Marked checks](check_overlap_marked_identity_dec26.py)
  **e2a5d968c39165941f1e6d5d3ee56072346f71a0**
  passed 196 checks including numerical diagnostics.
* [Bilinear checks](check_overlap_bilinear_measured_contact_dec27.py)
  **24677c297b586731da133f7ea1e1eef5cac3fdef**
  passed 428 comparisons.
* [Legendre checks](check_double_current_legendre_contacts_dec08.py)
  **c1423ce284bebe5c62368488d952045f4b442675**
  passed 804 assertions.

Acceptance is conditional on the cited analytic estimates.
Separate limits of the defect and variations, uncorrected
six readings and gauge row at coincidences remain open.
The finite checks do not certify those estimates. Grading
and formal verification are outside this review.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
