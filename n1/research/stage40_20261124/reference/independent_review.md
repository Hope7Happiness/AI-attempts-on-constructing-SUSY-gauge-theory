# Independent AI scope review: positive compact reference

**24 November 2026. Reviewer: GPT-6 Astra Pro, compact-complement agent;
human operator: Li Botao. Author under review: GPT-6 Astra Pro, root agent.**
This is a separately attributed internal AI review. It is not external
human refereeing or a machine-checked proof.

**Decision:** accept the reference theorem, equations (2)–(20) of
[positive_compact_reference.md](positive_compact_reference.md), under its
explicit pinned symbol and path inputs. The result supplies no C12–C17
completion by itself. No ledger weight or criterion changes.

## Inputs checked

The prior reference has the complete orientation multipliers
`alpha/361 <= K_j <= 19/alpha^2`, their common complex strip and bound,
and `K_0=1`. Its paths retain all integer windings and satisfy the
reversal relation. The input is the cited loop-reference note at
`724a2c5c7779f23ca1ae4438220ff155008e53eb`; the present review checks the new
construction from those inputs, not a new derivation of the repeated
free covariance.

## Analytic square root and compact positivity

The complex-coordinate disk used for Cauchy's estimate stays inside the
input strip: `delta/4 + delta/2 < delta`. The derivative bound is
`2 M_K/delta`. The selected strip therefore gives the complete margin

\[
 \frac\alpha{361}-\frac\alpha{1444}-\frac\alpha{722}
 =\frac\alpha{1444}>0.
\]

The positive-half-plane square root is single valued and periodic.
Reality and evenness give real even Fourier coefficients. Four contour
shifts by `delta_+/8` have total imaginary one-norm `delta_+/2`, strictly
inside the allowed strip, so the displayed decay is valid uniformly in
depth. This is a function of the entire scalar multiplier; no physical
field direction is removed.

Every term in the covariant convolution (7) is Hermitian on real links,
even when its real scalar coefficient is negative. The required middle
term is `Tr[(full Hermitian matrix)^2]`; the note explicitly rules out
reading it as `(Tr[full matrix])^2`. Its positivity is therefore valid on
all compact configurations. Put `c=alpha/722` only for this review's
arithmetic. At a single plaquette,

\[
 2c(1-w^2)+2(1-w)^2-4c(1-w)=2(1-c)(1-w)^2\ge0.
\]

Adding the complete positive matrix squares proves the stated global
lower bound. At `j=0`, the square-root coefficient is supported at zero
displacement and has square `1-c`; the exact original Wilson action is
recovered, including its value at a center plaquette.

## Hessian, windings and full nonlinear locality

At a flat background the curvature matrix vanishes. A transport
variation cannot contribute to quadratic order because it multiplies
that zero curvature. The real even coefficient and reversal-symmetric
path rule make the flat covariant convolution self-adjoint. Its square
has multiplier `K_j-c`; the explicit local `c` contribution then restores
the full `H_j`, including flat zero directions and every alias.

This argument needs all winding paths. On the infinite cover, the
concatenated paths have their exact endpoint displacement and a flat
connection identifies their transports. Reducing endpoints modulo a
period before keeping those winding factors would not establish the
holonomy statement. The proposed action keeps them.

The middle term has four complete Wilson words for each pair of
displacements, with total normalized-trace coefficient at most
`2 |a(y)a(z)|`. Their connected support has at most
`2(|y|_1+|z|_1)+8` possible root positions. The factor 12 in the rooted
bound is `6` orientations times `2`. The local scalar terms of the
`f^2` and quartic pieces are retained, with coefficients bounded by
`48c+192`. The double geometric sum (16) equals
`2 q d/dq[((1+q)/(1-q))^8] + 8((1+q)/(1-q))^8` exactly.

The Pauli word coefficient majorant `exp(3s length/2)` supplies the
stated analytic domain `2a+3s<sigma_+`; it keeps every Taylor degree.
Inverse words, rather than conjugation of complex variables, give the
holomorphic continuation.

## Difference formula and its bounds

Reindex the positive-square term with `x=r+y`, `t=z-y`. Cyclicity of the
trace and the reversal path relation give precisely the broken transport
`P_(x,-y) P_(x-y,y+t)` in (17). The coefficient convolution
`sum_y a(y)a(y+t)=K_j(t)-c 1_(t=0)` is valid because `a` is even. This
proves the complete difference expression, including its scalar
normalization and sign.

The broken and direct paths have the same endpoints on the infinite
cover. Their combined closed length is at most
`2(|y|_1+|y+t|_1)`. Sorting and canceling its coordinate steps gives a
noncommuting plaquette filling with at most four times the squared sum
of those lengths; the displayed bound is conservative. It is applicable
also on a torus because the closed displacement on the cover is zero.

For matrices `A,B` and unitary transports `P,Q`,

\[
 \|PBP^\dagger-QBQ^\dagger\|_{\mathrm{HS}}
 \le2\|P-Q\|\,\|B\|_{\mathrm{HS}}.
\]

Applying this inequality to the trace prefactor `1/4`, then using
`2 ab <= a^2+b^2` and summing the translated endpoints, gives exactly
the coefficient `2 epsilon (M_K+c)` in (18). The statement is about
the actual compact action difference, not a normalized expectation.

At a flat center the two curvature factors each vanish to first order
and the transport difference also vanishes; the total degree is at
least three. For a common support of the two words, the number of
vertices is at most `2(|y|_1+|z|_1)+8`: the two broken arms and the
direct connecting path have total edge count no greater than twice
the sum of the arms, plus the two plaquettes. Thus the cancellation
of degrees below three can be used in the stated rooted support norm.
The coefficient in (19) follows from

\[
 24\frac{(3/2)^3}{6}=\frac{27}{2}.
\]

The scale power after `s=g^(7/8)` is exactly `s^3/g^2=g^(5/8)`.
The note correctly confines this assertion to a flat-center analytic
norm. A curved-center statement cannot be obtained by forgetting its
linear and quadratic background terms.

Finally the density identity (20) has the correct sign:
`-S_j^+/g^2 + (S_j^+-S_j)/g^2 = -S_j/g^2`. It is coefficientwise
before integration and retains all Majorana fields and sources.

## Remaining acceptance conditions

The new reference has a globally coercive compact gauge part, the
correct repeated free Hessian, and explicit complete local coefficients.
The actual full blocked interaction still needs its own bound after
the exact change of reference. No later-depth all-compact fermion gap,
curved relative normalization theorem, full complement connected
expansion, or interacting output induction follows from this review.
Those exclusions match the author's stated scope. This result is a
substantive bounded input; C12 remains partial and receives no new point.

**Addendum from the same compact-complement reviewer.** Equation (21) also
passes: \(V_g\ge0\) and \(0<\alpha/722<1\) give
\(S_j^++\sum V_g\ge(\alpha/722)(S_W+\sum V_g)\), and
\(722\cdot1704=1230288\). The all-coarse relative-link distance bound is
unshifted and supplies no curved normalized or later-fermion conclusion.
No finite-range cut decomposition of \(S_j^+\) is inferred.

## Separate AI review of the small-chart/global-complement obstruction

**Reviewer:** GPT-6 Astra Pro, quartic subagent. **Author reviewed:**
GPT-6 Astra Pro, root agent. **Human operator:** Li Botao.
This additional section is an independent internal AI review of
[small_chart_global_boundary.md](small_chart_global_boundary.md), not an
extension of the preceding reviewer's attribution.

**Decision:** accept equations (1)–(6) and their stated scope after the
two norm-interface corrections below. This is a counterexample to a
universal implication from the C11 chart norm alone, not a counterexample
to the original physical Wilson theory or a new milestone completion.

### Literal C11 input norm and the repairs made in review

The first draft bounded only fine-coordinate variations around a flat
center and assigned each term to four fine vertices. The literal C11
norm also controls coarse analytic coefficients and includes the support
of their background variables. Those missing dependencies could not be
ignored when claiming membership in its complete input ball.

The revised proof includes at most four fine exponential factors and
four coarse exponential factors per plaquette. In the pinned stationary-
mean input, \(\delta_*\le\delta_c/4\le1/4\). Its fine radius obeys
\(2r_*\le1/3840\), and its coarse radius is at most
\((2^{21}\pi^2)^{-1}/384<1/384\). Hence

\[
 s_f+s_c<\frac{11}{3840}<\frac1{48},\qquad
 \frac{\delta_*^2}{2}+e^{6(s_f+s_c)}-1
 \le\frac1{32}+\frac17=\frac{39}{224}<1.
\]

The scalar deficit at a real staircase center is exactly half the
squared fundamental plaquette chord. Operator norms of every generator
and unitary center factor give the coefficient majorant uniformly over
all compact forest and root frames. The proof does not claim invariance
of a canonical absolute coefficient norm under arbitrary unitary changes
of variables.

For a plaquette starting in cell \(X\) in plane \(\mu,\nu\), the revised
support is the union of the four complete cells with roots
\(X,X+\mu,X+\nu,X+\mu+\nu\). This contains every fine endpoint,
staircase coarse edge, its three-step root path, and the relevant internal
forest paths. It is connected and has at most 324 fine sites. A fixed
fine site belongs to one cell; for each of six planes there are at most
four possible initial cells and 81 initial fine sites per cell. Thus the
incidence bound is exactly the stated sufficient number 1944. Periodic
identifications can identify cells or terms but cannot increase this
overcount. The weight is at most \(e^{1024a\cdot324}=e^{331776a}\).

Submultiplicativity now applies in the full fine/coarse coefficient
algebra, with all degrees retained, and proves the actual C11 norm bound
\(\epsilon(39/224)^N\le\epsilon\). The chosen interaction is scalar,
so the complete exterior/source norm introduces no additional radius
factor. Explicit positive \(\epsilon\) and \(g\) are chosen within the
source theorem's parameter rectangle.

### Sign, compact probability, and full Majorana density

The C11 density contains `+V` in its exponent. The candidate interaction
is nonnegative on real compact fields, and grows like \(2^N\) on the
specified central-link field. It therefore enhances that field's weight;
the sign in the probability estimate is correct. On a torus with every
fine period at least three, the six incident plaquettes are distinct and
have scalar trace minus one. Their Wilson cost is \(6\cdot8=48\), while
their interaction sum is
\(\epsilon2^N/(324e^{331776a})\).

The statement is explicitly at the first Wilson step and bare mass zero.
Adjoint transport is unchanged by the single fundamental center sign,
and the forest coisometry is unchanged in these coordinates. The entire
lifted matrix and its full Pfaffian therefore equal their vacuum values
at that field. The retained physical Pfaffian is not divided out or
replaced by a determinant surrogate. The argument uses only the positive
lifted scalar law with its exact compact-kernel normalizers.

At fixed finite volume and fixed positive coupling, every base factor is
continuous and strictly positive near that field. A fixed open neighborhood
with one plaquette deficit at least \(3/2\) has positive base integral.
On the actual GOOD integration set, the complete chart bound gives each
deficit at most one. Bounding the numerator by the base GOOD integral
times its uniform interaction bound, and the denominator by that fixed
neighborhood integral times \(\exp[\epsilon(3/2)^N/(1944e^{331776a})]\),
gives exactly equation (6). Its limit is zero because \(\epsilon>0\).

All candidate actions are finite entire local polynomials on the same
compact SU(2) field space. The construction removes no topological or
rough-field sector and changes no fermionic measure or source convention.
It does change the candidate scalar interaction, and the author expressly
does not identify those candidates with actual successive Wilson outputs.
The bare physical input remains zero interaction in this factorization.

### Scope retained

The result proves that a complete small-chart norm, even one tending to
zero with \(N\), cannot by itself supply a uniform compact-complement
estimate over its whole candidate class. An actual physical induction may
still succeed by proving an additional global constraint on its generated
outputs. This review accepts precisely that distinction. It supplies no
uniform interacting covariance, physical continuum limit, or scoring
increment.
