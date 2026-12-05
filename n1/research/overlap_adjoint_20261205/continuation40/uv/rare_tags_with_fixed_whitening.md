# Source-complete rare-coordinate tags without changing the whitening scale

Author: ChatGPT GPT-6 Astra Pro `/root/overlap_audit`.
Human operator: Li Botao (李博滔). Date: 5 December 2026, Asia/Shanghai.
Route: `adjoint_overlap`; input pins are those of
[real_compact_input_stability.md](real_compact_input_stability.md).
This is a new conditional C12 supplier on the actual compact input
domain. Full C12 scope, including any required exterior admission,
needs a distinct review and is not changed by this note.

## 1. Keep the original real gas fixed

Use the exact compact all-degree gas and its real-jet extension at
`1d383577891aae0fb515c86c5817da9657528b94`.
Keep its finite whitening polynomial `T_J`, ordinary good threshold
`r`, support exponent `s>0`, strict Gaussian precision margin
`lambda>0`, and complete retained/source radii fixed. Thus

\[
                 u=gT_J\phi                                      \tag{1}
\]

is the same exact change of actual independent hard-fiber coordinates.
In particular its residual quadratic `K_J` is neither truncated nor
expanded at a larger threshold. The distinction in this note is
between the already chosen ordinary bad sites `|phi_e|>r`, and a
second, rarer mark `|phi_e|>R`, where `R>=r` is variable.
For C11/C12 the declared physical good region is the *single*
region `|phi_e|<=R(g)` at every independent coordinate, with
`R(g)=delta/(gA)` as in Section 4. The fixed `r` partition is
only internal exact-gas bookkeeping. The full integral, its
restriction to that physical good region, and their exact
complement are estimated below by the same representation.

For each ordinary rough primitive with bad core `C` and complete
Gaussian support `X_C`, the existing proof retains every exact
short rough factor, Haar/collar zero, positive lifted Pfaffian,
coarse/source block and physical sign. Its absolute coefficient
integrand after the scalar positive-cut comparison is bounded by

\[
 e^{C_*|C|}\,(2\pi)^{-3|X_C|/2}
 e^{-\lambda\sum_{e\in X_C}|\phi_e|^2/2}\,d\phi_{X_C},
 \qquad |X_C|\le K_*|C|,                                     \tag{2}
\]

with every `e` in `C` still constrained by `|phi_e|>r`.
The Gaussian normalization loss, `p^(-|X_C|)`, shifted Haar bounds
and all finite-source coefficient costs have already been absorbed
in `C_*`, exactly as in Section 3 of the real-gas proof.
The same bound holds when the small additional complete interactions
in (2) of the stability note are present: their selected sup norms
stay outside (2). No conditional density is bounded at an arbitrary
pinched exterior.

## 2. An exact marked Gaussian inequality

Let `K` be any set of distinct rare marked sites inside `C`.
Split the positive exponent in (2) into three pieces. On the
simultaneous ordinary/rare event,

\[
\begin{aligned}
 \frac\lambda2\sum_{e\in X_C}|\phi_e|^2
 &=\frac\lambda4\sum_{e\in X_C}|\phi_e|^2
   +\frac\lambda8\sum_{e\in X_C}|\phi_e|^2
   +\frac\lambda8\sum_{e\in X_C}|\phi_e|^2\\
 &\ge\frac\lambda4\sum_{e\in X_C}|\phi_e|^2
       +\frac\lambda8 r^2|C|+\frac\lambda8 R^2|K| .            \tag{3}
\end{aligned}
\]

This does not double-count a demanded energy: each lower bound uses
a different positive share. Integrating the first term over all
`3|X_C|` real coordinates gives exactly `(2/lambda)^(3|X_C|/2)`.
Hence the whole marked rough activity satisfies

\[
 \|z_{C;K}\|
 \le
 \exp\!\left[
  \left(C_*+\frac{3K_*}{2}\log\frac2\lambda\right)|C|
       -\frac\lambda8 r^2|C|
       -\frac\lambda8 R^2|K|\right].                         \tag{4}
\]

If `lambda>2`, the exact Gaussian factor only improves the bound;
one may replace its logarithm by its positive part. Choose the
ordinary fixed `r` with the unused reserve needed for (4) at `K`
empty, and then freeze it. This is the same finite selection
allowed by the original gas construction, with a reduced precision
constant. For each fixed finite real-jet order the polynomial
moments caused by differentiated physical factors consume another
fixed precision share before (3); choose `lambda` to mean the
remaining uniform margin. Every coarse mark is then covered by the
same finite-order rule, without differentiating a cutoff indicator.

The crucial consequence is the factor

\[
                   e^{-\lambda R^2|K|/8} .                  \tag{5}
\]

Increasing `R` changes none of `J`, `r`, `K_J`, `s`, the source
radii or the old good/rough partition. There is therefore no term
`R^2 ||K_J||` in the good-atom smallness criterion.

## 3. Exact complete tag generating function

For finitely many selected original independent coordinates insert
ordinary commuting bookkeeping variables

\[
                \prod_e\{1+t_e\,1_{|\phi_e|>R}\}.             \tag{6}
\]

These are optional event marks on the original integral, not changes
of its measure. Their complete squarefree coefficient at `t_K`
is exactly the same original source polynomial with the event
`|phi_e|>R` for every `e` in `K`. The physical exterior algebra is
unchanged and still includes all retained and original source tags.
Every rare marked coordinate is an ordinary bad coordinate, so in
the existing expansion it belongs to exactly one rough core.
Put its tag on that primitive and keep all its original support.
This gives an exact expansion of (6), coefficient by coefficient.
Crucially these variables are *not* quotiented by `t_e^2=0`.
The input product is multilinear in them, but its connected
logarithm contains arbitrary powers, including repeated powers
of one event mark. All those powers are retained in the ordinary
convergent coefficient norm.

Assign the rare tags radius `exp(lambda R^2/16)`. Summing tag
subsets within a core in (4) costs at most

\[
 \sum_{K\subset C}e^{-\lambda R^2|K|/8}
                       e^{\lambda R^2|K|/16}
   =(1+e^{-\lambda R^2/16})^{|C|}\le 2^{|C|}.                \tag{7}
\]

Pay this last factor in the fixed ordinary rough margin. The rooted
animal sum, joining with all original good/long factors, and the
connected logarithm therefore converge with the same fixed
positive support and physical-source radii, uniformly in `R>=r`.
In particular the rooted norm of the connected tagged logarithm
with one specified rare mark is bounded by

\[
                     C e^{-\lambda R^2/16},                 \tag{8}
\]

and its full squarefree `t_K` coefficient by
`C_K exp(-lambda R^2 |K|/16)` in the corresponding rooted
connected norm; the combined positive tag radius in (7), rather
than an assertion of independence, controls their summed
combinatorics. Multiple roots have the standard connected-tree
attachments, already charged by the original support norm.

There is also a direct full-complement statement. Put all `t_e=0`
for the full integral and all `t_e=-1` for its actual restriction
to `|phi_e|<=R` at every site. Those substitutions are allowed by
the ordinary analytic tag radius in (7). On the real interpolation
`-1<=t_e<=0`, every event factor is nonnegative, and the strict
reference neighborhood remains of positive measure, so the scalar
branch is the same actual real positive branch. The common
reference factors, including every scalar prefactor, are identical
and cancel in the difference of logarithms. Every term of that
difference has positive total event-tag degree. Evaluating its
full coefficient norm at tag size one rather than its proved
radius therefore gives

\[
 \|\log Z_{\rm full}(\chi,\eta)
       -\log Z_{\rm GOOD}(\chi,\eta)\|_{\rm rooted}
          \le C e^{-\lambda R^2/16}.                         \tag{8a}
\]

The notation here denotes the actual two complete finite-fiber
generating polynomials before retained Berezin integration, with
their positive source-free *lifted* scalar bodies; it is not a
physical partition function after integrating `chi`. The scalar,
all retained degrees and every original-source coefficient are
included in (8a). The coefficient proof also controls all mixed
real coarse jets of the chosen fixed-coordinate rough split.
No truncated squarefree logarithm is evaluated at minus one.

This is an all-physical-Grassmann-degree statement. To recover a
particular ordered original word, extract its existing left-tag
coefficient with the original `(-1)^(n(n-1)/2)` conversion. To
recover an unconnected event numerator, multiply the tagged
logarithm back by the *same* untagged exponential; this preserves
all disconnected source factors. No full source density is divided
by its potentially zero coarse physical vacuum coefficient. The
only scalar normalization is the original positive lifted
conditional gauge normalization used by the source-complete gas.

## 4. Original-coordinate rough events and spatial combinatorics

Let `A` be the fixed absolute block-row sum bound of `T_J` in
the existing norm. If `|u_e|>delta` and every `phi_f` in that
finite whitening row obeyed `|phi_f|<=delta/(gA)`, (1) would give
`|u_e|<=delta`. Thus

\[
 1_{|u_e|>\delta}\le
 \sum_{f\in\operatorname{supp}(T_J)_{e,\cdot}}
                    1_{|\phi_f|>\delta/(gA)} .               \tag{9}
\]

The row has fixed finite radius and cardinality. For a prescribed
set of rough physical coordinates, a single rare coordinate may
witness several of them. The bounded incidence of the fixed
whitening graph permits a greedy disjoint subfamily of at least
the original cardinality divided by its fixed maximum overlap
degree. Apply (7) to that subfamily and pay the finite choices of
its witnesses. This gives precisely the finite spatial entropy
and support-enlargement costs required for rooted rough animals.
All of them are independent of `g`, volume and the step label.
Physical plaquette events have the same implication, with the
fixed finite word bound and the actual stationary reference
curvature included in `delta`. This is a relative fluctuation
event around the true constrained reference, not the obstructed
absolute native fine-link event of `C12_SHELL_AND_FLOW_OBSTRUCTION.md`.
Equation (9) is a fixed-real-base event comparison. It is not a
bound on derivatives of the discontinuous original-coordinate
indicator. When coarse jets of a rough decomposition are needed,
use the exact fixed-`phi` marked event (6); its threshold and
indicator are independent of the coarse parameter in the exact
integration coordinates, as in the original real-jet proof.

For fixed `delta>0` and `g` small enough that
`delta/(gA)>=r`, (8)--(9) give a complete rooted source-weighted
rough price

\[
               C\exp\!\left[-\frac{c\delta^2}{g^2}\right],    \tag{10}
\]

with `c>0` including the finite witness multiplicity. All allowed
rough and topological configurations in the original conditional
fiber remain in its exact integral. The estimate is not an
identification of that fiber with a smooth connected component.

## 5. Exact physical history and its actual source-norm price

The already proved overlap C10 reference is

\[
 d\gamma_0(\lambda)=2^{-6V}d\lambda\,e^{+\lambda^TC\lambda},
 \qquad \langle\lambda\lambda^T\rangle=-C^{-1}/2 .           \tag{11}
\]

It is stationary under the actual precision-three block. Its
complete conditional mean and covariance are exactly

\[
 Q^\dagger\chi/\sqrt3,\qquad
 -\left(\frac12 1-\frac16Q^\dagger Q\right)C^{-1}.          \tag{12}
\]

The full C10 coefficient norm at retained radius two therefore
contracts, because the factorial-free Pfaffian row estimate gives

\[
 \frac2{\sqrt3}+\frac1{\sqrt2}
 <\frac65+\frac34=\frac{39}{20}<2 .                          \tag{13}
\]

The two strict rational comparisons are `100<108` and `8<9`
after squaring positive numbers. Every existing original-source
tag keeps its original radius. The ordinary even event tags in
(6) are spectators of this fermion Gaussian and keep their
radius too. Product-Haar conditional integration has norm at
most one by the gauge supremum and its probability normalization.
Thus (13) applies to the *complete* physical relative density
with all event and source tags present, not just to a scalar or
a quadratic truncation.

At a finite number of actual steps insert (6) at each chosen
step into the exact physical Haar/Berezin integral, keeping its
step label. Coefficientwise Fubini and the normalized kernels
give exactly the same tagged integral whether one integrates
step by step or retains all intermediate scales first. The
cross-scale contacts are those already calculated in C06; in
particular their centered accumulated covariance is
`-c_b C^{-1}`, `c_b=(1-b^{-1})/2`, and no intermediate source
contact is discarded. Equation (13) applies successively to
every complete tagged coefficient. There is no additional
degree-dependent combinatorial source factor produced by this
history transport.

There is no hidden conversion from C10's projective row norm to
a volume-dependent canonical coefficient norm. If the gas is
implemented in canonical coordinate coefficients, the same
contraction follows directly. One fine coordinate has a
conditional mean row on exactly one coarse site. Its color row
has absolute sum at most `sqrt(3)`, the average coefficient is
`1/9`, and the physical mean has `1/sqrt(3)`. Its resulting
canonical row sum is therefore at most `1/9`. The covariance
compression still has operator norm at most `1/2`, so the same
factorial-free minor argument on coordinate rows bounds each
degree by the row-size product with

\[
       \frac29+\frac1{\sqrt2}
              <\frac29+\frac34=\frac{35}{36}<2 .            \tag{13a}
\]

Thus the canonical radius-two coefficient norm contracts too,
without a factor depending on support size, degree or volume.
The original source radii remain fixed in either norm. One may
therefore use the actual representation of the existing gas;
no unproved norm equivalence is needed.

For rooted *spatial* budgets, map a connected fine support to
the coarse cells it meets, retaining every original tag label.
The image is connected and contains no more vertices. All
averaging paths and the conditional covariance remain within
their actual factor-three cells. Thus the same support exponent
is allowed. A fixed coarse root has 81 possible fine roots;
the rooted coefficient price of this exact transport is at
most 81 per step. This is a spatial counting price, independent
of fermion degree. If a change of the connected interaction is
read after the scalar logarithm, its one-step marked cluster
bound has an additional uniform constant fixed by the strict
primitive reserve: insert one marked primitive, sum its rooted
tree attachments using (4) of the stability note, and integrate
the marked derivative from zero to one. Call this fixed finite
constant `C` as in (8a). Transport of a marked connected defect
through `j` admitted steps is consequently bounded by
`(81 max(1,C))^j` times its original rooted coefficient price.
This is derived from the actual map and the actual strict
input domain, not an assumed unspecified source weight.

Every extensive scalar reference is kept separately. If `k_j`
is a chosen envelope coefficient per current cell and `delta_j`
is the nonnegative bound for the actual scalar extraction and
reference reattachment at that step, the exact envelope ledger is

\[
 k_{j+1}=81 k_j+\delta_j,\qquad
 k_J=81^J k_0+\sum_{j=0}^{J-1}81^{J-1-j}\delta_j .            \tag{14}
\]

This records, rather than cancels, the full C10 volume price.
Its corresponding signed scalar extraction is retained exactly
in the physical density. Neither (13) nor (14) proves uniform
normalized *physical* correlations after final retained
Berezin integration. That remains C18 and the massless-source
obligation C14.

For a fixed external physical family, all physical spacing
powers were already placed in its original rows. A sampled
spinor row has exactly

\[
 \|a^{5/2}f(ax)\|_{\ell^2}
       =a^{1/2}\left(a^4\sum_x|f(ax)|^2\right)^{1/2}.        \tag{15}
\]

Original spectators are not rescaled again during conditional
transport. An insertion introduced at an intermediate scale
uses its exact physical row and its declared radius at that
scale. Any comparison that fixes physical source radii across
an unbounded range of degrees must explicitly transport those
radii; no single degree-independent scaling exponent is
invented. Within the complete dimensionless coefficient norm
at admitted inputs, (13) is the all-degree source bound and
the only derived repeated rooted price is the one above.

## 6. Explicit scale accumulation and its hypotheses

Suppose the actual inputs at steps `j=0,1,...` satisfy the uniform
domain of the stability note, and suppose their actual couplings
obey the stated sufficient schedule

\[
                g_j^2\le\frac{\kappa}{j+j_0}.                \tag{16}
\]

Here `j` is ultraviolet depth measured from the fixed retained
physical scale, so a defect introduced at depth `j` crosses
`j` physical blocks. This is a hypothesis about a potential
physical induction, not a solution of its running-coupling
equation. Section 5 gives the actual all-degree source-history
price with `M=1` and `omega=log(81 max(1,C))` in its complete
dimensionless rooted norm. For an additional specified physical
row comparison its exact known factor can be included in
`M exp(omega j)`; it must be derived from those rows, not from
an assertion uniform in unbounded physical degree. Require
`c delta^2/kappa>omega`.
Then (10) has the exact geometric total

\[
 \sum_{j=0}^{\infty} MC e^{\omega j-c\delta^2/g_j^2}
 \le
 \frac{MC\,e^{-c\delta^2 j_0/\kappa}}
             {1-e^{\omega-c\delta^2/\kappa}} .              \tag{17}
\]

The source price must be the price of the *same* complete source
transport used in the actual history. For a fixed physical word
its exact powers of spacing can be inserted into `omega`; for
an all-degree generating norm those powers must instead be paid
by its transported radii. An arbitrary uniform `omega` for
unbounded physical degree is not asserted.

Joint rare tags at multiple admitted steps may be retained with
their full history labels before the connected logarithm. The
product of the corresponding geometric majorants bounds their
sum; it does not assert stochastic independence of histories.
The identities are exact at every finite sequence of admitted
inputs. Proving that the actual generated inputs stay admitted,
that (16) follows from fixed physical renormalization data, and
that all needed physical source radii obey their declared price
remains C15--C18.

## 7. What has and has not been supplied

The new supplier is a fixed-radius, all-Grassmann-degree,
coarse-jet-compatible rare-event estimate and its explicit
scale summation, with the full physical scalar and source law.
It avoids the false inference that local unconditioned tails
give uniform conditional tails on every pinched exterior.

The sufficient domain is the same actual intrinsic weak coarse
domain as the real compact integration theorem. No assertion is
made that the original full coarse pushforward is supported in,
or typically lies in, that domain. If literal C12 is interpreted
to require such exterior admission rather than estimates on
the same declared C11 inputs, that additional obligation remains
open and this note earns only partial credit. This scope question
must be resolved by the unchanged criterion and distinct review,
not by choosing an interpretation to reach a target score.
