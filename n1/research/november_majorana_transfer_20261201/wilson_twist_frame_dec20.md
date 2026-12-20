# A real rotation across all three Wilson spin seams

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Input main
**d6806aaa503ba15f19d2b88d72c5a8fe678c0e01**.

Use [the two pressure readings (1)–(5)](wilson_twist_kinetic_dec20.md)
at **bb15ba6ca92339f9f19f9456989a2b985fecfe10**.
Our purpose is to construct one trial multiplication for the
whole signed partition comparison, including near the additive
mass shift. We first work at identity gauge links. Set
$A=N^2$ for the area of a plane in the spatial torus,
$L=\lfloor\beta^{1/32}\rfloor$ and $P=L^2$ for a transverse
patch width. The temporal extent stays $N$. Thus $L^4\le N$
eventually. Constants can depend on the compact mass interval
$J\subset(-1,\infty)$ and the logarithmic coupling bound.

## 1. The flat conjugations

Let $S$ denote the positive matrix of conjugation by the
all-antiperiodic spatial density $F_4$ on the operator
column $c,(c^\dagger)^T$ at identity links. Let $S_\eta$
be the corresponding flat matrix with any spatial signs.
There are twelve complex slots per spatial site. By the
[canonical product (1) and (3)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
and [the free symbol (4)–(5)](../joint65_20261211/wilson_fock_limit_dec12.md)
the matrices and their inverses have norms at most $C_J$.
Indeed the spatial Wilson block is
$$
   B_m=(m+4)1-\tfrac12
         \sum_{j\ {\rm spatial\ axes}}(T_j+T_j^\dagger),
                     \qquad (m+1)1\le B_m\le(m+7)1 .
$$
This is the half sum of squared differences for the
[November Wilson shifts, lines 21–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L55)
with the remaining diagonal $1+m$.
The other input to the product is the nearest-neighbor
pairing matrix $A_{\rm can}$ of
[signed pressure (2)](wilson_signed_pressure_dec12.md).
The two reciprocal branches are $e^{\pm E_m(k)}$, with
$$
 E_m(k)\ge c_J |k|,\qquad k\in[-\pi,\pi]^3
$$
by free symbol (5) and the bounded energies. In the
all-antiperiodic spatial grid each component is an odd
multiple of $\pi/N$ modulo $2\pi$, so there is no zero
energy, including $m=0$.

Write $\mathcal C$ for exchange of the annihilator and
creator blocks followed by complex conjugation. Adjointing
the conjugation relation gives
$\mathcal C S\mathcal C^{-1}=S^{-1}$. Put
$$
                     Q=\operatorname{sign}(\log S).
$$
Thus $Q$ is a Hermitian involution commuting with $S$ and
$\mathrm i Q$ is real in the fixed real subspace of
$\mathcal C$. Each acts identically on the three colors.
For $d(x,y)$ the spatial graph distance and $Q(x,y)$
the site block we have
$$
 \boxed{\displaystyle
       \sup_x\sum_{y\ {\rm sites}} d(x,y)^2
                 \|Q(x,y)\|_{\rm HS}^2\le C_J .}                    \tag{1}
$$
To prove it, on the punctured momentum torus
$$
 Q(k)=\frac{S(k)-S(k)^{-1}}{2\sinh E_m(k)} .
$$
The numerator and its first derivatives are bounded by
the explicit symbol and the denominator bound on $B_m$.
The numerator has norm $2\sinh E_m(k)$, so the denominator
is also Lipschitz with a uniform constant. For neighbors
$k,k'$ on the grid, subtract the two normalized numerators
using the denominator at $k$ and the reverse triangle
inequality. This gives
$\|Q(k')-Q(k)\|_{\rm HS}\le C_J/(N|k|)$,
including across momentum wraps. The number of grid points
with $j\le N|k|<j+1$ is at most $C(j+1)^2$ by disjoint
constant-radius cubes in scaled momentum, and $N|k|\ge1$.
Thus $N^{-3}\sum_{k\ {\rm momenta}} |k|^{-2}\le C$.
One step of momentum difference multiplies a site kernel
by a phase difference of magnitude
$2|\sin(\pi(x_i-y_i)/N)|$ in that axis. It dominates
four times the shorter coordinate distance divided by $N$.
Use Parseval in each axis and the square of the sum of
three distances to obtain (1).

## 2. A rotation on a finite set of layers

Put all changed seams between $N-1$ and zero in their
coordinates. For an axis with changed sign and coordinate
$0\le j<N$, take
$$
           \theta_i(j)=\pi(1-j/L)_+ .
$$
Use zero on unchanged axes. At site $x$ take
$\theta(x)=\sum_{i\ {\rm spatial\ axes}}\theta_i(x_i)$,
and let $C_\theta,D_\theta$ multiply by its cosine and
sine, respectively. Define the real operator
$$
                 R_0=C_\theta+\mathrm i D_\theta Q .
$$
The order here matters. We claim
$$
 \begin{aligned}
 \|S_\eta R_0-R_0 S\|_{\rm HS}^2&\le C A/L,\\
 \|R_0R_0^\dagger-1\|_{\rm HS}^2&\le C A/L .                         \tag{2}
 \end{aligned}
$$
Indeed for $f=C_\theta,D_\theta$ a nearest-neighbor hop
$T_j^\eta f-f T_j$ has nonzero differences on at most
$C A L$ bonds and every difference is at most $\pi/L$.
Across the changed seam the angle jumps by exactly $\pi$,
cancelled by the relative spin sign. The same computation
holds on reverse hops. This estimate passes to $S_\eta f-f S$
by the product rule and
$B_{m,\eta}^{-1} f-f B_m^{-1}
=-B_{m,\eta}^{-1}(B_{m,\eta} f-f B_m)B_m^{-1}$,
also for the transposed real blocks. Since $Q$ commutes
with $S$ this proves the first line.

The defect in the second line has site kernel
$\mathrm i\sin(\theta(x)-\theta(y))Q(x,y)$.
Along a shortest path the change of angle **modulo $\pi$**
is at most $\pi d(x,y)/L$. At least one site belongs to
the union of the changed strips of width $L$ for a nonzero
entry. Use (1), Hermiticity and the bound $3A L$ on the
number of these sites. This proves (2) without a derivative
bound on a gap closing at zero momentum.

## 3. Disjoint patches and exact orthogonality

Within a changed axis strip $[0,L)$ use disjoint transverse
squares of side $P$ formed by consecutive full intervals
of length $P$ in $[L,N)$, ignoring the final remainders.
Thus none of the retained sets meets another axis strip.
Denote the resulting $L$ by $P$ by $P$ boxes by $\Omega$.
There are at most $3A/P^2$ boxes. On each one compress
$R_0$ to the sites of the box, and use identity elsewhere.
Call this direct sum $R_1$. Then
$$
                         \|R_1-R_0\|_{\rm HS}^2\le C A/L.            \tag{3}
$$
There are at most $C N L(P+L)$ omitted strip sites.
Their row errors cost at most a constant per site by the
norm bound on $R_0$, and $L^4\le N$. The retained rows
lose only $\mathrm i D_\theta(x) Q(x,y)$ at $y$ outside
the same box. For an exit through the normal coordinate,
$|D_\theta(x)|\le\pi d(x,y)/L$ since the sine vanishes
at coordinates zero and $L$. Sum by (1). For an exit in
a transverse coordinate let $j\ge1$ be the distance to
the outside of that transverse interval. Equation (1)
bounds the row loss by $C/j^2$ in squared norm. There
are at most $2L P$ sites at any such distance in a box
for each transverse coordinate. Summation costs $C L P$
per box, at most $C A L/P=C A/L$ in all.

It follows that $\|R_1 R_1^\dagger-1\|_{\rm HS}^2\le C A/L$
by (2)–(3) and $\|R_0\|,\|R_1\|\le2$. On a single color
of each box take a real singular value decomposition in
a real orthonormal basis fixed by $\mathcal C$. Replace
the singular values by one. The squared error is bounded
by the sum of $(s^2-1)^2$ over singular values $s$ since
$(s-1)^2\le(s^2-1)^2$. If the orthogonal matrix obtained
has negative determinant, flip one direction, costing
at most two more in Hilbert–Schmidt norm on that box.
Repeat the same result in each color. The possible additional
squared error is at most a constant times the number of
boxes after the squared triangle inequality. The resulting
$R$ is identity outside the patches, is real, and has
positive determinant on each one-color real space. It obeys
$$
 \boxed{\displaystyle
       \|R^\dagger S_\eta R-S\|_{\rm HS}^2\le C A/L .}               \tag{4}
$$
This follows from (2)–(3), orthogonality and the uniform
norms of the conjugation matrices. No lower bound on a
singular value of $R_0$ was used.

## 4. Implementation and gauge covariance

For a real orthonormal pair of linear canonical rows let
$a_i,a_j$ be the corresponding self-adjoint operators, so
$\{a_i,a_j\}=0$ and $a_i^2=a_j^2=1/2$ by the canonical
relations. Conjugation by $\exp(\varphi a_i a_j)$ sends
$a_i$ to $a_i\cos\varphi-a_j\sin\varphi$ and $a_j$ to
$a_j\cos\varphi+a_i\sin\varphi$, by the commutators.
Every determinant-one real orthogonal matrix is a product
of these rotations, by eliminating successive columns.
Use the identical product for each color, taking the sum
of the three generators inside each exponential. It is
invariant under a common real adjoint rotation and each
factor is even. Choose the order to implement $R^\dagger$
on the column, since the matrices of successive conjugations
of a column multiply in reverse operator order. Denote the
operator by $U^0$ on the patch. With this order the positive
Fock operator $(U^0)^\dagger F_\eta U^0$ has column matrix
$R^\dagger S_\eta R$ at flat links.

On actual spatial links choose the increasing-coordinate
tree inside each box with a corner as root, and use its
adjoint transports from every site to this root as the
change of frame on the column. In that frame perform $U^0$,
then undo the frame. The site rotations are implemented by
the exterior powers of the ordinary spin-independent color
matrices. For the column matrix, if $H$ is the diagonal
array of transports to the root, the resulting inverse
rotation is
$$
                          R(U)=H^\dagger R H
$$
on that box, and identity off the union. Under a site gauge
change the two root factors cancel by common-color
invariance. Thus the multiplication on Fock space is
equivariant including its phase, since we conjugate the
specified operator by an actual exterior representation.
It equals $U^0$ at identity links. There is no wrap on
any internal bond of a box. Site spin signs need not
be incorporated into the transports in this seam placement.

Each box uses $L P^2=L^5$ sites and at most this many tree
bonds. Each site exterior representation uses the six
annihilation modes, and its matrix entries are minors of a
matrix with entries quadratic in fundamental coordinates
per tree bond, of degree at most twelve per bond. Including
both frame changes gives degree at most $24 L^5$ per bond.
Thus the hypotheses of [kinetic (2)](wilson_twist_kinetic_dec20.md)
hold for their product. The estimate (4) is at identity
links. Applying the pressure tangent requires an estimate
of the **interacting** spatial reading.

[Finite checks](check_wilson_twist_frame_dec20.py) test the three
seam planes, torus geometry, canonical adjoints, spin
rotations and order.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
