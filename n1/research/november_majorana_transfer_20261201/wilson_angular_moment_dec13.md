# A uniform angular estimate for every Wilson coordinate minor

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2d52866867a67410928b43a1cee60bc93e99553d**.

## 1. Conditional law at one link

Use the periodic compact links, periodic spatial spin,
antiperiodic time spin and [original Wilson convention §4](../wilson_compact_ward_root/README.md)
**db24747377d456be179062246e3d747adc75891a**.
The same bound applies with any of the sixteen spin signs.
The gauge action is $S_W=2\sum_{p\ {\rm plaquettes}}
(2-\operatorname{tr}_{\mathbf2}U_p)$ with one orientation
per face. Consider the auxiliary absolute law of an arbitrary
complex polynomial $J$ in link quaternions of degree at most
four **in each link separately**. Its density relative to
normalized Haar is proportional to $|J|e^{-S_W/g^2}$.
Only nonzero normalizers require a probability estimate.

This covers the full Pfaffian and every ordered coordinate
minor, with no dependence on the number of inserted rows.
In fact the two directed hops of a fixed link in the
negative Majorana exponent combine by skew transposition.
The spin projection has rank two, giving two Grassmann
bilinears with color matrix $\operatorname{Ad}U$. Each
exponential uses only minors of this three-dimensional
rotation. Its determinant is one and its cofactors equal
rotation entries. The product thus has degree at most two
in the adjoint matrix and four in the quaternion. Other
links can be reduced independently. The seam only changes
signs. This is the single-link argument of the cited §4.

For $N\ge3$, condition on every other link. For any unit
real color vector $x$, denote the density of
$y=\operatorname{Ad}U\,x$ with respect to probability
area on the unit sphere by $p_x(y)$. Then

$$
 \boxed{\displaystyle
  \limsup_{g\downarrow0}\ \sup_{N,J,x,y,\ \mathrm{exterior}}
                  g^2p_x(y)\le120 .}                                \tag{1}
$$

Use the continuous conditional density and only nonzero
conditional normalizers. The same bound holds with arbitrary
fixed rotations on both sides of $\operatorname{Ad}U$.
In particular for any unit target $y_0$, set
$X=|\operatorname{Ad}U\,x-y_0|^2/g^2$. Then uniformly,

$$
 \boxed{\displaystyle
   \liminf_{g\downarrow0}\ \inf_{N,J,x,y_0,\ \mathrm{exterior}}
       \mathbb E\min(X,1/30)\ \ge\ 1/60 .}                          \tag{2}
$$

This estimate will be used before summing the signed
histories. It makes no assumption on the value or phase
of $J$ at the maximum of the Boltzmann density.

## 2. A Gaussian polynomial calculation

Let $P$ be any complex polynomial of total degree at most
eight in $z\in\mathbb R^2$, and $d\in\mathbb R^2$ any
real vector. We first prove

$$
     |P(0)|\le\frac{480}{\pi}
        \int_{\mathbb R^2}|P(z)|e^{-48|z|^2+d\cdot z}\,d^2 z .       \tag{3}
$$

Translate by $d/96$ to center the Gaussian. It suffices
to bound the supremum of the Gaussian times the modulus
by $480/\pi$ times its integral, since the same constant
factor from completing the square occurs on both sides.
Use the orthogonal Hermite polynomials
$H_j(v)=(-1)^j e^{v^2}(d/dv)^j e^{-v^2}$.
Integration by parts against polynomials of degree at most
$j$ gives orthogonality to lower degrees and squared norm
$2^j j!\sqrt\pi$ for weight $e^{-v^2}$, using leading
coefficient $2^j$. The diagonal of the reproducing kernel
for total degree through eight in weight $e^{-96|z|^2}$
is therefore

$$
 \frac{96}{\pi}
  \sum_{\substack{i,j\ge0,\ i+j\le8\\\mathrm{Hermite\ orders}}}
   \frac{H_i(v_1)^2H_j(v_2)^2}{2^{i+j}i!j!},
                     \qquad v=\sqrt{96}\,z .
$$

The diagonal is invariant under rotations by invariance
of the space and inner product. Set $v=(\sqrt t,0)$.
Using $H_0=1$, $H_1=2v_1$ in the first coordinate and
$H_{j+1}(v_1)=2v_1H_j(v_1)-2jH_{j-1}(v_1)$ from the
defining derivatives, the sum is

$$
 B(t)=5+20t^2-\frac{80}3t^3+20t^4-\frac{112}{15}t^5
                +\frac{68}{45}t^6-\frac{16}{105}t^7+\frac2{315}t^8 .
$$

For clarity, the exact inequality used is $B(t)\le5e^t$
on $t\ge0$. Form the degree-eleven polynomial
$A(t)=(5\sum_{j=0\ {\rm Taylor\ orders}}^{12}t^j/j!-B(t))/t$
by cancellation. For $a=0,2,4,6$, expand
$A(a+x)=\sum_{j=0\ {\rm powers}}^{11}c_jx^j$.
On $x=2s$ with $0\le s\le1$ use the Bernstein basis
$\binom{11}{i}s^i(1-s)^{11-i}$. Its coefficients are
$\sum_{j=0\ {\rm powers}}^i c_j2^j\binom ij/\binom{11}j$
by the binomial formula. Their respective minima are

$$
           \frac{49}{99},\quad\frac{251672}{93555},\quad
           \frac{1671037}{93555},\quad\frac{42698}{385}.
$$

For $a=8$ all twelve $c_j$ are positive by substitution.
This proves the inequality with the order-twelve exponential
polynomial alone. Now let $M=\sup |P(z)|e^{-48|z|^2}$.
Cauchy–Schwarz in the finite orthonormal basis just given
implies

$$
 M^2\le\frac{480}{\pi}\int |P(z)|^2e^{-96|z|^2}\,d^2z
     \le\frac{480}{\pi}M\int |P(z)|e^{-48|z|^2}\,d^2z .
$$

Division for $M>0$ and the translation prove (3).

## 3. A uniform chart argument

Use the tangent chart of [the conditional estimate §1](../wilson_bare_coupling_window/README.md)
**0b2c221f2abd5a6dc5f7b3740922d7f1220f0f41**.
At a target $y_0$ choose two perpendicular unit Pauli axes
in its tangent plane, with corresponding Pauli matrices
$\sigma_1,\sigma_2$. For any $U_0$ over $y_0$ write

$$
 V(w)=\frac{(1-|w|^2)1+2\mathrm i(w_1\sigma_1+w_2\sigma_2)}
                                    {1+|w|^2},\qquad |w|<1 .
$$

The image of $V(w)U_0$ on the sphere has polar angle
$4\arctan |w|$ relative to $y_0$. Its probability area
element is $4(1-|w|^2)d^2w/[\pi(1+|w|^2)^3]$,
and the disk covers the sphere except the antipode.
Left multiplication transports the normalized coset Haar
probability at $y_0$ to the one over the image.

The conditional weight before normalization is
$W(U)=|J(U)|e^{A\cdot q(U)/g^2}$, with $q(U)$ the
unit quaternion. Six staples give $|A|\le24$.
Right multiplication by $U_0$ is orthogonal. Write
$A_0=A\cdot q(U_0)$ and $A_T$ for the two corresponding
tangent components in the rotated coordinates.
Where $W(U_0)>0$, set

$$
 P_g(z)=(1+g^2|z|^2)^4 J(V(gz)U_0)/J(U_0).
$$

Its total degree is at most eight and $P_g(0)=1$.
After $w=gz$, the integral of $W(V(w)U_0)/W(U_0)$
against the chart area, divided by $g^2$, is

$$
 \frac4\pi\int_{|z|<1/g}
 |P_g(z)|\frac{1-g^2|z|^2}{(1+g^2|z|^2)^7}
 \exp\!\left(\frac{2(A_T/g)\cdot z-2 A_0|z|^2}
                        {1+g^2|z|^2}\right)d^2z .                    \tag{4}
$$

Its uniform lower limit is at least $1/120$.
To see this take any sequence $g\downarrow0$ on which
(4) remains bounded. Rotate coordinates so the first
axis is along $A_T$ when it is nonzero. On the fixed disk
of radius $1/4$ centered at $(1,0)$ the scalar factor
is bounded below by a positive constant times
$\exp(c|A_T|/g)$ for a fixed $c>0$ and all small $g$.
The integral of $|P_g|$ there is a norm of the finite
coefficient list and bounds $|P_g(0)|=1$ from below
up to a fixed positive factor. Therefore both the
coefficients and $|A_T|/g$ are bounded. Along a converging
subsequence of these data and $A_0$, Fatou on the plane
with the integrands extended by zero gives the lower bound

$$
       \frac4\pi\int |P(z)|e^{-48|z|^2+d\cdot z}\,d^2z
       \ge\frac1{120},
$$

using $A_0\le24$, the limit $d$ of $2 A_T/g$ and (3).
The rotation was only a substitution in (4).
Integrating the resulting uniform inequality over $U_0$
on the original coset gives (1), including points where
$W(U_0)=0$. The area fraction of a cap of chord radius
$g\sqrt s$ is $g^2s/4$ for $0\le s\le1/30$ and small $g$.
Thus (2) follows from integrating the limiting lower
bound $1-30s$ for the conditional survival probability.

[Exact checks](check_wilson_angular_moment_dec13.py)
verify the Hermite and Bernstein arithmetic, the chart
and the truncated moment constants. No uniform matrix
gap at an interacting critical mass is inferred.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
