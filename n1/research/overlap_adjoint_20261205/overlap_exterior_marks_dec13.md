# The massless exterior norm and the location of a physical mass insertion

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8841cf324f9c797b953dd56893a973d2abd99705**.
The [local norm identity](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7664509275)
and [joint diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7664513617)
are due to Li Botao and ChatGPT GPT-6.2. We derive that identity,
extend it to transported rows and compute the matrix measuring
the fraction of a homogeneous coefficient seen by those rows.

## 1. A scalar test in the original doubled integral

The November [Safe.polar_square, Safe.polar_star and WilsonFrame.overlap, gw](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86** give a self-adjoint
involution on the full safe kernel, by spectral calculus on
the nonzero spectrum. Its product with chirality is unitary.
Use [the original adjoint extension and orientation](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**. The admissible
collar supplies $H^2\ge1/2$. Keep the untwisted thermal torus,
periodic space, antiperiodic gluino time, all twelve coordinates
at each site, and the positive Berezin exponent. At every field
the complete half overlap satisfies

$$
 D+D^\dagger=2D^\dagger D,\qquad
 D^\dagger=\mathrm{chir}\, D\,\mathrm{chir},\qquad D^TC=CD,
 \qquad C=-\mathrm{spinJ}\,\mathrm{chir}.
$$

Use $\psi=\lambda+\chi$ from the [doubled integral (1)](local_mass_spurion_full_sources.md)
**f147a4b3a61fe622be2d04e432dcf75577bb3149**, including division
by $\operatorname{Pf}(-C)$ in its auxiliary integral.
Write $p(M)$ for the undivided insertion of
$\exp(\psi^TCM\psi/2)$ in this massless integral at fixed
links. We evaluate it on real symmetric matrices $M$ on
site and color, acting as identity on spin. This includes
a scalar profile on sites. Other arguments below just extract
coefficients of the original fields. Keep $\operatorname{Pf}C=1$
on the full lattice. For $0\le M<1$, auxiliary completion gives

$$
 \begin{aligned}
 p(M)&=\operatorname{Pf}\!\left(C[M+(1-M)^{1/2}D(1-M)^{1/2}]\right),\\
 p(M)^2&=\det[D+(1-D)M].
 \end{aligned}                                                        \tag{1}
$$

Indeed diagonalize $M$ by a real orthogonal change on site
and color, the same for all spins. Its full determinant is
one. The auxiliary completion gives the additive matrix
$D+M(1-M)^{-1}$ and factor $\det(1-M)^{1/2}$. Multiplying
this matrix on the **right** by $1-M$ proves the second
line. Both the insertion polynomial and its square extend
to all arguments without using this inverse.

In any such orthogonal frame give each of the individual
four-spin blocks a variable $m_y$. Every coefficient of
$p(M)$ is nonnegative. To check this beyond the site case
of [the local comparison (1)–(2)](../joint65_20261211/overlap_local_response_cofactors.md)
**84b901ab0536b80e091ff1554ab64572811b7535**, take $0<e<1$
and $D_e=e+(1-e)D$. Its Hermitian part is at least $e$
and $K_e=D_e^{-1}-1$ is accretive since

$$
 \operatorname{Re}D_e-D_e^\dagger D_e=e(1-e)(1-D^\dagger D)\ge0 .
$$

$K_e$ has the same charge and chirality relations as $D$.
At positive diagonal $M$ the reciprocal formula is

$$
 \frac{p(e1+(1-e)M)}{p(e1)}=
  \left(\prod_{y\ {\rm blocks}}m_y^2\right)
  \frac{\operatorname{Pf}[C(K_e+M^{-1})]}{\operatorname{Pf}C}.         \tag{2}
$$

Squaring uses (1) and $1+K_e M=(K_e+M^{-1})M$.
The sign is fixed at $M$ tending uniformly to zero and by
strict accretivity of $K_e+M^{-1}$. Expand the numerator
in independent additive variables on the two charge pairs
of each block. A chosen collection of pairs leaves on the
complement the Pfaffian of its principal charge times the
corresponding compression of $K_e$, divided by the
complementary charge Pfaffian. The sign follows by
putting entire pairs together in numerator and denominator.
The complement is invariant under $C$ and chirality.
Add $s1$ there with $s>0$. The compressed determinant
is real by chirality, positive by continuation from large
$s$ and invertibility. The normalized Pfaffian is its
positive root by the same continuation. Let $s$ decrease
to zero. All coefficients are thus nonnegative, including
after matching the two variables and reversing powers
in (2). Now take $e$ to zero coefficient by coefficient.

The homogeneous polynomial $p(m1)$ is even by the original
[quartet factorization](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27** and the untwisted
index condition $4\mid\dim\ker D$ in
[the chiral constraints](../joint65_20261211/overlap_current_hierarchy_dec12_second.md)
**8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a**.
Nonnegativity kills every odd total degree even with the
variables independent.

## 2. Coefficientwise exterior identity

Let $Q$ be a real coisometry on site and color acting
trivially on spin, so $QQ^T=1$. It may depend on the whole
gauge field. Take $M$ diagonal on its output, with the four
spin variables equal in each block, possibly grouping
blocks by site. For a subset $J$ of output coordinates
in inherited order let $I_J^Q$ be the undivided coefficient
of the corresponding ordered product of $Q\psi$, at zero
mass. Its empty value is $p_0=p(0)$. Let $n_y(J)$ count
coordinates carrying variable $m_y$. Then

$$
 \boxed{\displaystyle
 \sum_{\substack{J\ {\rm coordinate\ subsets}\\|J|\ {\rm even}}}
       |I_J^Q|^2\prod_{y\ {\rm blocks}}m_y^{n_y(J)}
                 =p(Q^TMQ)^2 .}                                     \tag{3}
$$

To see this first take $D$ invertible and nonnegative
variables. Put $K=D^{-1}-1$. The circle gives
$K^\dagger=-K$. The raw source quadratic $D^{-1}C^{-1}$
and the auxiliary quadratic $-C^{-1}$ give $KC^{-1}$.
Up to the source-order sign, the weighted coefficients
are $p_0$ times the principal Pfaffians of the skew matrix
$A=BC^{-1}$ on the output, where

$$
                 B=M^{1/2}QKQ^TM^{1/2}.
$$

For completeness, choose a unit vector $v$ of maximal
eigenvalue $s^2>0$ for $AA^\dagger$. Then
$w=A\overline v/s$ is unit and orthogonal to $v$ by
skewness, and $A\overline w=-sv$. Thus a unitary
congruence splits off a skew pair of amplitude $s$.
Iterating, the exterior exponential of the two-form has
squared norm $\prod_{i\ {\rm pairs}}(1+s_i^2)$ in the
orthonormal exterior basis. Each exterior power of the
basis change is unitary. Its coefficients in the original
basis are precisely the Pfaffians, so the left side is

$$
 |p_0|^2\det(1+A^\dagger A)^{1/2}
   =|p_0|^2|\det(1+B)|
   =|p_0|^2|\det(1+KQ^TMQ)|.
$$

Here $C$ is unitary and $B^\dagger=-B$. The last equality
exchanges the two factors in a rectangular product.
Equation (1) gives (3). For a singular $D$ take
$D_\theta=(1+e^{i\theta}(2D-1))/2$ at real angles avoiding
the finitely many singular phases. The circle and charge
relations persist. The calculation gives the squared
**modulus** on the right. Return to zero angle using
continuity of undivided Berezin polynomials. The original
real polynomial is nonnegative by §1. This proves (3)
even on every saturated component.

If $p_\alpha^Q$ is the coefficient of the monomial
$m^\alpha$ in $p(Q^TMQ)$, the exact sum of squared minors
at roster $n$ equals
$\sum_{\alpha+\gamma=n\ {\rm profiles}}p_\alpha^Q p_\gamma^Q$.
For prescribed rows supported in those individual blocks
the corresponding bound has the square root of this sum
times their exterior volume $\sqrt{\det(FF^\dagger)}$
for row matrix $F$, by Cauchy–Binet and Cauchy–Schwarz.
Taking $Q=1$ gives the local identity in the issue.

## 3. Central coefficients and a single marked pair

Put $P=Q^TQ$. Denote the coefficient of $x^{2j}$ in
$p(xP)$ by $p_{2j}^Q$, and its value for $Q=1$ by
$p_{2j}$. Write $\|I_h^Q\|^2$ for the sum over all
ordered increasing subsets of size $h$ in (3). Then

$$
 \begin{aligned}
 (p_{2j}^Q)^2\le\|I_{4j}^Q\|^2
       &\le (2j+1)(p_{2j}^Q)^2,\\
             \|I_{4j+2}^Q\|^2
       &\le (2j+2)p_{2j}^Q p_{2j+2}^Q .
 \end{aligned}                                                        \tag{4}
$$

Indeed $p(e1+(1-e)xP)^2/p(e1)^2=\det(1+x QK_eQ^T)$
has no root in $\operatorname{Re}x>0$ by accretivity.
In the limit, the undivided polynomial $p(xP)$ either
vanishes identically or has no such root, by continuity
of zeros on small circles around isolated zeros.
Its evenness and reality then force a monomial in $x^2$
times a positive multiple of factors $1+c x^2$, $c>0$.
The coefficient list in $x^2$ has consecutive support
and is log-concave. Indeed replacing $a_i$ by
$a_i+c a_{i-1}$ adds to the log-concavity difference
$a_i^2-a_{i-1}a_{i+1}$ the terms
$c(a_i a_{i-1}-a_{i-2}a_{i+1})+
 c^2(a_{i-1}^2-a_{i-2}a_i)$, both nonnegative by adjacent
ratios with zero extension. Thus the central product
dominates each term of a fixed-degree convolution in (3).
The number of possible splittings gives (4).

For $j\ge1$ with $p_{2j}>0$, we now compute a positive
matrix $A_j$ of trace one **independent of** $Q$, such that

$$
  \boxed{\displaystyle
         0\le p_{2j}^Q\le p_{2j}\operatorname{Tr}(A_j P),
                  \qquad 0\le A_j\le (4j)^{-1}1 .}                   \tag{5}
$$

In an orthogonal frame diagonalizing $P$, a monomial
of total degree $2j$ contributes to $p_{2j}^Q$ just
when all its marks are in the range. Its indicator is
bounded by the fraction of its marks in the range.
Consequently

$$
   p_{2j}^Q
   \le\frac1{2j}[m^{2j}]
           \left.\frac{d}{dh}p(m(1+hP))\right|_{h=0}\le p_{2j}.
                                                                         \tag{6}
$$

This also gives $p_{2j}^Q=0$ when $p_{2j}=0$. For $m>0$
differentiate (1) before taking a coefficient, obtaining

$$
 \left.\frac{d}{dh}p(m(1+hP))\right|_{h=0}
   =\frac{p(m1)m}{2}\operatorname{Tr}(D_m^{-1}(1-D)P)
   =\frac{p(m1)}2\operatorname{Tr}\left(
     \frac{m^2(1-D^\dagger D)}{D^\dagger D+m^2(1-D^\dagger D)}P\right).
                                                                         \tag{7}
$$

The trace is real by chirality and the commutation of $P$
with chirality. On a spectral value $z$ use
$\operatorname{Re}z=|z|^2$ to take the Hermitian part of
$m(1-z)/(z+m(1-z))$. The fraction in (7) acts before $P$.

Group the full singular list into quartets, writing $v_i$
for a squared singular value and $\Pi_i$ for its four-dimensional
projection in any splitting of equal values. With $V$ sites,

$$
 p(m1)=\prod_{\substack{1\le i\le3V\\{\rm quartets}}}
              (v_i+m^2(1-v_i)),\qquad
 A_j=\frac{1}{4j p_{2j}}
 \sum_{\substack{1\le i\le3V\\{\rm quartets}}}
  \Pi_i(1-v_i)[m^{2j-2}]
   \prod_{\substack{1\le l\le3V,\ l\ne i\\{\rm quartets}}}
                 (v_l+m^2(1-v_l)).                                  \tag{8}
$$

The scalar multiplying each $\Pi_i$ before division counts
monomials using that quartet. It lies in $[0,p_{2j}]$.
The sum of those scalars is $j p_{2j}$, counting each
choice $j$ times. Equal $v_i$ have equal scalars.
This proves (5)–(8) and gives covariance under translations
with the transported spin seam. At $p_{2j}=0$ one may put
$A_j=0$. At nullity $4j$ and $p_{2j}>0$ the matrix is
exactly the full kernel projection divided by $4j$.

For the actual $Q_b$ of rank $r$, (1) identifies $p(xP)$
with [the original terminal polynomial (1)](terminal_quadratic_response.md)
**9fc9350c7efc6f221c0be465f6d83882d2768f81**,

$$
        p(xP)=(1-x)^{r/2}
                \operatorname{Pf}\big(C[D+xP/(1-x)]\big) .             \tag{9}
$$

At $x=1$ use polynomial continuation. At $x_b=2/(b+1)$
the original top weight is $[(1+b^{-1})/2]^{r/2}p(x_bP)$.
Raw ordered sources still require restoring the $C^{-1}$
source quadratic to the doubled one, with all shuffle signs.
The norm identity concerns the doubled coefficients.
No bound on integrated $p_{2j}$ in units of the vacuum
has been assumed or obtained here.

[Exact tests](check_overlap_exterior_marks_dec13.py) check
independent profiles, rotations, kernels, exterior degrees
and the marked derivative.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
