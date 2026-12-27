# Scientific review of the microscopic changes through dimension four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed earlier
work in this series.

**ACCEPT [Stencils §§1–4, (1)–(5)](overlap_dimension_four_stencils_dec27.md)**
at **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149** for
each fixed ordered list with both starts at the microscopic
mesh. All fourteen direct pins and the eight additional
sources and checks below match disk and main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7 on
pp. 954–955. The transferred insertion is the entire
ordered product with common arguments retained.
Assume the cited November and adjoint estimates.
[Common (1)–(3)](overlap_schedule_common_dec26.md)
**c07cdcd69795530093b3566ba10ce8640ca61923**
fixes identical spacing $a$ and bare coupling.
Use $M=a_0^2/a$ with $a_0^2$ the second
reference spacing and $N=N_2$ its cutoff depth.
[Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
keeps the same massless SU(2) adjoint Majorana overlap,
four antiperiodic spin axes, periodic links, trivial
imposed center, zero angle, all saturated terms and
one vacuum normalization. Retain the selected cutoff
and subsequent period limits.

## 1. Raw columns and their inverse

[Words (1)–(3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**
and [Insertions (1)–(2)](overlap_division_insertions_dec24.md)
**580320f6fd4bbbce6466c0472710532b7ed59b82**
give anticommuting centered $X$ at fixed links.
The adjoint transports are even. Thus
$$
 (\nabla_\mu X_\alpha)\cdot X_\beta
       =-X_\beta\cdot\nabla_\mu X_\alpha .
$$
This exchanges which spin label is differentiated.
It does not impose antisymmetry on the resulting
ordered pair. A single adjoint gives no invariant.
The two-clover and differentiated pair counts in
[Fields (3)–(5)](overlap_fields_all_dimensions_dec25.md)
**62a24320746e84e9a011578754baed6f9886bbbd**
are $6\cdot7/2=21$ and $4^3=64$. On this span,
[Old step (1), Lemma 1, (7)–(12)](overlap_composite_step_dec25.md)
**00e1f47fca40616f1b903db9a731aa1e24dd7e00**
gives the identity reading in the stated weighted
coordinates. In particular the centered difference
on a constant gives zero and on the corresponding
linear test gives $(1+1)/2=1$. No quotient by a
field equation or a total derivative occurs.

[Matching (1)–(2)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
omits $a^4$ from each low matrix. Restore it in
per-site coordinates. In the top block use
[Old products (3)–(7), (11)](overlap_composite_products_dec25.md)
**cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**
and [Products (1)–(8)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
Each inverse step carries $L^{-4}$, so
$$
 (a_r^i)^4
 \prod_{\substack{r<l\le N_i\\\mathrm{steps}}} L_l^{-4}=a^4 .
$$
[Columns (4)–(8)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
has no entry into $(4,0)$ from a lower field,
even a bilinear $(3,\gamma)$ with profile
derivative index $|\gamma|=1$.
This triangularity survives inversion. The inverse
at the reference acts first in the lift. The two
bare weights act last. Solving for the input
therefore removes the bare weights first. This
checks (3) including the order of matrices.
Subtract the full singleton before solving the
two remaining bilinear tests, value and derivative.

For the common schedule [Integration §1](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
gives $t_N^{-2}=x_N/S_N^2$. The factor $x_N$ is
bounded by $C(1+\log M)$ separately from the
scale polynomials. The weight delays control $h_N$
and its inverse. [Older fields §3, (5)](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
compares the endpoint units, with fixed old $h$.
Old step (9) cancels the old volume powers up
to each prescribed positive exponent. On the
new side [Breaking (1)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**
pays the pre-ratio constants of both scaled
diagonal products. This proves (4). Lower
coordinates can cost fixed powers of $M$.

## 2. Recursion, signs and growth

By [Minimal Lemma 1](overlap_coinciding_ward_dec25.md)
**f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**
a forbidden old component has terminal value
zero. In the new recursion the reading space
already enforces this bound. For a grouped
block $A$, a derivative on the diagonal is
the sum of the corresponding derivatives at
every position of $A$. Its total order rises by
one. A partition of $B$ with outputs of weight
$\Delta'_A$ and derivative orders $k_A$ leaves
the nonnegative allowance
$$
 w_B-4-\sum_{\substack{A\\\mathrm{partition}}}
                 (\Delta'_A-4+k_A)
 =\sum_{\substack{A\\\mathrm{partition}}}
                 (w_A-\Delta'_A-k_A).
$$
Hence a top output requires only top inputs and
top blocks, all without derivatives. In the old
upward recursion its initial coefficient is zero
for a nonsingleton. A forcing $C_\kappa L^{\kappa s}$
from Minimal (5) with fixed old ratio $L$ and
the top lift of Old step (9)
give a total bound
$$
 C_\kappa\sum_{\substack{0\le s<N_1\\\mathrm{levels}}}
 L^{\kappa(N_1-s)} L^{\kappa s}
 = C_\kappa N_1 L^{\kappa N_1}.
$$
Here $L^{N_1}=a_0^1 M/a_0^2$. Use smaller
$\kappa$ to pay the level count. Products (6)
at $N$ gives the new bound directly. There
are finitely many partitions at fixed degree,
so splitting the exponent among their factors
proves (2).

[Low contacts, Source order and (1)–(5)](overlap_current_comparison_contacts_dec26.md)
**4672fd94a4703353106bbe6690ebfc8e80f1a6c3**
and [Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
distinguish occupied and field-order coefficients.
With $m$ odd input positions the phase to left
physical sources is
$$
 \mathrm i^{m\bmod2}(-1)^{m(m-1)/2}=\mathrm i^m .
$$
It multiplies over incident blocks, leaving the
actual source permutation sign. In particular
two odd inputs collapsed to a bilinear require
the minus on their ordered source product.
No further sign is inserted for a spectator.
The recursion uses only proper sublists so each
previous substitution is unchanged.

## 3. Numerical terms

Minimal (b) and [Translations (2)–(5)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
put the numerical subtractions on the microscopic
mesh with constant coefficients. The latter
averages the scalar exponent. The signed difference
is $s^1-s^2(\Phi_N)$ including every collapsed
field substituted into a scalar. The same order
calculation in §2 applies with output weight zero.
Old singleton means are constant by translations.
Testing the even singleton on the constant profile
at fixed period separates its value term. The old
scalar bounds per root and Old products Theorem 2
bound the mean polynomially. The derivative term
uses the vanishing bilinear mean of Matching §1.
For a new singleton [Contacts §3](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**
isolates each jet with a bump of radius $a/3$.
For larger sets the Taylor monomials cost at
most four derivatives, a polynomial in the cover
paid by the spare exponent, and at most
$C_d a_s^{-4}$ roots at each level. The level
count is at most $C(1+|\log a|)$. Tangential
derivatives must stay in (1) at finite mesh.
Only afterwards does their vanishing zero
Fourier mode allow arbitrary inverse powers
on fixed smooth tests.

The signed scalar exponential factors out before
division. There is no factorization assumption
at a collision. This establishes the finite
change under the stated hypotheses. It gives
no cutoff limit of individual substitution
coefficients or comparison at a retained start.

I reran [Old step checks](check_overlap_composite_step_dec25.py)
**dbe45d0dd4689ae87671a1e8bace75bbcf35d9af**,
[Old products checks](check_overlap_composite_products_dec25.py)
**102cb542c0f9fdb94f8743463c0c242be1b01e4f**,
[Low checks](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38**
and [Older fields checks](check_overlap_schedule_older_fields_dec26.py)
**68f7226524d61a2c2e3ec2e79441e18e8c3f41a7**.
All passed, including numerical controls, 13 tests
and 2,188 comparisons. Independent exact controls
covered 64 noncommuting triangular solves and,
through six labels, 161,994 sign cases, 264,582
block compositions, 9,374 field and 285,331
scalar order checks.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
