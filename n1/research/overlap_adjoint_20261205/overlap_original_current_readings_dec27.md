# Six original equation readings determine the whole mixed pair correction

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E10.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **4311f4367b09293293b854f0698fc0b9920e5b4a**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
ordered substitution with shared draws. Assume the
November estimates of §§7–16 and 118–120 used in the
cited adjoint inputs. Use the selected massless SU(2)
adjoint Majorana overlap, periodic fundamental links,
spin antiperiodic on all four axes, zero angle, trivial
imposed center, all saturations and one original vacuum
denominator. Take the cutoff limit at fixed period before
the selected period limit in the same physical units.

* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Joint (1)–(8)](overlap_coincident_marks_joint_dec26.md)
  **a3348140cdf037f67baf19cd973978ded77665be**.
* [Local (1)–(7)](overlap_coincident_marks_local_dec26.md)
  **63265d27875b070485be750f12df15deb2480396**.
* [Block (1)–(4)](overlap_microscopic_marks_block_dec26.md)
  **c59bd402aae03b0d063e9504350be1bb5e587fdd**.
* [Inverse (1)–(6)](overlap_coincident_marks_inverse_dec26.md)
  **c80f15c18716c5aa5ebd862ab497ebd919be5bea**.
* [Measured bilinear (1)–(12)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Low contacts (1)–(4)](overlap_current_comparison_contacts_dec26.md)
  **4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
* [Pair (1)–(5), (14)](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Applications (1)–(7)](overlap_dimension_four_applications_dec27.md)
  **b489b2071233e84bd24a85cc9af2ab35f85c9fd4**.
* [Marked (1)–(10)](overlap_marked_identity_dec26.md)
  **42e7bd87deb31f5a72dc61563e70c0e81b69614a**.
* [Amplitudes (1)–(3)](overlap_coincident_marks_amplitudes_dec26.md)
  **b5259b2528e7d2dc58d7c881d8e7f6a835636a36**.

## 1. The six tests before any limit

Use the microscopic current sources $\tau_1,\tau_2$
in that order in Joint §1. Use the fixed period $d$,
microscopic spacing $a=a_N$, inverse coupling $y=x_N$,
ordinary sources $\eta$, equation sources $\xi$,
measured links $W$, retained history $A$ from a fixed
level $s$, and full auxiliary output there. Include
the raw as well as the centered choices, the shared
noise and the combined equation subtraction. Allow
any fixed finite list of nested positive ternary
widths of Joint. The two currents need no separation
from one another or from a measured row. A sublist
is always evaluated in the same prescription.

First take the comparison of Joint in the given
low product. For each ordered pair of components
use the clover columns $U_{i,\alpha}$ and coefficients
$B_{\alpha\beta}$ of Local. Here $i=1,2$ labels the
current, and $\alpha,\beta$ label the four microscopic
spin components. Choose a single fixed cell $Q$
at one of the admissible widths, and smooth profiles
$f_1,f_2$ supported in its interior in one lift with
$\int_Q f_1 f_2\ne0$. For a common multilinear calibration choose
$f_1=f_2$ equal to the same real nonzero bump for
every component. Reversing two current components
then reverses (1) exactly by graded symmetry.
Distinct test profiles are allowed for a single
reading with comparison (2). There are no ordinary or auxiliary
sources, no gauge tilt and no gauge test. In the spin
frame of Local take $C^{-1}\xi_Q$ to have two
independent odd entries in the same adjoint color
and spins $\alpha<\beta$, in increasing order. Here
$C$ is the original charge matrix. Define
$\kappa^{\rm test}_{\alpha\beta}$ to be the coefficient
of those entries after $\tau_1\tau_2$ in the original
vacuum-divided integral, divided by $\int_Q f_1 f_2$.

There is an exact formula. Write $Q_{Q,z}$ for the
adjoint transport from a microscopic site $z$ to
the cell corner and use the interacting unmarked
gauge mean $\langle\cdot\rangle_0$ of Local.
At large enough cutoff,
$$
\begin{aligned}
 \left(\int_Q f_1 f_2\right)\kappa^{\rm test}_{\alpha\beta}
 &= a^4 B_{\alpha\beta}
    \sum_{\substack{z\in Q\\\mathrm{sites}}} f_1(az)f_2(az)\\
 &\quad-\frac{a^4}{3}
   \sum_{\substack{z,z'\in Q\\\mathrm{ordered\ sites}}}
       f_1(az) f_2(az')\\
 &\qquad\cdot
  \left\langle
     U_{1,\alpha}(z)^T Q_{Q,z}^T Q_{Q,z'}U_{2,\beta}(z')
    -U_{1,\beta}(z)^T Q_{Q,z}^T Q_{Q,z'}U_{2,\alpha}(z')
  \right\rangle_0 .
\end{aligned}                                                       \tag{1}
$$
In particular there is no suffix truncation in (1).

Indeed at zero ordinary and auxiliary sources,
Joint (3) depends on $\xi$ only through the
shift $e=C^{-1}F^T\xi$, with $F$ the equation
rows before the overlap. At a site of $Q$ the
shift is $a^{3/2} Q_{Q,z}^T C^{-1}\xi_Q$.
The two field slots must both be hit. The
scalar $w_{12}$ has none. Joint (2) therefore
leaves $O_{12}^{[2]}(e)-(u_1^Te)(u_2^Te)$,
where $u_i$ are the two microscopic rows. The
sign comes from moving $\tau_2$ past the first
odd factor. The two transports on a site of the
bilinear cancel. For the clover product the two
colors at the corner transform together under
the original change of frame there. Their vacuum
tensor is invariant in the real adjoint frame,
hence the color metric times one third of the
trace. A fixed common color reads exactly this
trace divided by three. The fundamental links
are integrated only once. The shift calculation
holds before any restriction to an invertible
locus. In particular it is the **empty** polynomial
coefficient on the other slots that occurs in
(1).

Let $\kappa_{\alpha\beta}$ be Local (3).
Joint (1) and Local (5) now give
$$
 \max_{\alpha<\beta}
     |\kappa^{\rm test}_{\alpha\beta}-\kappa_{\alpha\beta}|
       \le C\exp(-c y^{1/5}\log y),\qquad
 \max_{\alpha<\beta}|\kappa^{\rm test}_{\alpha\beta}|
       \le C_\delta\exp(C_\delta y^\delta)
                      \quad(\delta>0).                              \tag{2}
$$
In fact the comparison without the exceptional
term has zero coefficient in this test, because
$\widehat Z(W;\xi,0)=1$ in Joint §1. The
unmarked auxiliary marginal has empty mass one.
This proves (2) for any fixed testing cell and
profiles as above. Two such tests therefore
determine the same numbers up to the first error
in (2). No comparison between bare theories at
different periods is used.

## 2. Transfer to all the measured lists

Use $\mathcal L_N^{\rm test}$ for Local (4) with
the six readings (1) in place of its six numbers,
now on **arbitrary** current profiles $f_1,f_2$.
More explicitly, with $o$ ranging over the cells
at the least requested width $u_0$, use
$\psi_o=C^{-1}\xi_o$ of Local (4), including
all larger sources pulled to that corner by the
transposed measured connectors. In the real
orthonormal adjoint frame of Local,
$$
 \mathcal L_N^{\rm test}(W;\xi)=
 \sum_{\substack{o\\ u_0\ \mathrm{cells}}}
 \int_o f_1 f_2\
 \sum_{\substack{\alpha<\beta\\\mathrm{spin\ pairs}}}
      \kappa^{\rm test}_{\alpha\beta}
 \sum_{\substack{j=1,2,3\\\mathrm{adjoint\ color\ metric}}}
       \psi_{o,\alpha j}\psi_{o,\beta j}.                           \tag{3}
$$
Here and in (1) the indices on test readings are
labels in the alternating basis of Local. With
no equation list (3) is zero. If the mesh is
further subdivided, an old source acquires
the same additional orthogonal transport on both
slots in each new cell. Their product paired in
color is unchanged, the two common spin signs
cancel and the integrals add. Thus (3) restricts
**exactly** on forgetting a finer mesh. The
operation is local in the two physical positions
and uses precisely the connectors in the measured
equation coordinates. It has no derivative of
either profile. No graph average of a connector
has been taken.

Let $\nu$ denote the full source-ordered coefficient
of the two marks on $(W,A)$, and let $\nu^0$ be
the actual joint measure with those two marks
absent and **all the other sources present**.
Write $\nu^{12}_{s,N}$ for the centered marginal
of Joint, and $H$ for probability Haar on the
original fine bonds. Then
$$
 \boxed{\displaystyle
 \big\|\nu-\mathcal L_N^{\rm test}\nu^0
       -\widehat Z(W;\xi,\eta)(W_*H)\otimes\nu_{s,N}^{12}
       \big\|_{\rm TV}
    \le C\exp(-c y^{1/5}\log y).}                                  \tag{4}
$$
The norm is total variation in the full output
coefficient norm at fixed $s,d$. All estimates
are coefficientwise. The joint estimate
of Joint (1), Local (5) and (2) first gives (4)
with $\widehat Z(W;\xi,\eta)(W_*H)\otimes
\nu^\varnothing_{s,N}$ multiplying (3). Its
replacement by $\nu^0$ costs at most
$$
           C_\delta a^{1/4}\exp(C_\delta y^\delta)
$$
by Block (1) with an empty current list. This
is below the stated error for $0<\delta<1/5$.
Here $\log(1/a)$ grows linearly in $y$. Bounded
Borel multipliers and each fixed number of
derivatives of a bounded real gauge tilt on a
compact parameter box cost fixed factors.

In source language (4) is the result of multiplying
the microscopic integrand by
$$
             \exp(-\tau_1\tau_2\mathcal L_N^{\rm test}) .
                                                                    \tag{5}
$$
This is a mixed source counterterm, fully determined
by matching to the retained prescription on the six
tests. It changes no physical-only product, one-current
coefficient, unmarked equation subtraction or term
with fewer than two equation sources. In particular
it leaves the physical stress coefficient $a$ of
Pair unchanged, where $a$ there denotes the bracket
constant. On the chosen tests (5) cancels the mixed
coefficient exactly at finite cutoff, since the
constant term of $\nu^0$ integrates to one.

For a counterterm of the form (3) equality with
the retained limit on all fixed lists is equivalent
to its six coefficients differing from (1) by
$o(1)$ at fixed period. Necessity follows by testing
on $Q$ again, sufficiency by (4) and the uniform
bound on $\nu^0$. For the **finite comparison** (4)
the same equivalence holds at the precision of its
right side, allowing a smaller positive $c$. This
gives no rate for the subsequent retained limit. In particular (4) proves a comparison after
mixed renormalization. It does not prove that the
six **unsubtracted** numbers tend to zero.

## 3. Fixed classical gluinos

Use the noisy coordinates at distinct positive
widths of Inverse §1. Keep the other sources as
spectators. Let $P_N$ be Inverse (3) and
$R_N^{\rm test}$ its second integral formed with
(3) above. At nonzero gauge tilt (5) acts **inside**
the integral. Its contribution to the two-mark
coefficient is the negative of the integral of
$\mathcal L_N^{\rm test}$ against the tilted $\nu^0$.
By the proof of (4) it is
$-R_N^{\rm test}+O(\exp(-c y^{1/5}\log y))$,
since the extra replacement of the first noise
coefficient costs at most
$C_\delta a\exp(C_\delta y^\delta)$ by Inverse §2.

Let $Z_N$ be the original integral before (5),
with denominator $\mathcal Z$ kept outside.
Write $\mathcal K$ for the restored Legendre
functional of Inverse (5), $\varphi$ for the
classical gluino and $\eta_P$ for the zero-mark
inverse at this $\varphi$. At fixed $\varphi$,
$$
 \mathcal K_{Z_N/\mathcal Z}-\mathcal K_{P_N}
 =\tau_1\tau_2
     \left[\frac{R_N^{\rm test}}{P_N|_{\tau=0}}\right]_{\eta=\eta_P}
      +O(\exp(-c' y^{1/5}\log y)).                                  \tag{6}
$$
For the integral with (5) only the error remains
on the right. Indeed the unmarked inverse norm
is still at most $4+2\sqrt3$ by Inverse (1).
The change of inverse variables in the logarithm
cancels against that in $-\eta^T\varphi$ by
stationarity. The term of degree two in the marks
then uses the inverse at zero marks exactly.
All the finite coefficient operations preserve
the error by (2) with $\delta<1/5$, as in Inverse
§3. For $\Gamma$ subtract also the change in the
logarithm at **zero source**. Restoring that term
is necessary for the six tests. Thus gauge
derivatives and the inverse-Hessian contribution
of Marked survive the same comparison.

All formulas are multilinear in the two choices
of current rows, including their prescribed pair
coefficient. Consequently (1)–(6) apply componentwise
to Matrix (2) with the same projections and physical
factors on all slots. The fixed-dimensional
reference vectors in that formula are bounded.
Even when they converge one must project the
counterterm at the **actual** finite vectors
before taking a limit. Convergence of those vectors
alone gives no rate against (2).

## 4. What survives changing a physical pair

Consider a change by a bilinear $v$ as in Low
contacts (2)–(3), in the reference coordinates of
the common schedule. Thus in **field order** the
product changes by $+\mathsf O_N(v;f_1f_2)$, up
to any numerical addition. In source order it
changes by the negative of that field. Let $B_N(v)$
be the alternating matrix of Measured bilinear (1).
Use $[\cdot]_{\alpha\beta}$ for the coefficient of
the ordered spin pair in its quadratic form with
the factor $1/2$. The exact difference of the
six test readings, changed minus original, is
$$
 \boxed{\displaystyle
    -[B_N(v)]_{\alpha\beta}
       \frac{a^4\sum_{\substack{z\in Q\\\mathrm{sites}}}
                               f_1(az)f_2(az)}
            {\int_Q f_1 f_2}.}                                    \tag{7}
$$
Indeed the $U$ terms of (1) are unchanged. A
number multiplies an unmarked pure equation
coefficient which is exactly zero. For Local (3)
the difference is $-[B_N(v)]_{\alpha\beta}$ without
the quadrature ratio. The latter differs from one
by $O(a)$ on these tests.

On the common selection of Measured bilinear
Proposition 3, for each sufficiently large selected
$d$ and any fixed $v$, the limiting change is zero
on the two mass directions. On the four axial
directions $\mathsf A_\mu$ it is
$$
              -\mathsf z_d[C\gamma_\mu\gamma_5]_{\alpha\beta}
             \quad(\mu=1,\ldots,4),\qquad
                   \mathsf z_d\longrightarrow\mathsf z\ne0 .       \tag{8}
$$
Here $\mathsf z_d\ne0$ and the four spin matrices
are linearly independent by the six-element basis
of Measured bilinear §1. Fix one independent pair of
distinct component labels and first allow arbitrary
$v$ there. The changes in (7) have
rank six at every sufficiently fine cutoff by
Matching (1). The limiting map of changes has rank
four and kernel exactly the mass span. In particular
two prescriptions differing by a nonzero axial
component cannot both have uncorrected agreement
with their respective retained measurements.
For a graded product the value on reversing the
labels is $-v$ and the value on repeated identical
labels is zero, by Low contacts (2). Any charge or
other symmetry constraint further restricts the
map to the corresponding allowed subspace.

There is an exact check of the sign in the other
coordinates. Pull the two slots back from
$\psi_o$ to $\xi_o$. The matrix in (7) acquires
the two factors $(C^{-1})^T,C^{-1}$. For the
axial input the limiting change in these slots
is therefore **positive**
$\mathsf z_d\gamma_\mu\gamma_5 C^{-1}$, by
Measured bilinear (3). This is the negative of
the measured contact of the single axial field
in its field order. In (5) the negative of (7)
cancels it, so matching commutes in the limit
with changing the pair and then matching the
inserted bilinear by Measured bilinear (4).
Both terms then have the same retained limit.
For the mass directions the uncorrected change
already tends to zero. Scalar changes need no
mixed term. The physical improvement shifts
$c\mapsto c+v$, $c'\mapsto c'-v$ of Pair, with
their original indices, thus leave $c+c'$ and
the bracket normalization unchanged throughout.

The width and list restrictions are those of
Joint. Equation (5) makes no assertion about
which contact a further microscopic Ward identity
requires. The distinction between (4) and raw
agreement is measurable by (1) and (8).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
