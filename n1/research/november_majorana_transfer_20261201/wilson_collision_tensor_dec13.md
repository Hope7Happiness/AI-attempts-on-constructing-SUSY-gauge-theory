# The complete clover–equation collision and every axial derivative

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the E07 and E12 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

We verify the [full spinor proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7678544729)
and prove the exact finite-coupling spin selection, a
positive second-order coefficient in magnitude along
**each** axis and a uniqueness statement for this test.

## 1. Nine matrices at the actual coupling

Use [clover equation §§1–4](wilson_clover_equation_dec13.md)
**61a5244b3ed8b7378bc85d9a8ddd8f3a819aa791**
and [the original current (1)–(22)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
Keep the negative Majorana exponent, division by
$\operatorname{Pf}(C)$, signed thermal normalization,
periodic links and spatial spin, antiperiodic temporal
spin and the complete mass cap. Explicitly,

$$
 a=(36\cdot3^n)^{-1},\qquad N=36\cdot3^{2n},\qquad
 \beta=4\log N,\qquad g^2=4/\beta,\qquad |m|\le1/2592.
$$

For the plane $p=(i,j)$ with $i<j$ let $F_p$ be the
original four-leaf clover, $\gamma^{ij}=[\gamma_i,\gamma_j]/2$
in the Euclidean Clifford algebra and $B$ the complete
spinor defect. The color dot denotes the original
orthonormal color metric. With $O_p=F_p\cdot D_W(m)\lambda$,
the matrices, including the charge on the right, are

$$
                  A_p(z)=\langle B(x) O_p(x+z)^T\rangle_m C .
$$

Use the actual short lifts of displacements with the
thermal seam outside the local chart. They are independent
of $x$ by translation. Only $z=0,\pm\hat\mu$ contribute
by the ordered equation contacts of clover equation §2.
We prove **exactly** that

$$
  A_p(0)\in\operatorname{span}\{\gamma^{ij}\},\quad
  A_p(+\hat\mu)+A_p(-\hat\mu)\in\operatorname{span}\{\gamma^{ij}\},
  \quad
  A_p(+\hat\mu)-A_p(-\hat\mu)
                   \in\operatorname{span}\{\gamma^{ij}\gamma_\mu\}.
                                                                         \tag{1}
$$

Reflect one coordinate $\nu$ at the center. On spin
use $S=\mathrm i\gamma_\nu\mathrm{chir}$ with the original
chirality. By [the charge identities §3](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**,

$$
 S^2=1,\quad S^T C=CS,\quad S^T C S=C,\qquad
 S\gamma_\mu S^{-1}=(-1)^{\mathbf1_{\{\mu=\nu\}}}\gamma_\mu .
$$

$S$ is traceless by conjugation by chirality, hence
has determinant one. Apply this complex linear Berezin
change with the site reflection. Site permutations
and seam moves have determinant one on twelve components.
The reflection preserves the periodic or antiperiodic
continuation on the lifted lattice. Reverse the links
on the reflected axis, preserving Haar measure and the
plaquette action. The shift in that direction is
interchanged with its adjoint and the others transform
by relabeling, so the Wilson equation transforms by $S$.

The oriented clover changes sign exactly when its plane
contains $\nu$, since reflection permutes the four
leaves with the corresponding orientation. The endpoint
force and the endpoint derivative in the cubic are
vectors under this reflection. Indeed a left variation
$U\mapsto e^{tX}U$ becomes
$U^{-1}\mapsto e^{-t\operatorname{Ad}(U^{-1})X}U^{-1}$.
The two transported derivatives therefore interchange
with minus sign on the reversed axis. This applies also
to the derivative of the fermion action by its spin
congruence. Thus the force contraction and cubic transform
by $S$, as do the clover times the equation and the
central current divergence in current (10),(19).
This proves covariance of the whole $B$.

Writing $\mathcal R_\nu$ for this reflection gives

$$
  A_p(\mathcal R_\nu z)
     =(-1)^{\mathbf1_{\{\nu\in p\}}} S A_p(z)S^{-1}.
$$

The sixteen ordered Clifford products form a basis of
spin matrices. Indeed distinct products are orthogonal
in trace since every nonempty blade has trace zero by
a gamma conjugation reversing its sign. Each product
has reflection signs determined by its set of axes.
At zero and in the even sum the required set is exactly
$p$. The odd difference reverses just the $\mu$ sign.
This proves (1), including all three cubic contractions.

## 2. Size and signs of the projections

For momentum $k\in[-\pi,\pi]^4$, write
$s_\mu=\sin(k_\mu/2)$, $c_\mu=\cos(k_\mu/2)$.
Use clover equation (4) with

$$
 K_p(z)=3\int c_i^2 c_j^2
       \frac{s_i^2+s_j^2}{\sum_{\mu\ {\rm axes}}s_\mu^2}
            \cos(k\cdot z)\frac{d^4 k}{(2\pi)^4},\qquad
                            \kappa=K_p(0)
$$

on that cube. Uniformly on the cap in matrix norm,

$$
 \boxed{\begin{aligned}
 g^{-2}A_p(0)&=(4+m)\kappa\gamma^{ij}+o(1),\\
 g^{-2}A_p(\pm\hat\mu)
    &=-\tfrac12 K_p(\hat\mu)\gamma^{ij}
      \ \pm\tfrac12(K_p(\hat\mu)-\kappa)\gamma^{ij}\gamma_\mu+o(1).
 \end{aligned}}                                                       \tag{2}
$$

To see this directly, the force at zero has zero
covariance with the clover by inversion of all axes.
At zero or at displacement along $\mu$, a plane
different from $p$ has a different reflection parity
in at least two axes. One such reflection fixes the
displacement. Hence its covariance with the test
clover vanishes, including the direct adjoint link
when the clovers are on neighboring sites. The linear
parts from the full equation and current divergence
are therefore exactly

$$
 \begin{aligned}
 A_p^{\rm lin}(0)
    &=(4+m)\gamma^{ij}\langle |F_p(x)|^2\rangle_m,\\
 A_p^{\rm lin}(\pm\hat\mu)
    &=-\tfrac12\gamma^{ij}(1\mp\gamma_\mu)
       \langle F_p(x)\cdot(T_\mu^{\pm1}F_p)(x)\rangle_m
      \mp\tfrac12\gamma^{ij}\gamma_\mu
                           \langle|F_p(x\pm\hat\mu)|^2\rangle_m.
 \end{aligned}
$$

Here $T_\mu$ on clovers has no spin sign. The first
neighbor term comes from the original Wilson hop and
the second from minus the central difference. By the
[signed patch limit (1)](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**
the divided clover covariances converge to $K_p(z)$,
as calculated in clover equation §3. After extracting
$g^3$ the cubic leaves one scaled clover and a local
two-gluino insertion. Its free limit vanishes by the
independent centered face. All three orders have the
same $o(g^3)$ bound. This proves (2) with the original
signed integration, also on the negative side of the cap.

The four first derivatives have coefficients satisfying

$$
 \kappa-K_p(\hat\nu)\ge
 \begin{cases}9/128&\nu\in p,\\3/32&\nu\notin p.\end{cases}
 \qquad
 \boxed{\displaystyle K_p(\hat\nu)\ge3/512\quad\text{for every }\nu.} \tag{3}
$$

In the difference integral use $1-\cos k_\nu=2s_\nu^2$
and the denominator at most four. The remaining average
of $c_i^2 c_j^2(s_i^2+s_j^2)s_\nu^2$ is $3/64$ in plane
and $1/16$ outside. These use the one-angle averages
of $c_i^2$, $s_i^2c_i^2$ and $s_i^4c_i^2$ equal to
$1/2,1/8,1/16$ respectively.

For the second bound pair $u=s_\nu^2$ with $1-u$ by
translation of $k_\nu$ through $\pi$. Write expectation
for the product uniform angles. Outside the plane let
$D$ be the sum of the three other squared sines. Then

$$
 K_p(\hat\nu)=\frac32\mathbb E
      \frac{c_i^2 c_j^2(s_i^2+s_j^2)(1-2u)^2}
           {(D+u)(D+1-u)}
       \ge\frac3{32}\cdot\frac18\cdot\frac12 .
$$

For $\nu=i$, take $v=s_j^2$ and let $Y$ be the sum
outside the plane. With $D=v+Y$ the paired difference
of the two fractions is

$$
 \frac{(1-u)(u+v)}{D+u}-\frac{u(1-u+v)}{D+1-u}
     =(1-2u)\frac{(u+v)(1-u+v)+vY}{(D+u)(D+1-u)} .
$$

Multiply by $3c_j^2(1-2u)/2$ and average. The new
numerator in the fraction is at least $v$, so the
same lower bound follows. Interchange $i,j$ for the
other case. Null angle sets do not affect the integrals.

## 3. Exact coefficients needed in physical units

Let $\mathcal B_p(\Phi)=(a/g)\sum_{\substack{x\ {\rm sites}\\z\ {\rm nine\ offsets}}} A_p(z)
\Phi(ax,a(x+z))$,
as in clover equation (5) with the whole spin matrix.
Use $X,Y$ for the physical arguments of a smooth compact
test. For each $r=0,1,2$ and axis $\nu$,

$$
 \frac{a^{3-r}}g\,\mathcal B_p((Y_\nu-X_\nu)^r\Phi)
 =
 \left[\begin{cases}
 (3/4+m\kappa)\gamma^{ij}&r=0,\\
 (K_p(\hat\nu)-\kappa)\gamma^{ij}\gamma_\nu&r=1,\\
 -K_p(\hat\nu)\gamma^{ij}&r=2
 \end{cases}\right]
                  \int\Phi(X,X)d^4X+o(1).                           \tag{4}
$$

Indeed
sum (2), using $4\kappa-\sum_{\mu\ {\rm axes}}K_p(\hat\mu)=3/4$
from clover equation (4). Powers of a single offset
give the odd difference and the even sum, respectively.
Every mixed quadratic displacement vanishes identically.
Freezing the second test argument at the diagonal costs
$O_\Phi(a)$ after rescaling. Since $3/14\le\kappa\le3/4$
and the blades are unitary, all nine coefficients diverge
in norm before rescaling on any such test with nonzero
diagonal integral.

More precisely use the following **actual** coefficients
multiplying the diagonal integral, its four $Y$ derivatives
and its four pure second $Y$ derivatives, in that order:

$$
 \frac1{ga^3}\sum_{z\ {\rm nine\ offsets}} A_p(z),\qquad
 \frac{A_p(\hat\nu)-A_p(-\hat\nu)}{ga^2},\qquad
 \frac{A_p(\hat\nu)+A_p(-\hat\nu)}{2ga}.                             \tag{5}
$$

The difference of $\mathcal B_p$ from their joint
functional is $O_\Phi(g)$. Taylor's theorem gives this
for the lattice diagonal by $\|A_p(z)\|\le Cg^2$.
For any smooth compact diagonal derivative $f$, the
difference of $a^4\sum_{x\ {\rm sites}} f(ax)$ from
its integral costs $O_f(a^6)$. Indeed periodize the
compact function in boxes of side $a$ and sum its
Fourier series at zero. Six integrations by parts
give $C_f a^6 |n|^{-6}$ for the nonconstant normalized
coefficients at integer frequency $n\ne0$, summable
in four dimensions. The expanding physical box eventually
contains the support with room for the shifts. Even the
largest coefficient $O(g/a^3)$ absorbs this error.

Among linear combinations of these nine functionals,
a subtraction leaves a vanishing distribution exactly
when its nine matrices equal (5) up to $o(1)$ separately.
Indeed choose a smooth compact $\Phi$ equal near the
diagonal to a compact function of $X$ of integral one
times one of $1,Y_\nu-X_\nu,(Y_\nu-X_\nu)^2/2$.
These tests extract the individual matrices. By the
same calculation a finite distributional limit requires
and suffices for convergence of the nine differences.
The leading asymptotics alone give no such remainder.
This classification for one bare family supplies no
common renormalized mixing or graded source variation.

[Exact checks](check_wilson_collision_tensor_dec13.py)
test spin reflections, endpoint signs, all nine moments
and the integral inequalities.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
