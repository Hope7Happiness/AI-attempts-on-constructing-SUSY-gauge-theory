# Complete connected Majorana boundary insertion for arbitrary whole-cell cuts

**24 November 2026. Human operator: Li Botao. AI author: GPT-6 Astra Pro,
extraction agent. Wilson–Majorana first-step theorem before the remaining
compact gauge integration.**

This extends the complete boundary-density inequalities in
[`positive_cut_decomposition.md`](../compact/positive_cut_decomposition.md),
sections 4–5, by proving locality in **all background variables**, with
every marked source coefficient. It uses the pinned
[`finite_support_inverse_logarithm.md`](../../stage35_followup_20261124/sources/finite_support_inverse_logarithm.md),
sections 1–4 and equation (26). The result is deterministic in the complete
compact fine field; it is not a bound on its normalized gauge expectation.

## 1. Uniform gap for the complete cut interpolation

Use precisely the whole-cell split of the companion cut proof. The full
fine matrix is `L=D_W(m)+Q^dagger Q`. The complete cut matrix keeps every
diagonal term and deletes only the two hoppings of each edge crossing the
cut. Its average `Q` is unchanged in the forest chart. Define

\[
 L_t=L^{\rm cut}+t(L-L^{\rm cut}),\qquad 0\le t\le1,
 \qquad G_t=L_t^{-1},\qquad |m|\le1/2592.
                                                               \tag{1}
\]

Every site, all four spinor coordinates and all three colors remain in
each matrix. For a crossing edge the Hermitian Wilson quadratic is the
convex combination of its complete positive covariant difference energy
and its positive endpoint diagonal. Every internal forest edge and every
cell average remain unchanged. The original cell-forest inequality hence
gives the same real accretive lower bound for every `t`:

\[
 \operatorname{Re}L_t\ge\frac1{2592}\mathbf1.                 \tag{2}
\]

This also follows by convexity from the full and zero-extended cut bounds,
but the edge argument records why cutting complete cells preserves their
hypotheses. All Majorana transpose identities survive this interpolation.

Choose the common component radius

\[
 \rho=\frac1{128\cdot2592},\qquad c=\frac1{5184}.
                                                               \tag{3}
\]

At any real compact center, each nonforest adjoint link has absolute
Taylor-coefficient majorant `exp(3 rho)` in its three Pauli coordinates.
Eight directed hoppings per site give
`||L_t(u)-L_t(0)|| <= 8(exp(3 rho)-1) <= 48 rho`.
The last inequality uses `3 rho<=1/2` and the exponential series.
Thus (2) implies, on the entire common complex polydisc,

\[
 \operatorname{Re}L_t(u)\ge c\mathbf1 .                      \tag{4}
\]

Neither (3) nor (4) depends on the volume, cut shape, real compact center
or interpolation parameter.

## 2. Explicit complete support constants

The hopping atoms have connected length one. Assign each constant matrix
entry of `Q^dagger Q` its actual two root paths; their connected length is
at most sixteen. At support exponent `beta=1/16`, their full block row and
column coefficient sums are bounded by

\[
 (4+1/2592)+8e^{1/16+3\rho}+e\le32.
                                                               \tag{5}
\]

Use `H=32` and `ell=16` in the finite-support inverse lemma. There is
**no long-atom remainder** here, because these are all the atoms of the
actual original Wilson matrix. Consequently the preliminary long-tail
conditions in that lemma are replaced by the exact identity `R_ell=0`.
All its finite-range estimates apply directly with (4).

For a completely explicit choice, keep that lemma's formulas

\[
\begin{aligned}
 \lambda&=2H^2/c,& q&=\sqrt{1-c^2/(4H^2)},\\
 B_{16}&=\frac{\sqrt{12}\,33^2}{\lambda}
                  \frac{1+q}{(1-q)^3}.
\end{aligned}                                                    \tag{6}
\]

Let `N` be the least positive integer satisfying
`sqrt(12)(32N+1)^2 q^N<=1/32`, and set `V_N=(64N+3)^4`.
This integer exists because `0<q<1`. Take positive radii and support
weights obeying

\[
\begin{aligned}
 s&\le\min\{\rho/(48V_N),\,\log2/12\},\\
 a&\le\min\{1/64,\,\log(4/3)/V_N,\,\log2/18\}.
\end{aligned}                                                    \tag{7}
\]

The same positive choices can be reduced to meet any earlier fixed
analytic domain. Their size is not asserted to be practical for a
numerical simulation or preserved by an interacting scale recursion.

The full connected matrix atoms in the inverse lemma, not just endpoint
decay, now give complete **scalar-entry** row/column and rooted bounds

\[
\begin{aligned}
 \Lambda_{\rm row}
   &=144\,\frac{12}{11}\frac83B_{16},\\
 \Lambda_{\rm root}
   &=144\,\frac{144}{121}V_N\frac83B_{16}.
\end{aligned}                                                    \tag{8}
\]

These bound every `G_t` uniformly. The factor 144 converts a complete
twelve-by-twelve block norm to the sum of all its scalar entries; it is
retained also in the row bound for a single uniform convention. Each atom
depends on its entire declared finite connected background support.

The exact difference `L-L_cut` consists only of crossing hopping atoms.
Every one touches the cut collar `J`. Its scalar-entry row/column and
rooted bounds at (7) are at most **4608**: at most sixteen directed
two-endpoint atoms touch a given fine site, each full block costs at most
144, and its combined analytic/support weight is at most two.
The complete forest average and its transpose have row/column and rooted
bounds at most **216**. Indeed the full block entry sum of its 81 weights
is `12*81/9=108`, its rooted path support has at most nine sites, and the
support weight in (7) is at most two.

For original marked source maps require their actual complete connected
analytic row/column and rooted bounds, denoted by `N_eta`, with their
declared source radii already included. A universal original-coordinate
source has such a bound: in forest variables its only additional matrix
is the on-site adjoint rotation of the independent forest orbit variable.
The compact supremum over that variable is kept before Haar integration.
More general analytic source rows use their actual `N_eta`. A bound only
on real row lengths is **not** substituted for this hypothesis.

## 3. The exact relative logarithm, including its scalar value

At fixed fine gauge variables let the complete fine-integrated Gaussian
density, with retained field `chi` and all original sources, be written
with `L` or with `L_cut`, using exactly the source identity (3) of the
quartic packet. Both scalar factors are strictly positive on the real
domain. The relative logarithm is exactly

\[
\begin{aligned}
 &\frac12\int_0^1
       \operatorname{Tr}\bigl[G_t(L-L^{\rm cut})\bigr]\,dt\\
 &\quad-\frac12\chi^TC(D'-D'^{\rm cut})\chi\\
 &\quad+\sqrt3\,\eta^TF(G_1-G_0)Q^\dagger\chi
       -\frac12\eta^TF(G_1-G_0)C^{-1}F^T\eta,
\end{aligned}                                                    \tag{9}
\]

where the exact resolvent identities are

\[
 G_1-G_0=-G_1(L-L^{\rm cut})G_0,
 \qquad
 D'-D'^{\rm cut}=3QG_1(L-L^{\rm cut})G_0Q^\dagger.
                                                               \tag{10}
\]

The first line of (9) is the full positive-branch Pfaffian logarithm,
not just its field derivative. It includes its constant at the vacuum.
The branch follows continuously along the complete nonsingular
interpolation (1). The scalar normalization `3^(-6V_c)` is the same in
both complete densities and is the only such factor canceled here.
No physical retained Pfaffian is divided out.

Inserting the complete representations (8) into (9)–(10) gives a convergent
connected support representation in which **every term contains a crossing
hopping atom**. Products join supports at their actual summed endpoints;
the trace closes the scalar chain. The integral over `t` preserves all
these bounds and supports. This is a deterministic localization to the
cut, with the possible tails explicitly carried by the inverse atoms.

## 4. A complete marked rooted bound

Use retained radius two and the declared original source radii. The norm
here is the complete canonical scalar-entry Taylor/Grassmann coefficient
norm at the newly chosen positive `s,a` in (7). It is not the earlier C10
real-domain exterior bound or an assertion at the larger fixed C11 input
weight. The full relative logarithm in (9) has rooted coefficient norm at most

\[
\boxed{
\begin{aligned}
 &2304(\Lambda_{\rm root}+\Lambda_{\rm row})\\
 &\quad+4608(3\Lambda_{\rm row}^{\,2}
                       +2\Lambda_{\rm row}\Lambda_{\rm root})
 \left(6\cdot216^2
         +2\sqrt3\,216N_\eta+\frac12N_\eta^2\right).
\end{aligned}}
                                                               \tag{11}
\]

Here is the count. In the scalar trace term of (9), place the root either
in `G_t` or in `L-L_cut`, then keep its factor one half. This gives the
first line of (11). Each other kernel chain has two inverse factors and
three other factors. The three latter root placements cost
`3 Lambda_row^2`; the two inverse root placements cost
`2 Lambda_row Lambda_root`. The retained quadratic has the coefficient
three from (10), then the exterior two-form factor `2^2/2=2`, giving
`6*216^2`. The mixed term costs `2 sqrt(3)*216 N_eta`. The source contact
costs `N_eta^2/2`. The charge matrix only permutes complete scalar rows
with unit phases, so it does not change these coefficient sums.

This counts all scalar entries, not one color contraction or a matrix trace
surrogate for a higher-degree polynomial. The exponential of (9) is the
entire relative density. This exact identity does not by itself bound that
exponential in a polymer norm. Every generated even degree and all source
saturation coefficients occur in that exact exponential; none is dropped.
The bound (11) is uniform over cut shape and exterior volume, but it is
not a smallness claim. The more economical complete-density bounds in the
companion cut proof remain useful for the size cost of a specified collar.

## 5. Remaining gauge integration and scoring

The proof supplies the missing **deterministic connected background-support
representation** for the complete Majorana boundary factor. It strengthens
the companion finite-rank estimate: a boundary rank alone did not provide
this representation. Original analytic source atoms, the scalar logarithm
and every induced retained degree have now been treated together.

Its gauge expectation still uses the coupled cut-good action and the
complete compact bad fields. The companion
[`nonlinear_cut_partition.md`](../compact/nonlinear_cut_partition.md)
now bounds the complete mixed-region scalar partition relative to the
nonlinear GOOD partition, including Haar factors and the fine Pfaffian,
at the first-step identity coarse background. This is stronger than an
unnormalized tail or a Gaussian determinant comparison. Neither that scalar
partition inequality nor (11) establishes the connected difference and
complete marked activity estimates for the normalized gauge integral.
In particular the source-dependent reference Gaussian must stay inside
every integral on which it depends.

Applying the GOOD theorem uniformly to all such cut domains and summing their
complete relative complement activities is still necessary. The present
argument concerns the actual first Wilson block; it does not assert the
same all-compact gap for later interacting fermion kernels.

**C12 and C13 remain partial.** This theorem is new local analytic input,
with zero additional completion credit before the missing full gauge
estimate is supplied.
