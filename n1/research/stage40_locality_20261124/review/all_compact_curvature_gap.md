# A curvature penalty gives the repeated fermion reference a full compact gap

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, scope-review agent. Task 27; Wilson–Majorana; C12 input.**

Input commit: `87d00813a98f6242ccf32d16198f39d3de8b7e2f`.
This is a new bounded reference theorem, not an independent review of its
own proof. A separate review is required before it is used as closure
evidence. It does not establish C12 or C13.

The original full spinor, color, source family, thermal seam sign and all
compact fields remain. The reference changes by a displayed local scalar
operator; its exact complete quadratic compensator must remain in the
physical density. No estimate below calls that compensator globally small.

## 1. Existing inputs and the precise replacement

Use the full repeated free Dirac family and its original symbol from
[free_blocked_fermion_family.md](../../stage35_20261124/sources/free_blocked_fermion_family.md),
and its existing complete covariantization from
[curved_fermion_reference.md](../../stage35_followup_20261124/gauge/curved_fermion_reference.md).
In the notation of those sources,

\[
 \sigma=(2^{21}\pi^2)^{-1},\qquad M_f=4374\pi^2,
 \qquad \|D_j(r)\|\le4e^{-\sigma|r|_1}.
 \tag{1}
\]

Each kernel uses the complete reversal-symmetric average of 24 coordinate
order paths, with every winding and the original temporal spin sign.
Its real part at a flat field, after addition of the existing full
three-site average, obeys

\[
 \operatorname{Re}(D_j+Q_3^\dagger Q_3)\ge M_f^{-1}.
 \tag{2}
\]

The source's exact lattice sums are

\[
 S_1(q)=\frac{8q(1+q)^3}{(1-q)^5},\qquad
 S_2(q)=\frac{8q(1+q)^2(1+8q+q^2)}{(1-q)^6}.
 \tag{3}
\]

Choose the same integer power of three `R` as that source, satisfying

\[
 R\ge1,\qquad R^2\ge2\pi^2M_fS_2(e^{-\sigma}).
 \tag{4}
\]

At a fine site `x`, sum the elementary plaquettes whose four vertices lie
in the covering-space maximum-coordinate ball of radius `6R` about `x`.
In finite volume the sum is over those integer offsets before quotienting:
coincident images and their actual winding multiplicities remain.

The correction is the following real scalar multiplication operator, acting
as the identity on the full spinor and adjoint color spaces:

\[
 \boxed{
 M_fR^2[72S_1(e^{-\sigma})+288]^2
 \sum_{p\subset B_\infty(x,6R)}
 \operatorname{Tr}_{\mathrm{ad}}\!\left[
 (\mathbf1-\operatorname{Ad}U_p)^T
 (\mathbf1-\operatorname{Ad}U_p)\right].}
 \tag{5}
\]

There are at most `6(12R+1)^4` plaquettes in this sum, counting offsets.
The trace is the ordinary trace in the three-dimensional real adjoint
representation. At real compact fields every summand lies in `[0,8]`.
It is gauge invariant, and it is zero on every adjoint-flat field,
including all flat holonomies and center plaquettes.

For complex-coordinate estimates its continuation is the exact polynomial

\[
 \operatorname{Tr}_{\mathrm{ad}}\!\left[
 (\mathbf1-\operatorname{Ad}U_p)^T
 (\mathbf1-\operatorname{Ad}U_p)\right]
 =6-2\operatorname{Tr}_{\mathrm{ad}}(\operatorname{Ad}U_p)
 =8-2[\operatorname{Tr}_{\mathrm{fund}}U_p]^2 .
 \tag{6}
\]

Inverse words, rather than complex conjugates of their coordinates,
continue the real formula. Thus (5) is an analytic compact-link function.
Each summand has a declared connected support consisting of its
plaquette, `x`, and a fixed coordinate-order path from `x` to the
plaquette's base point. This support has at most `24R+4` sites; no gauge
dependence beyond that support has been hidden.

In this note the words “corrected reference” mean precisely
`D_j^cov` plus (5), with any stated scalar mass added. No other part of
the gauge action, normalized block kernel or fermion kernel is changed.

## 2. The local comparison for arbitrary compact fields

Work first on the infinite periodic cover. Use the source's localization
functions `h_z`, constant on complete side-three cells. They obey

\[
 \sum_z h_z(x)^2=1,\qquad
 \sum_z|h_z(x)-h_z(y)|^2
       \le\frac{\pi^2}{4R^2}|x-y|_1^2.
 \tag{7}
\]

Each support is contained in a box of `2R` complete cells in each
direction, hence side `6R` in fine sites. Gauge-transform along the
increasing-coordinate tree in that box. A fine link is filled by at
most `18R` elementary plaquettes, exactly as in the source proof.
The telescoping word estimate is valid at arbitrary curvature:

\[
 \|\operatorname{Ad}U_e^{\mathrm{local}}-\mathbf1\|
 \le18R\max_{p\ \mathrm{in\ the\ box}}
              \|\operatorname{Ad}U_p-\mathbf1\|.
 \tag{8}
\]

Every coordinate-order path between two sites in the box stays inside
the box. The complete covariant Dirac compression consequently differs
from its free compression in row and column norm by at most

\[
 72R S_1(e^{-\sigma})
       \max_{p\ \mathrm{in\ the\ box}}
               \|\operatorname{Ad}U_p-\mathbf1\|.
 \tag{9}
\]

The full `Q_3^dagger Q_3` kernel has row and column absolute sums one and
paths of length at most sixteen. Its corresponding error is bounded by
`288R` times the same maximum. The squared operator norm of an adjoint
plaquette defect is at most the nonnegative trace in (6), and the maximum
of these traces is at most their sum. Thus the entire comparison error
is at most

\[
 R[72S_1(e^{-\sigma})+288]
 \left(
 \sum_{p\ \mathrm{in\ the\ box}}
 \operatorname{Tr}_{\mathrm{ad}}\!\left[
 (\mathbf1-\operatorname{Ad}U_p)^T
 (\mathbf1-\operatorname{Ad}U_p)\right]
 \right)^{1/2}.
 \tag{10}
\]

The elementary inequality `2ab <= a^2+b^2`, with the two factors
`sqrt(M_f) R[72S_1+288]` times the square root in (10) and
`1/(2sqrt(M_f))`, gives exactly

\[
\begin{split}
 &(10)\ \le\frac1{4M_f}
 +M_fR^2[72S_1(e^{-\sigma})+288]^2\\
 &\hspace{13mm}\times
 \sum_{p\ \mathrm{in\ the\ box}}
 \operatorname{Tr}_{\mathrm{ad}}\!\left[
 (\mathbf1-\operatorname{Ad}U_p)^T
 (\mathbf1-\operatorname{Ad}U_p)\right].
\end{split}
 \tag{11}
\]

Compression of the free inequality (2) is justified by zero extension
on the cover. It follows that the local real quadratic form of
`D_j^cov+Q_3^dagger Q_3` is at least `3/(4M_f)` times the norm squared,
minus the second term of (11) times that norm squared. No plaquette
smallness hypothesis has entered this calculation.

## 3. Global gap, including small tori and signed mass

The exact localization error for `D_j^cov+Q_3^dagger Q_3` has kernel

\[
 -\frac12D_j^{\mathrm{cov}}(x,y)
                    \sum_z(h_z(x)-h_z(y))^2.
 \tag{12}
\]

The `Q_3^dagger Q_3` term contributes zero because both its endpoints
are in the same cell. Equations (1), (4), (7) bound the row and column
norms of (12) by

\[
 \frac{\pi^2}{2R^2}S_2(e^{-\sigma})\le\frac1{4M_f}.
 \tag{13}
\]

If `h_z(x)` is nonzero, every plaquette in its box lies in
`B_infinity(x,6R)`. Therefore

\[
\begin{split}
 &\sum_z h_z(x)^2
 \sum_{p\ \mathrm{in\ its\ box}}
 \operatorname{Tr}_{\mathrm{ad}}\!\left[
 (\mathbf1-\operatorname{Ad}U_p)^T
 (\mathbf1-\operatorname{Ad}U_p)\right]\\
 &\quad\le
 \sum_{p\subset B_\infty(x,6R)}
 \operatorname{Tr}_{\mathrm{ad}}\!\left[
 (\mathbf1-\operatorname{Ad}U_p)^T
 (\mathbf1-\operatorname{Ad}U_p)\right].
\end{split}
 \tag{14}
\]

The only coefficient used here is `sum_z h_z(x)^2=1`; no number of
overlapping boxes multiplies (5). Sum (11) against the complete
`h_z lambda`, use (13), and cancel the full remaining term with (5).
This proves, for the complete field,

\[
 \boxed{\operatorname{Re}\left[
    D_j^{\mathrm{cov}}+(5)+Q_3^\dagger Q_3
                         \right]\ge\frac1{2M_f}\mathbf1.}
 \tag{15}
\]

For any real mass satisfying

\[
             |m|\le\frac1{4M_f}=\frac1{17496\pi^2},
 \tag{16}
\]

the complete real reference has

\[
 \boxed{\operatorname{Re}\left[
 D_j^{\mathrm{cov}}+(5)+m\mathbf1+Q_3^\dagger Q_3
 \right]\ge\frac1{4M_f}\mathbf1,\qquad
 \left\|\left[
 D_j^{\mathrm{cov}}+(5)+m\mathbf1+Q_3^\dagger Q_3
 \right]^{-1}\right\|\le4M_f.}
 \tag{17}
\]

The constants are independent of depth, compact field and volume.
The source's [cover-to-quotient lemma](../../stage35_followup_20261124/gauge/cover_quotient_gap.md)
applies: the added term is periodic scalar multiplication with finite
background support, hence its endpoint first moment is zero. The Dirac
and averaging first moments are unchanged. This passes (15)–(17) to
every compatible finite torus with the original spin character,
including tori smaller than the local boxes. The offset convention
following (4) is essential to this assertion.

The new signed-mass interval (16) is explicitly narrower than the
first-block interval `|m|<=1/2592`. It is a reference-input interval,
not an identification of a critical mass trajectory. At depth zero
the original Wilson reference already has its proved whole-compact
gap and may be retained without (5).

## 4. A uniform complex radius and pointwise inverse locality

There are at most `6(12R+1)^4` terms in (5). The scalar value of each
is at most eight. Its complete coefficient variation at Pauli-coordinate
radius `s` is bounded by `8(e^(12s)-1)`, using the two fundamental
trace factors of total word length eight in (6). For `12s<=1/2`,

\[
                 8(e^{12s}-1)\le192s.
 \tag{18}
\]

The inherited Dirac and averaging variation is bounded by
`s[12S_1(e^(-sigma/2))+96]`. Consequently the following displayed
radius is strictly positive and independent of depth and volume:

\[
\begin{split}
 \rho=\min\Bigg\{&\frac{\sigma}{12},\frac1{96},\\
 &\frac1{8M_f\left[
 12S_1(e^{-\sigma/2})+96
 +1152M_fR^2[72S_1(e^{-\sigma})+288]^2(12R+1)^4
 \right]}\Bigg\}.
\end{split}
 \tag{19}
\]

In all simultaneous complex coordinate polydiscs of this radius,
the whole reference differs from the real center by at most
`1/(8M_f)`. Its inverse is therefore holomorphic with norm at most
`8M_f`. All formulas use the same complete Majorana field.

The curvature penalty and the mass are endpoint-diagonal; neither
changes under conjugation by an exponential distance weight. Thus the
same source constants

\[
 T_f=4S_1(e^{-\sigma/2})+32,\qquad
 \vartheta=\min\{\sigma/4,(16M_fT_f)^{-1}\}
 \tag{20}
\]

give, throughout (19), the complete inverse block bound

\[
 \boxed{\left\|\left[
 D_j^{\mathrm{cov}}+(5)+m\mathbf1+Q_3^\dagger Q_3
 \right]^{-1}(x,y)\right\|
       \le16M_f e^{-\vartheta\operatorname{dist}(x,y)}.}
 \tag{21}
\]

This is a pointwise locality theorem. It is not relabeled as a sum of
compact suprema of finite-background-support inverse atoms. Section 6
constructs that stronger representation separately, including the
exponentially long free kernel. The finite-support curvature multiplier
itself already has the exact supports described after (6).

The correction is real scalar, so the source's Majorana skewness,
gamma-five Hermiticity and adjoint reality are preserved. On real
fields the interpolation from the identity to the full matrix in
(17) remains strictly accretive. Its oriented Pfaffian is real,
never crosses zero, and has positive initial value. The source's
full trace-integral formula consequently fixes a positive oriented
fine Pfaffian on every compact field. It does not invert or fix the
sign of the uncompensated physical operator.

## 5. Exact compensator, good-field bound and the remaining large-field cost

The replacement preserves the actual repeated free symbol exactly:
the multiplier (5) vanishes on every flat field. On nonflat fields
it changes the reference. The physical density is preserved only by
the following exact identity, with (5) understood as its diagonal
operator on the whole field:

\[
\begin{split}
 &\exp\left[-\tfrac12\lambda^TC
                  (D_j^{\mathrm{cov}}+m)\lambda+V_j\right]\\
 &=\exp\left[-\tfrac12\lambda^TC
                 (D_j^{\mathrm{cov}}+(5)+m)\lambda
              +V_j+\tfrac12\lambda^TC(5)\lambda\right].
\end{split}
 \tag{22}
\]

This identity holds before every gauge/Berezin integration and every
physical source differentiation. It introduces no scalar normalization
factor and no change of the physical measure.

There is an explicit small-chart bound for its full coefficients.
Suppose the background plaquette obeys
`||1-U_p||<=delta` in the fundamental operator norm. Then its trace
in (6) is at most `8delta^2`. For any of the twelve link-coordinate
directions on that plaquette, the derivative of `Tr_fund U_p` has
absolute value at most `delta`: after a unitary conjugation the
generator is traceless and has norm `1/2`, so subtracting the identity
from `U_p` proves the bound. The sum of the absolute first-order
coefficients in (6) is therefore at most `96delta`.

The sum of all coefficients of degree at least two at radius `s`
is bounded by `8(e^(12s)-1-12s)`. Hence, if `12s<=1`, the complete
coefficient norm of the single-plaquette function (6) is at most

\[
 \boxed{8\delta^2+96\delta s+1728s^2.}
 \tag{23}
\]

Here `e<3` and
`e^t-1-t<=t^2 e^t/2` give the last constant. Multiplying (23) by
`6M_fR^2[72S_1(e^(-sigma))+288]^2(12R+1)^4`
bounds the complete multiplier at one site. All higher coefficient
orders are included in (23).

For the whole compact domain the multiplier is instead bounded by

\[
 48M_fR^2[72S_1(e^{-\sigma})+288]^2(12R+1)^4.
 \tag{24}
\]

This is finite and uniform, but it has no coupling factor and is not
a small global interaction. A proposed application must carry its
full quadratic compensator. If it is kept in rough blocks, the blocks
must include each retained fine-spinor site and every background
plaquette and joining path in (5). A bad set is therefore enlarged by
the full radius `6R` in fine sites before its collar cost is counted.
Using coarse cells, a conservative additional collar radius is
`2R+2`; no dependence outside that enlargement is permitted.

One must then bound the complete Gaussian contractions of the strong
quadratic factors between distinct collars, with every original source
and retained degree. A finite collar polynomial bound can pay its local
size cost, but does not by itself prove that those collars factor after
the common fermion integration. Their connected contraction estimates
remain necessary. This theorem supplies a missing all-compact reference
gap and a concrete exact compensator; it does not close that last
joint integration argument or establish the actual interacting
renormalization trajectory.

## 6. Complete compact-background inverse and Pfaffian atoms

This section uses the actual row/root norms of
[global_compact_inverse_logarithm.md](../../stage40_followup_20261124/compact/global_compact_inverse_logarithm.md),
Section 2. Each individual atom receives its own supremum over all real
compact centers, followed by its complete absolute analytic coefficient
sum. All matrix blocks are the full twelve-dimensional spin/color blocks.
The following construction pays those separate suprema; it does not
replace a sum of suprema by a supremum of a sum.

Write `L` for the full corrected fine matrix in (17), solely to use the
same inverse/logarithm notation as that source. Its homotopy is the
source's `L_t=(1-t)1+tL`, for `0<=t<=1`. On every simultaneous complex
polydisc (19), it has real part at least `1/(8M_f)`.

The exact zero-th lattice sum is

\[
 S_0(q)=\left(\frac{1+q}{1-q}\right)^4.
 \tag{25}
\]

Use the following common bounds, all fixed before choosing a range:

\[
\begin{split}
 c&=\frac1{16M_f},\\
 H&=4S_0(e^{-\sigma/2})+4
 +48M_fR^2[72S_1(e^{-\sigma})+288]^2(12R+1)^4,\\
 \lambda&=\frac{2H^2}{c},\qquad
 q=\sqrt{1-\frac{c^2}{4H^2}}\quad(0<q<1).
\end{split}
 \tag{26}
\]

The bound `H` covers the complete covariant Dirac path sum, the full
averaging operator, the mass, the curvature multiplier and its complex
variation. It also covers every `L_t` and every symmetric displacement
truncation below. Its value is independent of depth, compact center,
volume and truncation range.

Retain only Dirac displacements with `|r|_1<=K`; do not truncate the
curvature multiplier, mass or averaging operator. Call the resulting
homotopy matrix `L_(t,K)`. The cutoff is symmetric under path reversal,
so the full Majorana skewness is retained. Its omitted Dirac tail has
operator norm, uniformly on the radius (19), at most

\[
       4S_0(e^{-\sigma/2})e^{-\sigma K/4}.
 \tag{27}
\]

Indeed the analytic path factor costs at most `e^(3rho|r|_1)`,
`3rho<=sigma/4`, and a quarter of the remaining exponent bounds the
tail threshold. Choose `K>=24R+4` large enough that (27) is at most
`c`. Then `Re L_(t,K)>=c` and `||L_(t,K)||<=H` for every `t` and every
simultaneous complex polydisc.

For this section put

\[
 S_K=\mathbf1-L_{t,K}/\lambda,\qquad
 T_K=\lambda^{-1}\sum_{n=0}^{K-1}S_K^n,
 \qquad B_K=\frac8{3\lambda(1-q)}(2K^2+1)^4.
 \tag{28}
\]

Accretivity gives `||S_K^n||<=q^n`. The polynomial degree is exactly
the same integer `K` as the displacement cutoff. This choice avoids
making an exponentially bad range-dependent bound for the partial
inverse. Every elementary matrix endpoint moves by at most `K`, and
its full gauge dependence lies within distance `K` of its initial
endpoint. Consequently every block of every power through `K` depends
only on a coordinate box of radius at most `2K^2+1` about its initial
endpoint. A larger box covers the column and root counts as well:

\[
 V_K=(8K^2+3)^4,\qquad
 0<a\le\min\{1,\sigma/8,\log(4/3)/V_K\},\qquad
 0<s\le\min\{\rho/(48V_K),\sigma/24\}.
 \tag{29}
\]

There are at most `12V_K` complex link coordinates in any of these
boxes. Cauchy's coefficient estimate, the spectral bound and (29)
therefore give, for each block separately,

\[
 \sup_U\sum_\alpha s^{|\alpha|}
       \|[z^\alpha]S_K^n(U;z)(x,y)\|
 \le(1-s/\rho)^{-12V_K}q^n<2q^n.
 \tag{30}
\]

At degree `n<=K`, at most `(2nK+1)^4` endpoints are possible. The
support weight in (29) is at most `4/3`. Thus

\[
\begin{split}
 \operatorname{row}(T_K)&\le B_K,&
 \operatorname{root}(T_K)&\le V_KB_K,\\
 \operatorname{row}(S_K^K)
       &\le\tfrac83(2K^2+1)^4q^K,&
 \operatorname{root}(S_K^K)
       &\le V_K\tfrac83(2K^2+1)^4q^K.
\end{split}
 \tag{31}
\]

For the full omitted Dirac tail, retain each actual coordinate-order
path as an atom. Its support has at most `|r|_1+1` sites. A fixed root
occurs in at most that many translations of the path. The coefficient
sum costs `e^(3s|r|_1)`, and the support weight costs
`e^(a(|r|_1+1))`. Equation (29), the full exponential kernel bound
and `e^a<3` give the explicit bounds

\[
\begin{split}
 \operatorname{row}(L_t-L_{t,K})
   &\le12S_0(e^{-\sigma/4})e^{-\sigma K/4},\\
 \operatorname{root}(L_t-L_{t,K})
   &\le12[S_0(e^{-\sigma/4})+S_1(e^{-\sigma/4})]
                                      e^{-\sigma K/4}.
\end{split}
 \tag{32}
\]

All 24 path labels retain their weights. Winding multiplicities are
included before the quotient. No coefficient of the actual free family
has been dropped from the final inverse.

Here is the complete noncircular choice of `K`: choose the least integer
`K>=24R+4` for which (27) is at most `c` and

\[
 \frac83(2K^2+1)^4q^K\le\frac1{16},\qquad
 12B_KS_0(e^{-\sigma/4})e^{-\sigma K/4}\le\frac1{16}.
 \tag{33}
\]

All constants in these tests were fixed in (1)–(4), (19), (25)–(26).
Such an integer exists because `B_K` has degree eight in `K`, whereas
both `q^K` and `e^(-sigma K/4)` decay exponentially. Only after that
integer is fixed are the positive norm radii chosen in (29).
The tail estimate (32) is valid for all those choices, so no estimate
is assumed at a radius which is selected later to make it true.

The exact polynomial identity is

\[
 T_K L_t=\mathbf1-S_K^K+T_K(L_t-L_{t,K}).
 \tag{34}
\]

Its complete row-norm remainder has norm at most `1/8` by (31)–(33).
Therefore the full inverse is the following absolutely convergent
sum of actual connected-support atoms:

\[
 \boxed{L_t^{-1}
 =\sum_{n=0}^\infty
       [S_K^K-T_K(L_t-L_{t,K})]^nT_K,\qquad
       \operatorname{row}(L_t^{-1})\le\frac87B_K.}
 \tag{35}
\]

Every product joins at a full summed matrix endpoint, so its declared
support is the connected union of the exact input supports. Applying
the source's row/root product rule proves the additional explicit
bound

\[
\begin{split}
 \operatorname{root}(L_t^{-1})
 \le{}&\frac87V_KB_K\\
 &+\frac{64}{49}B_K\left\{
 \frac{V_K}{8}
 +12B_K[S_0(e^{-\sigma/4})+S_1(e^{-\sigma/4})]
                                        e^{-\sigma K/4}\right\}.
\end{split}
 \tag{36}
\]

The first term covers the root in `T_K`; the second covers a root in
one of the other factors. For the latter use
`sum_(n>=1) n(1/8)^(n-1)=(8/7)^2`. This is a compact-supremum
coefficient estimate, not merely a bound on a realized matrix.

Finally the complete oriented scalar factor is exactly

\[
 \boxed{\log\frac{\operatorname{Pf}(CL)}{\operatorname{Pf}C}
       =\frac12\int_0^1\operatorname{Tr}
                    [L_t^{-1}(L-\mathbf1)]\,dt.}
 \tag{37}
\]

Its atoms have the same positive spatial exponent and coordinate
radius as (29). The scalar rooted bound is at most

\[
 6\left[
 \operatorname{root}(L_t^{-1})\operatorname{row}(L-\mathbf1)
 +\operatorname{row}(L_t^{-1})\operatorname{root}(L-\mathbf1)
 \right],
 \tag{38}
\]

uniformly in `t`; the factor six is one half the full block dimension
twelve. Both remaining norms in (38) are finite with explicit bounds.
The Dirac path contributions to them are respectively

\[
 4e^a S_0(e^{-(\sigma-3s-a)}),\qquad
 4e^a[S_0(e^{-(\sigma-3s-a)})+S_1(e^{-(\sigma-3s-a)})].
 \tag{39}
\]

For the full averaging operator one may assign its entire 81-site
cell to each atom, giving row bound `e^(81a+48s)` and root bound
`81e^(81a+48s)`. The identity and mass cost `1+|m|` in each norm.
For (5), a sufficient row bound is

\[
 96M_fR^2[72S_1(e^{-\sigma})+288]^2(12R+1)^4
                      e^{(24R+4)a+12s};
 \tag{40}
\]

its root bound is at most `(24R+4)` times (40).
Equation (40) uses `8+8e^(12s)<=16e^(12s)` for (6), the full
`6(12R+1)^4` plaquette count, and the actual connecting paths.
Equations (35)–(40) establish the complete compact inverse and
fine-Pfaffian logarithm bounds uniformly in volume and repeated free
depth. Every original source factor obtained by multiplication with
the full `Q_3` and the displayed covariance can use these same exact
atoms and their row/root product estimates.

These are estimates for the corrected reference. The unchanged physical
density is still (22). In particular, the full strong compensator has
not vanished from the proof, and the connected gauge/fermion treatment
of its rough-collar pieces remains an additional obligation.
