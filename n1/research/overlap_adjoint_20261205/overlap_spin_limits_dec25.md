# The four spin transitions in the physical-limit arguments

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01–D12.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **ae488a8fc812ecec4a2e87af6e2953581db3f38d**.

Use the [four-sign law](overlap_spin_regulator_dec25.md).
This is a substitution in the evidence of the pinned assessment.
The mass, coupling and sequence of each argument below are part
of its hypotheses. In particular §2 and §4 do not change the
family fitted in §3.

## 1. The compact comparison including mass zero

On the [clover sequence](overlap_clover_target_dec23.md) take
$$
 \begin{aligned}
 a&=(32\cdot3^j)^{-1},\quad N=32\cdot3^i,\quad i\ge j,\quad
        A=N^3,\quad V=N^4,\\
 \beta&=3\log(1/a)/\pi^2+\xi e^{-(32\cdot3^{2j})^8},\qquad
 \ell=1+\log\beta,\quad s=\ell^{33}\beta^{-3/2}.
 \end{aligned}
$$
Use the new permitted displacement $\xi$ of
[the local fit](overlap_spin_axis_dec25.md). For the geometry at
issue the same estimates work throughout the bounded displacement
interval. For $0\le m\le1$ use the original $p_m,Z_m$ at these
signs. With a fixed margin $c_0$ take $i\ge j+c_0$ and
$n=16\cdot3^{j+c_0}$. For $t=n^{1/3}$ and $v=\max(m,e^{-t})$,
[pressure (5)](overlap_spin_pressure_dec25.md) gives
$$
 0\le\log(Z_v/Z_m)\le C[A+V(1+\log t)/t].
$$
The proof of that bound uses even equal spatial periods,
$\beta\le N$ eventually, and a time cut. It does not require
an upper bound on $\log N/\beta$.

In [boxes (3)](overlap_massless_boxes_dec23.md) truncate the sign
at $\lceil C_1t\rceil$ and delete the indicated boundary layer.
Every internal row of the compression is conjugate by site
signs to the same row in an open tile. This gives **one**
open integral for the four-sign $N$ cube and the original
thermal $2n$ cube. In either comparison the singular-value
floor of the truncation is at least $v/2$ before compression,
and the real part after multiplying by chirality gives the same
floor on the compressed block. The compression loses at most
$CVt/n$ slots at cost $C(1+t)$ each. The remaining sign error
per site is at most $C(e^t+s^{-1/4})e^{-3t}$. Gauge reflections
and tangential bins are periodic. Thus the per-site difference
in log integrals is bounded by $Cn^{-1/3}$ for each of the
powers and tilts in that formula.

Use the original thermal proofs on the **auxiliary** $2n$ cube
only, including the matched trace tilt at $\beta^{-2}$ and
the pure gauge denominator. Transfer through this common open
integral, at zero tilt as well. The passage from $v$ to $m$
in the trace costs $CVe^{-t}s^{-1/4}$ by the singular circle.
This proves boxes (4) on the new cube. In particular the log
second moments relative to pure gauge are bounded by $CVs$
and $Cn^4s$ for the torus and open tile respectively. The
trace exception has probability at most $e^{-cV\beta^{-2}s}$.
For the marginal relative entropy add $\log(Z_v/Z_m)$ to
the pointwise upper comparison before disintegration. Translation
conjugates each shifted seam back on the spinors. The chain
rule divided by $V/n^4$ gives $Cn^4(1+\log n)n^{-1/3}$ in
boxes (5). This comparison has never identified the two
probability laws. Taking $c_0=0$ and the two floored masses
also gives boxes (6)–(7) using scale pressure on the original
$2n$ torus.

For completeness, in [the axial replacement](overlap_massless_windows_dec23.md)
when $N\le a^{-12}$ use [pressure (3),(5)](overlap_spin_pressure_dec25.md)
in [the interval entropy](overlap_thermal_rows_gauge_dec23.md)
at $T=\beta^6$. The rectangle event is a gauge estimate, and
on the signed kinetic form the transported length difference
is bounded by the norm of the covariant difference. All
contractible face errors therefore have the same bounds.
Equivalently use the trace estimate just proved with the
corresponding exceptional exponent where the filter is used.
The signs in the two-variable determinant expansion are fixed
before the link integration and do not change a range, a
conditional product of pure laws or a separated rank.
For $N>a^{-12}$ use [separation (1)–(4)](overlap_massless_separation_dec23.md)
with its own floor and number of auxiliary copies. Its relative
determinant error uses the gap at the floor. Its change of
density uses (5) of pressure at that floor. In the final
binary split retain only the exterior of axial radius $a^{-2}$.
The sum of distances before stopping is less than $2a^{-2}$.
This preserves the entropy bound $CA\beta^{-1/8}\ell^{40}$
and variation bound $Cq^{3/2}\beta^{-1/16}\ell^{20}$ on $q$
eligible distinct gauge segments. A spin path on any one
segment still carries its known sign.

At fixed $\beta$ one can check the input of
[the volume-first argument](overlap_massless_state_dec23.md)
without any matching of states. For fixed $t$ compare the two
pressures at $v=\max(m,e^{-t})$ by (1) of pressure at
$u=e^{-t}$. Both clips are inactive there. Undo the two
floors by (5) there. Uniformly in $m$ the resulting difference
per site is at most
$$
 C\{(1+e^t)/N+(1+\log t)/t\}.
$$
Send $N$ to infinity first and then $t$ to infinity.
On the infinite lattice the finite-range massive approximants
can be taken off all cuts. Hence the same infinite-volume
variational upper bounds hold on each weakly converging
subsequence. Equality of the sum forces equality of the three
bounds separately, exactly as in the cited (1). Subtracting
the relative entropy to a tiling by the actual smaller
marginals and using joint lower semicontinuity gives (2)
there. Thus finite-link convergence is in variation. This
claim concerns the ordered limits, with no uniqueness assertion.

## 2. D01.1, D04.1, D06.1, D07.1 and D10.1

Use one geometry and all positions, rays and anchors of
[the target](overlap_clover_target_dec23.md). On a compact lift the cuts can be
moved off the tile interiors in use. Keep $Y$ with six clover
columns $F_p/g$ and its polar array $P=(YY^T)^{-1/2}Y$,
zero off full row rank. The sliced Gaussian, open planes and
[edge clovers](overlap_edge_clovers_dec23.md) are gauge
computations. Their Fourier meshes are **periodic**.
The real skew exterior computation transported from Wilson
in [bands §1](overlap_clover_bands_dec23.md) is applied to $CD_m$ with the
positive exponent and the actual signed eigenspaces. The
antiunitary commutes with the real signs. No free spatial
constant spinor is used.

In [projection (1)–(3)](overlap_clover_projection_dec23.md) the union of the pure
events is transferred by §1. For $t=\beta^{-1/10}$ now,
$\delta=\beta^{-1/60}$, the cut of a unit vector in
$\mathbf1_{[0,t]}(|D|)$ has total squared signed gradient
bounded by $Ct^2$. On each good box all signs are trivial
in its tree frame. With $L=\lfloor\beta^{1/12}\rfloor$,
the cost $CL(t+L^{5/2}/\sqrt\beta)$ is at most $C'\delta$.
The same clamp, omitted sites and mean projection therefore
give $\|\mathbf1_{[0,t]}(|D|)v\|\le C\delta$ for the rows
$v(x)=a^2h_x f(ax)$ there, outside the common failure event of
probability at most $Ca^{1/3}\beta^3$. Zero modes are included.
A single unpaired run against a local column still integrates
to zero in Haar measure since its fixed sign multiplies a
single adjoint matrix.

The mixed matrix $M^*$ in projection (3) retains, against
the Euclidean plane metric, the two-by-two matrix
$$
 G=\begin{pmatrix}
  3\kappa&\mathbb E_{\rm G}\operatorname{tr}\sqrt{YY^T}/6\\
  \mathbb E_{\rm G}\operatorname{tr}\sqrt{YY^T}/6&1/2
 \end{pmatrix}.
$$
Here $\kappa$ is the one-color clover variance and the
expectation uses the independent centered Gaussian entries
with that variance. A ray pairs only with a ray at the same
anchor. There is no Hodge-star term. For $a\beta^{-1/40}\le m\le1$
the two terms in the squared weighted row estimate cost
$$
 C\{(a/m)\delta^2+a/t\}\le C'\beta^{-1/120}.
$$
The signed lists of singular slots have the same absolute
determinant bound. The bad-set factor
$\exp(C_R\beta^{41/80})$ at total radius $R$ is absorbed by
the above probability. For $k$ equations then $l$ ordinary
fields, retaining the equation correction, the resulting
[field-order law](overlap_clover_limits_dec23.md) on the subdivided graph is zero
unless $k=l$, and then is
$$
 (-1)^{k(k-1)/2}\det[-M^*_{i,k+j}]_{1\le i,j\le k}\,dW.
$$
Here $dW$ is the product probability Haar law on the
distinct elementary segments. Its error in the stated joint
variation norm is
$C_R(\beta^{-1/120}+q^{3/2}\beta^{-1/16}\ell^{20})$.
For degree $b>0$ the joint seminorm is $C^{6b+2}$ since the
frequency shell exponent is $4b-1+b-6b-2=-b-3$.
The same diagonal, subdivision, adjoint and ordered contact
identities pass to the limit. Moving the whole lift, including
anchors, gives continuous translation and spin covariance on
these labels.

For the unmarked laws take the joint expanding limit, or
the continuum limit at each sufficiently large fixed side
followed by expansion. For the volume-first order use §1 at
fixed cutoff and [state §3](overlap_thermal_boxes_state_dec23.md) at each fixed $m>0$.
The inverse approximants use a compact spectrum separated
from zero, at that spacing only. The balanced and specified
chiral massless readings reduce to the numerical contacts
of bands §3 and [chiral §2](overlap_clover_chiral_dec23.md) with the unrestricted
denominator. This avoids any infinite-volume index selection.

In the positive-time test include the identity in the dictionary.
With margin $\tau$ on the positive mass window take $k=\lfloor\tau/(8a)\rfloor$ in the sign
series on each insertion and internal subtraction. The
unmodified action still has all the seams. No truncated
walk of length at most $2k-1$ crosses either boundary.
The cost
$$
 C_R\frac{\beta}{am}(127/128)^k
             \exp\{C_R\beta(1+a/m)\}\le C_{R,\tau}e^{-c\tau/a}
$$
uses the same mass floor. The paired electric signs multiply
to one, and reversing the spin pair removes the charge
congruence minus. No pair crosses the plane in the limit.
The reflected form is $\overline{s(F_i)}s(F_j)$ with $s$
the one-word limit, hence positive of rank one. This gives
no energy excitation.

At zero retain the balanced bound $\beta^{-1/60}$ in place
of $\beta^{-1/120}$, the vanishing extra equations and odd
excess, the two-excess same-chirality restriction and the
specified rank-restricted chiral lists. The removal of high
marks in bands (6) for other lists is **relative** to the
retained low list and requires $aN\le\beta^{1/32}$, or
$aN\le\beta^{1/3}$ for local columns alone. The second
estimate of projection (1) follows using §1 at $\beta^{-1}$
with denominator $Z_0$. These bounds have not been used
as an absolute estimate on a saturated quartet.

**D01.2.** In [the same-Weyl estimate](chiral_two_point_spectral_variation.md) the
orthogonal bands of the actual $|D|$ commute with chirality.
The part $D^{-1}-1$ reverses it on the invertible sector.
On a kernel of complex dimension at least four every two-row
coefficient vanishes. Orthogonal Cauchy–Schwarz and the signed
coisometries give the same bound
$(b_i b_j)^{-1/2}\langle|L|\|F_i\|_2\|F_j\|_2\rangle_0$
for any measurable partition, widths $b_i,b_j$, retained
rows $F_i,F_j$ and bounded spectator $L$. The shared noise
is separate. In physical tests on the unit torus the fine
variation carries $1/N$ against the two quadrature norms and
the spectator supremum. On one grid of width $b$ the full
unfiltered contact in (3) there carries
$(1+b^{-1})(b/N)/2$ against the diagonal quadrature.
The full opposite-Weyl low-energy statement
on the fitted family remains open here.
## 3. D02 and D05 on the fitted zero-mass family

Use the new selection of [blocking §4](overlap_spin_blocking_dec25.md)
and [the physical radius](overlap_ap_radius_dec25.md). All
restrictions to a subsequence in this section are made on this
selection. For the [fixed-period diagonal §4](overlap_spectrum_limits_dec25.md) the
Fourier test in each spinor variable has frequencies
$(2j_\mu+1)\pi/d$ in **all** directions of the box of side
$d$, $j_\mu$ integers. Even tests are periodic. Multiplication
by the smooth unit-modulus shift on a lift gives the original
density and shell estimates with finite constants at each
fixed period. On an expanding box use a fixed independent
chart enclosing the compact tests. Include all levels and
periods, countable test lists, the finite choices of rounding
and the root patterns below, retaining strict increase of the
birth level.

**D02.1.** Use [the direct unmodified comparison](overlap_mixed_expanding_dec25.md)
with $d_l=3^{i_l}$, $N_l>l$, $a_{N_l}=(n_0L^{N_l})^{-1}$.
Delay the latter choices so that the first $l$ fixed periods
are included, the error of the fitted logarithmic ratio is
less than $1/l$, $\log d_l\le\log(1/a_{N_l})/l$ and all the
onsets of that comparison hold. Both logarithmic ratios in
its (1) then tend to $3/\pi^2$. The cuts outside the common
lift are changed by site signs of determinant one. Common
prefixes of a signed ternary mean cancel on a paired leg.
The mixed coefficient with equations first is $v_p^TC^{-1}v_q$
in left-source order. The ordinary covariance includes the
fine contact $a_N C^{-1}$ and the shared birth
$a_N(\min(h,h')-1)C^{-1}/2$ on the corresponding contracted
rows at fine widths $h,h'$. Subtract the full equation
self-pair. For the unblocked test $h=1$ there is no birth.
For the fields themselves retain the permutation of the left
sources as in §2.

In the [equation reduction](overlap_mixed_equation_dec25.md) no background division
is made. The contact comparison at $b$ unit tags costs
$C_1\max(1,b)^b a^{2\varepsilon}$ before gauge projection,
$\varepsilon=10^{-9}$. The empty coefficient in the remaining
comparison uses the actual vacuum. The additional variation
error is bounded by $C(d_l x_N^3)^4 K'_t x_N^{-30}$, where
$x_N,K'_t$ are the large parameter and Fourier bound of
expanding §1. Its onset $d_l^4 K'_t\le x_N^{1/1000}$ suffices.
Apply this on the entire measured graph, then push forward
by each path word. The four transitions are multiplicative
under subdivision and known before evaluation. No power of
the number of repetitions of a path is charged. The cell
counts on a support of side $D$ use $(2+D/u)^4$ at physical
width $u$. This retains the joint $C^{10b+2}$ seminorm,
the compact smooth fine tests and arbitrary bounded Borel
multipliers on the declared fixed graphs. The [older valence alternative](overlap_valence_target_dec23.md)
uses [pressure §§3–4](overlap_spin_pressure_dec25.md) in
[the slab estimate](overlap_valence_slab_dec23.md) and [the cell estimate](overlap_valence_cells_dec23.md).
There $DD_m^{-1}$ occurs only on a marked line, and signed
transport is unitary on that line. The direct proof above
does not require the alternative.

**D02.2.** For [the complete list](overlap_mixed_family_dec25.md) take the
actual signed measured fields $u^{3/2}\sqrt h Q_hD\lambda$,
$u^{5/2}\chi_k$ at $h=3^k$, $u=a_Nh$, the noiseless choices
and the auxiliary $B_l\lambda$ at each fixed observing level
in its original units. Retain the whole ket in [density](overlap_mixed_density_dec25.md)
and [sewing](overlap_mixed_sewing_dec25.md) until after variation convergence on the
joint measured and auxiliary gauge arguments. Thus jointly
Borel rows at each fixed resolution and their products can
be chosen on that space. Use [raw (1)–(3)](overlap_mixed_raw_dec25.md) on the
whole output exponential. With the 24 odd and six even
renormalized coordinates use their prescribed birth
$t=\lfloor(\log_L\log x_N)/8\rfloor$ in that raw experiment.
The additional microscopic birth option has exactly the
centered restrictions in family §1. Keep the single and
double preimages, incident terms and scalar subtractions.
Use [raw contacts](overlap_ap_raw_dec25.md) for the enlarged
compact-support estimate. A common fixed auxiliary resolution
is not a bound on a growing collection of coordinates.

In [saturation (1)](overlap_mixed_saturation_dec25.md) the ordered kernel lines
supply $\prod_j\sigma_j\eta_{j,1}\eta_{j,2}$, where $\sigma_j$
is positive on an empty plus line and negative on a filled
minus line. Under a frame change the kernel is conjugated
together with the rows, so the signed complementary determinant
on each selection, in particular the first four bare rows,
has the same formula. Equations and noise cannot fill a kernel
line. On the elementary and auxiliary lists of saturation §2
one may project the centered ket to the specified index before
row extraction. Retain the unrestricted denominator.

For the more detailed marked estimates of [exterior (5)–(6)](overlap_spectrum_exterior_dec25.md)
the signed real paths preserve all row norms and the square
identity, and the charge excludes every scalar below weighted
degree four in the stated one-chirality expansion. Thus for
$m$ rows here, including $l$ local rows of that chirality,
the variation bound remains
$$
 e^{C_0 V_0} Q^m(1+l)^l a^{2l-m/2}.
$$
Here $V_0$ is the fixed-resolution volume and $Q$ the
polynomial cost in that calculation. For the specified local
lists $l\ge m/2$ after choosing the majority. With the delayed
onsets the bound is $[C(1+m)a^{2/5}]^m$. In
[separation (3)–(6)](overlap_spectrum_separation_dec25.md) a polynomial range estimate
uses signed hops of the same norm and distance on the torus.
Subtract only the high **cross** kernel between different
insertions. The high kernel kills the kernel of $D$.
Consequently the error at fixed period and separation
$\Delta>0$ is bounded by $C_{b,d,\Delta,P}a^P$ for each
fixed $P>0$ with the specified smooth summed filter. A pair
within one bilinear is untouched. This does not settle
absolute marked variation on arbitrary high bands or the
shrinking physical low window in D01.2.

**D05.** In [sparse (1)–(5)](overlap_spectrum_sparse_dec25.md) the path sorting
identities hold with four signs since an interchange within
a lift changes no winding. For stride $K$, telescoping from
a zero at its marked corner costs $4K^5$ in squared norm
by unitarity on every step. Thus the original $c_K>0$ applies
to both diagonal compressions. Keep the full displaced plane
in the triangular inverse, with norm at most $3/c_K$, before
the relative logarithm estimate.

On the unit torus take precisely the [fixed scale of margin §2](overlap_spectrum_margin_dec25.md).
The first $s$ with $n=n_0L^s\ge8\tau(x_s)^{-1/2}$ gives
$V=n^4$, $Vw(x_s)\le(8L)^4/S_{x_s}$ and
$\exp(Vw(x_s)/1000)-1\le1/2$. For the smooth flux class
$dx_1\wedge dx_2+dx_3\wedge dx_4$ the absolute index is
$(2^2+(-2)^2)2/2=8$. Each additional flat spin holonomy
is obtained by a continuous scalar phase on a cut. All
plaquettes are unchanged throughout, so the Hermitian
Wilson gap on the complex space preserves the rank. This
step compares ranks only. Use the real structure again
at the endpoints. The link balls of radius
$\rho=\tau(x_s)/32$ stay in the same rank by the chord
and gap bounds of margin §2. Thus the original projection,
nonnegative line sum and fixed-scale density lower bound
hold on the new law. With the same constants as
[witness (4)](overlap_spectrum_witness_dec25.md) at the chosen scale,
$$
 \lim_{N\ {\rm selected}}\mathcal W_N
   \ge \tfrac12(c_1\rho^3)^{4V} e^{-2BV}(c_K/3)^{12V}
   >0=\mathcal W_{\rm Wick}.
$$
Indeed every matched contraction in [probe (4)](overlap_spectrum_probe_dec25.md)
preserves zero chiral surplus, whereas the tested surplus
has magnitude eight. The proof concerns the fixed matched
same-chirality covariance. As pointed out in
[the separate reading §3](overlap_separate_reading_dec25.md),
a mixture with different same-chirality covariances at
individual draws need not obey this comparison. No margin
uniform in the volume, or identification of every retained
functional in a reconstructed field algebra, follows.
## 4. D03.1 and D03.2.1

Keep [the edge geometry §§1–2](overlap_edge_target_dec23.md),
$$
 b=3^j,\qquad a=(32b)^{-1},\qquad
 d=3^{\lfloor\log_3(1+\log(1+j))\rfloor},\qquad
 N=32bd,\qquad \beta^{-1/4}\le m\le1 .
$$
Use the displaced logarithmic coupling of §1 and the same
$m$ in the law and insertions. The lower endpoint tends to
zero in lattice units and $m/a$ tends to infinity. For each
fixed compact support include the six runs, terminal paths
and every finite stencil in the lift before placing the
four cuts. The longest connected correction has diameter
bounded by $C_Q a(\beta^5+H)$ for $Q$ odd slots and total
difference order $H$. A lift with a fixed extra margin thus
suffices. Use [pressure §5](overlap_spin_pressure_dec25.md),
the signed shifts of the regulator and the actual skew
polynomial for $-D_m^{-1}C^{-1}$ in
[the current extension](overlap_current_products_extension_dec23.md). In particular the negative
covariance sign is distinct from the alternating subset sign.

Keep [local products (1)–(4)](overlap_local_products_dec23.md), including all
$1\le q\le12$ ordered gluinos and $s=0,1$ clovers on the
new singlet vertices, with weight $a^{4-3q/2-2s}g^{-s}$.
Use [repeated jets §§1–2](overlap_repeated_jets_dec23.md) for additional vertices
with ordered differences, no clover on those new vertices
and weight $a^{4-3q/2-h}$ at total order $h$. In the
subset calculation a loop kills the residual operator.
For a loop-free connected part with $t$ vertices, $e$ edges,
$z$ singlet vertices and orders $h_i$ subtract through
$$
 j=3e+2z+\sum_{\substack{i\\\mathrm{vertices}}}h_i-4(t-1)
$$
at the common centroid, using the identity for $j<0$.
Count the orders even on partially assigned vertices.
Only on full assignment to a differentiated vertex subtract
through $r-1$ in the equation partner of each slot of order
$r>0$. Keep the original $-C^{-1}$ in equation-first field
order, the independent paths or the specified common short
returns with independent paths at a crossing. Conjugation
by site signs commutes with both ordered difference
operations. The existing support, triangular inverse and
chain consistency arguments therefore apply term by term.

The remainder gains one power of $a$ up to fixed powers
of $\beta$, including the placement estimates because
$d^8(1+\log\beta)^{33}\beta^{-3/2}\to0$. Use test orders
$8d'+3Q+4$ and $64(d'+Q+H+1)$ respectively at $d'$
independent positions. This retains the full-assignment
tensors before gauge projection. In particular the
individual pseudoscalar subtraction still leaves the
lower bound $6\int f^2$ on the lower limit of the negative
$a^2$-scaled real part by the twelve diagonal entries.
The [four-offset rectangle](overlap_repeated_frames_dec23.md) has color factor one
for the original paths by adjoint character orthogonality
and nine for the common returns. All four lifted contacts
are local to one chart. Neither calculation uses a
free-field positive-frequency sign or a chiral limit.

## 5. Remaining restrictions

* **D03.2.2, D04.2, D06.2, D07.2 and D10.2.** On the
  [fixed grids](balanced_gluino_gauge_equation_limit.md) subtract the full equation block.
  The surviving mixed block is
  $(b_i/b_j)^{1/2}Q_{b_i}Q_{b_j}^TC^{-1}$ on the actual
  signed paths before gauge integration. Shared legs cancel
  even at a seam. On the [separate massless cubes](four_space_balanced_equations.md)
  use $a=(32\cdot3^n)^{-1}$, $aN=3^n$ and
  $\beta=3\log(1/a)/\pi^2$. Select again on the bounded
  translated gauge cylinders. Each prescribed product at a
  common point is one cylinder, and paired equation contacts
  restrict the smooth joint test to its diagonals with factor
  $a^{3/2}a^{5/2}=a^4$. The positive gauge law is stationary
  and reflection invariant after the site changes. Thus
  [the common time profile](four_space_reflected_spatial_words.md) has the same error
  $(1-q)/(1+q)+2\sqrt2\,q^{N/4}$ times the squared initial
  norm, with $q=e^{-\lambda a}$ for fixed $\lambda>0$.
  For the positive-mass path tests retain
  [box rows (3)–(4)](overlap_thermal_boxes_rows_dec23.md) and [state §4](overlap_thermal_boxes_state_dec23.md).
  In the [positive box estimate](overlap_thermal_boxes_pressure_dec23.md)
  put the four cuts at tile boundaries and use the same
  auxiliary comparison of §1 with $v=m$ and $\lceil\beta^2\rceil$
  sign terms instead. Since $|\log m|\le C\beta$ the
  deleted-slot cost is $C\beta^3/n$ per site. This supplies
  the sharper marginal bound $Cn^3\beta^3$ needed there.
  The two signed projections at expense $C\beta^{-3/50}$
  per end give $C_R\beta^{-1/50}$ for four- and six-run
  ordinary rows when $m\ge a\beta^{-1/10}$. With one extra
  ordinary ternary tag, one projected end gives
  $C_R\beta^{-1/100}$ when $m\ge a\beta^{-1/20}$.
  In balanced terms both lists may be ternary, with no
  such excess cost. In particular all three conclusions
  hold at $m=a\beta^{-1/40}$. Use the same three orders
  on each fixed support with the surviving connectors of
  [frames §1](overlap_thermal_rows_frames_dec23.md) and
  all signs on the common lift.
  Separately, §1 and the proof of §2 apply to
  [the four spatial-frame species](overlap_slice_limits_dec23.md) in their stated
  mass range. Their spatial faces are internal labels, and
  the electric-plane conclusion of §2 does not establish the
  joint cross terms. None of these restricted diagonals
  identifies all mixed, derivative, gauge and saturated
  generators in a single renormalized hierarchy.
* **D08 and D09.** Keep [the bounded gauge history](../joint65_20261211/charges_1212/overlap_boundary.md)
  selected from the massless cylinders. Reflection $J$ and
  projection $P$ onto the positive histories give
  $A=PJ$ on that subspace. The boundary sector is positive,
  the auxiliary completion uses $|A|^{1/2}$ and its pairing
  still includes $\operatorname{sgn}(A)$. Translation and
  $AU_t=U_t^*A$ give the same contraction semigroup there.
  No sign was removed from the bulk form. The bounded
  boundary multipliers do not prove a physical Hamiltonian,
  Lorentz generators or unbounded electric estimates.
* **D11.** For [compact center surfaces](four_space_center_surfaces.md) the
  binary link change by $(-1)^{\lambda_e}$ removes the
  exact background $B=d\lambda$ and leaves each signed
  adjoint hop identical. Hence the full partition and
  contacts agree, with the mod-two intersection sign on
  fundamental paths. The translated signs converge away
  from the null set of collisions, also on the independent
  gauge base variables of the paired diagonals. No
  nonexact winding flux or volume transfer of §3 follows.
* **D12.** In [sector selection §§1–5](../joint65_20261211/response_1212/overlap_sector_selection.md) first
  choose the finite remote average with spatial offset
  $R^2$, time interval $[T,2T]$ and $T/R\to0$. Hold this
  support and the positive component weight $p_j$ fixed.
  Enlarge the box to include the support and its reflection
  away from every cut before advancing the cutoff index.
  The $L^1$ tolerance is $p_j\epsilon_j$ including the
  product of the two approximated square roots in the
  reflection-fixed case. Impose the finite-law tolerances
  relative to this same $p_j$. The resulting first $j$
  errors are at most
  $2\epsilon_j+2\epsilon_j/(1-\epsilon_j)$ without any
  lower bound uniform in $j$ on $p_j$. The extremality and
  defect statements remain on the specified histories.
  A positive-energy physical vacuum and the spatial charge
  boundary conditions remain separate requirements.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
