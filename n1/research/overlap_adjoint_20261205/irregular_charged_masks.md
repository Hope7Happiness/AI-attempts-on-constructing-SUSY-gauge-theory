# Index changes on irregular sets of links in massless vacuum units

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
task `overlap-adjoint-20261205`, C14 and C18, adjoint overlap.
Input `46e4833947d6dbacaab3a176084274671ddeb27a`. Li Botao, operator.
OpenAI Codex, GPT-6, derivation. Internal AI research.

## 1. Two bounds for the original source integral

Keep the original thermal torus of side $N=32b$, $b=3^j$, $V=N^4$,
$\beta=3\log N/\pi^2$. Use the [plaquette product and Haar law](gauge_weight.md)
$d\mu_\beta$, periodic spatial spin, antiperiodic gluino time and the
[oriented massless half overlap](measure_and_chiral.md) $D$.
With $p=|\det D|^{1/2}$, $Z_0=\int p\,d\mu_\beta$, the
[physical terminal top](terminal_normalization_equivalence.md) of fixed
complex rank $r=12\cdot32^4$ is

$$
 T_b=c_b^{r/2}|\det(D+t Q_b^\dagger Q_b)|^{1/2},\qquad
 c_b=(1-b^{-1})/2,\qquad t=(bc_b)^{-1}.
$$

The physical paths in $Q_b$ may change. Fix all links except a connected
mask of $M$ positive edges, connected by endpoints. On the union $R$ of
unit four-cubes touching these edges use the [cell energy](cubical_index_action.md)
$E_R$, each cube contributing one quarter of its 24 face deficits.
Require a neutral filling $U_0$ with $E_R(U_0)\le\eta=(\log\log N)^{-1/2}$
and one of the three reference estimates in §2 below. Let $\mathcal U_N$
be the union of **all** supported nonzero-index fillings over all such
exteriors, locations and masks of size at most $M_N$. All reference constants
are fixed before taking the cutoff limit.

1. For **arbitrary connected masks** of size at most
   $M_N=\lfloor\alpha\log N/\log\log N\rfloor$,

$$
 \limsup_{j\to\infty}\frac{\log\!\left(Z_0^{-1}
              \int_{\mathcal U_N} T_b\,d\mu_\beta\right)}{\log N}
 \le -\frac75+\frac{3\alpha}{8}.                                    \tag{1}
$$

Thus every $0<\alpha<56/15$ gives decay. The earlier
[general mask bound](charged_fillings_vacuum_units.md) and
[resonant extension](charged_extended_quartet_growing_masks.md)
gave $-7/5+3\alpha/2$.

2. Allow any connected shape, including enclosed frozen components. Require in addition
   that at the **same** reference the following local energy is bounded
   by a fixed $A$ (enlarge the reference constant if needed),

$$
 \sum_{\substack{p'\ \mathrm{plaquettes}\\\mathrm{once\ per\ face}}}
 \frac{1-\operatorname{Tr}(U_{0,p'})/2}
      {(1+d(p',\mathrm{mask}))^6}\le A .                            \tag{2}
$$

Here $d$ is minimum periodic graph distance between vertices of the face
and mask endpoints. For **any** $M_N=o(\beta)$ the right side of (1)
improves to $-7/5$. For some fixed $\epsilon>0$ depending only on the
reference constants, $M_N=\lfloor\epsilon\beta\rfloor$ still gives a
strictly negative exponent. The [Dirichlet box calculation](dirichlet_box_charged_comparison.md)
already cancels the powers of $\beta$ for boxes without (2). We extend
the size estimate to irregular masks under (2). No frequency of these
reference exteriors is assumed.

Both bounds hold for the absolute undivided integrand of every fixed
terminal word against bounded fine gauge spectators by the terminal
top inequality. They use the original relative sector weights. The
[sector reweighting](../joint65_20261211/physical_1212/pressure.md)
need not satisfy the conditional comparison below.

## 2. Fermion estimates on the two sides of a fiber

Use any of the following existing hypotheses, with no change to their
spectral, raw-angle or marked-column conditions.

- [Invertible neutral reference, (1)](charged_fillings_vacuum_units.md).
  The inverse has norm at most $AN$ and the Wilson resolvent columns
  multiplied by the inverse have Hilbert–Schmidt norm at most $A$ at
  each mask edge.
- [Fixed soft dimension $4q$](charged_fillings_soft_neutral_reference.md)
  with [one opening of size $\gamma_N$](charged_fillings_soft_reference_rays.md),
  using one prescribed sequence $0<\gamma_N\le1$ for all masks and exteriors
  with $\log(1/\gamma_N)=o(\log N)$, including exact accidental zero quartets.
- [One extended resonant quartet](charged_fillings_extended_neutral_quartet.md),
  with the stated cubic hard Green bound, low site norm at most
  $A/\sqrt V$, $2N\sigma_5\ge g>0$, low norm at most $c_0 h/(8V)$
  and one raw opening at least $c_0/V$. Here $h=\beta^{-1/2}$.

In the first case compare to $p(U_0)$, in the second to $p_h$ (the
product of square roots of hard singular values at $U_0$), and in the
third to $p_h/V^2$. Call this positive scalar $p_{\rm ref}$ in the
inequalities below. Let $U_*$ be $U_0$ in the first case and in the other
two cases move just the opening link as in the cited proofs, by
$c\min(\gamma_N,h)$ and $h$ respectively. Uniformly for $M\le\beta$,

$$
 \sup_{\mathrm{charged\ fillings}}T_b\le p_{\rm ref}\,e^{C(M+1)},\qquad
 p(U_*)\ge p_{\rm ref}\,e^{-o(\beta)} .                             \tag{3}
$$

The first two upper bounds are the marked trace-norm bounds at arbitrary
displacement in the cited proofs. The corresponding anchor lower bounds
use the unchanged vacuum and the one-link Schur lower bound
$c(\gamma_N\min(\gamma_N,h))^{2q}p_h$, respectively. In the extended
case use [the protected-mode bound (2)](charged_extended_quartet_growing_masks.md).
Its core has radius $C(1+M)$, gives a tail bounded by
$CM^2[(1+M)^{-2}/C_{\rm radius}^2+V^{-1}]$ after choosing the radius
constant, and costs $(1+M)^{14}e^{C(1+M)}$ after rescaling the four
null coordinates. These steps only need $M\le\beta$ and $C(1+M)\ll N$.
The anchor gives $c h^2 p_h/V^2$ by the same one-link Schur calculation.
No lower bound on a whole small cube from a hard Neumann series is used here.

We need a holomorphic upper bound on wider rays. Take any holomorphic
link variation $U(z)$ in the mask, $U(0)=U_*$, reversed links represented
by inverses, with every changed link within a sufficiently small fixed
operator distance of $U_0$ throughout $|z|\le 3$. Use the adjoint
representation continued by conjugation with the inverse. On the real
interval the links are unitary. Then

$$
 |\operatorname{Pf}(CD(U(z)))|\le p_{\rm ref}\,e^{C(M+1)}.             \tag{4}
$$

Indeed the [November kernel gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L198-L215)
with adjoint switch defect at most $1/60$ gives $H^2\ge1/2$.
The [half-overlap definition](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
uses the same gapped sign. The finite stencil perturbation is small in
both maximum row sum and operator norm by bounded incidence. The real
Wilson contour resolvents have uniformly exponentially decaying kernels,
so a Neumann series controls both norms at complex $z$.
Only this Wilson contour needs to remain invertible.
The real skew relation continues holomorphically. In the first two
cases the [two-endpoint trace bound (3)](charged_fillings_vacuum_units.md)
applied to the reference inverse, or to the hard inverse plus the
soft projector, costs $CM$ in trace norm. Replacing the identity on
the fixed soft block by its original matrix costs at most $8q$ more.
Apply $|\det(1+X)|\le\exp(\|X\|_1)$ and take the square root.

In the extended case let $P$ be the quartet projector, $Q=1-P$,
$D_0=D(U_0)$ and $E=D(U(z))-D_0$. The resolvent estimates in
[(3) of the growing-mask proof](charged_extended_quartet_growing_masks.md)
with a fixed small displacement instead of $h$ give

$$
 V\|PEP\|\le CM,\quad
 \sqrt V\|PEQ\|\le C\sqrt M,\quad
 \sqrt V\|D_h^{-1}QEP\|\le CM,\quad
 \|D_h^{-1}QEQ\|_1\le CM .
$$

Indeed the two extended legs have site norm $C/\sqrt V$ before a
stencil change, which touches at most $2M$ sites. Each reference
hard inverse column after the Wilson contour has bounded Euclidean
norm by summability of the squared cubic kernel. The hard trace
estimate pairs two Hilbert–Schmidt norms bounded by $C\sqrt M$.
Multiply $D(U(z))$ on the left by $D_h^{-1}+P$ and then on **both**
sides by $Q+\sqrt V P$. The resulting matrix differs from identity
by trace norm at most $C(M+1)$, since every block meeting $P$ has
rank at most four and $V\|PD_0P\|\le c_0h/8$. The determinant
multipliers have absolute product $V^4/p_h^2$. This proves (4)
without dividing by a moving hard or soft determinant.

For any real product of three-dimensional exponential-coordinate balls
described below, let $U(z)$ scale all the coordinates by $z$ around
the anchor. The [real-ray interpolation inequality (4)](charged_fillings_soft_reference_rays.md)
applied to the Pfaffian in (4) divided by its upper bound and using (3)
gives a real average on $[1/2,1]$ at least $p_{\rm ref}e^{-C(M+1)-o(\beta)}$.
The cited square-root form implies this by Cauchy–Schwarz. Real positivity
holds on the supported rays. Contracting all $3M$ real variables costs
at most $2^{3M}$ in Jacobian. The lower integral therefore retains that
bound times the product of the coordinate volumes up to $e^{-CM}$.
All small-error terms here are uniform over qualifying exteriors.

## 3. A sweep for every connected mask

Write $E_{\mathcal P}$ for the sum of deficits over faces containing a
variable link. By the [local index comparison (2)](local_index_change_probability.md),
on each charged filling

$$
 E_{\mathcal P}(U)-E_{\mathcal P}(U_0)\ge9\pi^2/5-2\eta .              \tag{5}
$$

Faces outside $\mathcal P$ cancel exactly. The convolution collar is
at most its value at identity. On the product of raw link balls of
radius $h$ about $U_*$ it has a fixed positive lower bound on each
affected face eventually, as all affected starting chords are at most
$\sqrt{2\eta}$. The extra Wilson exponent there costs at most
$C\sqrt{\beta M\eta}+CM$ by telescoping chords and Cauchy–Schwarz.
By §2 the conditional vacuum integral has the factor
$p_{\rm ref}\beta^{-3M/2}e^{-C(M+1)-o(\beta)}$ before these gauge costs.

Choose an axis with at most $M/4$ variable edges parallel to it.
Condition on all parallel links. For each remaining orientation and
each line along the sweep axis, at least one transverse edge is fixed
since $M<N$. Start there. In each successive run of variable transverse
edges, use the plaquette immediately behind each edge. Its preceding
transverse edge is known, and the new edge enters once by left and
right Haar translations and possibly inversion. All faces are distinct.
Consequently, for $d$ transverse variables and $u\ge1$,

$$
 \int \exp(-uE_{\mathcal P})\,dU_{\rm mask}
 \le\left[\int_{SU(2)}e^{-u(1-\operatorname{Tr}U/2)}dU\right]^d
 \le(Cu^{-3/2})^d,\qquad d\ge3M/4 .                                 \tag{6}
$$

The last step uses radial Haar density $2\sin^2\theta/\pi$ and
$1-\cos\theta\ge 2\theta^2/\pi^2$. In the charged numerator spend
$\beta-u$ on (5) and the remainder $u$ on (6), with
$u=\beta/\log\beta$. Relative to the conditional vacuum the logarithmic
cost is at most

$$
 -(\beta-u)(9\pi^2/5-2\eta)+u\eta+
 \tfrac32(M-d)\log\beta+\tfrac32 d\log\log\beta+
 C(M+1)+C\sqrt{\beta M\eta}+o(\beta).
$$

Multiply by the common fixed factors and integrate the exterior.
Each full denominator costs at most $Z_0$. Up to size $M_N$ there
are at most $4N^4 C^{M_N}$ locations and connected masks, by a walk
on a spanning tree of the bounded-degree edge graph. This proves (1)
using $\beta(9\pi^2/5)=(27/5)\log N$.

## 4. The number of effective link variables under (2)

It remains to prove the second assertion. Take $1\le M\le\beta$.
Split each coordinate circle into intervals of sites with lengths
between $L=\lceil(\log\beta)^2\rceil$ and $2L$. Choose a translate
of this partition for which at most $CM/L$ variable edges have an
endpoint in a boundary layer of one site. Such a translate exists
by averaging. The boxes are disjoint as sets of sites. Inside each,
retain the vertices and only the **fixed** internal edges. Count
its connected components missing the entire boundary, including
isolated vertices. Let $k$ be their total number over boxes. These
are also components of the frozen graph on the whole torus. Write
$d=M-k$. We prove the two required volume bounds separately.

### Upper integral by the differential of the plaquette map

First restrict to $E_{\mathcal P}\le(\log\beta)^2$. Only boxes with
variable internal edges are needed. On these boxes, the total deficit
of all internal faces is at most $C_A L^6+(\log\beta)^2$ by (2),
since every fixed face there lies within $8L$ of a mask vertex.
Omit boxes with any internal face of chord above $\beta^{-1/4}$.
There are at most $C_A\sqrt\beta L^6$ omitted boxes, hence at most
$C_A\sqrt\beta L^{10}$ omitted internal variables.

On a remaining box, the scalar matrix sending variable edge increments
to oriented elementary curls is the ordinary face-edge incidence
matrix restricted to the variable columns. Its kernel consists exactly
of gradients of vertex potentials constant on each fixed-edge component.
Indeed extend by zero on the fixed edges. A zero curl gives a potential
by path integration since elementary moves between coordinate paths
are square commutations and edge reversals. The scalar rank is thus
the number of variable edges minus the number of fixed components
plus one. Components meeting the boundary number at most one plus
the number of variable boundary edges, since the boundary graph
before deletions is connected. Taking the direct sum of these maps in
three Lie directions gives a real matrix of rank at least

$$
 3d-CM/L-C_A\sqrt\beta L^{10}.                                       \tag{7}
$$

Keep only faces having a variable edge. The matrix has operator norm
at most $\sqrt{24}$ by the four entries per row and six per column.
The product of its nonzero singular values is at least one by
Cauchy–Binet, since it has an integer maximal minor of modulus at
least one (empty product included). Thus at most $CM/\log\beta$
of these nonzero singular values are below $\beta^{-1/8}$.

For an actual field in these boxes fix coordinate path frames from
one corner. Each internal link in those frames has chord at most
$CL^2\beta^{-1/4}$ by interchanging coordinate steps across elementary
faces and telescoping. At the given field keep those frames **fixed**
when differentiating. They act orthogonally on the round tangent
spaces and by conjugation at the base of each plaquette. In unit
quaternions take the three imaginary coordinates of each face as
outputs. The differential with orthonormal translated input tangents
differs from the three-copy incidence matrix by at most
$CL^2\beta^{-1/4}$ in operator norm. Each of its four local derivative
blocks is a product of unit multiplications and possibly inversion
followed by imaginary projection, with this entry error and bounded
incidence. This error is less than $\beta^{-1/8}/2$ eventually.
The singular-value perturbation bound therefore keeps at least

$$
 s\ge 3d-CM/\log\beta-C_A\sqrt\beta L^{10}                            \tag{8}
$$

singular values whose product is at least $2^{-3M}$. Indeed keep the
ordered values above the scalar-matrix threshold, losing at most a
factor two on each, and the omitted nonzero factors were below one.
Restoring the remaining output rows or input columns cannot decrease
these ordered singular values.

Here is an explicit integration argument for the possibly noninjective
map. On each unit quaternion use one of eight charts fixing the sign
and location of a largest coordinate, with the other three as variables.
The omitted coordinate has modulus at least $1/2$, so chart densities
are bounded above and all chart tangent singular values are between
one and two. The ordered singular-value lower bounds persist in these
coordinates. By Cauchy–Binet some $s$-row, $s$-column minor has modulus
at least $e^{-CM}$, since there are at most $18M$ real outputs and
$3M$ inputs. The number of chart and minor choices, including the
choice of $s$, is at most $e^{CM}$.

Hold all unselected chart variables fixed. At any prescribed vector of
the $s$ chosen outputs the number of preimages with this minor nonzero
is at most $2^M4^s$. Indeed add the omitted quaternion coordinate of
each variable link as an unknown and its unit-sphere quadratic as an
equation. Each chosen imaginary face equation has degree at most four,
since inversion on the unit sphere is conjugation. The full square
Jacobian is nonsingular by eliminating the omitted coordinates, whose
pivots have modulus at least one. Each such preimage is therefore an
isolated simple complex solution. The affine Bézout inequality bounds
their number by the product of the degrees, even if other components
are positive dimensional. Equivalently perturb the equations generically,
preserve any finite list of these simple solutions by the implicit
function theorem and apply projective Bézout to the perturbed system.

For a unit quaternion $U$, $1-\operatorname{Tr}U/2\ge
|\operatorname{Im}U|^2/2$. Changing variables on the regular charts,
counting these preimages and integrating the selected outputs against
the Euclidean Gaussian gives a factor $(2\pi/u)^{s/2}$. All unselected
inputs range in $[-1,1]$. For $1\le u\le\beta$ (8) now yields

$$
 \int_{E_{\mathcal P}\le(\log\beta)^2}
      e^{-u E_{\mathcal P}}\,dU_{\rm mask}
 \le u^{-3d/2}\exp[CM+o(\beta)].                                    \tag{9}
$$

The $o(\beta)$ here is bounded by $C_A\sqrt\beta L^{10}\log\beta$.
When (8) gives no positive rank one may take the empty minor.

### Lower integral with rotations inside the frozen components

The same $k$ must be gained back on the vacuum side. A frozen component
can contain loops, so a whole free site rotation on it need not preserve
the prescribed links.

For each counted component $i$ let $v_i$ be its number of vertices.
Every edge of its edge boundary is variable. Projection of this
nonwrapping set along each of the four axes counts nonempty lines,
each supplying two boundary edges. The discrete Loomis–Whitney inequality
(the product of the four projection sizes dominates $v_i^3$) and
arithmetic–geometric mean imply a boundary of at least $8v_i^{3/4}$.
Counting an edge at most twice gives

$$
 \sum_{i\ \mathrm{components}} v_i^{3/4}\le M/4,\qquad
 \sum_{i\ \mathrm{components}}\log v_i\le CM .                       \tag{10}
$$

Choose a root and fixed spanning tree inside each component, and a
rectangular box spanned by its vertices. Let $E_i$ be the total
reference deficit of all faces inside that rectangle. On a tree
the transported frame is exact. For every other fixed edge the
tree loop has length at most $2v_i+1$ and fills using at most
$C v_i^2$ square moves inside this rectangle. For example, sort
the steps by coordinate axis by adjacent swaps, then cancel opposite
steps inside each axis. The chord of its holonomy is at most
$C v_i^2\sqrt{E_i}$. The bound includes rectangles with no faces.

Each component has a vertex incident to a variable edge and diameter
at most $v_i-1$. For $2^l\le v_i<2^{l+1}$ a face in its rectangle
has distance at most $C2^l$ to the mask. At most $C2^{4l}$ such
rectangles can contain the face, by counting their distinct roots.
Thus (2), summed in these dyadic size classes, gives

$$
 \sum_{i\ \mathrm{components}}E_i/v_i^{12}
 \le C A\sum_{\substack{l\ge0\\\mathrm{dyadic\ sizes}}}2^{-2l}\le C_A .
                                                                        \tag{11}
$$

Transport a root rotation $\exp Y_i$ to all vertices of component $i$
along the fixed tree so its action preserves those tree edges.
Use identity elsewhere. Take the Lie algebra balls

$$
 |Y_i|\le \frac{c}{1+\sqrt\beta\,v_i^2\sqrt{E_i}} .
$$

In the tree frame the change of a fixed non-tree edge is a commutator
bounded by twice the rotation chord times the holonomy chord. It is at
most $C h$. Thus applying these rotations to the **variable links only**
differs from a full gauge transformation by at most $C h$ on any
fixed edge. All fixed links stay exactly as prescribed. The logarithmic
loss of the product of the rotation volumes relative to unit volume is
at most

$$
 CM+C\sum_{i\ \mathrm{components}}
       \log(1+\sqrt\beta v_i^2\sqrt{E_i})
 \le C_A M[1+\log(1+\beta/M)].                                     \tag{12}
$$

Indeed take out $v_i^8$, use
$1+\sqrt x\le\sqrt{2(1+x)}$, then (10), (11) and concavity of the
logarithm after padding with zeros up to $M$.

Contract the $k$ counted components and identify all remaining vertices
to a root. The resulting graph of variable edges is connected because
the original lattice is connected and no frozen edge joins different
components. Take a spanning tree with $k$ pivot edges. Starting at $U_*$,
vary each **nonpivot** variable edge by a right exponential of radius
$c h$, leaving pivot edges at the anchor. Now act on every variable
edge by the prescribed endpoint rotations. Product Haar in the pivot
edges is exactly product Haar in the root rotations. In tree order, with
the parent determined, the child rotation enters by fixed conjugation,
translations and possibly inversion. Conditional on these rotations
the other $d$ edges are independent translates of their raw variables.
The coordinate map on the small balls is therefore injective and
has the required lower Haar density, uniformly in the shape.

Scale all $Y_i$ and nonpivot logs by one complex parameter as in §2.
Each changed edge uses at most two fixed-frame conjugates of root
rotations and one raw multiplier. Choosing $c$ small independent of
$M$ meets (4) on $|z|\le3$. On the real interval the affected
plaquette chords differ from the reference chords by at most $C h$,
by comparing to the full gauge transformation. The original gauge
cost is therefore the same $C\sqrt{\beta M\eta}+CM$ as in §3.
Using the ray lower bound and (12), the conditional vacuum integral,
after removing unaffected factors and using $w(1)$ per affected face
as the common collar unit, is at least

$$
 p_{\rm ref}\,\beta^{-3d/2}
 \exp[-\beta E_{\mathcal P}(U_0)-C\sqrt{\beta M\eta}
       -C_A M(1+\log(1+\beta/M))-o(\beta)].                          \tag{13}
$$

## 5. Charge suppression

On $E_{\mathcal P}>(\log\beta)^2$ the raw upper integral from (3)
has factor $e^{-\beta(\log\beta)^2}$, which dominates every loss
in (13) even when $M=\lfloor\beta\rfloor$. On the complement take
$u=M$ in (9), spending $\beta-M$ on (5). The power from (9)
divided by that from (13) costs at most
$\exp[(3M/2)\log(\beta/M)]$. Consequently the charged conditional
top integral divided by the full conditional vacuum has log at most

$$
 -\beta\,9\pi^2/5+C_A M[1+\log(1+\beta/M)]+o(\beta).                 \tag{14}
$$

Here $\beta\eta$ and $\sqrt{\beta M\eta}$ are $o(\beta)$ uniformly.
The same estimate holds after exterior integration and the union
bound with the added $4\log N+C M_N$. The cost function of $M$
is increasing and $x[1+\log(1+1/x)]\to0$ as $x\downarrow0$.
This proves both claims under (2). Compact projections of the joint
reference and filling conditions give measurable events, with the
finite-size gaps keeping the required spectral projectors continuous.
The proof bounds ratios at each qualifying exterior without choosing
a reference measurably.

No control of the complement, including diffuse charge and unrestricted
near-zero neutral fields, follows from (14). That integral is still
needed for the full physical C14 and C18 assertions.
