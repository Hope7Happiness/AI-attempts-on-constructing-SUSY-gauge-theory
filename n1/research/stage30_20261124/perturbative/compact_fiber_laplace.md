# The first stationary coefficient of the actual compact fiber

This is a fixed-volume theorem about the specified physical
three-to-one integral. It keeps its complete Majorana source
polynomial and the original heat normalization. It supplies an
actual-integral bridge for the one-loop calculation; it does not
supply a volume-uniform weak-coupling expansion.

## 1. Domain and variables

Fix a finite periodic lattice with \(V_c\) coarse sites. Use the
root-identity forest of `../../../vacuum_gauge_integral.md` and fix
the last fine link on every coarse edge to the prescribed coarse
link. There are \(240V_c\) remaining group variables and
\(720V_c\) real logarithm coordinates. Write their complete list as
\(u\), and the prescribed coarse logarithms as \(v\). These are
coordinates on a Haar fiber, not a reduction of the physical field
content. The forest gauge transformations integrate to one.

The admissible fiber in these coordinates will be denoted
\(\mathcal D(v)\). At \(v=0\), the short-word estimate puts every
point of its closure in a fixed logarithm chart. Choose the original
admissibility threshold with the strict chart margin used in the
vacuum-fiber proof. In this paragraph only, all constants may depend
on this fixed finite lattice.

The four-corner action is real analytic on a neighborhood of this
chart. At the identity its constrained Hessian is positive definite,
and its coercivity on the whole admissible vacuum fiber follows from
one quarter of the original-action lower bound. In particular its
only global minimum there is \(u=0\).

There is a neighborhood of \(v=0\), possibly depending on the
finite lattice, in which the actual fiber action has a unique global
minimum \(u_*(v)\), lying strictly inside \(\mathcal D(v)\), and
with positive definite Hessian there.

**Proof.** The implicit-function theorem applied to the constrained
gradient gives a unique smooth stationary point in a fixed small
Euclidean ball around zero and a positive Hessian on that ball,
after decreasing it. The closure of the rest of the vacuum fiber
is compact, and coercivity gives a strictly positive action gap
there. The short-word bound and the strict reconstruction margin
put all nearby fibers in one compact larger chart. Continuity of
the action in \((u,v)\) preserves half the action gap away from the
small ball for sufficiently small \(v\). The local stationary point
is admissible because the identity has a strict plaquette margin.
The action at it tends to zero. Thus no point outside the ball can
be a global minimum. Strict convexity within the ball gives
uniqueness. No convexity of the full hard admissibility domain is
assumed.

Write the Hessian in the free coordinates at this minimum as
\(H_{\rm fiber}(v)\). The original gauge action, rather than a
continuum Yang–Mills surrogate, determines this matrix.

## 2. Complete amplitude and the exact leading coefficient

Let \(J_{\rm Haar}(u)\) be the full product Haar density in these
coordinates, with its fixed normalization. For a free link with
Pauli logarithm length \(r\), its nonconstant factor is
\((\sin(r/2)/(r/2))^2\), with value one at zero.

Retain every coarse spinor \(\chi\), and any fixed finite collection
of the original fine source rows, with their ordered odd source
parameters denoted collectively by \(\eta\). The source amplitude
is the actual lifted Gaussian expression of
`../../../physical_gluino_block.md`: it has the original factor
\(\mathcal W(L_f)\), the quadratic exponential in \(\chi\), and
the full source mean and covariance exponent in \(\eta\). In
particular it includes every conditional contraction and every
uncontracted mean term. Call this full even polynomial, including
\(J_{\rm Haar}\), \(A(u,v;\chi,\eta)\). The constant term at zero
sources is

\[
 A(u,v;0,0)=J_{\rm Haar}(u)\mathcal W(L_f(u,v))>0.
\]

The fixed orientation factor \(\operatorname{Pf}(2C)^{-1}\) is
carried outside every displayed fiber integral. There is **no extra
physical site Pfaffian** inside this amplitude: that Pfaffian is
produced by the subsequent integration of the retained spinors.

The full lifted inverse is gapped throughout the admissible
configuration space. Consequently every coefficient of \(A\) is
smooth on the compact chart and bounded there, together with each
fixed finite number of derivatives. The heat-factor derivatives
follow either by its subtracted proper-time formula or by the
gapped response bounds in the existing determinant proof. Smooth
physical source rows are inserted before these derivatives.

For each coefficient, and jointly in the finite Grassmann algebra,

\[
\begin{aligned}
 &\int_{\mathcal D(v)} e^{-S_g(u,v)/g^2}
                   A(u,v;\chi,\eta)\,\mathrm du\\
 &\quad =
 e^{-S_g(u_*,v)/g^2}(2\pi g^2)^{360V_c}
 \left\{\frac{A(u_*,v;\chi,\eta)}
                 {\sqrt{\det H_{\rm fiber}(v)}}
       +g^2 R_{V_c,v}(g;\chi,\eta)\right\},            \tag{10}
\end{aligned}
\]

where the coefficient norm of \(R_{V_c,v}\) stays bounded as
\(g\downarrow0\). This holds uniformly on a compact subset of
the just-established neighborhood of \(v=0\).

**Proof.** Insert a smooth cutoff supported in the interior ball
around the minimum and equal to one on a smaller ball. Outside
this ball the action gap proved in Section 1 bounds every
coefficient by a constant times
\(\exp[-(S_g(u_*,v)+c)/g^2]\). On the inner ball set
\(u=u_*+g w\). The action divided by \(g^2\) equals its minimum
divided by \(g^2\), plus \(w^T H_{\rm fiber}w/2\), plus a cubic
term multiplied by \(g\) and bounded fourth-order remainder.
The amplitude has the ordinary first-order Taylor term in \(g w\).
The terms linear in \(g\) are odd in \(w\); integration against
the complete centered Gaussian gives zero. A smaller fixed ball
has a positive quadratic lower bound, so the Taylor remainders
are dominated by Gaussian moments. The outer Gaussian tail is
exponentially small. This proves (10), with a bound on every
coefficient and hence on the finite coefficient norm. The
finite-volume constants are not suppressed in the notation.

The argument applies to coefficients with saturated topological
or accidental zero modes because it uses only the gapped lifted
inverse and the polynomial amplitude. It never divides by a
physical massless Pfaffian. All sectors actually present on the
fiber are included in the integral.

## 3. The actual one-loop gauge term and its invariance

At zero sources the leading coefficient is positive. Taking its
negative logarithm and omitting only the background-independent
normalization gives the gauge term

\[
 \frac{S_g(u_*,v)}{g^2}
 +\frac12\log\det H_{\rm fiber}(v)
 -\log J_{\rm Haar}(u_*)
 -\log\mathcal W(L_f(u_*,v))
 +g^2\,r_{V_c,v}(g),                                \tag{11}
\]

where \(r_{V_c,v}\) is bounded at fixed volume. The displayed
source polynomial at leading order is the complete fine-source
Gaussian evaluated at \(u_*\), with the retained spinor action
\(\chi^TCD(u_*,v)\chi/2\). The logarithm of its perturbation is
well defined as a finite nilpotent algebra expansion; every
generated higher degree is retained in the remainder.

The combination of the Hessian and Haar terms is essential.
Under a smooth change from coordinates \(u\) to coordinates
\(z\), let the derivative \(\partial u/\partial z\) at the
minimum be \(T\). Because the gradient vanishes on the fiber,
the Hessian becomes \(T^T H_{\rm fiber}T\), while the density
becomes \(J_{\rm Haar}|\det T|\). Thus

\[
 \frac12\log\det(T^T H_{\rm fiber}T)
 -\log(J_{\rm Haar}|\det T|)
 =\frac12\log\det H_{\rm fiber}-\log J_{\rm Haar}. \tag{12}
\]

Replacing the Hessian by the continuum stationary-block Hessian,
or omitting the Haar term in forest coordinates, changes the
finite matching coefficient and is not justified by (10).

## 4. Gaussian composition with the actual coarse variables

For a full stationary background, use the exact local coordinates
\((v,u)\) of the Haar disintegration. If a background source is
introduced, transform it in these same coordinates and include its
second derivatives. Write the full Hessian in this coordinate split
with blocks \(H_{vv},H_{vu},H_{uv},H_{uu}\). Ordinary elimination
of the fine Gaussian gives

\[
 \det H
 =\det H_{uu}\,
   \det\bigl(H_{vv}-H_{vu}H_{uu}^{-1}H_{uv}\bigr).  \tag{13}
\]

The term in parentheses is the Hessian of the actual stationary
coarse action. The Jacobians obey (12); gauge-orbit coordinates
and their constraint determinants obey the same change-of-variables
identity. Consequently integrating the fine and coarse Gaussians
successively gives the same one-loop background response as
integrating them together. This statement includes the fine
determinant and the actual conditional coordinate map.

For the Majorana variables, finite antisymmetric elimination and
the heat-factor identity give the corresponding complete product
\(\mathcal W(L_f)\operatorname{Pf}(CD)/\operatorname{Pf}(2C)\).
All source borders transform by the same Gaussian identities.
This is the bridge used in `compact_one_loop.md`; it does not
identify the coarse stationary action with the original bare action.

## 5. Additional full four-field result at prescribed small backgrounds

Let the expectation be the normalized **lifted** conditional law
at \(\chi=0\), retaining \(\mathcal W(L_f)\). For a fixed coarse
field in the neighborhood of Section 1, its exact fourth
logarithmic coefficient obeys

\[
 \lim_{g\downarrow0}\frac{S_4}{g^2}
 =-\frac18\sum_{e,e'}(H_{\rm fiber}^{-1})_{ee'}
 (\chi^TC\,\partial_e D(u_*,v)\chi)
 (\chi^TC\,\partial_{e'}D(u_*,v)\chi).              \tag{14}
\]

Indeed the exact coefficient is minus one eighth of the lifted
covariance of the two complete quadratic forms. Equation (10)
shows that the rescaled fine fluctuations converge with all
fixed polynomial moments to the centered Gaussian of covariance
\(H_{\rm fiber}^{-1}\). The first derivative of \(D\) determines
its centered fluctuation to leading order; all quadratic mean
terms cancel in the covariance. The derivatives of the Haar and
heat amplitudes affect only the next order. Thus (14) keeps every
spin, color and position channel. At the vacuum it reduces to the
existing leading kernel theorem. It still does not prove C07:
no volume-uniform finite-coupling remainder or complementary
coarse-background bound is claimed here.
