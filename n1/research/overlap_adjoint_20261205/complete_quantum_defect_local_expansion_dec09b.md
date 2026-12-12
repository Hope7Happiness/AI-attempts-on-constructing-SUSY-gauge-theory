# Full overlap quantum-defect compact-block estimate

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/wilson_dec09. Date: 9 December 2026, Asia/Shanghai.
Issue #305. Input main 0ad8d368ecaf69697e6b898e12d7faa3a0198e57,
tree 71a13d0090d5477bd7ae04c1fd6daef6ed4453ed.

**Research note; assessment is separate.** The theorem is confined
to the complete conditional first block and source domain stated
below. No frozen Dec09 result is modified.

## 1. Exact pushed identity

Use the original positive-exponent overlap Ward and ternary-block
conventions. The notation \(\rho_b[O]\) is the actual complete fine
Haar-fiber/Berezin integral, with its scalar. Every fine root and all
four spinor components of \(\xi\) remain independent.
The original mass family is \(D_m=m1+(1-m)D\), \(0\le m\le1\),
with \(D\) the massless half-overlap. The pinned C04 input constants
are uniform on that interval. This theorem fixes the original endpoint
\(m=0\); both physical families discussed below use that same mass.

\[
\begin{aligned}
(Q_\xi U_E)U_E^{-1}
={}&v_{e_1}+U_{e_1}v_{e_2}U_{e_1}^{-1}\\
 &+U_{e_1}U_{e_2}v_{e_3}U_{e_2}^{-1}U_{e_1}^{-1},\\
Q_\xi(Q\lambda/\sqrt3)
={}&\frac1{\sqrt3}\sum_{e,a}v_e^a(X_{e,a}Q)\lambda
 +\frac2{g\sqrt3}Q\gamma(F)\xi .
\end{aligned}
\tag{1}
\]

All three coarse-edge constituents, both endpoints and every edge of
all 81 averaging paths remain. For every ordered original polynomial
\(O\), of either parity,

\[
\begin{aligned}
\rho_b[(Q_\xi S_{\rm total})O]
={}&\rho_b[Q_\xi O]
 -\sum_I\partial_{\chi_I}\rho_b[Q_\xi(Q\lambda/\sqrt3)_I O]\\
 &-\sum_{E,a}X_{E,a}\rho_b[(U_E^{-1}Q_\xi U_E)^a O].
\end{aligned}
\tag{2}
\]

The Berezin sign follows from
\(Q_\xi K=-Q_\xi(Q\lambda/\sqrt3)_I\partial_{\chi_I}K\).
That tangent is even. Moving the odd kernel derivative before \(O\)
cancels its graded Leibniz sign. The coarse Haar derivative has its
negative integration-by-parts sign. The original collar and entire
fermion density are differentiated together before zero extension.
Here the coarse derivative is the right-exponential derivative
\(X_{E,a}f(U_E)=\partial_t f(U_E\exp(tT^a))|_{t=0}\), as in C11.
The first line of (1) displays the literal left velocity. Its coefficient
in (2) is the exact right velocity
\(U_E^{-1}Q_\xi U_E=\operatorname{Ad}(U_E^{-1})
[(Q_\xi U_E)U_E^{-1}]\). The additional three-link transport is part
of the raw mark and is differentiated inside the full divergence.
Thus no identification of left and right jets is made. The adjoint
matrix preserves the real color Hilbert norm; its three-coordinate
absolute coefficient norm is at most \(\sqrt3\) times that norm.

Since the original Ward expression is
\(gQ_\xi S_{\rm total}=-\sum\partial^c\xi^TC S+\sum\xi^TCB\),

\[
\begin{aligned}
\rho_b[(\sum\xi^TCB)O]
={}&g\rho_b[Q_\xi O]+\rho_b[(\sum\partial^c\xi^TC S)O]\\
 &-g\sum_I\partial_{\chi_I}\rho_b[Q_\xi(Q\lambda/\sqrt3)_I O]\\
 &-g\sum_{E,a}X_{E,a}\rho_b[(U_E^{-1}Q_\xi U_E)^a O].
\end{aligned}
\tag{3}
\]

This undivided identity includes empty coarse fibers and every fine
null-Pfaffian source sector. By itself it is only existing Ward
transport, not a new bounded quantum supplier.

## 2. Raw marks and full Gaussian images

The existing C04 quantities give

\(Q^\sharp\) denotes the original algebraic reverse mean. It equals
\(Q^T=Q^\dagger\) on real physical tuples; on the inherited auxiliary
charts it is the algebraic transpose continuation, not a complex
Hermitian adjoint. With the original \(D_m\) notation retained,

\[
G=(D_m+Q^\sharp Q)^{-1},\quad H=GC_f^{-1},\quad
M=\sqrt3GQ^\sharp,\qquad
\text{mean}=M\chi+HF^T\eta,\quad
\text{current-first centered covariance}=-H.
\tag{4}
\]

A quadratic raw slot gives the product of means minus the full
\(H\) entry. The lifted scalar and full exponential remain in the
original gauge integral. No physical \(D^{-1}\) is used.

Use coarse cells as the final support labels throughout the bounds.
Map each connected fine support to the ternary cells it meets. This
set is connected and has no greater cardinality. A fixed coarse root
can belong through at most 81 fine root sites, so multiply every
inherited path-site rooted constant by at most 81 when making this
conversion. The network constants and raw rooted sums below include
that fixed factor. All fine field/source endpoints and their precise
offset labels remain inside the corresponding support; this is only
a support norm convention.

The edge mark divided by \(g\) has degree one. The two terms of
\(g\) times the retained tangent have degrees zero and two:

\[
\frac2{\sqrt3}Q\gamma(F)\xi,\qquad
\frac{g^2}{\sqrt3}\sum_{e,a}(v_e^a/g)(X_{e,a}Q)\lambda .
\tag{5}
\]

The complete source contact is

\[
gQ_\xi(\eta^TF\lambda)
=-2\eta^TF\gamma(F_{\rm curvature})\xi
 -g^2\sum_{e,a}\eta^T(v_e^a/g)(X_{e,a}F)\lambda .
\tag{6}
\]

The subscript only distinguishes the original clover from the source
matrix. A gauge source \(t h\) adds
\(g^2t\sum(v_e^a/g)X_{e,a}h\). The shifted current has degree one.
Such gauge sources are finite bookkeeping jets about zero, with their
local coefficient and real derivative budgets fixed before the C11
selection. Choose their radii so the total unmarked, source and real
jet primitive budget is at most \(3a_{\rm gas}/16\). A coefficient
in these sources is the actual original gauge spectator; none is
defined by a conditional normalization depending on that spectator.
Thus every required raw mark has degree at most two with no negative
coupling power. Every quadratic Wick contact is retained.

The actual averaging path connects both field slots and its ghost.
Edge and current marks contain their original path or clover. Source
marks attach at their differentiated path or curvature endpoint.
After (4), all propagator, response and source endpoints remain joined
to that same graph. Stationary-response paths attach coarse marks;
they do not create new Gaussian integration variables.

Let \(P_0,P_1,P_2\) be the full rooted finite-word coefficient sums
of the raw degrees, before any expectation, including response tags.
Each sum includes every external spin/color response value and all
root choices in the raw support and its external field slots. Include
one copy of its absolute finite-word sum for each such slot-root
choice; this permits the root subsequently to lie on any attached
Gaussian or source network.
For the global guarded network bounds \(\mathfrak g,q,\|F\|\) and retained
radius two, the complete mean has row bound
\(U=4(2\sqrt3\,\mathfrak gq+\mathfrak g\|F\|)\).
The factor four bounds a twelve-coordinate coefficient row by its
block Hilbert norm. Complete Gaussian integration gives

\[
\|\text{marked networks}\|_{\rm rooted}
\le P_0+P_1U+P_2(U^2+\mathfrak g).
\tag{7}
\]

All three network constants here dominate the sum of their two norms:
the maximum row/column network norm and the path-site anchored norm
which sums networks containing a prescribed physical site, with their
two external endpoints summed. The latter includes every stationary
response attachment at the selected finite jet order. For a product,
its anchored norm is at most the first anchored norm times the second
row/column norm plus the first row/column norm times the second anchored
norm. Thus their sum is submultiplicative. Enlarge \(\mathfrak g\) to
cover both \(G\) and \(H\), and use this sum norm also for \(q\) and
\(\|F\|\). The Gaussian mean bound and (7) then hold with roots inside
any propagator/source network, not only in the raw word. The raw slot
root copies already count the at most two legs; no row bound is being
used as a rooted scalar bound.

The raw sums include all 81 paths, up to eight differentiated edges,
both endpoints, all clover leaves and full spin/color tensors.
They are independent of volume. Quantitative locality requires
the existing C11 connected-support and real-jet source budgets.
The retained radius two is fixed before selecting the C11 long-network
threshold, rough threshold and coupling range, as explicitly allowed
in Section 2 of the complete real-output extraction source. Original
source radii are then chosen within that theorem's row and derivative
budgets. A gauge spectator is admitted only with the finite local
derivative budget entering (6), not from a supremum bound alone.

A literal finite-word upper bound, allowing unused factors, is

\[
P_0+P_1+P_2\le
2^{64}e^{625s+180\rho}
\left(1+\|F\|+\|XF\|+
             \sum_\ell |t_\ell|\|Xh_\ell\|\right).
\tag{7a}
\]

The source and derivative norms on the right are the same anchored
network sum norms, with their declared radii. To verify the finite
factor, the largest retained quadratic raw enumeration before its
coefficient is
\(12\cdot81\cdot8\cdot3\cdot2\cdot3\cdot4\cdot4\cdot3
=6718464\). It retains all retained coordinates, averaging sites,
path edges, generators, endpoint choices, field and ghost slots.
The intrinsic curvature, current, edge and contact enumerations are each less
than \(2^{32}\), using at most six planes and eight oriented clover
words. There are at most sixteen such families. After the external
\(F,XF,Xh\) networks are factored into their actual norms, each
intrinsic word lies in
a translated five-by-five-by-five-by-five fine patch, so rooting
anywhere costs at most 625 translations; raw slot-root choices cost
at most three. Even the additional color sums for the right-frame
three-link transport cost at most \(3^4\). Their product
\(81\cdot16\cdot2^{32}\cdot625\cdot3\cdot3^4\) is below
\(2^{64}\), including the coarse-root conversion.
Each such intrinsic word has at most twenty fundamental link factors before the
hard last-link solve and sixty after it. The three-generator real
word coefficient bound is at most \(e^{180\rho}\). Derivatives of
the stationary center and whitener are not included in this word
bound; their already proved connected tree budgets enter below.

The word ``global'' is essential. Construct each occurrence of
\(G,H,M\) in (4) from the smooth guarded finite-chunk atoms in the
real-jet source, before multiplication and the Gaussian slot rule.
Every finite atom equals the original operator entry on admitted
tuples and has a globally bounded smooth extension on every artificial
tuple used in the exact gas. The constant \(\mathfrak g\) bounds that
complete guarded expansion, including its global caps; it is not only
the admitted inverse operator norm. Use the same clipped compact word
extensions for the averaging paths and the declared source row and
row-derivative networks. Products and Wick contractions then satisfy
(7) on all artificial tuples. Their original endpoints and finite
support connectors are retained, so extension does not change any
root or compatibility support. At a nonadmitted tuple the sum need
not be any matrix inverse. The original Haar/collar factors remain
exact and zero on their original forbidden configurations; no such
extension changes the physical integral or its null sectors.

## 3. Distinguished-mark estimate

Use the C11 reserve \(a_{\rm gas}\), support exponent \(s\), real
coarse-jet radius \(\rho\), whitener, rough threshold \(r\), and
strict simultaneous rough precision \(\lambda\). Let \(\kappa_J\)
bound a whitener dependency neighborhood. At zero coarse-jet order,
support enlargement and root counting give, at the smaller exponent,

\[
K_{\mathrm{mark},0}=\kappa_J[P_0+P_1U+P_2(U^2+\mathfrak g)].
\tag{8}
\]

The globally guarded complete atom is bounded on every tuple of the
termwise gas, so its envelope can be taken outside the unchanged
simultaneous rough integral. No collar value is divided out.

At fixed jet order \(k>0\), stationary/whitener differentiation
gives at most \(k\) affine Gaussian factors on at most
\(k\kappa_J\) vector sites. Their degree is at most \(k\). For a
common degree-\(2k\) bound, if \(t^2\) is the sum of their squared
norms, Cauchy–Schwarz and the exponential series give

\[
(1+\sqrt{k\kappa_J}t)^{2k}
\le2^{2k}[1+(k\kappa_J)^k k!(4/\lambda)^k]
                            e^{\lambda t^2/4}.
\tag{9}
\]

Here \(\lambda\) is the strict remaining precision after the existing
ordinary real-jet polynomial reserves have been paid. This is obtained
by using their proof with half of its available strict precision and
choosing its thresholds at the prescribed finite jet order. Let
\(X_C\) be the actual union of rough supports, \(C\) its bad core,
and \(D\) the actual sites in the marked moment, with
\(|D|\le k\kappa_J\). The simultaneous positive-cut bound gives an
absolute rough integrand bounded by
\(\exp[-\lambda\sum_{e\in X_C}|\phi_e|^2/2]\), with its inherited
scalar constant. On its bad indicators,

\[
\begin{aligned}
&e^{-\lambda\sum_{e\in X_C}|\phi_e|^2/2}
 e^{\lambda\sum_{e\in D\cap X_C}|\phi_e|^2/4}
 \prod_{e\in C}\mathbf1_{|\phi_e|>r}\\
&\qquad\le e^{-\lambda r^2|C\setminus D|/4}
 e^{-\lambda\sum_{e\in X_C}|\phi_e|^2/4}.
\end{aligned}
\tag{9a}
\]

This follows site by site: moment sites use half the available
exponent, and only unmarked bad sites donate the other half to the
tail. The final Gaussian integration constant is exactly the one in
the unmarked proof with this precision; no determinant comparison is
needed. Sites in \(D\setminus X_C\) have normalized good measure and
\(|\phi_e|\le r\), so their moment exponential costs at most
\(e^{\lambda r^2|D\setminus X_C|/4}\); all other good sites integrate
to one. Relative to the inherited tail with \(c=\lambda/4\), the total
additional cost is at most \(e^{\lambda r^2k\kappa_J/4}\). Thus the
explicit moment multiplier is

\[
2^{2k}[1+(k\kappa_J)^k k!(4/\lambda)^k]
                  e^{\lambda r^2k\kappa_J/4}.
\tag{9b}
\]

Here is a precise finite-jet specification of the primitive envelope.
For order \(j\), differentiate the raw words and their complete
Gaussian images by the product rule, retain all ordered partitions
of the \(j\) coarse marks, and divide by \(j!\). Substitute the
source's actual stationary-center/whitener derivative trees. In each
term strip only its at-most-\(j\) affine Gaussian factors, recording
their sites; take the sum of the global guarded network coefficient
majorants of the remaining terms. Denote this input sum by \(N_j\).
It is a pre-integration derivative sum, never a norm of the breaking
being estimated. In particular \(N_0=P_0+P_1U+P_2(U^2+\mathfrak g)\).
Every marked chunk product is bounded by its finite guarded derivative
constant and an unmarked geometric series. Its length powers are
summed exactly using
\(\sum_{m\ge0}m^j q^m=(q\partial_q)^j(1-q)^{-1}\), \(0\le q<1\),
at the reserved smaller support exponent. This and the finite response
tree sums specify \(N_j\) solely from the pinned input constants.
One admissible explicit envelope is

\[
K_{\mathrm{mark},k}=\kappa_J\left[N_0+
\sum_{j=1}^{k}(2\rho)^j N_j\,
2^{2j}\{1+(j\kappa_J)^j j!(4/\lambda)^j\}
e^{\lambda r^2j\kappa_J/4}\right].
\tag{9c}
\]

The Gaussian moment multiplier is separate from the bounded network
coefficient sum. Support enlargement uses the same fixed \(\kappa_J\)
and smaller exponent as (8). No target quantum estimate is among
these inputs.

Introduce one bookkeeping source \(\tau\) of the insertion parity.
At its first coefficient,
\(\prod_Y(1+\tau T_Y)=1+\tau\sum_YT_Y\); every factor is even.
For an even \(\tau\), this means its first real jet, not a
truncation of any physical field or source. Retain the complete
original good/bad disintegration and its actual compatibility.
Choose its radius \(a_{\rm gas}/[32\max(K_{\mathrm{mark},k},1)]\).
The combined primitive budget is at most

\[
3a_{\rm gas}/16+a_{\rm gas}/32
=7a_{\rm gas}/32<a_{\rm gas}/4.
\]

The existing connected-tree bound gives logarithm norm at most
\(a_{\rm gas}\), hence the proposed insertion bound

\[
\left\|\frac{\rho_b[T e^{\eta^TF\lambda+\sum_\ell t_\ell h_\ell}]}
{\rho_b[e^{\eta^TF\lambda+\sum_\ell t_\ell h_\ell}]}\right\|_{\le k,\rho,s}
\le32\max(K_{\mathrm{mark},k},1).
\tag{10}
\]

Only a reference factor already independent of every integrated orbit
variable may stand outside the gas. For arbitrary original rows
\(F\), all 80 orbit Haar variables per cell stay inside the source and
mark integral. Any orbit-dependent mixed or source-contact reference
block stays there as a source atom, even at the stationary slice.
Such atoms use the existing compact-Haar coefficient contraction;
their orbit integrals are not replaced by values at the identity.
The allowed external reference factors are independent of \(\tau\)
and have zero \(\tau\)-derivative. Every remaining factor, including
the orbit-dependent source blocks, is differentiated only through the
marked connected gas. Consequently (10) is the actual insertion after
the complete fine Haar integral, with all field and source degrees.

## 4. Full scalar response and cancellation

On the strict intrinsic coarse domain the density's scalar body at
zero external bookkeeping sources is positive. Write
\(L=\log\rho_b[e^{\eta^TF\lambda+\sum_\ell t_\ell h_\ell}]\), with that
scalar included. Use \(V,A_0,A_2,C_0,C_2,S_{\partial\xi}\) for
the normalized explicit marks above: strip \(g\) from the edge
tangent, \(g^2\) from the second retained tangent, and split (6)
into its coupling-independent and \(g^2\) terms. Include the
gauge-source contact in \(C_2\). Equation (3) becomes exactly

\[
\begin{aligned}
\frac{\rho_b[(\sum\xi^TCB)e^{\eta^TF\lambda+\sum_\ell t_\ell h_\ell}]}
{\rho_b[e^{\eta^TF\lambda+\sum_\ell t_\ell h_\ell}]}
={}&C_0+g^2C_2+S_{\partial\xi}\\
&-\sum_I[\partial_{\chi_I}(A_0+g^2A_2)_I
 +(A_0+g^2A_2)_I\partial_{\chi_I}L]\\
&-g^2\sum_{E,a}[X_{E,a}V_{E,a}+V_{E,a}X_{E,a}L].
\end{aligned}
\tag{11}
\]

The original complete C13 scalar placement gives

\[
XL=-g^{-2}XS_B(v^*)+XL_0.
\tag{12}
\]

Pure coupling, Gaussian and good-probability constants have zero
coarse derivative. The remaining complete C11/C13 reference and gas
bounds are, including their response indices and actual attachments,

\[
\|XS_B(v^*)\|\le\rho^{-1}E_{-2},\quad
\|XL_0\|\le\rho^{-1}E_0,\quad
\|L-L|_{\chi=0,\eta=0}\|_{h_\chi=2}\le E_f.
\]

These are existing reference constants, not assumptions about the
breaking. They are uniform for \(0<g\le g_0\). To bound the final
defect through real order \(k\), take every input in (10) and (12)
through order \(k+1\) at radius \(2\rho\), and measure the output at
\(\rho\). Every radius may be reduced, so require \(\rho\le1/16\).
Use the normalized Taylor tensor convention, summing all ordered
coarse derivative indices and dividing the order-\(n\) tensor by
\(n!\). A summed coordinate derivative from radius \(2\rho\) to
\(\rho\) costs at most \(1/(2\rho)\), since
\(n/2^n\le1/2\).

For completeness, the right-invariant derivative at
\(U_E\exp(z)\) uses the coordinate matrix
\(\operatorname{ad}(z)/(1-e^{-\operatorname{ad}(z)})\).
For \(T_a=-i\sigma_a/2\), its inverse has the coefficient expansion
\(1+\sum_{n\ge1}(-\operatorname{ad}(z))^n/(n+1)!\).
At radius \(2\rho\), the column and row coefficient norms of
\(\operatorname{ad}(z)\) are at most \(4\rho\le1/4\).
The norm of this inverse minus one is at most
\(\sum_{n\ge1}(1/4)^n=1/3\). Its Neumann inverse therefore has
norm at most \(3/2\), in particular at most two. Multiplying this
matrix into the coordinate derivative preserves the safe cost
\(\rho^{-1}\) used below, including all of its differentiated
coefficients. No complex continuation of the physical density is used.

Summing all retained
derivatives at radius one costs at most one half of the radius-two
norm, since \(n/2^n\le1/2\). A contraction of two response-indexed
connected families costs at most twice the product of their
both-endpoint rooted norms: the root belongs to the first support
or the second, and the shared response index joins them.
For the fermionic product in (11), differentiating the nonconstant
part of \(L\) first costs \(E_f/2\), and this rooted contraction
costs two. Their product is precisely \(E_f\) in (13).
In these norms each support contains the physical site or edge of
its open response index, and the absolute coefficient sum includes
that index with every spin and color value. The root supremum is
taken over all physical sites in either support, including response
and stationary-tree attachment sites. Thus the displayed derivative
and contraction costs cannot hide a volume or unsummed tensor factor.

Using (10) for each explicit mark, (11) is bounded by

\[
\begin{aligned}
&K_{C_0}+g_0^2K_{C_2}+K_{\partial S}\\
&\quad +(K_{A_0}+g_0^2K_{A_2})(1/2+E_f)
 +g_0^2\rho^{-1}K_V
 +2\rho^{-1}K_V(E_{-2}+g_0^2E_0).
\end{aligned}
\tag{13}
\]

The scalar \(g^{-2}\) is cancelled by the actual \(g^2\) tangent.
The claimed uniformity is confined to the strict intrinsic domain
with complete fine rough integration. It is not a bounded-force
claim at the coarse support boundary. No further physical
retained-fermion normalization is bounded here.

## 5. A common conservative odd coefficient prescription

Keep a separate coefficient family for each of the 81 fine ghost
positions in a ternary cell. Only translations by a full cell are
used; no equality of these 81 families is assumed. Use the actual
coarse clover and central covariant difference, with the inherited
temporal seam. Let \(\Gamma\) run through all sixteen ordered blades
of the original four gamma matrices. Retain these local operators:

\[
\begin{array}{ll}
\Gamma\operatorname{tr}(F_{rs}\chi),&16\cdot6=96,\\
\Gamma\operatorname{tr}((\nabla_jF_{rs})\chi),&16\cdot4\cdot6=384,\\
\Gamma\operatorname{tr}(F_{rs}\nabla_j\chi),&16\cdot4\cdot6=384,\\
\epsilon_{abc}(\chi^{aT}C\Gamma'\chi^b)\Gamma\chi^c,
&10\cdot16=160.
\end{array}
\tag{14}
\]

In the last line \(\Gamma'\) runs through the four single and six
double blades, whose \(C\Gamma'\) are the ten symmetric spinor
forms. Thus there are 1024 literal representatives. Symmetrizing the
three input spinor slots maps the last 160 representatives onto the
80-dimensional space of spinor-valued symmetric cubic forms: every
cubic monomial is a quadratic monomial times a linear one, and the
ten symmetric forms and sixteen endomorphisms are complete bases.
After only these exact cubic dependencies there are 944 raw tensors.
No claim that these 944 physical curvature jets are independent is
made. In particular the four covariant Bianchi identities already
give 64 dependencies at continuum one-jet order. No such continuum
identity replaces a finite clover operator.

This span is complete for gauge-invariant local odd spinor densities
through engineering dimension \(9/2\), before equations or coordinate
symmetries. An odd expression contains one or three fermions. For
one fermion, a color trace of it or any of its covariant derivatives
vanishes; the first possible invariant contains one curvature, with
at most one covariant derivative. For three fermions there is no
remaining derivative dimension and the only three-adjoint invariant
of SU(2) is its alternating color form. Fermi antisymmetry then makes
the three spinor inputs symmetric, giving exactly the last span.
The original E01 expressions are its specified Clifford choices and
orbit sums. This is an algebraic embedding, not an identification of
E01's onsite source law with the blocked field or an imposition of
its axial/reflection selection on the asymmetric forest.

## 6. Exact finite-link tests and complete remainder

For each ghost offset use the same source-independent rule. Set the
external generating sources to zero only when defining the numerical
local coefficients. Test the complete insertion (11) by its actual
retained-field coefficients of degrees one and three and its real
coarse-link jets at identity. No retained or source degree is removed
from the insertion itself. Use the finite actual periodic patch with
link origins in \(\{-2,-1,0,1,2\}^4\), all four orientations, and
retain every identified link and its exact temporal seam. It has at
most 2500 distinct oriented links.

Use the fixed rational Cayley test
\(U_e(w)=[(1-w_e\cdot w_e)1+2i w_e\cdot\sigma]/
(1+w_e\cdot w_e)\). Every representative in (14) contains at most
six fundamental link factors. Multiplying by
\(\prod_e(1+w_e\cdot w_e)^6\) makes any representative combination
a polynomial of total gauge degree at most
\(12\cdot2500=30000\). Therefore all real coefficient tests through
order 30000 detect every nonzero operator in the actual representative
span. This remains true on small tori after their identifications.

Form the response matrix whose columns are all 1024 literal
representatives and whose rows are those exact normalized Cayley and
retained-field coefficient tests, ordered by degree and then by the
original coordinate order. Choose the lexicographically first maximal
independent columns and then the first square nonsingular row minor.
Apply its exact adjugate inverse to the same rows of (11). Set only
the remaining dependent coefficient labels to zero. This is a fixed
left inverse on the actual independent operator span; every discarded
label is recorded with its exact linear dependence. It does not
discard any field, source, zero mode, or term of the density. If the
actual span is zero, all local coefficients are zero by this rule.

All response entries belong to \(2^{-16}\mathbb Z[i]\). Indeed the
gamma and charge entries are Gaussian integers, the clover and
central factors contribute only \(1/8\) and \(1/2\), the fundamental
generators only \(1/2\), and every Cayley denominator has an integer
power-series expansion. Thus an order-\(r\) nonzero minor has
determinant modulus at least \(2^{-16r}\). An upper bound for each
response entry is

\[
B_0=2^{20}24^{30000}.
\tag{15}
\]

For example, at absolute Cayley coefficient radius \(1/8\), a
fundamental link has row and column coefficient norm at most
\((1+3/64+6/8)/(1-3/64)=115/61<2\). Six factors, all trace,
spin/color and clover sums fit inside \(2^{20}\); extracting a
degree at most 30000 costs at most \(8^{30000}\), below (15).
This is an algebraic word bound, not analyticity of the quantum law.

Take the actual quantum input through order 30001 as prescribed in
Section 4. The Cayley coefficient radius \(\rho_C=\rho/8\) suffices:
the right-exponential coordinate is
\(-4w\sum_{n\ge0}(-w\cdot w)^n/(2n+1)\), whose each component coefficient
sum is at most \(4\rho_C/(1-3\rho_C^2)\le\rho\).
Finite real chain rules therefore bound each tested quantum response
by \(\rho_C^{-30000}K_B\), where \(K_B\) is the explicit right-hand
side of (13). No analyticity of the smooth collar is asserted.
Since \(r\le1024\), the adjugate and determinant bounds give, per
ghost offset,

\[
\sum_j|c_j|\le
1024^2\,1023!\,2^{16384}B_0^{1023}\rho_C^{-30000}K_B.
\tag{16}
\]

The coefficients depend on the bare parameters and actual torus,
but not on the external row, spectator or its chosen normalization.
The zero-source insertion from which they are extracted is independent
of those choices. All later source coefficients use these same
numbers, the full equation/contact terms in (11), and the unchanged
original generating functional.

Define the remainder by the exact difference between (11) and the
sum of all selected local representatives for all 81 offsets. Its
complete all-degree coefficient norm is bounded by

\[
K_B\left[1+
81\cdot1024^2\,1023!\,2^{16384}B_0^{1023}\rho_C^{-30000}
\,2^{20}e^{625s+180\rho}\right].
\tag{17}
\]

The last factor bounds every full finite-word representative at the
selected retained/source and real-jet radii. The remainder retains
every higher fermion degree, all original-source and gauge-source
contacts, finite Bianchi defects, equation terms and all winding
supports. Equation (17) is a controlled conditional local remainder;
it asserts no relevance gain or smallness of those coefficients.

## 7. Physical support tails and the boundary limitation

Measure the connected supports in coarse cells of physical side
\(3a\). Every fine ghost or original fine source endpoint has an
offset in \(\{0,1,2\}^4\). The difference of two such offsets has
taxi norm at most eight, while two roots in a connected support are
separated by at most \(3a(|X|-1)\). Thus their physical endpoint
distance is at most \(3a(|X|-1)+8a\). If a connected support reaches
physical distance \(R>0\) from that fine ghost, its cardinality is
at least \((R-8a)/(3a)\). Consequently either the complete insertion
or its exact remainder, with its respective bound \(K\) from (13)
or (17), has dimensionless support tail at most

\[
K e^{8s/3}e^{-sR/(3a)}.
\tag{18}
\]

The physical current has its explicit factor \(a^{-7/2}/g\); the
point defect in its divergence has factor \(a^{-9/2}/g\). For the
unchanged common-volume overlap family of
`four_space_balanced_equations.md` (blob
`2360875ccd895312c3a81387a997aa24de145a33`),
\(\beta=3\log(1/a)/\pi^2\), \(g=2\pi/\sqrt{3\log(1/a)}\), the
corresponding physically dimensioned tail in this weighted source norm
is bounded by

\[
\frac{K e^{8s/3}}{g\,a^{9/2}}e^{-sR/(3a)}
\le \frac{\sqrt3 K e^{8s/3}}{2\pi}
               \left(\frac{15}{e s R}\right)^5.
\tag{19}
\]

Equations (18)--(19) use the same weighted original-source norm as
\(K\); they also bound the zero-external-source retained-field
polynomial. To read an unweighted source coefficient, let
\(h_{\eta,j}\) and \(h_{t,\ell}\) be its already declared Grassmann
and real bookkeeping radii. The coefficient of ordered distinct
\(\eta_{j_1}\cdots\eta_{j_q}\) and real monomial
\(\prod_\ell t_\ell^{n_\ell}\) pays exactly the additional factor

\[
\prod_{u=1}^{q}h_{\eta,j_u}^{-1}
\prod_\ell h_{t,\ell}^{-n_\ell}.
\tag{19a}
\]

For the corresponding unnormalized real derivatives, multiply also
by \(\prod_\ell n_\ell!\). The Grassmann extraction retains its
specified order and has no additional factorial. These factors
multiply both (19) and (20); they are not absorbed into a uniform
physical-source claim. The retained \(\chi\) radius is one at this
stage, so retained-field coefficient extraction adds no radius cost.

Here \(\log(1/a)\le1/a\) and
\(\sup_{t>0}t^5 e^{-(sR/3)t}=[15/(e sR)]^5\) give the exact
inequality; the first expression tends to zero as \(a\) tends to
zero at fixed \(R\). On the separately admitted bare Ward-mass family
of `ward_mass_calibrated_domains.md` (blob
`847d363ac6a1bc8c273dcc58bf1f90abe32a4275`),
\(\beta=4\log(1/a)/K_0\), replace \(\sqrt3/(2\pi)\) by
\(1/\sqrt{K_0}\). No coupling trajectory is changed by either bound.
The latter source's \(K_0\in[1,2]\) selects nonzero finite Ward
responses at the already fixed bare mass zero. It supplies no
renormalized-coupling calibration or C16 identification here.

Every physical row dilation remains explicit. For example, a retained
field row acting on \((3a)^{-3/2}\chi\) costs exactly
\((3a)^{-3/2}\) times its dimensionless row norm. A coefficient
with \(r\) such rows costs their product times
\((3a)^{-3r/2}\). If their dimensionless norms are at most one,
the right-hand side of (19) is replaced by

\[
\frac{\sqrt3 K e^{8s/3}}{2\pi\,3^{3r/2}}
\left[\frac{3(5+3r/2)}{e sR}\right]^{5+3r/2}.
\tag{20}
\]

This is a fixed-degree statement. The admitted generating-source
radius for these dilated rows shrinks by \((3a)^{3/2}\); no uniform
all-degree physical-source radius is inferred. Other original row
dilations multiply by their actual anchored row and derivative norms.
Physical smearing multiplies by its actual lattice \(L^1\) sum.
Neither (19) nor (20) performs the remaining retained Berezin integral
or divides by the physical vacuum scalar.

All bounds are uniform on the inherited strict intrinsic coarse
domain and integrate the complete original fine Haar fiber there.
The undivided identity (3) holds also on its complement, including
empty fibers and saturated null-Pfaffian sources. No bounded local
logarithmic insertion is asserted on that complement: the existing
support-boundary counterexample prevents that inference. Its
uncontrolled contribution to a full coarse-gauge/vacuum expectation,
uniform physical source normalization, irrelevant scaling and common
physical current normalization remain missing E08 obligations.

## 8. Source provenance and verification

Historical source commit:
1d383577891aae0fb515c86c5817da9657528b94.
Directory: n1/research/openai_november_reproduction_20261201/overlap.

| Source | Git blob |
|---|---|
| C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md | 8497573c13a93bec3cfa5aca769949ec03b0c01f |
| GUARDED_CHUNK_NETWORK_EXPANSION.md | 076f60f1139c421823687f582f4d9afa046122e6 |
| EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md | 2ab2e6d9431211000d31f548f6ea59e127593e75 |
| REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md | bc584e9c0b2b13110dc5350ff4b01bfa2c514103 |

Current domain and scalar files have blobs
4f776fdb0ac84fb26cc9fa1ad52fb621f1919874 and
bc72f6c2bee444a82cdc8f815768874120553b2f.
The original E01 classification has blob
a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a.
Exact bytes are cached in
/workspace/scratch/5aff62b73364/overlap_dec09b_inputs.

The complete immutable source map and output hashes are in
`complete_quantum_defect_sources_dec09b.json`. Fetch each source at
its recorded repository, commit and path into a cache using the
recorded basename. The four historical C04/C11 files are pinned at
their historical commit because they are absent from the input main;
no current-main replacement is inferred. The original November
`Overlap.lean` source is used only for its unrestricted half-overlap
matrix and Ginsparg--Wilson identity; no restricted fermion space from
that donor is imported.

Replay from the repository root:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_complete_quantum_defect_dec09b.py --source-root /ABSOLUTE/SOURCE_CACHE --source-audit-output /ABSOLUTE/SOURCE_AUDIT.json --output /ABSOLUTE/CHECKS.json
```

The replay checks exact finite Clifford, full exterior, response,
support and precision identities. It does not numerically evaluate
the full gauge integral or the order-30000 response matrix. Their
uniform bounds and finite-degree sufficiency are analytic arguments
above. The actual scalar, both Gaussian source blocks and all 81 fine
ghost roots remain in every formula.

Root supplied the conservative finite-Cayley extraction outline and
the right-frame divergence correction. The distinct analytic reviewer
checked and requested the global artificial-tuple bounds, simultaneous
rough precision, complete path-site norm and finite-jet reserves.
The separate scope reviewer checked the full channel, radius and
support-boundary limitations. These contributions are disclosed;
their signed reviews and any criterion assessment are separate files.
