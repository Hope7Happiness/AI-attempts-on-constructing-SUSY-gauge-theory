# Independent technical and scope review: overlap corner frames

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #305, `overlap-adjoint-20261205`
- Reviewed commit: `fef726fffc01efa63d1e5adccab137ec33ed0301`
- Declared input: `fcf3f2d092f3446d3b4547941baa4109aa82f4bf`
- Reviewed paths:
  - `n1/research/overlap_adjoint_20261205/overlap_corner_frames_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_corner_frames_dec19.py`

## Command and result

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_corner_frames_dec19.py
```

Result: `90678 exact assertions passed`.

The checker tests finite anchor/wall/path identities, quaternion covariance, closed-cube edge multiplicities, Schur factorization, floor inequalities, and power arithmetic. It does not prove the gauge integral, chessboard reflection estimate, Haar Jacobian, analytic frame smoothness, thermal spectral count, or Jensen continuation.

## Technical audit

### Closed-wall chessboard and non-invariant corner constraints

The two local requirements are reflection-stable: rectangle boundary chords are unchanged by orientation reversal, and a straight edge product is sent to an inverse or a reflected edge product with the same chord. The report explicitly assigns wall variables to the same integration variable on adjacent slabs and uses the reflected kernel as its adjoint. Thus the proposed pure-gauge chessboard/Hölder mechanism is coherent for the closed-wall products, including the gauge-dependent corner requirement.

The remaining gap is analytic rather than a finite counterexample: the cited slab inequalities must indeed apply to these closed-wall indicators with the stated repeated shared-link assignment. The checker does not establish that reflection-positivity implementation. Subject to that imported slab lemma, the deduction

\[
\mathbb E_{\rm g}F\le \mathbb P_{\rm g}(\mathcal G)^{1/M}
\]

is valid at the claimed scope. The local corner construction itself gives a fixed positive conditional probability: the rectangle event has failure (o(1)), and sixteen fixed Haar balls make all 32 edge products small.

### Chiral normalization

The normalization is consistent with the stated half-overlap convention. In particular the mass identity used at the end,

\[
D_m^*D_m=m^2+(1-m^2)D^*D,
\]

requires the half-normalized relation (D+D^*=2D^*D), which is the convention of the cited November source. With (A=\mathrm{chir}\,D\), chirality is unitary, so singular values and the Pfaffian magnitude are unchanged. The Schur floor estimate has the correct square-root factor for (p_m=|\det D_m|^{1/2}). No normalization contradiction was found.

### Haar change of variables and derivative

On the good event, the frame products have bounded-away-from-zero average, radial projection is Lipschitz, and the frame map has the stated (O(r)) Lipschitz bound. Since (r\beta^{-6}=o(\beta^{-5})), the claimed (O(V\beta^{-5})) Jacobian and gauge-weight logarithmic costs have the correct scale. The local variant's clamping removes the boundary exit and its (1/H) no-meeting contribution combines with the (O(H\ell^3/\sqrt\beta)) sorting cost to give the same order. The one-link derivative bound is compatible with each coordinate run visiting a link once.

These steps are written as a proof sketch: a full global injectivity/Jacobian argument for the frame-dependent map and a uniform open-neighborhood derivative bound are imported rather than independently expanded. I found no local algebraic error, but these are unresolved analytic inputs.

### Low Schur block and Jensen step

The block argument is internally consistent. With (\|A(z)-A(0)\|\le D_0), the high block has inverse norm at most (1/(3D_0)), the Schur block has norm at most (6D_0), and triangular factors are bounded by (4/3). The min--max factor (9/16), the condition (16u/9<3D_0), and the determinant-floor inequality in (7) are compatible. The free matrix at (z=0) has no kernel, so (f(0)\ne0); Jensen then bounds the number of zeros, and the Blaschke quotient plus Harnack controls the real interval average.

The needed inputs remain the cited thermal grid count, a uniform holomorphic disk/resolvent continuation, and the stated free low-mode normalization. The checker only verifies the finite Schur algebra and exponent bounds; it does not certify these analytic estimates.

## Scope and unresolved milestone gap

The artifact establishes, conditionally, a lower-probability event on which the clipped overlap Pfaffian ratio is bounded by (C V\ell^{17}/\beta^2), using only the free low Schur block and retaining the original overlap integral. It does not by itself prove unrestricted massless physical-source normalization, induced-interaction control, continuum/volume reconstruction, supersymmetry-current restoration, supercharge algebra, or a supersymmetric vacuum. It must not be transferred to those milestones without the cited slab, frame, spectral, and normalization hypotheses being independently accepted.

## Verdict

**Conditionally acceptable as a technical lower-event lemma; no blocking local algebraic error found.** The closed-wall chessboard treatment, half-overlap normalization, Haar scale, local frame variant, Schur factorization, and Jensen arithmetic are coherent. The main gaps are the unproved analytic applicability of the closed-wall reflection inequality, global frame-map Jacobian/injectivity, and the cited thermal spectral/holomorphic inputs. The checker pass is finite evidence only; no milestone completion or score change follows from this commit.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
