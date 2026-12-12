# A local polynomial expansion with the free Wilson time exponent on every link field

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Wilson frame and charge congruence](wilson_restricted_sign_dec12.md)
**6043944792b142661afd9504ab3ebe822530ff3c**.
[Transported columns](../joint65_20261211/transported_resolvent_dec12.md).
[Signed product estimate (2)](wilson_random_reflections_dec12.md)
**ce08a3bb55da57838fadb77aa0df11cd6af9d122**.

## 1. Statement for an auxiliary matrix

Keep $0<b_0\le|m|\le1/2592$, the original $D_W(m)$
and site charge $C$, and take any real spin signs
$\eta$ on the torus of side $N$. Write
$H=\mathrm{chir}\,D_W(m)$ and $J=C\,\mathrm{chir}$
so $JH=CD_W(m)$ is skew. Choose the first axis as
time. For $0<\delta<\min_m|\log(1+m)|$ on this mass
set we will use

$$
 a=|\log(1+m)|-\delta,\qquad
 w(z)=a|z_0|+\zeta\sum_{j\ \mathrm{spatial\ axes}}|z_j|,
                                     \qquad z\in\mathbb Z^4 .
$$

There exist $\zeta>0$ and a fixed nonnegative site
polynomial $q_x$ in the fundamental face deficits
$E_f=1-\operatorname{tr}_{\mathbf2} U_f/2$ in a fixed
cube about $x$, with

$$
          0\le q_x\le D\sum_{f\ \mathrm{in\ the\ cube}} E_f ,          \tag{1}
$$

such that the following holds on **every** gauge field for
sufficiently large $N$. The same $q_x$ works with any of
the four choices of time. For $t\ge0$ the auxiliary matrix

$$
       B^\eta(t)=J[H+i(q+t)]
$$

is skew and invertible, with a convergent expansion

$$
 (B^\eta(t))^{-1}=\sum_{\substack{n\ge0\\\mathrm{Neumann\ series}}}
                       R^n Q,\qquad R=1-QB^\eta(t).                  \tag{2}
$$

Here $Q,R$ have uniformly bounded range. Each matrix entry
is a polynomial of bounded degree in a fixed cube of links,
times the spin sign for the displacement on the covering
lattice. Everything apart from that sign is independent
of $\eta$. Radii, degrees and constants may depend on
$b_0,\delta$ but are independent of $t,m,N$ and the links.

For a matrix $M$ of this type take the maximum row sum
of entrywise suprema, weighting a step with displacement
$z$ by $e^{w(z)}$. The sum is over displacements and
output spin and color labels for each fixed input row.
Write this bound as $\|M\|_w$. Supremum is over all
gauge fields, **inside** the sum. We can arrange

$$
 \boxed{
       \|R\|_w\le \min(1/8,C_0/(1+t)),\qquad
       \|Q\|_w\le C_0/(1+t) .}                                      \tag{3}
$$

In particular the sum of the absolute entry bounds from
one row in (2), with an extra factor two for **each**
local polynomial and with the product of the step
weights, is at most $C_1/(1+t)$. At sufficiently large
$t$ the terms with at least one $R$ cost at most
$C_1/(1+t)^2$ and $Q$ is on site. All these assertions
also hold in a fixed sitewise unitary spin basis by
choosing the row error small enough before changing basis.
Only the auxiliary matrix has been inverted. Equation (2)
does not give an inverse of the original operator on a
singular history.

## 2. The free resolvent in a complex strip

Put $d=1+m$ and, for real spatial momentum $p$, put
$u_j=1-\cos p_j$, $u=\sum_{j\ \mathrm{spatial\ axes}}u_j$.
Write $H_{\rm f}$ for the free symbol in
[(4) of the pressure calculation](../joint65_20261211/joint_pressure_integral_dec12.md).
The Fourier multiplier for the inverse at a constant
shift $s\ge0$ is

$$
  (H_{\rm f}+i s)^{-1}
     =\frac{H_{\rm f}-i s}{
      (d+u)^2+1+\sum_{j\ \mathrm{spatial\ axes}}\sin^2 p_j
                 -2(d+u)\cos p_0+s^2}.
$$

The formula follows by Clifford multiplication on real
momenta and continues by the trigonometric polynomials.
For $|\operatorname{Im}p_0|\le|\log d|$ the real part
of the denominator has its minimum at real part zero
modulo $2\pi$ and maximal imaginary modulus. There
$2\cosh(\log d)=d+d^{-1}$ gives the minimum

$$
        s^2+(d+2-d^{-1})u+
                    2\sum_{i<j\ \mathrm{spatial\ axes}}u_i u_j .
$$

The linear coefficient is positive throughout the mass
set. On the smaller strip of half-width
$|\log d|-\delta/2$ the minimum is at least
$s^2+c_{b_0,\delta}$ by compactness. The remaining
trigonometric terms have bounded derivatives on
bounded imaginary strips, so one may give the three
spatial momenta imaginary parts of modulus at most
$2\zeta$ with $\zeta>0$ small and keep at least
$s^2+c_{b_0,\delta}/2$. Take $\zeta<\min_m a$.

Denote the resulting free infinite-lattice inverse row
at displacement $z$ by $G_s(z)$. Shifting the four
integration contours according to the signs in the
Fourier factor, with periodic boundary terms cancelling,
gives with some $\kappa_0>0$

$$
       \|G_s(z)\|_{\mathrm{op}}\le
       \frac{C}{1+s}\exp[-w(z)-\kappa_0 |z|_1].                     \tag{4}
$$

Here $|z|_1$ is the sum of the four absolute coordinates.
This estimate holds simultaneously for the four choices
of time, including when a single kernel is used in all
four estimates. The geometric envelope after multiplying
by $e^{w(z)}$ is summable even after multiplication by
any fixed power of $1+|z|_1$.

## 3. Freezing the site shift and transporting the row

First construct finite rows for $[H+i(q+t)]^{-1}$.
Let $L$ be a large fixed integer. For $|z|_1\le L$
transport color from $x+z$ back to $x$ in coordinate
order, using the forward or inverse adjoint links and
the given spin signs. Denote this unitary by $U(x,z)$.
Use the trial row

$$
                    G_{t+q_x}(z)\,U(x,z)                            \tag{5}
$$

there, and zero beyond it. Here the spin matrix acts
independently of color. Multiply this trial matrix
on the right by $H+i(q+t)$. Compare each term to the
free multiplication at $s=t+q_x$ followed by the
common transport $U(x,z')$ for the final displacement
$z'$. There are three errors.

1. Truncation at $L$ costs $C e^{-\kappa_0 L/2}$ in
   the weighted row bound. Indeed the omitted terms
   have the summable tail of (4), at most a fixed
   weight ratio between neighbors, and onsite cost
   at most $C(1+s)$.
2. The shift variation costs at most
   $C\sup_{|y-x|_1\le L}|q_y-q_x|$ with the supremum
   also over sites and links. This is the onsite
   difference times the envelope in (4).
3. For the hop error take a small number $r>0$.
   At a row with every face deficit at most $r$
   in the radius $L+2$ cube, each difference of
   transported paths costs at most
   $2(L+1)\sqrt{2r}$. Commute the appended step
   past at most $L$ steps and cancel any backtrack.
   A represented face has chord at most twice the
   fundamental chord. The scalar seam is flat.
   On any other row the difference is at most two.
   If there $q_x\ge T/2$, the cost from (4) has
   the additional bound $2/(1+T/2)$ in place of two.

In particular the last error in the weighted row
bound is at most $C[(L+1)\sqrt r+(1+T)^{-1}]$.
These bounds hold with the supremum inside every
sum, since each summand is bounded using the same
exponential envelope and the worse of its two cases.
Choose $L$ large, then $r$ small and $T$ large, to
make the first and third errors as small as desired.

## 4. One polynomial for every gauge history

Let $\mathcal F_x$ be all faces in the radius $L+2$
cube. For a face $f$ write $d(x,f)$ for the least
lattice distance in the maximum norm from $x$ to a
center $y$ for which $f\in\mathcal F_y$. Take a large
integer $W$. The continuous function

$$
       T\max_{f\ \mathrm{faces}}
            (1-d(x,f)/W)_+\min(1,E_f/r)                            \tag{6}
$$

has range $[0,T]$, vanishes on flat cubes, equals
$T$ if some face of $\mathcal F_x$ exceeds $r$, and
changes by at most $T/W$ in one site step. Only
finitely many relative positions are involved.
Apply the tensor Bernstein polynomial on their
deficit intervals $[0,2]$, using one common large
degree in each variable. Its value is the expectation
of (6) with each deficit replaced by twice a binomial
fraction having mean $E_f/2$ before doubling.
The expected absolute error in each deficit is
at most the inverse square root of the degree,
so by the Lipschitz estimate in the maximum norm
and a finite sum the approximation error can be
made smaller than any $\xi>0$.

Use that polynomial for $q_x$. It is between zero
and $T$, vanishes at the all-zero argument and
satisfies (1) by bounded first derivatives in the
fixed cube. Take $W$ sufficiently large and then
$\xi<T/2$ sufficiently small. The variation in the
second error is at most $LT/W+2\xi$ and the rough
row lower bound holds. We now have a trial row
with arbitrarily small prescribed error on all
link histories and $t\ge0$.

For any fixed integer $p\ge1$ we can moreover take
$q_x=T(q'_x/T)^p$ with $q'_x$ the Bernstein polynomial
just constructed. Indeed the power map on $[0,T]$
fixes $T$ and is $p$-Lipschitz. Choose the variation
and approximation errors above smaller by a factor
$p$. Each of the $p$ factors $q'_x/T$ has norm at
most one and satisfies (1) with a fixed constant.
This variant will allow an arbitrarily high fixed
power of the deficit at an inserted site.

## 5. Polynomial coefficients and spin signs

For $t\ge T_1$ use instead $Q=(it)^{-1}J^{-1}$.
Its residual is $-(it)^{-1}(H+iq)$. Choose the
constant $T_1$ large after $T$ so the first bound
in (3) holds with room to spare. On $0\le t\le T_1$
multiply (5) on the right by $J^{-1}$. Approximate
every retained spin coefficient of $G_{t+q_x}(z)$
by its Bernstein polynomial in $q_x\in[0,T]$.
The approximation is uniform in $t,m$ by the strip
bound and the inverse derivative
$-i(H_{\rm f}+i s)^{-2}$. There are finitely many
displacements and the matrix multiplying on the
right has bounded weighted row norm on this interval.
Thus the last polynomial error in $1-QB^\eta(t)$
is arbitrarily small. Choose all errors to give
$1/8$ in (3), allowing also the fixed finite row
norm changes of the chosen spin frame. Increase
$C_0$ to cover the compact $t$ interval.

All one-step ranges are at most $L+1$ and cubes
are fixed before $N$ increases. The scalar spin factor
between the endpoints of each such entry is well
defined using its short lift for $N>2(L+2)$.
Every contributing path in a given entry has that
factor. Products therefore use exactly the sign of
the concatenated lift even when the product winds.
Since $J(H+i(q+t))$ is skew by the real adjoint
charge identities and site scalar perturbation,
the convergent left inverse in (2) is the inverse
of a finite skew matrix. The remaining estimates
follow by summing the geometric series in
$2\|R\|_w$, retaining $2\|Q\|_w$ for the last step.

In particular the polynomial expansion retains the
spin information in arbitrarily long words without
requiring a short lift for the **total** displacement.
The estimate (1) is needed when the imaginary shift
is removed in the original Berezin integral.

[Finite checks](check_wilson_polynomial_inverse_dec12.py)
test the pole, the transported residual, the spatial
variation, the charge frame and the lift signs.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
