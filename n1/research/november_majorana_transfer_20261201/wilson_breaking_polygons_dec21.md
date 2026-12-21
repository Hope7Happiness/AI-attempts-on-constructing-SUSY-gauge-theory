# Full Wilson breaking with independently smeared spatial gauge observables

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18, D02, D03, E07 and E10. Li Botao, operator. OpenAI Codex
GPT-6 /root, 21 December 2026 UTC. Main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. The physical coefficient

Use [tree Ward §1](wilson_tree_ward_dec21.md)
at **f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17** and
[critical products §§1–2](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.
Take one complete Wilson breaking $B/(g a^{9/2})$,
$k$ equations, $l$ ordinary gluinos and $h$ standalone
spatial gauge observables. Their respective site weights,
including physical four-volume, are
$$
                 a^{-1/2}/g,\quad a^{3/2},\quad a^{5/2},\quad a^4 .
$$
The two field lists use the same spatial ternary transport
to the corner root on each time slice with side $b\le C_0/a$
dividing $N$, then bounded deterministic spin-color covectors.
Keep the joint equation subtraction, all ordered partners,
all temporal Haar projections, the signed $Z_1$, negative
Majorana exponent, original charge divisor, periodic links
and spatial spin, antiperiodic time. Take $|m|\le1/2592$,
$a=(36\cdot3^j)^{-1}$, $L=3^s\ge4R+4$, $N=L/a$,
$\beta=4/g^2=4\log N$ on $N^4$.

Each gauge observable at its own spacetime anchor is a
bounded gauge-invariant Borel function of finitely many
closed spatial axis-parallel polygons, with fixed real
offsets, rounding, common subdivision and support margin
as in [polygon norm §1](wilson_polygon_norm_dec21.md)
at **3fe70825547148256508ea2f3b9f7f6f776699d6**.
Their anchors are independent arguments of the same
smooth test $\Phi$ supported in $[-R,R]^4$ per argument.
For $\mathcal T(\Phi)$ use the maximum of the sup norms
after applying $(1-\Delta)^4$ in any subset of the
original spacetime arguments including the empty subset,
where $\Delta$ is the four-dimensional Laplacian.
The reading $\mathcal B(\Phi)$ includes all coincidences
and repeated bonds. For every fixed $k,l,h$ we have
$$
 \boxed{\displaystyle
          |\mathcal B(\Phi)|\le o(1)\mathcal T(\Phi)
       \quad\text{at }s=j\quad\text{and at fixed }L
                       \text{ followed by }L\longrightarrow\infty.} \tag{1}
$$
The estimate is uniform in the mass and bounded data for
fixed geometry. The inner limit is zero at every allowed
fixed $L$. No critical zero or extra spin sign in the
denominator has been assumed.

## 2. Contacts, spacetime modes and exterior powers

Use the actual signed determinant expansion of critical
products (3). Write $q$ for the number of equations
hitting breaking slots and $p=l-k+q$ for the number
of remaining ordinary fields. Remove the other mixed
pairs, whose common transports cancel and whose weights
give bounded $a^4$ sums. Use tree Ward §1 to expand the
test **before** imposing contacts. The sum of absolute
mode coefficients times one plus the breaking frequency
length is at most $C\mathcal T(\Phi)$. For each mode a
gauge anchor has a bounded time sum with weight $a$ and
spatial weights bounded by $C a^3$. Split each cylinder
into its constant Haar mean and centered part, summing
out all constant anchors. Without centered factors apply
[the fixed-volume and joint theorem (2)](wilson_diagonal_planes_dec21.md)
at **10f2fd86329323aadeb673d03d81936e966a5838**.
Equivalently for this term integrate the constant factors
in the original tests by their finite sums before taking
modes. In the estimates below we thus have at least one
centered cylinder, with multiplication $M$ of polygon norm
§1 on its slice. All statements about times allow ties.

For a normalized interval $V$ of width $w$ in kinetic
centering use $T,\tau,\rho=T^N/Z_1$ as in
[the endpoint theorem (1)](wilson_breaking_ends_dec21.md)
at **bfec2e45032674df3e371a4f41a859ce97cb17a9**.
If $\|V\|_{N/w}\le C_1$ and
$\|V\rho^{(N-2w)/(2N)}\|_2\le C_2$, then for $0\le\alpha\le1$,
$$
 \|V\rho^{\alpha(N-2w)/(2N)}\|_u\le C_1^{1-\alpha} C_2^\alpha,
 \qquad
          1/u=(1-\alpha)w/N+\alpha/2 .                             \tag{2}
$$
Use the same interpolation as endpoint theorem (8), also
for a left gap by adjunction. This uses exactly
$\alpha(N-2w)/2$ blank steps in that gap, since
$1/u=w/N+\alpha(N-2w)/(2N)$. With the remaining normalized
intervals and powers, Schatten Hölder has reciprocal sum
one. The same formula applies to a single normalized half
with $w=1/2$, including rectangular maps.

A standalone centered slice can use $C_1=C$ and
$C_2=C\beta^D a$ at either end. In fact for
$M G/\sqrt\tau$ these are polygon norm (1) and its
direct norm bound. The other half has unit $2N$ norm.
For a full slice, interpolate that half with $M$ at
parameter $(N-2)/(N-1)$ and restore the other half.
Here $a^{-1/(N-1)}$ is bounded. The same half estimate
applies at an extreme slice containing other bounded
multiplications, since $M$ is scalar on the coherent
matrix. At fixed $L$ the bound $C_L\beta^D a$ already
holds in exponent $N$ for the standalone slice.

Order times on the lift containing the support, using
the fixed cutoff of tree Ward §1 with margin at most one,
and allow the fixed offsets of the local templates.
The unoccupied exterior arc has at least
$N-(2R+2)/a-O(1)$ steps. At fixed $L$ this exceeds
$N/3$ eventually. Hence one extreme interval can use
$\alpha=1/2$ in (2). At $s=j$ the exterior has at least
$N-C\sqrt N$ steps. Two distinct extreme intervals may
both use $\alpha=1-C'/\sqrt N$ for sufficiently large
fixed $C'$. For a bound $C_2=C\beta^D N^{-c}$ or
$C\beta^D a$, with $C_1$ at most a fixed power of
$\beta$, this preserves the whole power up to a constant
and fixed powers of $\beta$.

## 3. One partner at the breaking

The table in [spatial roots §1](wilson_root_breaking_dec21.md)
at **64917a51f5b26d19bb1e499e35c89e2d8212cbaf**
applies to the additional invariant multiplications.
With $M$ there bounded by $C a^{-3}$ for the number of
sites per root it already gives decay for $q=2,3$ and
$q=1,p=0$ or $p\ge6$. Parity kills even $k+l$.
For $q=1$ the remaining cases are $p=2,4$.
Use [edge contact (2)–(3)](wilson_edge_contact_dec21.md)
at **36242b78c3725d2ec12b3c8c3c99ff5b175afa76**.
There is one equation site $y$ with the breaking at $y$
or one step away. Give the spatial $y$ sum weight $a^3$
and the ordinary profiles $a^{3/2}$. If $f$ is the
number of distinct times of these labels, the factor
after their time sums is $a^{p-2-f}$ with $1/g$ retained
in the templates. Every occupied spacetime root has
at least two labels by rotation. Other centered cylinders
introduce no exposed color. At specified times the direct
bound on the weighted spatial coefficient is $C\sqrt\beta$
by critical products (1). This bound works also on
the original three-slice temporal leaf and all ties.

For $p=4$ we have $f=1,2$. The case $f=1$ costs
$C a\sqrt\beta$. For $f=2$ the remaining factor is one.
Any distance at most four between two of the distinct
field times or between any two of the independent times
(including centered anchors and their ties with field
times) costs another $C a$ by the time count. On all
other tuples perform the outer-leaf integration by parts
of diagonal power §2, which encounters no other mark at
the intermediate time. At the time of $y$ there are one
or two ordinary rows, necessarily with its root. Indeed
there are five exposed labels divided into groups of two
and three at two times. The other time costs a constant
in exponent $N$ by joint compression. Either an extreme
interval is a centered cylinder or one is the $y$ interval.
Use (2) at that end and the endpoint theorem or polygon
norm. This gives decay by a positive power, also with
the other fixed powers of $\beta$.

For $p=2$ there is one time $t$, all three labels have
the same root, and the factor is $a^{-1}$. On the ordered
list of $t$ and all centered times mark each consecutive
gap of at most four, including a tie. There are boundedly
many orderings. Each marked gap loses a free time sum
and gives a factor $C a$. With two or more the direct
bound suffices.

With no marked gap use the same outer-leaf reduction.
At fixed $L$ use the exponent-$N$ gain of polygon norm
on every centered slice. Two such gains give
$C_L\beta^D a$ after restoring $a^{-1}$. For a single
one, the $y$ interval is extreme and gives another
$N^{-c/2}$ by (2) and the endpoint theorem. At $s=j$
the two extreme intervals give either two polygon gains
or one polygon gain and one endpoint gain by §2.
Thus in either case the cost with the physical factor
is at most
$$
                         C\beta^D(a+N^{-c'})
                          \quad\text{for some }c'>0 .                \tag{3}
$$

With one marked gap the time sum already cancels $a^{-1}$.
If there is a centered time in a different cluster from $t$
(clusters join across marked gaps), an extreme centered
slice outside the $t$ cluster can use (2). At a tie
of two centered slices retain the second multiplication
with its bounded norm. For this argument leave the
$t$ cluster in the original bounded three-slice form,
summing $y$ in absolute weights. A gap larger than four
separates it from every other cluster.

Only one centered anchor within four steps of $t$ with
no other centered anchors remains. A two-slice template
involves $t$ and at most one of $t\pm1$. Hence the
centered multiplication is always at an extreme of their
combined list, possibly tied on the same extreme slice.
At that end the outer half is neutral. For a tie use
the half estimate in §2, retaining each fixed $y$ and
the other bounded coherent and static factors before
summing the absolute $y$ weights. This gives at least
a power $a^{1/2}$ up to powers of $\beta$.

For the three-slice leaf on $t,t\pm1,t\pm2$ the same
argument applies unless the centered time is $t\pm1$
inside this interval. In that case fix its spatial anchor
$x$. In integrating the outer leaf by parts on that slice,
exclude the $y$ for which the differentiated spatial bond
occurs in the polygons at $x$. The excluded sites have
total weight at most $C a^3 a^{-1}=C a^2$, because the
bond offset from $y$ is fixed and the polygons have
$O(a^{-1})$ bonds. On the rest the derivative misses the
cylinder. The reduction yields the inner leaf, the
magnetic terms and the hopping bilinear of diagonal power
§2. Add the excluded positions back in these reduced
terms to restore the **independent** spatial sums.
Both the original excluded part and the restored part
cost $C\sqrt\beta\,a^2$ by the direct bound, after the
absolute $x$ sum as well. Now the centered time is
extreme. This proves the one-gap case without a
derivative estimate on a Borel function.

## 4. No equation hits the breaking

Here $p=l-k$ is odd. A singleton time of ordinary fields
vanishes by root rotation, so $p\ge3$ and the remaining
time factor of tree Ward (2) is $C a^{(p+1)/2}$.
For each use of the Ward identity first take smooth
cylinders. With $S$ the product of all centered cylinders
at fixed anchors and $O$ the ordered product of ordinary
rows use
[the original (15)–(21)](../stage30_20261124/wilson/ward/current_and_ward.md)
at **8dacbdc8b7edef99362347318f66de3fa810fbcd**.
Tree Ward (3) on $SO$ has the same two variations on
$O$, the current difference times $S$, and in addition
$a^{-1/2}\langle(Q_\xi^U S)O\rangle$. The spinor
$\xi$ has the original antiperiodicity and bounded
physical first derivative after paying the Fourier weight.

For a spatial bond $e$ write $X_{e,i}$ for its left
generator derivative and $v_e^i$ for the two-endpoint
variation in (15), using the same basis and dual components.
The full action in that identity is $S_{\rm total}$.
Haar integration by parts and (16) give at each such bond
$$
 \langle v_e^i (X_{e,i} S) O\rangle
 =\left\langle S v_e^i
       \left[(X_{e,i} S_{\rm total})O-X_{e,i}O\right]\right\rangle .
                                                                    \tag{4}
$$
The contraction is the evaluation of the tangent coefficients
by the derivative. There is no remaining derivative on any
spectator, even at coincident anchors. Only the union of
their bonds is used. At a fixed bond the endpoint row
costs $C g$. Differentiating the action gives incident
plaquette entries with coefficient at most $C\beta$ and
a bounded spatial hopping bilinear. Differentiating
$O$ gives the restricted transported row with generator
at that bond of norm at most $C$ by tree Ward §2.
Critical products (1) therefore bounds the extra term
including the time sums by
$$
 C a^{(p+1)/2} a^{-1/2}g(1+\beta)a^{-1}
               \le C' \sqrt\beta\,a^{(p-2)/2}.                     \tag{5}
$$
The earlier tree transport variation on $O$ costs
$C g a^{(p-3)/2}$ by tree Ward (5). The invariant factors
multiply its norm by at most a constant.

The gluino replacement costs $C a^{(p-3)/2}/g$ by
tree Ward §3, enough for $p\ge5$. At $p=3$ all ordinary
times agree and all three labels have the same root.
Use the $a^3$ weights for the replacement site as there.
The fixed-time bound is $C\sqrt\beta$ with net physical
factor one. Distances at most four in the independent
times of this slice and the centered anchors cost
$C a\sqrt\beta$. Otherwise one extreme is a centered
cylinder and (2) applies, with the clover and its two
rows kept in the bounded one- or two-slice interval.

Finally consider the current term of tree Ward §4.
For its normalized fixed-time profile the bound there
is still $C\sqrt\beta$. To see this for a temporal leaf,
at fixed spectator anchors first remove the current
positions for which the spatial bond differentiated
at the current time belongs to the spectator union there.
There are at most $C/a$ positions, each costing
$C a^{3/2}\sqrt\beta$ by direct expansion into temporal
fundamental pairs and the bounded profile. At the
remaining positions the derivative never hits $S$.
The profile with these positions deleted still meets
[local sheets (1)](wilson_local_sheets_dec20.md)
at **27af1d116a8101dca529ad2ed10e0a09c93fafda**.
Thus the product rule including hits on the ordinary
paths in tree Ward §4 applies unchanged. For a magnetic
leaf use its joint row bound directly. The net time
and physical factor $a^{(p-3)/2}$ suffices for $p\ge5$.

For $p=3$ the current time, common ordinary time and
centered gauge times within $\lfloor a^{-1/2}\rfloor+4$
of any other on this list cost $C\sqrt{a\beta}$ by the
same time count. Otherwise all gaps between the width-three
current interval, the ordinary slice and the centered
slices diverge. An extreme centered slice gives a power
by (2) against the bounded interval norms. If neither
extreme is centered, the current interval is extreme.
It has bounded norm in exponent $N/3$ by local sheets
§4 and mean zero by parity. Denote it by $V$ in the
orientation with the exterior gap on the left. By
tree Ward (8), for $v$ the smaller of the next interior
gap and $\lfloor N/3\rfloor$,
$$
       \|\rho^{(N-6-v)/(2N)} V\rho^{v/(2N)}\|_2=o(1).
$$
Use (2) with both powers interpolated at $\alpha=1/2$,
i.e. insert the two powers with exponents divided by two.
The required steps $(N-6-v)/4,v/4$ fit the two gaps
and the reciprocal exponent is $3/(2N)+1/4$.
All other intervals have bounded normalized norms.
This gives $o(1)$ without multiplying it by a growing
power of $\beta$.

For a bounded Borel cylinder convolve its function on
the distinct edge variables with smooth central probability
approximate identities in each variable. These operations
preserve the vertex invariance and Haar mean and do not
increase the sup bound. They converge in product Haar
$L^1$ by density of continuous functions and uniform
convergence on that dense class. For the original
nonoverlapping subdivision edges product Haar on the
fine bonds pushes to that measure. At fixed cutoff
the undivided Berezin coefficients and gauge weights
are bounded functions on a compact product. Telescope
the bounded cylinder factors, even when their edges
overlap between different anchors. The original integrals
therefore converge, and every bound above is independent
of the smoothing. This passes (1) to the stated tests
with the original sign and normalization.

[Exact checks](check_wilson_breaking_polygons_dec21.py).
This controls spatially transported ordinary and equation
rows and separately anchored bounded gauge functions.
It supplies neither temporal field transports nor the
physical powers of renormalized local curvature products.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
