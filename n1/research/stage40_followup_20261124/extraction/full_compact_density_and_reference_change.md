# The whole compact density, exact scalar references and the extraction boundary

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, hierarchical-source/extraction agent.**

Separately attributed AI reviews:
[root-agent review](../integration/compact_interaction_independent_review.md)
and
[compact-covariance-agent review](../compact/global_interaction_independent_review.md).

This note supplies an explicit bound for the **entire** compact integral.
It also records its volume dependence, which prevents interpreting it as
the rooted connected estimate required by C13.

Use the actual first Wilson block and the global interaction theorem in
[`global_compact_interaction_algebra.md`](global_compact_interaction_algebra.md).
The mass interval is `|m|<=1/2592`; the whole Majorana field and all
original source marks remain. The positive fine Pfaffian is the exact
lifted factor, not the physical retained Pfaffian.

## 1. Keep the total scalar energy exact

Suppose a complete current density is written with a gauge reference
`S` and a complete interaction. Denote its unmarked zero-fermion
coefficient by `V_empty(U)`. Define its total real scalar energy by the
exact combination

\[
 S(U)-g^2V_{\emptyset}(U).                                    \tag{1}
\]

Every other coefficient stays in the complete activity `V` of the
companion theorem. This is an identity between two factorizations; both
parts are retained. Marked zero-fermion coefficients are still activities,
so no contact term is absorbed into an unmarked normalization.

Let `K(bar U|U)` be the complete normalized 81-path gauge kernel,
including its actual link-by-link denominator. Include every nonroot
forest Haar variable in `dH(U,Omega)`. For any fixed retained compact
field define

\[
\begin{aligned}
 Z_{\rm lift}(\bar U)
 &=\int dH(U,\Omega)\,K(\bar U\mid U)
    e^{-S(U)/g^2+V_{\emptyset}(U)}
       \frac{\operatorname{Pf}(CL(U))}{\operatorname{Pf}C},\\
 d\mu_{\bar U}(U,\Omega)
 &=\frac{dH(U,\Omega)\,K(\bar U\mid U)
    e^{-S(U)/g^2+V_{\emptyset}(U)}
       \operatorname{Pf}(CL(U))/\operatorname{Pf}C}
          {Z_{\rm lift}(\bar U)}.                              \tag{2}
\end{aligned}
\]

For a finite real scalar energy, this is a strictly positive finite
normalization and a probability measure on the full compact domain.
No arbitrary-exterior conditional supremum is asserted. Root frames are
parameters, not extra Haar integrations.

The exact complete coarse density relative to coarse Haar and the
original oriented Berezin measure is

\[
\begin{aligned}
 \rho_{\rm out}(\bar U,\chi,\eta)
 ={}&3^{-6V_c}Z_{\rm lift}(\bar U)\,
 \mathbb E_{\mu_{\bar U}}
  \exp\left[
     -\frac12\chi^TCD'(U)\chi
     +\sqrt3\eta_*^TG(U)Q^\dagger\chi \right.\\
 &\hspace{39mm}\left.
     -\frac12\eta_*^TG(U)C^{-1}\eta_*
     +W(U,\chi,\eta)\right].                                 \tag{3}
\end{aligned}
\]

In particular all orbit-dependent cross and contact terms remain inside
the **same** compact expectation. Its scalar `W` coefficient is also
inside that expectation. Equation (3) does not factor a forest-dependent
source Gaussian out of its Haar integral.

## 2. A normative bound for the entire integral

At retained radius two use the full projective exterior norm of C10,
including every mark at its declared radius. It is dominated by the
canonical coefficient norm in the companion theorem. Write `V_f=81V_c`
for the number of fine sites.

The exact complete retained matrix has `||D'(U)||<=6` on every compact
field throughout the signed mass interval; see
[`coarse_source_bound.md`](../../stage35_20261124/quartic/coarse_source_bound.md),
equations (2)–(10). There are `12V_c` retained coordinates. The full
two-form and its exponential therefore obey

\[
 \left\|\frac12\chi^TCD'\chi\right\|_2
 \le\frac{2^2}{2}\|CD'\|_1
 \le\frac{4}{2}(12V_c)6=144V_c,
 \qquad
 \left\|e^{-\chi^TCD'\chi/2}\right\|_2\le e^{144V_c}.         \tag{4}
\]

Here `|| . ||_1` is the matrix trace norm; the full skew matrix is
estimated, with every spinor and color coordinate. Its use in a norm
estimate removes no field direction.

For the complete local source map norm `r<=1` and the constants of the
companion theorem, the actual connected support products give the safe
rooted bound

\[
 \left\|\sqrt3\eta_*^TGQ^\dagger\chi
       -\frac12\eta_*^TGC^{-1}\eta_*\right\|_{4a,2,s,\rho}^{\rm rooted}
 \le100C_{\rm sub}\Lambda(Q_{\rm row}+1)(r+r^2).               \tag{5}
\]

This is the same complete row/column/root product estimate used for the
central source in the reviewed C11 assembly. It uses the global compact
norms of the factors here, with all forest dependence included. It has
no dependence on the number of source marks when their declared full
map norm `r` is uniform.

If a connected activity has rooted norm at most a number, the sum of
all its coefficient norms over a finite lattice is at most `V_f` times
that number. Apply this to (5) and to the companion theorem's (11).
Submultiplicativity, positivity of (2), and the triangle inequality give
the explicit whole-compact bound

\[
\boxed{
 \frac{3^{6V_c}}{Z_{\rm lift}(\bar U)}
       \|\rho_{\rm out}(\bar U,\cdot,\cdot)\|_{2,\rho}
 \le
 \exp\left\{
 144V_c+81V_c\left[
   100C_{\rm sub}\Lambda(Q_{\rm row}+1)(r+r^2)
       +\frac{C_F\epsilon}{1-8B_f\epsilon}
                 \right]\right\}.}                          \tag{6}
\]

Equation (6) holds for every retained real compact field, including
rough fields, with the full gauge integral in (2)–(3). The positive
constants do not depend on the volume or that retained field. The
**bound itself is exponential in the volume**. It is a density norm,
not a rooted connected logarithm norm. It provides no common complex
zero-free radius for the gauge-averaged scalar normalization.

For a specified finite source list one can alternatively use its complete
weighted Hilbert-row sum

\[
 A_F=\sum_l\rho_l\sup_{U,\Omega}\|F_l(U,\Omega)\|_2.
                                                                    \tag{7}
\]

The exact pointwise bounds `||GQ^dagger||<=72` and `||G||<=2592`
give, at the same retained radius,

\[
 \|\text{source cross term plus contact}\|_{2,\rho}
 \le144\sqrt3 A_F+1296A_F^2.                                 \tag{8}
\]

Thus in (6) the extensive contribution from (5) can be replaced by
(8). For a full site-source family (5) is the useful local bound;
the Hilbert-row sum (7) may be extensive and is not substituted for
the declared local source norm. Every source coefficient remains in
both estimates.

## 3. A positive reference change leaves this scalar weight unchanged

Let `S^+` be the globally positive reference of the other active packet,
or any other specified real compact reference. The exact identity is

\[
\begin{aligned}
 &e^{-S/g^2+V_{\emptyset}+V}
 =e^{-S^+/g^2+
          [V_{\emptyset}+(S^+-S)/g^2]+V},\\
 &S^+-g^2[V_{\emptyset}+(S^+-S)/g^2]
      =S-g^2V_{\emptyset}.                                  \tag{9}
\end{aligned}
\]

Consequently the entire scalar weight, `Z_lift`, the probability law
(2), all source coefficients in (3), and the non-Gaussian fine-fermion
bound are identical. No reference partition ratio has been set to one.
The quantity `(S^+-S)/g^2` need not be small in a global compact norm;
it is retained in the exact scalar energy (1).

If the new positive reference is to prove concentration of the physical
weight, the actual changed scalar coefficient must still be estimated
relative to that reference. Positivity of `S^+` alone is insufficient:
the identity (9) preserves the whole old scalar energy, including any
negative contribution of its changed coefficient. This avoids a circular
claim that changing the factorization improves the physical probability
law without bounding the compensating term.

## 4. Exact forest symmetry and the physical normalization

The unaltered forest map is the one in the previously derived symmetry
identity. If a microscopic transformation changes `Q` to `Q'`, its
normalized Majorana kernel changes by the complete insertion

\[
 K_{Q'}=K_Q\exp\left[
  \sqrt3\chi^TC(Q'-Q)\lambda
  -\frac12\lambda^TC(Q'^\dagger Q'-Q^\dagger Q)\lambda\right]. \tag{10}
\]

The corresponding ratio of the two normalized gauge kernels remains
inside the gauge integral. All terms of (10), including its complete
finite exponential and the induced original-source substitution, fit
the full coefficient algebra; their norm need not be small on a rough
field. This note neither removes the insertion nor imposes an ordinary
microscopic permutation on the asymmetric retained field. No new
averaged fermion block is needed for the present bound.

After retained Berezin integration, the physical scalar normalization
is exactly

\[
 Z_{\rm physical}
 =3^{-6V_c}\int d\bar U\,Z_{\rm lift}(\bar U)
  \mathbb E_{\mu_{\bar U}}
   \int d_C\chi\,
     e^{-\chi^TCD'(U)\chi/2+W(U,\chi,0)}.                    \tag{11}
\]

At `V=0` the inner integral is the complete retained Pfaffian with its
original orientation. At nonzero `V` it is the complete non-Gaussian
polynomial integral. Replacing either by a positive fine determinant
would change (11). Equation (6) neither bounds the ratio of an absolute
normalizer to (11) nor proves physical mass tuning or source uniformity.

## 5. The connected-logarithm advance and the remaining C13 interface

The source-free quadratic dependence on the fine field in (3) already
has a non-small compact norm at `V=0`. Its fourth retained coefficient
in the logarithm is a connected covariance of two complete quadratic
responses. Higher coefficients contain the corresponding full gauge
cumulants. These statements are exact finite exterior identities, not
an approximation by the mean matrix.

The connected representation of the complete expectation in (3) is now
proved at each fixed real coarse background in
[one_copy_connected_logarithm.md](one_copy_connected_logarithm.md),
with the actual parameter choice in
[one_copy_parameter_selection.md](../quartic/one_copy_parameter_selection.md).
It includes the base quadratic, scalar normalizer, all source contacts
and a complete non-Gaussian input ball. Its two tree estimates and the
one-copy integrated bad collars supply a rooted spatial bound summing
every degree. The
[independent logarithm review](../compact/one_copy_logarithm_independent_review.md)
and [parameter review](one_copy_parameter_independent_review.md)
state their distinct scopes. This result is not inferred by taking
the logarithm of the extensive bound (6).

This is not an automatic appeal to the entire later C15 induction:
a one-step full compact theorem in the actual joint norm would suffice
for the one-step extraction. C15 additionally has to show that the
actual output meets the next stronger global scalar, covariance,
source-radius and interaction hypotheses. That membership is not
assumed in the new one-step logarithm theorem.

The new
[`replica-swap theorem`](../quartic/replica_swap_percolation.md)
adds a product-reference representation and quantitative local-factor
oscillation estimates to the simultaneous marginal tails. Those extra
hypotheses give the independently checked two-observable covariance
estimate and its actual Wilson specialization. The complete
[quartic review](complete_quartic_independent_review.md) records that
result. The all-degree step is supplied by the distinct one-copy
construction above.

The remaining C13 condition is actual local analytic dependence on
the coarse background, including the dependence of each bad-block
measure on its mean and whitening coefficients. The new
[original-variable coarse-response theorem](original_variable_coarse_response.md)
also proves a positive-radius local Taylor-response expansion on
each fixed patch. As explained in its final section and the
[independent scope review](../compact/coarse_response_scope_review.md),
uniform patchwise response bounds do not yet give the required
intrinsic, background-supported coefficient functions throughout
the coarse family. The complete gauge-covariant normal form and
that precise support gate remain part of unchanged C13 acceptance.
