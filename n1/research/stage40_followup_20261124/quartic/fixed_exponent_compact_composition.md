# Fixed-exponent compact atoms after a variable finite whitening

24 November 2026. GPT-6 Astra Pro, response-pair research agent.
Human operator: Li Botao. Task 27. **Reviewed compact composition lemma.**
See the separately attributed
[compact composition review](../compact/fixed_exponent_composition_independent_review.md).

The support of a compact atom after a degree-\(N\) finite whitening
cannot simply be enlarged by a whole radius-\(NR_0\) ball when \(N\)
will tend to infinity: the resulting support weight is not uniform.
This note gives an exact alternative on the complete original compact
domain. It concerns fine-field and marked-source support at a fixed real
coarse background. Connected dependence on the coarse background remains
a separate hypothesis; it is not deduced from a matrix decay estimate.

## 1. Input norm, and the unchanged compact domain

Use \(T_N,B_T,B_R,A,\epsilon_N,\eta,q,R_0,\rho\) from
[the finite whitening proof](finite_range_whitening_and_actual_law.md).
In particular \(A=2B_R\), \(\rho=1/1920\), and
\[
 \|T_N^{-1}\|_\eta\le A
 \quad\hbox{when }B_R\epsilon_N\le\tfrac12.
\]
All matrix blocks below act on the complete three real gauge coordinates
of a nonforest link.

Let \(F=\sum_YF_Y\) be a scalar or an even exterior-algebra-valued compact
atom family from
[the full compact theorem](../compact/global_compact_inverse_logarithm.md)
and [its complete source version](../compact/global_compact_sources_and_surgery.md).
The declared fine support \(Y\) is connected and contains every actual
field and source endpoint. At a positive additive-coordinate radius \(s\),
write its compact coefficient norm as \(M_Y\). Thus, with the complete
retained/source radii already included,
\[
 \sup_z\sum_{Y\ni z}e^{a|Y|}M_Y\le J_F.                     \tag{1}
\]
For the scalar fine logarithm take \(J_F=J\). For the retained quadratic
at retained radius exactly two take \(J_F=J_\chi\). No Grassmann degree
or source endpoint is removed.

The norm \(M_Y\) is a supremum over the real compact center of the
complete Taylor coefficient sum. We will not exchange that supremum
with the sum over Taylor monomials. Instead, the elementary individual
Cauchy bound, at the radius \(s\), will be used and its dimension cost
will be paid by a part of \(a|Y|\).

Every nonforest principal coordinate obeys \(|u_e|\le2\pi\), whereas
\(|v_e|\le\sqrt3\rho\). Since
\(\phi=T_N^{-1}(u-v)/g\), every link in the exact transformed compact
domain satisfies
\[
 |\phi_e|\le\frac{A(2\pi+\sqrt3\rho)}g.
\]
There are 244 such links per cell. Set the fixed positive number
\[
 R=\sqrt{244}\,A(2\pi+\sqrt3\rho).                          \tag{2}
\]
The complete 732-dimensional cell vector then satisfies
\(|\phi_x|\le R/g\), everywhere on the full hard domain.

For a cell vector and any \(t>0\), define the bounded auxiliary function
\[
 \xi_t(\phi_x)=
 \begin{cases}
 \phi_x,&|\phi_x|\le t,\\[1mm]
 \displaystyle\frac{2t}{t+|\phi_x|}\phi_x,&|\phi_x|>t.
 \end{cases}                                               \tag{3}
\]
It is real, vanishes at zero, and has norm at most \(2t\). It equals
the original variable throughout the ball of radius \(t\). In
particular, \(\xi_{R/g}(\phi)=\phi\) on the full exact hard domain.
Equation (3) is a bounded auxiliary extension for estimates; the
physical coordinates and every hard factor remain present. It is not
an idempotent map or a projection.

## 2. A fixed center range, selected before the varying degree

For a positive number \(t\), use the elementary four-dimensional sum
\[
 S_t=\left(\frac{1+e^{-t}}{1-e^{-t}}\right)^4
       =\sum_{z\in\mathbb Z^4}e^{-t|z|_1}.
\]
Choose once
\[
 \beta_0=\min\{\eta/4,a/4,1/4\},\qquad
 K_0=5184e^{\beta_0}S_{\eta/2}^{\,2}.                       \tag{4}
\]
Choose the least integer \(N_0\ge \lceil8/(-\log q)\rceil\)
satisfying
\[
 \begin{split}
 B_R\epsilon_{N_0}&\le\tfrac12,\\
 \frac{2R}{s}e^{\beta_0}\epsilon_{N_0}
                         &\le\min\{1/4,a/192\},\\
 \frac{12R}{s}K_0\epsilon_{N_0}&\le1.
 \end{split}                                               \tag{5}
\]
This choice exists because \(\epsilon_N\) is a fourth-degree polynomial
times \(q^{(N+1)/2}\). For this range of integers it is nonincreasing:
\[
 \frac{\epsilon_{N+1}}{\epsilon_N}
 =\left(1+\frac1{N+2}\right)^4q^{1/2}
 \le \exp\left[\frac4{N+2}+\tfrac12\log q\right]\le1.
\]
Consequently the inverse estimate in section 1 holds for every
\(N\ge N_0\).

Set, once and independently of the later degree,
\[
 v_0=(2N_0R_0+5)^4,\qquad
 0<b\le\min\{\beta_0,a/(8v_0)\},\qquad
 C_{\rm comp}=81v_0+1.                                    \tag{6}
\]
The cell support obtained by enlarging the image of \(Y\) by radius
\(N_0R_0+2\) is connected and has at most \(v_0|Y|\) cells.
A fixed cell lies in such an enlargement only if \(Y\) contains one
of at most \(81v_0\) fine sites.

Write \(E_N=T_N-T_{N_0}\). The positive-coefficient series estimate
used for the whitening remainder, applied directly to the partial
tail \(N_0<n\le N\), gives
\[
 \|E_N\|_\eta\le\epsilon_{N_0}.                             \tag{7}
\]
This does not use an operator ordering to infer an entrywise bound.
It sums the same absolute block majorants as the full tail estimate.

For every real cell configuration define the real additive center and
its additive tail by
\[
 u^{(0)}=v+gT_{N_0}\xi_{R/g}(\phi),\qquad
 z=gE_N\xi_{R/g}(\phi).                                    \tag{8}
\]
The center may be nonprincipal. The compact atom theorem explicitly
allows additive complex perturbations about every real Pauli vector:
the Duhamel formula uses unitary real transports and never differentiates
a principal logarithm. Thus (8) is an allowed center for its Cauchy
estimate. Its entire dependence on \(\phi\) has the fixed enlarged
support in (6).

## 3. Actual path supports for every tail insertion

For each ordered pair of fine link-graph sites \(e,i\), fix one
shortest link-graph path, and declare its image in the cell graph.
The link metric is the one fixed in the finite whitening proof. This
path has at most \(d(e,i)+1\) cells; its union with the center support
is connected when it is used for an insertion at \(e\).

For a given output coordinate at \(e\), the term
\[
             g(E_N)_{ei}\xi_{R/g}(\phi)_i
\]
has supremum norm at most \(2R\|(E_N)_{ei}\|\). Its whole coefficient,
including its possible dependence on one 732-vector through (3), is
kept as a function on the cell of \(i\). Hence its path-weighted
substitution norm, divided by the Taylor radius, is at most
\[
 t=\frac{2R}{s}e^{\beta_0}\epsilon_{N_0}
                                  \le\min\{1/4,a/192\}.     \tag{9}
\]
The use of a block norm here pays the three input coordinates:
one component of a matrix times a vector is bounded by the matrix
operator norm times the complete vector norm.

There is also a rooted bound for a root on an inserted path. A cell
contains at most \(81\cdot4=324\) sites of the full fine link graph.
If a shortest path passes through a graph site \(k\), then
\(d(e,i)=d(e,k)+d(k,i)\). The ball/counting estimate gives
\(\sum_e e^{-t d(e,k)}\le4S_t\). Therefore, uniformly in the torus
and \(N\),
\[
 \begin{split}
 &\sup_x\sum_{\substack{e,i\\
          \text{declared path }e\to i\text{ contains cell }x}}
 e^{b(d(e,i)+1)}\|(E_N)_{ei}\|\\
 &\hspace{22mm}\le
 324\epsilon_{N_0}e^{\beta_0}(4S_{\eta/2})^2
                       =K_0\epsilon_{N_0}.                 \tag{10}
 \end{split}
\]
If a path visits the chosen cell repeatedly this only overcounts it.
Shortest paths and the cover bound also work on the smallest periodic
quotients; no lower bound on a torus period is needed.

## 4. Complete Taylor and root sums

An atom supported in \(Y\) depends on at most \(4|Y|\) positively
oriented link variables, with three coordinates each. Put
\(D_Y\le12|Y|\) for this coordinate count only in this calculation.
At the real center (8), Cauchy's bound for each multi-index \(\alpha\)
is
\[
 \|[z^\alpha]F_Y(u^{(0)}+z)\|
                                  \le M_Ys^{-|\alpha|}.
\]
The center may depend on \(\phi\), but this bound is uniform over all
such real centers. Expanding each tail insertion as in section 3
therefore gives a sum of atoms, each with its fixed center support
and all its inserted paths. Its complete weighted coefficient sum is
bounded by
\[
 M_Ye^{bv_0|Y|}
       \sum_{\alpha\in\mathbb N^{D_Y}}t^{|\alpha|}
 =M_Ye^{bv_0|Y|}(1-t)^{-D_Y}
 \le M_Ye^{(a/8+a/8)|Y|}.                                 \tag{11}
\]
The last step uses \(-\log(1-t)\le2t\), (6), and (9).
All Taylor degrees, complete matrix blocks, and exterior coefficients
are summed; this is not a finite-degree expansion.

A root on the fixed center support costs \(81v_0\) times (1).
For a root on a tail path, tag one Taylor occurrence. For any one
original coordinate the remaining complete geometric series is
\[
 \sum_{\alpha}\alpha_j t^{|\alpha|-1}
                  =(1-t)^{-D_Y-1}
                  \le2e^{a|Y|/8}.
\]
There are three possible original coordinates at a link. Equation
(10) and the factor \(2R/s\) then bound all such root placements by
\[
 \frac{12R}{s}K_0\epsilon_{N_0}\,J_F\le J_F.                \tag{12}
\]
At this step the sum over atoms containing the original link is
bounded by (1) at its initial fine site. No factor proportional to
the number of all lattice sites occurs.

More explicitly, if the resulting atom is denoted by its new support
and its original label \(Y\), the entire construction proves
\[
 \boxed{\quad
 \sup_x\sum_{\substack{\text{resulting atoms}\\x\in\text{support}}}
  e^{b|\text{support}|+a|Y|/2}
          \|\text{atom}\|
                  \le C_{\rm comp}J_F .\quad}              \tag{13}
\]
The extra \(a|Y|/2\) is legitimate because the two costs in (11)
use only \(a|Y|/4\); even after that extra weight a positive reserve
of \(a|Y|/4\) remains. Equation (12) has the same reserve.

## 5. Exactness, vacuum subtraction, and source consequences

For every real \(\phi\), the series just constructed equals
\[
                    F\bigl(v+gT_N\xi_{R/g}(\phi)\bigr).
                                                                  \tag{14}
\]
It equals the original \(F(v+gT_N\phi)\) everywhere on the complete
principal-coordinate hard domain, by (2)–(3). Every original Haar
factor and every principal-coordinate indicator remains in the
integral. Thus using (14) as a bounded extension away from that
domain is an exact identity for the actual compact integral.

Subtracting \(F_Y(v)\) from each original atom is also exact, with its
full scalar or source value retained in the external reference.
The difference has the corresponding bound \(2C_{\rm comp}J_F\).
In particular the complete family with original labels \(|Y|>L\)
satisfies
\[
 \boxed{\quad
 \|\text{long difference}\|_{b,\mathrm{root}}
        \le2C_{\rm comp}J_F e^{-aL/2}.\quad}                \tag{15}
\]
For a small potential family, passage to its full Mayer factors costs
at most a factor two, under the usual stated bound on that potential.
The exponent \(b\), the coefficient factor \(C_{\rm comp}\), and the
source radii in (13)–(15) are independent of the varying degree \(N\).

Apply the lemma to the complete scalar fine-Pfaffian logarithm, the
retained quadratic at radius two, every canonical source/contact term,
and any stipulated complete even input with the compact norm (1).
The original nonroot Haar rotations remain in their declared supports.
Their compact supremum and all source generator radii are taken before
their actual Haar integration. The \(\chi\)-only value at \(v\) may
be an external Gaussian; orbit-dependent original-source values remain
inside the joint product integral. No coarse physical Pfaffian is
discarded by this coefficient statement.

The new conclusion is a fixed-support-exponent extension for every
finite \(N\ge N_0\), exact on the full compact domain. It is not a
claim that the later interacting blocked operator has the compact
gap or coefficient hypotheses (1), and it is not yet a proof of
connected coarse-background coefficients for \(v\) and \(T_N\).
