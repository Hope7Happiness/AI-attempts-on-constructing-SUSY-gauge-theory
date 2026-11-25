# A boundary-controlled Poincare estimate on actual native small-coarse-field fibers

**24 November 2026. Analytic result for independent scope review.**

This note treats the entire admissible fine gauge fiber over every
prescribed coarse field in a fixed small logarithm chart, with its actual
Haar density, native gauge action and
gapped fine Majorana heat weight. The admissible domain is not assumed
convex. The result holds on either native route separately, after one
common, volume-independent choice of sufficiently small admissibility
threshold and coupling.

The new estimate is

$$
\operatorname{Var}_{\mathrm{lift}} f
\le \frac{4g^2}{c_0}
       \mathbb E_{\mathrm{lift}}\|\nabla f\|^2.                 \tag{1}
$$

Here the positive number \(c_0\) is the constrained free gauge Hessian
bound in [vacuum_gauge_integral.md, Sections 1--2](../../../vacuum_gauge_integral.md).
The gradient differentiates all free forest-link logarithms, using the
full three-dimensional Pauli metric at each link. The expectation is
the normalized lifted law

$$
e^{-S_g/g^2}\mathcal W(L_f)\,\mathrm dH
$$

on the whole admissible fiber at those prescribed coarse links.
It is not the law obtained after
also integrating the retained physical Majorana field.

Equation (1) yields an upper variance bound for every complete retained
spinor, with no momentum or spin/color restriction. It does not establish
exponential decay between separated gauge responses. In particular,
this note alone does not close C07, C11 or C12.

## 1. Fixed parameter domain and analytic inputs

Use the depth-eight rooted forest already specified in the repository.
The forest links are identity. The last link of each coarse path is
the prescribed coarse link, with logarithm \(v_e\) in the specified
root frames. Require \(\sup_e|v_e|\le b_*\), where \(b_*>0\)
is fixed below. There are \(240V_c\) remaining group variables.
Write each as \(\exp u_e\), where \(u_e\) is an element of the full
adjoint Lie algebra.

Let \(\delta\) be the allowed norm of the principal logarithm of a
plaquette. This is only a reparametrization of the fundamental
admissibility threshold: with the project's Pauli metric,

$$
\|1-\exp u\|_{\mathrm{fund}}=2\sin(|u|/4).
$$

Thus a fundamental bound \(\varepsilon/2\) is equivalent, in the
small chart used here, to
\(\delta=4\arcsin(\varepsilon/4)\).
The forest-word bound with at most 190 plaquettes gives, at coarse
identity,

$$
|u_e|\le 4\arcsin(95\varepsilon/2)\le 380\delta.              \tag{2}
$$

The second inequality is used only when \(95\varepsilon/2\le1/2\);
it follows from \(\arcsin x\le2x\) on that interval.
For prescribed coarse logarithms it gives
\(\|1-\exp u_e\|\le95\varepsilon+b_*/2\), hence
\(|u_e|\le380\delta+2b_*\) under the same inner-chart margin.
Set \(K=400\) and require \(b_*\le\delta/2\).
Work in a larger chart in which \(|u_e|<K\delta\).
All admissible points have a strict margin to this chart boundary.
No further cutoff of the physical fiber is introduced.

The following constants are taken on one fixed reconstruction chart
before choosing the smaller \(\delta\).

1. The free constrained Hessian has lower bound \(c_0>0\).
2. The gauge Hessian has a volume-independent row sum bound \(M_2\).
   Its third derivative has a volume-independent rooted row sum bound
   \(M_3\).
3. The gapped heat logarithm has
   \[
   \sup_e|\partial_e\log\mathcal W(L_f)|\le A_1,\qquad
   \|\operatorname{Hess}\log\mathcal W(L_f)\|\le A_2.
   \tag{3}
   \]
4. The negative Hessian of the radial Haar log density has a first
   derivative bound \(H_1|u_e|\), on the same chart.

Each single-link derivative in these bounds is the complete Euclidean
Lie-algebra block norm. It is not a maximum over one scalar component.

These are actual coefficient bounds. Their dependence is independent
of the periods. Here is why the needed extensions of the existing
inputs are legitimate.

The gauge action is a sum of squared reconstructed curvature and
covariantly convolved plaquette expressions. Differentiating it three
times gives products of local reconstructed coefficients and kernels
with a fixed exponential spatial moment. A derivative of a parallel
transport contributes at most its path length times the local
coefficient bound. Three derivatives therefore introduce only a fixed
polynomial in path length. Its sum against the existing exponential
kernel is finite. Bounded overlap of the local reconstruction patches
then bounds every rooted sum. This proves \(M_2,M_3<\infty\) for the
actual nonlinear action, including the four-corner average. The four
corner terms share the same free Hessian; their derivative estimates
are the average of four estimates with the same constants.

For (3), the full fine heat estimate proved in
[the previous determinant contribution](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/full_native_determinant.md),
Sections 1--4, applies with the actual coarse-cell averaging map.
Its range is three fine cells. The inverse bound in fine units is
\(\|L_f^{-1}\|\le9600\), since
\(\|(3L_f)^{-1}\|\le3200\).
Thus the same local complex chart, differentiated heat subtraction and
separated second-response argument provide finite \(A_1,A_2\).
The heat subtraction is unchanged. The estimate concerns the complete
gapped factor, including its low link degrees.

Taylor's formula, the rooted third-derivative bound and the Schur
row/column estimate give, on the whole chart,

$$
\|\operatorname{Hess}_uS_g(u,v)-\operatorname{Hess}_uS_g(0,0)\|
\le M_3(K\delta+b_*).
\tag{4}
$$

Require \(M_3(K+1)\delta\le c_0/2\). Then
\(\operatorname{Hess}S_g\ge c_0/2\) on the complete chart.
Also \(\nabla S_g(0,0)=0\), so
\(\sup_e|\partial_e S_g(u,v)|\le M_2(K+1)\delta\).
All gradients from this point differentiate only the free coordinates
\(u\); the prescribed \(v\) is held fixed.

The Haar factor in these coordinates is, up to an irrelevant positive
constant per link,

$$
J(u_e)=\left(\frac{\sin(|u_e|/2)}{|u_e|/2}\right)^2.
\tag{5}
$$

Its negative logarithm is convex for \(0\le |u_e|<2\pi\).
For radius \(r>0\), its radial and tangential Hessian eigenvalues are

$$
\frac12\csc^2(r/2)-\frac2{r^2},
\qquad
\frac1r\left(\frac2r-\cot(r/2)\right);
\tag{6}
$$

both are positive and both have limit \(1/6\) at zero.
This proves the asserted local derivative bound \(H_1\) and
nonnegative Haar contribution to the Hessian.

Define the full effective potential in the logarithm chart by

$$
V(u)=\frac{S_g(u)}{g^2}
       -\log\mathcal W(L_f(u))
       -\sum_e\log J(u_e).
\tag{7}
$$

Equations (3)--(6) imply

$$
\operatorname{Hess}V\ge
\left(\frac{c_0}{2g^2}-A_2\right)\mathbf1,
\qquad
\sup_e|\partial_eV|
\le \frac{M_2(K+1)\delta}{g^2}+A_1+H_1K\delta.
\tag{8}
$$

The rest of the proof controls the boundary term that prevents (8)
alone from implying (1).

## 2. Plaquette faces and a quasilocal outward vector field

For a fine plaquette \(p\), let \(F_p(u)\) be the principal logarithm
of its ordered link product at the prescribed \(v\).
It depends on at most four free links;
write \(I_p\) for that set. Each free link belongs to at most six
fine plaquettes. Repeated appearances, if present after
periodization, are counted with their bounded multiplicity.

All derivatives of \(F_p\) through order two are bounded in the fixed
chart. There are constants \(B_v,B_1,B_2\), independent of the plaquette
and periods, for which

$$
\left|\sum_{e\in I_p}(\partial_eF_p)u_e-F_p\right|
\le B_v b_*+B_1[(K+1)\delta]^2,
\qquad
|\operatorname{Hess}F_p[w,w]|
\le B_2\sum_{e\in I_p}|w_e|^2.
\tag{9}
$$

The first inequality is the radial Taylor remainder, including
\(|F_p(0)|\le B_v b_*\). It keeps the complete noncommuting
plaquette product and every fixed last-link contribution.
At the origin \(u=0\), all plaquettes are admissible if
\(B_vb_*<\delta\).

Fix a large length \(L\), independent of volume. For a specified
plaquette \(p\) define the vector field

$$
(X_p(u))_e=e^{-\operatorname{dist}(e,p)/L}u_e.               \tag{10}
$$

Distance is the Euclidean periodic distance between link and plaquette
centers in fine units. All links of another plaquette \(q\) lie within
a fixed distance \(r_0\) of its center. Let \(B_3\) bound the sum of
the norms of its first link derivatives. Comparison of the exponential
weights on these links and (9) show that

$$
X_p\cdot\nabla \sqrt{|F_q|^2+s^2}
\ge e^{-\operatorname{dist}(p,q)/L}
\left[
\frac{|F_q|^2}{\sqrt{|F_q|^2+s^2}}
-B_v b_*-B_1(K+1)^2\delta^2
-B_3K\delta(e^{r_0/L}-1)
\right].
\tag{11}
$$

Choose \(L\) once so
\(B_3K(e^{r_0/L}-1)\le1/16\), then choose
\[
B_vb_*\le\delta/32,\qquad
B_1(K+1)^2\delta\le1/32.
\]
For \(s\le\delta/8\) and
\(\sqrt{|F_q|^2+s^2}\ge\delta/2\), the bracket in (11) is
at least \(\delta/4\).
For the remaining \(q\), it is bounded below by \(-\delta/8\).

The summability constant

$$
T_L=\sup_p\sum_e e^{-\operatorname{dist}(e,p)/L}<\infty
\tag{12}
$$

is independent of periods: periodization is bounded by the corresponding
sum on the infinite decorated lattice. The same statement holds for
\(T_{L/2}\).
Consequently

$$
\operatorname{div}X_p\le3T_L,\qquad
\|X_p\|^2\le K^2\delta^2T_{L/2}.
\tag{13}
$$

The spatial tail in (10) is essential. A sharp local cutoff would
produce uncontrolled signs at neighboring admissibility faces.

## 3. Smooth approximations control all corners together

Let \(P\) be the finite number of fine plaquettes and set

$$
h_{p,s}(u)=\sqrt{|F_p(u)|^2+s^2},
\quad
H_s(u)=s\log\sum_p e^{h_{p,s}(u)/s},
\quad
\Omega_s=\{u:\sup_e|u_e|<K\delta,\ H_s(u)<\delta\}.
\tag{14}
$$

The forest-word bound makes the chart restriction inactive on the
closure of these domains. It introduces no additional boundary.
These domains increase to the full admissible logarithm domain as
\(s\downarrow0\). They lie inside the original domain because
\(H_s\ge\max_p|F_p|\). The artificial smoothing parameter changes
no limiting physical measure.

On \(\partial\Omega_s\), let

$$
a_{p,s}=\frac{e^{h_{p,s}/s}}{\sum_qe^{h_{q,s}/s}}.
\tag{15}
$$

The maximum \(h_{p,s}\) is at least \(\delta-s\log P\).
For every fixed finite lattice, take \(s\) small enough that
\(s\log P\le\delta/4\) and
\[
P e^{-\delta/(4s)}
\le \frac1{100}\min_{p,q}
       e^{-\operatorname{dist}(p,q)/L}.
\]
Equations (11) and (15) then give, for every \(p\),

$$
X_p\cdot\nabla H_s\ge\frac{\delta}{8}a_{p,s}>0.
\tag{16}
$$

To see the uniform factor, split the sum in (15) into
\(h_{q,s}\ge\delta/2\) and its complement. Every term in the first
set contributes at least
\(\delta e^{-\operatorname{dist}(p,q)/L}/4\) times its weight.
The total weight in the second set is at most
\(P e^{-\delta/(4s)}\); its possible negative contribution is
at most \(\delta/8\) times that quantity. Half of the positive
contribution absorbs all the negative terms. If \(p\) is in the first
set, its own term gives (16). If it is in the second, its individual
weight is smaller than the remaining positive contribution by the same
displayed smallness condition.

The choice of \(s\) can depend on the finite volume. The constants
in (16) and in all estimates after taking \(s\downarrow0\) do not.
The vector \(u\) itself has positive pairing with \(\nabla H_s\)
on the boundary by the same argument without the exponential weights.
Thus \(\Omega_s\) has a smooth boundary, contains the origin, and is
star-shaped: on each radial line every boundary crossing is outward.
In particular it is connected.

Let \(n_s\) be the outward unit normal. The Hessian of \(H_s\) is
the weighted sum of the Hessians of \(h_{p,s}\), plus a positive
covariance matrix divided by \(s\). In the Hessian of \(h_{p,s}\),
the term quadratic in \(\partial F_p\) is positive; the remaining
term is bounded below by (9). Hence the second fundamental form
of \(\partial\Omega_s\), with the convention positive for a sphere,
obeys

$$
\mathrm{II}_s(w,w)
\ge
-B_2\sum_p
\frac{a_{p,s}}{|\nabla H_s|}
             \sum_{e\in I_p}|w_e|^2
\ge
-\frac{8B_2}{\delta}
\sum_p(X_p\cdot n_s)\sum_{e\in I_p}|w_e|^2.
\tag{17}
$$

This bound is valid for every tangent vector \(w\), and the last
right-hand side also makes sense for arbitrary vector fields.
It is the step that retains all corners without assuming convexity.

## 4. The boundary trace bound has no dimension factor

Normalize \(e^{-V}\) on \(\Omega_s\), denoting its probability by
\(\mu_s\). For a smooth vector field \(w\), the divergence theorem gives

$$
\begin{aligned}
&\int_{\partial\Omega_s}
(X_p\cdot n_s)\sum_{e\in I_p}|w_e|^2
 \frac{e^{-V}}{\int_{\Omega_s}e^{-V}}\,\mathrm d\sigma
\\
&=
\mathbb E_{\mu_s}\left[
(\operatorname{div}X_p-X_p\cdot\nabla V)
 \sum_{e\in I_p}|w_e|^2
 +2\sum_{e\in I_p}w_e\cdot (X_p\cdot\nabla)w_e
\right].
\end{aligned}                                                     \tag{18}
$$

Use (8), (12) and (13), and write
\[
\eta=\frac{1}{12B_2}.
\]
If \(B_2=0\), there is no negative boundary term and this section
can be omitted. For \(B_2>0\), Young's inequality in the last
term of (18), multiplied by \(8/\delta\), gives

$$
\frac{16}{\delta}|w_e|\,|X_p|\,|\nabla w_e|
\le \eta|\nabla w_e|^2+
\frac{64K^2T_{L/2}}{\eta}|w_e|^2.
\tag{19}
$$

Each \(e\) occurs in at most six \(I_p\). Therefore the negative
part of the integrated boundary form is bounded by

$$
\frac12\mathbb E_{\mu_s}|\nabla w|^2
+\left(B_0(\delta)+\frac{B_4\delta}{g^2}\right)
       \mathbb E_{\mu_s}|w|^2,                                \tag{20}
$$

where the following finite constants suffice:

$$
\begin{aligned}
B_0(\delta)
&=6B_2\left[
\frac{24T_L}{\delta}
+8KA_1T_L+8K^2H_1T_L\delta
+\frac{64K^2T_{L/2}}{\eta}
\right],\\
B_4&=48B_2M_2K(K+1)T_L.
\end{aligned}                                                  \tag{21}
$$

Every number in (21) is independent of \(V_c\) and \(s\).
In particular the divergence in (18) is the summable local
divergence in (13), not the dimension \(720V_c\).

Impose the additional common parameter conditions

$$
B_4\delta\le\frac{c_0}{8},
\qquad
g^2[A_2+B_0(\delta)]\le\frac{c_0}{8}.                         \tag{22}
$$

Together with the earlier chart and Taylor conditions, these define
a nonempty fixed range of positive \(\delta\) and positive \(g\).
Choose the admissibility threshold once in the intersection of this
range and the earlier native reconstruction/gap ranges. Keep it fixed
at every volume. No pointwise field deletion follows from this choice.

## 5. Poincare inequality on the entire prescribed admissible fiber

For a smooth scalar function \(v\) with
\(\partial_{n_s}v=0\), integration by parts gives the weighted
Reilly identity

$$
\begin{aligned}
\mathbb E_{\mu_s}
\left|-\Delta v+\nabla V\cdot\nabla v\right|^2
={}&
\mathbb E_{\mu_s}|\nabla^2v|^2
+\mathbb E_{\mu_s}
 [\nabla v\cdot(\operatorname{Hess}V)\nabla v]\\
&+\int_{\partial\Omega_s}
 \mathrm{II}_s(\nabla v,\nabla v)
 \frac{e^{-V}}{\int_{\Omega_s}e^{-V}}\,\mathrm d\sigma .
\end{aligned}                                                 \tag{23}
$$

For the sign and boundary convention see
[Kolesnikov and Milman, arXiv:1310.2526](https://arxiv.org/abs/1310.2526).
Equation (23) also follows directly by differentiating
\(\partial_{n_s}v=0\) tangentially and integrating the two Euclidean
derivatives in the interior Bochner identity.
No convex-boundary conclusion from that reference is being imported.

Apply (20) to \(w=\nabla v\), then use (8) and (22).
The result is

$$
\mathbb E_{\mu_s}
\left|-\Delta v+\nabla V\cdot\nabla v\right|^2
\ge
\frac12\mathbb E_{\mu_s}|\nabla^2v|^2
+\frac{c_0}{4g^2}\mathbb E_{\mu_s}|\nabla v|^2.               \tag{24}
$$

On the bounded connected smooth domain \(\Omega_s\), the first
nonzero Neumann eigenvalue of the weighted scalar Laplacian is
at least \(c_0/(4g^2)\): insert an eigenfunction in (24) and use
its Dirichlet-form identity. The spectral decomposition then gives
\[
\operatorname{Var}_{\mu_s}f
\le \frac{4g^2}{c_0}\mathbb E_{\mu_s}|\nabla f|^2.
\]
The integrands are continuous and bounded on the closure of the
fixed finite-dimensional chart. Letting \(s\downarrow0\) proves
(1) for smooth \(f\); the Sobolev extension follows by density.
This is an estimate for the whole physical admissibility domain.

## 6. A full-spinor consequence for the actual induced quadratic term

The two-ended gapped resolvent argument supplies constants
\(M_D,\beta>0\), independent of volume, with

$$
\|\partial_e D_{xy}\|_{\mathrm{HS}(\mathfrak{su}(2))}
\le
M_D e^{-\beta[\operatorname{dist}(x,e)+\operatorname{dist}(y,e)]}.
\tag{25}
$$

The norm on the left sums the complete three Lie-algebra derivative
directions and is an operator norm on the full spin/color fibers.
It therefore hides no omitted field. It follows by differentiating
the exact formula \(D=2-4B(3L_f)^{-1}B^\dagger\); every differentiated
factor has fixed local support, while the two neighboring inverses
have exponential off-diagonal bounds. The nonlinear averaging
derivatives are included.

Let \(T_\beta\) denote a common upper bound for the sums of
\(e^{-\beta\operatorname{dist}}\) between sites and free-link centers
on the periodic lattices, obtained from their infinite-lattice sums.
Two Schur sums in (25) give, for every complete retained spinor \(w\),

$$
\sum_e\|\partial_e D\,w\|^2
\le M_D^2T_{2\beta}T_\beta^2\|w\|^2.
\tag{26}
$$

Apply (1) to each real and imaginary output coordinate of \(Dw\)
and sum. Writing \(\bar D=\mathbb E_{\mathrm{lift}}D\), obtain

$$
\boxed{
\mathbb E_{\mathrm{lift}}\|(D-\bar D)w\|^2
\le
\frac{4g^2M_D^2T_{2\beta}T_\beta^2}{c_0}\|w\|^2 .
}
\tag{27}
$$

Equivalently, because the exact Ginsparg--Wilson relation holds at
every fine field,

$$
0\preceq
\bar D+\bar D^\dagger-\bar D^\dagger\bar D
\preceq
\frac{4g^2M_D^2T_{2\beta}T_\beta^2}{c_0}\mathbf1.
\tag{28}
$$

This strengthens the earlier upper estimate, which tested constant
input spinors with an additional coarse mean-energy condition, to every
retained spinor on every prescribed coarse field satisfying the displayed
supremum bound. It is at finite positive coupling on each full lifted
fiber. No coarse mean-energy hypothesis and no fixed-volume small-coupling
limit is used.

The complete fourth-degree action coefficient is still

$$
-\frac18\mathbb E_{\mathrm{lift}}
\left[\{\chi^TC(D-\bar D)\chi\}^2\right].
\tag{29}
$$

Equation (28) bounds its indicated axial contraction, not its full
rooted four-site kernel. Equation (1) also bounds each specified
complete source coefficient through its actual gradient. It supplies
no uniform summable estimate as the insertion number grows.

## 7. Remaining gate and a boundary obstruction to a premature claim

A scalar Poincare estimate yields

$$
|\operatorname{Cov}_{\mathrm{lift}}(f,h)|
\le\frac{4g^2}{c_0}
\left(\mathbb E|\nabla f|^2\right)^{1/2}
\left(\mathbb E|\nabla h|^2\right)^{1/2},
\tag{30}
$$

which contains no separation factor.
It cannot be summed over the distance between two separated Dirac
response pairs to close C07.

The usual weighted one-form resolvent shortcut requires care here.
On an admissibility face, an absolute one-form satisfies \(n\cdot w=0\).
Multiplying its link entries by unequal positive spatial weights
need not preserve that condition. The normal involves all links
of the plaquette. Consequently the weighted conjugation changes
the operator domain, even though the bulk Hessian has exponential
matrix decay. A bound for the bulk commutator alone is insufficient.

To obtain the desired rooted quartic estimate one still needs a
weighted boundary-form or reflected-flow argument with constants
uniform in volume. To close C11, one additionally needs the actual
all-degree local source norm after exact critical Gaussian
extraction, and compatibility with each reblocked gauge reference.
To close C12, one must control general coarse fields and topological
and rough configurations under that same source norm. The present
small-coarse-field fiber is topologically trivial because the complete fine
bundle is in one small forest chart; it is not the full coarse
background ensemble.

The admissibility and coupling constants are defined by the actual
local reconstruction constants. No numerical value for those analytic
constants is asserted. Certifying a fixed preselected numerical
threshold requires checking (4), (11) and (22) for that value.
The construction-family statement instead chooses one common
sufficiently small threshold once, as permitted in the existing
vacuum-fiber theorem.
