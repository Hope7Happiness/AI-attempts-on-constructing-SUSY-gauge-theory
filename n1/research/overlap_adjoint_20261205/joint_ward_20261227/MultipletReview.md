# Scope review of the joint stress and supercurrent Ward identities

**Author** — GPT-6.3 Astra AI review, operated by Guo Shaoyang.

**Verdict.** I accept the implication in [Multiplet](Multiplet.md), Theorem 3, conditional on the cited analytic inputs and the finite identities used in [Descent](Descent.md), §6. I find no circular use of the joint Ward identities. In particular, the new prescription gives both homogeneous equations on the multiplet, and the stress equation on the entire representative space. The comparison to the older moments in (M11) stops at first stress degree and keeps a prescribed exterior. Extending either qualification leads to concrete failures described below.

I checked the arguments connecting the four papers to the underlying statements at revision `0d9f05203b3f9541830535dd9acb488aef6368af`. I treated the interacting limit and its November hypotheses as inputs. I checked the use of the finite calculations and the conversion of the integer identities to exactness. I did not independently regenerate the large matrices or replay the Lean calculations. This is an AI mathematical review.

| Reviewed text | SHA-256 prefix |
|---|---|
| [Stress](Stress.md) | `49048d722bfd07df` |
| [Multiplet](Multiplet.md) | `7a3a72d245fe47db` |
| [Closure](Closure.md) | `57a1fac85f90cb37` |
| [Descent](Descent.md) | `7165f29e7187c9fa` |

## 1. What needs to be fixed

[Selection](../overlap_full_action_selection_dec26.md), §§1–2, first fixes depths and an integrable sequence of period estimates. The coupling is chosen on the resulting full-measure set, followed by the refinement with bounded deficits. The cutoff limit at each fixed period precedes the selected period limit. Use the same physical massless adjoint Majorana overlap functional, four antiperiodic spin directions, periodic SU(2) links, trivial imposed center background, all saturations, one vacuum denominator and $e_{\rm vac}=0$. Centering singletons and proving zero energy are separate operations.

The low identification in [Older fields](../overlap_schedule_older_fields_dec26.md), Theorem 2(c), uses the matrices of [Matching](../overlap_current_comparison_matching_dec26.md), (2), (6)–(7). The latter intertwine charge modulo four as well as reflected conjugation. This matters for the two chiral current spaces. The continuous tensor action on the stress already follows from [Transport](../overlap_joint_stress_transport_dec27.md), §1. For a coordinate reflection or an internal charge the corrected tensor still transforms under proper signed permutations, since the symmetry normalizes this group. The uniqueness statement in [Freedom](../overlap_joint_stress_freedom_dec27.md), (2), then applies.

I checked the rank argument using [Algebra](../overlap_supercharge_algebra_dec25.md), (17)–(18), Theorem 3, and [Inverse](../overlap_dimension_four_inverse_dec27.md), §1. The coefficient of $\Theta_{\nu\nu}$ in the opposite flux of a putative current relation tests its two entries at that axis by the invertible matrix $a t^\nu$. The two chiralities are separated by charge. The ten stresses, six bilinears, 24 first bilinear derivatives and sixteen current components are therefore independent as used in Multiplet §§4–5. This argument would fail with the free trace and axial-divergence relations. The absence of nulls in an ambient 24-dimensional space alone would say nothing about the rank of the sixteen selected vectors.

## 2. The comparison through one stress

Fix the same actual stress lift for the two common products, using [Inverse](../overlap_dimension_four_inverse_dec27.md), (1)–(5), if the lift changes. A separated null difference can still have contacts. Fix the older choice of [Ward numbers](../overlap_ward_numbers_dec26.md), Theorem 1(b), and one compatible $T^*$ of [Pair](../overlap_schedule_pair_contact_dec27.md), Theorems 2–3. On the other side the initial current-pair change must be **added** to the covariant product. For a mixed pair it is $(c'-c)/2$, since the sum in Pair (2) is unchanged. [Stress](Stress.md), §§3 and 7, permits this initial matter change.

At zero stress the only possible nonsingleton field on low inputs is a bilinear on two odd slots. On the active currents its relative coefficient vanishes by (S1) of [Current contacts](../overlap_current_contacts_dec26.md). With one stress, the bound $4-n/2-b$ leaves just a low odd field on one current, a bilinear on one bilinear, or a bilinear on two currents. All three maps have derivative order zero. In forming the inverse one has to retain the full low space. The triangular map of Inverse (2) separates the ten stress coordinates before the lower profiles are read.

In the relative presentation let $\delta$ be that remaining field map. At zero stress the stress Ward equation of the new product reads
$$
 0=D_jF^*_W[\delta[K(v);j]]
   +\big(Dq_0[T_vj]+q_1[K(v);j]+b_v^*[j]\big)F^*_W .
$$
Here $b_v^*$ is permitted by Ward numbers (24). Pair Theorem 3 fixes the supercurrent remainder. It gives no reason to set $b_v^*=0$. At the first undetermined matter degree the vacuum kills the scalar coefficient because $DF^*_1(0)=0$ and $F^*_1(0)=1$. Separated probes of the appropriate parity then kill the single field. A vector field affine on the test support supplies any constant symmetric $K(v)$ there. Repeating this argument for two currents includes the case of a previously merged pair. This proves the scalar form (M2) on the active multiplet. Universality of these blocks extends the comparison to the same unchanged exterior on both sides.

## 3. From the scalar remainder to the simultaneous equations

Three points prevent the implication from assuming the desired answer.

1. **Locality precedes consistency.** In (M5) the summed divergence is a null of top $9/2$ by [Ward](../overlap_full_action_ward_dec26.md), §1. The reduction in [Contacts](../overlap_full_action_contacts_dec26.md), (1)–(2), acts in the original product. A differentiated output is split again with all unused blocks present. Every new incidence consumes a block. The remaining positions have their ordinary expansion even when the incident output is a number. At zero stress (M2) and Pair give the scalar $S_u q_0+q_1[\theta_u(j);j]$. At a first positive stress degree (M4) tests a field remainder against $K(v)$. Eliminating the parameter momentum leaves that stress momentum independent. A symmetric tensor transverse in it has no constant or linear part, while (M6) leaves at most one derivative on a field. Thus (M7) holds before the two-spin bracket or any scalar subtraction.
2. **Closure is an operator assertion.** In [Current contacts](../overlap_current_contacts_dec26.md), (3)–(6), both mixed contacts have a leading minus in left-parameter order. Their subtraction gives $+\theta$ with coefficient $+a$ in Multiplet §3. Both equal-chirality spin parameters use the positive quarter in the order of Closure §1. Take $(\Gamma_i)^a{}_b=\Gamma^a{}_{ib}(\gamma)$ acting on coordinate columns and use the complex symmetric transpose for $e$. At a flat point the shift varies by $(\operatorname{tr}H)\partial_i u-H_{im}\partial_m u-(\partial_mH_{i\ell})u\mathsf S_{\ell m}$, as required by the one-stress contact. Parameters are frozen in a left bracket and substituted in full before spatial differentiation on the right. For two or more matter slots, the rank argument above detects even the total momentum moved to a bilinear. In positive stress degree (M9) leaves only a possible bilinear on a metric Hessian. A localized quadratic stress profile tests this last coefficient. Closure §3 also gives a direct calculation on normal jets. Neither argument uses the scalar primitive.
3. **Descent uses the actual remainder.** The vacuum in (M10) now yields the second consistency equation. Inversion and charge modulo four allow weights $0,2,4$, including the nonzero integer charge sectors divisible by four. The flat weight-zero component vanishes using Ward numbers, Lemma 1. The conversion to unit normalization scales both current tests and both spin parameters by $\sqrt a$ with $a>0$. Closure §4 and Descent §5 retain the curl of the spin connection and the dual translation action. At total degree five the rotation degrees $0,3$ require precisely supertranslation degrees $5,2$. In Descent §6, if $x=Vz$ is closed, $G'z=0$ gives $AHz=dz$. Thus $y=25200\,UHz/d$ has $(X/25200)y=x$ by $XU=VA$. The factor $25200$ is essential. The finite tensor filtration and the complete pair filtration then lift a primitive. The explicit-coordinate homotopy retains a spin ghost, so it cannot contribute a ghost-free four-form.

The remaining weight-zero primitive is $\kappa\int(d_\gamma-1)$. Its flat variation pairs an opposite current and parameter on two independent odd marks with the same real bump, giving a nonzero multiple of $a\int\phi^2$ for a suitable component. The flat hypothesis forces $\kappa=0$. This step protects the singleton normalization. For reality, the actual vacuum formula in (M7) gives the reflected identity for the anomaly with reversed Grassmann order and absolute volume. Only then may one average a primitive with its conjugate. Since the projection retains the metric and commutes with $X$, the single multiplier $e^{-L\circ\pi}$ gives (M1). No division by a general exterior expectation occurs.

## 4. Two attempts to enlarge the conclusion

**Changing the exterior.** [One-stress comparison](../overlap_dimension_four_stress_dec27.md), (1)–(4), has $Z_1=e^{u_{\rm old}}F^*_{W_*}$ modulo $h^2$. Here $W_*$ uses $T^*$ inside every transported low group. Substituting (M2) gives exactly
$$
 \Delta_0=q_0-L_0,\qquad
 \Delta_1=q_1-L_1-u_{\rm old},\qquad
 S_u\Delta_0+\Delta_1[\theta_u(j);j]=0 .
$$
The sign is also tested by replacing $F^*$ by $e^\ell F^*$ for a pure one-stress kernel term. Both $q_1$ and $u_{\rm old}$ decrease by $\ell$. Changing a coinciding exterior pair instead adds its own contact times the moment with that pair deleted, even at zero active source. The active exponential is then one. [The exact audit of Ward numbers](../overlap_ward_numbers_exact_audit_dec26.md), §2, exhibits an allowed kernel direction with a nonzero mixed derivative pair. Complementary odd pairs can even carry a field change. Hence (M11) requires the fixed exterior, or a separate inverse change on each group.

**Adding a second stress.** For the prescription of [Applications](../overlap_dimension_four_applications_dec27.md), §1, the pair law of Current contacts (9) differs from the inverse-metric law by the field profile
$$
 KH+HK+\tfrac12\big((\operatorname{tr}K)H+(\operatorname{tr}H)K\big).
$$
Taking $K=I$ near $H=fI$ gives $6fI$. The connected test removes every number and still detects the stress trace. Thus a scalar change alone cannot extend (M11) in the same coordinate. A quadratic reparametrization changes the source laws as well.

## 5. Exterior and microscopic domains

The exterior of (M1) is the one in [Field equations](../overlap_schedule_field_equations_dec26.md), Lemma 2(b), with the margins of Contacts §1 on every active position and parameter. Internal coincidences are allowed. The older comparison uses only separated groups of completed low words, with neither observations nor higher labels. For physical measured words [Evaluation](../overlap_joint_covariance_evaluation_dec27.md), (1)–(3), evaluates the whole ordered coefficient on one graph. This allows measured overlap and supplies a polynomial test. It gives no Ward action on a fixed history.

[Events](../overlap_original_current_events_dec27.md), §4, applies the independent-column change before splitting. [Prescription](../overlap_original_current_prescription_dec27.md), §§1–4, uses at most six original currents **per surviving field through top four**. [Original Ward](../overlap_original_current_ward_dec27.md), (3), and [Matrix](../overlap_original_current_matrix_dec27.md), (6)–(7), keep the actual finite projections, both current pieces and the combined subtractions. The direct comparison of Original Ward §4 has only two physical positions. [Readings](../overlap_original_current_readings_dec27.md), (4), (7)–(8), subtracts the mixed term against the full unmarked measure in source order. The axial limit uses the common cutoff refinement of [Measured bilinear](../overlap_bilinear_measured_contact_dec27.md), Proposition 3, at sufficiently large selected periods. These restrictions leave the separated physical normalization unchanged. The joint result concerns completed moments on the selected functional. It gives no finite-cutoff symmetry, no separate limit for each bare variation and no claim for another state selection.
