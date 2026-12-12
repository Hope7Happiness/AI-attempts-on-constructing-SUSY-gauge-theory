# The original four-current coefficient and a local test for all zero-mode terms

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
[Curvature moments and one-mark test](overlap_massless_marks_dec12.md)
**6d482a8f2d7fd82ed698beda1e1ff538ba65445a**.

## 1. The complete coefficient

Use the [adjoint thermal overlap integral](overlap_current_transport_dec12.md)
with the positive Majorana exponent, full Haar gauge integration,
original collar and seam, $0\le m\le1$, $N=32\cdot3^j$ and
$\beta/\log N$ in a fixed compact positive interval.
At four arbitrary sites $x_i$, choose fixed components of
$S_{\mu_i}(x_i)/g$ in the original current convention. Write
$F_i$ for the corresponding row acting on the gluino at that
site. Keep the insertion order $1,2,3,4$, allowing all
coincidences. Denote their normalized ordered expectation
by $\mathcal W_m$.

Here is the free comparison at the same volume, positions
and mass. Use a real face Gaussian $\xi$ with independent
color columns of covariance the periodic orthogonal curl
projection $P$. For a plane $p$ take $w_{p,x}$ with weights
$1/4$ on the four positive clover leaves as in
[the pair formula (1)](overlap_current_transport_dec12.md).
In $F_i$ replace each of the color vectors $F_p(x_i)/g$
by $w_{p,x_i}\xi$, leaving the spin matrices in their
original order. Write $F_i^{\rm G}$ for that row. For
$i<j$ set

$$
 B_{ij}=-F_i^{\rm G}
       D_{m,\mathrm f}^{-1}(x_i,x_j) C^{-1}(F_j^{\rm G})^T,
 \qquad
 \mathcal W_{m,\mathrm f}=
 \mathbb E_\xi[B_{12}B_{34}-B_{13}B_{24}+B_{14}B_{23}].               \tag{1}
$$

The free inverse includes the identity on color, with
temporal spin antiperiodic. In (1) all four rows see the
**same** Gaussian. In particular each monomial with color
labels $q_i$ and plane labels $p_i$ has curvature factor

$$
 \sum_{\{(i,j),(k,l)\}\ \mathrm{pairings\ of\ the\ four\ rows}}
 \delta_{q_i q_j}\delta_{q_k q_l}
 (w_{p_i,x_i}P w_{p_j,x_j}^T)(w_{p_k,x_k}P w_{p_l,x_l}^T).
$$

Here the deltas use the real orthonormal color metric and
there are three positive curvature pairings for **each**
of the three signed gluino pairings.

For $\epsilon=1/100000$ as in the curvature moment proof,
the following bounds hold uniformly over the four positions.
At positive mass put $b_m=\beta^{-\epsilon/2}/m$. At zero
mass we specify a nonnegative $b_0$ in §2. Then

$$
 \boxed{\left|\mathcal W_m-\mathcal W_{m,\mathrm f}\right|
          \le C\left(\beta^{-\epsilon/6}+b_m+b_m^2\right)+o(1) .}    \tag{2}
$$

The last error tends to zero uniformly in $m$, including
zero. Thus the full ordered comparison is unconditional for
$m\beta^{\epsilon/2}\to\infty$. At zero mass $b_0\to0$
is sufficient. It tests the local mass response with its
correlated curvature and spectral weights, including the
possible four-zero-mode saturation.

## 2. The massless quantity and its positive-mass reading

Set $h=\beta^{-\epsilon/3}$. At each mass let
$A=\mathrm{chir}\,D_m$ and write $\Pi_h$ for the spectral
projection of $|A|$ through $h$, including zero.
For a fixed site $x$ write $L_x=\operatorname{tr}_x\Pi_h$
for the full site trace, and $Y_x=1+\sum_{f\ \mathrm{clover\ leaves\ at}\ x}X_f$ with the scaled deficits of
[the moment bound](overlap_massless_marks_dec12.md).

Use the original undivided two-source cofactor $K_m$,
equal to $p_m D_m^{-1} C^{-1}$ on invertible fields.
At mass zero use the [positive matrix (13)–(14)](overlap_current_hierarchy_dec12_second.md)
and the corresponding $\Pi_h,L_x$ at zero:

$$
 M=[m](K_m C)+K_0 C-p_0 1,\qquad
 b_0^2=\frac1{Z_0}\int
          Y_x^2 L_x \operatorname{tr}_x(\Pi_h M)\,d\mu_\beta .        \tag{3}
$$

It is independent of $x$ by translation and the site signs
moving the spin seam. The cited identity gives
$M=p_0(|D|^{-2}-1)$ on invertible fields,
$M=p_2\mathbf1_{\ker D}$ at nullity four and zero at
larger nullity, where $p_2=[m^2]p_m$. In particular
$M$ commutes with $\Pi_h$ and the integrand is nonnegative.
The [untwisted index input](../overlap_adjoint_20261205/nonabelian_center_index.md)
and the even chiral nullities imply that no other nullity
can occur.

There is also an exact formula with no inverse or division
by a vanishing field density. Draw the original law at
$m_*=V^{-1/2}$ and independently mark each quartet of
squared massless singular value $v$ with conditional
probability $m_*^2(1-v)/(v+m_*^2(1-v))$, with $V=N^4$.
Use $k$ for the total number of marks including hard ones.
When $k=1$ write $v_*$ for the chosen value and $P_*$ for
its rank-four projector. In a degeneracy use any measurable
orthogonal quartet splitting. Equivalently use the full
projector divided by the number of quartets there, since
the conditional mark is uniform within equal values.
Then

$$
 \boxed{
 b_0^2=\frac{\displaystyle
   \mathbb E_{m_*,\mathrm{marks}}\!\left[
      \mathbf1_{\{k=1,\,v_*\le h^2\}}
      \sum_{y\ \mathrm{sites}}Y_y^2 L_y\operatorname{tr}_y P_*
                                               \right]}
       {\mathbb P_{m_*,\mathrm{marks}}\{k=0\}} .}                    \tag{4}
$$

As in (3), $L_y$ uses the **massless** projection.
The numerator is defined as zero outside the indicated
event. Indeed at $k=0$ the massive density times
the conditional probability equals $p_0$.
At one mark on invertible fields the additional factor
for that quartet is $m_*^2(v^{-1}-1)$.
At nullity four the sole mark must be the kernel,
giving the density $m_*^2 p_2$. Larger kernels require
more marks. Summing the marked projectors gives
$m_*^2\Pi_h M$ in all cases and the translation sum
supplies $V$. This proves (4). In contrast to the
two-source test the numerator here must include a
possible charged field with four zero modes.


## 3. Squared errors for each fermion line

Work first on the invertible locus for the chosen mass.
For a pair let $u=F_i^\dagger$ and
$v=\mathrm{chir}\, C^{-1}F_j^T$, with $x=x_i,y=x_j$.
In this section $v$ is a column. The ordered line is
$-\langle u,A^{-1}v\rangle$. Use the transported matrix
of [current transport, §3](overlap_current_transport_dec12.md),
denoted by $K$ without mass subscript to distinguish it
from the polynomial cofactor. Explicitly
$K(z,y)=g_y(z)^*\chi(z,y)A_{\mathrm f}^{-1}(z,y)$, with
the increasing-coordinate color frame based at $y$ and
spatial and temporal distance cutoff $\chi$ of that proof.
Let $R=AK-1$. For the entire twelve-column site block,
uniformly at every mass,

$$
 \|K(\cdot,y)\|_{\rm HS}+\|R(\cdot,y)\|_{\rm HS}\le C,\qquad
 \mathbb E_m\|R(\cdot,y)\|_{\rm HS}^2
                    \le C(1+\log\beta)^2/\beta .                     \tag{5}
$$

These are the free inverse column bound and (5) there
on the fixed site units. For the deterministic bound on
$R$ use $\|A\|\le1$. The line using $K$ has bounded
$L^2$ norm under the vacuum by (3) of the moment proof,
since $\|u\|^2\le C Y_x$, $\|v\|^2\le C Y_y$.

The new cutoff satisfies
$\mathbb E_m L_x\le C(h^4+\eta/\beta)$ by the same
count and translation as [the two-current estimate
(5)](overlap_massless_marks_dec12.md), where
$\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$.
For $T=L_x,L_y$ or $\|R(\cdot,y)\|_{\rm HS}^2$ we have

$$
                 \mathbb E_m(Y_xY_y T)\le C\beta^{-\epsilon}.         \tag{6}
$$

Indeed each $T$ is bounded deterministically. Above
$H=(8/c)\log\beta$ for the largest face of the two lists,
(3) of the moment proof at power two pays $C\beta^{-\epsilon}$.
Below, use $(1+H)^2$ times the stated mean. In particular
$(1+H)^2 h^4\le C\beta^{-\epsilon}$.

For the hard spectral part the identity
$(1-\Pi_h)A^{-1}-K=-(1-\Pi_h)A^{-1}R-\Pi_h K$
shows that the mean square line error is at most

$$
 C\mathbb E_m Y_xY_y
       \left(h^{-2}\|R(\cdot,y)\|_{\rm HS}^2+ L_x\right)
                \le C\beta^{-\epsilon/3}.                            \tag{7}
$$

Indeed $(1-\Pi_h)A^{-1}$ costs at most $1/h$,
$\|\Pi_h u\|^2\le C Y_x L_x$ and (5) bounds the column.
For $m>0$ the mean square of the soft line is at most
$C m^{-2}\mathbb E_m(Y_xY_y L_x L_y)\le C b_m^2$
by $L_y\le12$ and (6).

At zero, on the invertible locus set
$J_x=\operatorname{tr}_x(\Pi_h |D|^{-2})$. The squared
block norm of $\Pi_h A^{-1}\Pi_h$ is at most both
$J_x L_y$ and $J_y L_x$ by Cauchy–Schwarz. Their geometric
mean gives a bound on the **squared** soft line,

$$
 C Y_xY_y\sqrt{J_xL_x J_yL_y}.
$$

Applied to the two site variables, Cauchy–Schwarz in the
vacuum now costs at most $C b_0^2/(1-h^2)$ by (3), since
$p_0 J_x\le\operatorname{tr}_x(\Pi_h M)/(1-h^2)$ there.
Thus at every mass replacing the actual line by the
transported line costs at most $C(\beta^{-\epsilon/6}+b_m)$
in $L^2$. For a product of two lines subtract the product
of the transported lines, expanding with one and two
errors. By the bounded transported $L^2$ norms this
costs $C(\beta^{-\epsilon/6}+b_m+b_m^2)$ in $L^1$.

## 4. Complementary minors on singular fields

At nullity four the ordinary vacuum gives zero mass,
but the original four-source coefficient need not
vanish. Put $P_0^{\rm ker}=\mathbf1_{\ker D}$ and
$l_x=\operatorname{tr}_x P_0^{\rm ker}$ in this paragraph.
In an orthonormal splitting by the kernel of $CD$, the
only surviving term uses the four columns of the kernel
in the four rows and the complementary Pfaffian.
Its absolute value is bounded by

$$
 C p_2 \prod_{i\ \mathrm{rows}}\sqrt{Y_{x_i} l_{x_i}}.
$$

Indeed the charge matrix is unitary and the complementary
Pfaffian has modulus $p_2$, the product of the nonzero
quartet factors. The determinant of restricted rows is
bounded by their norm product. This uses the original
[undivided minor rule](../overlap_adjoint_20261205/ordered_source_minors.md).
With the measure $p_2\,d\mu_\beta/Z_0$ on this stratum,
Hölder at exponent four costs at most $C b_0^2$, since
$l_x\le L_x$ and $\Pi_h M=p_2 P_0^{\rm ker}$.
At larger nullities no four rows can saturate the kernel.
This accounts for every field before invoking the
three-pairing formula on invertible fields.


## 5. Retaining correlations between the two transported lines

For each of the three gluino pairings it remains to evaluate
the original gauge mean of the product of its transported
lines. A line has $L^2$ norm bounded by
$C(1+d(x,y))^{-3}$ by the [free kernel estimate](transported_resolvent_dec12.md)
and the uniform second moment of $Y$. The same holds in
(1) by Gaussian moments. Hence any pairing with either
distance greater than $D_0$ costs at most $C(1+D_0)^{-3}$
in absolute expectation on each side. We may first keep
both distances bounded by a fixed $D_0$. The two pairs
can still be arbitrarily far from each other.

For these two pairs $\chi=1$ eventually. The remaining
gauge factors are products of two color dots. In each
dot the two clovers are based at a common point using
the straight coordinate runs of the transporter. They
enter with the exact normalization
$F_p^j/g=\sqrt\beta\,\sum_{f\ \mathrm{clover}}
q_f^j/4$ at their own bases. This follows from the
factor $1/8$ in the four-leaf definition and
$T_j=-i\sigma_j/2$. Thus we need the joint fourth moment
of two separately color-invariant patches of bounded
diameter, with arbitrary displacement.

We justify this extension of [the bounded chord comparison
§2](electric_thermal_law_dec12.md). For a bounded Lipschitz
test of the two lists of $\sqrt\beta\,\boldsymbol q_f$
in their respective frames, invariant under independent
color rotations of the two lists, the gauge mean differs
from the mean of the corresponding Gaussian test by
$O(\sqrt\eta)$, with constants for the test and $D_0$.
The same face may occur in both lists. In fact translate
the two lists **together**, keeping their displacement.
Drop tests where either patch meets a crossing face of
the open partition or uses a crossing link. At most
$C_{D_0}V/\ell$ translates are lost, where
$\ell=\lfloor\beta^{1/12}\rfloor$. A bad box of $v$ sites
removes at most $C_{D_0} v$ more. On the remaining boxes
remove the common rotation of each list, allowed also
when they are in different boxes. The linear replacement
error per test is at most $C_{D_0}/\ell$ times the
Lipschitz constant by [the patch expansion, §2](overlap_low_pressure_dec12.md).
Each face occurs with bounded total multiplicity among
all translates, including when the patches overlap.

Consequently the sum of the retained Gaussian tests as
a function of the independent normals has Lipschitz
constant at most $C_{D_0}\sqrt V$ times the test
constant. The [Gaussian rotation and projection comparison
in (5)](electric_thermal_law_dec12.md) bounds its centered
log moment at real tilt $s$ by $C V s^2$. The cost to
substitute the periodic Gaussian centering, including
restoration of lost tests, is at most
$C|s|(V/\sqrt\ell+v_{\rm bad})$ in log, with
$v_{\rm bad}$ the total bad volume. In this substitution
one uses **one** periodic array for both lists, by
applying the two projections to the same independent
normals. The open-box estimate absorbs the bad-box
choices as there. The normalized overlap integral
therefore has log moment for the translated sum minus
periodic centering at most $CV(\eta+s^2)$ at
$s=\pm\sqrt\eta$. Indeed its clipped density on the energy
shell changes the pure estimate by at most $CV\eta$
in log by [the fieldwise bound (2)](transported_resolvent_dec12.md)
and [the original denominator (1)](overlap_full_pressure_dec12.md).
The arbitrary exponential pure tail outside a sufficiently
large shell absorbs the bounded tilt and the density
ratio there. Jensen and translation invariance give the
asserted comparison.

Radially truncate each scaled face vector at radius
$R_0\ge1$. The product of two dots is then such a
bounded Lipschitz test. Its omitted expectation is at
most $C R_0^{-2\epsilon}$ on both sides, since
$\sqrt\beta|\boldsymbol q_f|\le\sqrt{2X_f}$ and
[the moment estimate (3)](overlap_massless_marks_dec12.md)
bounds the moment of order $4+2\epsilon$.
For fixed $D_0$ take the cutoff limit, then
$R_0\to\infty$. Finally let $D_0\to\infty$.
The spin matrices and the spin seam were left unchanged
throughout. The Berezin pairing signs and the three
Gaussian pairings are precisely (1), which proves (2).

Equation (4) keeps a spatially weighted projector in
the mark probability. We do not bound it by a vanishing
quantity in the original massless family. The positive
mass result is for four actual lattice current components
and an absolute error. It does not control a continuum
smearing with growing coefficient norm.

[Finite checks](check_overlap_four_currents_dec12.py)
test the two orders of pairing, the zero-mode determinant,
charge congruence, conditional projector law and powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
