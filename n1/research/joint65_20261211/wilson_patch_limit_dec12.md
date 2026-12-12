# The signed Wilson local limit for complete spacetime words

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[All periods](wilson_all_periods_dec12.md) **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**.
[Fock limit](wilson_fock_limit_dec12.md) **3f24e26da76991bd1818cde603e038a43570ddd8**.
[Ordered slice](wilson_slice_limit_dec12.md) **9e455e2e567f9afe4a45af68665d32a9b0cc72b0**.

## 1. Statement including the coincidences

Use the [signed Wilson measure](wilson_all_periods_dec12.md)
on every integer period $N\ge36$, $4\le\beta=4/g^2\le B_0\log N$,
$\beta\to\infty$, real $m\in J\Subset(-1,\infty)$.
Use the original [gauge, charge and spin conventions (1)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md).
Take a fixed number of gauge-invariant polynomials of bounded
lattice diameter and fixed degrees with bounded coefficients in
canonical gluinos $\lambda$, link entries, based elementary
face differences $\sqrt\beta(U_f-1)$ and gauge-entry conjugates.
Keep all the factors in an interval of **bounded time width**.
Spatial locations, overlaps, orders and repetitions are arbitrary.
Write $O$ for their product and $\langle O\rangle_m$ for its
original oriented gauge–Berezin expectation.

Use the following free calculation on the same thermal lattice.

1. Set unscaled links to identity. In each scaled face difference
   insert $-i\boldsymbol x_f\cdot\boldsymbol\sigma$, where
   $\boldsymbol\sigma$ are the Pauli matrices. Use the actual
   oriented boundary, reversing the sign on reversal. The
   $\boldsymbol x_f$ are centered Gaussian three-vectors with
   independent colors and one-color covariance $P$, the
   orthogonal projection onto periodic four-dimensional linear
   curls in the Euclidean face metric.
2. Independently use the ordered fermionic Wick rule with
   contraction $D_m(1)^{-1} C^{-1}$, the free thermal Wilson
   inverse followed by the inverse of the original charge
   matrix. Use the actual spatial periodic and temporal
   antiperiodic spin structure, and the sign of each Grassmann
   permutation. In particular the negative quadratic exponent
   gives the plus sign here, by [the Wilson equation (13)](../stage30_20261124/wilson/ward/current_and_ward.md).

Denote this calculation by $\langle O\rangle_{\rm free}$. Then

$$
 \boxed{\displaystyle
 \sup_{\mathrm{allowed\ placements},\,m\in J}
       |\langle O\rangle_m-\langle O\rangle_{\rm free}|
                         \longrightarrow 0 .}                        \tag{1}
$$

The [previous shrinking negative band](seventy_1212/wilson/README.md)
included a local limit for $m\to0$, $m\ge-c/\beta$ on even
periods. Here $m$ can be fixed and negative, all scaled
curvatures are untruncated, and the proof uses the original
signed trace without a pointwise comparison of source minors
to the vacuum. The time-width restriction in (1) applies to
the full word.

## 2. Reduction to one differential slice

Place the spin seam outside the interval with the original
continuation signs. Along a subsequence partition the finite
list into spatial patches of bounded mutual displacement within
each patch, and periodic spatial distances tending to infinity
between patches. This is possible by taking a further subsequence
for each pair of positions. The bounded displacements, word
types and time offsets may be held fixed. The estimates below
are uniform over the bounded scalar coefficients by linearity
in the finite list of monomials. For gauge-invariant combinations
one may first average the local coefficient tensors under gauge
rotations on their bounded supports.

Use temporal gauge inside this interval, keeping the holonomy
outside. Take $L=K^{1/2}$ for the positive convolution square
root, $B=vF$ for the full spatial weight and $T=L B L$ on
invariants. By [pointwise contacts (3)–(7)](wilson_pointwise_contacts_dec12.md)
and [all periods §2](wilson_all_periods_dec12.md), an interval of
$s$ slices has factors

$$
                L C_1 K C_2 K\cdots K C_s L                           \tag{2}
$$

in the trace against $T^{N-s}$. The $C_j$ here are the joint
slice insertions including $B$. Temporal indices transmit unchanged.
For each crossing leaf write its entries, componentwise, as

$$
       \sqrt\beta\sum_{\alpha\ \mathrm{terms}} u_\alpha(U)v_\alpha(V),
       \qquad
       \sum_{\alpha\ \mathrm{terms}}u_\alpha(U)v_\alpha(U)=0 ,          \tag{3}
$$

with the two spatial arguments in the actual transfer order.
Multiple leaves have separate sums. For instance the leaf
$U_e V_e^{-1}-1$ uses the indicated order, and its inverse
uses $V_e U_e^{-1}-1$. Use the coherent prescription
[(8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md)
jointly on each slice. In particular any fermion rows to the
left of $B$ are annihilators and those on the right are creators,
including all Grassmann sorting signs.

Write the accumulated left slice as $B W$, before multiplying
its outgoing entries of (3). For one step through $K$, the
differential replacement from the cited proof is

$$
 W\ \longmapsto\
 \left[B^{-1}\left(\beta^{h/2}
   \sum_{\alpha\ \mathrm{terms}}\mathcal P(W u_\alpha)
                                 v_\alpha\right)B\right](B^{-1}C_2).
                                                                         \tag{4}
$$

Here $h$ counts the crossing leaves on this gap and $u_\alpha,v_\alpha$
now include their products. The next outgoing entries are
deferred, and the incoming $v_\alpha$ were extracted from $C_2$.
Juxtaposition is operator composition; a derivative acts on
everything to its right. In particular derivatives already in
$W$ act also on $u_\alpha$. For $h=0$ use one term with both
multipliers one. The replacement absorbs one unmarked $T$ to
the left. The last slice reads exactly
$\operatorname{Tr}(T^{N-1}L B W L)/Z_1=\Phi(W)$ in the notation
of the ordered slice.

We record what is needed of the approximation.
[The kinetic polynomial (3), (7)](wilson_kinetic_transport_dec12.md)
acts by left and right Casimirs on its argument. With $d_{e,j}$
the scaled angular derivatives of the ordered slice, its exponential
part through order $2r+1$ has exponent acting by

$$
       \Delta W=-2\sum_{e,j\ \mathrm{active\ bonds,\ colors}}
                         [d_{e,j}^2,W].                               \tag{5}
$$

Indeed the two $1/\beta$ scalar terms cancel. The remaining
polynomial is the identity plus terms carrying at least one
explicit $\beta^{-1}$ and bounded numbers of additional scaled
derivatives for fixed $r$. The [kinetic estimate (1)](wilson_kinetic_transport_dec12.md)
and [interval induction, §3](wilson_pointwise_contacts_dec12.md)
allow any fixed target inverse power of $\beta$ in the normalized
trace error: keep the common length cutoff $D\log\beta$ on
incoming paths, choose $r$ sufficiently large after $D$ and
the crude exponent, and use the preceding neutral gap, initially
$N-s$. This includes paying the factors $\beta^{h/2}$. Orders
and cutoffs at later steps may be chosen after the earlier ones.
The complete contracted mark preserves the outside invariant
spaces. The intermediate color components in (4) have no
inserted neutral projection.

## 3. The leading differential operation

Use $C_s$ for the three-dimensional linear curl, to distinguish
it from the charge matrix $C$, and $X=C_s^\dagger C_s$.
For the computation only, use real three-color bond coordinates
$A$ and write $\partial_{e,j}$ for the ordinary component
derivative. They represent the first variation
$U_e=\exp(-i\boldsymbol A_e\cdot\boldsymbol\sigma/\sqrt\beta)$
at identity, not a choice of globally small link potential.
In the leading algebra the replacements are

$$
 \begin{array}{c|c}
 \text{spatial scaled imaginary coordinate}&x=C_s A\\
 \text{scaled angular derivative }d&\partial/2\\
 \text{scaled crossing imaginary coordinate for }U_e V_e^{-1}
        & A_e-A'_e\\
 \text{unscaled link}&1 .
 \end{array}                                                         \tag{6}
$$

Here $A'$ denotes the other endpoint. For a crossing with another
orientation use its actual first variation. The scalar part of a
scaled face difference contributes zero. In (4) replace the
polynomial operation by

$$
 \mathcal P_{\rm G}(W)=
 \exp\left(-\tfrac12\operatorname{ad}_{\sum_{e,j}\partial_{e,j}^2}\right)W,
 \qquad \operatorname{ad}_D W=DW-WD .                                  \tag{7}
$$

The sum is over bond and orthonormal color components on the
support. Use (7) on $W$ times the **first** endpoint entries
of the differences in (6), multiplied afterwards by the second
endpoint entries at the same variable. In this rule the
$\sqrt\beta$ factors have already been used. Replace the
conjugation by $B$ in (4) by conjugation in the same order by
$v_{\rm G}F_0$, with
$v_{\rm G}(A)=\exp(-\|C_s A\|^2/2)$ and $F_0=F(1)$.

Here is a verification for the iterated calculation.

* Expand each differential expression by the ordered product
  rule. For each temporal leaf of (3), any assignment in which
  neither endpoint is differentiated vanishes upon summing its
  own index, before contracting the remaining indices. Each
  assignment with $k\ge1$ hits costs $\beta^{(1-k)/2}$. These
  statements also hold when derivatives come from an earlier
  gap: each assignment specifies the factors hit, and unhit
  entries are ordinary scalar components at the same variable.
  The index is absent from all outside factors, and the same
  Casimir list is used across the subtraction. This is precisely
  the cancellation in [pointwise contacts (5)–(7)](wilson_pointwise_contacts_dec12.md).
  Thus any surviving term has at least one hit per leaf. For
  its leading part each has exactly one. Differentiating the
  first or second argument of $U_e V_e^{-1}$ at identity gives
  the two opposite generators. This agrees term for term with
  the linear difference and $\partial/2$ in (6), including
  multiplicities of assignments on a shared bond. The same
  computation works for all reversals and conjugates. Equivalently
  one can give each endpoint a separate variable before
  identifying them; all derivatives along the common diagonal
  of an unhit difference cancel.
* A spatial scaled face with no hit is the variable of (1)
  of the ordered slice, with the scalar remainder from §2
  there. One hit gives its linear boundary with generator
  factor $1/2$ and higher hits carry a negative half power
  or smaller. A hit on any unscaled path outside the crossing
  subtractions costs $\beta^{-1/2}$. All other unscaled links
  may be evaluated in a fixed local tree frame **after** the
  differentiation. To see this for open components, first
  express all derivatives on the far right, then insert paths
  from each origin to the common site to express them in
  transported components. Commuting a derivative past such a
  rotation costs $O(\beta^{-1/2})$ in the mixed bounds. All
  remaining coefficient comparisons are on loops in this
  frame, with the chord estimate of [ordered slice §2](wilson_slice_limit_dec12.md).
  For finite paths the error has vanishing quadratic reading.
  The same argument treats open fermion colors. The external
  contraction is invariant separately on disjoint patches.
* The identity [mixed moments (8)](wilson_mixed_moments_dec12.md)
  gives $B^{-1}d B=d+(d\log v)+F^{-1}(dF)$. The last term
  has a factor $\beta^{-1/2}$, including after any fixed
  further operations, by the row expansion there. The middle
  term is $-C_s^\dagger x/2$ to leading order by (3) of the
  ordered slice. Further differentiations follow the same
  face rule. This is exactly $v_{\rm G}^{-1}(\partial/2)v_{\rm G}$
  for the conjugated derivative. On the canonical rows
  $F^{-1}c F$ and $F^{-1}c^\dagger F$ use the full matrix
  inverse of the conjugation on the linear column. Its
  unscaled paths give their flat values. In particular a
  derivative of these coefficients does not give a new
  leading fermion term.
* All estimates just given can be made at the last slice.
  Indeed after the crossing cancellations at every step there
  are only a bounded number of derivatives and scaled faces
  for each fixed choice of orders. The explicit $\beta^{-1}$
  terms following (5) and all negative half powers remain
  small. No later step spends such a factor on a new crossing
  because each new leaf pays its own derivative. For total
  path length $l$ the coefficient sums are bounded by
  $C(1+l)^b e^{-\epsilon l}$ for some $\epsilon>0$, by
  [mixed moments (9)](wilson_mixed_moments_dec12.md) and
  (5) with a bounded number of marked links. The same estimate
  holds after any fixed number of the products and convolutions,
  decreasing $\epsilon$ if necessary. Thus truncate the final
  length at any fixed large value by [mixed moments (7)](wilson_mixed_moments_dec12.md),
  apply the finite-patch rules, then let this length tend
  to infinity. This justifies use of spatially separated
  patches even for the inverse matrices. The earlier growing
  length cutoffs eventually retain every fixed path. The
  leading sums also converge absolutely by (1) of the ordered
  slice and the same coefficient bounds.
* In (5) the scaled derivatives now commute with each other.
  A commutator with $\sum_{e,j\ \mathrm{bonds,\ colors}}\partial_{e,j}^2$
  lowers the coordinate degree of a polynomial differential
  operator by at least one. Choose $2r+1$ at least the current
  degree including the crossing leaves, as well as meeting the
  preceding error requirement. This gives (7) exactly. The
  choice is possible inductively: the incoming degree is
  fixed before each step. Dependence on $A$ outside $C_s A$
  disappears after applying both endpoint factors. Indeed the
  crossing differences are invariant under simultaneous shift
  of the two endpoints by a common vector, and (7) commutes
  with such translations. In particular for a common shift in
  $\ker C_s$ the resulting coefficients are unchanged. More
  explicitly all unhit linear differences vanish and their
  derivatives are constants.

Consequently the normalized trace in (2) is given to vanishing
error by this finite operation and the ordered slice rule with
$d=p+C_s^\dagger x/4$. In particular no exponential of a
backwards heat operator on an interacting vector has been used.

## 4. Identification of the differential calculation

At leading order the scalar and fermion operations commute.
The fermion part of (4) is exact ordinary flat multiplication:
starting with $F_0^{-1}C_{1,\rm F}$, the next expression is
$F_0^{-1} W_{\rm F} C_{2,\rm F}$, where $C_{j,\rm F}$ are the
joint coherent insertions at identity links, and $W_{\rm F}$
is the accumulated fermion factor. At the end the free slice
trace is therefore

$$
 \frac{\operatorname{Tr}(F_0^{N-s}C_{1,\rm F}\cdots C_{s,\rm F})}
      {\operatorname{Tr}F_0^N}.
$$

By multiplication of the coherent overlaps this is the free
Berezin trace in §1, with its ordered contacts and temporal
images. In particular the identity follows before taking
a zero-temperature or zero-mass limit on these rows.

For the scalar calculation work first on a finite spatial
torus with real bond variables in one color. Introduce a
positive auxiliary parameter $\epsilon$ solely to compute
the Gaussian identity. Put $X_\epsilon=X+\epsilon\,1$ and
$H_\epsilon=[X_\epsilon(X_\epsilon+4)]^{1/2}$. Use the
convolution $K_{\rm G}$ with kernel
$\exp(-\|A-A'\|^2/2)$ and multiplication
$v_\epsilon(A)=\exp(-A^T X_\epsilon A/2)$. For every polynomial
differential operator $W$,

$$
                   W K_{\rm G}=K_{\rm G}\mathcal P_{\rm G}(W).       \tag{8}
$$

This follows on Schwartz functions by integration by parts
for $\partial$, and for multiplication by a coordinate by
$A K_{\rm G}=K_{\rm G}(A-\partial)$ componentwise. The
commutator in (7) is a derivation, so its terminating exponential
respects products. Inserting the endpoint polynomial factors
in (8) proves exactly the scalar part of the recursion (4),
now with $v_\epsilon$. All kernel constants cancel in normalized
expectations.

The spatial-centered positive transfer
$v_\epsilon^{1/2}K_{\rm G}v_\epsilon^{1/2}$ has top vector
$\psi(A)=\exp(-A^T H_\epsilon A/4)$ up to its Hilbert norm.
In one eigenmode of $X_\epsilon$ of value $u>0$, the output
quadratic exponent has coefficient

$$
              u+\frac{2(u+h)}{2+u+h}=h,\qquad h=\sqrt{u(u+4)} .
$$

This follows by completing the square in the convolution.
The kernel is strictly positive and symmetric, and positive
as an operator by the Gaussian Fourier multiplier. It is trace
class by factoring into two Hilbert–Schmidt half steps. The
largest eigenvalue is simple with this vector: taking absolute
values of a maximizing eigenvector strictly increases its form
unless it has constant phase almost everywhere, and two positive
eigenvectors cannot be orthogonal. Thus at fixed spatial size and
$\epsilon$ the centered normalized trace tends to this vector
state as the time length tends to infinity. Polynomial differential
insertions at the final slice are allowed: their product with one
transfer has a polynomial times a decaying Gaussian kernel, hence
is bounded, and the remaining trace-class powers converge after
dividing by the top eigenvalue to those powers.

Passing from the final $v_\epsilon W$ insertion to the centered
state conjugates $W$ by $v_\epsilon^{1/2}$ on the left. Thus
$d=\partial/2$ in the uncentered calculation is read as
$\partial/2+X_\epsilon A/4$ in the vector state. For the
centered derivative $\partial/2$ itself the ordered contractions
with $x=C_s A$ are

$$
 \begin{array}{c|cc}
   & x & \partial/2\\ \hline
 x & C_s H_\epsilon^{-1} C_s^\dagger & -C_s/4\\
 \partial/2 & C_s^\dagger/4 & -H_\epsilon/16 .
 \end{array}                                                         \tag{9}
$$

Indeed $\psi^2$ has covariance $H_\epsilon^{-1}$, and
$(\partial/2+H_\epsilon A/4)\psi=0$. Commuting this annihilator
to the right and its adjoint to the left gives all pairings
as in [ordered slice (9)–(11)](wilson_slice_limit_dec12.md).
In any fixed polynomial the extra $\epsilon A$ terms vanish
in the limit, since their variance matrix is bounded by
$\epsilon^2/\sqrt{\epsilon(\epsilon+4)}$ and their commutators
with derivatives are $O(\epsilon)$. The spatial limit at fixed
$\epsilon$ gives Fourier integrals. Then the bounded symbols
in (9) converge almost everywhere to those of the ordered
slice. The $X_\epsilon A$ terms also occur when conjugating
through each spatial multiplication in (4); the same estimate
handles them, since the number of operations is fixed and
(8) introduces only ordinary derivatives. This proves that
the limiting auxiliary calculation is exactly the one in §3.

## 5. The four-dimensional covariance

The same scalar transfer product before the reduction has
quadratic action

$$
 \frac12\sum_{t\ \mathrm{time\ slices}}
  \left(\|A(t+1)-A(t)\|^2+\|C_s A(t)\|^2+\epsilon\|A(t)\|^2\right).
$$

The temporal differences and spatial curls in this action
are the very variables in (6). At spatial momentum $k$ and
temporal momentum $t$ write $D$ for the four-dimensional curl
symbol restricted to potentials with zero temporal component.
Then $D^\dagger D=X(k)+(2-2\cos t)1$. The covariance of the
faces is

$$
                     D(D^\dagger D+\epsilon\,1)^{-1}D^\dagger .       \tag{10}
$$

Its norm is at most one. For $e^{it}\ne1$ every full curl
has such a potential: subtract the gradient with scalar
component the temporal potential divided by $e^{it}-1$.
Consequently (10) tends to the **full** curl projection almost
everywhere. In particular the longitudinal bond sector has
not been discarded. At fixed $\epsilon$ the time and then
space limits are ordinary Riemann integrals; bounded convergence
then applies. The same limiting entries follow directly from
the periodic four-dimensional $P$ in §1, whose bounded
symbol is continuous off the origin. This proves the agreement
for every fixed patch in three independent colors.

For spatially diverging patches, the ordered slice expression
factors in the scalar variables and has no cross-patch fermion
contractions in the limit. The same holds in the claimed free
answer. For $P$ delete a small momentum ball, then approximate
the smooth part by trigonometric polynomials as in [ordered
slice §6](wilson_slice_limit_dec12.md). For the thermal spin
inverse use [the shifted grid bound (2)](thermal_mass_response_dec12.md):
its norm is at most $C_J/|k|$ for four-momentum $k$, so the
ball of radius $\delta$ costs at most $C_J\delta^3$ in every
kernel entry by the dyadic grid count. Away from zero the
symbols are uniformly continuous on the compact mass family.
A fixed trigonometric polynomial has vanishing discrete
coefficient at diverging periodic distance, also on a shifted
grid, since the shift only changes the phases of aliases.
The same argument covers diverging temporal displacements
in the **free** integral. This establishes the spatial
subsequence assertion. Every sequence has such a subsequence,
which proves the uniform statement (1).

[Finite checks](check_wilson_patch_limit_dec12.py) include
polynomial transport, coincident crossing leaves, several
successive gaps, the centered derivative and longitudinal
projection. The physical separation $N/3$ is outside (1).

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
