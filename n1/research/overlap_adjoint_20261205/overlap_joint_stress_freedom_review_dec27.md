# Scientific review of the stress tensor on the common quotient

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct
same-family internal AI reviewer. I also reviewed earlier
joint covariance and diagonal density results.

**ACCEPT [Freedom §§1–4, (1)–(4)](overlap_joint_stress_freedom_dec27.md)**
at **556ddf606ea744dcd424d074ad8f2401c87b7893**.
I checked all ten direct pins on disk and at
**ea9bfb9c119b60d6fb606445457fe1b6b15c740e**.
All except Real also match input main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
including the ordered joint insertions of Proposition
118.6 and Lemma 118.7, pp. 954–955. I retain the
November and adjoint analytic hypotheses of Freedom.
[Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
fixes the coupling outside the indicated exceptional
sets and gives $e=0$. Keep the massless adjoint
Majorana overlap, periodic fundamental $SU(2)$ links,
four antiperiodic spin axes, zero angle, trivial imposed
center, all saturations and one original vacuum.
The cutoff limit at each fixed period precedes the
selected period limit.

## 1. The quotient and two-forms

[Older fields (1), Lemma 1, Theorem 2 and Corollary 3](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
gives $6+24+85-40=75$ with the separate profile
derivatives present before division. The map $r$
is an isomorphism on the separated quotients and
commutes there with profile derivatives on the
bilinears. The old charge projections need no transfer.

By [Equations Lemma 1 and Theorem 1](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
and [Symmetry §§1, 2, 8, (2) and (17)](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**,
$I_q^{-1}\mathcal N$ converges to $\mathcal N^0$
and $I_q$ intertwines the proper signed group.
Projection to the fixed invariant complement along
these moving kernels thus stays bounded and equivariant.

I enumerated all $24\cdot8=192$ elements with
determinant one. The six rows of Freedom (3) have
multiplicities $2,24,64,12,48,42$ in order.
The traces give zero for the sum of $w$ and $384$
for its pairing before division with the even
weight-four character. As a second check I counted
signed orbits of basis pairs. A negative stabilizer
forces that orbit coefficient to vanish. With $V$
the four-vector representation, $\Lambda^2V$ the
two-forms and $\operatorname{Sym}^2_0 V$ the traceless
symmetric tensors, the dimensions of equivariant maps
from each row to each column are
$$
\begin{array}{c|rrrr}
 &1&\operatorname{Sym}^2(\Lambda^2V)&
 \operatorname{Sym}^2_0 V&\Lambda^2V\\ \hline
 \Lambda^2V&0&0&0&2\\
 \operatorname{Sym}^2V&1&4&2&0
\end{array}
$$
Here the trace was removed by subtracting the scalar
column. Inversion excludes the odd summands of
[Algebra (1), (5), (9), (19), Theorem 2](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**.
The two antisymmetric parts on the two dualities of
$dR$ have determinant
$(-1/2)(-1)-(-1/2)(1)=1$.
On the derivative of a plateau the two Hessians in
$\mathcal C^1$ cancel and the Hessian in $\mathcal C^3$
pairs with an antisymmetric tensor. The derivative
support avoids the entire enclosed insertion.

## 2. Free divergence in characteristic zero

I reran the [Symmetry checker](check_overlap_schedule_symmetry_dec26.py)
**2d2e46cacb66738f05bee529bd5ceaa7a40e8e2e**.
All 25,515 comparisons passed. Independently, the last row
above allows two scalar traces at weight three and
$4+2\cdot2=8$ weight-four candidates. The two
scalar traces have independent nonzero divergences
on the two separate pairs of equal-chirality letters.
Different weights separate by scaling.

For the Maxwell part test one color, using the frame
covectors $e_i$ in these Euclidean coordinates. Put $p=(\mathrm i,0,0,1)$, and take
one curvature $A=p\wedge e_2$ on $\exp(p\cdot x)$
and one constant curvature $B$. Since $p^2=p_2=0$
these solve both free equations. Write
$H=AB^T+BA^T$ for the polarized symmetric product
in this calculation and $D$ for diagonal projection,
which commutes with signed permutations.
Use the three columns $DH$, the coefficient of the
oriented volume in $A\wedge B$ times the identity,
and $\tfrac12(\operatorname{tr}H)\delta$. On taking divergences
at zero, the rows $(B,\nu)=(e_1\wedge e_2,1)$,
$(e_1\wedge e_2,4)$, $(e_1\wedge e_3,1)$ give
$$
 \det\begin{pmatrix}
 -2&0&-2\\0&0&2\mathrm i\\0&\mathrm i&0
 \end{pmatrix}=-4 .
$$
Thus at most one dimension remains. The free Maxwell
stress with polarization $H-\tfrac14(\operatorname{tr}H)\delta$
is conserved and nonzero.

For the gluino take opposite Weyl solutions with
momenta $p$ and $q=(0,\mathrm i,0,1)$. Their vector
bilinear $v$ is a nonzero rank-one bispinor. Thus
$v^2=0$ and the Weyl equations give $p\cdot v=q\cdot v=0$.
Its components have ratio $(1,1,\pm\mathrm i,-\mathrm i)$.
Write $d=p+q$. To test rank use the symmetric
products $dv^T+vd^T$ and $(p-q)v^T+v(p-q)^T$.
The first differentiates the product and the second
takes the difference of derivatives on its factors.
Both are traceless. Take the diagonal of the second,
the diagonal of the first, and the whole first.
The first three divergence rows give
$$
 \det\begin{pmatrix}
 -2&-2&2\\2&-2&2\\0&0&\pm2\mathrm i
 \end{pmatrix}=\pm16\mathrm i .
$$
The whole second is the nonzero conserved gluino
stress direction since $d\cdot(p-q)=d\cdot v=0$. Also
$d^2=2$ and $d\cdot v=0$, so contraction with
$d$ sends $d\wedge v$ to $2v$ and its dual to
zero. This checks both dualities independently.
Equations Lemma 1 permits these tests on free jets.

## 3. Flux and operators

For a nonzero symmetric difference take one norm
for the entire array in the complement of §1.
After division a unit subsequential limit remains
outside $\mathcal N^0$. Multiplying each zero identity
by $a_q$ removes the factor in the derivative of
the scaled test. The plateau encloses one full
support and its gradient avoids every label.
[Short (3)–(4), (8)–(9) and Theorem 1](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**
applies on a finite basis including profile
derivatives. Its one-label case gives centering.
No uniform bound on the unnormalized difference
is required.

The free tensors of Symmetry §8 act separately on
curvature and gluino letters. For the curvature
square and chiral bilinear the reflected two-point
functions from [Physical charges (1)–(2)](overlap_physical_charges_dec25.md)
**3748d6370edb846beba2f360eb611057151418b2**
have positive coefficients by the symmetric square
and exterior square of the one-letter forms.
At distance $s>0$ their radial derivatives divided by
the corresponding two-point values are $-8/s,-6/s$.
Disjoint smooth tests detect both. The two vanishing
fluxes therefore give $x=y=0$, contradicting the unit
limit. This uses the full separated flux hypothesis of
Freedom, extending the neutral case of
[Stress Lemma 1 and (2)](overlap_stress_generators_dec26.md)
**fab02bb6850cad013f7e8b148a10a9d72a59de5b**.

[Contacts (1)–(2)](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**
retains the incident diagonals of each centered
null difference. This matters even for an independent
column named as a total derivative. The central
insertion in [Operators Theorems 1–2, (2)–(5)](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
is separated from both words. Uniqueness of its
heat form gives the zero real-time operator for
the null difference. [Real (1)–(5) and §4](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**
bounds each integrated improvement by
$C_{A,k}N^{-1/2}$ on each local word vector in
each indicated energy graph norm. Thus fixed
linear combinations give the same generators.
A nonzero scalar matrix shift produces the
unbounded vacuum factor $8^{N+1}(8^N-1)/(7N)$
times the nonzero cutoff integral and shift.

This acceptance is for the stated covariant
centered quotient through dimension four, with
the indicated real smearings. It makes no grade
or formal verification claim.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
