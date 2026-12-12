# Independent review: complete Wilson current mass derivatives

Issue 270; Wilson–Majorana; C14/C18 and original scalar-response interface.
Human operator Li Botao. Author ChatGPT GPT-6 Astra Pro,
`/root/wilson_supplier2`. Reviewer ChatGPT GPT-6 Astra Pro,
`/root/overlap_supplier2`. Date 12 December 2026. Input main
`b9c82d1090e4070ee938f74c128929838f6ef85e`.

This is a separately assigned internal AI analytic review. The reviewer
did not author this Wilson theorem or its checker. The reviewer requested
the explicit `k>=2` domain, the trivial `k=0,1` cases, and clarification
that the scalar norm is preserved by the full change of kinetic centering;
the final proof includes these changes. This is not external human
refereeing, a different-model-family grade authorization, or formal proof.

## Exact reviewed artifacts

| Artifact | Git blob | SHA256 |
|---|---|---|
| `wilson_current_mass_response_dec12_second.md` | `62244694b968ba6fd783fa2e51c09168cf619a18` | `f6b56600ade61ff9bfe0d3bdde6700f9f4f687ede34e841088cae229ef209a2b` |
| `check_wilson_current_mass_response_dec12_second.py` | `f574d33f82080af03f016db0b8e42bfe8a3fd7a4` | `c0ec55e13c3bd2557ee78cb3181d1f165d1f6b00081edc1bef5942b8a5e3fbf2` |
| `wilson_current_mass_response_dec12_second_sources.json` | `77f63202fe216d3b8e9f3126d0863dab526344fa` | `c65861217752ddc8e8aae2a8c01db3d5ab4699916d2227178bfe99f2d5a0fd26` |
| `wilson_current_mass_response_dec12_second_checks.json` | `d044333820ecde31d1cb64c20e48557954ad3f8f` | `c478107bcfe97d1828a89f1117dc55d728cba82d418d9946b8f6568e074154d3` |

The new two-sided time theorem is read at Git blob
`1eb269bd52c98777aa073a07a9537a12ea0fdc54`, SHA256
`780ad1c046f396bbb8060cf411b63b38867258125b4187ecaa1f69a0b56600e2`.
The source metric and the action/current file were fetched independently
at the stated main and have the declared Git blobs
`91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` and
`05529a8a27a14f7d99d927dc5f1daac5a51e85f5`.
The reviewer read the original static-word result at
`50a8bd4ef4273842443377c63415e876332d9eaf`; the replay checks this third
immutable input and the new time-theorem digest as well.

## Analytic findings

**The differentiated observable is the original one.** The bare current
`S_mu/g` and its prescribed spinor readout remain fixed while the additive
Wilson mass varies. The original normalization of `lambda`, the gauge
coupling, the gauge field, and the Berezin measure are held fixed. Thus
`partial_m D_W=1` inserts exactly `-Sigma`. Differentiating before canonical
hopping variables avoids introducing a spurious derivative of their
mass-dependent normalization. The signed original numerator and positive
thermal partition are retained throughout.

**Local scalar and collision bounds.** Equations (7), (8), and (13) of
the source metric imply the stated constants. The complete local scalar
is the sum of six ordered canonical pairs; each pair has norm at most
`1/(1+m)`. This gives `6/(1+m)`. For `ell` coincident scalars, expand all
six terms of each scalar and apply the complete `2 ell`-row estimate to
the whole reordered polynomial. Its factor is
`6^ell [2/(1+m)]^ell=[12/(1+m)]^ell`.
The complete gauge-invariant insertion preserves the physical transfer
space. The full unitary change of centering preserves these norms.

The same-time insertion is mapped as one polynomial, so contractions
caused by repeated sites or equal times are not replaced by products of
individually mapped operators. At distinct scalar times the physical
trace estimate gives the product of these operator bounds. Expansion of
the original `Sigma^ell` has exactly `V^ell` labeled terms, including
nilpotent zeros and repeated labels. This proves (4); its first-order
constant can retain the sharper factor six.

**Mixed time moments.** A bounded scalar has both left and right
Schatten endpoint bounds and the required high-exponent bound. It can
therefore use the same half-gap allocation as each current. The number
of time placements becomes `k+ell`, whereas the number of odd insertions
remains `k`. The proof correctly avoids applying odd-current parity to
an odd total number of mixed placements.

The scalars add no curvature coefficient or external static leg. The
static comparison still pays the current factor `beta^(k/2)` and the
static-spin factor at most `beta^(2k)`; its full contact price is
`beta^(5k/2)`. The short-pair counting factor depends on all `k+ell`
placements. Thus the complete squared contact remainder in (5) is
bounded by a fixed constant times `beta^(5k)/N`, which is uniformly
bounded under the stated logarithmic coupling condition. Every
collision tuple remains in this remainder.

The passage to (7) is valid for the spatial supremum shown there. Apply
the triangle inequality and Jensen to the finite uniform averages over
the scalar labels, then bound all scalar spatial labels by the spatial
supremum of the mixed roster. The scalar time average supplies exactly
the extra `N^(-ell)` counting factor. Jensen is used for numerical label
averages, not as a positivity assertion about the signed gauge law.

**Every denominator derivative is present.** Expanding the original
numerator at a real mass gives the coefficients
`(-1)^ell <O_1 ... O_k Sigma^ell>/ell!`. The partition has the same
coefficients without the currents and constant term one after division
by its actual value at that mass. Inverting this latter series, a product
of `s` nonconstant coefficients contributes `(-1)^s`; all mass insertions
together contribute `(-1)^r`. Differentiation contributes `r!`. The
ordered compositions in (10) therefore have exactly the displayed
coefficient and sign `(-1)^(r+s)`.

In particular the four terms of (11) include both the full second scalar
moment and the product of first scalar moments with their different
multiplicities. These terms remain distinct at coincident sources.
The extra first-derivative term in `partial_tau^2`, for
`tau=log(1+m)`, is also retained. The argument is finite Taylor algebra;
it does not assume a uniform complex mass disk.

For each term of (10), the mixed moment costs `V^ell_0` and the scalar
moments cost `V^(ell_1+...+ell_s)`. Their product is exactly `V^r`.
Minkowski therefore gives (12), with a finite cutoff-independent
constant for every fixed `k>=2,r`. The cases `k=0,1` are explicitly
handled as the constant vacuum and the vanishing odd coefficient.
No bound on the growth of these constants as the derivative order
increases is inferred.

**Real-mass stability and scope.** The finite sum of time-wise spatial
supremum norms is a Banach norm. Integrating the first derivative in
this norm gives (13) on a segment contained in the same compact `J`.
Taylor's integral remainder gives the corresponding fixed-order result.
The sufficient small variation is `V |m_2-m_1|` tending to zero. This
does not control variation at a physical inverse-length scale by itself.
The bounds do not produce a Ward root, a determinant margin, an
extensive critical susceptibility, physical current engineering factors,
a source series with a uniform radius, or arbitrary-depth admission.
They are valid on the complete signed family already admitted by the
input transfer theorems, including its stated negative masses.

## Independent executable replay

The reviewer inspected and executed exactly once after the final freeze:

```sh
python -I -B n1/research/joint65_20261211/check_wilson_current_mass_response_dec12_second.py
```

The result is **7,444 passing exact assertions**, matching the frozen
receipt. Of these, four verify source bindings. The other 7,440 check
finite algebra: 3,584 full source/scalar contact identities, 3,584
normalized ordered-composition identities, 256 retained odd source
coefficients, eight mixtures containing both Pfaffian signs, and eight
nonzero oriented denominators.

The checker uses all 64 subsets of six original Grassmann coordinates
in each of eight two-history examples, and derivative orders zero
through six. Complementary Pfaffian polynomial recursion followed by
formal series division is compared with direct exterior multiplication
of every scalar insertion and the ordered-composition formula. Although
the unnormalized finite polynomial eventually terminates, the quotient
has nonzero higher derivatives; those denominator contributions are
therefore exercised. This replay does not add a second copy of the
author's assertion count to a merged total.

These are finite signed-algebra examples, not a physical Haar integral,
Monte Carlo evaluation, proof of the time-moment estimates, or formal
verification. Analytic uniformity at each fixed roster is established
by the written mixed-transfer and counting argument reviewed above.

**Verdict: accept the bounded research theorem at these exact bytes.**
Keep the existing criteria, statuses, grades and canonical scores.

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap_supplier2`.
