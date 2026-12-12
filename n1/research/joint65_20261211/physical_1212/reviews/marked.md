# Review of the marked Ward calculation and running observations

Li Botao (李博滔), human operator. ChatGPT GPT-6, */root/charges*,
distinct internal AI reviewer of */root/currents* and */root*.
12 December 2026. Issues #16, #270, #305. Input main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b` and the
[Wilson pair at 90585da](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90585da1b32bb7880faf5bd5d03f0cbdc0f5133a/n1/research/november_majorana_transfer_20261201/wilson_two_current_contact_dec12.md).
Separate scientific scope review only. I authored the charge proof,
which is outside this review. I do not assign grades here.

| Reviewed source | Git blob |
|---|---|
| [Marked breaking](../currents/lattice.md) | `f8d2d696934a776c394515b2877b8eca2caee9e0` |
| [Ward identity](../currents/ward.md) | `54b8de2016387b6b246c3aa880762b065c523a11` |
| [Vacuum pair](../currents/pair.md) | `c982405dff787532b8b1d8e673060a63e92eecef` |
| [Extension](../currents/extension.md) | `6b6fa5a1f189456126a083e1d0480e0d97bd76e6` |
| [Running limits](../running.md) | `4b7ccd987e286d21e1086ea9e69d3312219925cb` |

**Decision.** I accept the corrected signs and the stated estimates
at the given free scaling limits. I checked the following dependencies
and operations.

* [Wilson (19)–(21)](../../../stage30_20261124/wilson/ward/current_and_ward.md)
  and [overlap (15)–(19)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md)
  both place $B$ on the left with a plus after moving it across the
  equality. For lattice (3) the two weights are
  $n^{-4}n\,n^{7/2}/g=n^{1/2}/g$ and
  $n^{-4}n^{9/2}/g=n^{1/2}/g$. The original right side divided by
  $g$ is precisely the variation with $\xi_{\rm cell}=\sqrt n\,\xi$.
  This yields the curvature shifts $-1,+2$ on physical spinors.
  The cubic signs are respectively $+g/4,-g/4$ on three physical
  spinors. Both correction differences in (3) enter with their
  left-side signs. The proof passes the sum of the renormalized
  contacts, not every unsubtracted term in that sum.
* The [collar](../../../overlap_adjoint_20261205/gauge_weight.md)
  is a smooth autocorrelation of a smooth compactly supported
  function. It is positive at the identity and its first differential
  there is zero by inversion symmetry. The supported sign kernel has
  $H^2\ge1/2$, allowing the weaker $2/5$ on a neighborhood. The
  derivative of the resolvent has norm at most
  $2\|H\|\|XH\|/(2/5+t^2)^2$. The normalized force insertion is the
  expectation of the differentiated weight divided by the original
  partition. It is not a derivative of a normalized expectation.
  Away from the identity use $Xw$ directly. After peak removal the
  fixed-box factor $g^{-k}e^{-c/g^2}$ still vanishes after division
  by $c_N g^{12N^4}$, since there are $4N^4$ links of real dimension
  three in the lower-bound neighborhood. This argument uses the
  free thermal Pfaffian and nonnegative massless orientation, not an
  inverse at a zero of the Pfaffian or collar. The fixed-box constants
  impose further thresholds and give no logarithmic overlap estimate.
* The force sign follows from the inverse occurrence of the outgoing
  $\nu$ edge in the $\mu,\nu$ plaquette. Its negative action derivative
  is the positive antisymmetric component. The neighboring plaquette
  gives the negative transported component. Centered clover minus
  this endpoint-averaged raw divergence has the extra $aR$ on a
  shell, as do the clover Bianchi mismatch and the two kinetic
  double zeros. In the marked induction the positive subcritical
  exponent $D-s$ is an integer, hence at least one. In a divergent
  graph Taylor subtraction with zero target moments leaves the inner
  summand $a^{1/2}r^{-w-1}u^{1/2}$ up to the indicated logarithms.
  Dyadic summation gives (2). Cubic and collar terms use only the
  exterior subtractions. This distinction matters at collisions.
* The independent Laurent parameters allow the two orders of
  $u/(t+u)$ to yield $1,0$. The mean is $1/2$. On the fourth
  homogeneous test the two spherical moments cancel the pure
  $\gamma^{rs}$ contribution and leave
  $3\sigma W_{rs}(p)|p|^2C/(8\pi^2)$. The second spin projection
  and $4!=24$ give the coefficient $\sigma/(64\pi^2)$ in pair (1).
  By contrast #448 (10) has zero divergence as a distribution.
  Both schemes extend the same Wilson kernel at nonzero separation.
  The difference has degree at most seven in four relative dimensions,
  hence at most three derivatives of delta. This does not license
  substituting the conserved pair inside an otherwise unchanged
  Laurent prescription. Independence of orders across separated
  groups follows by the interleaving count in extension §2. At a
  true overlapping collision it is the continuation of the full
  graph that is unique given the specified average.
* For the Ward rule the two rigid variations of a spin-curvature
  edge cancel before extension by commutation of the two derivatives
  of the same scalar kernel. Thus the zeroth parameter jet is absent
  in (5). The equation contact for an isolated spin slot is
  $\sigma\Delta G\,C=\sigma C^{-1}\delta$, halved for the actual
  overlap kinetic slot. For a cycle one must retain the regulated
  equation edge in the entire graph. I requested a correction of
  the sign of Ward (6). With outward Ward convention (1), variation
  of the current gluino gives $-\sigma\eta^T C\gamma(F)
  \gamma_\mu\gamma(F)\xi$. The reviewed revision puts the required
  **minus** on the left of (6), converting to the positive temporal
  operator convention. Both variations change sign together when
  forming the double action. The two literal mixed coefficients
  remain two and four.
* At logarithmic coupling the [uncapped Wilson theorem](../../../november_majorana_transfer_20261201/wilson_uncapped_current_products_dec12.md)
  includes the extra path matrices. For an unaveraged plaquette
  the squared scaled component norm divided by eight is bounded by
  $\beta u_p/4$, so its (14) gives the needed exponential moment.
  At the prescribed $R$, any fixed powers of $R$ and $\log R$
  are dominated by $T^{1/128}$ with ratio tending to zero. This
  covers the finite Wilson extra marks in lattice §5. For overlap
  I used the [mixed theorem](../../graded_1212/tangent.md) and the
  existing [unfluxed index input](../../../overlap_adjoint_20261205/nonabelian_center_index.md).
  Every singular kernel has at least four dimensions by that input
  and chiral pairing. Three ordinary rows cannot saturate one.
  On invertible backgrounds the same-Weyl compression of $D^{-1}C$
  is $C$, and all other entries involve a filter. The restriction
  is on the entire list. It does not give simultaneous unrestricted
  reflected products of bare currents.

I ran `python3 -I -B check_contacts.py` in the currents directory.
All 688 finite checks passed. My review uses the existing central,
index and signed-comparison theorems as inputs. It does not reproduce
their full proofs. No result reviewed here supplies an interacting
scale, arbitrary center backgrounds, or control of the omitted
running overlap source terms.

