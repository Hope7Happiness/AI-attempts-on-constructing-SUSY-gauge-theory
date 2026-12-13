# Two divergent Wilson defect contacts with a clover-weighted equation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the E07 and E12 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

The [one-surplus decomposition by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7676701308)
leaves a local pair from the point-split cubic together
with all five linear terms. Here we compute the complete
coefficient for a gauge-invariant equation test with no
other insertions. This includes **both signs** on the
full mass cap. The projected coefficient already requires
contacts through second derivatives of the spacetime test.

## 1. A fixed physical test

Use [the original defect (1)–(5), (8)–(9)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
**1562c0e1fdadac919f4fa5e91f5d79759179b694**
and [the Wilson current (1)–(21)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
On that physical sequence use
$a_n=(36\cdot3^n)^{-1}$, $N=36\cdot3^{2n}$,
$g_N^2=1/\log N$, $\beta=4\log N$, now throughout
$|m|\le1/2592$. Write $a=a_n$, $g=g_N$ in the calculation.
Keep the normalized signed thermal expectation
$\langle\cdot\rangle_m$, full periodic gauge and spatial
spin, antiperiodic spin time, and negative Majorana exponent
with charge division by $\operatorname{Pf}(C)$.

Fix a plane $p=(i,j)$, $i<j$. Use the full four-leaf
clover $F_p$ with components $F_p^r$ in the original
generators $-{\rm i}\sigma_r/2$ for the Pauli matrices
$\sigma_r$. Take the four-spinor equation row

$$
       O_p(y)=\sum_{r\ {\rm adjoint\ colors}}
                       F_p^r(y)(D_W(m)\lambda)^r(y).
$$

Its coefficients are uniformly bounded on compact links.
There is just one equation, so the prescribed exponential
of equation–equation contacts contributes its constant.
For the **entire** spinor defect $B$ of the cited (1) put

$$
 \begin{aligned}
   A_p(z)&=\langle B(x)O_p(x+z)^T\rangle_m C,\\
   b_p(z)&=\tfrac14\operatorname{tr}\big[
                            (\gamma^{ij})^\dagger A_p(z)\big],
               \qquad \gamma^{ij}=[\gamma_i,\gamma_j]/2 .
 \end{aligned}
$$

Here $C$ on the right is the spin charge matrix. Use
short displacements $z$ with the original spin signs on
lifts. Put the thermal seam outside the fixed physical
support and its collar. Translation makes these coefficients
independent of $x$. All statements about support below
are on the torus with the stated lift for a neighbor.

For $\Phi$ a smooth compact test of two physical four-vectors,
the projected physical coefficient, in defect-first order, is

$$
 \mathcal B_p(\Phi)=\frac a g
           \sum_{x,y\ {\rm sites}}\Phi(ax,ay)b_p(y-x) .
$$

Indeed the factors are $a^{-1/2}/g$ for the defect and
$a^{3/2}$ for the equation. The trace above is a fixed
linear combination of full output and source tests.
The factor $1/4$ averages the four spin components.
Use the [original clover variance (1)](../joint65_20261211/signed_clover_contact_dec12.md)
**f566f9ef90c558fc077c7107b8b479861d59cf65**
for the name and integral of $\kappa$. Uniformly in $m$,

$$
 \boxed{\begin{aligned}
  \frac{a^3}{g}\mathcal B_p(\Phi)
     &=\left(\tfrac34+m\kappa\right)
            \int_{\mathbb R^4}\Phi(X,X)\,d^4X+o(1),\\
  \frac a g\mathcal B_p\!\left(|Y-X|^2\Phi(X,Y)\right)
     &=-\left(4\kappa-\tfrac34\right)
            \int_{\mathbb R^4}\Phi(X,X)\,d^4X+o(1).
 \end{aligned}}                                                       \tag{1}
$$

In the second test $|Y-X|$ is Euclidean length.
Both coefficients have magnitude bounded away from zero.
The second test and all its first derivatives vanish
on the diagonal. Thus no contact of order at most one
supported on the diagonal can give bounded readings
on this family.

## 2. Exact support and the spin trace

The ordered contact identity from
[the Wilson equation calculation (3)–(6)](wilson_equation_distributions_dec07.md)
**3e30c28545f76b2563ca8681e35fe39fafca7275**
implies at fixed links, for a linear slot on the left,

$$
 \langle\lambda_i^r(x)(D_W\lambda)_j^s(y)\rangle_{\rm undivided}
        =\mathbf1_{\{x=y\}}\delta_{rs}(C^{-1})_{ij}
                           \operatorname{Pf}(C D_W)/\operatorname{Pf}(C).
$$

Here the two subscripts are spin components, $\delta_{rs}$
is the given orthonormal color metric, and the Pfaffian
uses all coordinates. Reversing the two slots gives the
minus from Grassmann order and transposes the skew charge
inverse. For the cubic in its original order and equation
last, pairing that equation with slot $j=1,2,3$ leaves
the two other slots in their order with signs $+,-,+$.
These are polynomial identities on singular fields as
well, by continuation from invertible mass. Consequently
$A_p(z)$ is supported on

$$
           z=0,\quad z=\pm\hat\mu\quad(\mu\ {\rm axes}),
$$

where $\hat\mu$ is the positive unit step. The cubic
uses only the two sites of each differentiated link
and the center. No ordinary propagator connects $x$
to an unrestricted $y$.

By (10) and (19) of the original current calculation
the entire linear part of $B$ is

$$
    -\sum_{\nu,r\ {\rm axes,\ colors}}\gamma^\nu E_\nu^r\lambda^r
    +\sum_{r\ {\rm colors}}\gamma(F^r)(D_W\lambda)^r
    -\sum_{\mu\ {\rm axes}}\partial_\mu^c S_\mu ,
$$

where $E_\nu$ is the original endpoint-averaged force.
In the spin trace the force and current divergence give
zero. Each has odd Clifford degree after pairing with the
equation and multiplying on the right by $C$.
The one-gamma part of each Wilson hop vanishes there
for the same reason. In fact conjugation by chirality
negates each odd term and fixes the testing bivector.
For the six ordered planes
$\operatorname{tr}[(\gamma^{ij})^\dagger\gamma^{kl}]/4$
is one for the same plane, zero for the other five.
Thus the **exact** linear contribution is

$$
 \begin{aligned}
    b_p^{\rm lin}(0)&=(4+m)
                 \left\langle\|F_p(x)\|^2\right\rangle_m,\\
    b_p^{\rm lin}(\pm\hat\mu)&=-\tfrac12
     \left\langle F_p(x)\cdot(T_\mu^{\pm1}F_p)(x)\right\rangle_m .
 \end{aligned}                                                       \tag{2}
$$

Here the dot uses the same color metric and the shifts
carry the actual adjoint links. There is no fermionic
seam on the displayed local chart. This calculation
keeps the Wilson term, the full product, Bianchi and
force remainders and the original scalar mass.

## 3. Integrated coefficients on the full cap

Use [the signed spacetime limit (1)](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**.
It applies on **all** the present periods, to fixed
gauge-invariant patch polynomials in $\lambda$, links
and $\sqrt\beta(U_f-1)$ with bounded time width.
For a face quaternion $U_f=q_0 1-{\rm i}\boldsymbol q\cdot
\boldsymbol\sigma$, $F_p^r/g$ is the mean of the four
oriented $\sqrt\beta\,q_r$ at their common base.
The force divided by $g$ is also a bounded-coefficient
polynomial in the scaled face differences and links,
since the constant term in each differentiated trace
vanishes. Pairing one slot in the cubic leaves the
factor $g^2/4$, the clover at the equation and an
ordered two-gluino coefficient with a fixed number
of link entries. Their full contractions are invariant.
After extracting $g^3$ the limiting free rule gives
zero because it contains one centered face field
independent of the free fermions. Hence

$$
  \max_z\|A_p(z)\|\le C g^2,\qquad
  \max_z|b_p(z)-b_p^{\rm lin}(z)|=o(g^3).                             \tag{3}
$$

The first bound also uses the two scaled gauge factors
in every linear term. This argument sums the three
ordered cubic pairings at the actual links. It uses
no pointwise positivity or estimate on an unsigned
history at negative mass.

For $k\in[-\pi,\pi]^4$ let $s_\mu=\sin(k_\mu/2)$
and $c_\mu=\cos(k_\mu/2)$. Use the one-plane
Fourier multiplier and its coefficient

$$
  W_p(k)=c_i^2c_j^2
          \frac{s_i^2+s_j^2}{\sum_{\mu\ {\rm axes}}s_\mu^2},
  \qquad K_p(z)=3\int_{[-\pi,\pi]^4}
                 W_p(k)\cos(k\cdot z)\frac{d^4 k}{(2\pi)^4}.
$$

Indeed the diagonal of the linear curl projection
in plane $p$ is the fraction displayed here at every
nonzero periodic momentum. The four-leaf average has
symbol $c_i c_j$ using face centers. At zero momentum
the curl vanishes. The bounded integrand has just the
isolated origin to omit in the Riemann sums. The
signed spacetime limit applied to (2) gives

$$
  g^{-2}b_p(0)=(4+m)\kappa+o(1),\qquad
  g^{-2}b_p(\pm\hat\mu)=-K_p(\hat\mu)/2+o(1),\qquad
                      \kappa=K_p(0).
$$

In the sum over the nine displacements one has exactly

$$
 \begin{aligned}
  4\kappa-\sum_{\mu\ {\rm axes}}K_p(\hat\mu)
     &=6\int_{[-\pi,\pi]^4}
         c_i^2 c_j^2(s_i^2+s_j^2)\frac{d^4 k}{(2\pi)^4}\\
     &=6\left(\tfrac18\cdot\tfrac12+\tfrac12\cdot\tfrac18\right)
        =\tfrac34 .
 \end{aligned}                                                       \tag{4}
$$

The first line uses $1-\cos k_\mu=2s_\mu^2$.
For completeness the upper bound $\kappa\le3/4$
uses a fraction at most one. Under the product
integration weight $4c_i^2c_j^2$ of mass one, put
$X=s_i^2+s_j^2$ and $Y$ equal to the other two squared
sines summed. Then $\mathbb E X=1/2$,
$\mathbb E X^2=3/8$, $\mathbb E Y=1$ and $X,Y$
are independent. Cauchy–Schwarz gives

$$
    \kappa\ge\frac34\,\frac{(\mathbb E X)^2}{\mathbb E[X(X+Y)]}
       =\frac3{14},\qquad 4\kappa-\tfrac34\ge\tfrac3{28}.
$$

In particular $\tfrac34+m\kappa\ge(3/4)(1-1/2592)$.
For the first test in (1) sum (2)–(4) on the lifted
neighbors, replacing $\Phi(ax,a(x+z))$ by $\Phi(ax,ax)$
at cost $O_\Phi(a)$ after rescaling. For the second
test only the neighbors occur, each with the exact
factor $a^2$. The ordinary four-dimensional Riemann
sums give (1).

## 4. The complete matrix remainder after the collision moments

For the $4$ by $4$ matrix version replace $b_p$ by
$A_p$ in the definition of $\mathcal B_p$. Its difference
from

$$
 \frac{a}{g}\sum_{x\ {\rm sites}}\sum_{z\ {\rm nine\ offsets}} A_p(z)
 \left[\Phi(ax,ax)
       +a\,z\cdot\partial_Y\Phi(ax,ax)
       +\frac{a^2}{2}(z\cdot\partial_Y)^2\Phi(ax,ax)\right]           \tag{5}
$$

has norm at most $C_\Phi g$. Indeed the third derivative
remainder is at most $C_\Phi a^3$, there are at most
$C_\Phi a^{-4}$ sites, and (3) gives the stated power.
In particular if the three displayed orders vanish
on the diagonal, the **original** full coefficient tends
to zero. The moments in (5) are of the actual integrated
coefficients. Their leading free limits alone need not
give this remainder upon subtraction.

This identifies required contact orders for this
equation test. It does not prescribe a common mixing
of the physical currents or modify the source polynomial.
No obstruction to an allowed renormalized Ward identity
is inferred from the divergent bare readings.

[Exact checks](check_wilson_clover_equation_dec13.py)
test the ordered signs, all Clifford projections,
trigonometric averages and the two physical powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
