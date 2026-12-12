# Pressure and rough tails on each exact terminal fiber and each chiral sector

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d4db7eb9c758fc6c814b2522f24332a9de3128c5**.

## 1. The conditional integrals

Keep the original $N=32b$, $b=3^j$, $V=N^4$, $\beta/\log N$
in a fixed compact positive interval, periodic gauge and spatial
spin variables, antiperiodic spin in time, [original gauge
collar](../overlap_adjoint_20261205/gauge_weight.md), [November
half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
$D$ and positive Majorana orientation at zero mass. Denote the
vacuum Pfaffian by $p_0$, with free value $p_0(1)$. Use the
[exact disintegration](../overlap_adjoint_20261205/conditional_charged_pressure.md)
at **any** fundamental terminal products $W$, including central
signs. Trade the last fine bond of each straight terminal edge
for its product. All other positive links have independent Haar
probability before multiplication by the gauge weight. Denote
the weighted measure by $d\mu_{\beta,W}$, the unrestricted pure
integral by $Z_{\rm g}$ and the unrestricted vacuum by $Z_0$.
Remove the same plaquette constants in every comparison.

For terminal complex rank $r=12\cdot32^4$ and $|k|\le r/8$ an
integer, use the following two nonnegative densities on the fiber.

* At index $\nu=4k$ take the [complete physical terminal
  top](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
  $T_b$, with density zero outside this index.
* Use the [pure chiral coefficient](../overlap_adjoint_20261205/full_chiral_saturation.md)
  $x_b^{2|k|} B_{|k|}$ in the chirality for this sign, where
  $x_b=2/(b+1)$. For $k=0$ use $p_0$. For $|k|=1$ one can also
  take just the [ordered detected pair of quaternionic
  lines](../overlap_adjoint_20261205/prescribed_terminal_fibers.md),
  including the specified distinct cells and the connected
  factor $b^{-2}$ in place of $x_b^2$.

Write $Z_{B,k}(W), Z_{T,k}(W)$ for the corresponding chiral and
top integrals. For **each** of these integrals $Z(W)$, uniformly
over $W$ and these sectors, with $\varepsilon_\beta=(1+\log\beta)^2/\beta$,

$$
 \boxed{\left|\log\frac{Z(W)}{p_0(1)Z_{\rm g}}\right|
  +\left|\log\frac{Z(W)}{Z_0}\right|
  +\left|\log\frac{Z(W)}{Z_{B,0}(W)}\right|
             \le C_r V\varepsilon_\beta .}                            \tag{1}
$$

The [earlier fiber error per site](../overlap_adjoint_20261205/charged_fiber_square_root_pressure.md)
was $C_r(1+\log\beta)/\sqrt\beta$. The improved lower bound
uses the actual saturated minors. The determinant without rows
is identically zero on the charged rays.

Use [the original rough and spectral marks](overlap_physical_tails_dec12.md).
For a face $f$ put $X_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2)$
and $H_h=\sum_{f\ \mathrm{faces}}X_f\mathbf1_{\{X_f\ge h\}}$
for $h\ge0$. Order the singular values $\sigma_i$ increasingly
once per skew pair. Put $u=\beta^{-1}$, and use
$L_l=\sum_{i>l\ \mathrm{pairs}}\log^+(u/\sigma_i)$, with
$\log^+$ the positive part of the log and infinite loss at zero.
Write $\mathbb E$ for any one of the probabilities with its
**own** $Z(W)$ above. For $a=1/16$,

$$
 \boxed{\log\mathbb E\exp(aH_h+L_l)
        \le C_r V(\varepsilon_\beta+e^{-2ah}),
 \qquad l=
 \begin{cases}
   2|k| &\text{chiral, including vacuum and the two lines},\\
   r/2 &\text{complete top on the sector}.
 \end{cases}}                                                         \tag{2}
$$

The same conclusions hold after integrating over terminal
products, or restricting them to any set of positive product
Haar measure with the corresponding Haar volume in the reference
in (1). For the latter comparison in (1), average all fiber
integrals over the set with its normalized Haar measure.

## 2. Three subtractions for a minor

Let $Y$ be an $n$ by $n$ complex matrix of operator norm at most
three and put $\mathcal T(Y)=-Y+Y^2/2-Y^3/3$. The norm of the
$(n-j)$th exterior power is the product of the largest $n-j$
singular values. For $0\le j\le n$,

$$
 \log\|\wedge^{n-j}(1+Y)\|+
               \operatorname{Re}\operatorname{Tr}\mathcal T(Y)
             \le Cj+C\|Y\|_4^4,                                      \tag{3}
$$

where $\|\cdot\|_4$ is Schatten. In a singular value decomposition
of $1+Y$ replace the last $j$ entries by one, giving $1+\widetilde Y$.
The new determinant modulus is precisely the exterior norm,
including the case of a retained zero. The displacement has rank
at most $j$ and norm at most three. The triangle inequality gives
$\|\widetilde Y\|_4^4\le C(\|Y\|_4^4+j)$. Telescoping the three
powers changes the trace by at most $Cj$ by the trace norm bound
on the displacement. Apply [the scalar and determinant estimate
(6)](long_strip_dec12.md) to $\widetilde Y$. This proves (3)
without any condition on singular vectors or normality.

We record the ray bound in a form allowing several factors on
one common interval. Let a real seed have an admitted Wilson
gap bounded below, and write $A(z)=\mathrm{chir}\,D(U(z))$
with $A(0)$ its Hermitian half overlap. Take $n=12V$. Assume:

* The seed has $q=4|k|$ exact zero modes of the chosen chirality,
  all detected by the indicated rows with least singular value
  at least $c>0$. For $q=0$ use the vacuum. The **positive**
  singular count through $h$ is at most $C Vh^4$ for $0<h\le1$.
* The fundamental links and inverses are holomorphic in a
  neighborhood of $|z|\le4$, within $C\beta^{-1/4}$ of their seed
  values there. They are physical and admitted on $0\le z\le1$.
  On $I=[1-\beta^{-6},1]$ the sum of face deficits $E$ obeys
  $\beta E\le C V$.

Denote the chiral density, or vacuum, on this ray by $B(z)$,
including the physical factor. Then for uniform interval mean,

$$
             \mathbb E_I\log^+\frac{p_0(1)}{B(z)}
                          \le C_r V\varepsilon_\beta .                \tag{4}
$$

Indeed the finite Wilson stencil and the [fixed spectral
contour](overlap_full_pressure_dec12.md) give a holomorphic
$A(z)$ with $\|A(z)-A(0)\|\le d=C_1\beta^{-1/4}$ on the disk.
Lift each eigenvalue modulus of $A(0)$ below $d$ to $d$,
retaining its sign and taking positive sign on the kernel. Call
the resulting matrix $B_*$, fixed along the ray. For $0\le s\le d$
put $Y_s=(A(z)-is-B_*)B_*^{-1}$. Then

$$
 \|Y_s\|\le3,\qquad
 \|Y_s\|_4^4\le (3d)^4\|B_*^{-1}\|_4^4
     \le C_r+C V d^4(1+\log(1/d)).
$$

Use one term per exact zero and dyadic shells of the positive
count. The chiral coefficient is holomorphic using algebraic
inverse hops and ordinary transported transposes in the
[contact subtraction](../overlap_adjoint_20261205/chiral_terminal_zero_modes.md).
Form the scalar

$$
    f(z)= \frac{B(z)^2}{|\det B_*|}
                      \exp\operatorname{Tr}\mathcal T(Y_0).
$$

The coefficient through power $2|k|$ in the contact-subtracted
polynomial is a sum of at most a polynomial in $V$ (degree
bounded by $C_r$) of complementary Pfaffians deleting $j\le q$
rows and matching columns, times at most $2|k|$ source entries
and fixed combinatorial factors. This follows by expanding the
Pfaffian into pairs and choosing the source pairs before the
remaining Pfaffian. Each path has at most $4b$ steps and each
continued adjoint factor has norm at most $\exp(Cd)$. Thus
the scalar multipliers cost at most $C_r(bd+\log V)$ in log
modulus, including the sum and squaring. For each minor the
squared modulus is bounded by

$$
 \|\wedge^{n-j} A(z)\|
 \le \|\wedge^{n-j}(1+Y_0)\|\,|\det B_*|\,d^{-j}.
$$

Indeed the deleted matrix is a coordinate compression of the
charge-skew matrix, which has the same singular values as $A(z)$
by unitary multiplication. The bound for the square of a sum
uses the largest squared modulus and the squared term count.
Consequently (3) gives, for $H=C_r V(1+\log\beta)/\beta$ large
enough,

$$
 \log|f(z)|\le H,\qquad \log|f(0)|\ge-H .                            \tag{5}
$$

For the second inequality use the exact [chiral kernel
formula](../overlap_adjoint_20261205/chiral_terminal_zero_modes.md).
At the seed $B(0)^2$ is the positive singular product times the
squared detected volume and the squared physical factor. The
volume costs at most a constant and the strength at most
$C_r(1+\log N)$ in negative log. For positive moduli below $d$
the loss against $|\det B_*|$ is at most
$\int_0^d C V h^4\,dh/h$. The $q$ factors $d$ in that denominator
only help. The subtractions at zero have trace bounded in modulus
by $C(q+Vd^4)$.

By the [Jensen and Blaschke calculation after (6)](long_strip_dec12.md)
there are at most $C H$ zeros in a circle of radius between two
and three avoiding zeros. After division by the disk Blaschke
factors the log modulus lies above $-C H$ on $I$ by Harnack.
Each zero costs at most $C+6\log\beta$ in negative mean log
there by integrating the logarithm of the real distance.
Hence $\mathbb E_I\log|f|\ge-C_r V\varepsilon_\beta$.

For $s=\beta^{-2}$ the $j=0$ case of (3) gives

$$
 \log|\det(A(z)-is)|-\log|\det B_*|
            +\operatorname{Re}\operatorname{Tr}\mathcal T(Y_s)\le H .
$$

The trace changes by at most $CVs/d$ between $Y_s$ and $Y_0$.
By [the transported resolvent (1)](transported_resolvent_dec12.md),
$\tfrac12\log|\det(A(z)-is)|\ge\log p_0(1)-C V\varepsilon_\beta$
on $I$, since the free smooth determinant dominates the free
massless one. Subtraction yields

$$
 2\log\frac{p_0(1)}{B(z)}
 \le C V\varepsilon_\beta+H+CVs/d-\log|f(z)| .
$$

The right side is nonnegative by (5), also when the ratio is
below one. Average to prove (4). Isolated real zeros cause
integrable logarithms. In particular finitely many such losses
can be **added before** selecting real parameters.


## 3. The fiber chart and its Haar determinant

Take the [smooth representatives at every prescribed
$W$](../overlap_adjoint_20261205/prescribed_terminal_fibers.md).
Their curvature is uniformly bounded, the next singular value
is at least $c_r/N$, and their kernel detection meets §2.
The [plaquette count](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
is at most $C_r(1+Vh^4)$, giving the positive count of §2 by
the next gap. In a cut-open smooth frame their links $S_e$
satisfy $\|1-S_e\|\le C_r/N$ except at wrapping bonds. Restore
the prescribed site frames at terminal roots. This adds just
a bounded number of exceptional incident bonds. All seed face
chords are at most $C_r/N^2$.

Take $L$ the largest ternary power at most
$c_0\beta/(1+\log\beta)$ as in [the original frame, §§2–4](overlap_full_pressure_dec12.md).
Eventually $L\mid b$ and $N/L$ is even. Use the aligned $L$-boxes.
Reserve boxes meeting a straight terminal line, including both
endpoints of each fine bond of the line. We may in addition
reserve all boxes meeting the time slices $0,N/2$ and their
two neighboring layers on either side. At most
$C_r(N L^3+N^3 L)$ vertices are reserved. This second option
will allow actual temporal sewing. The inverse prefix solving
a last bond involves only reserved vertices. Every solved
bond is a crossing bond.

Use the following reference integral on **all unsolved links**.
For ordinary boxes use the selected good open-box set of
[(2)–(5) of the frame proof](overlap_full_pressure_dec12.md)
and its largest joint bin of boundary tangents in the smoothed
site frame $g_x$, with alternate reflections. Keep the open
gauge weights in these boxes. In reserved boxes set $g_x=1$.
On every free bond $e$ from $y$ to $x$ write

$$
                  X_e=\log(g_x^{-1}U_e g_y).
$$

Use product Haar on the remaining free variables. Impose
$|X_e|\le N^{-4}$ on free bonds incident to reserved vertices,
and $|X_e|\le 1/\beta$ on other crossings. Each restriction
on a crossing bond is made after the interior choices. In
particular the selected frames depend only on interiors.
With $d\lambda$ this reference and $E_{\rm int}$ the deficit
sum inside ordinary boxes we have, for large fixed $A$,

$$
 \int_{\beta E_{\rm int}\le A V}d\lambda
       \ge Z_{\rm g}\exp[-C_r V\varepsilon_\beta],
 \qquad
             \max_e |X_e|\le C\beta^{-1/4}                             \tag{6}
$$

on the selected free coordinates. Indeed relative to the
product of unrestricted open integrals the negative log
cost is bounded by

$$
 C_r\left[\frac{V(1+\log\beta)}L+
                    (N L^3+N^3L)(1+\log N)\right].
$$

Use the ordinary box probability and bin cost, Haar volumes
of the crossing balls and the bound one on any replaced open
integral. Dropping crossing weights bounds $Z_{\rm g}$ by that
product. For the excluded energy use half coupling on ordinary
boxes and pay $e^{-A V/2}$. The ratio to their unrestricted
open integrals is at most $e^{CV}$ by the [open sweep and
small-ball bounds](../overlap_adjoint_20261205/conditional_charged_pressure.md).
The unrestricted product itself is at most
$Z_{\rm g}\exp[C V(1+\log\beta)/L]$ by
[(4) of the rectangle calculation](fan_rectangles_dec12.md).
This proves (6).

On free links define the image by

$$
            U'_e(z)= g_x S_e\exp(zX_e)g_y^{-1}.                      \tag{7}
$$

Reconstruct the solved links from the actual line products
$W$, in the original order. The frames at all line vertices
are identity. At zero the image in the $g$ frame is exactly
the seed. For $|z|\le4$ both solved transports and their
inverses are within $C N^{-3}$ of those of the seed by
telescoping at most $b$ exponentials of size at most $4N^{-4}$
in each prefix. All other links in the $g$ frame obey the disk
bound of §2 directly. For real $0\le z\le1$, every plaquette
is close to its seed value in these frames, so is inside the
positive collar for large $N$. Index and physical orientation
are preserved. Terminal values and specified row frames are
unchanged.

Here is the Jacobian for fixed $z\in I$. Order the variables
by interiors first, crossings second. On ordinary interiors
subtract $U_e$ from (7). The middle displacement is

$$
        (S_e-1)\exp(zX_e)+\exp(zX_e)-\exp X_e .
$$

Every wrapping bond crosses boxes, and every restored root
belongs to a reserved box. Put $R=\lfloor\beta^{1/4}\rfloor$.
The bound on the two-field Lipschitz constants of $g_x,X_e$
in the maximum quaternion norm from [§4](overlap_full_pressure_dec12.md)
is $C R L$. Thus the displacement has Lipschitz constant at
most $C_r R L(N^{-1}+\beta^{-6})<1/2$. The same derivative
bound holds in translated tangent bases, including their
change between image and input. This proves injectivity on
ordinary interiors and bounds their log Jacobian in modulus
by $C_r V R L(N^{-1}+\beta^{-6})$ by the eigenvalue bound.
On reserved interiors, and then on each free crossing link
with interiors fixed, (7) is just translation on either side
of the log dilation. Its Haar Jacobian in angular coordinates is
$z[\sin(z|X_e|)/\sin |X_e|]^2$ with value $z^3$ at zero.
Its log costs $C\beta^{-6}$ and it is injective on the given
ball. These diagonal blocks suffice by triangularity even at
arbitrary wrap transitions. The solved bonds have **no**
Jacobian in the stated Haar coordinates.


For ordinary internal faces the true Wilson and collar log
weights differ from their reference values in absolute sum
by at most $C_r V(1+\beta)(N^{-1}+\beta^{-6})$. Indeed in the
$g$ frame compare the links with $\exp X_e$ using (7), and
use positivity and smoothness near the identity. On crossings
away from wraps and reserved boxes, the reflected tangents
match within $C/\beta$ and each crossing exponential has
that same chord bound. Thus these faces after (7) have chord
at most $C_r/\beta$ and log cost $C_r/\beta$ apiece. The
remaining faces cost at most $C_r(1+\beta)(N^3+N L^3+N^3 L)$
altogether, by the uniform positive collar about the seed.
All these costs and the Haar error together are at most
$C_r V/\beta$. In particular $\beta E(U'(z))\le C_r V$.
For each fixed real $z\in I$, writing $J_z$ for the absolute
Haar Jacobian and $w_\beta$ for the actual gauge weight, we have
on the selected domain of (6)

$$
          w_\beta(U'(z))J_z\,dU
                    \ge e^{-C_r V/\beta} d\lambda ,                   \tag{8}
$$

where $dU$ here is product Haar on unsolved links. Integrate
the true chiral density on the image, use (8), average over
$I$ and apply (4) and Jensen at each reference input. Equation
(6) gives the chiral lower bound in (1). The [positive
two-chirality formula](../overlap_adjoint_20261205/terminal_chiral_strength_and_index.md)
gives $T_b\ge[(1+b^{-1})/2]^{r/2}x_b^{2|k|} B_{|k|}$ there.
At two specified lines the squared strength ratio to $b^{-2}$
is bounded above and below by positive constants. This proves
the required lower estimates.

## 4. The upper integral on an exact fiber

With $C(u)=\prod_{i\ \mathrm{pairs}}\max(\sigma_i,u)$, each
density in §1 multiplied by $e^{L_l}$ is bounded by $C_r C(u)$.
At zeros use the estimate first with bounded truncated losses.
Indeed the chiral density has precisely $2|k|$ removed pairs
where positive. Its volume factor is at most one and
$x_b\le u$ eventually. The top estimate follows by expanding
up to $r/2$ pairs using [(2) of the tail proof](overlap_physical_tails_dec12.md).
By [the fieldwise comparison (2)](transported_resolvent_dec12.md),

$$
  C(u)/p_0(1)\le
     \exp\left(C V\varepsilon_\beta+
                       C\varepsilon_\beta\sum_{f\ \mathrm{faces}} X_f\right).
$$

Consequently the remaining upper integral has gauge weight
marked by $a H_h+C\varepsilon_\beta\sum_{f\ \mathrm{faces}}X_f$.
Drop all crossing faces of the aligned $L$-boxes **with their
marks**. Each combined factor is at most one for large $\beta$,
and no solved link remains. Bound the marked open integral
per box as follows. In the marked open measure use a largest
joint bin of boundary tangents of diameter $1/\beta$, reflect
$2^4$ independent boxes and join them periodically with
crossing links inside $1/\beta$ of identity. The actual added
face factors cost at most $C/\beta$ each in negative log,
and all marks are nonnegative and reflection invariant.
The open integral to power $16$ is therefore bounded by the
marked pure periodic integral of period $2L$ times
$\exp(C L^3(1+\log\beta))$, exactly as in [the unmarked
doubling](fan_rectangles_dec12.md).

On that even torus [the pure transfer estimates
(3)–(4)](overlap_physical_tails_dec12.md) apply at period $2L$.
Cauchy–Schwarz for the two marks and concavity at power
$8C\varepsilon_\beta\le1$ give an increase in log integral
per site bounded by $C(\varepsilon_\beta+e^{-2ah})$.
The unmarked periodic pressure there is at most
$p_\infty+C(1+\log\beta)/L$, by dropping wrapping factors
and applying the open bound (4) of the rectangle proof, with
$p_\infty$ the infimum of periodic pure pressures. Multiply
over the boxes and use $V p_\infty\le\log Z_{\rm g}$. Thus
the full marked integral including the fermion density costs
at most

$$
       p_0(1)Z_{\rm g}\exp[C_r V(\varepsilon_\beta+e^{-2ah})].
$$

Take $h>2\beta$ for (1), using also [the unrestricted vacuum
bound (1)](overlap_full_pressure_dec12.md). Divide by the lower
bound just proved and use monotone convergence for (2).


## 5. Detection, the bottom window and local tests

In fact (2) holds with **one more loss** inside the exponential.
Let $\mathcal V$ be the volume of the image of an orthonormal
basis of the full fine kernel under $Q_b$, using just the
indicated rows in the chiral case. Use one for an empty basis.
Then the additional loss is $\log(1/\mathcal V)$. On the
positive locus $\mathcal V>0$. In the chiral case simply retain
the volume factor in §4. In the top case use the exact
[formula (2)](../overlap_adjoint_20261205/terminal_chiral_strength_and_index.md).
Let $q'$ be the actual complex kernel dimension, possibly
larger than $4|k|$. Denote the **positive** singular values
increasingly with full complex multiplicity by $\lambda_i$.
The compression to the orthogonal complement of the detected
kernel image has $r-q'$ singular values. The $i$th largest
is bounded by $(\lambda_i^{-2}-1)^{1/2}$ by compression and
$D^{-1}-1$ on the positive space. Hence

$$
 \frac{T_b}{\mathcal V}
 \le x_b^{q'/2}\!
  \prod_{i\ \mathrm{positive\ modes}}\lambda_i^{1/2}
  \prod_{1\le i\le r-q'\ \mathrm{first\ positive\ modes}}
                              (1+x_b^2/\lambda_i^2)^{1/4}.
$$

Here the contact scalar $[(1+b^{-1})/2]^{r/2}$ is at most one.
Each of the first $r-q'$ positive factors combined costs at
most $2^{1/4}\max(\lambda_i,u)^{1/2}$. The remaining factors
are clipped by $e^{L_{r/2}}$ exactly. This gives the same
upper integrand $C_r C(u)$. In particular the estimate applies
jointly to a large rough energy, a large number $K_{1/N}$ of
singular values at most $1/N$ counted with full multiplicity,
and poor kernel detection. For all $t\ge0$,

$$
 \mathbb P\left\{a H_h+(K_{1/N}/2-l)_+\log(N/\beta)
                +\log(1/\mathcal V)\ge t\right\}
       \le \exp[C_r V(\varepsilon_\beta+e^{-2ah})-t].                 \tag{9}
$$

This counts the forced modes separately on the chiral law.
It permits loss of detection on smaller logarithmic scales.

Translate a fixed pattern by an independent uniform fine site.
For any one of its faces (2) implies by Jensen

$$
 \mathbb E X_f\mathbf1_{\{X_f\ge h\}}
      \le C_r(\varepsilon_\beta+e^{-2ah}),\qquad
 \mathbb P\{\|1-U_f\|\ge \rho\}
      \le C_{r,\rho}(1+\log\beta)^2/\beta^2
                        \quad(\rho>0\text{ fixed}).
$$

For a fixed number of distinct faces at arbitrary separations,
the [bounded Lipschitz comparison (2)](electric_thermal_law_dec12.md)
and [moment conclusion (7)](overlap_physical_tails_dec12.md)
hold on these translated fiber laws. Explicitly for
$Y_i=\sqrt{2X_{f_i}}$, the comparison is with the lengths of
three-color centered Gaussian vectors with independent color
columns, each of covariance the restriction of the periodic
linear curl projection to the pattern. The error for tests
bounded by one of Lipschitz constant at most one is at most
$C\sqrt{(1+\log\beta)/\lfloor\beta^{1/12}\rfloor}$. For products
of nonnegative real powers of total degree below four the
absolute error tends to zero uniformly.

To verify the transfer of that comparison, subdivide each
terminal cube separately into boxes with sides in
$[\ell,2\ell]$, $\ell=\lfloor\beta^{1/12}\rfloor$, adding
remainders to final intervals. Every solved edge crosses such
boxes. Relative to $Z_{\rm g}$ the pure integral with the
exponential of $s$ times the sum of all translated tests has
log at most
$sV$ times the Gaussian mean plus $C V((1+\log\beta)/\ell+s^2)$
for $|s|\le1$. Indeed drop the crossing weights and the
affected tests at cost $C|s|V/\ell$ for the tests. The remaining
product Haar and open integrals are precisely those of
[§2 through (5) of the bounded-test proof](electric_thermal_law_dec12.md)
in its pure case (overlap mass one). Its box, rank and bounded
incidence estimates require only these side bounds. In
particular the missing variables affect no remaining term.
Apply Cauchy–Schwarz at $2s$ with the fermion factor bounded
by $C_r C(u)/p_0(1)$. The integral of its square in pure units
costs $\exp(C_r V\varepsilon_\beta)$ by §4 with twice the
constant in the all-face mark. Divide by (1), use Jensen and
both signs of $s=\sqrt{(1+\log\beta)/\ell}$. Finally
$\mathbb E X_f^p\le C_{r,p}(1+\beta^{p-1}\varepsilon_\beta)$
for $1<p<2$ by integrating the displayed tail to $2\beta$.
Truncation as in the moment proof yields the claimed degrees.

These estimates concern the full original fiber integrals.
They allow unbounded ratios below the logarithmic error in (1)
and do not supply the required uniform C14 margin.
[Finite checks](check_overlap_saturation_dec12.py) cover the
minor and saturation algebra, solved product order, Haar
blocks and scales.
