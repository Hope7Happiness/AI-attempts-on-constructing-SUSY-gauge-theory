# Separated semi-chiral curvature tests

## Which quadratic form must be subtracted

Use the anti-Hermitian color basis with
$\operatorname{Tr}_{\mathbf2}(T_aT_b)=-\delta_{ab}/2$. In physical
clover units the three coordinates are
$F^\pm=(F_{01}\pm F_{23},F_{02}\mp F_{13},F_{03}\pm F_{12})$.
Thus $f_{++}=iF^+_1-F^+_2$ and
$$
 O=\operatorname{Tr}_{\mathbf2} f_{++}^2=-E_1^+-2iT_{12}^+,
 \quad E_1^\pm=\operatorname{Tr}_{\mathbf2}((F_1^\pm)^2-(F_2^\pm)^2),
 \quad T_{12}^+=\operatorname{Tr}_{\mathbf2}(F_1^+ F_2^+).
$$
In the short-distance scheme of PR #283, the calibrated row of the
$E$ block can involve both $E_1^+$ and $E_1^-$, while $T_{12}^+$
has its own factor. Denote the resulting quadratic form on the real color
and curvature coordinates by $X^t A X$, with $A=A^t$ possibly complex.
Use the same independently fixed coefficients for the physical insertion
and its comparator. Any other admitted counterterm in a different scheme
must be carried through on both sides. [PR #283, equations (22), (31)–(34)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/44c89a1f7d6e4ab8d8e8e6228d50ba05534dd0c5/n1/research/november_semichiral_supercurrent_contacts_20261201/supercurrent_semichiral_composite_ward.md)

For centered real jointly Gaussian coordinates at two separated stencils
write $C_{ij}=\mathbb E[X_iY_j]$. If the second insertion is $Y^t B Y$
with $B=B^t$, its connected Wick value is
$$
 \sum_{ijkl} A_{ij}B_{kl}(C_{ik}C_{jl}+C_{il}C_{jk})
       =2\operatorname{tr}(A C B C^t).
$$
The internal pairing gives the product of one-point functions and is
removed by centering. Use the conjugated coefficient matrix and the
appropriate reflected component map when the second insertion is
conjugated or reflected. For nonzero Gaussian means one must also add
$4(\mathbb E X)^t A C B(\mathbb E Y)$. Apply the expression at each
pair of stencils before smearing their local squares. This includes every
cross term from the $E$ and $T$ coefficients. For a purely fermionic
bilinear against this purely curvature observable, parity kills each
even–odd contraction, giving the zero mixed comparator of PR #276.

## Local gauge averaging destroys the undressed calibration

At distinct sites, the original unfixed Wilson–Majorana functional gives
zero for every component $\langle F_i^a(x)F_j^b(y)\rangle$. A change of
variables by a gauge transformation supported at $x$ rotates the first
color index alone. The four adjoint rotations
$$
 H=\{I,\operatorname{diag}(1,-1,-1),\operatorname{diag}(-1,1,-1),
                \operatorname{diag}(-1,-1,1)\}
$$
have zero sum and have lifts in $SU(2)$. Averaging the four identities
annihilates the undivided integral as well. This argument needs neither
a Pfaffian sign nor a nonsingular Dirac matrix. It does not apply to a
pair joined by an adjoint transporter.

One can measure exactly how much a purported Wick subtraction can lose.
For each of three colors and two spatial components choose real centered
Gaussian variables $X_i^a,Y_i^a$, with covariance blocks $I_6,I_6$
and independently prescribed cross block $r I_6$, $0<r<1$. The
covariance is strictly positive definite with eigenvalues $1\pm r$.
Put $u^a=iX_1^a-X_2^a$, $v^a=iY_1^a-Y_2^a$,
$O_X=-\tfrac12\sum_a(u^a)^2$, and define $O_Y$ likewise.
Both means vanish. Since
$\mathbb E[u^a\overline v^b]=2r\delta_{ab}$, the two cross pairings give
$$
  \mathbb E[O_X\overline{O_Y}]=\tfrac14\,2\sum_{a,b}
                  (2r\delta_{ab})^2=6r^2.
$$
For $r=1/2$ the raw value and the complete Wick prediction both equal
$3/2$, giving zero defect. Draw two independent uniform frames
$R_x,R_y\in H$, independently of the fields, and rotate every color
vector at its site. The separated colored covariance now vanishes.
Nevertheless $O_X$, $O_Y$, and every polynomial in local color
singlets are unchanged on every sample. The same construction works
with independent Haar frames. Treating the frame-averaged zero as an
elementary Gaussian calibration reports a spurious defect of $3/2$.
The restriction of the rotated law to these local singlets has exactly
the original free moments.

In this example the independently specified pure-gauge transport
$U_{xy}=R_xR_y^t$ restores the cross block:
$\mathbb E[(R_xX_i)(U_{xy}R_yY_j)^t]=r\delta_{ij}I_3$.
The calculation identifies the lost color-frame information. A dynamical
Wilson line brings additional fields and path dependence. A physical
comparison using one needs its own fixed prescription, source control,
and Wick rule for all its constituents. The example only uses two
stencils and supplies no Wilson trajectory estimate.

## A mixed physical channel vanishes identically

Choose time-separated profiles invariant under the spatial quarter turn
$R:(1,2,3)\mapsto(2,-1,3)$, acting about a common spatial axis.
Spatially cubic slab profiles are examples. A scalar gluino bilinear
$J$ is invariant under $R$. Under this proper rotation both
$(F_1^\pm,F_2^\pm)$ transform as $(F_2^\pm,-F_1^\pm)$,
so $E_1^+,E_1^-,T_{12}^+$ each change sign, including in their
calibrated linear combination. The uniform Wilson gauge action, adjoint
Wilson–Majorana action and signed integration functional are invariant
under this change of variables on the spatially periodic, temporally
antiperiodic torus. Hence the undivided expectations of $O(g)$ and
$O(g)J(h)$ equal their negatives. Wherever the original denominator
is nonzero, their normalized connected covariance vanishes at every
cutoff. This excludes a strictly positive mixed bound for these profiles
even on an interacting trajectory. A point pair on the same temporal
axis obeys the same identity. PR #276's scalar gauge observable has a
different transformation law.

If a translation- and $\operatorname{Spin}(4)$-invariant whole-space
continuum hierarchy is eventually obtained with $O$ in the irreducible
$(2,0)$ sector, the zero extends to *all* separated smearings against
a scalar. At each separation direction the stabilizer is a conjugate of
the diagonal $SU(2)$. The restriction of $(2,0)$ to that subgroup
is spin two and has no fixed vector. Equivalently the angular orbit
average of any test section onto the stabilizer-invariant fiber
vanishes, also for radial distributional coefficients away from the
origin. Finite-temperature states need only satisfy the finite symmetry
statement above. Neither zero constrains a tensor-matched curvature
pair after its full Wick subtraction.
