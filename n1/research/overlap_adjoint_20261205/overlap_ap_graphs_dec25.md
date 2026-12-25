# Joint variation at all degrees on the measured and auxiliary arguments

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **f9b4f37acb47ba2117582c82197d06fd9d22e41a**.
Use [radius (1)](overlap_ap_radius_dec25.md),
[measured (1)–(3)](overlap_ap_measured_dec25.md)
and [raw (1)](overlap_ap_raw_dec25.md).
We prove the summed form of [sewing (2)](overlap_mixed_sewing_dec25.md),
blob **0d6a9488e23f5b1585c1c9d9ba3f6696eb0f895e**,
on one growing sequence. A bound on every
degree separately with no growth estimate
would be insufficient here.

## 1. The coefficient norm and comparison

Take the joint source list in measured §1, with
arbitrary finite total radius $R$ per elementary
kind. Add [widths (1)](overlap_division_widths_dec25.md),
blob **9bf16fb3d6a8b0ed05467a775553da470bc5698c**,
at arbitrary measured widths including different
widths on different labels. Use its gauge-singlet
stencils, physical weight and compact profile
bound, six derivatives below $h_*$ and bounded
Borel tests otherwise, at total radius $R_g$.
Use the marks of radius §1 at its fixed positive
radius and the auxiliary outputs at arbitrary
fixed radii through level $s$, with the same
joint local history. Keep a common compact
support including all endpoints needed in that
history. Include the empty lists. At the joint
birth $t$ use the centered prescription or the
whole raw choices of raw (1).

Set $h_*=\lceil y(\log y)^{3/2}\rceil$ and let
$h=3^k$ be the first width with $ah\ge y^{-3}$,
as in [angles §§1–4](overlap_spectrum_angles_dec25.md),
blob **adbbd09d7f19999bfd1356b3c84a31726c380523**.
In this proof $W$ comprises the entire measured
grid of width $h$ and the fixed polygon products
of angles, with their actual rounding. It carries
every prescribed fixed positive grid eventually.
Let $A$ be the full auxiliary history from $s$
through zero, including all draws of these steps.
Let $\nu$ be the coefficient measure on $(W,A)$
before any evaluation of the level-$s$ output
ket, divided by the one physical $\mathcal Z$.
Order the elementary equations, ordinary labels,
renormalized marks and output slots as in sewing.
In detail, apply [family §2](overlap_mixed_family_dec25.md).
After the homogeneous sign in birth §1, the
inserted group is to the right of the remaining
output slots. For $p$ odd inserted letters and
$q$ remaining slots include $(-1)^{pq}$ on
moving the group to place those slots last.
For $p=q=1$ this is a minus sign.
The gauge labels are commuting. Sum the total
variations, using the Hilbert norm on each ket,
with the products of the indicated radii.

Let $H$ be fine product probability Haar and use
$\bar E,E$ as in angles §1. In $\bar E$ each
gauge average of width below $h$ is replaced by
its own physical vacuum mean. In $E$ the other
gauge averages are unchanged. Use the actual
discrete table of measured §2 in $\widehat Z$.
Let $\nu_{s,u}$ be the centered measure with just
the renormalized marks at birth $u$, the open
ket at $s$ and the history $A$. Then
$$
 \boxed{\displaystyle
   \left\|\nu-\bar E\, W_*(\widehat Z E\,dH)
                             \otimes\nu_{s,N}\right\|
       \le C\big(y^{-1/100}+L^{-(t-1-s)/40}\big).}                  \tag{1}
$$
Here $*$ denotes image measure. The right side
is uniform on the selected periods after one
delay for the specified physical data. There is
no volume-uniform assertion about the norm of
the **entire** leading open ket on the growing
auxiliary array. We will evaluate that factor
on its local arguments in §4. The estimate of
the **difference** is on the full graph.

## 2. Before gauge replacement

The gauge exponentials cost at most $e^{C_{\mathcal B}R_g}$
in coefficient norm. The renormalized insertion at
$t$ costs at most $e^{C V_t}$ in operator sum by
radius §3. The conditional laws are probabilities
and the further substitutions on the ket are
contractions. Equations (1) of raw and (3) of
measured therefore permit replacement of the
elementary polynomial by $\widehat Z T$ with
integrated error at most $C_R(a^{\varepsilon/4}
+y^{-1/100})$ before projection. This is done
before placing any multiplier on the output
coordinates. In particular the argument uses
neither a separate multiplier on a selected
equation contraction nor any division by its
sea density.

For widths below $h_*$ use widths (2).
The short gauge supports and derivatives there
are unchanged since the arguments are periodic
gauge products. The lifted marked estimates,
complete-line test and actual unmarked mean are
those of measured §2. Between $h_*$ and $h$
use angles §1. In a first or conjugate second
moment only a bounded number of distinct grid
edges occurs per summand. Apply Fourier (6)
at these lengths to the vacuum and to $|\rho_t|$
by the complete-line reading. In product Haar,
disjoint stencils have zero covariance. Bounded
overlap and the absolute profile sum give variance
at most $C_{\mathcal B}(au)^4$ for a lattice width
$u$ in this range. The integrated absolute
deviation from the physical mean against
$|\rho_t|$ is bounded by
$C_{\mathcal B} K_t'[(au)^2+y^{-9}]$.
Sum against the gauge radii by interpolation
in the exponential. All these deviations are
invariant under the full site rotations.
The orbit bound (2) of measured for the tree
factor of $\widehat Z$ applies at each background.
The remaining blocks of $\widehat Z$ use
bounded pairings on compact profiles, costing
at most $e^{C_{\mathcal B}R^2}$ in all degrees.
Indeed mixed entries with a tree are zero,
the two extra grid connectors are orthogonal
and the ray and local blocks are bounded.
After multiplying by $e^{C V_t}$ the total
gauge replacement error is at most $C y^{-5}$
by $ah<3y^{-3}$ and the onsets of measured §2.

The remaining measure on the fine links and $A$
before multiplication by $\bar E,\widehat Z,E$
is denoted by $\sigma$. Its variation sum over
the renormalized labels is bounded by
$K_t'e^{C V_t}$ and its marginal on $A$ is
$\nu_{s,t}$. For every coefficient it is
equivariant under site gauge rotations, with
unitary output on the level-$s$ slots. Use
here the physical wave and substitution, the
gauge-singlet marks and the simultaneous rotation
of the reference draws. Thus the variation of
each coefficient is invariant. Since
$ah<3y^{-3}<a_s$ eventually, the two powers
of three obey $h\mid L^{N-s}$. Every level-$s$
site is a width-$h$ corner in the common embedding.
Rotations off the width-$h$ corners fix both
$A$ and the output ket.

## 3. The measured graph with the open ket

Subdivide and identify collinear intervals in
the fixed polygons as in angles §2. Let $S$
be the distinct rounded endpoints. Eventually
each width-$h$ cell has at most one such point.
For each $v\in S$ keep the ordered connector
$T_v$ to the grid corner along the prescribed
digit chain and let $D$ retain these connectors
as well as $W$. Under rotations off the grid
vertices and $S$, each lower tree has independent
edge variables up to the product constraint on
this one chain, by leaf elimination followed by
Haar elimination of the internal chain vertices.
The signed adjoints use their same signs in
this integration. The resulting polynomial
$H_{k,S}$ of angles §2 depends only on $D$.
All its arguments, $A$ and the ket are fixed
by the eliminated rotations whenever they are
retained as endpoints or whole products. This
averaging is an exact identity against any
bounded test of $(W,A)$, applied coefficientwise.

In summed variation on $(D,A)$ we have
$$
       \|(D,A)_*\sigma-D_*H\otimes\nu_{s,t}\|
          \le C(1+y^{13})K_t'e^{C V_t} y^{-30}
          \le C y^{-10}.                                           \tag{2}
$$
To verify this, follow the geometry in angles §3.

* For a nonaxial polygon interval use one whole
  interior tick run off the grid and away from
  the other representatives and endpoints.
  With $\delta=1/\lceil a^{-1/4}\rceil$ there
  are at least $c/\delta$ candidate runs, and
  a transverse coordinate of fixed nonzero slope
  has distinct rounded values on them. At most
  $C(1+d/(ah))$ of these values are on grid
  layers. A surviving run has length at least
  $\delta/(2a)>h_*$. Off-grid axial intervals
  have a fixed interior segment with the same
  property. The $T_v$ stay within $Cah$ of
  endpoints. Apply [Fourier (3),(6)](overlap_division_fourier_dec25.md)
  with the other products and the two remaining
  pieces held fixed. It acts on the full ket
  at $t$. Subsequent marks and kernels cost
  at most $e^{C V_t}$ in their **sum** with
  every label assignment. They do not inspect
  the selected microscopic bonds. Thus replacing
  each such whole product by probability Haar
  costs at most $C K_t'e^{C V_t}y^{-30}$.
* In the remaining marginal a vertex off all
  grid lines occurs only at the end of its
  connector. Its rotation makes the product
  independent Haar with $A$ and the ket fixed.
  An extra interior vertex on a grid line has
  just one nonzero cell coordinate and its
  descent is a straight subinterval. Split
  at the **rounded** vertices. Keep an actual
  one-bond interval even at a near coincidence.
  Replace all intervals of length at least
  $h_*$ by the same Fourier estimate. The
  number of replacements is bounded by
  $C(1+y^{13})$ by delaying to have $d^4\le y$.
* Since $h>2h_*$ each surviving short edge
  has a distinct off-corner leaf. Integrating
  its rotation fixes the output and $A$ and
  gives independent Haar exactly. The same
  steps on fine product Haar are equalities.
  Multiplication in order, reversal, common
  intervals, and projection are contractions
  of variation. This proves (2).

Both terms in the difference (2) transform by
the same unitary action at the output sites,
including the action on $A$. Its coefficient
variations are therefore invariant under the
remaining endpoint rotations. To multiply the
difference by $H_{k,S}$, average its absolute
coefficient sum over those rotations. Together
with the already eliminated ones this is the
full rotation average, with Jensen's inequality
for the first averaging. The bound is
$A_R e^{C_{\mathcal B}R^2}$ as in §2. Use it
inside the variation of **each** coefficient
of (2) and sum the renormalized radii. This
justifies multiplication even though the
pointwise sum can grow with the number of
tree levels. Multiply by $\bar E,E$, project
to $W$ and undo the first averaging on Haar.
One obtains the comparison in (1) with
$\nu_{s,t}$ in place of $\nu_{s,N}$.

Finally [density (1)](overlap_mixed_density_dec25.md)
bounds the summed difference of these marginals
on $A$ by $C_{d,s,\mathcal B}L^{-(t-1-s)/20}$.
The conditional laws below $s$ are common.
The Haar factor costs at most the same fixed
rotation and gauge bounds. Use the last delay
of radius §5 on this full density estimate.
This proves (1).
## 4. Compact physical variation

On the auxiliary factor keep the coordinate readings
and local history $A_{\mathcal B}$ of radius §1,
including at all fixed earlier levels. Their
evaluation on (1) costs a fixed factor by the
alternating norm and finiteness in that box.
On the leading product use radius (1) after this
evaluation, before any choice of a multiplier.
The second factor depends only on auxiliary
arguments. The Haar bound acts on the other
one. Consequently the full variation on
$(W,A_{\mathcal B})$, summed over all the source
radii and the fixed output coordinates, satisfies
$$
 \boxed{\displaystyle
  \|\text{joint physical readings}\|
   \le C_{\mathcal B,s,R,R_g}
         \left(1+y^{-1/100}+L^{-(t-1-s)/40}\right).}               \tag{3}
$$
The constants include the fixed path, resolution,
stencil and geometry classes. This estimates a
joint Borel test directly by its supremum.
There is no decomposition assumption on a
function of both sets of arguments. The argument
used the product only after the variation
comparison with the original experiment.

Use the [family §§1,3](overlap_mixed_family_dec25.md)
test costs, blob **5f0685ba0bccbb970885783c60819db6a08d3579**.
For Borel measured rows at fixed widths first
expand in the measured coordinate basis. A
coordinate has deterministic cost at most
$u^2\max(1,\sqrt u)$ by measured §1 for
physical width $u$. Thus a Borel row costs
at most
$$
 \sum_{\substack{u\\\mathrm{widths}}}u^2\max(1,\sqrt u)
          \sum_{\substack{q\\\mathrm{site,\ spin,\ color}}}
                                      \|f_{h,q}\|_\infty .
$$
This expansion can be used in the analytic
estimate by splitting the radius of each label
between its coordinates in proportion to these
costs. A subset with a repeated original label
is then simply omitted. For auxiliary rows
use the corresponding fixed cell norm and
field-unit factor of radius §1. A general
coefficient array uses the sum of weighted
suprema. The compact and shrinking deterministic
tests use the actual square budgets, including
both for the noisy rows. Widths may vary among
the labels up to the prescribed depth.

For $p$ smooth position slots take the joint
test of [limits §5](overlap_spectrum_limits_dec25.md),
blob **2f19428dc3e6a3ba6589a983ed6b1277fa321221**,
Borel in $(W,A_{\mathcal B})$ with uniform
$C^{10p+2}$ norm in position. Localize to
the fixed charts and shift the odd frequencies
on all four axes or use the local spin lifts.
The absolute Fourier bound at frequency
$m'\in\mathbb Z^{4p}$ is
$C_{p,\mathcal B}(1+|m'|)^{-10p-2}$ times
that norm. The product of separate costs is
at most $C_{p,\mathcal B}(1+|m'|)^{4p}$.
The radial lattice shells have at most
$C_p(1+l)^{4p-1}$ points at shell $l$. Hence
the joint test costs at most a fixed multiple of
$$
        \sum_{\substack{l\ge0\\\mathrm{frequency\ shells}}}
                               (1+l)^{-2p-3}
          \sup_{W,A_{\mathcal B}}\|f(W,A_{\mathcal B};\cdot)\|_{C^{10p+2}} .
$$
Derivatives in the subtractions are covered by
the same absolute convergence. These distribution
costs are at fixed $p$. The summed coefficient
assertion (3) uses the separate test budgets
or their absolutely summable product extensions.
Reducing all radii by half gives a tail factor
$2^{-b}$ from degree $b$, independently of
the volume, cutoff, number of labels and the
measured depth.

Signed by OpenAI Codex GPT-6 /root under Li Botao,
25 December 2026 UTC.
