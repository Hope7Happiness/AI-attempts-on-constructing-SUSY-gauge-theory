# A local negative reflected form from a spatial-link Hessian

Same author, operator, issue, input and conventions as [the estimate](README.md).
This addresses a quantifier in B02. The earlier [null direction](../../../overlap_adjoint_20261205/reflected_null_direction.md)
uses the entire $6^4$ lattice at arbitrary coupling. Here the test can be
supported on one finite patch as the volume grows. The gauge coefficient
depends on $\beta$ and uses **internal temporal plaquettes of the half**
as permitted by the [overlap word class (2)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md).
The patch approaches the reflection plane in physical units. This
calculation does not contradict a vanishing defect for a specified
renormalized physical hierarchy.

## Statement

There are even gauge-invariant positive-half words $F_\beta,G$ and $t,\delta>0$
such that for $P=F_\beta-tG$,
$$
 \langle\Theta P\,P\rangle_m\le-\delta.
 \tag{1}
$$
The following are separate domains of the statement.

1. Let $N\ge 8(\lceil(\log\beta)^3\rceil+L+2)$, with $L$ a fixed patch
   radius, and $1/\log\beta\le m\le1/2$. The inequality holds for all
   sufficiently large $\beta$ with one fixed support and degree. Thus it
   applies even on a positive mass path tending to zero. For any fixed
   upper endpoint strictly below one the construction works with changed
   constants.
2. At $m=0$ use the same fixed patch for each sufficiently large even $N$
   and then all $\beta\ge\beta_0(N)$. This includes the iterated limit
   $\beta\to\infty$ first, followed by $N\to\infty$.
3. At $m=0$ one can instead take all sufficiently large $N,\beta$
   independently if the fermionic top insertion fills the torus halves.
   In this case the degrees are $6V,6V-2$. Only the gauge coefficient
   and the two-hole probe still have fixed support.

In all cases $\|F_\beta(U)\|_{\mathrm{coeff},2}\le C(1+\beta)^2$
and $\|G(U)\|_{\mathrm{coeff},2}\le C$, with constants independent
of the box. The coefficients are smooth. There is no boundedness
claim uniform in $\beta$ for the first word. Dividing $P$ by its
displayed size bound gives a negative test of order at least
$c(1+\beta)^{-4}$ in that unit ball. This last lower bound on the
defect tends to zero. None of these claims excludes an interacting
positive continuum limit.

## 1. Positive-half integrations by parts

On slice $2$ choose the spatial cube $[-M,M]^3$ and a tree from its
origin to each site. Use the adjoint transport $R_x$ from the origin
to the frame at $x$. With $T_c=-i\sigma_c/2$ let $X_{x,j,c}$ be
differentiation of the outgoing spatial link by left multiplication
by $e^{sT_c}$. For $j=1,2$ form the second-order operator
$$
 L_j=\sum_{a=1}^3\sum_{x,y\in[-M,M]^3}\sum_{c,d=1}^3
 R_x^{ca}R_y^{da}\, X_{x,j,c}X_{y,j,d},\qquad L=L_2-L_1 .
$$
In this formula the derivatives act only on the tested function.
The two endpoint adjoints rotate the left generators covariantly.
Summing the common root color removes the remaining global rotation.
In particular $L$ commutes with gauge transformations.

Take $W_{\rm near}$ to be the product of precisely the plaquette factors
touched by those differentiations. Their time coordinates lie between
$1$ and $3$. Choose a smooth gauge-invariant cutoff $0\le\eta\le1$
equal to one near the identity plaquettes and supported with every
one of these plaquettes strictly inside the open positive collar,
for instance a product of smooth chord-squared cutoffs.
Use the real coefficient
$$
 f_\beta=W_{\rm near}^{-1}L^*(\eta W_{\rm near})
$$
on this open set, extended by zero elsewhere, with the transpose for
product Haar. Explicitly, a summand $b X X'$ transposes to
$X' X(b\,\cdot)$ by invariance, including differentiation of the tree
coefficients. Thus $f_\beta$ is smooth and gauge invariant.
On the cutoff support the logarithmic derivatives of $w$ through
order two are bounded. Differentiation of the exponential costs at
most $C(1+\beta)$ per derivative. This proves the stated quadratic cost.

For any of the smooth kinetic minors $B$ below,
$$
 \int W f_\beta B=\int W\eta L B .
 \tag{2}
$$
All other plaquette factors are untouched. At the boundary of the full
support the gapped operator still has a smooth neighborhood by compactness
at fixed $N$. One may smoothly extend the minors off a smaller such
neighborhood before integrating. The same calculation holds for
$f_\beta^-=\Theta f_\beta$ with $\eta^-,L^-$ reflected. The two near
sets and their trees are disjoint, so the double insertion is exactly
$\eta^-\eta L^- L$ on the minor. In particular there are no large
$\beta$ factors left after (2).

## 2. Top products and the two holes

On slice zero take the real packet
$\phi(\mathbf x)=(-1)^{x_1}(2b+1)^{-3/2}$ on $[-b,b]^3$, zero
elsewhere. Let $J$ embed a spin and color vector as this packet
times its adjoint tree transports from the origin on that slice.
It is a real isometry intertwining the spin matrices. For a skew
matrix $A$ on a region containing this slice patch use the functional
$$
 h(A)=\tfrac1{12}\operatorname{Tr}(C^{-1}J^T A J).
$$
The common root color action drops out of the trace. In particular
$h(CD_m)=\operatorname{Tr}(J^T D_m J)/12$.

Choose a reflection-symmetric region $K=K_-\cup K_+$ containing the
probe, pulse, paths and their reflections, with a buffer $R$ of complete
sites in all directions. The halves lie at $t\le0$ and $t\ge1$ in the
chosen representatives. Take a cube enlarged symmetrically about
$t=1/2$ and write $E$ for its complement. Let $F_\beta$ be the top
product of the coordinates of $K_+$ multiplied by $f_\beta$.
In each site the top product is invariant by color determinant one.
Reflection of the top has positive orientation because the spin map
has determinant one, reversal of twelve slots has sign $(-1)^{66}=1$,
and interchange of complete sites has positive sign.

Construct $\Theta G$ from the negative top by deleting two coordinates
in every possible pair $i<j$ on the probe. Give that ordered complement
the sign for appending $i,j$ to obtain the ordered top, times the
coefficient of $A_{ij}$ in $h(A)$ on skew matrices. This specifies
$G$ by $\Theta^2=1$ and is gauge invariant by the top pairing with
the covariant two-slot functional. The signs are fixed by
$\frac12\sum A_{ij}\lambda_i\lambda_j=\sum_{i<j} A_{ij}\lambda_i\lambda_j$.
Intervening full site blocks contribute no additional sign.
All coefficients have an absolute sum bounded in terms of $b$ alone.
In particular $J$ is unaffected by $L$.

At invertible exterior fields denote $D_m$ restricted to $E$ by $D_E$
and write
$$
 p_E=\operatorname{Pf}(C D_E),\qquad
 A_K=C\big((D_m)_{KK}-(D_m)_{KE}D_E^{-1}(D_m)_{EK}\big).
$$
The exterior Berezin integration gives
$p_E\exp(\lambda_K^T A_K\lambda_K/2)$ by the block triangular translation
of the exterior coordinates. The orientation sign is positive since
complete blocks have even size. The mixed numerator after (2) therefore
integrates $\eta L[p_E h(A_K)]$. The $F_\beta,F_\beta$ numerator integrates
$\eta^-\eta L^- L p_E$. The $G,G$ numerator integrates $p_E$ times the
contraction of the two pair testers with the four-hole Pfaffians of $A_K$.
Each four-hole coefficient is
$A_{ij}A_{kl}-A_{ik}A_{jl}+A_{il}A_{jk}$ in increasing order.
All integrations use $W$. Before this block calculation these are
ordinary undivided minors and their derivatives. At zero mass we will
only use the block calculation at identity links or with $E$ empty.

## 3. A strictly positive mixed term from the actual polar factor

Evaluate $L h(CD_m)$ at free links, initially on the infinite lattice.
First take spatially homogeneous pulses on the entire slice $y=2$.
At identity each color sum in $L_j$ differentiates twice along the
combined pulse $e^{sT_a}$ in direction $j$. These common-direction
derivatives are bounded even for infinitely many links by the common
complex neighborhood in [marked locality §§1–2](../../../overlap_adjoint_20261205/marked_locality.md).
Equivalently take the norm-convergent series there on the infinite
unitary shifts.

At spatial momentum $(\pi,0,0)$ the negative-mass Wilson matrix is
$X=2-P_-T-P_+T^\dagger$ with $P_\pm=(1\pm\gamma_4)/2$
and the temporal shift $T$. In the charged adjoint eigenvectors
the link acts by $e^{\pm is}$, while the third eigenvector is neutral.
The pulse changes $X$ on the charged subspaces by
$$
 \sigma_j\big((1-\cos s)1\ \pm i\gamma_j\sin s\big)E_y,\qquad
 \sigma_1=-1,\quad \sigma_2=1,
$$
where $E_y$ projects onto time $y$.
For the polar factor $Q=X(X^\dagger X)^{-1/2}$ the two second
derivatives from the first variations $\pm i\sigma_j\gamma_j E_y$
cancel in the spin trace of $L_2-L_1$. Indeed the change
$\gamma_1\mapsto\gamma_2$ is a spin rotation commuting with $\gamma_4$,
and a sign disappears in a quadratic directional derivative.
The remaining variation is twice the first derivative in the scalar
direction $E_y$.

For clarity use $G_u=(X^\dagger X+u^2)^{-1}$, $u\ge0$.
The inverse of $5+u^2-2(T+T^\dagger)$ has scalar coefficients
$$
 g_d=\frac{r^{|d|}}{\sqrt{(5+u^2)^2-16}},\qquad
 r=\frac{4}{5+u^2+\sqrt{(5+u^2)^2-16}} .
$$
Indeed $2(r+r^{-1})=5+u^2$ and $(5+u^2)g_0-4g_1=1$.
Using $Q=(2/\pi)\int_0^\infty XG_u\,du$, the derivative of the
integrand is
$$
 E_yG_u-XG_u(E_y X+X^\dagger E_y)G_u
 =(1-XG_u X^\dagger)E_yG_u-XG_u E_y XG_u .
$$
The gap makes this differentiation integrable, with a bound
$C/(1+u^2)$. Since $X$ is normal the first term at time $0,0$
is $u^2 g_2^2$. In either $\gamma_4$ eigenspace the product in the
second term there equals
$$
 g_2^2(2-r)(2-r^{-1})
 =g_2^2(5-2(r+r^{-1}))=-u^2 g_2^2.
$$
Thus the scalar derivative of the polar block is the spin identity times
$$
 \kappa=\frac4\pi\int_0^\infty u^2g_2^2\,du
 \ \ge\ (2/9)^4/81>0 .
$$
On $1\le u\le2$ use $r\ge 2/9$, $(5+u^2)^2-16\le81$, $4/\pi>1$.
There are three axes and two charged colors per axis. The spin trace
factor is $4/12$, the second scalar variation has difference two and
$D_m$ multiplies $Q$ by $(1-m)/2$. Hence the desired response is
$2(1-m)\kappa$.

The infinite-slice response as a function of spatial momentum is
continuous by uniform convergence of the twice differentiated polynomial
series. For finite range the packet average tends to its value at
$(\pi,0,0)$ as $b\to\infty$. For any fixed shift $\ell$ the overlap of
the two packet cubes contributes
$(-1)^{\ell_1}\prod_j(1-|\ell_j|/(2b+1))_+$.
The uniform derivative tail extends this to $Q$. Fix $b$ large, then
$M$ large. For any fixed truncation the pulse on the finite cube
reproduces all paths seen by this packet once $M$ exceeds its radius
plus the truncation range. The same argument applies to sufficiently
large thermal $N$ since these paths do not wind. This order of choices
gives
$$
 \operatorname{Re} L h(CD_m)(1)\ge 3\kappa/4,\qquad 0\le m\le1/2
 \tag{3}
$$
uniformly in all sufficiently large $N$. For a different upper endpoint
$m_*<1$ use the positive lower factor $2(1-m_*)$ throughout.


## 4. Keeping the exterior at a fixed patch size

First work at identity links. Every bound in this section is uniform in
the even thermal side, $0\le m\le1/2$ and the buffer $R$ once the
probe and pulse have been chosen. By [the estimate (3)](README.md)
and the missing zero momentum, $\operatorname{Re} D_m$ is strictly
positive here. The same holds on the exterior compression. The real
Pfaffian property from [the original proof §2](../../../overlap_adjoint_20261205/measure_and_chiral.md)
holds also on complete site subsets because $\mathrm{spinJ}$ and $C$
are on-site. The homotopy to $m=1$ is nonsingular, and
$\operatorname{Pf}(C)$ per site is $(-1)^3=-1$ in the declared order.
Both $K$ and $E$ have even site count. Thus $p_E>0$.
For $B=D_m^{-1}$, (3) of the estimate yields
$\operatorname{Re} B=B^\dagger(\operatorname{Re}D_m)B\ge1$.
In particular $\|(B_{KK})^{-1}\|\le1$. Block elimination gives
$$
 A_K=C(B_{KK})^{-1},\qquad
 D_E^{-1}=B_{EE}-B_{EK}(B_{KK})^{-1} B_{KE},\qquad
 \frac{p_E}{\operatorname{Pf}(CD_m)}
   =|\det B_{KK}|^{1/2}\ge1.
 \tag{4}
$$
The row and column bounds in [§4 of the estimate](README.md)
give the uniform **entrywise** bound
$|(D_E^{-1})_{ij}|\le C+C^2$. No volume-independent massless
operator norm for the inverse is needed.

Any nonempty list of at most four differentiations in the two pulse
sets gives a differentiated exterior matrix with absolute entry sum
at most $C_{M}e^{-cR}$. The same holds for the probe-to-exterior and
exterior-to-probe blocks, including without derivatives in these
last two cases. This follows from the marked and unmarked entry tails
in [§4](README.md). Ordered invariant derivatives are allowed there.
For clarity, each derivative of $\log p_E$ starts from
$\partial\log p_E=\operatorname{Tr}(D_E^{-1}\partial D_E)/2$.
Further derivatives differentiate the marks or replace
$D_E^{-1}$ by $-D_E^{-1}(\partial D_E)D_E^{-1}$.
Every trace therefore alternates inverses with marked matrices.
Its absolute value is bounded by the product of the maximum entries
of the inverses and the absolute sums of the successive marked
matrices, by summing each pair of marked indices.
The nonempty derivatives of $p_E$ divided by $p_E$ are sums of products
of these traces by the exponential rule, hence bounded by $Ce^{-cR}$.
For $A_K-CD_{m,KK}$ tested at the probe, the same reasoning applies
through order two with a summable block at each end. The trees in $h$
are not differentiated, as their slice is disjoint from the pulse.

Consequently, at identity, after factoring out $p_E$ the absolute
$F_\beta,F_\beta$ integrand after (2) is at most $Ce^{-cR}$.
The mixed integrand has real part at least
$3\kappa/4-Ce^{-cR}$ by (3). The absolute $G,G$ integrand after the
same factor is at most some $C_b\ge1$, since $\|A_K\|\le1$ and
the four-hole test has a fixed number of terms. Choose
$t=\kappa/(4C_b)$ and then $R$ so large that the first upper bound
is at most $t\kappa/4$ and the mixed lower bound at least $\kappa/2$.
The combined upper bound for $P$ is
$$
 t\kappa/4-2t(\kappa/2)+t^2 C_b=-t\kappa/2 .
$$
Multiplying by the ratio in (4) preserves this upper bound.
Everything here is an evaluation of the **post-integration-by-parts**
coefficients at the free links. It is not the free reflected form of
$P$ at frozen links.

## 5. Three interacting limits

**Growing boxes with slowly decreasing positive mass.**
For fixed $K$, after (2) divide each resulting minor by the full
positive vacuum Pfaffian at the same field and integrate against
the true coupled law. The following details show that the resulting
integrals differ by a vanishing quantity from the post-integration-by-parts
values of §4 at identity, with the same $m,N$.

For an ordered list of kinetic derivatives of an undivided minor, expand
the derivative of the exponential before Berezin integration.
Every term corresponds to grouping differentiations into nonempty blocks.
Each block supplies
$\lambda^T C(\partial_{\rm block} D_m)\lambda/2$
multiplying the original exponential. Indeed the next derivative
either joins an existing block or differentiates the exponential,
adding a new block. The factors have even parity. After division by the
vacuum Pfaffian the result is a finite sum of Wick pairings of the
fixed insertion with at most four extra bilinears. Each bilinear has
a coefficient matrix of bounded absolute entry sum, uniformly in $N$,
by marked locality. The undifferentiated tree coefficients and cutoffs
are bounded. Therefore each such reading is bounded by $C m^{-q}$,
where one may take $q=6|K|+4$. At positive mass this use of Wick's
formula includes the entire measure.

Take $r=\lceil(\log\beta)^3\rceil$ and $\epsilon=\beta^{-1/4}$ as in
[the estimate](README.md). Discard in the differentiated matrices
only for the error bound the tails farther than $r/4$ from the patch.
Their cost is at most $C m^{-q}e^{-cr}$. On the good event of §4 of
that proof, transform to its tree gauge. All relevant local links
are within $h_0=C(L+r+1)\epsilon$ of identity.
The tree tensors change by at most $C h_0$ and the cutoffs equal one.
Each compressed marked coefficient differs from its free value by at
most $C(h_0+e^{-cr})$ per entry. Summing both indices costs at most
$C(L+r+1)^8$. On the retained endpoints (4) of the estimate applies
with the buffer reduced by at most half. Telescope all factors in
the contractions and bounded coefficient tensors. Together with
the bad-event estimate, the total error is bounded by
$$
 C m^{-q-1}(L+r+1)^8\big(h_0+e^{-cmr}\big)
 + C m^{-q}\frac{(L+r+1)^4\log(\beta/m)}{\beta\epsilon^2}.
$$
Both terms vanish uniformly for $m\ge1/\log\beta$ since $K$ is
fixed before sending $\beta$ to infinity. Gauge invariance applies
to the complete contraction, not to each entry separately.
Thus (1) holds with $\delta=t\kappa/4$.

**Mass zero at fixed box first.**
After (2) the numerators are now ordinary gauge integrals of bounded
continuous undivided minors and their derivatives on the collar, with
no $\beta$-dependent coefficients. The
[central-holonomy proof §§1–3](../../graded_1212/ward/central_holonomies.md)
applies directly. Its off-central bound uses only boundedness at fixed
$N$ and its leading logarithmic coefficient uses continuity. On every
central orbit each coefficient has the identity value, since all
kinetic and tree transports are adjoint and $\eta$ uses plaquettes.
Thus the limit of each ratio is the post-integration-by-parts value
at identity divided by the full free Pfaffian. No singular-background
Wick formula is used. Section 4 gives the strict margin for all large
$N$, allowing a finite threshold $\beta_0(N)$ for each such box.
There is no uniform rate here for $m=0$.

**Mass zero, whole halves.**
With $K$ the whole torus, $p_E=1$ and $A_K=CD$ on every field.
Divide temporarily by the pure gauge integral.
The first entry vanishes identically after (2), and the last is
bounded by $C_b$. The mixed integrand is $\eta Lh(CD)$.
Its pure-gauge mean differs from the identity value by a quantity
tending to zero uniformly for sufficiently large $N,\beta$.
Indeed first truncate the marked series to a fixed range to make
the uniform derivative error arbitrarily small, then apply the
pure-gauge concentration and tree gauge of [§4](README.md)
to that fixed cube. There is no inverse here. Its real part is
therefore at least $\kappa/2$. Finally the pure gauge integral
divided by $Z_0$ is at least one since
$0\le\operatorname{Pf}(CD)\le1$. Restoring the prescribed
normalization can only increase the magnitude of the negative form.

The unresolved case is the quantitative sign of the **specified**
renormalized words at fixed physical support in the interacting
massless scaling limit. In particular a divergence of a coefficient
budget alone gives no counterexample for those words.

