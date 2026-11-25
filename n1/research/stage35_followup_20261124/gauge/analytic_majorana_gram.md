# A full coefficient Gram bound for background-dependent Majorana covariances

**24 November 2026. Includes positive tree replicas and connected background
supports. No coefficient norm is inferred by squaring a Pfaffian.**

Let \(C_{ij}\) be the full skew covariance of the integrated Majorana field.
The indices include every site, color and spinor coordinate. Suppose it is
represented as a convergent sum of analytic coefficients with finite
connected supports \(Y\) containing its endpoint coordinates. Use any
fixed positive coordinate radii, and let \(\alpha\) enumerate the complete
Taylor monomials in the retained bosonic variables. Assume the complete
weighted scalar-entry row sum obeys
\[
 \sup_i\sum_{j,Y,\alpha} e^{b|Y|}
       |C_{ij;Y,\alpha}|\,r^{\alpha}\le\Lambda,
 \qquad \Lambda\ge1.                                         \tag{1}
\]
Here \(b>0\) is a support exponent and \(r^\alpha\) is the product of the
declared coordinate radii to their monomial degrees. Coefficient functions
of retained compact orbit variables are first bounded uniformly over those
variables. If an infimum over support representations is used, apply the
following argument to any representation satisfying (1) and then take that
infimum. An analogous column bound is useful for endpoint and tree sums,
but the Pfaffian estimate below needs only (1).

## 1. A skew Gram representation multilinear in complete field rows

Let the auxiliary Hilbert space have one orthonormal vector \(e_j\) for
every full field coordinate. Define the analytic row vectors
\[
 f_i=\Lambda^{-1/2}(C_{ij})_j,\qquad
 g_i=\Lambda^{1/2}e_i,\qquad
 v_i=(f_i,g_i),\qquad
 J=\frac12\begin{pmatrix}0&\mathbf1\\-\mathbf1&0\end{pmatrix}.
                                                               \tag{2}
\]
These are auxiliary factorization vectors; no physical field has been
duplicated or integrated out. The pairing in the next identity is complex
bilinear, so the transpose does not conjugate the variables. Skewness gives
\[
 v_i^TJv_j=\frac12(C_{ij}-C_{ji})=C_{ij},\qquad \|J\|=1/2.
                                                               \tag{3}
\]
For arbitrary fixed vectors \(v_1,\ldots,v_n\), with even \(n\), the ordinary
Gram determinant inequality and the finite scalar identity
\(\operatorname{Pf}(A)^2=\det A\) imply
\[
 |\operatorname{Pf}(v_i^TJv_j)|
       \le2^{-n/2}\prod_{i=1}^n\|v_i\|.
                                                               \tag{4}
\]
Indeed each matrix entry is the Hilbert pairing of \(\overline{v_i}\)
with \(Jv_j\); the determinant is bounded by
\(\prod_i\|v_i\|\prod_j\|Jv_j\|\).
Equation (4) is used for ordinary fixed vectors only.

The Pfaffian in (4) is multilinear in the complete row vectors \(v_i\).
Its support/Taylor coefficient expansion can therefore be performed in
those vectors, one row at a time, before applying (4) termwise.
From (1), the sum of the Hilbert norms of all weighted coefficients of
\(f_i\) is at most \(\sqrt\Lambda\), because the Hilbert row norm is
bounded by its scalar-entry sum. The one constant vector \(g_i\) has norm
\(\sqrt\Lambda\). Its endpoint is already present in the field support,
so it needs no new support weight. Thus the coefficient norm of \(v_i\)
is at most \(2\sqrt\Lambda\). Multilinearity and (4) prove the actual
coefficient inequality
\[
 \boxed{\|\operatorname{Wick}_n(C)\|_{\rm coefficient,\,b}
                           \le(2\Lambda)^{n/2}.}              \tag{5}
\]
The norm in (5) is an attachment norm relative to the union of original
interaction supports, whose field endpoints have already been charged.
Only added covariance/background supports are counted here. If (5) is
instead used as a standalone norm charging the original singleton
endpoints as well, multiply its right side by \(e^{bn}\). This distinction
is explicit so the constant vectors in (2) do not receive a hidden free
endpoint weight.
When different coefficient choices produce the same Taylor monomial or
support union, combining them only decreases this absolute upper bound.
The support weight is submultiplicative under unions. This proof does not
use the false implication that a bound on the coefficient norm of a square
bounds the coefficient norm of its square root.

## 2. Positive interpolation and arbitrarily many vertices

In a positive tree interpolation, the covariance between replicas with
vertex labels \(a,c\) is \(s_{ac}C_{ij}\), where the real matrix \(s\) is
positive semidefinite with diagonal one. Choose real unit vectors \(w_a\)
with \(w_a^Tw_c=s_{ac}\). Replace both \(f_i\) and \(g_i\), for the field
at vertex \(a\), by their tensor products with \(w_a\).

Equations (3) and (4) then give exactly the interpolated covariance.
The norm of every coefficient vector is unchanged, because \(\|w_a\|=1\).
Consequently (5) holds with exactly the same constant for every number of
vertices and every interpolation parameter. No sum over replica labels
enters \(\Lambda\). In particular the estimate does not acquire a power
of the number of interaction vertices.

This is stronger than bounding pairings by the scalar covariance row sum
after replication: that row sum can grow with the number of replicas and
is not the estimate used here.

## 3. Connected support and external shifts

In the expansion of (2), every nonconstant coefficient row \(f_i\) is
assigned a finite connected support containing its original endpoint
\(i\). A term of the residual Pfaffian is therefore supported on the union
of such pieces and the original field endpoints. Once the interaction
vertices have been joined by the actual tree covariance supports, every
residual piece attaches to that already connected union. It cannot create
an unattached background component. Every nonzero scalar contraction also
joins its other field endpoint; no endpoint is removed.

An external analytic field shift of coefficient radius \(h_{\rm ext}\)
can be expanded before the expectation. The same coefficient argument
then bounds a residual polynomial of original degree \(n\) by
\[
 (\sqrt{2\Lambda}+h_{\rm ext})^n.                             \tag{6}
\]
Thus the complete Majorana tree proof in
non_gaussian_majorana_interface.md applies after replacing its residual
Gram radius by \(\sqrt{2\Lambda}\) and its tree-edge row bound by the
actual connected covariance coefficient bound. All even degrees, scalar
vacuum terms and source marks remain.

There is one additional rooting cost when the declared final root lies
inside a newly attached residual support instead of on an original
interaction or tree support. Assign that piece to its field endpoint and
spend a reserved support exponent on the endpoint-to-root distance. There
are at most \(12|Y|\) fine field endpoints at a vertex supported on \(Y\).
A spare vertex exponent pays this count through
\(12|Y|e^{-a|Y|}\le12/a\), and the endpoint-position sum is bounded by
\(((1+e^{-a})/(1-e^{-a}))^4\). The input and covariance support exponents
must explicitly reserve this loss; it is not free. In the curved assembly
we use input weight \(e^{1024a|Y|}\), covariance attachment weight
\(e^{128a|Y|}\), and the base tree lemma of section 3 in
non_gaussian_majorana_interface.md at its parameter \(8a\).
That base lemma requires \(e^{8(8a)|Y|}=e^{64a|Y|}\); the already specialized
source-substitution statement in its section 4 is not reapplied as though
its parameter had never been rescaled. The unused input exponents pay
the additional residual rooting and support substitutions. A conservative extra multiplicative rooting
factor is
\[
 1024(1+a^{-1})e^{4a}
       \left(\frac{1+e^{-a}}{1-e^{-a}}\right)^4.
                                                               \tag{7}
\]

Equation (1) is a substantive input. Pointwise inverse decay does not
supply it. The finite-support inverse construction, composed with the
connected stationary mean, must provide this actual coefficient norm
before (5) is used in the curved integration theorem.
