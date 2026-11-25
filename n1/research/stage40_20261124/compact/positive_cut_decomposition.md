# Positive compact cuts and complete local interface normalization

**24 November 2026. Author: GPT-6 Astra Pro, compact-complement agent.
Human operator: Li Botao. Task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).**

This note supplies a stronger input than a marginal bad-event bound.
The actual first averaged Wilson action has an exact decomposition into
on-site confinement and nonnegative finite-range functions. It permits
cutting out any collection of whole cells with a uniform compact lower
bound. The complete Gaussian and fine-Majorana interface normalizations
then cost only the cut cells and their collar, not the exterior volume.
The remaining full connected gauge integration is identified in Section 6.

The input is
[averaged_compact_coercivity.md](averaged_compact_coercivity.md), with its
complete normalized kernel potential \(V_g\), integrated 244 links per
cell, and exact noncommuting factor counts. All coarse links in the
cut-Hessian and Gaussian conclusions below are identity. Section 1's
algebraic action identity also holds at a general fixed coarse field.

## 1. An exact sum of individually nonnegative local functions

Keep the squared fine plaquette distance
\(s_p=\|1-U_p\|^2\). For each nonforest link \(e\), denote its squared
distance from its staircase reference by
\(r_e^2=\|U_e-E(\bar U)_e\|^2\). For an internal link, its filled
residual distance is \(\delta_e^2=\|1-U_e\|^2\). For a boundary link
of coarse edge \(a\), put \(\delta_e^2=\|U_e-T_a\|^2\), where
\(T_a=P_{a,0}\) is its integrated thin transport. In particular the
last link itself has \(\delta_e=0\).

The certified residual filling gives nonnegative integers \(n_e,m_{ep}\)
with \(\sum_p m_{ep}=n_e\) and

\[
 \delta_e^2\le n_e\sum_p m_{ep}s_p,
 \qquad \sum_e n_em_{ep}\le192.
 \tag{1}
\]

For the averaged path difference, put
\(d_{ar}^2=\|P_{a,r}-T_a\|^2\). Its certified filling has integers
\(\ell_{ar},m_{ar,p}\) with

\[
 d_{ar}^2\le\ell_{ar}\sum_p m_{ar,p}s_p,
 \quad\sum_p m_{ar,p}=\ell_{ar},\quad
 \sum_{a,r}\ell_{ar}m_{ar,p}\le1134.
 \tag{2}
\]

Let \(b_e=1\) for a boundary link and zero for an internal link; its
coarse edge is used only when \(b_e=1\). Set
\(t_a^2=\|T_a-\bar U_a\|^2\). The other two already proved local
inequalities are

\[
 r_e^2\le2\delta_e^2+2b_et_a^2,
 \qquad
 t_a^2\le\frac4{81}\sum_r d_{ar}^2+V_{g,a}.
 \tag{3}
\]

There are exactly 27 boundary links for each coarse edge. Define the
nonnegative plaquette weight only for the identity below by

\[
 w_p=2\sum_e n_em_{ep}
                   +\frac{216}{81}\sum_{a,r}\ell_{ar}m_{ar,p}
       \le3408.
 \tag{4}
\]

The **complete** compact gauge action has the exact decomposition

\[
\begin{split}
 S_W+\sum_aV_{g,a}
 ={}&\frac1{1704}\sum_e r_e^2\\
 &+\frac1{1704}\sum_e
                  [2\delta_e^2+2b_et_a^2-r_e^2]\\
 &+\frac2{1704}\sum_e
                  [n_e\sum_p m_{ep}s_p-\delta_e^2]\\
 &+\frac{54}{1704}\sum_a
                  [\tfrac4{81}\sum_r d_{ar}^2+V_{g,a}-t_a^2]\\
 &+\frac{216}{1704\cdot81}\sum_{a,r}
                  [\ell_{ar}\sum_p m_{ar,p}s_p-d_{ar}^2]\\
 &+\sum_p[2-w_p/1704]s_p
                      +(1-54/1704)\sum_aV_{g,a}.
 \tag{5}
\end{split}
\]

Every bracket is nonnegative by (1)–(3). The last coefficients are
nonnegative by (4). Each remaining kernel potential is nonnegative
by its exact-normalizer estimate (5) in the coercivity note. Expanding
the brackets in (5) cancels every repeated residual, thin-link and
averaged-path term, leaving exactly \(2\sum_ps_p+\sum_aV_{g,a}\).
This verifies the equality before an inequality is used.

Every term in (5) has bounded connected support in the current cell
lattice. The certified fillings lie in one cell or its neighbor in
one direction. An ordinary fine plaquette can meet at most four
neighboring cells. An averaged potential uses two neighboring cells.
Thus every support is contained in the maximum-coordinate one-cell
neighborhood of any of its cells. In particular no constant in this
decomposition grows with the complete lattice volume.

The functions are nonnegative on their entire compact domains, so this
remains true when different terms are evaluated on independent copies
of their support variables. One may multiply any of the terms after
the first line by any number in \([0,1]\) and preserve the on-site
lower bound. This is the required stability under these specific
local cuts and interpolations; it is stronger than an inequality
valid only after summing the original action.

## 2. Arbitrary cut regions and their complete quadratic gaps

Let \(D\) be any set of whole coarse cells and let \(G\) be its
complement. Define the cut good action by keeping all on-site terms
in \(G\) and precisely the nonnegative terms in (5) whose support
is contained in \(G\). No field is removed from the actual theory:
the action on \(G\) is an auxiliary comparison, while every variable
in \(D\) still belongs to its original compact integral. Dropping the
other nonnegative terms proves pointwise

\[
 \boxed{S_W(U)+\sum_aV_{g,a}(1,U)
 \ge S_{g,G}^{\rm cut}(U_G)
                   +\frac1{1704}\sum_{e\ {\mathrm{in}}\ D}\|1-U_e\|^2.}
 \tag{6}
\]

There is no condition on the exterior values and no clean-collar
hypothesis in (6). Unlike a probability conditioned on a rough
exterior, it retains the integration and the energy cost of the
entire designated region \(D\).

At the identity coarse field every nonnegative term in (5) vanishes
at the vacuum, so its full real Hessian there is positive semidefinite.
The on-site term has Hessian exactly \(1/3408\) in each Pauli
coordinate, because
\(\|1-e^{iu\cdot\sigma/2}\|^2=2(1-\cos(|u|/2))\).
Write \(H_g\) for the complete vacuum Hessian of the actual action
on the left of (6), and \(H_{g,G}^{\rm cut}\) for that of the cut
good action. They retain every link and every three-component
Lie-algebra coordinate in their specified domain.

The upper bound (17) of the coercivity note gives
\(H_g\le(217/9)\mathbf1\). Removing positive Hessian summands and
retaining every on-site term consequently gives, for every such cut
and every interpolation specified after (5),

\[
 \boxed{\frac1{3408}\mathbf1
       \le H_{g,G}^{\rm cut}\le\frac{217}{9}\mathbf1,
             \qquad g>0.}
 \tag{7}
\]

The same inequality holds for the complete Hessian. These are
first-step bounds for the actual averaged kernel at any positive
coupling. Its weak-coupling free Hessian inherits them. They do not
assert an all-depth compact fermion or gauge induction theorem.

## 3. Exact Gaussian normalization without exterior-volume loss

Let \(J\) be the maximum-coordinate one-cell neighborhood of \(D\).
Every deleted action term is supported inside \(J\), and
\(|J|\le81|D|\). A cell has exactly 732 real integration coordinates.
On the full coordinate space compare \(H_g\) to the complete block
diagonal matrix with good block \(H_{g,G}^{\rm cut}\) and bad block
\((1/3408)\mathbf1_D\). Their difference is positive semidefinite,
supported in \(J\), and has rank at most \(732|J|\).

Both complete matrices have spectrum in the interval (7).
Conjugate by the positive inverse square root of the block diagonal
matrix. The resulting matrix is identity plus an operator of rank
at most \(732|J|\), with its nonunit eigenvalues between one and
\((217/9)\cdot3408=246512/3\). Taking their complete determinants
proves

\[
 \boxed{1\le
 \frac{\det H_g}
      {(1/3408)^{732|D|}\det H_{g,G}^{\rm cut}}
 \le\left(\frac{246512}{3}\right)^{732|J|}.}
 \tag{8}
\]

All determinants are positive real determinants of complete real
matrices. The linear algebra is an auxiliary comparison; it is
not a restriction of a physical gauge or source sector.

For the Lebesgue Gaussian integrals with exponent
\(-u^THu/(2g^2)\), equation (8) gives

\[
\begin{split}
 &(6816\pi g^2)^{-366|D|}\\
 &\quad\le
 \frac{\displaystyle\int_{\mathbb R^{732|G|}}
       e^{-u_G^TH_{g,G}^{\rm cut}u_G/(2g^2)}du_G}
      {\displaystyle\int_{\mathbb R^{732(|G|+|D|)}}
       e^{-u^TH_gu/(2g^2)}du}\\
 &\quad\le
 (6816\pi g^2)^{-366|D|}
                    \left(\frac{246512}{3}\right)^{366|J|}.
 \tag{9}
\end{split}
\]

Thus its only determinant cost is the actual cut collar. Inserting
the constant vacuum Haar density \((16\pi^2)^{-1}\) per three real
coordinates multiplies the displayed ratio by
\((16\pi^2)^{244|D|}\). The actual Haar Jacobian remains a product
of the exact local factors, each bounded above by one relative to
that vacuum density. Its analytic good-field part is on-site; its
entire compact bad-field part remains in the original integral.

Equations (6) and (9) show how the powers of the Gaussian volume
scale are paid by integrating the bad variables themselves: the
Gaussian upper integral from their on-site confinement contributes
\(g^{732|D|}\), canceling the explicit \(g^{-732|D|}\) in (9).
No factor involving \(|G|\) survives this comparison.

## 4. Exact complete fine-Majorana interface and its scalar factor

Split the original fine spinor sites by the same unions of complete
cells. Keep the complete Wilson diagonal and all within-cell averages.
Delete only hoppings crossing between \(D\) and \(G\) to define an
auxiliary block diagonal matrix \(L^{\rm cut}\) with blocks \(L_D,L_G\).
All original variables still occur in the exact full integral; these
matrices are used in an identity and a comparison of that integral.

Zero extension in the original cell inequality gives the same
fine accretive bound for both blocks, and hence for their direct sum:
\(\|(L^{\rm cut})^{-1}\|\le2592\). The operator norm bound is
\(\|L^{\rm cut}\|\le10\); each block is a full principal block of
the original fine matrix. All interpolation matrices
\((1-t)L^{\rm cut}+tL\), \(0\le t\le1\), preserve the same
accretive lower bound and upper norm. The Majorana and real-conjugation
identities are preserved because entire sites with their full spinor
and color coordinates are kept together.

The difference \(L-L^{\rm cut}\) is supported at endpoints of
crossing hoppings in \(J\). There are 972 complete complex spinor-color
entries per cell, so its rank is at most \(972|J|\). Both the matrix
\(L(L^{\rm cut})^{-1}\) and its inverse have norm at most 25920.
All but at most \(972|J|\) of its algebraic eigenvalues equal one.
The positive oriented fine Pfaffian therefore obeys

\[
 \boxed{25920^{-486|J|}
 \le\frac{\mathcal W_f(U,m)}
          {\mathcal W_{f,G}(U_G,m)\mathcal W_{f,D}(U_D,m)}
 \le25920^{486|J|},\qquad |m|\le1/2592.}
 \tag{10}
\]

The Pfaffian orientations are the original ones divided by their
charge-matrix Pfaffians. The nonsingular accretive interpolation fixes
their common positive phase, so no unspecified determinant square root
is used. In particular a physical retained zero mode is harmless.

Comparing the complete bad block at \(U_D\) and identity has rank at
most \(972|D|\) and gives an additional factor
\(25920^{486|D|}\). Apply (10) both at the actual field and at the
all-identity field. The useful relative scalar comparison is

\[
 \boxed{
 \frac{\mathcal W_f(U,m)}{\mathcal W_f(1,m)}
 \le25920^{972|J|+486|D|}
            \frac{\mathcal W_{f,G}(U_G,m)}{\mathcal W_{f,G}(1,m)}.}
 \tag{11}
\]

This explicitly cancels the exterior vacuum determinant. It is not
an extensive upper bound on the full Pfaffian followed by an unrelated
extensive lower bound on the partition function.

## 5. The complete retained Gaussian and original source contacts

The actual and cut retained matrices are

\[
 D'=3-3QL^{-1}Q^\dagger,
 \qquad
 D'^{\rm cut}=3-3Q(L^{\rm cut})^{-1}Q^\dagger.
 \tag{12}
\]

The cut matrix is block diagonal on all retained cells. The proof of
the bound six in the earlier [coarse source note](../../stage35_20261124/quartic/coarse_source_bound.md)
uses the same cell accretivity and the inequality
\(\operatorname{Re}D_W(0)\ge0\), which remain valid for both complete
regional Dirichlet blocks. Hence both matrices in (12) have norm at
most six throughout the same mass interval.

The exact resolvent identity gives

\[
 D'-D'^{\rm cut}
 =3QL^{-1}(L-L^{\rm cut})(L^{\rm cut})^{-1}Q^\dagger.
 \tag{13}
\]

Its rank is at most \(972|J|\), its norm is at most 12, and its trace
norm is at most \(11664|J|\). The C10 exterior two-form estimate at
retained radius two consequently yields

\[
 \boxed{\left\|
 \exp\!\left[-\tfrac12\chi^TC(D'-D'^{\rm cut})\chi\right]
 \right\|_2\le e^{23328|J|}.}
 \tag{14}
\]

The exponential is the complete finite Grassmann polynomial. Its
constant coefficient is one. No physical Pfaffian division occurs,
and every higher-degree and zero-mode-saturation coefficient is kept.

All original fine source rows and their exact mean and contact
factors can be compared before and after the same cut. Both inverses
obey the original bounds
\(\|QL^{-1}\|\le72\) and \(\|L^{-1}\|\le2592\).
For the original weighted row budget
\(A_F=\sum_j\rho_j\sup_U\|F_j(U)\|_2\), the relative bordered
Gaussian adds at most
\(288\sqrt3 A_F+2592A_F^2\) to the exponent in (14).

Combining the actual scalar interface (10) and all source coefficients
therefore gives the explicit complete relative-density bound

\[
 \boxed{\|
       \text{full fine-integrated density / cut fine-integrated density}
       \|_{2,\rho}
 \le\exp\!\left[
 (486\log25920+23328)|J|
                +288\sqrt3 A_F+2592A_F^2\right].}
 \tag{15}
\]

Here the ratio means the positive scalar Pfaffian ratio times the
exact relative Gaussian polynomial, as in (10) and (14), with its
mean and contact differences. It is well defined at every retained
physical zero mode. It is an estimate on the displayed auxiliary
factorization of the unchanged complete density.

Within the bad retained block, comparison to its identity-field
Gaussian has rank at most \(12|D|\), hence costs at most
\(e^{288|D|}\) at radius two. Together with (11), this gives a full
local fermionic cost attached to the bad region and its collar, with
all complete reference Gaussians explicitly retained.

## 6. What this settles and the precise connected integration still needed

The bad gauge fields have an actual local compact energy cost by (6).
Their Gaussian vacuum ratio is local by (9). Their complete fine
Pfaffian, retained Majorana field and all original contact factors
have the local interface bounds (11) and (15). These conclusions
hold for every bad-cell geometry and have constants independent of
the exterior volume. They remove three concrete normalization losses
from a possible complete compact expansion.

They do **not** turn the cut good partition into a product over bad
components. Its full Gaussian covariance connects the good cells,
and the exact fermionic relative factor in (13) depends on both
complete regional inverses. A norm estimate on that factor is not
yet a norm estimate on its connected gauge integral.

The companion [nonlinear cut theorem](nonlinear_cut_partition.md) now
compares the *same* cut good scalar integrals, including their exact
Haar Jacobian and fine-Pfaffian interaction, to the complete nonlinear
good scalar reference. Its convexity interpolation supplies an explicit
collar cost and a full compact mixed-region scalar bound. It does not
yet supply the corresponding connected coefficient statement with every
source mark. That statement must expand the dependence on each union of bad
components into connected supports and bound, with one fixed positive
support weight and the original source radii, the rooted sum of those
complete relative activities. The Gaussian determinant factors in
(9) must be included there; the reference Gaussians in (14) must not
be pulled outside an integral on which they still depend.

The already proved all-source good-field theorem controls the case with no
arbitrary bad-region boundary. Applying its theorem to all cut good
domains with those exact boundary/source insertions requires that
additional support and normalization argument. Equation (15) alone
does not establish it. The explicit rough-exterior counterexample
forbids replacing it by a uniform conditional bad-event supremum.
The new positive reference at later depths also does not supply the
required all-compact later-depth fine-fermion gap or actual physical
output bounds. C12 remains partial.
