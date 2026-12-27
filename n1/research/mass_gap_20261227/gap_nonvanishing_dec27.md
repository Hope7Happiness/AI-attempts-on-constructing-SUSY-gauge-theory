# The nonzero separated coefficient and the invariant-mass implication

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6.
Input main **6014833c8c867d2ed4291d3f3c4c06a9a8e8d0c1**.
Use [Functional](gap_periodic_functional_dec27.md) at
**ae8d572368fd1859ecc2c08de3085cf0e5478498**,
[Pair](gap_twisted_pair_dec27.md) and [Band](gap_twisted_band_dec27.md).
This is a written implication under the cited construction results
and their November hypotheses. It goes beyond D08, D09 and F05 and
does not change a milestone or the separate Lean rubric.

**Claim.** Take the massless four-axis antiperiodic adjoint Majorana
half-overlap trajectory, periodic gauge links, the choices of scales
in Pair and Functional, and the zero-energy selections of
[Symmetry, Proposition 1](../overlap_adjoint_20261205/overlap_schedule_symmetry_dec26.md)
and [Sector](gap_sector_dec27.md). The almost-every-coupling and
subsequence qualifications of those statements apply. For the
normalization $\varphi=\mathsf M_+$ of
[Algebra (13)–(14)](../overlap_adjoint_20261205/overlap_supercharge_algebra_dec25.md),
the separated coefficient in [Ring, Theorem 2](../overlap_adjoint_20261205/overlap_chiral_ring_relation_dec27.md)
satisfies
$$
                    \xi=\omega(\varphi(x)\varphi(y))>0,\qquad x\ne y .
 \tag{1}
$$
Thus the extra hypothesis on this coefficient in Sector (1)
can be discharged under the stated inputs. A sector has a
sector-dependent strictly positive gap as in Sector (2) for almost
every sector of the selected four-space theory. The proof below
does not assert a continuum construction independent of its inputs.

## 1. A current shell on the auxiliary torus

Use $\omega$ and $\omega_P$ of Functional, always centering the
local fields at $\omega$. On either functional use the same
quotients $\mathcal Q_w$ at dimension bound $w$.
The spinor currents $J,\bar J$ have dimension $7/2$.
Consider a fixed component, written $J_\mu$ also for the mirrored
choice, with variation $\mathsf Q$ of Symmetry (1)–(2).
Its divergence vanishes in P beside separated fields. Indeed
the vector representing $J_\mu(\partial_\mu f)$ in the A
coordinates is null by Symmetry, Lemma 1. The derivative uses
the profile slots of $\mathcal V_{9/2}$. There is no scalar
since the current is odd. Functional (7) transfers the relation.
A partition of unity in the support of any such $f$ extends
the conclusion to P tests on the entire torus avoiding the
other supports. The color-singlet spinor is periodic in P.

For a fixed local field $\overline O(V;g)$ with
$V\in\mathcal Q_w$, and for a separated word $W$, let $F$ be
one on a neighborhood of $\operatorname{supp}g$ and zero near
the supports in $W$. Take its support in a chart when acting on
one local field. We prove
$$
       \omega_P\big(J_\mu(\partial_\mu F)\overline O(V;g)W\big)
              =\omega_P\big(\overline O(\mathsf Q V;g)W\big).
 \tag{2}
$$
No choice of additive constant for the P field on the right is
permitted here. The corresponding equality for $\omega$ holds
by Symmetry, Theorems 1–2, since the A energy density vanishes.

Write $r=a_l$ along large interior levels $l$. For a profile
$\chi$ use $\chi^{r,z}(y)=r^{-4}\chi((y-z)/r)$.
Take $\int\chi=1$ and $F_0$ equal to one near its support,
both smooth with compact support. With
$F_{r,z}(y)=F_0((y-z)/r)$ one has
$$
       J_\mu(\partial_\mu F_{r,z})
                   =r^3 J_\mu((\partial_\mu F_0)^{r,z}).
$$
Apply Functional (9) to this field and
$\overline O(V;\chi^{r,z})$, at order $\varpi=w+1/2$.
The number of the pair in $\omega$ is zero by Symmetry (2)
with empty spectator. The error exponent after multiplication
by $r^3$ is
$$
      3+(w+1/2)+1-(7/2+w)-1/10=9/10 .
$$
It gives the same vector $D_r\in\mathcal Q_{w+1/2}$ for both
functionals, absorbing the factor $r^3$ in the vector. Smear
the center with $g(z)\,d^4z$. For all small $r$ the current
shell may be replaced by $\partial F$ since the difference of
the two cutoff functions vanishes near the inserted test and
near $W$. For $\nu=\omega,\omega_P$ we obtain
$$
 \left|\nu\big(J_\mu(\partial_\mu F)\overline O(V;g*\chi^{r,0}) W\big)
       -\nu\big(\overline O(D_r;g*\psi^{r,0})W\big)\right|
                   \le C_{g,W}r^{9/10} ,
 \tag{3}
$$
where $*$ is convolution in the chart and $\psi$ is the radial
unit-integral test of Functional (9).

Choose finitely many pairs $(g_i,W_i)$ in A separating
$\mathcal Q_{w+1/2}$. Such a family exists by finite dimension
and the definition of the null space. The matrix with entries on
a basis of
$\omega(\overline O(\cdot;g_i*\psi^{r,0})W_i)$ tends entrywise
to the separating matrix since the profiles converge smoothly.
A square minor of full column rank stays invertible with bounded
inverse. By (3) and the A identity,
$$
                           D_r\longrightarrow\mathsf Q V
                            \quad\text{in }\mathcal Q_{w+1/2}.
 \tag{4}
$$
In particular no prior bound on the unprojected coefficients
is needed. In P, Functional §4 and the separated distribution
bounds permit passage to this limit in (3), giving (2).
It suffices to apply the argument for $w$ through $11/2$.

For a single insertion in (2) take $W=1$. The test $1-F$ is
single valued on P and supported away from the insertion. Current
conservation gives
$$
              \omega_P(\overline O(\mathsf Q V;g))=0 .
 \tag{5}
$$
For several disjoint chart insertions choose disjoint cutoff
neighborhoods and use one minus the sum of their cutoffs. Moving
the current to its corresponding insertion gives the sign
$(-1)^k$ with $k$ the number of preceding odd factors. Applying
(2) proves the supersymmetry product rule in expectation in P.
This argument uses no supersymmetry of the finite-spacing action.

## 2. The separated constant in P

Now write $q=\bar{\mathsf Q}_-$ for the dotted variation in
[Descent (2)](gap_separated_descent_dec27.md). There
$q\varphi=0$ and $q a_\mu=\partial_\mu\varphi$ for the odd
descendant $a_\mu$. These are identities in the common quotient.
For separated profiles $f_1,f_2$ the product rule of §1 gives
$$
 \begin{aligned}
 -\omega_P\big(\varphi(\partial_\mu f_1)\varphi(f_2)\big)
   &=\omega_P\big((q a_\mu)(f_1)\varphi(f_2)\big)
     -\omega_P\big(a_\mu(f_1)(q\varphi)(f_2)\big)=0 .
 \end{aligned}
$$
The second profile has the same property. Thus all derivatives
of the two-point distribution vanish away from the diagonal.
The complement of the diagonal in the square of the torus is
connected. Hence for some constant $\xi_P$
$$
       \omega_P\big(\varphi(f_1)\varphi(f_2)\big)
                       =\xi_P\int f_1\,\int f_2 .
 \tag{6}
$$
For the two actual tests of Functional (8), changing variables
from physical coordinates to coordinates of side one gives
$$
    \xi_P\ \ge\
      \frac{c_{x,f,g}}{C_x\,d^8\displaystyle\int_{[0,1]^4} f(y)\,d^4y
                                  \displaystyle\int_{[0,1]^4} g(y)\,d^4y}>0 .
 \tag{7}
$$
Here $d$ is the fixed side of P in Pair (1). In particular this
is an estimate in the normalization of the original A field.

## 3. The constant is local in the supersymmetric quotient

Use two smooth compact unit-integral profiles of disjoint supports,
and write $A_r(z)$ for their two scaled chiral fields as in
Functional (9). Keep $\psi$ radial. At $\bar\sigma=\varpi=6$
the error is $O(r^{9/10})$ in both functionals, with A number
$\omega(A_r(z))=\xi$ by Ring, Theorem 2. Denote the common field
coefficient by $D_r\in\mathcal Q_6$.
For any $V$ in this space write $m_P(V)$ for the mean per unit
volume of its A-centered field in P. It exists because the
one-point distribution is translation invariant. In a chart
$\omega_P(\overline O(V;h))=m_P(V)\int h$. This linear
functional is bounded by finite dimension. Equation (6) and
the empty-word P estimate imply
$$
                   |\xi_P-\xi-m_P(D_r)|\le C r^{9/10}.
 \tag{8}
$$

We need the scalar neutral projection of $D_r$, even though P need
not be invariant under rotations. For each fixed rotation of the
profiles the A estimate still holds with the rotated coefficient by
the covariance in Symmetry, Theorem 2. For the charge modulo four
the product is neutral, so the charge-transformed coefficient
also satisfies the A estimate for the same product. In each case
compare this vector with the common vector supplied by Functional
(9) for those profiles. Their difference has norm at most
$C r^{9/10}$ in $\mathcal Q_6$ by smearing the centers with the
finite separating family used in (4), now at order six.
For the charge action this uses the same family with the action
on the other word undone. Thus (8) holds with each such transformed
coefficient. By (6) the P number is the same for the rotated shapes.

The projection onto the invariant subspace of the finite-dimensional
representation of $\operatorname{Spin}(4)$ and the charge group is
a finite convex combination of their matrices. Indeed the Haar
average is in the convex hull of the compact set of matrices, which
is closed by finite dimension. One may first approximate by finite
averages, reduce each by affine dependence to at most one more
than the real matrix-space dimension and pass to a subsequence.
Fix these finitely many matrices once. Their average on $D_r$,
denoted $D_r^{\rm av}$, belongs to the neutral scalar space
$\mathcal R$ of Ring, Theorem 1(b). It satisfies
$$
             |\xi_P-\xi-m_P(D_r^{\rm av})|\le C r^{9/10} .
 \tag{9}
$$
Only rotation covariance on A was used.

The coefficient $D_r^{\rm av}$ is $q$-closed up to this same
error in the A quotient. For each of the finitely many products
used for the average, the two chiral insertions are $q$-closed.
For every separated word $W$, let $qW$ denote its signed sum
of variations. Then $\omega(A_r(z)qW)=0$ and $\omega(qW)=0$
by the A identities. Apply the expansion with $qW$ and use the
same Ward identity on the local coefficient. Since the coefficient
is even, one obtains
$$
 \begin{aligned}
 \left|\omega\big(\overline O(qD_r^{\rm av};g*\psi^{r,0})W\big)\right|
  &=\left|\omega\big(\overline O(D_r^{\rm av};g*\psi^{r,0})qW\big)\right|
     \le C_{g,W}r^{9/10},\\
                         |qD_r^{\rm av}|&\le C r^{9/10}.
 \end{aligned}
 \tag{10}
$$
The last line uses a separating family for $\mathcal Q_{13/2}$.
For a charge-transformed coefficient one can use its A estimate
directly, since the chiral product is unchanged. There is no
derivative of a shrinking test in (10).

On a complement of $\mathcal R\cap\ker q$ in $\mathcal R$
the linear map $q$ has bounded inverse on its image. By (10)
and Ring, Theorem 1(b), there exist $Y_r\in\mathcal Q_{11/2}$
such that
$$
               |D_r^{\rm av}-qY_r|\le C r^{9/10}.
$$
Equation (5) gives $m_P(qY_r)=0$ for **each** $r$.
There is no limiting operation on the possibly divergent $Y_r$.
It follows from (9) that
$$
                 |\xi_P-\xi|\le C' r^{9/10}.
$$
Let the interior levels tend to infinity. Thus $\xi=\xi_P$,
and (7) proves (1).

## 4. Joint spectral support

Use the zero-energy sector disintegration and the hypotheses on
the physical fields listed in Sector. Descent (5) gives
$v^2=\xi>0$ almost everywhere for the sector value $v$ of the
chiral bilinear. Consequently the inverse used in Descent §5
exists. [Uniform separation (1)](gap_curl_locality_dec27.md)
applies, and Sector (3)–(9) gives the vanishing of the compressed
stress hook at energy $e/2$ for some $e>0$ in that sector.
Now denote the **energy** $e/4$ by $d$ as in Sector, unrelated
to the auxiliary period. For the Hamiltonian $H$, spatial
momentum $\mathbf P$, unit vacuum $\Omega$ and Hilbert space
$\mathcal H$ that calculation gives
$$
 1_{[0,d]}(H)\mathcal H=\mathbb C\Omega,\qquad
 \operatorname{supp}(H,\mathbf P)\setminus\{0\}
       \subset\{p:p^0\ge0,\ (p^0)^2-|\mathbf p|^2\ge d^2\}.
 \tag{11}
$$
No common value of $d$ for all sectors or numerical value of the
first mass follows. The construction and the operator estimates
are written analytic inputs to this deduction.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
