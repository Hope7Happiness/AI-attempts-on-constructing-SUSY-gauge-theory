# The logarithmic flat-holonomy term and the full unfiltered thermal ultraviolet limit

Li Botao (李博滔), human operator. ChatGPT GPT-6, internal AI author
`/root/currents`. Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task overlap-adjoint-20261205, E09/E11 and charge input.
Input main `273f9dd0e56da557f47bb04152d118b982e38027`.

Use the original [thermal measure](../../../overlap_adjoint_20261205/measure_and_chiral.md),
[smooth collar](../../../overlap_adjoint_20261205/gauge_weight.md),
[clover and spinor conventions (1), (11), (12)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md).
The November donor [WilsonFrame.overlap and gw, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
uses the full half-normalized operator. In particular
$2D=1+\mathrm{chir}\,\mathrm{polarity}(H)$, so
$\mathrm{chir}\,D+D\,\mathrm{chir}=2D\,\mathrm{chir}\,D$ by the square of the sign on the gapped collar. No projected inverse is imported.
All twelve Majorana coordinates per site remain, with their original positive exponent.

## Result and order of limits

First keep the even thermal torus of side $N\ge4$, $V=N^4$, fixed and take $g\downarrow0$, $\beta=4/g^2$. There is zero external center background. Denote the original vacuum by $Z_0$. There is a strictly positive finite limit
$$
 \lim_{g\downarrow0}
 \frac{e^{-6\beta V} Z_0}{g^{9V-3}\log(1/g)} .
 \tag{1}
$$
With the same denominator before taking any limit, evaluate arbitrary finite products of

* scaled clovers $F_{\rho\sigma}^i/g$, or individual oriented plaquette antisymmetric parts $(U_p-U_p^{-1})/(2g)$ in the same color frame,
* ordinary unfiltered gluinos $\lambda$, including all components of $S_\mu/g$,
* continuous bounded gauge coefficients, including parallel transports along any fixed paths.

Take overall gauge-invariant contractions. The first limit is an explicit mixture described below. For adjoint transports and central-sign-insensitive probes, the next limit $N\to\infty$ on fixed finite patterns is exactly the independent product of the free **lattice** Maxwell curvature law and the massless free lattice overlap Wick functional, in the common frame. All polynomial moments of each fixed degree are included, even with coincident lattice positions. No fermionic row filter, small-eigenvalue cutoff, or truncation of the scaled curvature is needed. A subsequent observation scale $R\to\infty$ is treated in [the continuum calculation](../tangent.md) and [the Ward proof](README.md). This order does not give uniformity for a prescribed correlated $g_N$.

## 1. Flat configurations outside the central neighborhoods

After removal of the peak $e^{6\beta V}$ the weight is
$\exp(-S_W/g^2)\prod_p w(U_p)$ times the Berezin polynomial,
where $S_W=2\sum_p(2-\operatorname{Tr}U_p)$. Its zero-action set consists of flat links. A based gauge transformation (identity at one marked site) reduces a flat field to four commuting seam holonomies. Indeed in the lifted cube plaquette moves and retracings identify products on paths with the same displacement. The four fundamental periods therefore commute. Conversely a fixed set of commuting periods on the seam cuts gives a flat representative. Parallel propagation reconstructs the based transformation uniquely and smoothly from a fixed tree. The based group has dimension $3(V-1)$.

Away from the sixteen central quadruples the commuting quadruples form a smooth six-dimensional manifold. A noncentral member fixes its axis locally up to a common sign, contributing two parameters, and the four angles contribute four. This is a local parametrization with smooth inverse even if other members are central. The flat set there has codimension
$12V-3(V-1)-6=9V-3$.

To check the Hessian in these coordinates, its quadratic form is the sum of squared linearized plaquette variations times a strictly positive constant. Their simultaneous kernel consists precisely of tangent flat fields. One proof uses the same tree and path reduction in matrices over $\mathbb R[\epsilon]/(\epsilon^2)$, with complex matrix entries understood componentwise. Vanishing linearized curvature is flatness in this algebra, so after the based transformation only four infinitesimally commuting periods remain. Writing an $SU(2)$ element as a unit quaternion, commutation is vanishing cross product of the vector parts. Fix a nonzero vector part $u$. The unit vector $u/|u|$ extends through first order and the other three vector parts must be parallel to this axis through first order. Their scalar and signed vector coordinates lie on unit circles through first order, including at the poles. This proves the kernel assertion.

On a compact subset away from the central orbits, finitely many normal charts thus bound the action below by a positive constant times squared normal distance near the flat set. A row polynomial with $k$ scaled curvatures has absolute Berezin integral bounded by $C_{N,k}(1+\sqrt{S_W}/g)^k$ for fixed coefficients. Indeed each clover is bounded by a constant times the sum of the four plaquette chords and all unnormalized fermionic coefficients are finite minors of a contraction times $C$. In particular a vanishing vacuum Pfaffian costs no inverse. The Gaussian normal integrations, together with exponential smallness away from all flats, give an absolute bound $C_{N,k}g^{9V-3}$. This includes possible accidental null modes and nontrivial topological sectors. The logarithm in (1) will make this entire bound negligible.

## 2. A slice through each central orbit

Multiply the seams in each occupied direction by its central sign to obtain the identity representative. These flat signs preserve every plaquette and every adjoint hopping matrix, including the original fermionic seam. Retain the signs in observables that see the center. In this chart use links
$$
 U_{x\mu}=\exp\!\left[T_i(h_\mu^i+v_{x\mu}^i)\right],\qquad
 T_i=-i\sigma_i/2 ,
$$
with four constant color vectors $h_\mu$ and mean-zero link vectors $v$ of vanishing lattice divergence. These and the based gauge transformations form smooth coordinates near the orbit. At the identity the based gauge derivative gives all gradients with trivial kernel, and their orthogonal complement is precisely the stated divergence-free slice including constants. The inverse function theorem gives the chart. Uniform injectivity for sufficiently small slice radius follows by compactness of the based group. Otherwise a sequence of two representations shrinking to zero has a subsequential limit with the same based transformation by freeness, contrary to local injectivity there. Haar integration gives a smooth density positive at zero, with a common value after integration of the group variable. Gauge invariance allows use of this slice without any gauge-selective restriction on the integral.

The dimension for $v$ is $12V-3(V-1)-12=9(V-1)$. Let $dv$ inside a norm denote the ordinary forward oriented lattice curl. The action has zero first derivative along $v$ at each $(h,0)$ by translation invariance. At zero its quadratic term in $v$ is $\frac12\|dv\|^2$ because
$2(2-\operatorname{Tr}e^{T_i x^i})=4(1-\cos(|x|/2))$.
This curl is injective on the indicated space. At each nonzero Fourier frequency curl zero requires a gradient, and divergence zero makes that gradient zero. The mean mode was separated. By smoothness one obtains on a sufficiently small fixed chart
$$
 c_N |v|^2\le S_W(h,v)-S_W(h,0)\le C_N |v|^2,\qquad
 \lim_{h,g\to0}\frac{S_W(h,g v)-S_W(h,0)}{g^2}
   =\tfrac12\|dv\|^2
 \tag{2}
$$
for each fixed transverse $v$. Below use $v$ for this rescaled integration variable.

For constant links the normalized trace of a group commutator is $1-2|u\times u'|^2$ in unit-quaternion vector parts. Indeed the scalar product of the unit quaternions $AB,BA$ is $1-\|AB-BA\|^2/2$ and their difference is the vector $2u\times u'$. Consequently
$$
 S_W(h,0)=\frac V2\sum_{i<j}|h_i\times h_j|^2
 \left(\frac{\sin(|h_i|/2)}{|h_i|/2}\right)^2
 \left(\frac{\sin(|h_j|/2)}{|h_j|/2}\right)^2 .
 \tag{3}
$$
Here $i,j$ are directions. The sine ratios are one at zero and bounded away from zero throughout the chart.

## 3. The logarithm and its normalized distribution

Take $\max_i|h_i|\le\delta$ and a fixed small transverse ball, so the omitted compact region is controlled by §1. Split by the unique longest column $h_m$ up to ties of measure zero. Write $h_m=r n$ for $|n|=1$, and
$$
 h_i=r t_i n+(g/r)w_i,\quad w_i\perp n,\quad i\ne m,\qquad
 t_m=1,\quad w_m=0 .
$$
For $r<\sqrt g$ the entire constant-variable volume is bounded by $C g^6$, and the scaled plaquettes of the constant part are uniformly bounded there. The transverse integration contributes $g^{9(V-1)}$ with bounded Gaussian moments by (2). For $\sqrt g\le r\le\delta$, polar coordinates and three linear changes give exactly
$$
 r^2\,dr\,d\Omega(n)\,[r(g/r)^2]^3
   \prod_{i\ne m}dt_i\,d^2w_i
 =g^6\frac{dr}{r}\,d\Omega(n)\prod_{i\ne m}dt_i\,d^2w_i .
$$
The domain is $t_i^2+(g/r^2)^2 |w_i|^2\le1$. The constant commutator coordinates are
$$
 \frac{h_i\times h_j}{g}
 = n\times(t_iw_j-t_jw_i)+\frac g{r^2}\,w_i\times w_j .
 \tag{4}
$$
In (3) the pairs involving $m$ already control $\sum_{i\ne m}|w_i|^2$ with a positive constant times $V$. All other terms are nonnegative. Every scaled clover or plaquette is bounded by $C_N(|v|+|w|+|w|^2)$ from the smooth transverse derivative and the exact commutator chord. Thus all polynomial degrees have an integrable bound against
$\exp[-c_N|v|^2-c V|w|^2]$ times bounded angular and $t$ integration. The same holds for undivided source minors, without any spectral cutoff.

Use $r=\delta(\sqrt g/\delta)^s$ with $0<s<1$. The radial measure divided by $\log(1/g)$ tends to $ds/2$. For every such $s$, $r\to0$ and $g/r^2\to0$. The limiting domain is $-1<t_i<1$ off its null boundary. Put
$$
 B_{ij}=n\times(t_iw_j-t_jw_i).
$$
The limit of $S_W/g^2$ is $\|dv\|^2/2+(V/2)\sum_{i<j}|B_{ij}|^2$.
The oriented plaquette in color coordinates divided by $g$ tends to $(dv)_{x,ij}+B_{ij}$. For the constant part this follows directly from
$ABA^{-1}B^{-1}-1=(AB-BA)A^{-1}B^{-1}$:
$AB-BA$ equals the commutator of their Lie generators times the two sine ratios in (3), and the remaining factors tend to the identity. For the transverse perturbation the difference quotient tends to the differential at zero by smoothness. Conjugating leaves to the same base leaves the limit unchanged. The clover gives the arithmetic mean of its four translated linear plaquettes plus the same $B_{ij}$.

The Haar density tends to its value at zero and the collar gives $w(1)^{6V}>0$, where $w(1)$ denotes the original gauge weight factor. The undivided Berezin integral tends to the thermal free one at identity. By the symbol (12) of the input, $D(p)$ can vanish only at $p=0$, absent on the antiperiodic grid. The free oriented Pfaffian is strictly positive. Every source coefficient therefore tends to this same Pfaffian times its ordered free Wick value with covariance $-D(1)^{-1}C^{-1}$, where $D(1)$ here means identity links. The argument uses continuity of the original minors first.

Dominated convergence proves (1). Its coefficient is the integrated slice density at zero times $w(1)^{6V}$ times the free Pfaffian times the Gaussian integral in $v$, times
$$
  \frac{16}{2}\sum_{m=1}^4
   \int_{S^2}\!d\Omega(n)\int_{(-1,1)^3}\! d^3t
   \int_{(n^\perp)^3}\!d^6w\
     \exp\!\left[-\frac V2\sum_{i<j}|B_{ij}|^2\right] .
 \tag{5}
$$
Every factor is finite and strictly positive. The exponent of $g$ is $9(V-1)+6=9V-3$. In a ratio use the indicated normalized distribution, averaging equally over the sixteen central seam choices before evaluating any center-sensitive gauge coefficient. The $v$ Gaussian and the fermionic Wick functional are independent of this mixture. The width of $v$ in (2) can depend on $N$. No uniform claim in the first limit has entered.

## 4. Removal of the torus

Given $m,n,t$, the map from $w$ to $B$ in (5) is injective by the pairs containing $m$. Its conditional Gaussian pushforward is the standard Gaussian on its six-dimensional range scaled by $V^{-1/2}$, in the inherited Euclidean norm. In particular
$$
 \mathbb E\sum_{i<j}|B_{ij}|^2=6/V,\qquad
 \mathbb E\left(\sum_{i<j}|B_{ij}|^2\right)^k
 = V^{-k}\prod_{j=0}^{k-1}(6+2j).
$$
The ordinary Gaussian radial recurrence used here follows by integrating the derivative of $r^{6+2j}e^{-r^2/2}$ on the positive half-line. Hence this extra constant field disappears in every fixed moment. The other curvature is Gaussian with covariance the projection onto periodic curls, since the transverse curl maps injectively onto that range and its image density is proportional to $\exp(-\|dv\|^2/2)$. Its Fourier matrix is zero at zero, and elsewhere is the curl matrix times its adjoint divided by $\sum_\mu|e^{ip_\mu}-1|^2$. This follows from the edge Gram matrix $|d|^2 1-dd^*$ for $d_\mu=e^{ip_\mu}-1$. It is bounded and continuous off zero. Its clover averages converge by Riemann sums. The fermionic free covariance has norm bounded by $C/|p|$ at small momentum by (12). The temporal half-shift excludes zero. Shells of radii $j/N$ and thickness $1/N$ have at most $C(j+1)^3$ points by surrounding each point with its disjoint momentum cell. The sum divided by $N^4$ from $|p|<\epsilon$ is bounded by $C(\epsilon^3+N^{-3})$, treating the innermost cell separately. All its fixed-separation Fourier entries therefore converge too. Wick expansion has finitely many terms at any fixed degree. The resulting infinite-lattice law is the free input to the further observation-scale limit with no source filters.

