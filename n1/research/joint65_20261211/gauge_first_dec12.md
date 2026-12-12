# Integrating the compact gauge fiber with every Majorana coordinate still present

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C15 with C14 and C18 interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **de23034a2fc588a3162b9f4f00da24f0eed106bc**.

## 1. Exact output before the fine Berezin integral

Use [the full hard fiber](hard_fiber_dec12.md) at **each fixed**
$b=3^j$, $j\ge1$, with the periods, frames, action, Haar convention,
stationary center $v^*$ and positive decomposition there. Write $U_*$
for the stationary field in that frame. Use small terminal plaquette
chord, with the cap fixed independently of $g$ and volume. Take
$|m|\le1/2592$ on Wilson, $0\le m\le1$ on overlap. There is a
further Wilson restriction when an inverse is used in the subsequent
Berezin integral.

Denote the complete fine and terminal fields by $\lambda,\chi_b$.
With $s=-1$ for Wilson, $s=1$ for overlap, and $C$ the respective
charge on the displayed space, put

$$
 \begin{aligned}
 {\cal A}(U)&=\frac{s}{2}\lambda^T C D_m(U)\lambda\\
 &\quad+\frac{s}{2c_b}
 (\chi_b-b^{-1/2}Q_b(U)\lambda)^T C
 (\chi_b-b^{-1/2}Q_b(U)\lambda),\qquad c_b=\frac{1-b^{-1}}2 .
 \end{aligned}                                                       \tag{1}
$$

Here $D_m=D_W(m)$ or $m+(1-m)D$ with the original half-overlap.
$Q_b$ is the actual ordered product of ternary coisometries in the
chosen coordinates. Keep the left source $\eta^TF_\omega(U)\lambda$,
where $\omega$ denotes all root-fixed frames. Include full local
rows, with fixed finite number and range per root, uniformly bounded
word lengths, numbers of terms and coefficients in lattice units,
independent of $g$.
Finite products, finite linear combinations and fixed stencils of
links and inverse links are allowed. More generally the same estimates
apply to bounded finite local functions with the derivative bounds
of §2 and to even polynomials of bounded local degree carrying at
least one source mark. A physical prefactor goes into the row cost
or equivalently into its test radius. No claim of a fixed physical
radius for singular prefactors is made. The coefficient identities
hold for general integrable insertions without the norm assertion.

Let $\rho$ denote the integral of the gauge weight times
$c_b^{6V_b}\exp[{\cal A}(U)+\eta^TF_\omega(U)\lambda]$ over the
whole original hard fiber including its frames. For
$N_f=3(b^4-1)V_b$ free links and $V=b^4 V_b$ fine sites define the
explicit scalar

$$
 \begin{aligned}
 {\cal N}_*={}&c_b^{6V_b}(2\pi g^2)^{3N_f/2}
   e^{-S_B(v^*)/g^2}
   \frac{\prod_{e\ {\rm free}}J(v_e^*)}{\sqrt{\det B_f}}\\
 &{}\times
 \begin{cases}
  1 &\text{Wilson},\\
  e^{6\beta V}\prod_{p\ {\rm fine}}w(P_p(U_*))&\text{overlap}.
 \end{cases}
 \end{aligned}                                                       \tag{2}
$$

Here $B_f$ is the full stationary gauge Hessian. This scalar has
**no** Pfaffian yet. Formula (2) uses the Wilson $D_W$ convention.
As in the [Wilson input](wilson/inputs/04_exact_blocking.md), for
the original hopping variables keep the additional $(2\kappa)^{6V}$
and the row multiplier $(2\kappa)^{-1/2}$. At $g>0$ the exact result is

$$
 \boxed{\displaystyle
 \rho={\cal N}_* e^{{\cal A}(U_*)}
  \left(\int dH(\omega)\ e^{\eta^T F_\omega(U_*)\lambda}\right)
                     e^{\mathcal R(B,g)},\qquad
 \|\mathcal R(B,g)\|\le Cg^2.}                                      \tag{3}
$$

The integral in parentheses uses probability Haar on every frame.
Its logarithm has finite norm tending to zero with the original-source
radii. A frame-dependent row can give a nonquadratic endpoint.

The norm in (3) is the [rooted coefficient norm, §1](product_wick_dec12.md)
of actual functions of finite sets of terminal links, with suprema of
their **extensions to all compact tuples**, positive support exponent,
arbitrary prescribed finite real link-jet order $k$ at positive radius,
and **all** exterior degrees. First choose any finite positive radii
for $\lambda,\chi_b$. The exponent, the positive radii for original
sources and marks, $g_0>0$ and $C<\infty$ can then depend on these
choices, $b,k$ and row bounds. They are independent of volume, $B$
in the cap and $0<g\le g_0$. The extension of the coefficients outside
the cap is auxiliary. No equality to the physical density there is
asserted.

The proof integrates the gauge field **before** computing stationary
Wick contractions. It never uses an inverse of $D_m(U)+Q_b^*Q_b/(bc_b)$
at a rough history. This matters even at $m=0$. It also avoids
taking the logarithm of a vanishing fine collar or a signed fine
Pfaffian. We detail the dependency and simultaneous rough estimates
needed in addition to the original one-step gas.

## 2. Genuine local coefficients at fixed Gaussian arguments

Write $u=gT_J\phi$ as in [the fiber proof, (7)](hard_fiber_dec12.md).
Use two support sets $X\subset Y$. The first contains all actual
Gaussian and frame arguments, field and source sites and a connected
route joining them. The second also contains every link on which an
extended coefficient depends. Use the terminal lattice for both,
with all fixed multiplicities retained. Compatibility tests in the
product integral will use $X$ only. The estimates use the weight
$e^{s_0|X|+d|Y|}$ with positive $s_0,d$. No integration is performed
in the link arguments of $Y$. In particular one may make $d$ very
small after fixing the product convergence margin at $s_0$.

Here is the required composition fact. Suppose a bounded real tuple
$z(B)$ of fixed length has the anchored arrays of the fiber proof at
exponent $a>0$ and real order $k$, with all supports attached to a
fixed local set. Take a function of $z$ on a larger cube, with
pure-coordinate bounds $C L^n(n!)^p$ for some finite $p\ge2$,
uniform in any extra parameters. The result has finite anchored
arrays at a smaller positive exponent with the same uniformity.
The statement also holds for up to two derivatives in $g$ if they
obey such bounds separately and $z$ is independent of $g$.

For the proof multiply by a fixed smooth cutoff equal to one on the
range, vanishing near the cube boundary, and extend periodically.
The cutoff can be taken of order two by the construction in
[the collar calculation, §§2–3](gevrey_collar_and_pair_source.md).
For completeness $h(t)$ in the fiber proof has
$|h^{(n)}(t)|\le9^n(n!)^2$ by Cauchy on the radius $t/2$ disk,
where $\operatorname{Re}(1/z)\ge2/(9t)$, and
$y^n e^{-y}\le n!$. Products, integrals on a bounded interval and
analytic word substitutions preserve bounds of some finite order.
Indeed a derivative of order $n$ of a composition is a sum over
partitions of $n$ labeled positions, at most $n^n\le e^n n!$,
with at most an exponential number of choices of fixed coordinate
types. The product of the block factorials is at most $n!$.
This also gives mixed derivative bounds when the input bounds
are for mixed derivatives, as they are for the bump, local words
and cutoffs used below. The overlap collar on a real quaternion
$u$ extends by integrating $h(1-240^2(2-2u\cdot v))$ against
the original bump times Haar in $v$. Its derivatives obey the
same bounds with $L$ enlarged by $2\cdot240^2$.

Integration by parts $n$ times in a maximum frequency coordinate
bounds a Fourier coefficient at frequency $l$ by
$C(L'/|l|_\infty)^n(n!)^p$. Taking $n$ the integer part of
$(|l|_\infty/(2L'))^{1/p}$ gives decay
$C'e^{-c|l|_\infty^{1/p}}$. For its phase split each real input
array at cardinality $R$ chosen so
$C(1+|l|_\infty)e^{-aR/2}\le1$, with $R\le C'(1+\log(2+|l|_\infty))$.
Group the short part of the **phase exponential** in one ball of
size at most $C(1+R)^4$. Its modulus is one and its link jets cost
at most $C_k(1+|l|_\infty)^k$ by the exponential series for its
positive marks. The exponential of the long phase has absolute
array cost at most $e$ by its tail bound at $a/2$. The Fourier sum
therefore converges after the ball cost $e^{C(1+R)^4}$, proving the
claim. The same proof works with a prescribed nonnegative scalar
envelope in the extra parameters multiplying the derivative bounds,
by factoring the envelope out first.

We will also use the following quantitative regrouping. For any
fixed finite family of local templates from this construction
with total cost at most $M_0$ at exponent $a$, keep the terms of
cardinality above $R$ separately at cost at most
$M_0 e^{-aR/2}$ at $a/2$. Sum the rest into **one** actual function
of its ball. Its unmarked supremum is bounded by the true extended
supremum plus this tail. For any prescribed tolerance first take
$R$ large, then make $d$ small so the ball weight is as close to
one as required. The cost can thus be made arbitrarily close to
the unmarked sup bound. If the bound includes a common factor
such as $|g|$, first apply the construction to the divided function
using its integral Taylor formula. Finite real jets remain bounded
and their strictly positive orders can be made arbitrarily cheap by
reducing the mark radii. All these selections concern $Y$ and do
not enlarge $X$.

## 3. Uniform unmarked estimates and smooth compact controls

In the Gaussian variables of the fiber proof choose $L>1$ larger
than its uniform bound on every $|g\phi_e|$ on the joint support of
the original $J(v_e)$ factors. Insert a product of smooth cutoffs,
one per free link, equal to one up to $L$ and zero from $2L$ on.
This product is exactly one on that support. In the other factors
we can now smoothly clip $g\phi_e$ identically through $2L$, to
zero from $3L$ on, by a scalar in $[0,1]$. In particular the
Haar factors were unchanged before inserting the extra cutoffs
and are evaluated exactly wherever those cutoffs do not vanish.
Keep the original onsite quadratic, **all** quadratic Taylor
subtractions and the Gaussian change of variables unclipped.
The nonnegativity of the $R_i$ survives, and the sum of absolute
signed terms divided by $g^2$ is still bounded by
$12\tau\|T_J\|^2\|\phi\|^2$ since clipping contracts the input norm.
Use the plateau cutoffs of the fiber proof.

Each local word, its Haar factor and its unlogged collar are now
functions of bounded stationary coordinates, finite $T_J$ entries,
compact $B$ and clipped arguments. The $T_J$ entries have genuine
link arrays by (5)–(7) of the fiber proof, finite matrix products
and §2. In an extension of the collar ratio use

$$
      1+\frac{w(P_p(U))-w(P_p(U_*))}
                    {\text{extended stationary denominator}} ,        \tag{4}
$$

where in the denominator the stationary collar is smoothly continued
away from zero, unchanged above half its positive minimum on the
chosen physical cap. This keeps the ratio one at zero displacement
even outside that cap. The Haar denominators are positive because
$|v_e^*|\le\pi/16$. All the additional cutoffs are one at $g=0$.
The real tuple suprema of these unmarked local factors are bounded
independently of the whitening range $J$. Their *array* estimates
can depend arbitrarily on fixed $J$ before regrouping.

Let $\phi_X$ be the Gaussian tuple on a finite support. For a
positive or signed scalar atom $P$ of (6) of the fiber proof and
$y$ equal to $T_J$ applied to $\phi$ with the input clipping scalars,

$$
 \frac{P(gy)}{g^2}=\int_0^1(1-t)D^2P(tgy)[y,y]\,dt .                 \tag{5}
$$

All arguments of the local derivatives belong to a fixed bounded
set for fixed $J$. Thus the right side divided by
$1+\|\phi_X\|^2$, and likewise every subtracted quadratic divided
by that number, satisfies §2 uniformly in $\phi$ and $|g|\le1$.
Up to two additional $g$ derivatives cost at most a fixed polynomial
in $1+\|\phi_X\|$, by differentiation at fixed $\phi$. The same
holds for the clipped words and cutoff factors. On good tuples
$|\phi_e|\le r$ take $g_0r<L$. After quadratic subtraction the cost
of (5) is bounded by $C_J|g|r^3$ with the same factor $|g|$ in the
array estimate by the integral third-order remainder. Local Haar
and collar deviations from one have the analogous first-order
estimate $C_J|g|r$.

### 3.1 The rough exponential estimate with true link labels

For a rough scalar log $A$ (the negative of (5) plus its quadratic
subtraction, or a residual quadratic term) use §2 on
$A/(1+\|\phi_X\|^2)$. Separate one short ball and a tail as
$A=A_0+A_1$ with weighted tail at most
$\epsilon(1+\|\phi_X\|^2)$ for arbitrarily small fixed $\epsilon$.
Keep $e^{A_0}$ in one ball. Expand $e^{A_1}$ by its series. At
any **common** $B$,

$$
        |e^{A_0}|\le e^{A(B)+\epsilon(1+\|\phi_X\|^2)} .
$$

The absolute weighted cost of the second exponential is at most
$e^{\epsilon(1+\|\phi_X\|^2)}$. Choose $d$ small enough for each
short ball to cost at most two. For each choice of tail labels keep
the product of **all** short exponentials of a rough component
together in one atom on the union of their balls. At every $B$
this product satisfies the preceding inequalities with the sum of
the original logs. The precision bound (8) of the fiber proof is
uniform on all compact tuples. It applies before taking the supremum
of that one atom. Bound each tail separately by its tuple sup inside
the resulting Gaussian integral, and only now sum their nonnegative
bounds. If $D_J$ bounds the number of finite scalar logs per Gaussian
site, choose $2\epsilon D_J$ smaller than one eighth of the available
precision. This loses at most a fixed exponential in the number of
factors and leaves strictly positive Gaussian precision. Positive
and signed Hessians have not been bounded by a sum of their separate
absolute coefficients.

### 3.2 Full fermion words without a fluctuating inverse

In (1) use the [donor overlap and GW definitions](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
Write $H$ for the complete Hermitian Wilson kernel at donor mass.
On the original support $\|H\|\le7$ and $H^2\ge1/2$ by the
[adjoint collar calculation](../overlap_adjoint_20261205/overlap334-gap-review.md)
using [WilsonFrame, lines 21–99](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L99).
Use $D=(1+\mathrm{chir}\operatorname{sgn}H)/2$ with the thermal seam.
For $P=1-H^2/64$ the sign expansion is

$$
       \frac H8\sum_{\substack{n\ge0\\\mathrm{binomial\ series}}}
                      4^{-n}\binom{2n}{n}P^n,\qquad
         0\le P\le(127/128)1                                         \tag{6}
$$

on this support. Use scalar entries and group $N$ successive powers.
Multiply each entry of $P^N$ by a smooth cutoff of its squared
modulus divided by $(127/128)^{2N}$, equal to one through 2 and
zero from 4 on. The entries are exact at every admitted point,
globally bounded by $2(127/128)^N$. They use only fixed finite
words. Choose $N$ before $J$ so the row and column sums of
individual sup bounds are below $1/32$, possible with at most
$12(4N+1)^4$ entries per row. The prefixes $P^l$, $0\le l<N$,
and $H$ have fixed bounds on all compact real links. A finite number
of such templates suffices, including all seam placements.
All are of the type treated by §2 with their real and imaginary parts.

After (7) of the fiber proof a chunk uses an $X$ ball of radius at
most $C(1+J)$. Choose the working physical exponent
$\sigma=c(1+J)^{-4}$ with $c>0$ so small that each chunk ball costs
at most two, including bounded connectors. Apply the regrouping in §2
to its $Y$ labels retaining the $X$ ball. The weighted row and
column sums of the grouped chunk can be made at most $1/4$
by taking the tail tolerance sufficiently small, then $d$ small.
The prefixes and finite local factors cost a fixed constant in the
same unmarked bounds. Multiplication along the shared matrix endpoint
joins the supports. To root a product at a site of $X$, distinguish
one chunk ball containing that site. This costs at most
$C(1+J)^4$ times a row bound for that chunk and a choice of position.
The remaining factors sum by rows and columns. Thus the unmarked
tail with at least $l$ complete chunks has rooted cost at most
$C(1+J)^4 2^{-l}$ including all spin and color factors. This is an
absolute sum over the extended link functions. No inverse on a
mixed field has been assumed.

Perform the subtraction $\mathcal A(U)-\mathcal A(U_*)$ for the
same finite matrix words, grouping lengths, guards and paths.
The tail is bounded by the two tail estimates. A fixed short word
has zero difference at zero displacement on every extended tuple.
Use its divided difference on good tuples by §2, and the two
bounded estimates on rough ones. The Wilson hops and both nested
$Q_b$ contributions are finite words from the start. The same
local construction treats $F_\omega$ without subtracting a chosen
orbit.

Differentiate the same series for positive real mark orders. In
a product in (6), at most $k+2$ positions are differentiated, leaving
geometric decay times a fixed polynomial in its length. Each
$g$ derivative can bring a polynomial in the local Gaussian arguments,
treated in §4. No Gaussian exponential is charged once per
undifferentiated chunk.

## 4. Product integration including the whole compact complement

Factor out the stationary terms of (2), but at first replace
$(\det B_f)^{-1/2}$ there by $\det T_J$. Also factor out
$e^{\mathcal A(U_*)}$. The remaining expectation uses product
standard Gaussian $\phi$, probability Haar frames and these factors:

* the residual $e^{-\phi^T K_J\phi/2}$ split into diagonal and
  symmetric off-diagonal terms,
* all exponentials of the centered scalar remainders of §3.1,
* all local Haar ratios, collar ratios and support factors,
* the exponential of $\mathcal A(U)-\mathcal A(U_*)+\eta^T F_\omega(U)\lambda$,
  split by the words of §3.2.

This is the literal change of variables in (6)–(7) of the fiber
proof. In particular the first two factors recombine with the
standard Gaussian into the true centered action on the support.
All Grassmann exponents have even parity. Use full absolute
coefficients at the specified exterior radii.

Call a coordinate bad if $|\phi_e|>r$, taking $r\ge1$ so its
complement has Gaussian probability $p\ge1/2$. Extract $p^{N_f}$.
At each coordinate expand the reference measure as the sum of the
normalized good Gaussian and the unnormalized bad restriction
divided by $p$. No indicator depends on the gauge parameters.
Only the long products of §3.2 with at least $l$ chunks are called
long. Every other factor is finite range in the Gaussian variables
for fixed $J,l$. Keep a finite factor whole if its declared Gaussian
support meets a bad coordinate. For every remaining finite factor
expand as one plus its good deviation. Expand long factors as one
plus their deviation everywhere.

For each bad site take the union of all incident finite $X$ supports,
including itself. Join bad sites whose unions intersect. A component
with core $C$ and union $X_C$ carries its bad restrictions and all
its incident finite factors, each exactly once. Use the full good
restriction on the other Gaussian coordinates of $X_C$. Distinct
such unions are disjoint. Selected good factors must avoid the bad
core in their Gaussian arguments and may touch its union. Selected
long factors are unrestricted. Group these objects by intersecting
$X$ supports and integrate in each joined group, including any
shared frames. All internal restrictions remain in that group.
Conversely disjoint groups reconstruct the same bad set and all
choices of deviations. Disjoint groups have independent integration
variables even when the $Y$ supports overlap. Thus this is an exact
disjoint-polymer partition before bounding it. The sum of the
$Y$ cardinalities bounds the cardinality of the full dependency
union. Grouping at $X$ instead of $Y$ does not change any equality.

### 4.1 Choice of constants

We spell out why the required choices do not depend circularly on
the support inflation. Use the $X$ exponent $\sigma$ of §3.2 and
$\delta=\sigma/4\le1/4$. Require the total primitive budget at
$(\sigma,d)$, rooted in $X$, below $\delta/2$. Each of the following
five unmarked costs can be taken below $\delta/16$.

1. Choose $l=\lceil C_1\log(2+J)\rceil$ for sufficiently large fixed
   $C_1$. The long tail costs at most $C(1+J)^4 2^{-l}$
   before exponentiation. The deviations cost at most twice that
   for large $J$. This bound can use a fixed upper limit one on
   source radii. Finite range original rows need no such tail.
2. For the rough components (8) of the fiber proof and §3.1 leave
   a Gaussian precision $\lambda_0>0$ independent of large $J$.
   Reserve half of it for the marked estimates below. The unmarked
   product of the other incident factors costs at most
   $\exp[C_2(J)|C|]$ with $C_2(J)$ bounded by a polynomial in $1+J$.
   Indeed the scalar logs, Haar and collar factors have polynomial
   incidence by finite range, and the short fermion words cost the
   **sum of their exponent bounds** at each bad anchor, bounded in
   §3.2. This avoids counting every short path at its maximum size.
   The additional short ball weights from §2 and §3.1 cost at most
   two per scalar template occurrence. A core with $m$ sites has
   $|X_C|\le K_*m$, where $K_*$ is polynomial in $1+J$ since the
   whole incident union per bad site is inside a ball of radius
   $C(1+J+l)$. Its $X$ weight costs at most $e^{\sigma K_*m}$.

   For any selected neighboring good and long factors use their
   separate unmarked sup bounds. The remaining rough Gaussian
   bound, putting $\lambda=\min(1,\lambda_0/2)$, is

$$
 2^{|X_C|}\left(\frac2\lambda\right)^{3|X_C|/2}
       \exp\left[C_2(J)m-\frac{\lambda r^2m}{4}\right].              \tag{7}
$$

   This follows by keeping $\lambda\|\phi\|^2/4$ to enforce the
   bad restrictions and integrating the rest on the full space.
   Gaussian coordinates and terminal sites can differ by a fixed
   multiplicity. In (7) count $|X_C|$ with that multiplicity,
   increasing $K_*$ accordingly. The bad adjacency degree and
   number of first cores seen from a given $X$ root are at most
   another polynomial $D_*(J)\ge2$. A spanning-tree walk with
   $2(m-1)$ edges gives at most $D_*(J)^{2m+1}$ choices.
   Taking $r^2$ a sufficiently high fixed power of $1+J$ makes the
   weighted geometric sum of (7) below $\delta/16$ for large $J$.
3. Each residual quadratic coefficient has sup at most
   $C(1-3h/(4M))^{J+1}$ by (7) of the fiber proof. Use §2 to
   preserve this upper bound up to a factor two for the unmarked
   arrays. On good tuples the deviation costs at most this bound
   times $C r^2$. The incident pair count and the $X$ weight are
   bounded by a polynomial in $1+J$. Thus this entire budget is
   below $\delta/16$ for sufficiently large $J$, even with the
   chosen $r$. Fix $J,l,r$ now.
4. The original source exponents on good tuples have finite
   uniform local costs at this fixed $J$. Take their positive
   radii small enough to pay their budget, keeping all original
   coefficients. These sources were already covered in the
   rough bound at radii at most one.
5. The remaining good deviations vanish with $g$ by §3, including
   every reference-subtracted Grassmann term. At fixed $J,l,r$
   their finite rooted constants allow $g_0$ small enough for
   the last budget.

All uses of regrouping above are on finitely many template types
for fixed $J,l$, including the single chunks used in arbitrary
long products. The tolerances and $d$ may be chosen after fixing
the required sup bounds. The same is true of the small tail
tolerance in §3.1. No subsequent decrease of $d$ increases those
bounds or changes the adjacency degree.

### 4.2 Derivatives and the logarithm

Decorate the same terms with the factorial-normalized real coarse
jets and an extra scalar mark through order two for $g$ at fixed
$\phi$. These are rectangular truncations, so mixed derivatives
through order $(k,2)$ are included. In a rough scalar exponential
differentiate its log factors and retain the original exponential.
Equation (5) gives polynomial envelopes in the local Gaussian
arguments without negative powers of $g$. For terms of $e^{A_1}$
one can use the derivative product rule for its absolute series,
which retains the single exponential majorant of §3.1. A marked
Haar or collar factor costs its direct derivative, with no division
by its fluctuating value. There are at most $k+2$ marked occurrences
in a product. Each polynomial envelope on a rough union costs at
most $C_\epsilon e^{\epsilon\|\phi\|^2}$ for arbitrarily small
$\epsilon>0$. Choose the sum of these losses below the reserved
half precision. In long products only the factors receiving a
derivative have this cost. Split their local arguments into good
ones, bounded by $r$, and those in the disjoint rough unions,
using only the corresponding coordinates of the precision reserve.
This works even when all marked factors touch the same core.

Consequently (7) remains valid with finite extra constants per
mark and a polynomial in $m$ of fixed degree. For fermion words
one sums marked exponent bounds at the bad anchors before using
the exponential. The factors that were unmarked retain the old
budgets. Equivalently majorize each marked primitive after dividing
out $e^{\epsilon\|\phi_X\|^2}$, then restore those finitely many
weights from the common reserve. Good coordinates contribute
only bounded factors per marked local occurrence. Their number
in a differentiated long product can be bounded by the number
in the marked chunks, since the other chunks already have
uniform sup bounds. Polynomial length losses are summable by
§3.2. Thus the positive-order primitive costs at fixed $J,l,r$
are finite. Reduce the real link and coupling mark radii so that
the total budget is below $\delta/2$. The same estimates apply to
any joined family, with the common rough precision used only once.

Apply the two tree sums of [product integration, §3](product_wick_dec12.md)
at the $X$ exponents $\sigma,\sigma-\delta,\sigma-2\delta$.
The restrictions within a joined family only decrease the positive
majorant. The extra factor $e^{d|Y|}$ is multiplicative as an upper
bound and does not enter the tree incidence count. We obtain a
rooted connected logarithm, including every scalar term. To root
anywhere in $Y$, reduce $d$ to $d/2$ and sum over an anchor in $X$
with the loss $e^{-d\,{\rm dist}(x,y)/2}$, as in the fiber proof.
The resulting uniform finite bound is independent of volume.
Finite truncations, the absolute series estimates and the marked
bounds justify all differentiations. In particular the through-order-two
bounds hold on the closed interval $[-g_0,g_0]$ after dividing out
the explicit scalar factors. No derivative is taken of a rough
indicator or of $\log w$ at its zeros.

## 5. Stationary endpoint and local rough events

Let the remaining partition after also extracting $p^{N_f}$ be
the gas of §4. At $g=0$ sum its good and bad alternatives before
integrating. The original source-free centered local deviations
are one, apart from the residual quadratic. Therefore

$$
 p^{N_f}\,\mathrm{gas}(0)=
  \det(1+K_J)^{-1/2}
     \int dH(\omega)\ e^{\eta^TF_\omega(U_*)\lambda},\qquad
 \frac{\det T_J}{\sqrt{\det(1+K_J)}}=\frac1{\sqrt{\det B_f}}.        \tag{8}
$$

No arbitrary orbit average is put inside the exponential. The
endpoint frame logarithm has the claimed bound by the same
product estimate applied just to the local source deviations,
each with at least one original-source tag. The determinant
and stationary scalar factors in (2) have actual rooted
logarithms by §2 and the positive-matrix version of the inverse
calculation. The explicit scalar costs include $g^{-2}$ multiplying
the stationary action and $3N_f\log g$ for the real coordinates.

The reduced gas is even in $g$ by $\phi\mapsto-\phi$ at fixed
mass and fixed raw rows. Let $\mathcal R$ be the difference of its
logarithms at $g$ and zero. The log branch is continuous and the
body on the physical cap is positive before Berezin integration.
A representation independent of the equality of any particular
atom under reflection is

$$
     \mathcal R=
       g^2\int_0^1(1-t)\,
                 (\partial_g^2\log\mathrm{gas})(tg)\,dt .             \tag{9}
$$

Integrate each extended coefficient in this formula. The uniform
through-order-two bounds give (3) with half the second derivative
bound. This keeps actual finite dependencies, including the scalar,
for the entire compact contribution.

### Local tags for every discarded intermediate test region

Fix $0<\epsilon<1$ and use the original intermediate and fine
plaquettes at widths $1,3,\ldots,b/3$. For each such face $p$ let
$\psi_p$ be a smooth function of its squared chord in $[0,1]$,
zero for chords at most $\epsilon/2$, one from $\epsilon$ on,
with the same derivative bounds as the cutoffs in §2. The notation
$[0,1]$ refers to the range of the function. Insert the ordinary
commuting factors $1+t_p\psi_p$. **All powers** of the variables
$t_p$ are retained in the logarithm. Reduce the terminal cap so
that all stationary chords in these tests are at most $\epsilon/4$,
possible by the ordered plaquette product on a square of area at
most $b^2$. On extended tuples multiply each $\psi_p$ by a
stationary cutoff equal to one there and zero from stationary
chord $3\epsilon/8$ on.

The finite word length and the row bound on $T_J$ give a fixed
$\gamma>0$ such that a nonzero tag requires
$\max_{e\in X_p}|g\phi_e|\ge\gamma$ in its local Gaussian arguments
for **all** extended tuples. Indeed the change of each edge chord
is at most half the change in its log and the test has a fixed
finite number of edges. Decrease $g_0$ so $\gamma/g_0>r$.
Each tag with nonzero contribution belongs to a rough core. Its
extended link arrays may all be taken zero below this same
threshold, by multiplying the representation by the common
indicator in its Gaussian arguments. Only real link jets, not
coupling derivatives, are used in the tagged bound. Include these
possible finite supports in constructing the adjacency from the
start. They enlarge its degree by at most a polynomial in $1+J$.

If $D'_J$ bounds the number of tags that can use a given Gaussian
argument, a chosen set $K$ of distinct tags in the input forces

$$
 \frac{\gamma^2}{g^2}|K|\le D'_J
           \sum_{\substack{e\\\mathrm{bad\ core}}}|\phi_e|^2 .
$$

Reserve a further quarter of the rough precision in (7) by using
a smaller fixed $\lambda$ from the start. The tag radii
$e^{c/g^2}$, $0<c<\lambda\gamma^2/(16D'_J)$, are paid by that
reserve. The sum over subsets costs at most a fixed exponential
per bad coordinate by §2, using the finite incidences and the
regrouped sup bounds. This changes only the polynomial $C_2(J)$
in selecting $r$. The positive link marks still fit at sufficiently
small radius. The same tree argument therefore bounds the **tagged**
logarithm minus the untagged one uniformly at these radii. Every
term in this difference contains a tag, so at unit radii the bound
is $C e^{-c/g^2}$ in the full rooted norm. This applies to smooth
exclusions by setting selected $t_p=-1$ and is a connected estimate,
not a total-volume bound on the probability of any failure.

## 6. Provenance and boundary

Use [the hard fiber](hard_fiber_dec12.md) at
`8bb53b9cfd3078a541faacdca5034b9fb439f563`,
blob `03fc274f4e174b96c306698c15b31380e65e22d1`, and
[product Wick](product_wick_dec12.md) at
`30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881`,
blob `abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2`.
The input main blobs are `8f12de5097acfbc962615203d52d9a272d237e57`
(collar calculation), `1b396bd3aaa4aadceb57264674a95232204ae472`
(adjoint collar), `b48862a87ad76d1e70707bb647f582671a73238f`
([gauge weight](../overlap_adjoint_20261205/gauge_weight.md)) and
`53376ad07a14fd4da4136cc5ba07044273839811`
([first overlap even remainder](../overlap_even_remainder_20261210/uniform_even_coupling_remainder.md)).
The original chunk, gas and real-jet arguments extended here are
[at the November transfer pin](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap),
respectively `GUARDED_CHUNK_NETWORK_EXPANSION.md`
(`076f60f1139c421823687f582f4d9afa046122e6`),
`EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md`
(`2ab2e6d9431211000d31f548f6ea59e127593e75`) and
`REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md`
(`bc584e9c0b2b13110dc5350ff4b01bfa2c514103`).

[Exact checks](check_gauge_first_dec12.py) cover finite coefficient
identities and selection inequalities. Formula (3) uses the **full
fiber over a small terminal field**. The proof has not controlled
rough terminal fields in the original physical vacuum, found a
Wilson tuning point or supplied a depth-independent parameter
domain.
