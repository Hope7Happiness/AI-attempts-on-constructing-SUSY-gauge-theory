# Scientific review of finite calibration on the thirty low fields

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed the
stencils, finite Ward identity, comparison, individual
stress terms, packing, numbers and volume on this branch.

**ACCEPT [Calibration §§1–5, (1)–(10)](overlap_dimension_four_calibration_dec27.md)**
at **005e1429218d42647c56bf88729d238c50d185de**.
After checking **a663e63a593278b15013a3298f920ab113fd6347**
I raised the reflection sign and the distinction between
joint connected tests and a finite list of ordinary moment
readings. The revision specifies the reversal and the
product cutoffs explicitly. All fifteen proof inputs and
four further files below match
**9c1bd0aab75a63ef507b481b0668206b772511a9**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7 on
pp. 954–955 for ordered insertion and support.
Assume the cited November estimates and adjoint
results on the massless SU(2) adjoint Majorana
overlap, periodic links, four antiperiodic spin axes,
trivial imposed center, zero angle, all saturated
terms and one vacuum denominator. Keep the selected
four-space limit with cutoff taken first at fixed period.

## 1. Prescriptions and degree

[Null operators Proposition 1](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
allows the local changes with fixed singletons
used here. For $j$ odd and $b$ bilinear positions
in a multiple block the available weight is
$4-j/2-b$. Odd parity would require at least
$7/2$ and even parity at least three for a field.
This leaves only the derivative-free bilinear on
two odd positions. Thus substitution adds the two
pair maps and inversion negates the map. A scalar
can still receive the resulting bilinear. Its
weight is unchanged since $2(4-7/2)=4-3$.

For the example from [Pair Theorems 2–3](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**
one retains the choices of
[Current contacts Lemma 1](overlap_current_contacts_dec26.md)
**45912f1080e1fef6680f00a638a5fa509117777d**
and [Ward numbers Theorem 1](overlap_ward_numbers_dec26.md)
**104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
The restriction to the low list of the changes
in [Inverse (5)–(6)](overlap_dimension_four_inverse_dec27.md)
**61e94acd67b5cf80edba0475679ed38182c2cc8e**
uses the same fixed singleton coordinates.
The additional term of [Stress (1)–(4)](overlap_dimension_four_stress_dec27.md)
**394760428ddbeb1081768dadd0f44ae3843ed453**
vanishes on this restriction. No stress or
measured start is used to fix the pair map.

## 2. The six equations

[Matching §§1–3](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
gives zero means in the chosen functional and
a positive definite limiting bilinear matrix
$G^2$ at one fixed scale. By
[Separation (1)](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
the cross factors to the reflected probe are
one for sufficiently large $q$. There is no
contact joining this probe to the active pair.
The number on the pair multiplies the zero
mean of the probe. With $fg=g$, the bilinear
term in field order is $+G^2v_q^0$.

Indeed [Low contacts (2)–(4)](overlap_current_comparison_contacts_dec26.md)
**4672fd94a4703353106bbe6690ebfc8e80f1a6c3**
attaches a minus to the ordered pair of odd
sources. Returning two odd inputs to field order
contributes the second minus. The preceding
bilinear is even. Thus (4) with the target
first determines the reference pair up to the
error of (3) times the fixed inverse norm.
Antisymmetrizing the labels preserves this
bound and sets repeated vectors to zero.
In the optional symmetry average,
[Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
reverses the odd pair under conjugation.
Restoring its order gives the stated minus.
For an equivariant target and radial cutoff
each transported reference also has (3) in
the fixed probes. Hence (5) holds after
averaging the maps themselves.

## 3. Numerical calibration

[Tuning (9)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**
and [Numbers (6)](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**
give the reference coefficient bounds of (3).
[Volume (6), (8)–(9)](overlap_dimension_four_volume_dec27.md)
**3c92ee439af322716b14d5bf81bbfe63c4451c87**
bounds the full sublists, also after any fixed
admissible change by diagonal restriction and
the chain rule. Set $w=v_q-v_q^0$. In the
difference $Z_q^0(\Psi(w))-Z_q^0$ every
nonzero partition contains at least one $w$.
After extracting these copies the remaining
test is on a whole bounded sublist. This
retains the exponent $-1/8$ in (6).

The required scalar at this stage is
$n_q^1=n_q^0(\Psi(w))$. The integrated
logarithms are finite since the empty
coefficient is one. The exact subtraction is
$$
 \begin{aligned}
 D_q-n_q^1
 &=\log Z-\log S_q(\Psi(v_q))-n_q^0(\Psi(w))\\
 &=\log Z-\log Z_q^1.
 \end{aligned}
$$
Omitting the substitution inside the numerical
exponent would leave terms with collapsed pairs.
Telescoping the last line costs one difference
of bounded sublists. On the normal coordinates
of [Planes (3)](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**
the divided monomial in (8) selects its own
derivative with coefficient one. With one
position as the center, changing from the
common center in [Orders (1)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
only adds tangential derivatives for the same
relative coordinates. These integrate to zero.
The finite graded average of conjugate projections
fixes every local number in the stated space.
It therefore gives (9), even when $D_q$ itself
is nonlocal. Exponentiation of the small
difference against $Z_q^1$ gives (10).

## 4. Input count and scope

For $j+2b\le8$ with $j$ even and $j+b\ge2$
the counts are
$$
 \begin{array}{c|c|c}
 j& b & \text{relative jet counts in increasing }b\\ \hline
 0&2,3,4&15,9,1\\
 2&0,1,2,3&35,45,13,1\\
 4&0,1,2&91,17,1\\
 6&0,1&21,1\\
 8&0&1
 \end{array}
$$
Each count is $\binom{4(j+b-1)+w_I}{w_I}$
before field indices and permutation identifications.
With one original position as center, multiply its
compact $g_0$ by cutoffs on the other positions
equal to one near its support. Expanding the
polynomial in differences gives a finite sum
of tensor tests. Every term of the logarithm
on these tests uses ordinary moments on disjoint
sublists. Thus the completed target inputs form
a finite list independent of $q$. The separated
single-field correlations still depend on the
chosen radius. Formulas (4), (7) and (8) do
not use any auxiliary coefficient limit point.

For [Sectors (1), (4)–(7)](overlap_dimension_four_sectors_dec27.md)
**70ea52c6917bcfa1e91eb9951500127561852a50**
use (6) and the exponential with (9) as identities
of the inserted words. In a product of $h$
differences each designated group keeps the
reference error or supplies its own small
coefficient. The unexpanded sublists have
the same support margins, also when a scalar
leaves the empty word in a slab. This gives
$M^{-h/8}$ with the stated slab and sector
hypotheses. Across spatial and time gaps use
the ordered telescoping of Sectors §3 for
the Schwartz bound. The measured evaluation
acts once on the full apparatus. The probes
are fixed before decomposition and there is
no recentering by a sector mean.

I reran the [Low comparison checks](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38**,
[Diagonal checks](check_overlap_diagonal_density_dec26.py)
**6bd707868fcaac215ac8fd51e842d97cf4b8a22b**
and [Joint stress checks](check_overlap_joint_stress_dec27.py)
**9dba10684db9691d54f246d9142298a90094bb25**.
All 44 tests passed. Independent exact controls
covered 1,548 signed source compositions, nine
logarithms with nontrivial nested pair terms and
12,741 duality entries for the 251 jets above.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
