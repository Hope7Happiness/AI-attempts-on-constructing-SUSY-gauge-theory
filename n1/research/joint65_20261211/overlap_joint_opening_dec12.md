# A volume gain for the one-quartet cofactor in the original overlap integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap, C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **7cd04130c4fd087b984ac7ce257df1064d7c31ed**.
[Simultaneous variation proof](overlap_many_links_dec12.md)
**ca6581287974d3e017ae0b2141836a29511f4ca9**.

## 1. The undivided integral

Keep the thermal family, $D,P,G,R$, both chiral lines and
$K_i$ of the simultaneous variation proof. The positive
Majorana exponent gives $p_0=\operatorname{Pf}(CD)=|\det D|^{1/2}$
in the original orientation. Write $d\mu_\beta$ for product
Haar times the complete gauge weight, $Z_0=\int p_0\,d\mu_\beta$
and $E$ for the total fundamental face deficit. Restrict
all field sets here to the positive **gauge** weight locus.
Its complement contributes zero even to the undivided
integral. Keep every zero of the fermionic Pfaffian
on this locus. Put
$L=\lfloor V^{1/8}\rfloor$, $h=\beta^{-1/2}$.
For fixed $A_0,C_E,\delta>0$, take the set $\mathcal A$
of neutral fields with one lowest quartet as above and

$$
 \begin{aligned}
  \sigma&\le V^{-3/4},\qquad
       \|G\|_{\rm HS}^2\le A_0^2 V,\qquad E\le C_E V/\beta,\\
  \#\{x:\ V|u(x)|\,|w(x)|\ge\delta\}&\ge\delta V .
 \end{aligned}                                                       \tag{1}
$$

Here $u,w$ are unit vectors in the two opposite chiral
quaternionic lines of $P$. Their site norms do not depend
on the paired frames. No bound on the largest hard column,
the largest site value, or the terminal compression is
assumed. Let $p_h$ denote the product of square roots of
the other singular values, so $p_0=p_h\sigma^2$.
Then at all sufficiently large cutoffs,

$$
 \boxed{\frac1{Z_0}\int_{\mathcal A}p_h\,d\mu_\beta
                          \le C\,\frac{V^2\beta^2}{L}.}              \tag{2}
$$

The estimate includes $\sigma=0$ without vacuum division.
For $s>0$ it implies

$$
 \begin{aligned}
 \mathbb P_0(\mathcal A,\ \sigma\le s)
        &\le \min(1,C\beta^2(Vs)^2/L),\\
 \mathbb E_0[\mathbf1_{\mathcal A}/(V\sigma)]
        &\le C\beta/\sqrt L .
 \end{aligned}                                                       \tag{3}
$$

The expectations use $p_0\,d\mu_\beta/Z_0$ on invertible fields.
The first inequality follows by restoring the two powers
of $\sigma$. The second follows by Cauchy–Schwarz against
the full vacuum. The gain $1/L$ in (2) will come from
adding $L$ independent conditional variances, with an
explicit comparison for the dependence left by the exterior
and the choice of the links.

## 2. Many mixed derivatives at the same field

Use the fixed shape of the [neutral quartet Hessian,
(3)–(6)](../overlap_adjoint_20261205/rough_quartet_hessian_pencil.md).
For every field in (1) at least $\theta V$ translates $i$,
with fixed $\theta>0$, have the following properties.

* Both readings in [the simultaneous variation proof (2)](overlap_many_links_dec12.md)
  are bounded by a fixed constant. Each face touching the
  shape has fundamental chord at most $C h$.
* For the fixed-$P$ Schur matrix $S_i$ of a change on
  that translate, two distinct link coordinates satisfy
  $\|V\partial_e\partial_f S_i(0)\|\ge c$ in raw unit
  directions, at the reference.

Here is the extension from the earlier range $\sigma\le C/V$
to (1). At each site take the sum over offsets $z$ of

$$
 \frac{V(|u(x+z)|^2+|w(x+z)|^2)+\|G P_{x+z}\|_{\rm HS}^2}
      {(1+|z|_N)^6},
$$

where $P_y$ is the twelve-coordinate site projection and
$|z|_N$ the periodic graph distance. Its average is bounded
by (1). Discard fewer than $\delta V/8$ sites by imposing
a sufficiently large fixed bound. Remove also the sites
within $\lfloor\beta^{1/16}\rfloor$ of any plaquette of
chord larger than $\beta^{-1/8}$. The number removed is
at most $C V\beta^{-1/2}$ by (1). The retained sites
with the product lower bound have the polynomial envelopes
and pointed flat gauges used in the cited proof. In
particular the two rescaled low profiles have residual at
offset $z$ bounded by $C \sigma(1+|z|_N)^3$, tending to zero
at every fixed offset. The limiting free solutions are
constant by the weighted square sum, and the hard columns
have the unique free square-summable limit since $DG=1-P$
and the local entries of $P$ vanish. The exponential
Wilson contour tails justify both passages as in that proof.

Use the two-link test directly on the Schur matrix of $D$.
Its mixed derivative at zero is

$$
       P(D_{ef}-D_e G D_f-D_f G D_e)P .
$$

Here the subscripts differentiate the indicated raw links.
Thus the nonzero free mixed test (4) of the cited proof
applies with the same limiting lower product, without
using a bound on $V\sigma$. The separation of the two links
and the shape are fixed before the cutoff is increased.
The polynomial envelopes imply the bounds on (2) of the
variation proof for every translate retained in this way.
Finally the sum over translates of all touching deficits
is at most $C E$. Taking the fixed constant in $Ch$ large
removes fewer than $\delta V/8$ more translates. Call the
ones with both properties above good. The argument uses
only that $\beta/\log N$ stays in the prescribed interval.

## 3. Which translates may be moved

We give the sampling argument since counting all possible
subsets of good translates by the total number of subsets
could lose a factor exponential in $L$.

For a field $U$ write $U_i$ for its list of links on shape
$i$. Choose a list of centers $z$ within distance $h$ of
$U_i$, separately on each link. Use normalized product Haar
on those balls, written $d\nu_i(z\mid U_i)$. The density
relative to product Haar in $z$ is a constant times the
distance indicator, symmetric in $z,U_i$. Denote by $U^{i,z}$
the field with just those links set to $z$. The following
test $f_i(U,z)$ depends on $U$ only through this last field.

Require positive gauge weight there, a neutral quartet
with $\sigma\le V^{-2/3}$ and fifth singular value at
least $(4A_0\sqrt V)^{-1}$. Require all touching chords
at most $B h$. At failure set $f_i=0$. Otherwise take a
function of the maximum of the two readings (2) of the
variation proof at $U^{i,z}$ on $i$, equal to one through
$B$, linear down to zero at $2B$, then zero.
Choose $B$ fixed and sufficiently large. Put

$$
 M(U)=\sum_{i\ \mathrm{translates}}
               \int f_i(U,z)\,d\nu_i(z\mid U_i).
$$

At every good translate of a reference in (1), $f_i=1$
for every allowed center. Indeed all changed faces stay
near identity, and the single-translate bounds (4) and
§4 of the variation proof give the two spectral tests and
the local bounds. Consequently $M(U)\ge\theta V$.

Draw $L$ ordered translates with their centers independently
from $f_i\,d\nu_i/M(U)$ with counting on translates. A
draw with positive weight has actual readings on $U$
bounded by a fixed constant, by the single-translate
estimate from $U^{i,z}$ back to $U$. Its touching chords
at $U$ are at most $C h$. With probability at least $1/2$
for large $N$ all the following occur.

1. At least $\theta L/2$ translates are good.
2. The translates are separated by $C_*\log V$ as in (6)
   of the variation proof.
3. The bound (3) there holds with right side $V^{-1/4}$.

Indeed the first follows by the variance of the independent
indicators, with mean per draw at least $\theta$.
Each location has probability at most $1/(\theta V)$, so
the second fails with probability at most
$C L^2(1+\log V)^4/V$. For the third, the sum of
$\|K_i R K_j\|_{\rm HS}^2$ over **all** ordered translates
is at most $C\|R\|_{\rm HS}^2\le C V$ by the square sum of
the weights. Hence the expected sum over distinct draw
indices is at most $C L^2/V$, and the failure probability
is at most $C L^2/\sqrt V$. Retain only these successful
draws on the left of (2).

## 4. Changing the field after choosing the links

Fix a successful reference $U$, ordered shapes and centers
$z_i$. Vary the chosen links freely in the balls of radius
$h$ about these centers, giving $U'$. All touching chords
are bounded by $C h$ throughout, so all variations remain
in the original collar. We claim

$$
 \begin{aligned}
   f_i(U,z_i)&\le f_i(U',z_i)+C/L
                  &&(i\ \mathrm{chosen}),\\
   M(U')&\le M(U)+C V/L .
 \end{aligned}                                                       \tag{4}
$$

For the first line start with the reference having just
$i$ set to $z_i$. The selected readings and (3) of the
variation proof hold there with changed fixed constants.
To see this for the cross terms when only one shape
is changed, use (7) there with this one shape.
For the whole selected block row $K$, the correction
to $K^\dagger R K$ is
$-(K^\dagger R K_i)J(K_i R K)$ up to the error of (6)
and the projection change (9) there. Off the $i,i$
block at least one of the two factors next to $J$
has the small off-diagonal bound, with combined cost
$C V^{-1/4}$. For the projection change, each selected
column costs $C h/\sqrt V$ by §4 there, using (5) at
the other selected shapes. The total additional cost
is at most $C h\sqrt{L/V}$. Thus the other shapes can
all be varied using (5) with $i$ now the outside test.
The two readings at $i$ change by at most

$$
       C h(\sqrt L V^{-1/4}+L/\sqrt V)\le C/L .
$$

The face test is identical at the two frozen fields.
Their low singular values are at most
$C(V^{-3/4}+hL/V)<V^{-2/3}$ and their fifth singular
values at least $(A_0\sqrt V+C h L)^{-1}$ by (7)–(8)
and the min–max argument there, applied to changes from
$U$. Thus no spectral test switches. The linear cutoff
proves the first line of (4).

For the second line ignore all translates within
$C_*\log V$ of the chosen shapes, at cost $C L(1+\log V)^4$.
Work from $U'$ back to $U$. At $U'$ the chosen readings
and off-diagonal bound hold by the variation proof.
For at most $C L\sqrt V$ additional translates $j$ one
has $\|K_j R' K\|_{\rm HS}> V^{-1/4}$, since the squared
sum is at most $C\|R' K\|_{\rm HS}^2\le C L$. Both discarded
counts are at most $C V/L$. For each remaining $j$, use
the same center $z$ at both fields since $U_j=U'_j$.
If $f_j(U',z)>0$, the readings on $U'$ at $j$ are bounded
by changing back just $j$ from its frozen field. Also the
touching chords are at most $C h$. Adjoin $j$ to the
original list at $U'$ and freeze $j$ to its center.
The preceding single-shape argument preserves the
cross estimate. Move the selected shapes back to $U$
and apply (5) at the frozen $j$. The same proof uses
a list of size $L+1$ in the intermediate estimates,
which changes none of the bounds since $L+1\le 2V^{1/8}$.
For the two spectral tests at the frozen $j$, the bound
on the low value follows by two applications of (4)
of the variation proof. The reciprocal fifth value is
at most $A_0\sqrt V+C h(L+1)$ by the sharper bound
following (7) there. Thus
$f_j(U',z)\le f_j(U,z)+C/L$ also for these translates.
Summation and integration prove (4).

In particular for a fixed sufficiently large $C_1$ and
each such $U'$, the weight of the retained draw at $U$
satisfies

$$
 \boxed{\prod_{i\ \mathrm{chosen}}\frac{f_i(U,z_i)}{M(U)}
 \le C\prod_{i\ \mathrm{chosen}}
      \frac{f_i(U',z_i)+C_1/L}{M(U')+C_1 V/L}.}                      \tag{5}
$$

Indeed each numerator is bounded by its indicated
replacement and the ratio of the new denominator to the
old is at most $1+C'/L$, using $M(U)\ge\theta V$.
The right product without $C$ sums and integrates to
one for each $U'$ over all ordered independent draws,
including repeats, using the same Haar balls at $U'$.
This is where the dependence on the exterior is paid.

## 5. Lower bound for the conditional vacuum

Now fix the ordered list, centers and all exterior links.
The remaining variables run over a product of the indicated
balls. If there is a successful reference in this product,
fix one such $U$ for the following comparison. Denote other
fillings by $U'$ and use $P,Q$ frozen at this $U$. Write
$d\lambda$ for product Haar on the variable links restricted
to the balls and $w_\beta$ for the full gauge density.
Let

$$
   b(U')=|\det_Q QD(U')Q|^{1/2}.
$$

The factor $b$ agrees with the fixed hard determinant using
$A'$ since chirality restricts unitarily to $Q$.
For every filling, the product of square roots of all
but the four smallest singular values is at most $C b(U')$.
Indeed the block elimination factors of $A'$ are triangular
with off-diagonal block $R_B A'P$ and its adjoint, of rank
at most four and norm $O(hL/\sqrt V)$ by (7) in the
variation proof. Each triangular matrix is the identity
outside a subspace of dimension at most eight, with
operator norm at most two. Its action on every exterior
power has norm at most $2^8$. The diagonalized matrix has
its four smallest singular values on the Schur space since
$C(V^{-3/4}+hL/V)=o(V^{-1/2})$ and the hard gap is at least
$c V^{-1/2}$. Taking the exterior power of order $12V-4$
and then the square root proves the assertion.

Normalize $w_\beta b\,d\lambda$ on this product.
By (10) of the variation proof its density relative
to a product probability is between two fixed positive
constants. Explicitly the product uses the individual
hard determinant ratios and the affected gauge factors
on each shape. No face touches two different shapes.
Each individual probability has density bounded above
and below by fixed positive constants against normalized
Haar on its own balls. The hard log ratio is $O(h)$.
The affected gauge exponents change by $O(\beta h^2)=O(1)$
on a fixed number of faces, and the original smooth
collar is bounded below there. No uniform bound on the
product of these individual density ratios is used.

For a good $i$ the variance of $V(S_i-S_0)$ in this
individual probability, with the squared Hilbert–Schmidt
norm on the four-dimensional matrices, is at least $c h^4$.
In fact [the single variation formula (7)](overlap_many_links_dec12.md)
gives a holomorphic bound $V\|S_i-S_0\|\le C$ on a fixed
complex polydisc at the reference. Only the two exterior
$P K_i$ legs enter this bound, so $V\sigma$ need not be
bounded. The mixed derivative from §2 thus retains at
least half its lower bound in one real scalar component
on a sufficiently small neighborhood. To use coordinates
at the ball center, use the same two unit axes there.
The chart transition on each link has first derivative
$1+O(h)$ there in left coordinates. The two differentiated
links are distinct, so there is no mixed derivative of
the coordinate change. Bounded third derivatives follow
from the same holomorphic estimate. Choose the scalar
component by a unit real Hilbert–Schmidt functional at
the reference. Its mixed derivative therefore has fixed
sign and modulus at least $c$ throughout the center cube
of side $c' h$ inside the balls.

The individual probability dominates a constant times
uniform probability on this cube, including the Haar
Jacobian. In the two indicated independent real coordinates
choose opposite outer quarters, keeping the other variables
fixed. The four-corner alternating difference of the scalar
component has modulus at least $c''h^2$ by integrating its
mixed derivative. Subtracting any constant leaves the
difference unchanged. Squaring, bounding by four times
the sum of squares and averaging the four corners over
their quarters gives the variance lower bound, by taking
the infimum over constants.

Under the product probability the variances of the $L$
matrix increments add. The squared norm of their sum
plus the constant $V S_0$ therefore has expectation at least
$c L h^4$, since at least $\theta L/2$ shapes are good.
By (10) there the $L^2$ error in replacing this sum by
$V S$ is at most $C h^2 L V^{-1/4}+C V^{-27}=o(h^2\sqrt L)$.
The four singular values of $S$ coincide. Thus
$p_0(U')=b(U')\|S\|_{\rm HS}^2/4$, including at zeros.
Returning to the actual conditional density gives

$$
 \boxed{\int p_0 w_\beta\,d\lambda
        \ge \frac{c L h^4}{V^2}\int b w_\beta\,d\lambda.}            \tag{6}
$$

## 6. Integration of the field-dependent selection

For fixed ordered list, centers and exterior as above let
$W$ be the left product of (5) with an indicator requiring
(1) and a successful draw, and let $W'$ be the right
product without the outer constant. From (5),
$W(U_1)\le C W'(U_2)$ for **every** pair of fillings in
the same balls. One may apply §4 starting at any successful
$U_1$, independently of the reference used to prove (6).
Hence by the upper comparison with $b$ and (6),

$$
 \int W p_h w_\beta\,d\lambda
   \le C\,\frac{V^2}{L h^4}
              \int W' p_0 w_\beta\,d\lambda .
$$

Indeed put the supremum of $W$ outside the left integral
and bound it by $C W'$ pointwise on the right. The
inequality also holds on products with no successful
reference. Neither that supremum nor the chosen reference
has to be integrated as a function of the exterior.

Now integrate exterior Haar, centers with the common
inverse Haar ball volumes, and sum over the ordered lists
with the separation property. By symmetry of the ball
density this restores $d\nu_i(z_i\mid U_i)$ on either
side. The left side counts each field in (1) with weight
at least $1/2$ by §3. The right side counts each field
with weight at most one by the normalization following
(5). All tests use finite-dimensional spectral projections
on separated sets, and the derivative lower test uses a
maximum on compact unit spheres. They are measurable.
This proves (2).

The estimate gains a growing factor on every field class
(1) after integration. It does not bound the unrestricted
one-mark odds by a constant. In particular, two or more
quartets below the hard threshold and separated chiral
profiles require further analysis.

[Finite checks](check_overlap_joint_opening_dec12.py)
test the selection weights, repeated lists, product
variances, mixed differences and singular coefficients.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
