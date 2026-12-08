# Independent analytic review of the Wilson full two-current contacts

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`, distinct from
the author `/root/wilson_dec09`. Human operator: Li Botao.
Date: 9 December 2026, Asia/Shanghai. Issue #270, coordinated with #134.
Route: `wilson_majorana`. Input main:
`2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, actual tree
`14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.
This is internal AI analytic review in the same model family, not external
human refereeing or new formal proof-kernel verification.

## Objects and original inputs inspected

I read the complete proofs, every checker fixture, the current map 1.7.0
acceptance, the current route records, and the original physical inputs.
The reviewed proof objects are:

| Object | Git blob |
|---|---|
| [Conditional quadratic domain](wilson_conditional_quadratic_domain_dec09.md) | `e705df85605cb52aa8e0f01e0dc986a9f8345e08` |
| [Complete two-current contacts](wilson_double_current_contacts_dec09.md) | `24801e0e91eaf9ad534e7974e87960826b0ad316` |
| [Exact checker](check_wilson_contacts_dec09.py) | `7f7edcd43c5c2d080c552a7cbcef380478c20ded` |
| [Author's exact receipt](wilson_contacts_check_dec09.json) | `3c1d8dd7b15a83cd0d6c0c695563042d54d2480f` |

The five byte-audited physical and donor inputs are the original Wilson
quadratic theorem `0fa2e28964fa6c31669f3cb57891e88e66e4af18`, original
current and Ward calculation `05529a8a27a14f7d99d927dc5f1daac5a51e85f5`,
source module `03ee916de014086ce360bfb059052bba4f720940`, exact blocking
`e002bf79664cbee709479407f7ae9a9728935fc1`, and November `Lamplight.lean`
`0ae62a3467ce55f848a06db09427304a11500ea4`. I additionally retrieved the
original Ward file at the stated input main and the Lamplight donor at
`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`
directly from their immutable repository objects. Their returned blobs
agree with those above.

Lamplight's `poly_num` assumes its complete density, `Granted` data and
branch alignment; `polar_onward` also needs its positive endpoint. Neither
declaration supplies Wilson fiber positivity or a critical trajectory by
renaming a field. The proof establishes its Wilson marginal directly and
keeps those donor hypotheses separate. The imported December 8 overlap
files provide exact exterior arithmetic, not overlap physical signs or
overlap-specific positivity.

The final conditional-domain revision corrects only the `poly_num`
source locator to lines 26–28, checked against the independently
retrieved immutable donor. Its mathematics and exact replay are unchanged.

## Conditional normalization and the full quadratic inverse

The original block mean is `b^(-1/2) Q_b lambda`. The unchanged noise has
`c_b=(1-1/b)/2`, and `c_(3b)=1/3+c_b/3`. Both the factor `b^(-1/2)` and
the negative source exponent from the original negative Majorana action
are essential. The proof retains them.

At every proper width `b=3^j`, the two interior plaquettes lie off every
fixed coarse-edge path. Fixing one unused link in each leaf realizes
holonomies `i sigma_1` and `i sigma_2`; their full adjoint rotations are
`diag(1,-1,-1)` and `diag(-1,1,-1)`. Their common complex fixed space is
zero. The original Wilson kernel characterization therefore makes the
fine matrix invertible at this point of every coarse fiber. Continuity,
the original nonnegative oriented Pfaffian, the strictly positive gauge
weight and full Haar support give a strictly positive integrated scalar
on each fiber. This argument does not discard any source-saturated field.
The proof correctly excludes a pointwise fine-fiber claim at width one.

I checked the algebra of the inherited disk identity and its use on the
invertible locus. Its real inverse bound is `Re D_W^(-1)>=1/(m+8)` for
`m>=0`. On zero-mass singular strata the kernel has dimension divisible
by four, so the two-source minors vanish; higher minors need not vanish.
The undivided quadratic numerator consequently extends across every
stratum without dividing by a zero fine Pfaffian.

The exact positive conditional average then gives

\[
\operatorname{Re}G_b\ge
\frac{(m+8)(b-1)+2}{2b(m+8)}\,1,
\qquad
\|G_b^{-1}\|\le
\frac{2b(m+8)}{(m+8)(b-1)+2}.
\]

The all-depth recursion averages the complete previous coefficient with
its actual vacuum marginal, then adds the original next block noise.
It is valid after complete retained-fermion integration. It is not a
Gaussian replacement of the unintegrated effective action. At zero mass
the bounds for `b=1,3,9` are exactly `8,8/3,24/11`.

## Wilson local collision and all graded source signs

The full current differentiation preserves the odd link tangent before
the remaining gluino. The original transformation is
`Q_xi lambda=-gamma(F)xi/g`; therefore the bosonic stress-shaped
coefficient is exactly **minus two**. I checked the full antisymmetric
curvature Clifford identity, including all six planes and all four
spinor positions. The complete fermionic endpoint/clover contribution
remains. Its ordered inverse-link differentiation has the positive
`U_p^(-1)(X U_p)U_p^(-1)` term after differentiating `U_p-U_p^(-1)`.
The plane norm gives `sum_a ||gamma(F^a)||^2<=144`; this finite bound
does not pay any physical-spacing power.

For equation (7), differentiating a product of an odd current and an
arbitrary spectator gives `(Q S)O-S(Q O)`. Holding external odd marks
fixed gives `Q(eta chi)=-eta Q chi` and `Q(tau O_i)=-tau Q O_i`.
Moving the odd logarithmic measure variation before the whole insertion
cancels the spectator-parity factor. Thus every displayed sign is valid
for either parity of the spectator. The block-row variation differentiates
each actual covariant path and keeps the independent original noise.
The identity is on the original integrated measure, not on a fixed
coarse fiber that the variation would move.

I independently derived the fixed-mean-field implicit differentiation.
With the stated row/column convention, the odd marked derivative of the
inverse source map has the positive sign in equation (12). The source
Jacobian body is `-G_b C^(-1)`, so its inverse body is `-C G_b^(-1)`.
The positive real scalar body and this invertible ordinary Jacobian
justify the entire terminating nilpotent inverse over all mark degrees.
There is no truncation to a quadratic action.

Equation (13) has all three indispensable terms: minus the ordered
two-current reading, the product of current means, and the positive
inverse-source exchange with its Wilson negative matrix body. The
original marked scalar normalization must be restored. The elementary
test gives normalized contact `-1`, marked scalar contact `+1`, and
absolute contact `0`. Thus the formula passes a case that would detect
omission of the absolute scalar body.

For gauge-singlet currents and gauge-invariant real tilts, a single
uncontracted retained adjoint coordinate has zero correlation with the
current by local gauge invariance. Parity eliminates its degree-zero
current mean. Hence the first possible mean degree is three and the
first possible exchange degree is four. This holds for the complete
adjoint coordinates and complete common-anchor frame. It does not
apply to an already gauge-dressed singlet coordinate.

Three left derivatives of the ordered current numerator have signs
minus, minus, plus. All denominator contributions at this order multiply
one of the vanishing lower responses. Equation (16) is therefore the
full current/three-gluino reading, including its saturated sectors and
block contacts. Four negative linear inverse-source factors in the
quartic exchange cancel, while the remaining central negative inverse
gives the `-1/4` in equation (15). The fourth derivative has `24` signed
permutations. Its Hilbert tensor norm is bounded by the sum of those
norms, giving `24/4=6`, independent of the source dimension. Thus

\[
6\left(\frac{8b}{4b-3}\right)^5\le196608,
\qquad
6\left(\frac83\right)^5=\frac{65536}{81}.
\]

These are amplification bounds, not bounds on the physical input tensors.
The proof correctly makes no assertion that the physical quartic
coefficient is nonzero.

The higher fixed-field derivatives are conjugates of the original source
derivatives under one polynomial substitution. Differentiating the
inverse Jacobian is essential; freezing it would miss the middle gauge
response. Their graded commutation proves compatibility of all finite
marked orders, including coincident positions. This is a statement about
source derivatives, not vanishing of the physical supersymmetry bracket.

## Falsification and duplicate-credit guard

I rejected the implication from a coercive integrated source covariance
to a uniformly coercive unintegrated Wilsonian quadratic interaction.
I supplied the strict positive-mixture negative control now included in
the author proof and checker; that contribution is disclosed here and is
not presented as independent authorship by the route author.

For integer `n>1`, take the two strictly positive scalar quadratic
coefficients `1/n` and `2`, assigning the second weight
`(n-1)/((2n-1)(n+1))`. The first and second moments are both `2/(n+1)`.
The normalized pair covariances are therefore one, while the unintegrated
logarithm's quadratic coefficient is `2/(n+1)` and the connected
four-source coefficient is `(n-1)/2`. Every Gaussian member is invertible.
This is a logical counterexample to the discarded inference, not a
claimed counterexample in the Wilson gauge measure. The packet now
explicitly makes no C15 or C17 claim from covariance closure alone.

## Independent replay and decision

The separate replay command is

```text
python n1/research/november_majorana_transfer_20261201/check_wilson_contacts_dec09.py --source-root /workspace/scratch/5aff62b73364/wilson_dec09_input
```

The independent source-audited replay passed **992 exact assertions**.
A recorded replay produced byte-identical JSON to the author's receipt,
with SHA-256
`d0d26fc80481df80e2849163007c33f5c570436e28db19e8622b304f466212f7`.
This count includes all five immutable-source audits. Both independent
executions exited with code zero; the second was used only to retain and
compare the complete receipt, without extending the test scope.

The checks cover complete four- and eight-coordinate negative-exponent
polynomials, live two- and three-current marks, all ordered coefficients,
the original block-noise sign, nonzero inverse exchange and gauge
responses, and an undivided zero-vacuum saturated summand. The invariant
quartic fixture keeps two complete adjoint triplets and tests every raw
four-insertion sign. The geometry check uses the actual `6^4` lattice,
all 64 retained coarse products and both full adjoint holonomies. These
are exact finite algebra and geometry checks. They do not evaluate the
physical interacting Haar integral or certify continuum uniformity.

Analytic verdict: **accept at the stated finite, nonnegative-mass scope**.
The full E13 acceptance, all remaining conditions and the sole proposed
default partial increment are recorded in the separate
[scope review](wilson_double_current_contacts_dec09_scope_review.md).

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
