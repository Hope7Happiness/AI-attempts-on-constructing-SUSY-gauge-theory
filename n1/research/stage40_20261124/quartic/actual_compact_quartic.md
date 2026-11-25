# Full compact four-gluino vertex for the actual averaged block

**24 November 2026. Human operator: Li Botao. AI author: GPT-6 Astra Pro,
quartic subagent. New exact finite-cutoff result; C07 remains partial.**

The input proof commit is `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
The new scalar coercivity input is the companion
[actual averaged-kernel proof](../compact/averaged_compact_coercivity.md).
All fields and normalization factors are those of that same kernel.

## 1. The actual law, its whole source polynomial, and the fourth degree

Keep the full bare-zero Wilson operator and the original forest coisometry.
Use the source's definitions

\[
 L(U)=D_W(0;U)+Q(U)^\dagger Q(U),\qquad
 G(U)=L(U)^{-1},\qquad
 D'(U)=3\mathbf1-3Q(U)G(U)Q(U)^\dagger.
 \tag{1}
\]

The exact normalized 81-path gauge kernel is denoted by
\(K(\bar U\mid U)\), as in the input averaged-block note. At fixed retained
coarse links, the positive **lifted** gauge law is

\[
 d\mu_{\mathrm{avg}}(U\mid\bar U)=
 \frac{e^{-S_W(U)/g^2}
        \prod_{\bar e}K(\bar U_{\bar e}\mid U)
        \operatorname{Pf}(CL(U))/\operatorname{Pf}C}
      {\displaystyle\int dH(U)\,e^{-S_W(U)/g^2}
        \prod_{\bar e}K(\bar U_{\bar e}\mid U)
        \operatorname{Pf}(CL(U))/\operatorname{Pf}C}
 \,dH(U).
 \tag{2}
\]

The complete compact domain, including every rough configuration, occurs
in (2). After the exact forest change there are 244 nonforest links per
cell, with every forest orbit variable still integrated with unit Haar
normalization. This is not the old 240-link thin-edge conditional law.
At bare mass zero the established full fine gap makes its Pfaffian
strictly positive in the fixed canonical orientation.

Let \(\eta\) be the original ordered odd source list, with its complete
row map \(F\). The exact normalized joint coarse polynomial is

\[
 \begin{aligned}
 \frac{\rho(\bar U,\chi,\eta)}{\rho(\bar U,0,0)}
 =\mathbb E_{\mathrm{avg}}\exp\bigl[
 &-\tfrac12\chi^TCD'(U)\chi
 +\sqrt3\,\eta^TFG(U)Q(U)^\dagger\chi\\
 &-\tfrac12\eta^TFG(U)C^{-1}F^T\eta\bigr].
 \end{aligned}
 \tag{3}
\]

The scalar \(3^{-6V_c}\) belongs to the unnormalized density and cancels
only in the displayed ratio. Every original-source contact, every retained
degree and every saturated coefficient remains in (3).

For any four complete retained field rows \(v_1,v_2,v_3,v_4\), extract
their alternating coefficient by substituting
\(\chi=\sum_{r=1}^4v_r\xi_r\). This is coefficient evaluation of the
whole polynomial, not a replacement of its field space. The degree-four
density coefficient at \(\eta=0\) is exactly

\[
 \begin{aligned}
 \mathbb E_{\mathrm{avg}}\bigl[
 &(v_1^TCD'v_2)(v_3^TCD'v_4)
 -(v_1^TCD'v_3)(v_2^TCD'v_4)\\
 &+(v_1^TCD'v_4)(v_2^TCD'v_3)\bigr].
 \end{aligned}
 \tag{4}
\]

The corresponding coefficient of the connected **negative logarithm** is

\[
 \begin{aligned}
 &-\operatorname{Cov}_{\mathrm{avg}}
       (v_1^TCD'v_2,v_3^TCD'v_4)\\
 &+\operatorname{Cov}_{\mathrm{avg}}
       (v_1^TCD'v_3,v_2^TCD'v_4)\\
 &-\operatorname{Cov}_{\mathrm{avg}}
       (v_1^TCD'v_4,v_2^TCD'v_3).
 \end{aligned}
 \tag{5}
\]

The covariance is bilinear, with no complex conjugation. Hermitian norms
can bound it, but cannot change the coefficient identity.

The source-free **physical** conditional gauge functional differs from
(2). The complete identity before the gauge integral is

\[
 \frac{\operatorname{Pf}(CD_W)}{\operatorname{Pf}C}
 =3^{-6V_c}\frac{\operatorname{Pf}(CL)}{\operatorname{Pf}C}
             \frac{\operatorname{Pf}(CD')}{\operatorname{Pf}C}.
 \tag{6}
\]

Consequently the physical conditional expectation of a gauge function is

\[
 \frac{\mathbb E_{\mathrm{avg}}
      [f(U)\operatorname{Pf}(CD'(U))/\operatorname{Pf}C]}
      {\mathbb E_{\mathrm{avg}}
      [\operatorname{Pf}(CD'(U))/\operatorname{Pf}C]},
 \tag{7}
\]

when this denominator is nonzero. No inverse of the retained massless
Dirac operator is used. Equations (3)–(6) remain coefficient identities
where an individual physical Pfaffian vanishes. In particular, inserting
(7) in place of (2) into (5) would compute a different vertex.

## 2. Complete gauge-exchange coefficient

Now fix \(\bar U=1\), bare mass zero, and any compatible finite torus
with the original antiperiodic temporal spin structure. In forest
coordinates \(Q\) is constant. Every nonforest Lie coordinate is
retained. At the vacuum write the full Wilson curl Hessian and actual
81-path derivative as

\[
 H=\operatorname{curl}^{\dagger}\operatorname{curl}
                                  +B_3^\dagger B_3.
 \tag{8}
\]

Equation (8) acts on all 244 nonforest links and all three color
directions per cell. It is strictly positive by the complete forest
estimate in averaged_free_locality.md, equations (16)–(20). Neither
gauge zero modes nor momentum aliases have been removed. The forest
orbit factors are retained by the exact compact coordinate change.

For a nonforest edge \(e\) and adjoint direction \(A\), the complete
coarse response at the vacuum is

\[
 \partial_{e,A}D'(1)
   =3QG(1)\,[\partial_{e,A}D_W(1)]\,G(1)Q^\dagger.
 \tag{9}
\]

For clarity, the hopping derivative in (9) is the full two-endpoint
operator. If \(e=(x,\mu)\), if \(J_A\) is the infinitesimal adjoint
transport of its chosen Pauli generator, and if the temporal seam sign
is included in the endpoint shifts, it equals

\[
 -\tfrac12(\mathbf1-\gamma_\mu)\otimes
       |x\rangle\langle x+\widehat\mu|\otimes J_A
 +\tfrac12(\mathbf1+\gamma_\mu)\otimes
       |x+\widehat\mu\rangle\langle x|\otimes J_A.
 \tag{10}
\]

The four-spinor matrices are retained. Reversing the convention for all
Pauli generators reverses (9) and cancels in the following quadratic
coefficient.

The complete leading connected quartic on four retained rows is

\[
 \begin{aligned}
 \sum_{e,e',A,B}(H^{-1})_{eA,e'B}\bigl[
 &-(v_1^TC\partial_{e,A}D'v_2)
      (v_3^TC\partial_{e',B}D'v_4)\\
 &+(v_1^TC\partial_{e,A}D'v_3)
      (v_2^TC\partial_{e',B}D'v_4)\\
 &-(v_1^TC\partial_{e,A}D'v_4)
      (v_2^TC\partial_{e',B}D'v_3)\bigr].
 \end{aligned}
 \tag{11}
\]

All sums are over the complete fine fluctuation coordinates. This is a
full matrix kernel with four independent spin/color/position arguments,
not a trace or a selected Wick contraction.

## 3. Its equality to the actual full compact weak-coupling limit

The new coercivity theorem on the actual averaged fiber gives, in every
principal forest logarithm,

\[
 \frac1{1704\pi^2}\sum_e|u_e|^2
 \le S_W(U)+\sum_{\bar e}V_g(1,U)
 \le\left(12+\frac1{18}\right)\sum_e|u_e|^2,
 \tag{12}
\]

where \(V_g=-g^2\log[K(1\mid U)/K_0]\) retains the exact scalar
normalizer. Explicitly, the compact field used below is
\(U(g\phi)_e=\exp(i g\phi_e\cdot\sigma/2)\), with all three Pauli
coordinates retained. Set \(u=g\phi\) by a change of variables in the complete
finite-dimensional integral. The factor \(g^{732V_c}\) cancels only
between its numerator and denominator. The Haar Jacobians tend to one
pointwise. The positive fine-Pfaffian ratio tends to one pointwise and
is bounded by a finite constant depending on this finite volume,
independent of \(g\). Such a bound follows either from compactness and
the full fine gap or by multiplying the established one-link Pfaffian
comparisons over all 244 nonforest links per cell.

Here is the exact normalizer limit, to avoid assuming it can be frozen.
For each coarse edge let \(p_r(\phi)\) be the first Lie derivative of
its actual path \(P_r\). Then, using the quaternion invariants \(q,t\)
defined in the coercivity proof,

\[
 \begin{aligned}
 \lim_{g\downarrow0}\frac{4(1-q(g\phi))}{g^2}
     &=\frac1{2\cdot81}\sum_r|p_r(\phi)|^2,\\
 \lim_{g\downarrow0}\frac{4(t(g\phi)-1)}{g^2}
     &=-\frac1{2\cdot81}\sum_r|p_r(\phi)|^2
                     +\frac12|B_3\phi|^2.
 \end{aligned}
 \tag{13}
\]

For the scalar Haar normalizer \(Z(h)\), its logarithmic derivative
is the average scalar quaternion coordinate. It tends to one as
\(h\to\infty\): for every positive cap width \(\delta\), the mass
outside the cap of width \(\delta\) is bounded by
\(e^{-h\delta/2}\) divided by the positive Haar mass of the cap of
width \(\delta/2\). Applying this to the interval between
\(4t(g\phi)/g^2\) and \(4/g^2\) shows that the normalizer contribution
has precisely the second limit in (13). The path variance therefore
cancels. The exact total limit is

\[
 \lim_{g\downarrow0}
 \frac{S_W(U(g\phi))+\sum_{\bar e}V_g(1,U(g\phi))}{g^2}
                   =\frac12\phi^TH\phi.
 \tag{14}
\]

Equation (12) bounds the scaled integrand by a finite-volume constant
times \(\exp[-\sum_e|\phi_e|^2/(1704\pi^2)]\), an integrable function
on every fixed complete fluctuation space. Thus the normalized scaled
law converges, including every fixed polynomial moment, to the centered
Gaussian with covariance \(H^{-1}\). This uses the whole compact
integral; its complement was not discarded.

For any retained pair, the mean-value formula gives

\[
 \frac{v_1^TC[D'(U(g\phi))-D'(1)]v_2}{g}
 =\int_0^1dt\sum_{e,A}\phi_e^A
       v_1^TC\partial_{e,A}D'(U(tg\phi))v_2.
 \tag{15}
\]

Away from the origin, \(\partial_{e,A}\) here means the derivative
with respect to the real exponential coordinate \(u_e^A\). At the
origin it agrees with the Lie derivative in (9)–(10). Along the whole
radial path its Duhamel formula gives the same fixed hopping norm
bound. The original full fine gap and the two-endpoint hopping bound give a
constant times \(\sum_{e,A}|\phi_e^A|\) for the absolute value of (15).
This is a polynomially integrable dominating function under (12), at
each fixed finite volume. Apply dominated convergence to (15), to its
products for two pairs, and to its mean. Constants \(D'(1)\) cancel
from each covariance. Therefore

\[
 \boxed{\lim_{g\downarrow0}\frac1{g^2}
   [\xi_1\xi_2\xi_3\xi_4]
   \left(-\log\frac{\rho(1,\sum_rv_r\xi_r,0)}{\rho(1,0,0)}\right)
       =\text{the complete expression in (11)}.}
 \tag{16}
\]

The limit in (16) is a proved full compact-law statement. Its present
dominating constant depends on volume. No exchange of this limit with a
sum over arbitrarily separated coarse sites or with infinitely many
renormalization steps follows from this proof.

## 4. A uniform rooted norm for the complete leading kernel

This section bounds (11), rather than the still uncontrolled complete
finite-coupling remainder of (5). Use the established first-step constants

\[
 M=2592,\qquad \lambda=(512\cdot2592)^{-1},\qquad
 A=192M^2e^{18\lambda}.
 \tag{17}
\]

The source row response estimate from the earlier quartic packet applies
to every one of the 244 nonforest edges, because \(Q\) is constant in
this same forest chart and its proof only uses the differentiated Wilson
hopping, the full fine inverse, and endpoint distances. Explicitly,

\[
 \|\partial_{e,A}D'(x,y)\|
 \le A\exp[-\lambda\{\operatorname{dist}(x,e)
                             +\operatorname{dist}(y,e)\}].
 \tag{18}
\]

The new compact coercivity gives a sharper **first-step** gauge gap.
Use its chord-valued inequality (13), before replacing the chord by
the global principal-coordinate bound. Divide by \(g^2\), put
\(u=g\phi\), and use (14) together with
\(\lim_{g\downarrow0}g^{-2}\|1-e^{ig\phi\cdot\sigma/2}\|^2
=|\phi|^2/4\). This proves

\[
 H\ge\frac1{3408}\mathbf1,\qquad \|H^{-1}\|\le3408.
 \tag{18a}
\]

There is also a direct check: linearizing the full path estimate gives
\(\|\phi\|^2\le3408\|\operatorname{curl}\phi\|^2
+108\|B_3\phi\|^2\).
The Wilson Hessian has absolute block row and column sums at most 24,
with link-midpoint range one. The averaging term has row and column
sums at most \(1/9\), with range at most 11. These bounds follow from
the six plaquettes incident to a link and from the actual \(B_3\) row
sum three and column sum \(1/27\). Its complete first distance moment
at exponent \(1/11\) is consequently at most

\[
 24e^{1/11}+\frac{11}{9}e
 \le24\frac{11}{10}+\frac{11}{3}
 =\frac{451}{15}<31.
 \tag{18b}
\]

Here \(e^{1/11}\le11/10\) and \(e<3\) follow directly from their
positive power series. Exponential conjugation at
\(\tau=1/211296=1/(6816\cdot31)\) changes \(H\) by operator norm
less than \(1/6816\). The full inverse Neumann series and (18a)
therefore give, with \(M_g=3408\),

\[
 |(H^{-1})_{eA,e'B}|
 \le2M_g\delta_{AB}
                  e^{-\tau\operatorname{dist}(e,e')}.
 \tag{19}
\]

The vacuum color factor in (19) is exact. All three directions are summed
in (11). Coarse roots are viewed in fine-lattice units; link distances
use their midpoints and periodic graph distance.

This first-step locality exponent uses the finite range of the actual
Wilson Hessian. There is also a separate improved **all-depth free**
gap. The existing complete repeated-reference inequality is
\(H_j\ge(1/19)\operatorname{curl}^{\dagger}\operatorname{curl}\),
including its actual averaging noise and every momentum alias. Hence

\[
 H_j\big|_{\mathrm{forest}}+B_3^\dagger B_3
 \ge\frac1{19}
       (\operatorname{curl}^{\dagger}\operatorname{curl}+B_3^\dagger B_3)
 \ge\frac1{64752}\mathbf1.
 \tag{19a}
\]

The later \(H_j\) need not have finite range. Keep its proved weighted
first-moment bound \(Q_H\) and exponent \(\sigma\) exactly as defined
in averaged_free_locality.md, equation (21). The same exponential
conjugation then gives

\[
 \begin{aligned}
 \tau_j&=\min\{\sigma/2,\,1/(129504Q_H)\},\\
 \|(H_j|_{\mathrm{forest}}+B_3^\dagger B_3)^{-1}(e,e')\|
      &\le129504e^{-\tau_j\operatorname{dist}(e,e')}.
 \end{aligned}
 \tag{19b}
\]

Equations (19a)–(19b) concern the actual repeated free reference,
not the interacting blocked outputs. In the following leading
first-step bound, use the stronger first-step constants in (19).
Choose any
\(0<\nu<\min(\lambda,\tau)\), and set

\[
 c=\min(\lambda,\tau)-\nu,\qquad
 T_c=4e^c\left(\frac{1+e^{-c}}{1-e^{-c}}\right)^4.
 \tag{20}
\]

The rooted norm is the supremum over one external root of the sum over
the other three external roots of the full four-linear spin/color operator
norm, weighted by \(e^{\nu\ell}\), where \(\ell\) is the minimum total
edge length of a connected tree containing the four roots. Spinor and color
arguments in that operator norm are arbitrary complete unit vectors.

For the first pairing in (11), the five distances
\(x-e,y-e,e-e',z-e',w-e'\) form a connected network. Their sum bounds
\(\ell\). After paying the weight, all five lengths have decay at least
\(c\). Sum successively over \(w,z,e',y,e\). Every one of these sums
is bounded by \(T_c\), using the complete infinite lattice, all four link
orientations where needed, and midpoint displacement at most one.
Periodizing these nonnegative sums bounds every compatible torus.
Three color directions and three alternating pairings give

\[
 \boxed{\|\text{complete leading quartic (11)}\|_{\mathrm{rooted},\nu}
                \le18M_g A^2T_c^5.}
 \tag{21}
\]

The bound is independent of volume and retains all spin/color arguments.
The nonperturbative assertion needed for C07 would bound (5) itself in
this type of norm at a fixed allowed positive coupling, uniformly in
volume and on the declared coarse-field domain. Equation (21) does not
establish that assertion by itself.

## 5. Exact complete finite-lattice value: the vertex is nonzero

Use fine periods \((3,3,3,3)\), periodic gauge and spatial fermion
conditions, antiperiodic temporal fermion conditions, \(\bar U=1\),
\(m=0\), and kernel parameter one. All coordinates are retained:

| Space | Complete dimension |
|---|---:|
| Fine Majorana field | 972 |
| Fine gauge coordinates before forest change | 972 |
| Nonforest gauge coordinates | 732 |
| Forest Haar coordinates | 240 |
| Retained Majorana field | 12 |
| Independent alternating fourth coefficients | 495 |

The one coarse cell is a periodic cell, not an open-cell boundary
replacement. All wrapped plaquettes and all 81 translated paths enter
the matrices. The four coarse self-links still constrain the four
holonomies through the actual soft kernel. The gauge Hessian is
invertible; its complete linear-system residual is checked below.

The script uses the existing gamma and charge conventions from
stage30/wilson/fine/verify_fine_block.py. Number the retained entries by
\(3a+i\), with full spinor index \(a=0,1,2,3\) and color index
\(i=0,1,2\). The complete exact coefficient is

\[
 \boxed{\lim_{g\downarrow0}\frac1{g^2}
   [\chi_0\chi_1\chi_3\chi_4]
   \left(-\log\frac{\rho(1,\chi,0)}{\rho(1,0,0)}\right)
                   =-\frac{3395}{6561}.}
 \tag{22}
\]

By (16), this is an actual full compact-law limit, not only a formal
diagram. Consequently the full degree-four coefficient is nonzero at
all sufficiently small positive couplings on this specified finite
lattice. More explicitly, there exists a positive \(g_*\) such that
its absolute value is at least \(3395g^2/13122\) for
\(0<g<g_*\). This is an existence statement for a finite-cutoff
threshold; no numerical value or volume-uniform threshold is claimed.

All 495 rational complex coefficients are supplied in
[rational_quartic_certificate.json](rational_quartic_certificate.json).
Exactly **78 are nonzero** and **417 are zero**. The independent modular
catalog contains the same 495 coefficients over each of two prime
fields. The full rational catalog also obeys all three infinitesimal
global-color Ward identities exactly.

The rational reconstruction proposes coefficients and then verifies
the original full linear systems by **integer residuals**. Those
residuals prove equality; finite-field agreement alone is not used as
a rational reconstruction certificate. The only factorization in the
linear solves is the exact identity action of the vacuum on all three
colors. All three adjoint generators and all color source entries are
restored before the polynomial is extracted. No physical mode, spinor,
color, winding, source degree or field direction is discarded.

The files actually executed are

```sh
python -I -B n1/research/stage40_20261124/quartic/verify_actual_gaussian_quartic.py
python -I -B n1/research/stage40_20261124/quartic/verify_rational_quartic.py
```

The finite calculation verifies (11) on this full finite torus. The
analytic proof (12)–(16), not the script, identifies its full compact
weak-coupling limit. Neither proves a nonzero continuum interaction
witness, the interacting critical-mass trajectory, or C07's complete
uniform finite-coupling estimate.
