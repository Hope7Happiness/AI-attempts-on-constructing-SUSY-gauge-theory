# Reflection of the current and bilinear prescription including collisions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the two-half calculation (1)–(2)](overlap_gram_buffer_dec25.md)
at **66427f3009c5fd5b2ca4ac6025c010a4d63d22bf**.
Keep the 24 odd and six even columns of
[birth §§1–3](overlap_division_birth_dec25.md),
including its comparison with bare insertions in
[matching (9)–(12)](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**.
Choose the time plane $p=(k+1/2)a_0$, common to
the entire hierarchy. Consider compact smooth
profiles supported a fixed positive physical
distance inside the two positive boundaries.
Auxiliary observations in the same half retain
their own support requirements of buffer §1.

## 1. Orientations in the fixed spin coordinates

Let $S=C\gamma_4$ on a spin column and include
the reflected site with its lift. Under reflection a
clover on a plane $\rho\sigma$ has factor
$\epsilon_\rho\epsilon_\sigma$, where
$\epsilon_4=-1$ and the three spatial factors
are $+1$. Indeed the four leaves are permuted
and the traversals reversed exactly when the
plane contains time. The real components on
$T_i=-\mathrm i\sigma_i/2$ are used before
conjugating scalar coefficients. Thus the
physical antilinear action on the odd column
is $\epsilon_\rho\epsilon_\sigma S$ with
conjugation. On the ordered even pair it is
$-\bigwedge^2 S$ with conjugation. The latter
minus is the reversal of the two fields,
including if the ordered pair is assigned as
one even coefficient. Apply these actions
to the profiles on the reflected sites, and
to every specified linear combination of the
columns, including the coefficients of the
gamma matrices. Call the resulting conjugate
label $R i$ for label $i$. A scalar profile
is conjugated only once. For a centered
auxiliary odd row take $S$ with conjugation
and the same lift.

For the **operator coefficients** with no
external variables, the multiplicative
$\Theta_p$ acts on one $X$ by $\mathrm i S$,
and on two $X$'s by $-\bigwedge^2 S$,
as in plane §2. A raw odd column therefore
transforms to $\mathrm i$ times its $R$ image.
An even column transforms to its $R$ image.
This includes the full contact convention of
[insertions (2)](overlap_division_insertions_dec24.md)
for the centered labels. In particular a
subtraction carrying two odd labels must
still transform with $\mathrm i^2$.

## 2. Equivariance of the finite renormalizations

Use the paired placements of [transport §1](overlap_charged_transport_dec25.md),
blob **78d58c4e625f6eebd70bb0d34e15bec3a3627bf3**,
now including time reflection. This is available
on the same thermal character. More explicitly
take the tensor versions of lifts §§1–2 throughout
the unmarked expansion. For linear placement
use its reflected image with equal weight if
necessary, including the whole change of masks.
For nonlinear operations make those choices on
the individual kernel or additive placement
identity **before** substitution. This preserves
every higher coefficient of that identity.
In the choice among incident anchors of
[connected §1](overlap_division_connected_dec24.md)
one may distribute equally among the marked
occurrences on a nonlinear merger. Each incident
parent is in the recorded support. The rooted
bound still follows from the same unrestricted hit
estimate in connected §3, since the fractions
at any one root sum to at most one. With this
choice use the symmetric multilinear operations
there, collecting the actual source order.
The one-mark assignment is still the parent.
All choices are made once in defining the
physical maps, independently of the profiles.
Equivalently use fixed label identities, retaining
those identities under a change of coefficient
order. A reordering of the Grassmann variables
changes no geometric instruction.

Here is the transformation through the fits.
In the exterior operator representation write
$R_{\rm op}$ for $\mathrm i R$ on the odd
orientation space and $R$ on the even space.
These are the actions on the Taylor coefficients
$P_{7/2},P_3$ under the multiplicative reflection.
Indeed the undifferentiated clover has zero value
at identity, and its curl derivative changes
by the displayed plane sign. The constant test
on the one open slot exchanges the two Weyl
spaces with the $\mathrm i S$ action. The
two-slot test takes the alternating product.
Every numerical prefactor in these tests is real.
On the short support the transformations commute
with projection, by the band exchange in
[lifts §1](overlap_occupied_lifts_dec24.md).
The signed parent assignments and the averages
of the $L^4$ children commute with the reflection
of the hierarchy.

It follows in [inverse (1)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
that the finer intertwining of $U_{s+1}^u$
gives that of $B_s^o$ at the reflected root,
then $M_s R_{\rm op}=R_{\rm op} M_s$ by
the readings, and hence the intertwining of
$U_s^o$ by inversion. The first step was checked
on the raw columns in §1. This proves the same
claim for $C_{t,0}$ in its given order.
The common phase on the odd orientation space
can be canceled on both sides of the matrix
identity. The test-dependent columns $D_s^o$ of
[tests (4)](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
use the same operation on lifted tests. The
constant tests and their common signs transport
with the root, so the same identities hold for
their multilinear versions.

For a fixed ordered label set $I$, let $b_I$
count the odd labels. On extracting the external
variables to the left in the **exponent
convention** of connected §1, the remaining
operator coefficient $H_I$ satisfies
$$
            \Theta_p H_I=\mathrm i^{b_I} H_{R I}.                   \tag{1}
$$
Here $R I$ keeps the order for this calculation.
To verify (1) on the operations, multiplication
of two such coefficients includes only a real
Grassmann sign, with the exponents $b_I$ adding.
The ordered Wick transfer intertwines $\Theta_p$
by stationary §2 and lifts §1, including the
two complementary contractions and the
canonical reduction. The same holds after
integration, tree sums, extraction at identity,
and every compensated predicate change. Thus
(1) propagates through the nonlinear source
operations. In [collision (4)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
the even projection is covariant and subtracts
the corresponding column, so both the projected
part and the remainder have (1). The recursion
(6) there acts by the intertwined inverse on
this even space. At birth its raw pair has
the phase $\mathrm i^{b_I}$ in (1) including
$-1$ for two odd labels. This verifies (1)
for the added initial term, without treating
its two external variables as one even variable.
The subsequent extraction of scalars again
has this transformation. In [scalar (3),(6)](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
the central child is fixed by the reflected
cell correspondence. Displacements and the
Taylor derivatives change by the same real
orthogonal map. The total-order restriction,
short-lift test, and degree-one subtraction
are preserved. Hence (1) holds also after the
entire scalar exponential is applied.

## 3. Order and disjoint products

In field order the inserted half-operator is
$$
       A_I=\mathrm i^{b_I}(-1)^{b_I(b_I-1)/2}H_I
                  =\mathrm i^{b_I\bmod2} H_I.                       \tag{2}
$$
The sign first converts the coefficient with
odd variables at left to the ordered $\Phi$
coefficient, as in birth §1. The other factor
is the field-order convention in words (3).
The even ordered pair retains its given
coefficient. For words with extra auxiliary
slots use the same rule after moving the
inserted odd group through the remaining
output slots with the permutation of mixed
family §2. Equivalently adjoin those slots
as additional odd variables in the desired
order before applying (2).

Every initial two-label term at the birth
site tests the two profiles **there**. Every
scalar counterterm of degree at least two
tests derivatives at a single common site,
by scalar (3). Consequently none crosses
the two strict time halves. The degree-one
scalar is attached only to its own label.
This is true regardless of how far a coefficient
in the computation of a counterterm has read:
it is an already integrated number independent
of the remaining gauge draw. Thus the two
exponentials split at the insertion, even
though the integrated result on the two halves
need not factor. For two ordered disjoint
groups $I,J$ on opposite halves
$$
 H_{I,J}=(-1)^{b_I b_J}H_I H_J,\qquad A_{I,J}=A_I A_J.
$$
For reversal of $I$ add the permutation
$(-1)^{b_I(b_I-1)/2}$ to $R I$ in (2).
Together with (1) this gives
$$
                    A_{\Theta I}
                 =\mathrm i^{b_I\bmod2}\Theta_p A_I .                \tag{3}
$$
This includes cross degrees and all partial
pair and scalar contributions. Treating every
quadratic subtraction as an independent
ordinary even label in (1) would fail (3).

## 4. Passage to the original readings

Use the joint birth $t=\lfloor(\log_L\log x_N)/8\rfloor$.
For large $N$, $a_t$ times any fixed buffer is
less than the physical margin. The clovers
and predicates enlarge that buffer by a
fixed number of links only. Use the same
finite physical matrices and subtractions
on the comparison ket, as in division §3.
Equation (3) then proves the auxiliary Gram
identity by buffer (1). Its difference from
the physical reflected matrix tends to zero
by division (4) with the birth bound.
At fixed period and fixed finest auxiliary
observing level $s$, replacing the joint
birth by the microscopic centered birth
where specified in mixed family costs at most
$$
                         C_{I,J,d,s} L^{-(t-1-s)/20}                \tag{4}
$$
by [density (1)–(2)](overlap_mixed_density_dec25.md).
Apply that estimate to the **combined** list,
including every reflected label. The remaining
conditional laws have mass one and the finitely
many tested rows have bounded alternating norms.
No smallness of an individual microscopic
counterterm is used.

Consequently the reflected matrix at each fixed
retained physical period in the common hierarchy
is positive semidefinite on these current and
pair words together with the buffered histories.
This applies to all 24 and six orientations,
odd words, arbitrary repetitions and coincidences
with the stated contact scheme. The current
normalization here is that of the local insertion
maps. No conserved-supercurrent identity, choice
of continuum improvement, or restoration of
spacetime covariance is inferred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
