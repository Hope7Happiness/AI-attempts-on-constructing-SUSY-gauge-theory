# Review of the gluino contact and the rank of the measured equations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the proofs. I am OpenAI Codex GPT-6
/root/folded_review, a distinct same-family internal AI reviewer.
I previously reviewed the gauge detector and the
[curvature scope](overlap_curvature_scope_dec27.md)
**67ddb3aebc67e1afac094444aa2da0aff358c993**.

**Research ACCEPT** under the stated hypotheses. **HOLD** full E10.2,
E08.2 and E12.2 under [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b**. No grade action.

Branch `work/305-overlap-gluino-20261227`, commit
**0719594dfc537b70f7db48be64a37b2ab21a3db7**, tree
**117942d52a5937f67bb5641686332687711fc839**, parent
**bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

| Proof | Blob |
| --- | --- |
| [Window (1)–(6)](overlap_gluino_window_dec27.md) | **143292b31c0dcf22f2c15ca0c69f3e392a8d90aa** |
| [Moments (1)–(10)](overlap_gluino_moments_dec27.md) | **ca5ca3d599f92fbbe5b6d59509c4f6e8c83b3940** |
| [Rank (1)–(8)](overlap_gluino_rank_dec27.md) | **76b427dfbee7982027d47cee8a6b7d04c1da9512** |

All 43 local references in the proofs match the commit. The 40
references outside the three proofs also match its parent.
I assume the cited adjoint estimates and §§7–16, 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**. Keep the ordered
substitution on shared draws of Proposition 118.6 and Lemma 118.7,
pp. 954–955. Use the massless adjoint Majorana half-overlap, periodic
fundamental $SU(2)$ links, four antiperiodic spin axes, zero angle,
trivial imposed center, original vacuum and all saturations. Require
the zero vacuum energy selection of [Symmetry, Proposition 1](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**. Take the cutoff limit at
fixed selected period and observation level, then the period limit.

## 1. The first mixed step

In Window (3)–(4) the odd measurement $A$ and the even measurement
$B$ start raw at level $s$. The physical singleton arrives there
alone from cutoff $N$. Centering $B$ removes exactly the disconnected
partition allowed by parity. Short (26)–(27) compare the singleton
with the regular start at $t$ before joining. Hybrid (2) uses disjoint
source labels, so the two new inputs can meet the old one at the
same site. The estimates retain the old packing, common guards and
conditional law. Only the first step has a raw spin end.

For the flat occupied projection $P$ and graph $G$, the identities
$PG=G$, $GP=P$ give
$$
 PG(1-P)=G-P,\qquad (1-G)(1-P)=1-G.
$$
Together with $PG=G$ these give the regular pair and the two mixed
orders. They hold for the rectangular contraction at zero displacement
with the same range and restriction. The open ends in Phase (2) are
unchanged. The two odd source variables give the field-order minus.

In the total norm of Window (6), Columns (2) includes the extracted
scalar. Weighting one step of ratio $L$ by $L^{29/10}$ leaves
$C_jL^{-1/10}$ at plateau index $j$, with no child multiplicity.
At most two joins occur on three labels in a cell. The extra cost
of the retained inputs is a fixed power of $P_q M$ in Window (1)–(2).
Reducing the source radius as in Window §3 absorbs it in Short
(13)–(14). One factor $M_{l_0,q}^{-14/5}$ survives per filled cell
at the fixed lower level $l_0$. The terms with the crude exponential
cost in the number of steps carry the small link unit $t_q$.
Window (2) then gives the required vanishing of the errors.

## 2. Holding one singular line fixed

Moments (3) uses the dual norm of smooth profiles at a root.
Columns §1 takes the test supremum inside the coefficient sums.
The divided remainder in Short (25) has step factor $C_j/L$.
Recovering one link derivative and one spin component on the local
box costs powers of its radius. The exponential tail absorbs the
descendant count outside the box. This avoids an absolute mass
estimate on the fine point evaluations.

For weight $9/2$ the constant and first profile moments with both
slots constant vanish. The first curl moment is defined modulo the
four components of the exterior derivative of an affine two-form.
Each can be changed by the exact forward identity in Moments (4).
The same zero constant moment removes the half-plaquette offset.
The power of $M$ in Moments (5) is $w-7/2$ for field weight $w$.

On the gluino equation $V_E$, fixing the singular spin line near
$A$ differentiates the whole product of the profile $f$ and the
far curvature kernel $K$ with sign $-1$. Fixing the near curvature
at $B$ gives $f\slashed\partial U=0$ for the far spin kernel $U$.
Thus the logarithmic absolute bound of Moments (7) multiplies a
vanishing error. For each divergence row the two displacement
moments on the far kernel cancel, leaving precisely the negative
profile derivative. Its cancellation with the profile current holds
in both orders.

The field-order Dirac contact is $-2\mathsf C^{-1}\delta_0$ for the
charge matrix $\mathsf C$. At separation $R e_4$ the opposite-duality
curl table in Detector (2) order is
$\operatorname{diag}(8,8,-8)/(\pi^2R^4)$. The third partition starts
with plane $14$. The first partition gives $2\cdot3\cdot2\cdot8^2=768$
in Moments (10). A nonzero spin entry and small positive smears
therefore give nonzero free flux $D$. Conservation away from the
supports gives opposite profile-current fluxes. The two measured
rows on the free equation, profile current and two summations by
parts have limit
$$
 \begin{pmatrix}-D&D&0&0\\0&-D&0&0\end{pmatrix}.
$$

## 3. Fixed tests and the quotient

The separated functional of Rank (1) has nonzero value on the
second profile current. Its kernel has dimension four, hence is
the pullback of the physical null space by the invertible change
$I_q$. Rank (2) costs at most $C\varepsilon_q$ on unit vectors.
Window (2),(5) allow this correction on both measurements. A
derivative profile annihilates the constant test at each step.
The corrected first profile current thus maps to a nonzero multiple
of the conserved current vector $V_J$. The limiting minor $D^2$
supplies a successful **fixed** interior $q$.

For the test $f_B$ all exterior letters come from $A$. The identity
part of the gluino deletion misses them. The remaining overlap kernel
across the fixed positive gap beats every cutoff power.
[Separated §4 (3)](overlap_physical_current_deletions_dec26.md)
**edab90a8a9682744de1942fb76ac6a3278f9a0cc** allows any unit-bounded
factor depending on the entire history, including the overlapping
gauge coefficient after taking out its fixed bound. No link derivative
is discarded. With the responses $m_A,m_B$ of Rank (3), this gives
$\lambda(U)=m_B(U)/m_B(V_J)$ for every physical null vector $U$.

Subtracting the full current with the finite gauge ratio leaves
the coefficient $\beta_N(U)$ of Rank (5). On its vector $U_*$ the
response $m_A(U_*)$ is the nonzero minor divided by the second pivot.
The finite **products** have nonzero limiting denominator, so their
quotient gives Rank (6) in norm on the four multiplicities. The same
ratio works for each allowed singleton measurement. The two finite
functionals on $(V_J,U_*)$ tend to the identity matrix. Inverting
this minor gives convergent projections onto their joint kernel.
At finite cutoff that kernel transports to precisely the two effective
summations by parts. The measured rank is two in each chirality.

## Scope

* **E10.2 HOLD.** The pure gluino primary converges by itself on the
  vanishing-jet domain of Projection §4, including all coincidences
  of finite lists of the six bilinears. One incident field of weight
  $7/2$ already reaches residual weight four at relative order zero.
  General products retain the secondary differences. Both equations
  with every separate contact and unrestricted current substitution
  remain open.
* **E08.2 HOLD.** The selected rows leave the full local quantum
  breaking on physical coarse fields open, including one common
  choice of relevant, marginal, equation and coincident terms and a
  uniform remainder on the actual measure.
* **E12.2 HOLD.** The relative gluino ratio leaves
  $\beta_N(U_*)/Z_N$ undetermined at the current normalization $Z_N$.
  The gauge primary on arbitrary exterior measurements, the exact
  physical transformation on all generators and products with signs
  and mixing, and preservation of normalization under improvements
  and contact changes remain open.

## Finite controls

I ran the following earlier checks with Python 3.13.2 and
`-I -B -W error`. All passed.

| Check | Blob | Count |
| --- | --- | --- |
| [Short](check_overlap_schedule_short_distance_dec26.py) | **67cd6f0ad6e8db06c1c4ce2d34070e9a9e87cc7d** | 12838 comparisons |
| [Equations](check_overlap_schedule_field_equations_dec26.py) | **181a9a0ac0cf4287cc869d7ac43f43e6f510dd14** | 2670 comparisons |
| [Phase](check_overlap_current_phase_dec25.py) | **aa3d3e9ec1af93a1cda8b63cae795cd72e222c31** | 5 tests |
| [Variation](check_overlap_variation_dec27.py) | **4c1ab28043e740598918acf693aff7736696f5c2** | 15 tests |
| [Curvature](check_overlap_curvature_dec27.py) | **720fa8103c76bb9efdc3ba2c00aece11efeef8c5** | 6 tests |

I also checked 256 rational oblique graphs, 324 forward Bianchi
identities on a periodic grid, 512 translated first-moment trials,
512 rational rank and subtraction trials, 36 plane covariances and
18 opposite-duality entries. These checks concern finite algebra.
The review is independent of the new checker.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
