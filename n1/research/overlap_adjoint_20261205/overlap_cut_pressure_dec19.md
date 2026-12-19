# The original thermal pressure and its infinite-volume value at positive mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use [the full Wilson norm and gap](plaquette_low_mode_count.md),
the [smooth gauge weight](gauge_weight.md), and
$D_m=m+(1-m)D$, $D=(1+\mathrm{chir}\,\mathrm{sign}(H))/2$
of [the thermal measure](measure_and_chiral.md).
Use the positive Majorana exponent and original charge.
Every face is counted once. In this note $0<m\le1$ and
$\beta\ge0$. The massless passage uses a different argument
below in the subsequent calculation.

## 1. The log on a cube

Let $\Lambda$ be a cube of $L^4$ sites, $L\ge4$, and
$P_\Lambda$ its coordinate projection including all twelve
spin and color components. For an extension to an admitted
finite torus or to the infinite lattice define
$$
        \Phi_{m,\Lambda}
               =\tfrac14\operatorname{Tr}
                   P_\Lambda\log(D_m^\dagger D_m)P_\Lambda .
$$
On the whole finite torus this is $\log p_m$, with the
original square-root determinant. On the infinite lattice
use the same nearest-neighbor Wilson formula. Its norm and
gap hold on finitely supported columns by
[the localized proof (2)](plaquette_low_mode_count.md) on
the closed gauge support and hence on all columns by density.
All logarithms here are of positive operators in $[m^2,1]$
by the exact circle identity.

If two admitted extensions agree on internal bonds, including
the spin frame on those bonds, then with $t=\log(1/m)$,
$$
        \boxed{\displaystyle
       |\Phi_{m,\Lambda}^{(1)}-\Phi_{m,\Lambda}^{(2)}|
                           \le C L^3(1+t)^2.}                        \tag{1}
$$
One can take the cube to be the entire cut-open torus in
one extension, counting wrapping bonds as external. One
can also move the spin signs to the boundary of a chosen
cube by the usual site signs.

In the direct sum of the two spaces exchange just the two
copies of $\Lambda$, by a permutation commuting with chirality.
The original and conjugated Wilson matrices differ by rank
at most $R=C L^3$ since only the incident boundary slices
and their neighbors can occur in the range. Both retain
the Wilson gap. As in [massive sewing §2](sewn_massive_surface_bound.md),
the power series of the inverse square root on the interval
$[1/2,49]$ approximates each sign in norm by a polynomial
of degree $2n+1$ with error $\le C(97/98)^{n+1}$. For the
polynomial difference telescope each power. The combined
range lies in the span of the first $2n+1$ powers applied
to the range of the Wilson difference. Consequently the
two operators $X,Y$ obtained as $D_m^\dagger D_m$ in these
direct-sum coordinates satisfy
$$
            \sigma_j(X-Y)\le C e^{-c(j-1)/R}\quad(j\ge1)
$$
in decreasing order: form the product difference by two
terms, at most doubling the ranks. This also proves compactness
on the infinite space.

For $u>0$ the resolvent difference has $j$-th singular value
at most
$$
    \min\left(\frac2{m^2+u},
                  \frac{C e^{-c(j-1)/R}}{(m^2+u)^2}\right).
$$
This follows from the operator norms and the resolvent
identity. When $v=m^2+u\le1$ use the first bound up to
$\lceil C' R(1+|\log v|)\rceil$ and sum the second afterwards,
with $C'$ sufficiently large. The trace norm is at most
$C R(1+|\log v|)/v$. For $v\ge1$ it is at most $CR/v^2$.
Integrate over $u$ to get
$$
              \|\log X-\log Y\|_1\le C R(1+t)^2.
$$
Indeed the scalar resolvent difference integral represents
the log difference, by spectral calculus separately with
$1/(1+u)$ subtracted. Compress onto the first cube to prove
(1). This trace norm estimate is used also for infinite
extensions, without a determinant on the infinite space.

## 2. One internal integral

For any internally admitted cube extend by periodic mirror
reflection in each coordinate, of period $2L$, across link
planes. Assign identity to the crossing links. A face
crossing a plane has identical tangential edges on its two
sides, or consists of identity links at two planes. This
defines an admitted infinite extension. Let $F_m$ denote
$\Phi_{m,\Lambda}$ in this extension. It is invariant under
all coordinate reflections of the cube. In fact in direction
$\mu$ the unitary $\mathrm{chir}\,\gamma_\mu$ combined with
reflection takes $H$ to minus the reflected $H$ by
[temporal forms (13)–(15)](sources20_temporal_forms.md)
with that direction distinguished. Chirality also changes
sign, leaving $D_m$ unitarily conjugate. The cube projection
is carried along. The infinite expression is measurable:
uniform polynomial approximation first of the sign, then
of the log on the massive interval, gives limits of functions
of finitely many links on this support.

Let $w_\Lambda$ denote the product of the original gauge
weights on the internal faces only, and put
$$
                Q_L=\int w_\Lambda e^{F_m}\,dU_\Lambda
$$
with independent probability Haar on internal bonds and
zero integrand when an internal face is outside positive
support. It is finite and positive, by the identity
neighborhood and $m>0$. Write $Z_m(L,\beta)$ for the
full thermal integral on the side-$L$ torus, even $L$,
with the same $\beta$, and $P_L(m,\beta)=L^{-4}\log Z_m(L,\beta)$.
For every even integer $k\ge2$,
$$
 \boxed{\displaystyle
 \left|P_{kL}(m,\beta)-L^{-4}\log Q_L\right|
                \le \frac{C[1+\beta+(1+t)^2]}{L}.}                   \tag{2}
$$
Indeed tile the large torus by $k^4$ independent internal
link sets and their crossing bonds. Move the spin seam
between cells. Equation (1) on each cell costs at most
$C k^4 L^3(1+t)^2$ in the log. At most $C k^4 L^3$ faces
meet crossings and each costs at most $e^\beta$ in the upper
bound. Drop their support tests for that bound and integrate
all crossing bonds with their probability Haar.

For the lower bound partition the internal tangential bonds
on all boundary slices of a single cube into chord bins of
fixed small diameter $\delta>0$. There are at most $e^{C L^3}$
bins. Choose one of mass at least $e^{-C L^3}Q_L$ in the
internal integral. Use that bin in every cube, reflecting
its links in directions of odd cell coordinate. These
reflections preserve $F_m$, internal weights and Haar.
Across a shared boundary the two internal tangential links
correspond to the same reference link with the same
orientation or a common inversion. Force every crossing
link into a fixed ball of chord radius $\delta$ about
identity. These restrictions cost at most $e^{C k^4 L^3}$
in inverse probability. Every crossing plaquette has chord
at most $4\delta$, by the preceding matching and the triangle
inequality. Take $\delta$ so small that the whole ball of
radius $4\delta$ has the original convolution bounded below
by a strictly positive constant and fundamental trace positive.
Thus the crossing weights cost at most $e^{C k^4 L^3}$ in
the lower estimate, even at the periodic closing planes
because $k$ is even. Apply (1) in the lower direction.
This proves (2).

## 3. The thermodynamic pressure

For any two integer widths $L,L'\ge4$ use a common even
multiple in (2). Thus $L^{-4}\log Q_L$ converges to a
finite pressure $P(m,\beta)$ and differs from it by at most
the right side of (2). For **every** sufficiently large even
side $N$ take $L=N/2,k=2$ in (2). Consequently
$$
    \boxed{\displaystyle
     |P_N(m,\beta)-P(m,\beta)|
                    \le C[1+\beta+(1+t)^2]/N .}                     \tag{3}
$$
The constants are uniform in $m,\beta$. The same estimates
apply to arbitrary flat spin characters for the positive
absolute determinant, since they only affect the seams.
The original thermal orientation is used for the physical
claim. No positivity of a transfer with interacting overlap
fermions is assumed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
