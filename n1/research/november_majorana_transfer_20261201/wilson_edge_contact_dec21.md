# One undifferentiated Wilson equation contact remains to be bounded

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana E07,
E08, E10, C14 and D03. Operator Li Botao. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **035f63a16d01120ddf89b6474b41fbacd49fc285**.

## 1. Complete reading with one breaking

Keep all hypotheses, spacings, both limits, test data, spatial
ternary transports and $\mathcal T$ of
[the tree Ward estimate §1](wilson_tree_ward_dec21.md)
at **f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17**.
In particular $b\le C_0/a$ can grow to macroscopic size.
Use the original signed $Z_1$, real $|m|\le1/2592$, physical
$B/(g a^{9/2})$, ordered $k$ equations, $l$ ordinary fields
and the joint equation prescription at the actual links.
There are no additional scalar insertions here.

Use all the signed partner terms
[physical products (3)](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.
In each assignment $q$ equations hit the breaking,
$p=l-k+q$ ordinary rows remain. If $l=k+1$ and $k\ge1$,
retain all $q=1$ terms in $\mathcal D_a(\Phi)$, evaluating
the test only at the following identification. For the unique
equation hitting the breaking, set the **breaking test argument**
equal to the equation argument. All fields, coefficients,
paths, relative signs, and all other mixed contacts are left
at their actual positions. In all other degrees put
$\mathcal D_a=0$. Then
$$
 \boxed{\begin{aligned}
  |\mathcal B(\Phi)-\mathcal D_a(\Phi)|&\le o(1)\mathcal T(\Phi),\\
                        a|\mathcal D_a(\Phi)|&\le o(1)\mathcal T(\Phi).
 \end{aligned}}                                                       \tag{1}
$$
Thus at every degree except $l=k+1$, $k\ge1$, the full reading
goes to zero. In that degree there is no surviving derivative
of the test transverse to this diagonal. The undifferentiated
coefficient is allowed to depend on $a$ and is not claimed to
be bounded. Equation (1) identifies a contact in the original
prescription, without changing the subtraction.

The table of [the spatial-root estimate](wilson_root_breaking_dec21.md)
at **64917a51f5b26d19bb1e499e35c89e2d8212cbaf** with
$M\le C_R a^{-3}$ and the tree Ward estimate dispose of
$q=0,2,3$ and $q=1,p=0$ or $p\ge6$. Only $q=1,p=2,4$
requires proof. At fixed times and sites, first remove all
equation–ordinary pairs as in tree Ward §1. This leaves one
forced equation site $y$, breaking site $x$ equal to $y$ or a
neighbor, and $p$ ordinary rows. Only the colors at the root
of $y$ and the $p$ ordinary roots are exposed. Each of their
occupied times has at least two labels by site rotation.
There are at most $p/2$ distinct times. For the estimates
use the separated test of tree Ward §1. Give each ordinary
profile $a^{3/2}$ and the $y$ sum weight $a^3$. If there are
$f$ distinct times, the remaining physical factor including
their sums is
$$
                 a^{-1/2+3/2-3+p-f}=a^{p-2-f},                      \tag{2}
$$
with $1/g$ retained on the breaking. The case $p=2$ has one
time and factor $a^{-1}$. The case $p=4$ has factor $a$ or
one.

## 2. The remaining local coefficient

By (10),(19) of [the Ward calculation](../stage30_20261124/wilson/ward/current_and_ward.md)
at **8dacbdc8b7edef99362347318f66de3fa810fbcd**, the linear
part of $B$ is exactly
$$
       -\partial_\mu^c S_\mu-\gamma^\nu E_\nu\cdot\lambda
                                   +\gamma(F)\cdot D_W\lambda .     \tag{3}
$$
Here the repeated axes use the given Euclidean metric and
dots the adjoint metric. After the partner contraction each term
divided by $g$ thus contains a single scaled plaquette leaf
based at $y$ or at its neighbor, with a single adjoint transport
to $y$ in the latter case. The bound permits either sign of
the oriented leaf. Indeed the first term has the field and
clover at the same neighbor. In the last term the hop transports
the forced slot to the clover, equivalently transporting the
clover back against the inverse adjoint metric. For the middle
term the actual force (6)–(7) is a sum of oriented elementary
leaves based at its own vertex. Cyclically put the differentiated
generator there, using the incoming rotation on the inverse
bond. With $U_f=q_0 1+2q^j T_j$ in the Ward basis,
$-2\operatorname{tr}(T_j U_f)=2q^j$. Thus the $-1/2$ in the
endpoint force gives a signed multiple of $q^j$ before division
by $g$. No divergence of an approximate curvature is used.

The cubic part after its single contraction costs $C g$
at the specified times. In fact expand its two remaining
slots and the bounded adjoint entries on their nearest
transition, and use physical products (1) with the $p$
other rows summed before compression. The $y$ weights
have bounded absolute sum. For the linear part the same
fixed-position argument gives $C/g$. These bounds include all
ties and both orientations. We next improve the linear bound
for a single occupied time and in the time average for two.

## 3. Products of temporal increments on the neighboring transition

Here and in §4 consider the two-time case, with the other
ordinary time at cyclic distance at least four. On nearer
tuples the bounded number of distances costs $C a/g$ after
the time sum by (2). We will also use the following reduction
at a single occupied time.

Take the two adjacent spatial configurations $U,V$ at times
$t,t+1$, with $t$ the time of $y$. Transport $V$ back by the
actual temporal links, denoting it by $\widetilde V$. In either
bond orientation use the quaternion
$$
 R_e=\widetilde V_e U_e^{-1}=q_{0,e}1+2q_e^j T_j,\qquad
                         d_e^j=D_e^j/\sqrt\beta ,
$$
where $D_e^j$ is the invariant derivative in that endpoint
frame. All summations of repeated generator components here
use the stated adjoint metric. Time reversal exchanges the
two arguments and gives the corresponding result for $t-1$.

Use weights $|w(y)|\le C a^3$ over the support, with the other
ordinary profiles as in §1. Allow the transport to the root
of $y$ and any additional bounded list of local unscaled link
entries at fixed displacements on this pair of slices, including
the crossing links. In the normalized signed reading, inserting
and summing either of
$$
                 \sqrt\beta(1-q_{0,e}),\qquad
                 \sqrt\beta\,q_e^j q_{e'}^{j'}\quad(e\ne e')        \tag{4}
$$
at fixed offsets from $y$ costs at most $C/\sqrt\beta$. Here
distinct bonds mean distinct unoriented bonds. Tensor entries,
generator contractions and orientations are taken before
the estimate. We give the operator proof since the weight in
this statement is larger than an unscaled product.

### The kinetic operator

Use [thermal contacts §2](wilson_thermal_contacts_dec19.md)
at **41523a7e5055ab66526bd1dd86eb04d311cb3544** and let $K$ be
the unprojected temporal convolution. With the temporal links
fixed its kernel is a product of $k_\beta=e^{\beta(q_0-1)}$
with the site rotation. For the second mark in (4) differentiate
the first bond at $U$ and the second at $V$, transporting the
second color by its temporal frame. Since
$D_U^j\log k_\beta=\beta q^j/2$ and
$D_V^j\log k_\beta=-\beta q^j/2$ in common frames, this gives
the two outside derivatives $d_e^j,d_{e'}^{j'}$ with coefficient
$4/\sqrt\beta$ after skew adjunction at the final endpoint.
Opposite orientations carry the corresponding signs. Distinct
bonds make this identity exact. The additional entries stay
outside the kernel differentiations.

For the first mark in (4), the kernel on the marked bond is
$-\sqrt\beta\,\partial_\beta k_\beta$. Write $l$ for its
doubled spin and $\lambda_l=2e^{-\beta}I_{l+1}(\beta)/\beta$
for its kinetic eigenvalue. By
[the radial estimate (8)](../wilson_signed_electric_flux/README.md)
at **c1d537708042d4b96cd1ae297a070bdf06e07c67**,
$$
 |\beta\partial_\beta\log\lambda_l|\le
                   2+(l+2)^2/(2\beta).
$$
Consequently the multiplier relative to $K$ is exactly
$$
 -\sqrt\beta\,\partial_\beta\log\lambda_l
       =\beta^{-1/2} m_l\left(1+\frac{l(l+2)}{4\beta}\right),
                  \qquad \sup_l|m_l|\le C .                         \tag{5}
$$
Use the identity plus the Casimir
$\sum_{j\ {\rm adjoint\ metric}}(d_e^j)^\dagger d_e^j$
in parentheses. Put the two derivatives on the two outside
ends of the convolution. This is exact because invariant
derivatives commute with the central kinetic convolution and
$m_l$. A temporal rotation between the two frames contributes
the corresponding adjoint matrix on the contracted index.
In both cases integration of the temporal entries gives the
joint Gauss projector on this cut. The bounded scalar multiplier
$m_l$ stays between the kinetic halves. This argument also
works with inverse orientations and with other entries of
the very same links.

### The two ends, with a common spatial sum

Use $B=vF$ for the spatial weight times coherent density,
$G_R=B^{1/2}K^{1/2}$ on the sector with static factors $R$,
and $\tau=Z_1^{1/N}$. There is one $B$ per slice, with the
relative multiplication of **all** its rows inserted in the
middle. Split $w(y)$ between the two ends of the marked
transition as $\sqrt{|w(y)|}$, with the phase at one end.
Keep $y$ and all open components in a direct sum between the
two ends. Static slots are boundedly many adjoints or fundamental
pairs of bounded separation. For the latter one may subdivide
a fixed local path and project each new joint vertex onto a
singlet. Alternatively use the bound on each such sector in
physical products (1). On this direct sum the unweighted
half steps have Schatten $2N$-norm at most
$C(C N^3)^{1/(2N)}\sqrt\tau$. Indeed the number of blocks
is at most $C N^3$. This is bounded by $C'\sqrt\tau$.

On either end we need a column, or its adjoint, from the
outer neutral cut to that direct sum. If a derivative occurs,
move it **outward** through its adjacent slice multiplication
by the product rule, with the sign dictated by
$Cd=d C-[d,C]$ or $d C=C d+[d,C]$ for multiplication $C$.
Thus either it reaches the outer half or it hits the adjacent
multiplication. It never crosses the other endpoint. The
following are the bounds on each such end, excluding the
common $\beta^{-1/2}$ of (4)–(5).

* With no derivative the column of relative multiplications
  has norm at most $C\|w\|_1^{1/2}$ by joint compression.
* An unspent derivative on the outer half gives the
  column with entries $\sqrt{|w(y)|}\,d_e^j$. It commutes
  with $K^{1/2}$ in the outer frame. Use
  [clover squares (2) and §2](wilson_clover_squares_dec20.md)
  at **93146f2e39bff068e9fc9d71d1a92cac819f7648**.
  The column divided on the input by $Q_w^{1/2} L_{\rm kin}$
  there is bounded, also with a fixed displacement. Here
  $L_{\rm kin}$ denotes its electric product $L$.
  The weights commute through the angular column since it
  preserves the spin tuple. On the other side use the
  direct sum of $G_R Q_w^{1/2} L_{\rm kin}$ with one adjoint
  at the differentiated base. Each has $2N$-norm at most
  $C\sqrt\tau$. The profile condition holds because
  $|w|\le C a^3$ on a compact physical cube and $a\beta\to0$.
* A hit on $B$ in the coherent insertion produces the
  spatial action derivative or one two-row hop, by
  [ordered contacts §3](wilson_spread_contacts_dec19.md)
  at **dcafe41075ace36334db577cd3debce914c80721**.
  For the former the squared column bound is $C H_w$
  of clover squares §2, since the scaled force at one
  bond costs $C\sum_{f\ {\rm incident\ faces}}\sqrt{\beta E_f}$
  with $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$.
  Use the magnetic weight on the outer neutral half.
  The latter has bounded joint relative norm including
  its two new rows, with coefficient $C/\sqrt\beta$.
* Any derivative hitting a local link or the transport
  from $y$ inserts one generator with $1/\sqrt\beta$.
  The tree path uses each bond at most once. A hit on
  an ordinary transported sum at the same time restricts
  it to descendants of that bond. Its substituted norm is
  bounded by $C a^{3/2}\sqrt{n_e}/\sqrt\beta\le C'/\sqrt\beta$
  as in tree Ward §2. Here $n_e$ counts sites below the
  bond. These bounds hold pointwise at every fixed $y$.

In particular no hit on a long path has been estimated
by its entire length. The derivative row with the open
generator index is an intertwiner into the sector carrying
that adjoint. Use the full spaces before the intervening
projection and keep that index until it is contracted.
For either end the two half factors therefore cost $C\tau$
in Schatten $N$-norm by Hölder, with the $y$ weight already
included. For the other slices the neutral bound costs
$\tau$ per slice, times a fixed constant at the other
ordinary time. The common product cancels $Z_1$. This
proves (4) after restoring the explicit coefficient.

## 4. Moving the face back to one time

First suppose the face base $x$ is at $t+1$. A spatial
plaquette there brought back to $y$ is an ordered product
of four $\widetilde V_e=R_e U_e$ on distinct oriented bonds.
In this product expand
$$
                 R_e=1+2q_e^j T_j-(1-q_{0,e})1 .                    \tag{6}
$$
The imaginary part of the degree-zero choice in the increments
is the spatial face at $t$. A choice of one imaginary increment
gives one temporal face component at $t$ times local unscaled
spatial entries there. Every other term has a radial increment
or two imaginary increments on distinct bonds. After multiplication
by $1/g=\sqrt\beta/2$, (4) bounds their summed cost by
$C/\sqrt\beta$. Extra increments in such terms are bounded
polynomials of the allowed links. No smoothness of a gauge
history is used.

For a temporal face based at $x$ and returning to $t$,
transporting by the temporal link gives the oriented temporal
face at $t$, up to reversal. If it goes on to $t+2$ use the
logarithmic derivative at $t+1$ and integrate by parts in
that spatial bond at $t+1$. There is no ordinary field there.
The derivative on the transition from $t$ now gives a temporal
face on that transition. The derivative on the spatial weight
gives scaled spatial plaquette terms at $t+1$, handled by
(6). A derivative on the fermion exponent adds an ordered
pair at cost $C/\sqrt\beta$ by physical products (1).
The temporal transport to $y$ is independent of the spatial
bond being differentiated. At the previous time the same
calculation uses the reversed order of the kernels. Faces
based at $t$ with a spatial offset already have the required
form.

Consequently it suffices to treat a single magnetic leaf at
$t$ or a single electric leaf on one of its adjacent transitions.
There may be local unscaled spatial link factors at $t$, in the
actual order. Their contractions give an equivariant linear
map from the face color back to $y$. This also follows termwise
in (6) since each increment transforms at its own base. If the
electric derivative lies on the shorter side of the central
slice, integrate it by parts in the central bond to put it on
the other side. More explicitly at the central configuration
$U$, the integral of
$$
 (D_U k_-)\,C_*(U)\, k_+
       + k_-\,(D_U C_*(U))\,k_+
       + k_-\, C_*(U)\,(D_U k_+)
$$
is zero by Haar invariance. Here $k_-,k_+$ are the two neighboring
kernels and $C_*$ is the entire central multiplication before
the integration, with its joint rows and paths. The two leaf
coefficients at a final and initial endpoint have opposite
signs in the common convention. Retain every orientation
sign. As in §3 the force hit gives central magnetic leaves
and all the other hits cost $C/\sqrt\beta$ by the $y$ weight
sum. A bounded local row can also be present on the distant
ordinary slice. There is no time crossing of that slice.

## 5. One long side suffices

The remaining averaged magnetic or angular column at $t$
is exactly the column of tree Ward §3 on the chosen side,
now including the bounded local spatial matrix described in
§4. For $b\to\infty$ its Hilbert–Schmidt estimate is still
$o(1)$. Indeed split into subcubes of fixed ternary side $H$
and remove each common prefix **after** summing its vector
components as in tree Ward (7). In the squared norm the new
local matrices are on the central slice, outside both kernel
derivatives. The resulting word is invariant with bounded
support at fixed $H$. In
[the signed patch limit (1)](../joint65_20261211/wilson_patch_limit_dec12.md)
at **871e55e5485584950c62382a0ef690c997978b81** each new matrix
becomes a bounded deterministic matrix on setting links to
identity. The translated faces have bounded incidence.
The free projection estimate gives the same squared bound
$C a^6 H^3+o_H(1)a^6 H^6$. Sum the norms, take the cutoff
limit, then let $H$ increase. This use of the local limit is
at fixed $H$ only.

For clarity, in kinetic centering let $G$ denote the neutral
half in §3, $T=G^\dagger G$, $\rho=T^N/Z_1$. If $A$ is the
averaged half with its $1/\sqrt\tau$ normalization then
what has just been proved is
$$
              \|A\rho^{(N-1)/(2N)}\|_2=o(1).                       \tag{7}
$$
The adjoint statement applies on the other side. The central
ordinary multiplication costs a constant. With no other time,
pair (7) with the unmarked opposite column, of norm one.
With the other time present let $d\ge N/2$ be the length in
steps of the longer arc between the two times. At the outer
end of that arc the adjacent unmarked half is
$G^\dagger/\sqrt\tau=\rho^{1/(2N)}U^\dagger$ with $U$ the
polar isometry. The $d-1$ empty steps and this half give
$(d-1/2)/N$ in density powers, enough for (7). After extracting
that norm, the unused powers on this arc have exponent
$(d-N/2)/N$. The entire other arc contributes reciprocal
exponent $(N-d)/N$ by its two unmarked halves and intervening
steps. With $1/2$ from (7) the sum is exactly one. Hölder
therefore gives $o(1)$ also when the shorter arc occupies a
vanishing fraction of the period. The preceding displacement
of the derivative is needed for this placement.

For $p=4$ this proves the desired $o(1)$ by (2), including
the $O(a/g)$ cost of the neighboring times. For $p=2$ the
spatially weighted reading is $o(1)$ for each time, while the
remaining factor in (2) is $a^{-1}$. On each separated mode
write the original breaking test at $x$ as its value at $y$
plus the difference. The latter is bounded by $C a$ after
the frequency weight of tree Ward §1. Its quotient by $a$
is another bounded deterministic coefficient at $y$ since
$x-y$ is fixed in lattice steps for each assignment. This
gives $o(1)$ after the $a^{-1}$ factor. The value at $y$
costs $o(1)/a$ and supplies exactly $\mathcal D_a$ with all
the partner signs. Restore all Fourier coefficients, spin
terms and ordinary pair sums.

If $b$ stays bounded, the spatial-root table proves decay
directly with $M\le b^3$, also for the identified modes,
whose moduli remain bounded. Every subsequence has a further
one with bounded $b$ or $b\to\infty$. This proves (1)
uniformly. It leaves the actual value of the undifferentiated
diagonal term at $l=k+1$, $k\ge1$, unresolved.

[Finite verification](check_wilson_edge_contact_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
