# Uniform exterior source bounds and a shifted spectral exclusion for Wilson currents

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2d52866867a67410928b43a1cee60bc93e99553d**.

## 1. Complete coefficients

Keep the [full law, mass cap and coupling window](wilson_shifted_winding_dec13.md)
**c8815192cf1f7bee3da09a3f96e0fa79f205287f**.
Fix $0<c<c'<1/320$, $b=m+c g^2>0$ and write

$$
      a=\log(1+b),\qquad D=\frac1{(c'-c)g^2}.
$$

Let $J^\eta_{2h}$ be the alternating $2h$-linear form
on the original Majorana rows given at fixed gauge field by

$$
 J^\eta_{2h}(r_1,\ldots,r_{2h})
 =\int d_C\lambda\,
    e^{-\lambda^T C D_W^\eta(m)\lambda/2}
               \lambda(r_1)\cdots\lambda(r_{2h}).
$$

Here $\lambda(r)$ evaluates the row on the whole field,
$d_C\lambda=d\lambda/\operatorname{Pf}(C)$, and
$J_0^\eta=p_\eta$. The rows have their Euclidean Hermitian
norms. Take $0\le h\le6N^4$ and arbitrary unit rows.
For large $N$, every spin sign and every such $h$,

$$
 \boxed{\displaystyle
     \frac1{Z_\eta}\int\sup_{r_1,\ldots,r_{2h}}
                |J^\eta_{2h}(r_1,\ldots,r_{2h})|\,d\mu_{\rm g}
                            \le 2D^h .}                            \tag{1}
$$

Take two odd lists of lengths $l$ and $2h-l$. Suppose
their supports have shortest cyclic distance at least
$s$ along one axis, meaning every site of the first
list differs by at least $s$ along that axis from
every site of the second. With the supremum restricted
to these lists in any prescribed order,

$$
 \boxed{\displaystyle
     \frac1{Z_\eta}\int\sup
       |J^\eta_{2h}(r_1,\ldots,r_{2h})|\,d\mu_{\rm g}
             \le 2 l(2h-l)D^h e^{-as}.}                            \tag{2}
$$

Both estimates allow arbitrary measurable dependence of
the rows on the links, also after multiplication of the
integrand by any gauge coefficient of modulus at most one.
The row supports may be chosen after seeing the links.
The right sides have no power of the dimension or matching
factorial. The degree may grow all the way to saturation.
The price $D$ per pair diverges in the weak-coupling limit.

## 2. Why the supremum can be taken inside

Let $J$ have values in any finite-dimensional normed
space and polynomial coordinates of degree at most four
in each link separately. Use the absolute density
$\|J\|\,d\mu_{\rm g}$ for this estimate only.
For the common free-box event $G$ at coefficient $c'$
the [covariant edge proof §§2–5](wilson_covariant_edge_dec13.md)
**be16e92015dd5c80f91023adca936f9ce0fb6647**
gives

$$
     \int_{G^c}\|J\|\,d\mu_{\rm g}\le
     \varepsilon\int\|J\|\,d\mu_{\rm g},\qquad
            \varepsilon=N^4 e^{-b_{c'}/g^4},                       \tag{3}
$$

with the same constants as for scalars. Here are the two
single-link steps of that proof for this assertion.

At each $U_0$ with $J(U_0)\ne0$, fix a linear functional
of dual norm one taking value $\|J(U_0)\|$ there. Such a
functional is obtained by extending its value on the line
by Hahn–Banach. Apply [the chart estimate §3](wilson_angular_moment_dec13.md)
**8c61d191f92e930d7d02bc487107a062a5aeb294**
to the resulting scalar polynomial. The original norm
dominates its modulus at every link and attains equality
at the chart origin. Consequently the uniform lower
bound on (4) there holds for the norm ratio, with the
same $1/120$. The functional may depend on the fixed
exterior and the origin. Only the resulting inequality
between continuous norm functions is integrated.
For the small-link integral (2) of the edge proof,
apply the same choice at a maximum of $\|J\|$ on the
sphere. The scalar argument there bounds the integral
on the chord ball below by a constant times $g^{11}$
times the **supremum**, by its coefficient estimate.
This dominates the desired multiple of the full norm
integral. Use that constant for both versions of (3).
All remaining conditional tests, union bounds and form
inequalities use just these two estimates. No dependence
on the dimension of the normed space has entered.

Every fixed-coordinate entry of $J^\eta_{2h}$ has the
specified degrees by the hop reduction of angular §1.
The supremum over any fixed family of unit lists gives
a seminorm of this array. Quotient its common kernel
to use (3), also for the difference of two arrays.
The family of all lists obeying the support condition
of (2) is such a fixed family. This argument always
applies to the original polynomial coefficients,
including at singular matrices.

## 3. Contractions on the common event

On $G$ the Hermitian part of $D_W^\eta(m)$ is at
least $(b+D^{-1})1$. For a real site function $\phi$
depending on one coordinate and changing by at most
$a$ on neighboring sites, the matrix
$e^\phi D_W^\eta(m)e^{-\phi}$ differs from $D_W^\eta(m)$
by at most $e^a-1=b$ in norm. Indeed the two changes
are weighted unit shifts on complementary spin
projections, with weights of magnitude at most $b$.
Thus the inverse of the conjugated matrix has norm
at most $D$ by Cauchy–Schwarz on its Hermitian part.
The charge matrix is unitary and site diagonal.
For the original skew Wick contraction $G_\eta$,
the inverse of $C D_W^\eta(m)$ in the ordered
two-row convention, we have

$$
  \|G_\eta\|\le D,\qquad
   \|\mathbf1_X G_\eta\mathbf1_Y\|\le D e^{-as}                     \tag{4}
$$

for two sets $X,Y$ with the axis separation of (2).
Use $\phi$ equal to $a$ times the cyclic distance
from the coordinate projection of $Y$.

For any skew matrix of operator norm at most $D$,
its ordered Wick Pfaffian on $2h$ unit rows has
modulus at most $D^h$. Indeed linearly dependent
rows give zero. Otherwise Gram–Schmidt contributes
a determinant of modulus at most one, and on the
orthonormal rows the compressed matrix has norm at
most $D$. Square the Pfaffian and bound the determinant
by the product of singular values. Hence on $G$ the
original coefficient is bounded by $p_\eta D^h$.

For (2) at $s>0$ restrict to $X\cup Y$ and multiply
both off-diagonal blocks of the contraction by a
real variable in $[0,1]$. Its norm stays at most
$D$ by convexity, using the original contraction
and its conjugate by $+1$ on $X$, $-1$ on $Y$.
At zero the Wick Pfaffian vanishes by oddness.
Its derivative is a sum of $l(2h-l)$ terms, each
a cross contraction times the signed Pfaffian
on the remaining ordered rows. Apply (4) and the
preceding determinant estimate and integrate the
derivative. For $s=0$ use the first bound.

Finally (3) and (2) of the spin comparison cost
in total at most

$$
        [(1-\varepsilon)(1-2\varepsilon)]^{-1}\le2
                            \qquad(\varepsilon\le1/8).
$$

This proves (1)–(2). No absolute inverse moment
on the full gauge space has been used.

## 4. Spin comparison of all local smeared lists

Take common representatives of the rows with support
in a product of cyclic intervals of endpoint diameter
at most $s\le N-3$ in each axis. Use spin trivializations
on this product, with the seams placed outside it.
For $N^3 e^{-aN}\le1/1000$,

$$
 \begin{aligned}
 \int\sup\left|\frac{J^\eta_{2h}}{Z_\eta}
               -\frac{J^\xi_{2h}}{Z_\xi}\right|d\mu_{\rm g}
 \le D^h\left(1536 N^3 e^{-aN}
        +16\binom{2h}{2}D e^{-a(N-s-2)}\right).                   \tag{5}
 \end{aligned}
$$

The supremum evaluates both forms on the same unit
lists supported in the specified product. The seam
of each changed axis can be placed on a bond whose
two endpoint layers have distance at least
$\lfloor(N-s-1)/2\rfloor$ from that interval. Moving
a seam without crossing the supports conjugates by
site signs equal to one there, preserving the
Berezin measure and the coefficient. For one sign
change the resolvent identity inserts the difference
of the hops across that seam between two inverses.
This difference has norm at most two and is supported
on its two endpoint layers in both arguments. Applying
(4) twice and telescoping at most four changes gives
a bound $8 D^2e^{-a(N-s-2)}$ on the difference of
contractions compressed to the product.

Interpolate linearly between these two compressed
contractions. The Pfaffian derivative costs
$\binom{2h}{2}D^{h-1}$ times their norm difference
when $h>0$. For the vacuum term use
$|p_\eta-p_\xi|\le192 N^3 e^{-aN} p_\xi$ on $G$.
Remove $G^c$ by applying (3) to the unnormalized form
difference. Dividing first by $Z_\xi$ costs the
same factor at most two as in §3. The normalization
correction costs at most $2D^h\cdot384 N^3e^{-aN}$
by (1) here and (1) of the spin comparison. This
gives (5), including the empty list.

## 5. Low-energy weights of the full eight outputs

Return to physical spin. For unit $z$ on the eight
components of $\chi^E/g,\chi^B/g$ use the exact
positive matrix $M(t)$ in [the current threshold
theorem (2), (8)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
and the two-weight measure $\mu$ there for the
adjoint of $R(z)$, with signed energy $E=-\log r$
for transfer ratio $r$. Thus for integer
$4\le t\le N/2$,

$$
 0\le z^* M(t) z=\int\frac{e^{-tE}}{1+e^{-NE}}\,d\mu(E)
                    \le C g^{-2} D e^{-at}.                         \tag{6}
$$

Indeed the two original strips realize this form by
the adjoint and direct clover rows, with both temporal
placements. The gluino rows lie at the two centers.
At each center the row is a sum on distinct sites
with profile $N^{-3/2}$. Each site's spin and color
coefficients have norm at most $C N^{-3/2}/g$ by
compactness of the links and the fixed clover
formula. Thus the full row has norm at most $C/g$,
also for the adjoint. Apply (2) inside the gauge
integral. The same bound holds at $t=\lfloor N/2\rfloor$
even for odd $N$.

For $L\ge0$, on $|E|\le L$ the midpoint multiplier
is at least $\exp[-\lceil N/2\rceil L]/2$.
Consequently

$$
 \boxed{\displaystyle
   \sup_{\|z\|=1}\mu([-L,L])
   \le 2 C g^{-2} D
     \exp\!\left[-\lfloor N/2\rfloor a+\lceil N/2\rceil L\right].}    \tag{7}
$$

In particular if $m/g^2\to0$ and $0<d<c$ is fixed,
$L=d g^2$ gives exponential suppression in $N g^2$.
The estimate holds also for the total variation of
each fixed mixed matrix element on this band up to
a constant, by finite polarization. It controls
spectral weight, without asserting that the support
has a gap. It gives no bound of this type at masses
with $m/g^2\le-1/320$.

[Exact checks](check_wilson_exterior_edge_dec13.py)
test the Wick interpolation, cyclic distances and
constants, and the two-weight estimate.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
