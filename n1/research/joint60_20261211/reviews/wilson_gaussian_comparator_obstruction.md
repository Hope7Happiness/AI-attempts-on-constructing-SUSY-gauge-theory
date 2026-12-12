# A complete Gaussian control for the proposed Wilson four-source witness

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
internal agent /root/acceptance_audit.
Date: 11 December 2026, Asia/Shanghai. Research input:
30547abd7e244914dc7db866fa854e93794b83bb.
Route under review: Wilson–Majorana; unchanged criterion D05.
This note diagnoses a proposed comparator. It requests no score change.

## 1. The unchanged question

D05 requires a separated renormalized observable incompatible with the
complete relevant Gaussian/Wick hierarchy, with independently fixed
two-point data and composite prescriptions. A nonzero connected composite
correlation is explicitly insufficient.

The proposed argument was to combine a strictly positive separated
color-singlet bilinear correlation with the vanishing of raw colored
gluino two-point functions after local gauge integration. The latter
vanishing does not make a zero connected Wick comparator valid.
A complete free Wilson–Majorana field, expressed in independent local
gauge frames, already has both properties. All crossed Wick contractions
must be taken before the gauge-frame average.

## 2. Pinned full-field input and the Gaussian control

Use the original Wilson notation \(\lambda,C,\kappa,F_\kappa,
\mathcal T,\mathcal O,\widehat{\mathcal O}_\kappa\) and its original
negative quadratic exponent. The source dictionary is:

- [source_transfer_theorem.md] at commit
  dca73e7869c364b5a1a712f1da1ce65a6974ef6a,
  path n1/research/stage25_20261124/source_transfer_theorem.md,
  Git blob 75324f1cb1179284b54652d2eb2dc8f16e2087a5,
  Sections 1–2 and 5.
- [wilson_source_compatibility.md] at commit
  724a2c5c7779f23ca1ae4438220ff155008e53eb,
  path n1/research/stage35_followup_20261124/sources/wilson_source_compatibility.md,
  Git blob 50b42ec89ef245ab6de16727ec9f6831679ddab8,
  Sections 1–2 and 5–7.

[source_transfer_theorem.md]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md
[wilson_source_compatibility.md]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/724a2c5c7779f23ca1ae4438220ff155008e53eb/n1/research/stage35_followup_20261124/sources/wilson_source_compatibility.md

Take a finite periodic spatial box, ordinary antiperiodic fermion time
of even length \(N_t\), and \(0<\kappa<1/6\). For the negative control
only, first fix every gauge link to the identity. The original Wilson
fermion functional is then a full Gaussian. Its field still has
\(12V\) original Majorana coordinates, and its coherent representation
has every one of the source's \(6V_s\) canonical modes. The free
single-slice transfer is \(F_\kappa(1)\); any common positive gauge
constant cancels from its normalized trace. By the source's equation (3)
this finite-dimensional matrix is strictly positive and invertible.

Below, the subscript “free” denotes precisely this fixed-link Gaussian
and its complete original source prescription. The subscript “orbit”
denotes its gauge-frame average specified in the next section. Neither is
asserted to be the interacting Wilson compact gauge measure. They are
comparison controls for a claim about distinguishing a theory from a
Gaussian theory.

Choose a nonconstant, reflection-real, gauge-invariant quadratic slice
polynomial \(\mathcal O\), with its full spinor and color contractions,
and subtract its free thermal expectation as a scalar. Thus
\(\widehat{\mathcal O}_\kappa\) is Hermitian and its thermal expectation is
zero. The scalar subtraction is fixed before comparing the two descriptions.

The source map is injective. Indeed, the coefficients of the full
coherent outer product form a basis dual to all monomials in the complete
slice Grassmann algebra under the nondegenerate Berezin pairing.
Multiplication by its Gaussian weight, whose scalar coefficient is one,
is invertible on that algebra. Conjugation by \(F_\kappa^{-1/2}\) is also
invertible. Therefore a nonconstant polynomial cannot have a scalar
canonical image. The centered \(\widehat{\mathcal O}_\kappa\) is nonzero.
Reflection-real invariant quadratics exist: apply the source's
reflection/adjoint involution to a nonzero color-singlet quadratic and
take its real or imaginary Hermitian combination. At least one combination
is nonzero; the original four-spinor field remains intact.

For every integer \(0<t<N_t\), the exact source transfer identity gives

\[
\begin{aligned}
\langle \mathcal O(t)\mathcal O(0)\rangle_{\rm free}
&=
\frac{
 \operatorname{Tr}\!\left[
 \mathcal T^{N_t-t}\widehat{\mathcal O}_\kappa
 \mathcal T^t\widehat{\mathcal O}_\kappa\right]}
 {\operatorname{Tr}\mathcal T^{N_t}}\\
&=
\frac{
 \left\|\mathcal T^{t/2}\widehat{\mathcal O}_\kappa
            \mathcal T^{(N_t-t)/2}\right\|_{\rm HS}^{\,2}}
 {\operatorname{Tr}\mathcal T^{N_t}}
>0 .
\end{aligned}
\tag{1}
\]

Here the trace and Hilbert–Schmidt norm are on the complete finite
fermion Fock space of this free control. The second equality is cyclicity
of the finite trace. Strictness follows from invertibility of both
transfer factors and nonzero \(\widehat{\mathcal O}_\kappa\).
There is no restriction to a ground-state eigenspace or to selected
spinor/color modes. Equation (1) is a separated connected composite
correlation in a Gaussian theory.

## 3. Independent gauge frames preserve every physical coefficient

Use an independent normalized SU(2) Haar variable \(h_x\) at every
spacetime site, periodic across the temporal seam. Apply the ordinary
gauge transformation to the entire free field and its identity links:

\[
 \lambda(x)\longmapsto \operatorname{Ad}(h_x)\lambda(x),
 \qquad
 U_{xy}=1\longmapsto h_xh_y^{-1}.
\tag{2}
\]

The adjoint matrix in (2) acts on the whole color factor and as the
identity on the complete four-spinor factor. It is real orthogonal
with determinant one. Hence it preserves \(C\) and the entire
Majorana Berezin orientation. The full Grassmann Jacobian is
\((\det\operatorname{Ad}(h_x))^{-4}=1\) at every site.
Gauge covariance of the original Wilson operator identifies its
quadratic form at these pure-gauge links with the free quadratic form.

Every plaquette is exactly the identity and every closed holonomy of
this control is trivial. Periodicity of \(h\) preserves the original
antiperiodic fermion seam. A color-singlet local bilinear is unchanged
because

\[
 \operatorname{Ad}(h_x)^T\,C\,\operatorname{Ad}(h_x)=C.
\tag{3}
\]

More generally, change variables in the full original Grassmann
generating polynomial. Its coefficients are transported by the
corresponding transformed complete source rows. The equality holds
before any coefficient is selected and before the Haar integral.
Consequently every gauge-invariant source coefficient, every same-site
contact, every fermion degree and the common vacuum scalar equal their
free values. In particular,

\[
 \langle\mathcal O(t)\mathcal O(0)\rangle_{\rm orbit}
 =
 \langle\mathcal O(t)\mathcal O(0)\rangle_{\rm free}>0 .
\tag{4}
\]

This control introduces no replacement for a source-saturated
coefficient by a divided background Pfaffian. It is an invertible
change of all original variables. The target interacting measure and
its other gauge sectors are not altered by the control.

For distinct sites, the raw, untransported two-point matrix instead
obeys

\[
\begin{aligned}
 \langle\lambda(x)\lambda(y)^T\rangle_{\rm orbit}
 &=
 \int dh_x\,dh_y\,
 \operatorname{Ad}(h_x)
 \langle\lambda(x)\lambda(y)^T\rangle_{\rm free}
 \operatorname{Ad}(h_y)^T\\
 &=0,\qquad x\ne y .
\end{aligned}
\tag{5}
\]

The Haar average of the adjoint representation is zero because that
representation has no invariant vector. This conclusion acts only
on the color factor; no spinor component is removed. At equal sites
the free color-invariant two-point matrix is unchanged.

## 4. All three Wick contractions survive in the correct order

Use the original full source rows \(f_1,f_2,f_3,f_4\).
The first two have support at one slice location and the last two
at its separated translate. At every fixed gauge frame the underlying
fermion integral is still the same Gaussian in transformed coordinates.
Its exact four-source identity contains all three terms:

\[
\begin{aligned}
&\langle
 (f_1\lambda)(f_2\lambda)(f_3\lambda)(f_4\lambda)
 \rangle_{\rm free}\\
&\quad=
 \langle(f_1\lambda)(f_2\lambda)\rangle_{\rm free}
 \langle(f_3\lambda)(f_4\lambda)\rangle_{\rm free}\\
&\qquad-
 \langle(f_1\lambda)(f_3\lambda)\rangle_{\rm free}
 \langle(f_2\lambda)(f_4\lambda)\rangle_{\rm free}\\
&\qquad+
 \langle(f_1\lambda)(f_4\lambda)\rangle_{\rm free}
 \langle(f_2\lambda)(f_3\lambda)\rangle_{\rm free}.
\end{aligned}
\tag{6}
\]

The same identity with every row transformed holds before integrating
\(h\). Contract the first two and last two slots with the complete
color-singlet quadratic tensors of \(\mathcal O\).
The first pairing gives the product of bilinear means and is removed
by the already fixed scalar centering. The second and third pairings,
with their displayed signs, give exactly (1).

For example, for the uncentered complete scalar
\(\lambda(x)^TC\lambda(x)/2\), its connected Wick expression is

\[
\frac12\operatorname{Tr}\!\left[
 C\,\langle\lambda(x)\lambda(y)^T\rangle_{\rm free}\,
 C\,\langle\lambda(x)\lambda(y)^T\rangle_{\rm free}^{\,T}
 \right].
\tag{7}
\]

The trace in (7) includes every spinor and color coordinate at its
endpoints. The factor \(1/2\) is the sum of the two crossed contractions
of the two quadratic factors, each originally carrying \(1/2\).
Equation (7) is a transpose identity of the Grassmann Wick calculation;
it is not an additional positivity assertion for an arbitrarily
chosen quadratic. Strict positivity of the reflection-real source
chosen above follows from its exact canonical image and (1).

At each fixed \(h\), the contractions in (6) carry the two endpoint
adjoint matrices. After the invariant quadratic tensors are contracted,
(3) cancels these matrices in both crossed pairings. Their Haar
integral is therefore their original free value. In contrast, taking
the Haar integral of each cross contraction separately gives zero
by (5). The two operations are different:

\[
 \int dh\,
 \langle(f_1\lambda)(f_3\lambda)\rangle_h
 \langle(f_2\lambda)(f_4\lambda)\rangle_h
 \ \ne\
 \left[\int dh\,\langle(f_1\lambda)(f_3\lambda)\rangle_h\right]
 \left[\int dh\,\langle(f_2\lambda)(f_4\lambda)\rangle_h\right]
\tag{8}
\]

after the full invariant contraction, whenever that crossed contribution
is nonzero. The notation \(\langle\cdot\rangle_h\) in (8) means the
fixed gauge-frame Gaussian just described. Neither equality of
normalized functionals nor a Wick rule permits this exchange.

Thus applying a Gaussian Wick rule directly to the gauge-averaged
raw two-point data would assign zero connected bilinear reading,
while the complete Gaussian calculation gives (4).
That zero is not the complete relevant Gaussian prediction.

## 5. Consequence for D05 and the next useful calculation

A proof that the actual interacting Wilson transfer has a nonzero
separated scalar-bilinear correlation is a propagation statement.
Together with raw colored two-point vanishing, it still does not
satisfy the interaction-discriminator clause of D05, because
(1)–(8) hold in the physically free control.

A valid proposed witness must specify independent physical two-point
data in consistent transported or fixed gauge frames and compute
all three Wick contractions of its full composite prescription,
including the transporter coefficients. The invariant reading of the
control above must then reproduce its free Wick value. Subtracting
the actual gauge-conditioned Wick polynomial at every gauge
configuration would also give zero identically for the original
Gaussian fermion fibers; that subtraction alone cannot supply an
interaction witness.

This note proves only this comparator obstruction. It neither rules
out an interacting Wilson continuum nor replaces the original
compact measure, and it establishes no new milestone.
No cutoff limit, physical interaction normalization or score increase
is claimed. The argument is analytic; no finite numerical replay or
formal verification is claimed.

