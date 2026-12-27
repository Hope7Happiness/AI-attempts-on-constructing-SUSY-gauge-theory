# Scientific review of the finite Ward identity for the logarithm

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E13.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed Stencils.

**ACCEPT [Finite Ward identity §§1–3, (1)–(4)](overlap_dimension_four_equations_dec27.md)**
at **e274999cd9f2af8bd57680f3514074f4d4e91ee5**.
All eleven direct pins and four additional inputs
match disk and **30dd1d648c7bda88b2bd9e99523acae2f149c61b**.
All except Planes also match main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955
for transfer of the whole ordered insertion and
its support. Assume the stated November and adjoint
estimates. Keep the massless SU(2) adjoint Majorana
overlap, four antiperiodic spin axes, periodic links,
trivial imposed center, zero angle, all saturated
terms and one original vacuum denominator.

## 1. The moving singleton

[Planes §2](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**
gives bounded projections with common kernel
$\mathcal U_4$. On the forty-dimensional limiting
null space their restrictions tend to the identity
in the iterated limits. Finite dimensionality thus
bounds the inverses on the images for all sufficiently
large selected periods and then sufficiently large
cutoffs at each period.

For a column of weight $w$ at its individual
reference $r_w$, [Short §1](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**
gives the change to common reference $r$ by
$(a_{r_w}/a_r)^4\mathcal L_{r,r_w}$. This is exact
at the actual regulators. Apply the test derivative
before restriction, keeping the change of derivative
units. In common coordinates write the resulting
finite vector as $V$. The singleton in
[Products (3)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
has bare coefficient $a_r^4\mathcal L_{N,r}V$
in matching derivative units on both sides.
[Projection (5)–(9)](overlap_full_action_projection_dec26.md)
**477ac56aa43fbedf84ab6a8dc4b367103c7b766b**
therefore gives
$$
 z_N=a_r^4\mathcal L_{N,r}V,\qquad
 Q_N=0,\qquad z_s=Q_s=0\quad(r\le s<N).
$$
After undoing the lift the coefficient is $V$.
By [Equations (12)–(14b)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
this belongs to the actual finite null space.
Thus the complement is exactly zero. The physical
reference change introduces no constant field term.
The scalar remains, with the sign of (14b).
Its continuum coefficient is fixed by the identity
test. Replacing the projected basis by its limit in
this calculation would lose the exact cancellation.

## 2. Uniform estimate at each fixed degree

Use the uncentered recursion of
[Contacts §§2–4](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**.
At each incident set $A$ the number is
$s_{A,N}-s^{\rm single}_{A,N}-H_A$.
[Averaging (2)–(3), §4](overlap_full_action_averaging_dec26.md)
**e10906b305aa1300233302096970da6d07cef745**
gives the minus on $H_A$ and controls the mesh
replacement beside the completed unused labels.
Only numerical tangential derivatives integrate
to zero. Field derivatives act on the entire
diagonal test. The missing completion terms in
Equations (18a) involve a nonempty unused subset.
[Rows (3)–(7)](overlap_full_action_rows_dec26.md)
**7806c08a6dffa6b42b490cb3f493af8e09f7590b**
uses the exact equation on the exponential,
including the two ordered first-derivative
factors and the link variation. Derivatives of a
separated spectator are exponentially suppressed.
Projection (10) bounds the raw row coefficients
before applying this step.

At fixed period $d$ write $M=a_0/a_N$.
For the new contact vector $v_{A,d,N}$ and
testing column $Y_{A,d,N}$ of Contacts (6),
the detection estimate there gives
$$
 (1-C C_{A,d} M^{-1/20})|v_{A,d,N}|
 \le C|Y_{A,d,N}|+C C_{A,d} M^{-1/20}.
$$
The testing column converges since the projected
basis and all completed proper-subset coefficients
converge. Absorb at $C C_{A,d} M^{-1/20}\le1/2$.
This bounds the factor in Averaging (2) on the
whole word at this step. All further pending
terms strictly enlarge $A$. No discarded error
enters a bare product. After finitely many steps
the remainder is bounded in a finite joint test
seminorm at each fixed $d$. Sum the estimates on
the forty basis vectors using the bounded inverse
of §1 to obtain the stated factor $|v|$.

## 3. Source orders and logarithm

With $x=x_0$ and $u_i=x_i-x$, the normal
derivatives act only on the incident sources.
The tangential derivative acts also on $f$.
For profile indices $\beta,\gamma$ of Projection
the output weight $w$ satisfies
$$
 w+|\gamma|+|\beta|\le
 4+\sum_{\substack{i\in I\\\mathrm{incident\ positions}}}
                    (\Delta_i-4).
$$
[Orders (1)–(2)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
preserves this count under coordinate change.
[Null operators (2)–(6), (22)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
uses one marked derivative with the direction
held fixed. In degree $l$ the constant direction
therefore uses $Z_N^2$ through degree $l+1$.
Permutation averaging restricts uniformly to
each sublist, retaining the graded shuffle sign.

By [Limits §§1, 4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
and [Translations (5), §3](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
the normalized inverse series at degree $l$
is bounded on a finite product seminorm.
Each ordered partition multiplying the remainder
uses one remainder and each profile exactly once.
Thus $M^{-1/20}$ survives passage to the logarithm.
For $f$ of degree at least $k>0$, the positive
ordinary source degrees sum to at most $l-k$.
At $l<k$ the error coefficient vanishes.
Otherwise split the prescribed loss among the
finitely many factors to get (4). This is a
fixed-period error estimate. No convergence rate
for the moving coefficients or uniform onset
in the period is implied.

I reran [Equations checks](check_overlap_schedule_field_equations_dec26.py)
**181a9a0ac0cf4287cc869d7ac43f43e6f510dd14**,
[Null operator checks](check_overlap_schedule_null_operators_dec26.py)
**50c2814e1ace45d3d71e2d704d7c68df0b4bce1b**
and [Action checks](check_overlap_full_action_dec26.py)
**f5cb0ce1b19e16584200b835afeeafb0175ecb51**.
All 2,670 and 2,877 comparisons and 16 tests
passed. Independent exact controls covered 960
projected columns in moving-plane models, 4,096
graded logarithm coefficients, 6,727 weight cases
and 32,752 positive-degree compositions.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
