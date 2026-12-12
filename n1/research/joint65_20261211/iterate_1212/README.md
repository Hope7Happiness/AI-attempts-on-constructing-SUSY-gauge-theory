# Wilson at arbitrary depth on the full compact fiber

Human operator Li Botao (李博滔). Author ChatGPT GPT-6, internal agent
`/root/second`. Issues [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
and [#134](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/134),
task november-majorana-source-pressure-20261201, C15/C17 with C14/C18
interfaces. Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c. First
missing estimate in [the preceding result](../second_inherited_lift.md),
§6, is the actual averaged-kernel inherited inverse on all compact
backgrounds. This proof uses no draft PR inputs.

**Results.** At every fixed retained gauge field, for either the hard
ordered product or the auxiliary normalized averaged kernel, we bound
the inverse of the actual quadratic of the unintegrated logarithm at
every depth. The full lifted scalar and physical vacuum on that fiber
obey a quantitative comparison. The bound on the normalized log ratio
per retained site tends to zero if the block side grows faster than
the inverse bare coupling squared at fixed kernel parameter. Every
retained Grassmann degree admits an explicit bound after exact separation
of the known Gaussian contact. Ordinary sources and mixed terms are
included at each prescribed degree on compatible periods. These results
hold at nonnegative Wilson bare mass. The first integrated quadratic
and its next inverse also admit a small, explicit **negative** mass
interval. The preceding paper’s averaged-kernel counterexample on separate histories in
§6 coexists with a genuine gap after conditional integration.

## 1. The two exact disintegrations

The November comparison is
[Run.visible_ratio, lines 35–51, and Run.active_step, lines 53–71](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Reservoir/Pixels.lean#L35-L71).
The first uses the actual even run with positive joint normalization.
The second uses actual transfer, continuity, a fixed scheme, positive
field scaling and the exact normalization change. Here the normalized
kernels preserve the joint integral directly. The separate comparison
between the unintegrated body and the joint integral must be proved
anew. We import no donor massless bound.

Use the [complete Wilson block, §§1–5](../wilson/inputs/04_exact_blocking.md),
the [averaged kernel, §§1–2](../wilson/inputs/03_averaged_compact_block.md),
the [local density and cell proof, §§1–3](../wilson/inputs/01_conditional_density_and_full_sources.md)
and the [unintegrated mixture theorem](../../november_majorana_transfer_20261201/wilson_gaussian_mixture_step_dec09.md)
at the input main. Keep all twelve coordinates per site, the negative
Wilson exponent, the oriented measure divided by $\operatorname{Pf}(C)$,
the actual charge and all original fine gauge links. Spatial periods are
periodic, gauge time periodic, fermion time antiperiodic. Use $b=3^j$,
$j\ge1$, with each period a multiple of $b$, each final period at least
two and final time even. Let $V_b$ count retained sites and
$c_b=(1-b^{-1})/2$. The coisometry $Q_b$ is the product of the actual
successive averages. Its entry at a fine site is $b^{-2}$ times an
orthogonal color transport acting trivially on spin. The list of links
used in this product can differ between the two disintegrations.

Fix the retained links $B$. For the hard map solve the last fine link
on each ordered edge, with unit Haar Jacobian. For the averaged map
integrate all earlier links with every normalized kernel, including
each of its denominators. Denote the first averaged exponent parameter
by $a_K=4\kappa/g^2$ and put $a_K=0$ for the hard map. Later widths
may differ. Write $\beta=4/g^2$ for the coefficient of each fundamental
half-trace. The constants used below are
\[
 H=1+24\beta+a_K,\qquad
 N_L=(L/3)^4,\qquad p=16 N_L,\qquad
 T_L=(64\cdot 2^{100}L^3)^2 H,\qquad M=\frac{16}{15}T_3 .
\]
Here $L=3^q$, $q\ge1$, divides every fine period whenever a side-$L$
estimate is used. In particular $L=3$ always works.

For $m\ge0$ use both of the following original positive scalar measures
on this fiber. The physical one includes the oriented Pfaffian of
$C D_W(m)$ divided by $\operatorname{Pf}(C)$. The lifted one, the
retained density at zero retained spinors and zero sources, includes
\[
 c_b^{6V_b}\frac{\operatorname{Pf}(C L_b)}{\operatorname{Pf}(C)},
 \qquad L_b=D_W(m)+\frac{1}{b c_b}Q_b^\dagger Q_b.
 \tag{1}
\]
In each, retain the actual gauge factors. Write their integrals as
$Z_{\rm phys}(B),Z_{\rm lift}(B)$ respectively. Formula (1) follows by
composing the normalized Gaussians, whose contact satisfies
$c_{3b}=(1+c_b)/3$, and expanding the square at $\chi=0$.
For $m>0$ accretivity and continuity from large positive mass give
strict positivity of the real oriented Pfaffians. At zero use
continuity. The cell estimate below gives strict positivity almost
everywhere under the reference Haar disintegration for every fixed
$B$, independently of any Pfaffian weighting. It therefore also
justifies all normalized conditional integrals. The proof uses (1)
at $b=3$ also for $-1/2592\le m<0$, solely for the lifted measure,
whose strict gap and sign follow from [the first lift](../second_inherited_lift.md),
§§1–2 at side three.

## 2. Free chords and the normalized kernel denominator

In each elementary side-three cell select the positive fine edges in
direction $\mu=0,1$ with longitudinal offset zero and at least one
nonzero coordinate of index greater than $\mu$. There are $26$ and
$24$ such edges respectively. They are outside the increasing-coordinate
forest, and outside every straight hard coarse edge.
Condition on one of the 50 edges, leaving 49 varied chords. The choice
will be made in a finite union bound. Fix all other variables including
the intermediate links in the averaged prescription. Every $Q_b$ stays
fixed. In the hard prescription no varied chord changes any solved link.

In the averaged prescription, a varied chord occurs only on straight
path segments. For its fixed transverse offset the affected paths
start at longitudinal offset zero in this cell, and offsets one and
two in the **preceding** cell. All three matter, also across a periodic
seam. Thus at most four coarse links see any change. For each, write
$A$ for its unprojected arithmetic mean of the 81 quaternion path
transports. Its log kernel at prescribed coarse link $B'$ is exactly
\[
 a_K B'\cdot A-\log\int_{S^3}\exp(a_K V\cdot A)\,dV .
\]
Its change is bounded by $2a_K|\Delta A|$, by bounding the integrand
ratio above and below. Each path contains at most one varied chord.
Repeated occurrences across *different* paths are included by using
the full arithmetic mean.

Use the tree frames in the next section, which send each chord by
fixed left and right quaternion multiplications. These are orthogonal
maps. For each varied chord specify an arbitrary real two-plane in
quaternion space, independent of all 49 varied chords. The conditional
probability that **all** 49 projections onto their chosen planes have
length at most $t$ satisfies
\[
 \Pr(\text{all projections}\le t\mid\text{exterior})
 \le \min\{1,(2^{96}\sqrt H\,t)^{32}\}.
 \tag{2}
\]
This includes any of the positive laws in §1. In particular it holds
for plain reference Haar with the Pfaffian replaced by one and both
gauge exponents zero. Here and below conditional statements are on
exteriors with positive conditional normalizer.

**Proof.** Let $r=2^{-14}/\sqrt H$. It suffices to work at $0<t\le r$.
Take a maximal $r$-separated net on the product of 49 unit quaternion
spheres for the ambient Euclidean distance in $\mathbb R^{196}$.
The balls of radius $r$ cover, and at most $13^{196}$ centers lie
within distance $6r$ of any point by comparing the disjoint ambient
balls of radius $r/2$ with a ball of radius $13r/2$. In the chart at
one center use stereographic variables $z_i$ in the three-dimensional
tangent space at the corresponding quaternion $u_i$,
\[
 U_i(z_i)=\frac{(1-|z_i|^2)u_i+2z_i}{1+|z_i|^2},\qquad
 dU_i=\frac4{\pi^2}(1+|z_i|^2)^{-3}d^3z_i .
\]
The product ball of radius $r$ is inside $|z|\le r$ since
$|U_i-u_i|=2|z_i|/\sqrt{1+|z_i|^2}$. The enlarged chart $|z|\le3r$
is inside ambient distance $6r$.

In each chosen plane choose one unit vector perpendicular to $u_i$.
On the event, the corresponding $z_i$ component is bounded in absolute
value by $(1+|z_i|^2)t/2\le t$ in the inner chart. Their 49 coordinate
directions span an orthonormal space. Requiring all four quaternion
mean differentials at the center to vanish costs at most 16 real
linear conditions. Choose any 32-dimensional subspace of the remaining
space (in the hard prescription there are no conditions). In orthonormal
coordinates on this subspace the event in the inner chart is contained
in a box of side $14t$, because its projection has length at most
$\sqrt{49}\,t$. Fix all perpendicular coordinates. The subspace remains
fixed throughout this chart.

The oriented Pfaffian ratio is a nonnegative polynomial of quaternion
degree at most 24 per varied chord on the product of spheres. Only
the 24 endpoint spin-color rows of the Wilson operator encounter any
one of these links, so at most twelve degree-two entries of any
Pfaffian term contain it. The $Q_b$ term is fixed. Multiply by
$\prod_i(1+|z_i|^2)^{24}$ to obtain a nonnegative real polynomial $P$
of total degree at most $49\cdot48=2352$, including after the orthogonal
change of variables. Consequently the local density up to a constant is
\[
 P(z)\exp\{F(z)+\textstyle\sum\log K\}
                   \prod_i(1+|z_i|^2)^{-27},
\]
where $F$ is the sum of the Wilson half-traces multiplied by $\beta$.
The product lies between $e^{-1}$ and one for $|z|\le3r$ since
$27\sum_i |z_i|^2\le243r^2<1$.

For clarity, along a unit direction with component $h_i$ write
$D_i=1+|z_i|^2$, so
$U_i+u_i=2(u_i+z_i)/D_i$. The first derivative has length
$2|h_i|/D_i$ by squaring the derivative of this identity. The second
derivative is
\[
 -4h_i\frac{D_i'}{D_i^2}
 -2(u_i+z_i)\frac{D_i''}{D_i^2}
 +4(u_i+z_i)\frac{(D_i')^2}{D_i^3},
\quad
 D_i'=2z_i\cdot h_i,\quad D_i''=2|h_i|^2 .
\]
Its length is at most $24|h_i|^2$ for $|z_i|\le3r$. At most
$49\cdot6=294$ plaquettes depend on these variables. Differentiating
four factors twice costs at most $4\cdot24+12\cdot4=144$ in each.
Hence the Hessian of $F$ has norm at most $2^{17}\beta$. Each mean
has directional second derivative bounded by 24. For $|z_0|\le r$ and
a subspace displacement $h$ of length at most $r$, the first-order
terms of $A(z_0+h)$ and $A(z_0)$ at zero agree, giving
\[
 |A(z_0+h)-A(z_0)|\le12(4r^2+r^2)=60r^2 .
\]
At $z_0$ choose each of the 32 coordinate signs so that the directional
derivative of $F$ is nonnegative. On the box from $z_0$ along these
directions with side $d=r/8$, the displacement has norm at most $r$,
so the exponent drops by at most
$2^{16}\beta r^2+4\cdot2a_K\cdot60r^2<1$.
In particular there is no squared inverse-width cost from differentiating
the normalizer twice.

The one-dimensional Legendre reproducing kernel on $[0,d]$ at zero
has supremum at most $\sum_{\ell=0}^{2352}(2\ell+1)/d=2353^2/d$,
by the same integral formula as in the local density proof, §1.
Tensoring this on the signed box and using nonnegativity gives
$P(z_0)\le(2353^2/d)^{32}\int_{\rm box}P$. The density at each inner
event point is therefore at most $e^2(2353^2/d)^{32}$ times its
subspace integral on the enlarged chart with those same perpendicular
coordinates. Integrating first over the event box and then the other
coordinates and using the overlap bound gives
\[
 13^{196} e^2(14t\cdot2353^2\cdot8/r)^{32}
 \le (2^{96}\sqrt H\,t)^{32}.
\]
This proves (2), including by a decreasing limit at $t=0$.

## 3. A conditional inverse moment for the full Wilson energy

Let $\lambda_L$ denote, as in the cited local density proof, the lowest
eigenvalue on real color vectors of the internal free-boundary form
$\tfrac12\sum_{xy}|\phi_x-\operatorname{Ad}U_{xy}\phi_y|^2$
on a side-$L$ cell. Fix the exterior to the selected chords of this
cell, including its tree. Then
\[
 \Pr(\lambda_L\le\epsilon\mid\text{exterior})
 \le\min(1,(T_L\epsilon)^p),\qquad
 {\mathbb E}(\lambda_L^{-k}\mid\text{exterior})
 \le \frac{p}{p-k} T_L^k\quad (0<k<p).
 \tag{3}
\]
Join the elementary side-three trees by the last links of straight
three-edge paths between their roots on an increasing-coordinate
coarse tree. The first two links of each such path already belong
to the elementary tree. No selected chord enters. The resulting
root-to-vertex lengths are at most $12(L/3-1)+8=4(L-1)$. The tree
frame requires no actual change to any gauge law. All the internal
edges avoid the thermal seam.

A real unit eigenvector at $\lambda_L\le\epsilon$ has maximum site
length at least $L^{-2}$. Along the tree its difference from the root
in that frame is at most $\sqrt{8(L-1)\epsilon}$ by Cauchy–Schwarz.
For $\epsilon\le1/(1024L^6)$ the root therefore has length at least
$1/(2L^2)$. Its unit direction $n$ obeys on every selected chord $U$
in the tree frame
\[
 |(1-\operatorname{Ad}U)n|
 \le 2L^2(2\sqrt{8(L-1)}+\sqrt2)\sqrt\epsilon
 \le16 L^3\sqrt\epsilon .
\]
For $U=(u_0,\mathbf u)$ in unit quaternion coordinates the left side
equals $2|\mathbf u\times n|$. Select, in a union bound over
$50N_L$ possibilities, a chord of largest $|\mathbf u|$ among the
selected ones. Fix its quaternion and choose its axis $n_*$ (any
fixed axis if every vector part vanishes). Every other chord satisfies
\[
 |\mathbf u\times n_*|
 \le|\mathbf u\times n|+|\mathbf u|\,|n\times n_*|
 \le16L^3\sqrt\epsilon .
\]
The first inequality splits $\mathbf u$ parallel and perpendicular to
$n$. The second uses maximality for the second term. Hence in each
elementary cell we may use 49 chords, excluding the specified maximal
chord or a predetermined chord in other cells, with the plane orthogonal
to $n_*$ inside the imaginary quaternions. The axis is fixed when
applying (2). The maximality event can be dropped after this implication.
Conditioning successively on all but one group of 49 chords bounds the
joint event by the product of (2), since every other group's event
depends only on its own chords and the fixed data. The product bound
does not assume that the gauge law factorizes. Finally
\[
 50N_L(2^{96}\sqrt H\cdot16L^3\sqrt\epsilon)^{32N_L}
 \le (T_L\epsilon)^{16N_L}.
\]
For larger $\epsilon$ use one. Integrating the inverse tail up to and
beyond $T_L$ gives $T_L^k+kT_L^k/(p-k)$, as claimed. This first applies
to the reference Haar law, so each free cell has positive energy almost
surely. The same conclusion and the displayed constants hold under
both normalized scalar laws. Joint bounds on products on disjoint
cells follow by successive conditioning with (3).

## 4. Actual inherited quadratic and signed first step

For a retained cell $X$ define
\[
 h_X=\frac{81}{b^4}\sum_{Y\subset X}\lambda_3(Y)^{-1}
\]
where $Y$ runs over its elementary side-three cells. The lifted conditional
expectation of $h_X$ is at most $M$ by (3). At each history write
\[
 D'_b=c_b^{-1}1-\frac{1}{b c_b^2}Q_b L_b^{-1} Q_b^\dagger,
 \qquad D_b(B)={\mathbb E}_{\rm lift}[D'_b\mid B].
 \tag{4}
\]
The second equality defines the **actual** quadratic in Dirac form of
the logarithm of the retained density. After factoring its scalar, the
first nonconstant degree is two and the first power of this difference
is the only contribution to degree two of the logarithm. All higher
degrees are retained throughout.

Put $W=\tfrac12\sum_\mu(T_\mu-1)^\dagger(T_\mu-1)$, including every
seam term. For a retained column $v$ take the full Gaussian mean
$f=(\sqrt b\,c_b)^{-1}L_b^{-1}Q_b^\dagger v$. With $w=\langle f,Wf\rangle$
and $r_b=v-b^{-1/2}Q_b f$ one has
\[
\begin{aligned}
 w+m\|f\|^2+c_b^{-1}\|r_b\|^2
 &=\operatorname{Re}\langle f,L_bf\rangle
 -\frac{2}{\sqrt b\,c_b}\operatorname{Re}\langle v,Q_b f\rangle
 + c_b^{-1}\|v\|^2\\
 &=c_b^{-1}\|v\|^2
 -\frac1{b c_b^2}\operatorname{Re}\langle v,Q_b L_b^{-1}Q_b^\dagger v\rangle
 =\operatorname{Re}\langle v,D'_b v\rangle .
\end{aligned}
\]
The free-boundary internal forms give
$w\ge\sum_Y\lambda_3(Y)\|f|_Y\|^2$ on all four complex spinors.
The row of $Q_b$ at $X$, restricted to $Y$, has squared norm $81/b^4$,
because multiplying it by its adjoint gives that multiple of the
identity. Thus
\[
 \|(Q_b f)_X\|
 \le\sqrt{h_X}\left(\sum_{Y\subset X}\lambda_3(Y)\|f|_Y\|^2\right)^{1/2},
\quad
 \|v_X\|^2\le(c_b+h_X/b)
 \left(c_b^{-1}\|(r_b)_X\|^2+\sum_{Y\subset X}\lambda_3(Y)\|f|_Y\|^2\right).
\]
Divide site by site and sum. For $m\ge0$, Jensen's inequality gives
\[
 \boxed{\operatorname{Re}D_b(B)\ge(c_b+M/b)^{-1}1,\qquad
 \big\|(D_b(B)+Q_{\rm next}^\dagger Q_{\rm next})^{-1}\big\|
 \le c_b+M/b.}
 \tag{5}
\]
This uses only the next nonnegative kernel precision. In particular
it applies to the averaged gauge map on all $B$, even when $Q_{\rm next}$
uses links unrelated to the fine hard products.

There is also an upper estimate on the full complex deviation.
For $R=L_b$ or $D_W(m)$, the form
$\operatorname{Re}R\ge W>0$ almost surely implies
$\|W^{1/2}R^{-1}W^{1/2}\|\le1$ by inverting $W^{-1/2}RW^{-1/2}$.
Therefore
\[
 \left|\langle u,Q_bR^{-1}Q_b^\dagger v\rangle\right|
 \le\left(\sum_X h_X\|u_X\|^2\right)^{1/2}
     \left(\sum_X h_X\|v_X\|^2\right)^{1/2}.
\]
Here inversion of the internal form bound was used on each side.
Two applications of Cauchy–Schwarz, first in the scalar law and then
for the sum of squared entries in each vector, give
\[
 \|D_b(B)-c_b^{-1}1\|\le \frac{M}{b c_b^2}.
 \tag{6}
\]
These inverses and estimates concern the unintegrated quadratic. The
integrated two-source matrix uses the distinct physical conditional law.

**Negative mass.** At $b=3$ put $m=-q$ with $0\le q\le1/2592$.
The side-three tree inequality and $Q_3 f=\sqrt3(v-r_3)$ give
\[
 \|f\|^2\le1296w+6\|v\|^2+6\|r_3\|^2 ,
\quad
 w-q\|f\|^2+3\|r_3\|^2
 \ge\tfrac12(w+3\|r_3\|^2)-6q\|v\|^2 .
\]
Equation (3) holds for the positive first lifted scalar at this same
mass. The sitewise proof of (5) yields
\[
 0\le q\le\min\left(\frac1{2592},\frac1{24(c_3+M/3)}\right)
 \ \Longrightarrow\
 \operatorname{Re}D_3(B)\ge\frac1{4(c_3+M/3)}1 .
 \tag{7}
\]
The next lifted inverse has norm at most $4(c_3+M/3)$. For fixed
$\kappa$ the second endpoint in (7) is exactly
$g^2/[8g^2+8(16/15)(64\cdot2^{100}3^3)^2(g^2+96+4\kappa)]$
on the averaged map. This very small interval reaches a fixed
multiple of $g^2$ for $0<g\le1$ by replacing $g^2$ in the denominator
by one. It has no established overlap with the needed negative Ward
root. On the hard map the earlier §3.1 result gives a stronger second
lift with $Q_{\rm next}^\dagger Q_{\rm next}$ included. Here the
strict estimate already holds **before** adding that term.

## 5. Original physical and lifted scalar ratio

Return to $m\ge0$. On invertible histories the determinant lemma and
the oriented signs give the exact likelihood factor
\[
 \frac{\operatorname{Pf}(CD_W(m))}{\operatorname{Pf}(CL_b)}
 =
 \det\left(1+\frac1{b c_b} Q_b D_W(m)^{-1}Q_b^\dagger\right)^{-1/2}
 =:R_b.
\]
The square root is the positive one by the Pfaffian equality. Any
zero strata can be handled by the original undivided coefficients.
Write $T=Q_bD_W(m)^{-1}Q_b^\dagger/(b c_b)$. Its real part is
nonnegative, giving $\|(1+tT)^{-1}\|\le1$ on $0\le t\le1$. All
eigenvalues of $1+T$ have modulus at least one. With $\|\cdot\|_1$
the trace norm, the Hilbert–Schmidt product bound and §4 give
\[
 \|T\|_1
 \le (b c_b)^{-1}\operatorname{tr}(Q_b W^{-1}Q_b^\dagger)
 \le \frac{12}{b c_b}\sum_X h_X,
\quad
 0\le-\log R_b=
 \frac12\int_0^1\operatorname{Re}\operatorname{tr}((1+tT)^{-1}T)\,dt
 \le\frac{6}{b c_b}\sum_X h_X .
\]
Taking the lifted expectation, then applying Jensen to the exponential,
yields the genuine physical-vacuum comparison
\[
 \boxed{
 e^{-6V_bM/(b c_b)}
 \le\frac{Z_{\rm phys}(B)}{c_b^{-6V_b} Z_{\rm lift}(B)}
 ={\mathbb E}_{\rm lift}[R_b\mid B]\le1.}
 \tag{8}
\]
The same inequalities hold after integrating $B$. In the joint law
including the intermediate histories, the physical density relative to
the normalized lifted probability is $R_b/{\mathbb E}_{\rm lift}R_b$.
For probabilities with such a ratio, total variation is
$1-\mathbb E_{\rm lift}\min(1,R_b/\mathbb E_{\rm lift}R_b)$.
Since $0\le R_b\le1$ this is at most
$1-\mathbb E_{\rm lift}R_b\le1-e^{-6V_bM/(b c_b)}$. This also holds
conditional on $B$. For $g_N^2=K/\log N$ with $K>0$, fixed $\kappa$,
fixed retained periods and $b$ a fixed positive multiple of $N$ on
compatible lattices, the total variation tends to zero. The per-site
log bound in (8) is independent of retained volume. The total variation
bound still includes $V_b$ and does not control an unrestricted volume
limit for fixed $b$.
## 6. Full retained polynomial, ordinary sources and contacts

With original odd sources $\eta$ on the left, let $F$ include every
requested fine source row, including its original dimensional factors.
At fixed $B$ divide only by the zero-source lifted scalar. The exact
retained polynomial equals
\[
 e^{-\chi^T C\chi/(2c_b)}
 {\mathbb E}_{\rm lift}\left[
 \exp\left(-\frac12
  \binom{\chi}{\eta}^{\!T} R L_b^{-1} C^{-1} R^T
  \binom{\chi}{\eta}\right)\,\middle|\,B\right],
 \qquad
 R=\binom{C Q_b/(\sqrt b\,c_b)}{F}.
 \tag{9}
\]
Indeed the expansion of the normalized kernel square gives the
cross row $\chi^T C Q_b/(\sqrt b\,c_b)$. Its two contractions against
$F$ give $+\eta^T F L_b^{-1}Q_b^\dagger\chi/(\sqrt b\,c_b)$ by the
charge intertwining identity. The pure $\eta$ term is
$-\eta^T F L_b^{-1}C^{-1}F^T\eta/2$, and the pure $\chi$ terms combine
to (4). Extra prescribed polynomial contacts multiply this identity
before taking the expectation, with their actual signs. The physical
Wilson measure after reintegrating $\chi$ uses $D_W(m)$ instead of
$L_b$ in the ordinary $\eta$ term and its own normalized law.
All these identities with inverses refer to the full-measure invertible
set. Their undivided Pfaffian polynomials define the exact answer
also on singular fields. Arbitrary polynomial spectators can be
recovered by adding one odd tag per field and reading ordered
coefficients. Their own row and linear-combination costs must be paid.

For the retained part alone, fix any $12V_b$ by $2k$ isometry $E$,
and pull the factor inside the expectation back by $\chi=E\xi$ at
$\eta=0$. The absolute top coefficient, after averaging, is bounded by
\[
 \boxed{\left(\frac{4^{1/12}T_3}{b c_b^2}\right)^k}
 \qquad(0\le k\le6 V_b).
 \tag{10}
\]
To see this, set $A=E^T C Q_b W^{-1/2}$. The matrix $W$ is real
symmetric and commutes with the unitary charge, so the contraction is
$A(W^{1/2}L_b^{-1}W^{1/2}C^{-1})A^T/(b c_b^2)$. The middle factor
has norm at most one. Taking the top exterior power gives a determinant
bounded by $\det(AA^\dagger)/(b c_b^2)^{2k}$, since the top
singular-value product of $A$ is $\sqrt{\det(AA^\dagger)}$ and the
same holds for its transpose. Thus the Pfaffian is
bounded by
\[
 (b c_b^2)^{-k}\sqrt{\det(AA^\dagger)}
 \le (b c_b^2)^{-k}
       \sqrt{\det(E^T\operatorname{diag}_X(h_X1_{12})\overline E)} .
\]
Here the internal form inverse bound gives the matrix inequality,
and eigenvalue monotonicity gives the determinant inequality.
Apply Jensen to the square root. Cauchy–Binet expands the determinant
on the right into a convex combination of $\prod_X h_X^{n_X}$ with
$\sum_X n_X=2k$ and $n_X\le12$. Its weights are squared absolute
minors of $E$ and sum to one. Conditional on the exterior of $X$,
Jensen for the average defining $h_X$ and (3) with $p=16$ give
$\mathbb E h_X^{12}\le4T_3^{12}$, hence
$\mathbb E h_X^{n_X}\le(4^{1/12}T_3)^{n_X}$. Condition successively
on the disjoint retained cells to prove (10). The isometry evaluates
coefficients of the complete polynomial, with no change to the
physical integration.

For a mixed list of $2k$ rows of $R$ assume deterministic envelopes
$d_{i,Y}$ bound the squared norm of row $i$ restricted to each side-$L$
cell $Y$. Write $d_i=\sum_Y d_{i,Y}$ and take $p=16(L/3)^4>k$.
The same determinant argument followed by Hadamard bounds the
absolute coefficient before averaging by
$\prod_{i=1}^{2k}(\sum_Y d_{i,Y}/\lambda_L(Y))^{1/2}$. Hölder with
all exponents $2k$, and the scalar inequality
$(\sum_Y d_{i,Y}/\lambda_L(Y))^k
\le d_i^{k-1}\sum_Y d_{i,Y}/\lambda_L(Y)^k$ for $k\ge1$, yield
\[
 \boxed{\frac{p}{p-k} T_L^k\prod_{i=1}^{2k}\sqrt{d_i}.}
 \tag{11}
\]
The same bound holds for the physical normalized ordinary source
coefficient using the physical conditional law and only rows of $F$.
A bounded gauge spectator costs its supremum. A retained coordinate
has $d_i=1/(b c_b^2)$, since all transports are unitary and every
fine site in its support has squared row weight $b^{-5}c_b^{-2}$.
The actual ordinary hierarchical row at physical side $R_{\rm phys}$
has $d_i=1/(b R_{\rm phys}^3)$ as in §4 of the cited local density
proof. Products of such rows consequently decay at every fixed
positive degree on the logarithmic trajectory with fixed physical
sides and compatible periods. This is a decoupling result at nonnegative
bare mass. The Gaussian in front of (9) remains in the uncorrected
density.

## 7. Scope and verification

The bounds resolve the gap for the integrated quadratic at the
specified masses and give the pressure and coefficient comparisons
on both actual Wilson maps. Equations (5)–(11) do not imply
spatially summable rooted connected interactions, locality of every
gauge derivative, uniformity of the critical signed-vacuum source
ratios or a nonzero physical fermion witness. In particular (7)
controls only the first inherited quadratic and next inverse for
negative mass. No nonnegative-mass decoupling conclusion is continued
through a sign change. These limitations preserve obstructions G31–G33
and the C14–C18 partial grades under map 1.7.0.

Run [the checker](check_conditional_gap.py) from the repository root with

```sh
python3 -I -B n1/research/joint65_20261211/iterate_1212/check_conditional_gap.py
```

It checks exact periodic path incidence, quaternion projection identities,
the cell tree and cardinalities, the scalar budget, and nonnormal
Schur, source, pressure-factor and exterior identities. These are
finite algebra and geometry checks. The inequalities under the
full conditional gauge laws use the proofs above.
