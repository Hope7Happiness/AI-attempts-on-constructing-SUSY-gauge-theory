# Why a full marginal tail cannot become a uniform conditional tail

**24 November 2026. Exact counterexample on the unchanged compact Wilson fiber.**

The unrestricted bad-link estimate in
[`ruelle_probability_application.md`](ruelle_probability_application.md)
is a marginal estimate under the actual normalized lifted law. Replacing
it by the same bound conditional on every exterior configuration would
be false. The following construction identifies the distinction exactly.

Use a fine torus with periods divisible by three and at least six.
Keep all forest and fixed last links equal to identity, so every coarse
edge remains identity. The distinguished free link starts at
`(1,1,1,1)` and points in direction zero. Put the following six other
free links equal to minus identity, and all remaining exterior links
equal to identity:

| Initial vertex | Direction |
|---|---:|
| `(1,0,1,1)` | 0 |
| `(1,1,0,1)` | 0 |
| `(1,1,1,0)` | 0 |
| `(1,1,1,1)` | 1 |
| `(1,1,1,1)` | 2 |
| `(1,1,1,2)` | 0 |

The exact finite calculation in
[`verify_rough_exterior.py`](verify_rough_exterior.py) checks that all six
links are free and that each of the six plaquettes incident to the
distinguished link has exterior staple minus identity. Its certificate
is [`rough_exterior_certificate.json`](rough_exterior_certificate.json).

If the distinguished link is `exp(u)`, its complete conditional Wilson
energy, up to a field-independent exterior constant, is therefore

\[
 S_{\rm conditional}(u)
 =24\left(1+\cos\frac{|u|}{2}\right).
 \tag{1}
\]

It equals zero at minus identity and equals 48 at identity. Fundamental
center signs are invisible to the adjoint Wilson matrix, so the
*complete* fine Pfaffian satisfies

\[
 \mathcal W_f(-e^v,m)=\mathcal W_f(e^v,m).
 \tag{2}
\]

This does not remove any color or fermion variable. It is an exact
identity of the unchanged complete matrices, since their every
adjoint transport is identical.

For `0<r<=pi`, the event `|u|<r` has energy at least
`24(1+cos(r/2))`. In its conditional normalization, integrate the
cube `U=-exp(v)` with each Pauli coordinate of `v` between minus
`g` and `g`, for `0<g<=1`. On this cube

\[
 S_{\rm conditional}(-e^v)
 =24\left(1-\cos\frac{|v|}{2}\right)
 \le3|v|^2\le9g^2.
 \tag{3}
\]

The cube's normalized Haar measure is at least `2g^3/pi^4`.
The complete one-link fine-Pfaffian comparison costs at most
`25920^8` between the numerator upper bound and denominator lower
bound. Thus the actual lifted conditional probability satisfies

\[
 \boxed{
 \mathbb P_{\rm lift}(|u|<r\mid\text{displayed exterior})
 \le\frac{25920^8e^9\pi^4}{2g^3}
       \exp\left[-\frac{24(1+\cos(r/2))}{g^2}\right].}
 \tag{4}
\]

In particular the conditional probability that the distinguished
link lies outside any such fixed-radius vacuum neighborhood tends
to one as `g` decreases. This is compatible with the marginal
bound: the specified rough exterior is itself expensive under
the full law. By continuity of the finite conditional integral,
the same failure persists on open exterior neighborhoods, which
have positive Haar and positive lifted measure at every positive
coupling. It is not an artifact of conditioning on an isolated
measure-zero configuration.

Therefore a pointwise supremum over arbitrary exteriors cannot be
substituted for the exterior integral in equation (12) of the
Ruelle application. A complete contour construction must retain
the cost of the surrounding rough cluster or a corresponding
conditional boundary weight. The actual full-law compact
covariance and all-scale source activities remain separate
obligations.
