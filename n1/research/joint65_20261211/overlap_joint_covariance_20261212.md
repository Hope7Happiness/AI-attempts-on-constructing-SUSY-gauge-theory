# Signed hard-fiber coercivity, the joint flat-fiber covariance limit, and an exact frame contact

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro
`/root/overlap_joint_covariance`. The parallel derivation of the bounded
plaquette filling by `/root/review_open_prs` is a mathematical contribution,
not a claim of independent review of that filling. Separate internal AI
review of this packet is recorded in
`overlap_joint_covariance_review_20261212.md`.
Issue #305; task `overlap-adjoint-20261205`; unchanged C14--C18 and B08.5.
Input main: `bd90f3b276f005664e51824c187ce37bf34cb9d9`.
Date: 12 December 2026, Asia/Shanghai.

The absolute one-link obstruction does not prevent a positive full signed
curl form. The actual hard fiber has the uniform quadratic bound proved
below. It gives the complete joint hard-field covariance limit at fixed
cutoff and flat coarse data. The original site frames supply a separate
term: an exact original-law example has a nonzero connected source
quartic for every coupling, even when all hard-field derivatives vanish.
All three statements concern the actual first-block density. They do not
establish a finite-coupling joint gap or a physical massless source bound.

## 1. Original density and the coordinate distinction

Use the first block, increasing-coordinate tree and prescribed coarse
products in
[`uv20_exact_blocking.md`](../overlap_adjoint_20261205/uv20_exact_blocking.md).
The fine periods are divisible by three, the retained spatial periods are
at least two, and the retained temporal period is even and at least two.
There are 80 independent nonroot site frames and 240 free fine links per
81-site cell. The frames are the original Haar variables after an exact
change of variables. They are not discarded. The four solved last links
and the internal tree have precisely their existing meanings.

Hold the coarse links equal to the identity. At fixed frames, the physical
hard-field density is exactly

\[
3^{-6V_c}\prod_p W_\beta(U_p)\operatorname{Pf}(CL_m(U)),
\qquad
L_m=D_m+Q_3^TQ_3,\quad D_m=m+(1-m)D,\quad 0\le m\le1.
\tag{1}
\]

The notation, positive orientation, complete spinors and thermal seam are
those of
[`original_collar_one_link_connected.md`](../overlap_adjoint_20261205/original_collar_one_link_connected.md),
sections 3--5. In these coordinates `Q_3` has its constant coefficients
`1/9`. Its full inverse `G_m=L_m^{-1}` satisfies `||G_m||<=156`.
The scalar in (1) is retained in the unnormalized blocked density; it
cancels only when (1) defines a conditional probability.

The original measure in (1) is independent of the nonroot site frames.
Gauge covariance conjugates `L_m` by the complete sitewise adjoint
rotation, which has determinant one and commutes with `C`. The Pfaffian
and every plaquette factor are invariant. Thus the frame variables are
independent normalized Haar variables outside this hard-field integral.
Fixed original fine-source rows rotate with these frames. This difference
between the density and its sources is essential in section 5.

## 2. Exact signed curl coercivity on every original free link

Use the real link logarithms `X_e` and oriented linear curl `B` of
[`running_local_wilson_law.md`](../overlap_adjoint_20261205/running_local_wilson_law.md).
Here `X_e` ranges over all 240 free links per cell and the entire
three-dimensional Lie algebra on each link. Fixed tree and solved links
have zero increments at the identity. The matrix `B` takes these increments
to all original elementary plaquette curls, with their original signs.
No color direction or hard link is removed.

For each free edge beginning at `r` in `{0,1,2}^4` in direction `mu`,
compare two positive path words. The first is the increasing-coordinate
tree word from the cell root to `r`, followed by this edge. If `r_mu<2`,
the second is the tree word to `r+e_mu`. If `r_mu=2`, the second is the
fixed straight three-edge coarse path in direction `mu`, followed by the
tree word in the next cell with local `mu` coordinate zero. All links of
the second word, and all but the last link of the first, are fixed links.

Transform the first word into the second by taking the required next
direction from its earliest remaining position and exchanging it with
the preceding direction until it is in place. Each adjacent exchange is
the signed boundary of one elementary plaquette. All plaquette basepoints
remain in the starting coarse cell. Cancelling the fixed edges therefore
expresses the original free `X_e` as the signed sum of the corresponding
full plaquette curls. This is a finite word identity, including crossing
edges. No inverse differential or gauge mode is assumed to exist.

The number of plaquettes in that row is exactly

\[
\begin{cases}
\displaystyle\sum_{\nu>\mu}r_\nu,&r_\mu<2,\\[4pt]
\displaystyle\sum_{\nu>\mu}r_\nu+3\sum_{\nu<\mu}r_\nu,&r_\mu=2.
\end{cases}
\tag{2}
\]

Rows of length zero are precisely the 80 tree and four solved edges.
The remaining 240 rows have length at most 18. Every nonzero coefficient
in a row is `+1` or `-1`. Apply Cauchy--Schwarz separately to each of
these exact row identities. The coefficient of a particular squared
plaquette curl is the sum of the lengths of all rows containing that
plaquette. The following exhaustive finite-cell calculation gives the
maximum of this weighted column sum. Each orientation has 81 possible
basepoints; zero columns are included in its maximum.

| Plaquette directions | Total incidences | Largest unweighted column | Largest length-weighted column | Sum of length-weighted columns |
|---|---:|---:|---:|---:|
| 1, 2 | 162 | 36 | 180 | 864 |
| 1, 3 | 162 | 24 | 168 | 1026 |
| 1, 4 | 162 | 20 | 192 | 1188 |
| 2, 3 | 162 | 12 | 84 | 1026 |
| 2, 4 | 162 | 8 | 84 | 1188 |
| 3, 4 | 162 | 4 | 36 | 1188 |

This is an exact finite certificate, not sampling. The adjacent checker
constructs every word, retains every signed plaquette, proves each of the
240 boundary identities as an identity of integer edge coefficients,
and computes the table. Translation of these identities covers every
coarse cell at every allowed cutoff. It additionally checks 3840 and
19440 wrapped edge identities on fine periods six and nine; the second
is a geometry check, not a claim of a permitted odd thermal period.

Since no plaquette basepoint leaves its starting cell, no additional
volume or intercell multiplicity is needed. The exact result is

\[
\boxed{\quad
\sum_{\text{all free }e}|X_e|^2
\le192\sum_{\text{all }p}|(BX)_p|^2.
\quad}\tag{3}
\]

This also holds for complex link tangents, with the usual Hermitian
norm. For the opposite bound, a face has at most four free edges and
every free edge occurs in six faces. Cauchy--Schwarz on each face gives

\[
\boxed{\quad
\frac1{192}1\ \le B^TB\le24\,1,
\qquad \|(B^TB)^{-1}\|\le192.
\quad}\tag{4}
\]

The inverse acts on all existing hard-link coordinates. Its positivity
retains cancellations between oppositely oriented incidences, which were
absent from the absolute one-link influence matrix. The lower limit
`71/30` for that other matrix is therefore fully compatible with (4).

The same full signed operator has an explicit local inverse. Equation
(4) gives the norm-convergent exact series

\[
(B^TB)^{-1}=\frac1{24}\sum_{n=0}^{\infty}
  \left(1-\frac{B^TB}{24}\right)^n,
\qquad
\left\|1-\frac{B^TB}{24}\right\|\le\frac{4607}{4608}.
\tag{4a}
\]

A factor in this series connects only identical links or links sharing
a plaquette. The fine graph distance between their basepoints is at
most two. Let the distance between two links mean the shortest periodic
fine graph distance between their basepoints. The entries with twice
the series index smaller than that distance vanish. Summing the remaining
geometric tail gives

\[
\left\|[(B^TB)^{-1}]_{ef}\right\|
\le192\left(\frac{4607}{4608}\right)^{\lceil\operatorname{dist}(e,f)/2\rceil}
\le192 e^{-\operatorname{dist}(e,f)/9216}.
\tag{4b}
\]

The norm is on the full three-color tangent block. There are at most
four free positive links at any basepoint. The periodic scalar lattice
sum is bounded by the infinite-lattice sum, by choosing shortest
coordinate representatives. Consequently every weighted row sum, with
weight equal to the exponential of the distance divided by 18432, is
at most

\[
768\left(\frac{1+e^{-1/18432}}{1-e^{-1/18432}}\right)^4.
\tag{4c}
\]

This is signed elliptic locality, with a cutoff-independent constant.
It bounds the covariance of the complete limiting Gaussian below;
it asserts no spectral gap for the nonlinear physical measure.

## 3. Actual joint hard-field covariance at fixed cutoff

In this section the cutoff is fixed before `beta` tends to infinity.
Let `E_hard` denote normalized expectation in (1) at fixed frames and
identity coarse links. Covariance is the bilinear covariance for two
possibly complex source coefficients; the variance statement uses a
coefficient and its complex conjugate.

For every pair of functions `f,g` smooth near the identity and bounded
on the original hard-link support,

\[
\boxed{\quad
\lim_{\beta\to\infty}\beta\,
\operatorname{Cov}_{\mathrm{hard}}(f,g)
=\bigl(\nabla f(1)\bigr)^T(B^TB)^{-1}\nabla g(1).
\quad}\tag{5}
\]

The gradient includes all free links and all three unit-sphere tangent
directions. In particular,

\[
\lim_{\beta\to\infty}\beta\,
\operatorname{Var}_{\mathrm{hard}}(f)
\le192\|\nabla f(1)\|^2.
\tag{6}
\]

Here is the full-measure argument. Divide the Wilson exponential by its
constant value at the identity, which only changes its conditional
normalizer. Its nonnegative action is the sum of
`1-Tr(U_p)/2`. It vanishes only when every plaquette is the identity.
The noncommutative versions of the path swaps in section 2 express each
free link as a product of conjugated plaquettes and fixed path products.
Consequently all free links are the identity at every zero of this
action. This is the unique minimum on the compact hard fiber.

At this minimum, the second variation of each original Wilson action is
exactly its full oriented Lie-algebra curl square. The Hessian of the
sum is therefore `B^TB` in all hard directions. By (4) it is strictly
positive. The original convolution factors and the complete lifted
Pfaffian are smooth and strictly positive in a neighborhood of the
minimum. The Haar Jacobian in link exponential coordinates is smooth
and strictly positive at the origin. The complete zero-extended amplitude is
bounded on the fixed compact fiber. No logarithmic collar derivative is
required to be bounded near its boundary.

Taylor's theorem and (4) give a fixed neighborhood in which the action
is at least the squared link-coordinate norm divided by 768. On its
compact complement the action has a strictly positive minimum. Rescale
every hard coordinate by `sqrt(beta)` solely inside the integral.
The density, its moments of every fixed degree, and the tested Taylor
remainders converge by dominated convergence. A dominating Gaussian
is the exponential of minus the squared rescaled coordinate norm
divided by 768. The compact complement vanishes faster than every
inverse integer power of `beta`, for this fixed cutoff.

The limiting joint law on **all** hard coordinates is thus the normalized
density

\[
\exp\left[-\frac12\sum_p|(BX)_p|^2\right]\prod_e dX_e.
\tag{7}
\]

Integration by parts in this finite positive Gaussian gives its full
covariance `(B^TB)^{-1}`. Applying first-order Taylor's theorem to
`f,g`, and retaining the subtraction of the two actual conditional
means, proves (5). Compactness of `0<=m<=1` and the first-lift inverse
bound allow uniformity in this mass interval at each fixed cutoff.
The neighborhood sizes and the bounds on the complement used in this
argument have not been proved uniform as the cutoff varies.

## 4. Complete source logarithm in the same limit

The complete source quadratic is the existing

\[
A_U=\frac32\chi^TC'D'_m\chi
 +\sqrt3\eta^TG_mQ_3^T\chi
 +\frac12\eta^TG_mC^{-1}\eta,
\qquad D'_m=1-Q_3G_mQ_3^T.
\tag{8}
\]

Every original fine source, retained field, mixed term and coincident
contact remains. Equation (5), applied coefficientwise in the entire
finite exterior algebra, gives the exact limit

\[
\boxed{\quad
\lim_{\beta\to\infty}\beta\left(
 \log\mathbb E_{\mathrm{hard}}e^{A_U}
 -\mathbb E_{\mathrm{hard}} A_U\right)
=\frac12\sum_{e,a;f,b}
 [(B^TB)^{-1}]_{e,a;f,b} 
 (\partial_{e,a}A)_1(\partial_{f,b}A)_1.
\quad}\tag{9}
\]

The indices `a,b` in (9) enumerate the three link tangent directions;
the original spinor indices remain inside the unaltered quadratic (8).
The symbol `1` on a derivative means that every hard link is the identity.
The expectation of `A_U-E_hard A_U` is exactly zero. Its second moment
has the limit (5), and its third and higher centered moments vanish
after multiplication by `beta`. At fixed cutoff this follows from the
same dominated moment estimates and Taylor remainders used above.
The finite nilpotent exponential and logarithm therefore give (9)
without a truncation of the original source polynomial. Its right
side is quartic; every higher coefficient in the rescaled difference
has zero limit. This does not set any such coefficient to zero at
finite coupling.

For any two fixed complete source rows `F_i,F_j`, use the simultaneous
hard-link gradient theorem in
[`overlap_complete_hard_gradient_20261212.md`](overlap_complete_hard_gradient_20261212.md),
equation (4). It and (6) give

\[
\lim_{\beta\to\infty}\beta\,
\operatorname{Var}_{\mathrm{hard}}\bigl((8)_{ij}\bigr)
\le192\cdot3072(1-m)^2 156^4
       \|F_i\|^2\|F_j\|^2.
\tag{10}
\]

Here `(8)_{ij}` means the contracted skew-matrix coefficient of (8),
as in the input source-gradient theorem. The product of constants
without `(1-m)^2` is exactly `349317894242304`. The upper bound has no
factor counting links or source rows. The **limit** is first at fixed
cutoff; (10) is not a uniform error estimate or a bound at a specified
finite coupling.

## 5. Exact frame covariance remains in the full source family

Let `E_frames` mean the original product Haar integral of all 80
nonroot frames per cell. The covariance under the full first fiber is
exactly

\[
\operatorname{Cov}_{\mathrm{full}}(f,g)
=\mathbb E_{\mathrm{frames}}
       \operatorname{Cov}_{\mathrm{hard}}(f,g)
 +\operatorname{Cov}_{\mathrm{frames}}
       (\mathbb E_{\mathrm{hard}}f,\mathbb E_{\mathrm{hard}}g).
\tag{11}
\]

The first term has the fixed-cutoff limit (5). The second need not
vanish. A complete original-law example can be evaluated exactly at
the admitted mass `m=1`, for every `beta>=0` and every coarse fiber
with positive weight. The original operator and its first-lift inverse
then satisfy

\[
D_1=1,\qquad
G_1=(1+Q_3^TQ_3)^{-1}=1-\frac12 Q_3^TQ_3,
\qquad D'_1=\frac12 1,
\qquad G_1Q_3^T=\frac12Q_3^T.
\tag{12}
\]

These are identities on the full fine and retained spinor spaces.
The fine-source diagonal at a site is `(161/162)C^{-1}`. Between
two distinct nonroot sites `x,y` of the same cell it is `-1/162`
times `C^{-1}` on spinor indices and the relative adjoint rotation
of their original frames on color indices. It is independent of
every hard link. The relative rotation is Haar distributed in
`SO(3)`. Its individual matrix entries have mean zero and the
product of two entries has expectation

\[
\mathbb E_{\mathrm{frames}}
  \left[(\operatorname{Ad}(h_x)^T\operatorname{Ad}(h_y))_{\alpha\beta}
        (\operatorname{Ad}(h_x)^T\operatorname{Ad}(h_y))_{\gamma\delta}\right]
=\frac13\delta_{\alpha\gamma}\delta_{\beta\delta}.
\tag{13}
\]

Here `alpha,beta,gamma,delta` are adjoint color indices of the unchanged
source rows; `h_x,h_y` are their original Haar site frames. Equation
(13) follows from left/right rotation invariance and the unit norm
of each column, without changing the Haar law.

Choose two orthonormal spinor test rows `s,t` paired to one by the
original skew form: `s^TC^{-1}t=1`. Read the coefficient of the four
ordered original fine-source tags

\[
 (x,s,\alpha),\quad(x,t,\alpha),\quad
 (y,s,\beta),\quad(y,t,\beta).
\tag{14}
\]

This reads a coefficient of the full polynomial (8); it does not
replace that polynomial or perform the final retained integration.
The two same-site quadratic coefficients are `161/162`. The cross
coefficients for the first and fourth and the second and third tags
are respectively `-1/162` and `+1/162` times the same relative-rotation
entry. The first/third and second/fourth coefficients are zero by
skewness of `C^{-1}` on the repeated spinor row. Consequently the
ordered connected quartic coefficient of the fully frame- and
hard-integrated logarithm is exactly

\[
\boxed{\quad
\left[\log\mathbb E_{\mathrm{full}}e^{A_U}\right]_{(14)}
=-\frac{1}{3\cdot162^2}
=-\frac1{78732},
\qquad m=1,\quad\beta\ge0.
\quad}\tag{15}
\]

The same-site disconnected product cancels in the logarithm. The
remaining pairing has the plus Pfaffian pairing sign and opposite
cross-coefficient signs, giving the minus sign in (15). Every original
gauge link and frame has been integrated; their density has not been
replaced. At this mass the hard-source gradient vanishes exactly,
in agreement with the factor `(1-m)^2` in (10).

Thus an inverse-coupling connected-source bound for the **whole**
unprocessed fine-source family cannot hold uniformly on the admitted
mass interval. It must either retain this exact frame integral in its
reference functional or keep the second term of (11). For coefficient
readings invariant under these frame rotations, that term may be
absent, but this observation cannot delete it from the complete
source polynomial.

There is no claim of a non-Gaussian physical theory at `m=1`.
After the required Berezin integration over **all** retained fields,
the fine-source covariance is

\[
G_1+G_1Q_3^T(D'_1)^{-1}Q_3G_1
=1-\frac12Q_3^TQ_3+\frac12Q_3^TQ_3=1.
\tag{16}
\]

The exact normalized blocking kernel therefore returns the original
local `D_1=1` Gaussian. Its mixed terms cancel the intermediate
frame contacts, including (15). Omitting those terms would destroy
this check.

## 6. Verification and the remaining estimate

Run from the repository root:

```sh
python -I -B n1/research/joint65_20261211/overlap_joint_covariance_20261212_check.py
```

The checker verifies four immutable input Git blobs, every signed
finite-cell filling, the two periodic-boundary replays, the full
integer incidence table, 90 exact first/second adjoint-rotation moment
identities, and nine complete ordered four-tag exterior-algebra
calculations of (15). The 24 proper signed-permutation rotations are
used only to check these first and second moments, whose equality
with Haar moments is proved by (13); they do not replace the original
measure or assert agreement of higher Haar moments. The checker also
verifies the all-81-site tensor identity and the complete retained
reintegration cancellation (16). It does not approximate the hard
gauge integral or numerically prove (5).

The remaining estimate is a bound for the original joint hard-field
law at finite coupling, uniform on the physical refining family,
together with exact control of the frame-generated source functional.
The support and unbounded collar logarithmic derivatives must be
handled in such a proof. The second-term covariance between charge
orbits is included in (5) only inside this fixed-frame, flat-coarse,
fixed-cutoff limit. Neither the physical massless normalization nor
the actual next-input criterion follows. No grade or score change,
and no C14--C18 or B08.5 completion, is requested.
