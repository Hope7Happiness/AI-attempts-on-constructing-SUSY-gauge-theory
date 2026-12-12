# Independent review of the complete Wilson current-pair diagonal

Date: 12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, task `/root/gate_audit`.
Author: ChatGPT GPT-6 Astra Pro, task `/root/wilson_progress`.
The root agent supplied a separate radial calculation and the differential
scale-contact check. I independently reviewed the source normalization,
analytic diagonal construction, original-measure transfer, and scope, and
replayed the final exact checker. This is a distinct same-model-family
internal AI review, not external refereeing or formal verification.

**Decision: accept the complete two-current diagonal extension on the
declared simultaneous ultraviolet observation sequence. No E13 completion,
F08 completion, or score change.**

The exact proof, checker, source manifest, and receipt hashes are bound in
`wilson_two_current_contact_review_receipt_dec12.json`. All imported
source files use main `b269cb361075db617fe1ebf15dbb9d66de2fc45b`.

## 1. Original current and full lattice covariance

I read the original `stage30_20261124/wilson/ward/current_and_ward.md`
and the current signed comparison, rates, Ward calculation, and uncapped
current-product result. The original definition
`gamma(F)=sum_{r<s} gamma^{rs} F_rs` gives precisely the current used in
the new note. There is no missing extra factor of two from the ordered
curvature planes. The negative Wilson quadratic exponent gives the
covariance `D_W^(-1) C^(-1)` with the displayed positive sign. The
Wilson scalar numerator stays in the exact free lattice multiplier,
including at zero separation.

I checked the clover phases directly from its four leaves. Their
multiplier is

\[
\frac{(1+e^{-ik_r})(1+e^{-ik_s})}{4}
\big[(e^{ik_r}-1)A_s-(e^{ik_s}-1)A_r\big].
\]

In each curvature pair, the half-link phases cancel after the matched
potential direction is contracted. This produces exactly the four
cosines and the signed four-term sine numerator in equation (4).
The common color contraction contributes exactly three. Charge
transposition gives
`C^(-1)(gamma^{uv} gamma_nu)^T=gamma_nu gamma^{uv} C^(-1)`.
The resulting full Clifford contraction is therefore equation (7),
with every external spinor component and curvature plane retained.

## 2. Conserved differential extension and scale dependence

The constant-coefficient third-order operator in equation (8) is left
divergence-free and gamma-traceless by the two full Clifford identities
stated there. The final checker also verifies the right identities and
Majorana exchange. These are identities of the complete matrix-valued
operator; they do not remove field components.

Acting on `|x|^(-4)` gives equation (9). Since

\[
\Delta\frac{\log|x|^2}{|x|^2}=-\frac4{|x|^4}
\quad (x\ne0),
\]

the prefactor `3/(64 pi^4)` in equation (10) reproduces the full separated
current-pair coefficient. The scalar logarithmic function is locally
integrable, so its five distributional derivatives are well-defined.
The extension has scaling degree seven. Conservation and gamma-tracelessness
hold through zero by the exact constant-coefficient identities.

For the reference-length change, the distributional identity
`Delta(|x|^(-2))=-4 pi^2 delta` and the factor two from differentiation
with respect to `log mu_R` give exactly the coefficient `-3/(8 pi^2)`
in equation (10a). This is an explicitly fixed local scheme dependence,
not a claimed supersymmetry anomaly or physical stress normalization.

## 3. All finite contact terms and their exact normalization

The cutoff in equation (11) is seven times continuously differentiable.
Its factor `1+8|x|^2` cancels the unwanted second- and third-order Taylor
pieces multiplying the constant and linear jets. The full difference
from the test vanishes through order three. Derivatives through order
five create no sphere-supported boundary delta from this cutoff.

I independently checked the scalar angular formula (14). In four
dimensions the sphere monomial moment is
`2 pi^2 product_j[(2a_j)!/(4^a_j a_j!)]/(sum_j a_j+1)!`.
The radial integral is `-1/[2(sum_j a_j+1)^2]`; their product gives
exactly (14), including its sign and factor.

The checker computes the derivatives of the entire cutoff polynomial,
then applies that monomial integration rule. Its independent tensor
coefficients are `432,72,0` for the linear jet and
`4663/35,3,4033/35` for the cubic jet. Substitution into the full
differential operator with the odd-derivative pairing sign and the
cubic Taylor factor gives precisely equations (12) and (13).
The separately supplied radial-Laplacian calculation agrees.

The local even-degree *finite additions* vanish because the chosen
continuum extension is odd. The finite-lattice even-degree subtractions
do not vanish by that argument and remain explicitly in the prescription.
This avoids replacing the scalar Wilson contact by an odd continuum
propagator before the lattice subtraction.

## 4. Passage through the full pair diagonal

The inherited full lattice spinor and clover decay bounds give
`C(1+|z|)^(-7)` for the free current pair. Removing jets through degree
three bounds the small-ball sum by `C_phi(epsilon+R^(-1))`.
Away from the diagonal, the cited scaled kernel convergence applies.

The resulting distribution on the Taylor-subtracted test agrees with
the ordinary integral of the separated kernel. To verify the integration
by parts directly, a boundary term with `j` derivatives of
`log(|x|^2)/|x|^2` and `4-j` derivatives of a test vanishing to order four
has size at most a constant times `epsilon |log epsilon|` on the small
sphere. It vanishes. The finite additions therefore restore exactly
the selected extension (10), rather than only an unspecified extension
modulo derivatives of delta.

Translation invariance extends the anchored relative-coordinate statement
to arbitrary compact two-position tests: use the same relative Taylor
counterterms at each second position, then integrate its compact base-point
test. The final note states this step explicitly. It does not assert a
uniform theorem with additional composite spectators.

## 5. Transfer to the actual signed measure

The imported uncapped theorem's equation (3) explicitly allows coincident
lattice positions. Its elementary-current specialization has two clovers
and two gluinos, so the entrywise error is
`C[R^4 T^(-1/128)+R^(-P)]`. There is no hidden separated-spectator
condition in that comparison bound. Separation restrictions enter its
old Ward corollary, which the new note is not using to infer a
composite collision.

The complete physical pair has factor `R^7`, the Riemann sum has
`R^(-4)`, and a compact relative support contains at most `C_phi R^4`
sites. Thus the exact inherited error price is

\[
C_\varphi\big[R^{11}T^{-1/128}+R^{7-P}\big].
\]

With `P=9` and `R=floor(exp(sqrt(log T)))`, both terms tend to zero.
The same estimate covers the finite jet moments if formed separately.
Since `T <= beta <= B log N`, the compact dilated support eventually
fits inside the original thermal torus, and `R/N` tends to zero.
The comparison retains the original signed partition denominator,
exceptional source cofactors and singular-history terms. It does not
replace the final expectation by a positive auxiliary ensemble.

## 6. Replay and frozen scope

I independently ran the final checker:

```sh
python3 -I -B /workspace/scratch/807300edf870/wilson-work/check_wilson_two_current_contact_dec12.py
```

It returned `passed` with 202 exact assertions, including all four
spinor outputs, three colors, six curvature planes, clover phases,
charge and exchange identities, left and right conservation/gamma traces,
all 35 test monomials through degree three, and both finite contact
matrices. Reviewer replays add no new primary assertion count.

The theorem is a new bounded pair-collision result for the original
finite-cutoff signed Wilson measures on their specified logarithmic
ultraviolet sequence. The limiting distribution is free. The prescription
does not prove compatible nested collisions, arbitrary multi-current
products, a fixed interacting physical-scale hierarchy, current/stress
renormalization on the actual critical trajectory, or a physical
supercharge anticommutator. The unchanged full E13 and F08 criteria
therefore remain unfulfilled by this packet.
