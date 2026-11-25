# The actual Wilson quartic and its remaining separated-covariance problem

## 1. Full conditional law and every fourth-degree coefficient

Fix the coarse links in the exact Wilson block. The common mass
interval is `|m| <= 1/2592`. With `L`, `G`, and `D'` as in
[`coarse_source_bound.md`](coarse_source_bound.md), the scalar
coefficient of the fine-integrated density defines the positive law

\[
 d\mu_{\rm lift}(U)=
 \frac{e^{-S_W(U)/g^2}\operatorname{Pf}(CL)/\operatorname{Pf}C}
 {\int_{\pi U=\bar U}e^{-S_W(U)/g^2}
                  \operatorname{Pf}(CL)/\operatorname{Pf}C\,dH}
 \,dH_{\pi U=\bar U}.
 \tag{1}
\]

Every fine compact link is present. The field-independent block
normalization `3^(-6 V_c)` cancels from this law but remains in the
unnormalized coarse density. At zero original spectator sources its
normalized retained density is exactly

\[
 \frac{\rho(\bar U,\chi)}{\rho(\bar U,0)}
 =\mathbb E_{\rm lift}
          \exp[-\chi^TCD'(U)\chi/2].
 \tag{2}
\]

For four complete coarse test vectors `v_1,...,v_4`, put
`chi=sum_j v_j xi_j` solely to extract the alternating coefficient
of the four formal source parameters. This specifies a multilinear
coefficient of the full polynomial; it does not restrict or replace
the physical Majorana integration. The complete fourth density
coefficient is

\[
 \begin{aligned}
 \mathbb E_{\rm lift}\big[
 &(v_1^TCD'v_2)(v_3^TCD'v_4)
 -(v_1^TCD'v_3)(v_2^TCD'v_4)\\
 &+(v_1^TCD'v_4)(v_2^TCD'v_3)\big].
 \end{aligned}
 \tag{3}
\]

The degree-four term in the *negative logarithm* of (2) is

\[
 -\frac18\mathbb E_{\rm lift}
       [\{\chi^TC(D'-\mathbb E_{\rm lift}D')\chi\}^2].
 \tag{4}
\]

Consequently its full alternating four-linear coefficient is

\[
 \begin{aligned}
 &-\operatorname{Cov}_{\rm lift}
      (v_1^TCD'v_2,v_3^TCD'v_4)\\
 &+\operatorname{Cov}_{\rm lift}
      (v_1^TCD'v_3,v_2^TCD'v_4)\\
 &-\operatorname{Cov}_{\rm lift}
      (v_1^TCD'v_4,v_2^TCD'v_3).
 \end{aligned}
 \tag{5}
\]

Covariance in (5) is bilinear, as dictated by Grassmann coefficient
extraction. The Cauchy–Schwarz estimate on it uses the ordinary
Hermitian variances of the scalar response functions. Equations
(3)–(5) retain all spinor and color arguments and every external
position. The disconnected products in (3) are not a local connected
interaction.

The physical coarse Pfaffian enters only after integrating `chi`:

\[
 \frac{\operatorname{Pf}(CD_W)}{\operatorname{Pf}C}
 =3^{-6V_c}\frac{\operatorname{Pf}(CL)}{\operatorname{Pf}C}
                  \frac{\operatorname{Pf}(CD')}{\operatorname{Pf}C}.
 \tag{6}
\]

Thus whenever its denominator is nonzero the physical source-free
conditional functional of a gauge function is

\[
 \frac{\mathbb E_{\rm lift}
    [f\,\operatorname{Pf}(CD')/\operatorname{Pf}C]}
 {\mathbb E_{\rm lift}
    [\operatorname{Pf}(CD')/\operatorname{Pf}C]}.
 \tag{7}
\]

For Wilson this need not be a positive conditional probability:
the physical background Pfaffian can have a sign, and the denominator
can vanish on a prescribed fiber. Equation (2) and the complete source
polynomial continue to be defined in that case. The positive law (1)
is the correct law for (5); silently using (7) changes the quartic.

## 2. A new full-compact fluctuation bound, with its precise locality

Now fix coarse links to identity. In forest coordinates `Q` is
constant. A free link variation changes the Wilson matrix only on
the two endpoint sites. Use the existing fine inverse exponent

\[
 \lambda=\frac1{512\cdot2592},\qquad M=2592.
 \tag{8}
\]

For a real unit Pauli logarithm direction, the Duhamel formula for
the derivative of the exponential bounds the full differentiated
hopping operator by 4. This bound includes both orientations. The
fine inverse between arbitrary supports is bounded by
`4M exp(-lambda distance)`. A root-to-cell distance costs at most
eight fine edges, and an endpoint-to-link-midpoint distance at most
one. Differentiating `D'=3-3QGQ^dagger` therefore gives the sufficient
pointwise complete-fiber bound

\[
 \|\partial_eD'(x,y)\|
 \le192M^2e^{18\lambda}
 e^{-\lambda[\operatorname{dist}(x,e)+
                   \operatorname{dist}(y,e)]}.
 \tag{9}
\]

Here `x,y` denote coarse roots in fine units and `e` a free-link
midpoint. The norm is on the full spin/color matrix, and the derivative
norm includes all unit Lie-algebra directions. Principal logarithm
paths stay inside the original compact group even for rough links.

For readability write the positive, explicitly calculated bracket
in the whole-fiber moment bound as

\[
 R_W=\frac{27}{40}\log25920+12+\log9
       -\frac16\log2+\frac{13}{6}\log\pi.
 \tag{10}
\]

Equation (16) of `compact_coercivity.md`, together with coarse
translation invariance, gives at every free edge type

\[
 \mathbb E_{\rm lift}|u_e|^2
 \le466560\pi^2R_Wg^2,
 \qquad 0<g\le1/\sqrt2.
 \tag{11}
\]

Integrate (9) along `U(t)=exp(tu)` from identity to the actual field,
and apply the triangle inequality in `L^2(mu_lift)`. For fixed unit
spin/color vectors at `x,y` this proves

\[
 \begin{aligned}
 \operatorname{Var}_{\rm lift}(v_x^TCD'v_y)
 \le {}&466560\pi^2R_Wg^2(192M^2e^{18\lambda})^2\\
 &\times\left[
 \sum_{e\ {\rm free}}e^{-\lambda[
       \operatorname{dist}(x,e)+\operatorname{dist}(y,e)]}
 \right]^2.
 \end{aligned}
 \tag{12}
\]

The variance is at most the mean square deviation from the
deterministic vacuum response, so no centering assumption on that
response is used. This is a bound under the *full compact* law.

The required infinite-cover link sum can be bounded explicitly by

\[
 T_{\lambda/2}=4e^{\lambda/4}
       \left(\frac{1+e^{-\lambda/2}}{1-e^{-\lambda/2}}\right)^4,
 \qquad
 \sum_e e^{-\lambda[\operatorname{dist}(x,e)+
                         \operatorname{dist}(y,e)]}
 \le T_{\lambda/2}e^{-\lambda\operatorname{dist}(x,y)/2}.
 \tag{13}
\]

The cover sum dominates every periodic sum. Equations (12)–(13)
and Cauchy–Schwarz bound each covariance in (5) by

\[
 \begin{aligned}
 {}&466560\pi^2R_Wg^2(192M^2e^{18\lambda})^2T_{\lambda/2}^2\\
 &\hspace{5mm}\times
 e^{-\lambda[\operatorname{dist}(x,y)+
                         \operatorname{dist}(z,w)]/2}
 \prod_{j=1}^{4}\|v_j\|.
 \end{aligned}
 \tag{14}
\]

This is nonperturbative, uniform in volume, and vanishes as `g^2`
at each pair of local responses. It decays within each fermion pair.
It has **no decay between the two pair locations**.

For example, the unweighted rooted sum of (14) over the three
external coarse roots is bounded only by the constant in its first
line times

\[
 V_c\left(\frac{1+e^{-3\lambda/2}}
                  {1-e^{-3\lambda/2}}\right)^8.
 \tag{15}
\]

The complete quartic has three such pairings. This surviving volume
factor shows exactly why the new pointwise fluctuation estimate is
not the rooted local interaction estimate in C07.

## 3. What would complete the rooted estimate

A sufficient additional statement under (1) is a separated response
covariance inequality, with constants independent of volume, of the
form

\[
 |\operatorname{Cov}_{\rm lift}(f,h)|
 \le c(g)\sum_{e,e'}e^{-\mu\operatorname{dist}(e,e')}
       \|\partial_ef\|_{L^2}\|\partial_{e'}h\|_{L^2},
 \qquad \mu>0.
 \tag{16}
\]

With (9), the five edge lengths joining the four external points
and the two derivative anchors form a connected network. For any
`0 < nu < min(lambda,mu)`, multiplying by the exponential of `nu`
times the shortest connecting-tree length leaves five convergent
infinite-cover sums. The three complete pairings in (5) then have
a volume-independent rooted norm. This proves the stated implication
without replacing the matrix kernel by one trace or contraction.

The global moment estimate (11) does not imply (16). Nor does the
convex product-ball version of (16) control the compact complement:
subtracting the outside event gives a separation-independent error.
The required next result is a local relative partition or connected
bad-cluster estimate on the whole physical fiber, compatible with
the all-source norm and general coarse backgrounds.

For comparison, the single-scale expansion in
[Lohmann, arXiv:1411.1107](https://arxiv.org/abs/1411.1107)
requires quantitative control of the interaction relative to its
massive Gaussian and of the prescribed field-domain contributions.
Its small-field applications do not supply the missing compact
complement estimate for this Wilson fiber. No external cluster
theorem is invoked without verifying those hypotheses.

**Acceptance decision:** C07 remains partial. The coefficient,
normalization, full compact coercivity and pointwise fluctuation
bounds are established here. The separated covariance condition
and its general-coarse-field/complement control remain unproved.
