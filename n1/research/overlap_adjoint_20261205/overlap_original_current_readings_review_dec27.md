# Independent technical review of the six original readings

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E10.2 and E16.2.
Li Botao, operator. The author is OpenAI Codex GPT-6 /root.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. This is a technical review without grade action.

**ACCEPT** [Readings](overlap_original_current_readings_dec27.md)
**5664d2ed2b2f56c73257681c776f70dff3fe18a6**, commit
**b9d5f8e5023857f3ca40a70a3a94cdaf015ddfc0**.
I compared the eleven cited objects against input
**4311f4367b09293293b854f0698fc0b9920e5b4a** and this commit.
They agree. On the earlier blob
**cc5122a4fd1020f369df274a030e7605c938c5ab** I requested a
common test for finite reversal, a distinction between finite
comparison and the rate of the limit, and the domain of the rank
statement. The revision resolves all three.

Use exactly the November hypotheses and selection of Readings,
including the massless adjoint Majorana overlap with four
antiperiodic directions, periodic fundamental links, trivial
imposed center, zero angle, the unmarked vacuum denominator and all
saturations. I checked the shared substitution in Proposition 118.6,
(118.17) and Lemma 118.7, pp. 954–955 of PDF
**693327be07b624cd7c98344da10f6c6bab533fbb**.
Take the cutoff limit at fixed period, then the selected period limit.

## 1. Exact coefficient

[Joint (1)–(4)](overlap_coincident_marks_joint_dec26.md)
**a3348140cdf037f67baf19cd973978ded77665be**
and [Marked (1)–(7)](overlap_marked_identity_dec26.md)
**42e7bd87deb31f5a72dc61563e70c0e81b69614a**
use left sources. At zero ordinary and auxiliary sources the
corrected equation exponent has no pure equation term.
In Joint (3) both equation occurrences must therefore hit
the physical slots. For the two current marks in order,
the site shift $e$ of Joint (2) gives
$$
 (\tau_1 u_1^T e)(\tau_2 u_2^T e)
       =-\tau_1\tau_2(u_1^T e)(u_2^T e).
$$
The bilinear contributes $+O_{12}^{[2]}(e)$. Neither the scalar
nor a removed fine centering contraction can supply an equation.
The residual factor is the empty coefficient even on singular
backgrounds. No inverse of the microscopic overlap enters.

In [Local (1)–(5)](overlap_coincident_marks_local_dec26.md)
**63265d27875b070485be750f12df15deb2480396**
the site weight is $a^{1/2}a^{3/2}=a^2$ per shifted current,
and $a(a^{3/2})^2=a^4$ on the bilinear. In the latter the
equal transports cancel. In the former the two transported
columns transform together at the cell corner. Without a gauge
test the invariant two-color tensor is the real adjoint metric
times its trace divided by three. Reading a common color in
$C^{-1}\xi_Q$ gives that factor exactly. Ordering the two odd
entries subtracts the reversed spins at **unchanged ordered
sites**. This proves Readings (1) with all paths. No modulus,
complex conjugation, truncation or independent link draw is
permitted in this identity. A common real bump for both slots
makes reversal of the current components exact, and fixes one
bilinear test map for every component.

## 2. Transfer and its converse

In the six tests $\widehat Z(W;\xi,0)=1$. The retained term
has zero quadratic coefficient and the unmarked auxiliary
marginal has unit empty mass. Thus Joint (1) and Local (5),
divided by the fixed nonzero overlap integral, give Readings
(2) with exactly the signs above. [Amplitudes (3)](overlap_coincident_marks_amplitudes_dec26.md)
**b5259b2528e7d2dc58d7c881d8e7f6a835636a36**
and Local (2)–(3) give the growth bound for every positive
loss exponent. Repeating the argument on a new test gives
the same comparison with Local (3), without changing that
coefficient for the new spectators.

Use any fixed finite list of the nested positive ternary widths
$u=3^j/32\le d/32$ at fixed period $d$ and fixed observing
level. A refinement applies the same orthogonal transport and
spin sign to both entries of each old quadratic form in every
new cell. The integrals add. This gives exact restriction of
Readings (3), including crossed widths. The full coefficient
measure retains the shared noises, both auxiliary choices and
the combined equation subtraction.
[Block (1)–(3)](overlap_microscopic_marks_block_dec26.md)
**c59bd402aae03b0d063e9504350be1bb5e587fdd**
with empty current list permits replacing the elementary
product and unmarked centered marginal by the actual unmarked
measure **with spectators**. For $y=x_N$ the additional cost is
bounded by $C_\delta a^{1/4}\exp(C_\delta y^\delta)$.
Since $\log(a_0/a)=3\pi^2(y-x)/11$ with reference spacing
$a_0$ and coupling $x$, this fits the error in (4) for
$0<\delta<1/5$. Bounded measured multipliers and any fixed
gauge derivative on compact real tilt boxes preserve this.

The exponential in (5) terminates after the linear term in
$\tau_1\tau_2$. Its action is inside the integral and requires
the full unmarked measure in (4). On each calibration test
it cancels the finite coefficient exactly. For competitors
of form (3), necessity follows by reading those same six
coefficients. Sufficiency follows by the unmarked variation
bound. Exponential accuracy refers to (4) at finite cutoff.
Agreement in the limit requires only vanishing coefficient
differences. Neither assertion fixes the limit of the original
readings without (5).

## 3. Fixed classical field

[Inverse (1)–(6)](overlap_coincident_marks_inverse_dec26.md)
**c80f15c18716c5aa5ebd862ab497ebd919be5bea**
inverts the noisy coordinates once per distinct width.
The triangular noise subtraction has off-diagonal norm at
most $1/\sqrt3$ and fresh covariance at least $1/3$ in the
comparison. Thus the inverse bound is
$3(1+1/\sqrt3)^2=4+2\sqrt3$ also with the original first
block by Inverse (2). No noiseless or repeated coordinate is
inverted. The scalar lower bound uses a positive real tilt.
Only the first noise entry needs the $O(a)$ replacement.

For the comparison polynomial $P_N$ and integrated correction
$R_N^{\rm test}$, the logarithm adds
$\tau_1\tau_2 R_N^{\rm test}/(P_N|_{\tau=0})$.
At fixed $\varphi$ the change of inverse source in
$\log P_N$ cancels the one in $\eta^T\varphi$. Thus the
ratio is evaluated at the old zero-mark inverse with the
**plus** sign in (6). Each fixed degree costs only a finite
power of the growth bound. The counterterm cancels this
ratio to the same accuracy. For $\Gamma$ one also subtracts
at zero source, which need not give zero classical field in
the presence of spectators. The restored $\mathcal K$ retains
the six tests. The finite projections of
[Matrix (2)](overlap_original_current_matrix_dec27.md)
**acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**
apply slot by slot also to the counterterm. Boundedness of
these input vectors suffices for the errors. Substitution
of their limits into a possibly growing reading would need
another estimate.

## 4. Change of product

[Low contacts (1)–(3)](overlap_current_comparison_contacts_dec26.md)
**4672fd94a4703353106bbe6690ebfc8e80f1a6c3**
allows one bilinear without derivatives on a pair.
Adding it in field order subtracts it in source order.
For an alternating matrix the ordered coefficient in the
half form is the matrix entry. This gives precisely the
minus sign and one quadrature ratio in (7). A scalar change
has zero two-equation reading. The ratio tends to one.
[Matching (1)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
is invertible at each eligible cutoff. On the selection of
[Measured bilinear (1)–(4), (9)–(12)](overlap_bilinear_measured_contact_dec27.md)
**de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**
the mass block tends to zero and the axial block tends to
$\mathsf z_d$ times the identity with $\mathsf z_d\ne0$.
On the full space at an independent ordered pair this gives
ranks six and four. Pulling the axial change back to the
original equation coordinates gives
$$
 (C^{-1})^T(-\mathsf z_d C\gamma_\mu\gamma_5)C^{-1}
          =+\mathsf z_d\gamma_\mu\gamma_5 C^{-1}.
$$
This is opposite to the single field contact, as required.

Reversing distinct odd components negates the allowed
change and repeating a component forces it to vanish.
By [Running (1)](overlap_running_witness_dec25.md)
**fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**
and [Axial anomaly (5)–(6)](overlap_schedule_axial_anomaly_dec27.md)
**d517f1289ea54951a6948ee0fa24ee3da62a02f3**
charge modulo four alone restricts opposite charges to the
four neutral axial directions, like charges to the two
mass directions. On these subspaces the finite and limiting
ranks are respectively $(4,4)$ and $(2,0)$ before further
covariance restrictions. In [Pair (1)–(2)](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**
the two improvement shifts cancel in their sum. The mixed
subtraction leaves the physical normalization of
[Applications (1)–(3)](overlap_dimension_four_applications_dec27.md)
**b489b2071233e84bd24a85cc9af2ab35f85c9fd4**
unchanged.

## 5. Independent controls

I ran exact rational and symbolic calculations in memory with
Python 3.13 in isolated mode, warnings as errors. With seed
20261227 I used twelve three-site tests with rational rotations,
all six spin pairs and all three colors. Averaging a common
corner rotation over the 24 proper signed permutations gave
216 matches in 5,184 terms. Reversing the clover sign failed
all 72 spin tests. All 72 reversal and 36 identical-input
checks and 48 refinements with signed connectors passed.
Using the [original charge matrix](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
I checked the two pullback signs and the ranks of the
alternating spin columns.

For a separate stationarity check take independent odd
spectators $s_1,s_2$, classical coordinates $\varphi_1,\varphi_2$
and an even square-zero product of two marks and two equation
sources. Perturb the logarithm
$c\eta_1\eta_2+\eta_1s_1+\eta_2s_2$ by that product times
$r_0+r_2\eta_1\eta_2$. Direct inversion gave the restored
coefficient
$$
 r_0+\frac{r_2}{c^2}(\varphi_1-s_1)(\varphi_2-s_2).
$$
All 648 integer cases $1\le|c|\le4$, $|r_0|,|r_2|\le4$
passed. The opposite sign failed 640 cases, and zero
source differed from zero classical field in 576.
These finite controls give no analytic limit.

The first missing estimate for agreement without mixed
renormalization is still Local (7) for the prescribed original
pair. No further microscopic Ward identity, complete source
hierarchy or full gate follows from the comparison.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
