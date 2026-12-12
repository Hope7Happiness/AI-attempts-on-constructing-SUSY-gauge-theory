# The gauge field of a growing ordered block and a two-loop test of the next action

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14–C18, ordered gauge output. Input main **e2c0e78b887cf0c8b8591b9bfafae6c57f13b829**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. The original block and two readings

Use the [same-mass thermal measures](thermal_mass_response_dec12.md)
on $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a compact positive
interval, with the antiperiodic temporal spin seam and periodic
gauge links. Use the signed Wilson denominator on a fixed compact
mass interval $J\subset(-1,\infty)$, and the original overlap
collar and half-overlap exponent on $0\le m\le1$.
Keep $\ell=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/\ell$.
For a ternary width $1\le R\le\eta^{-1/4}$, put $V_R=V/R^4$.
The [Wilson gauge step](wilson/inputs/04_exact_blocking.md)
and the [overlap gauge step](../overlap_adjoint_20261205/uv20_exact_blocking.md)
give each coarse link as the ordered product along its $R$ fine
links. We use precisely these links after integrating all other
variables.

For a fixed contractible coarse path $\gamma$ drawn on the unit
grid with a bounded filling, let $J_\gamma$ be its boundary
current, the signed number of traversals on each positive coarse
edge. For its translated fundamental holonomy $U_{\gamma,x}$
put $E_{\gamma,x}=1-\operatorname{tr}_{\mathbf2}U_{\gamma,x}/2$.
Let

$$
 G_3(0)=\int_{[-\pi,\pi]^3}
 \frac{d^3 k}{(2\pi)^3\,4\sum_{i\ \mathrm{three\ axes}}\sin^2(k_i/2)} .
$$

This is finite and positive by radial integration at zero. The
coarse vacuum reading is, for any fixed spatial loop in one
Wilson slice or any fixed spacetime loop on overlap,

$$
 \boxed{\frac{\beta}{R}\langle E_{\gamma,x}\rangle_m
 =\frac32 G_3(0)\|J_\gamma\|^2+
 O_{\gamma,J}\left(R^2\sqrt\eta+\frac{\log(2R)}R\right).}             \tag{1}
$$

The coefficient counts the squared current, including cancellations
and multiplicities. A joint law for plaquette vectors and the
precise finite-$R$ covariance follow below. All spacetime
orientations on **both** routes obey an absolute exceptional
estimate in original vacuum units including saturation. We use
no positivity of the Wilson history.

For the $1$ by $1$ square and the $1$ by $2$ rectangle in the
same coarse spatial plane, let the subscripts indicate lengths
in **coarse** links. If $R\to\infty$, $R^4\eta\to0$, then

$$
 \boxed{\frac{\langle E_{1,2}\rangle_m}{\langle E_{1,1}\rangle_m}
                   \longrightarrow\frac32 .}                       \tag{2}
$$

On the other hand the same ratio formed from elementary loops
of a fresh original thermal regulator on the coarse lattice has
limit at least $8/5$ on any of the same logarithmic families,
independently of its mass in the allowed intervals. The ratio
of two expectations uses one original vacuum in each test.
Thus readjusting a scalar plaquette coefficient and an allowed
mass in that family cannot reproduce even these two relative
readings of the actual integrated output. This tests the
unmodified ordered links. Generated interactions and changes
of observables in a renormalized action remain available.

## 2. Uniform covariance on the entire coarse grid

Use one real color. Let $B$ be the periodic fine curl and $P$
the orthogonal projection onto its range, as in [the rectangle
proof (5)](creutz_response_dec12.md). Use $B_R$ for the periodic
curl on the coarse grid of period $N/R$ in **unit** edge
coordinates. The map $A$ sums fine face values over the $R$
by $R$ filling of each positive coarse face. Then

$$
 \boxed{\left\|\frac1R A P A^*-G_3(0) B_R B_R^*\right\|
                    \le C\frac{\log(2R)}R .}                        \tag{3}
$$

The norm is the Euclidean operator norm on all coarse face
coordinates. First, $AB=B_R L$ where $L$ sums fine edges over
each coarse edge, by telescoping. Define
$\omega_i(k)=4\sin^2(k_i/2)$ and
$\omega(k)=\sum_{i\ \mathrm{axes}}\omega_i(k)$. At fine gauge
momentum $k\ne0$ the nonzero squared singular values of $B$ are
$\omega(k)$, so $P=B\omega^{-1}B^*$ in Fourier coordinates
with the inverse set to zero at $k=0$. Thus the matrix in the
first term of (3) at coarse momentum $q$ equals

$$
 B_R(q)\operatorname{diag}(\Lambda_i(q))B_R(q)^*,\qquad
 \Lambda_i(q)=\frac1{R^5}
   \sum_{\substack{R k=q\ \bmod 2\pi,\ k\ne0\\
                       \mathrm{fine\ gauge\ momenta}}}
   \frac{\left|\sum_{n=0,\ldots,R-1\ \mathrm{edge\ steps}}e^{ink_i}\right|^2}
        {\omega(k)} .                                                 \tag{4}
$$

Indeed the unitary Fourier transform gives a factor
$\sqrt{V_R/V}=R^{-2}$ for each downsampling and the sum over
the $R$ steps for the corresponding edge. The fine inverse is
diagonal in the edge directions. The zero coarse momentum is
annihilated by $B_R(0)$.

For $q\ne0$ fix the longitudinal momentum $k_i$, and put
$\alpha=\sqrt{\omega_i(k)}$. The transverse average in (4)
has the bound

$$
 \left|\frac1{R^3}\sum_{\substack{R k_\perp=q_\perp\ \bmod 2\pi\\
                                     \mathrm{transverse\ grid}}}
 \frac1{\alpha^2+\omega_\perp(k_\perp)}-G_3(0)\right|
 \le C\left(\alpha+\frac{\log(2R)}R+\frac1{R|q|^2}\right).             \tag{5}
$$

Here $\omega_\perp$ sums the three transverse terms and the
representatives are in the principal cube. The continuum cost of
adding $\alpha^2$ in the denominator is bounded by
$C\int_0^{6}\alpha^2/(\alpha^2+u^2)\,du\le C\alpha$.
At distance $u$ from zero the gradient of the massive integrand
is at most $C/u^3$. Sum the cell oscillations outside distance
$10/R$ to get $C\log(2R)/R$. The bounded number of remaining
cells have total integral at most $C/R$. At any grid point
$|k|\ge |q|/R$, so their sampled sum costs at most
$C/(R|q|^2)$. This proves (5) even for a vanishing transverse
shift.

The longitudinal weights are the squared geometric sums divided
by $R^2$ and sum to one by Fourier orthogonality. Their weighted
mean of $\alpha$ is at most $C\log(2R)/R$. In fact at
$k_i=(q_i+2\pi n)/R$ in the principal interval the geometric
sum is at most $C R/(1+|n|)$, and $\alpha\le C(1+|n|)/R$.
Multiply (5) by these weights and use
$\|B_R(q)\|^2=\omega(q)\le\min(16,|q|^2)$. This proves (3),
including arbitrarily small coarse momenta.

For a fixed signed filling vector $w$ in coarse face coordinates
put

$$
 \mu_R(w)=\frac3{2R}\,w^T A P A^*w
  =\frac32 G_3(0)\|B_R^*w\|^2
       +O_w\left(\frac{\log(2R)}R\right).                            \tag{6}
$$

If $w$ fills $\gamma$, $B_R^*w=J_\gamma$. Different fillings
have identical projected values because $AB=B_R L$.

## 3. A uniform filling estimate at the retained roots

For each loop translate at a coarse site $x$, take its fine
support enlarged in all directions by $C_\gamma R$, with the
constant fixed below. Denote this box by $\mathcal D_x$. For
arbitrary fundamental links,

$$
 E_{\gamma,x}\le C_\gamma R\sum_{f\subset\mathcal D_x\ \mathrm{faces}} E_f,
 \qquad
 \frac1R\sum_{x\ \mathrm{coarse\ sites}} E_{\gamma,x}
                   \le C_\gamma\sum_{f\ \mathrm{fine\ faces}} E_f .   \tag{7}
$$

Here $E_f$ is the single fine face deficit. We use the geometric
argument of the [four-dimensional filling estimate (2)](../overlap_adjoint_20261205/carry_loop_filling.md).
For clarity, first apply it to each elementary coarse face.
Its boundary consists of two coordinate-monotone paths of
length $2R$ each from one corner to the opposite one. The
operator chord is $\sqrt{2E}$. At dyadic side $s$ translate
the current loop by a fresh vector uniform on
$\{0,\ldots,2s-1\}^4$ along ordered steps and fill the strip
between its two positions. The current displacement has atom
probabilities at most $s^{-4}$, support of radius $Cs$ and
is independent of the next displacement. This holds at $s=1$
with displacement zero and iterates by convolution.
Each strip costs at most $CRs$ face occurrences. For a prescribed
face there are at most $Cs$ eligible initial edges in its
$Cs$ neighborhood by monotonicity, at most $Cs$ steps of the
new displacement and at most a fixed number of initial offsets
for each pair. Thus the expected multiplicity vector at that
side has maximum at most $C/s^2$ and Euclidean norm at most
$C\sqrt{R/s}$. Stop at the first dyadic side at least $R$.
Its translated square filling has $R^2$ terms and maximum
expected multiplicity $C/R^2$. Summing norms gives $C\sqrt R$.
The chord inequality along each strip follows by cancellation
of the successive connectors and unitarity, with no commutation
of group factors. Average this inequality and apply Cauchy–Schwarz.

For a general fixed closed coarse word, lift it into the local
grid. Sort its letters by coordinate, using adjacent interchanges
in different directions and cancellation of adjacent inverses.
It contracts by a fixed number of coarse squares, counted with
multiplicity. The same argument controls each of them inside
$\mathcal D_x$. This gives the first bound in (7). These boxes
have bounded overlap since roots are spaced by $R$, proving
the second. This spacing is essential.

For an open chart retain only the loops with their enlarged boxes
internal to one chart box. On any real edge array $X$ the
linearized form of (7) is

$$
 \frac1R\sum_{x\ \mathrm{retained}}
    |w_x^T A B X|^2\le C_\gamma \|B X\|^2,                            \tag{8}
$$

where $w_x$ is the translated filling and the right side uses
only the internal curl. Take links in one common one-parameter
subgroup, divide the chord inequality squared by the square of
the parameter and take it to zero. The entire contraction
remains inside its specified box. Thus if $P_{\rm box}$ is the
direct sum of internal curl projections, extended by zero,
the map with rows $w_x^T A P_{\rm box}/\sqrt R$ on retained
sites has norm bounded independently of $R$. The same statement
with $P$ holds on the full grid by (3) or (7). Any fixed finite
family of words, including fixed stems and their reverses,
obeys the corresponding stacked bound.

## 4. Exponential comparison on the actual coarse lattice

For deterministic real $|a_x|\le1$ define

$$
 S_R=\sum_{x\ \mathrm{coarse\ sites}}a_x
           [\,(\beta/R) E_{\gamma,x}-\mu_R(w)\,].
$$

Use the [all-degree product $C(u')$ and the same-mass
comparison (1), (5)](thermal_mass_response_dec12.md) at
$0<u'\le\eta^{1/4}$. For real $|z|\le c_\gamma$,

$$
 \boxed{\frac1{Z_m}\int C(u')e^{z S_R}\,d\mu_\beta
 \le\exp\{C_{J,\gamma} V_R(R^4\eta+z^2)\}.}                            \tag{9}
$$

Here $d\mu_\beta$ is the route's own gauge weight times Haar.
The right side is also an upper bound for the modulus of an
integral with complex marker of real part $z$, with any density
of modulus at most $C(u')$. This supplies a restricted upper
estimate of the type in the November QCD [pressure Budget,
lines 81–94](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L81-L94).
We use the actual vacuum at zero for the unmodified coefficient.
We do not assume a complex scalar extraction for all parameters.

By (7) the large-energy complement of the [quadratic
comparison (2)](signed_clover_contact_dec12.md) again costs
at most $e^{-V}$ for small fixed $c_\gamma$. On the retained
energy shell we may pass to pure partition units at log cost
$C_J V\eta$. Translate the product partition of sides
$[\ell,2\ell]$ uniformly in fine coordinates. The fraction
$\rho$ retaining $\mathcal D_x$ is the same for each $x$ and
is at least $1-C_\gamma R/\ell$. The sum $S_R$ equals the
translation average of the retained sums divided by $\rho$.
Apply Jensen **before** dropping any crossing weights.
For a fixed translation use the good-box criterion
$\beta E_{\rm box}\le A_0 v$ at volume $v$ from the [open
Gaussian comparison (2)–(4)](creutz_response_dec12.md).
In a bad box (7) spends at most a quarter of the gauge action
after reducing $c_\gamma$. The centering costs at most $Cv$
by (6).

In a good chart with $\max_e |X_e|\le d$ and
$\sqrt\beta\,d^2\le C_{A_0}/\ell$, expand the product of at
most $C_\gamma R$ link exponentials. Since $R d\to0$, the
difference from identity plus its linear term has norm
at most $C_\gamma R^2d^2$. The chord of the loop times
$\sqrt{\beta/R}$ consequently differs from the length of

$$
 Y_x=\sqrt{\beta/R}\ w_x^T A B X
$$

by at most $\delta=C_{A_0,\gamma} R^{3/2}/\ell$, using three
real colors in the chart. In particular the mark differs from
$|Y_x|^2/2$ before centering by at most
$C\delta(1+|Y_x|^2)$. Keep this upper error **on the retained
coordinates**. With the Gaussian precision correction
$1-C_{A_0}/\ell$ already included, the one-color covariance
of the stacked $Y_x$ has norm at most $C_\gamma$ by (8).
The error tilt therefore costs $C|z|\delta V_R$ in log. Indeed
in standard normal coordinates all the quadratic matrices of
the tilt and its positive error have bounded norm before their
scalar coefficients and rank at most the number of retained
coordinates per color. For a matrix eigenvalue $\lambda$ of
the total quadratic written with factor $1/2$,
$-\log(1-\lambda)/2=\lambda/2+O(\lambda^2)$ for
$|\lambda|\le1/2$. The total log remainder costs $C_\gamma V_R z^2$.

For the linear term compare the two covariances **on the retained
list** with identical rows $w_x^T A/\sqrt R$. Before the precision
correction their difference has rank at most
$\operatorname{rank}(P-P_{\rm box})\le CV/\ell$ by [restriction
of periodic curls](creutz_response_dec12.md). Both covariances
have bounded norm by (8). Their difference thus has trace norm
at most $CV/\ell$, including when tested with the diagonal weights.
The precision correction costs $CV_R/\ell$ more. The periodic
diagonal gives exactly the retained centering in $S_R$ in three
colors. No common position of the coarse and chart grids is
needed. Also $\delta\le C R^4/\ell$. The good-box Gaussian
integral with the upper error tilt is bounded below by the
untilted mass times $e^{-Cv}$ by Jensen in each box. For
sufficiently large cutoff this $C$ is independent of the fixed
$A_0$. Choose $A_0$ large to absorb the bad alternatives by the
open comparison and sum over the partitions. The resulting
log bound is $C(V\eta+V_R z^2)$, proving (9).

## 5. Joint short-distance law and original denominators

On a fixed list of coarse loops based at one root by fixed coarse
paths, write their fundamental holonomies as
$q_0 1-i\boldsymbol q\cdot\boldsymbol\sigma$ with Pauli matrices
$\boldsymbol\sigma$. Replace the uncentered mark in §4 by any
real function of the list of $\sqrt{\beta/R}\,\boldsymbol q$
with absolute value and Euclidean Lipschitz constant at most
one, invariant under one common color rotation. Center by its
expectation on the three independent Gaussian columns with
one-color covariance

$$
 \left(\frac1R w_i^T A P A^*w_j\right)_{i,j\ \mathrm{loop\ labels}} .    \tag{10}
$$

Then (9) holds with constants for that fixed list. In fact the
same product expansion controls the based vectors themselves,
since stems and their inverses cancel linearly. On good boxes
(8) makes the weighted sum of retained tests
$C\sqrt{V_R}$-Lipschitz in standard normal coordinates. The
[independent rotation estimate](electric_thermal_law_dec12.md)
bounds its centered log moment by $CV_R z^2$. For the mean
comparison couple open and periodic values with common standard
normals on the fine face space. On the retained list the
difference of the stacked linear maps before the precision
correction has bounded norm by (8) and rank at most $CV/\ell$.
Its squared Hilbert–Schmidt norm is at most $CV/\ell$.
Cauchy–Schwarz bounds the weighted mean error by
$C\sqrt{V_R V/\ell}$ plus $CV_R/\ell$ for the precision.
After multiplication by $|z|$ these costs fit (9). For bad boxes
the bounded tilt costs $Cv$ and the product estimate is unchanged.

The limiting Gaussian loop law is obtained by assigning independent
centered Gaussian edge variables of variance $G_3(0)$ per color
and evaluating the signed coarse currents on them. In fact (3)
changes (10) to the Gram matrix
$G_3(0)(J_i^TJ_j)_{i,j\ \mathrm{loop\ labels}}$ with norm error
$C\log(2R)/R$. A null vector of this Gram matrix annihilates
the same combination of projected fine fillings by $AB=B_R L$.
On its orthogonal complement the limiting smallest eigenvalue
is bounded below at fixed list, since its integer currents
are fixed for sufficiently large coarse period. There the two
positive square roots differ in norm by $C\log(2R)/R$ for
large $R$. Indeed the difference $X$ of square roots solves
$S X+X T=S^2-T^2$ for these roots $S,T$ and equals the
integral of $e^{-uS}(S^2-T^2)e^{-uT}$ over $u\ge0$.
Coupling by common normals therefore costs $C\log(2R)/R$
in each Lipschitz expectation. The all-null case is immediate.

For either mark the following consequences hold.

* **Wilson spatial vacuum.** Take unit weights and paths in one
  spatial slice. In the spatial-centered representation with
  positive transfer $T$, the mark is a bounded real multiplication
  per retained slice at fixed cutoff. The same spatial sum $H$
  is inserted every $R$ temporal steps. The marked partition is
  $\|(T^R)^{1/2}e^{zH/2}\|_{2N/R}^{2N/R}$ for real $z$ in the
  physical Schatten norm. Thus the log is convex by three lines
  as in [the spatial tilt](creutz_response_dec12.md). Its derivative
  at zero is the signed expectation of $S_R$. Use (9) in both
  directions at $|z|=c_\gamma R^2\sqrt\eta$ and translation
  invariance. The error of one expected uncentered mark from
  its Gaussian value at (6) or (10) is $C R^2\sqrt\eta$.
* **Overlap vacuum and saturated law.** For all spacetime
  orientations and deterministic weights the positive normalized
  expectation of $|S_R|/V_R$ is at most $C R^2\sqrt\eta$ by
  (9), both signs and Jensen. The single-site conclusion follows
  in the vacuum at unit weights. The absolute-average assertion
  holds also at zero mass in the full top-word law at any ternary
  width $b\ge\eta^{-1/4}$ through $N/32$. Indeed the contact
  expansion costs at most $2^{12V/b^4} C(1/b)$ in the numerator,
  and the denominator is at least $2^{-6V/b^4}Z_0$ by [the
  terminal spectral identity](../overlap_adjoint_20261205/terminal_spectral_probability.md).
  Both additional log costs fit $CV\eta$. This includes every
  coefficient with the complementary weight of [the clover
  estimate (14)](signed_clover_contact_dec12.md). Fine translation
  invariance of the top law is not required.
* **Absolute excluded integral, either route.** Fix $q_0\ge0$ and
  $A_*>0$. Outside $|S_R|\le K V_R R^2\sqrt\eta$, the [mixed
  word integral (1)](mixed_stop_exclusion_dec12.md) with weights
  $N^{q_0 |F|}$ is at most $e^{-A_* V\eta}$, for $K$ sufficiently
  large independent of $R,N$. Here all coordinate subsets at
  every width at least $\eta^{-1/4}$ are combined, and $F$
  allows at most $\lfloor V\eta/\log N\rfloor$ earlier coordinates,
  keeping every cross contact. Apply (9) at the same two marker
  values with $u'$ the inverse of the first later width. The
  absolute clipped tail has exponent at most
  $(C-c_\gamma K)V\eta$. The cited expansion costs $C_{q_0}V\eta$
  in log. The assertion holds simultaneously for all the stated
  $R$, all $R^4$ choices of the origin modulo the coarse lattice
  and any fixed finite list of tests. The union costs only
  $O(\log N)$ in log. This estimate applies to Wilson temporal
  loops too, without taking a signed mean from the tail bound.

These arguments prove (1) by (6), and the same rate for the
bounded joint tests about the independent-edge Gaussian law.
They give a measurement of loops. No statement of independence
of the integrated link variables is needed.

## 6. The scalar mismatch

The squared current lengths are four and six, so the two leading
readings in (1) are $6G_3(0)$ and $9G_3(0)$. This proves (2),
for example for $R$ the largest ternary width at most $\eta^{-1/6}$.
Now take a fresh original regulator at period $N/R$ and
$\beta'/\log(N/R)$ in a compact positive interval. Apply (9)
and §5 with width one at that cutoff. Its periodic curl projection
in a given plane has diagonal tending to $p_0=1/2$. For the entry
between this face and its translate along the first axis of the
plane, let $x_i=\sin^2(k_i/2)$ and $S=\sum_{i\ \mathrm{axes}}x_i$
under uniform four-dimensional momentum. The integral is the
Riemann limit of the discrete projection entry by boundedness
and continuity off zero. By permutation symmetry set
$a=\mathbb E[x_1^2/S]$ and $b=\mathbb E[x_1 x_2/S]$. Then

$$
 \begin{aligned}
 a+3b&=\mathbb E x_1=1/2,\\
 p_1&=\mathbb E[(1-2x_1)(x_1+x_2)/S]=1/2-2(a+b)=-1/2+4b,\\
 b &\ge\frac{(\mathbb E x_1 x_2)^2}{\mathbb E[x_1 x_2 S]}
     =\frac{1/16}{2(3/8)(1/2)+2(1/2)^3}=\frac1{10}.
 \end{aligned}
$$

The inequality is Cauchy–Schwarz, using the one-coordinate
moments $1/2$ and $3/8$. Consequently the elementary rectangle
to square ratio tends to

$$
 \frac{2p_0+2p_1}{p_0}=16 b\ge\frac85>\frac32.                       \tag{11}
$$

This comparison concerns fresh original actions in the stated
domains. It leaves the coupled recursion with generated operators,
its tuning at fixed physical separation and the physical
normalization of all retained sources unresolved.

[Finite checks](check_blocked_curl_dec12.py) cover the alias sum,
the complete projected face covariance on small tori, the
squared currents and the moment inequality. The estimates uniform
in the block width are analytic.
