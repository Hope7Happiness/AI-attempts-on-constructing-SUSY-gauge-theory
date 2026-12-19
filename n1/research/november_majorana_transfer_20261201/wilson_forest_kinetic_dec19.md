# A commutator on every electric label and a second moment for Wilson paths

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Inputs on main
**5499556fc6ed37878882ba07fe82be77ec0047fc**.

## 1. One link

Keep the kinetic convolution $K$ of
[static transport §1](wilson_static_transport_dec19.md), blob
**d6aad6ecfefb19521502d1b6e526133162ccdbe4**.
For multiplication by a link polynomial $X$ put
$W(X)=K^{1/2} X K^{-1/2}$ on finite harmonic sums.
In this section $K$ is on that link alone. Let $P_l$ project
to doubled spin $l\ge0$. We prove, for any entries $X,Y$ of
the spin-$s/2$ matrix of the link or its inverse, fixed
integer $s\ge1$ and $\beta\ge4$,
$$
 \boxed{\displaystyle
     \|[W(X),W(Y)^\dagger]P_l\|
                   \le {C_s\over\beta}(1+l/\beta)^{s-1}.}          \tag{1}
$$
In particular the fundamental commutator extends to a bounded
operator with norm at most $C/\beta$.

Use [electric flux (1), §4](../wilson_signed_electric_flux/README.md),
blob **a05dd65782d515e86dafe15a0d18e70575f8b251**.
The eigenvalues $\lambda_l=2e^{-\beta}I_{l+1}(\beta)/\beta$
obey for $r_l=\lambda_{l+1}/\lambda_l$
$$
 \operatorname{arsinh}((l+3/2)/\beta)
  \le-\log r_l\le\operatorname{arsinh}((l+2)/\beta).
$$
The same adjacent Bessel bounds hold at $l=-1$, using
$I_1/I_0$ there. Hence
$$
 |r_l-r_{l-1}|+|1/r_l-1/r_{l-1}|\le C/\beta,\qquad
 1/r_{l-1}-r_l=2(l+1)/\beta.                                      \tag{2}
$$
For the inequality the derivatives of
$\sqrt{1+t^2}\pm t$ have absolute value at most two for $t\ge0$.
The equality is the Bessel recurrence.

Identify $SU(2)$ with the unit sphere of the four real quaternion
coordinates. The $P_l$ are also the spherical harmonic projectors
of degree $l$. Indeed the round positive Laplacian is four times
the Casimir for generators $-i\sigma_j/2$ since twice these left
fields form an orthonormal divergence-free frame. On a degree-$l$
harmonic in four variables the polar Laplacian gives $l(l+2)$.
The Peter–Weyl space has dimension $(l+1)^2$, the dimension
$\binom{l+3}3-\binom{l+1}3$ of the harmonic space.
The latter difference follows by separating multiples of the
squared radius using the polynomial inner product in which
multiplication by a coordinate is adjoint to its derivative
(orthogonal monomials with squared norms the multi-index factorials).
Both decompositions are complete since polynomials restrict densely.

Take real coordinates $X=x_i,Y=x_j$. Multiplication changes
$l$ by one in either direction. On a homogeneous harmonic $f$,
$$
 P_{l-1}(x_i f)=\frac{\partial_i f}{2(l+1)}
$$
on the sphere, since subtracting the right side times the squared
radius from $x_i f$ gives a harmonic. Use zero for $P_{-1}$.
On the output $l'=l\pm2$ with intermediate $k=(l+l')/2$,
the commutator equals $P_{l'}XY P_l$ times
$$
 \frac{\sqrt{\lambda_l\lambda_{l'}}}{\lambda_k}
              -\frac{\lambda_k}{\sqrt{\lambda_l\lambda_{l'}}}.
$$
Its modulus as scalar is at most $C/\beta$ by the adjacent
log bounds. On output $l$ with $P_l$ understood at both ends
the commutator is
$$
 r_l^{-1} X P_{l+1}Y+r_{l-1}X P_{l-1}Y
   -r_l YP_{l+1}X-r_{l-1}^{-1}YP_{l-1}X .
$$
Replace the first two coefficients by $r_{l-1}^{-1},r_l$
at error at most $C/\beta$ by (2). Since $XY=YX$ the result is
$$
 \frac{2(l+1)}{\beta}
                 \big(XP_{l+1}Y-YP_{l-1}X\big).
$$
For the remaining difference, projecting the Laplacian of
$x_i x_j f$ onto degree $l$ on the sphere gives
$$
 4(l+2)P_l(x_i x_j f)
   =2\delta_{ij}f+2P_l(x_i\partial_j+x_j\partial_i)f .
$$
Only the squared radius times the degree-$l$ harmonic in
$x_i x_j f$ contributes on the left. Here $\delta_{ij}$ is
the Euclidean metric on the real quaternion coordinates.
Consequently
$$
 P_l(XP_{l+1}Y-YP_{l-1}X)P_l
   =\frac{\delta_{ij}P_l/2-P_lXY P_l}{l+1}.                         \tag{3}
$$
This includes $l=0$. Summing the three shifts in operator norm
proves the fundamental assertion, by linearity in the coordinates.

For fixed $s$ the matrix entries are linear combinations of
products of $s$ fundamental entries by symmetric powers.
$W$ preserves products on the harmonic core. Each fundamental
factor or adjoint has norm on $P_l$ at most
$C(1+l/\beta)^{1/2}$ by the adjacent ratios. The commutator
product rule uses one fundamental commutator and $2s-2$ remaining
factors. There are boundedly many shifts by at most $2s$ and
(1) follows. In particular, writing $D_e$ for the scalar
multiplier $(1+l_e/\beta)^{s-1}$ at the bond $e$, each such
commutator $E_e$ satisfies
$$
                   \|D_e^{-1/2} E_e D_e^{-1/2}\|\le C_s/\beta       \tag{4}
$$
by comparability on its finitely many bands.

## 2. The thermal test and its cost

Return to the full convolution on the periodic spatial torus of
side $N$, thermal period $N$, periodic spatial spin, antiperiodic
temporal spin, real $m\in J\Subset(-1,\infty)$ and $\beta/\log N$
in a compact positive interval. Keep all temporal Haar projections,
the full canonical Fock multiplication, negative Majorana exponent
and charge divisor. Write $B$ for the spatial and Fock density,
$T=K^{1/2}BK^{1/2}$ on Gauss invariants and $\rho=T^N/Z_1$.
Products of colored entries below act on the unconstrained space
before the two outside invariant restrictions. Use $\langle\cdot
\rangle_k$ for the kinetic expectation in $\rho$.

Let $P$ be a directed simple spatial path of length $L$,
allowing coincident first and last vertices only for a closed
simple path. Its bonds are distinct. Use $U(P)$ for the ordered
product in spin $s/2$ and $d=s+1$ for the dimension. Define the
positive kinetic operator by its form
$$
     M_P=\frac1d\sum_{\substack{i,j\\\mathrm{matrix\ entries}}}
          W(U(P)_{ij})^\dagger W(U(P)_{ij}).
$$
For a single bond the notation is $M_e$. The form uses the
closure of the finite column of $W$ entries on the harmonic
core, which is closable since the formal adjoints contain that
core. Equivalently on this domain take the Friedrichs extension
of the positive product. It acts only on the path bonds and is
invariant under their site rotations. We claim
$$
                \boxed{\langle M_P^2\rangle_k
                          \le C_s\exp(C_s L/\beta).}                \tag{5}
$$
The constants are independent of $L,N$ for all sufficiently
large $N$. We use [static pairs (1)–(6)](wilson_static_pairs_dec19.md),
blob **3dd5c957085c1588b6efc8c0719a9208ee4adf32**,
including the [adjoint limit](wilson_static_threshold_dec19.md)
with bounded total doubled spin per site.

For a bond, the proof of static pairs (1) before taking the
thermal expectation shows that $M_e$ is the multiplier
$$
 \sum_{\substack{l'=|l-s|,\,|l-s|+2,\ldots,l+s\\
                  \mathrm{spin\ product}}}
       \frac{l'+1}{(s+1)(l+1)}\frac{\lambda_{l'}}{\lambda_l}.
$$
We have $D_e\le C_s M_e$. For $l\ge2s$ keep $l'=l-s$.
The weight is at least $1/(2d)$ and each of the $s$ inverse
adjacent ratios is at least $c(1+l/\beta)$ by (2)'s log bounds.
For $l<2s$ keep $l'=l+s$ and use the fixed positive lower
bound for its ratios. This comparison needs no cut in $l$.

We detail a bound for products of entries used below. Take a list
of $u$ paths, each used in **two copies** of spin $s/2$, and
$v$ single bonds in one or two copies. Assume bounded incidence
of their endpoints at every site. For a product $F$ of any one
matrix entry per copy, and the original kinetic eigenvectors
$\psi_j$ with probabilities $w_j$, we have
$$
 \sum_{\substack{j\\\mathrm{states}}}w_j\|W(F)\psi_j\|^2
                       \le C_s^{u+v}.                             \tag{6}
$$
Indeed include all endpoint indices as static slots, using a
matrix divided by $\sqrt d$ on each copy. This multiplication
is isometric, equivariant, and commutes across $B$. Thus
[static transport (1)](wilson_static_transport_dec19.md)
bounds its squared reading by the ratio of output and input
Schatten $N$-norms (the output projection norm is at most one).
Each pair of copies at a path end embeds into $2s$ fundamental
copies there, since the fundamental is self-dual. Pair them at
that site as $s$ scalar-plus-triplet factors. Repeating the
adjoint comparison, the norm cost per such factor is at most
$(1+e^{o(N)})^{1/N}$, by direct sum. Each single bond copy
embeds in $s$ adjacent fundamental pairs, of norm cost
$e^{o(1)}$ per pair by static pairs (6). These estimates are
uniform with the enlarged fixed local cap and every intermediate
sector is nonzero by the corresponding isometries or scalar
summands. Use inclusion of subrepresentations, then remove
the normalizing dimensions and retain any one component.
This proves (6), with constants allowed to depend on the
incidence bound. It does not compare two distant individual
half-integral charges by transporting them one bond at a time.

## 3. Ordering the middle two factors

In $M_P^2$ keep both pairs of summations. For each complete
choice of the internal indices of the two traversals write
$f_e=W(X_e)$ and $g_e=W(Y_e)$ for the individual entries
at a bond, including the orientation. The single-link factors
of the four rows of matrices are of the form
$f_{e,1}^\dagger f_{e,2}g_{e,1}^\dagger g_{e,2}$.
The indices on the four lines can differ. Since the bonds
are distinct, entries on different bonds commute. At each
bond expand exactly
$$
 f_{e,1}^\dagger f_{e,2}g_{e,1}^\dagger g_{e,2}
 = f_{e,1}^\dagger g_{e,1}^\dagger f_{e,2} g_{e,2}
     + f_{e,1}^\dagger [f_{e,2},g_{e,1}^\dagger]g_{e,2}.
$$

For a set of $k$ commutators fix the four lines' indices at
the two ends of each such bond and at the original endpoints.
There are at most $d^{8k+8}$ choices. On the at most $k+1$
remaining intervals resum every internal index on each line.
Commuting the two adjointed entries on each good bond is
permitted because they are adjoints of commuting $W$ entries.
The resulting summand is
$$
                   W(F)^\dagger\left(\prod_{\substack{e\\
                    \mathrm{commutators}}} E_e\right) W(H).
$$
Both $F,H$ contain two complete matrix entries per remaining
interval and a single entry on each commutator bond. The four
lines' original joins are respected by the fixed indices. In
particular the count of index choices does not grow with
the lengths of the uninterrupted intervals.

By (4), tensoring on distinct bonds and applying Cauchy–Schwarz
to the two thermal columns, the modulus of the expectation is
at most $(C_s/\beta)^k$ times the geometric mean of
$$
 \sum_{\substack{j\\\mathrm{states}}}
 w_j\left\|\left(\prod_{\substack{e\\\mathrm{commutators}}}
                         D_e^{1/2}\right) W(F)\psi_j\right\|^2
$$
and its counterpart for $H$. Replace each $D_e$ by $C_s M_e$
in these positive tensor products. On expanding the $M_e$,
the norm squares contain one more $W$ entry per commutator
bond on the left of $W(F)$. By multiplicativity this gives
(6) with $u\le k+1$, $v=k$, now two copies on each of the
$k$ bonds. Each vertex is an endpoint of at most two of the
intervals or individual bonds together, by simplicity of $P$.
The at most $d^{2k}$ choices of extra entries and all fixed
index choices are absorbed by $C_s^{k+1}$. Hence
$$
 \langle M_P^2\rangle_k\le
 C_s\sum_{\substack{0\le k\le L\\\mathrm{commutator\ counts}}}
              \binom Lk(C_s/\beta)^k
 \le C_s e^{C_s L/\beta}.
$$

At fixed cutoff all identities first hold on finite harmonic
sums. The formal operators and their adjoints band-shift by
bounded amounts on each bond with polynomial growth in the
input labels, by the adjacent ratios. Thus they map smooth
vectors to smooth vectors and harmonic truncation converges
in every displayed product on them. In particular the closed
column and its Hilbert adjoint act there by the formal
expressions, including in the positive square and its product.
All kinetic eigenvectors with nonzero eigenvalue are smooth
by the outside $K^{1/2}$. For the thermal sums at this fixed
cutoff any polynomial in all labels times $K^{1/2}$ is trace
class by factorial Bessel tails. The other factors $B$ and
the static projections are bounded. This justifies the sums,
Cauchy–Schwarz, and the product calculations prior to the
uniform estimates. No inverse power of a thermal eigenvalue
is used in passing a label tail through (5).

[Exact checks](check_wilson_forest_kinetic_dec19.py) test the
projected harmonics, the noncommuting expansion and the
representation costs. The first moment on the physical
thermal law is treated separately.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
