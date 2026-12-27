# Exact physical trace / lattice index spectral partner identity in the supersymmetric selected sector

27 December 2026 UTC. Research only. A nonperturbative all-separation consequence conditional on the distinct-family separated *local index density* theorem proposed in #1015 (exact head 81633b5a97399b82c3a54af7a4f1ee8f77bfc18d, extension blob 14948bf5509560b6dc919eb226cfba7070bbb6ba), the adopted same-history physical field comparison, and selected e=0 current-multiplet Ward identity. This is a different statement from an absolute one-loop coefficient and supplies a useful physical test for any future computation of that coefficient.

## 1. Exact two-point identities of the physical anomaly multiplet

Use Algebra blob 5d6e73239bb2937d3225e85794f27910c7446791 equations (16),(18) and Theorem 3. Here Θ means the **trace** Θ_{μμ}, not a component. Put A=∂·R and X, Xbar the two anomaly tops. Exactly as normalized there,

    Θ=(X+Xbar)/2,  A=(X−Xbar)/3,
    X=−(bar r/a_A) F,  Xbar=−(r/a_A) Fbar,
    F=(2/ε_{+-}) q_+ q_- φ,  Fbar=(2/ε_{dot+dot-}) qbar_dot+ qbar_dot- phibar,

with the original spinor convention (any overall sign of the barred double variation will not affect the vanishing below). The tops are annihilated by the corresponding same-chiral supercharges. Use the actual same selected e=0 functional, Forward cone blob d62c681a43badce702f3eccd0bf1cf00f0b3b70a Theorem 2 (27), with Theorem 3 the operator realization, which establishes exact vacuum Ward ω(qW)=ω(qbar W)=0 on the current multiplet and its separated words. No assertion about an arbitrary vacuum sector or global arbitrary raw source is needed.

For disjoint smooth test supports f,g use the exact derivation property of the same flux on separated words. In particular write X(f) as q_+ applied to a scalar multiple of q_- φ(f), which is odd. Hence

    ω(X(f) X(g))=ω(q_+(c (q_-φ)(f) X(g)))=0,

because q_+ X(g)=0. Conjugate argument gives ω(Xbar(f) Xbar(g))=0. Each one-point top similarly vanishes. These are *exact at all separated physical scales*, stronger than the UV-leading vanishing in Algebra Corollary 2; essential new input is the e=0 Ward identity on the actual current multiplet. If one has only the old local flux algebra without the vacuum Ward identity, do not infer exact zero from its asymptotic statement.

Write C(f,g)=ω(X(f)Xbar(g))+ω(Xbar(f)X(g)). Algebraic substitution now yields

    ω(Θ(f)Θ(g)) = C(f,g)/4,
    ω(A(f)A(g)) = −C(f,g)/9,
    ω(Θ(f)Θ(g)) = −(9/4) ω(A(f)A(g)).                     (1)

If proper Euclidean translation/rotation covariance of the selected functional is used (now adopted D06.2), the two mixed top correlations are equal as distributions off the diagonal: both scalar, depend on x−y, the inversion x−y→−(x−y) is in SO(4), and the even fields commute at separation. Thus ω(Θ(f)A(g))=0 for disjoint supports. No coincidence/contact claim.

## 2. Actual lattice index field and spectral partners

On trivial imposed center define the literal topological density q_top,x=ν_x/4, with ν_x=tr Γ(1−D)_{xx}; normalization is that of #1015. Its Theorem 1 would identify the continuum smeared q_top=A/4 at separation, without finite multiplicative matching. Combining with (1) gives precisely

    lim_d lim_N ω_{d,N}(q_top(f) q_top(g))
                      = −1/36 ω∞(Θ(f)Θ(g)).                  (2)

Here q_top(f)=Σ_x f(a x) q_top,x (no extra a⁴ because ν_x is the lattice density/site). The same physical scale, zero angle, all-axis AP cutoff-first then selected volume, and one original vacuum denominator are required. Do not identify a bare lattice stress insertion with Θ without its independent source comparison. The numerical factor 36 includes both Θ half factor and topological quarter factor: (1/4)/(1/144)=36, not 144.

For a smooth positive-time profile h with support strictly separated from its reflected support, Θ is a scalar under OS reflection and q_top is a pseudoscalar (ν reflected odd, #1015). Thus physical reflected norms obey

    ||Θ(h) Ω||² = 36 ||q_top(h) Ω||²,                       (3)

including complex h by the same sesquilinear relation (use conjugate reflected h). All profiles with compact positive time distance form a linear space; polarization gives equality of their full reflected sesquilinear forms after scaling. The map |Θ(h)> ↦ 6 |q_top(h)> is therefore an isometry on their positive-time span modulo nulls. Their closures carry the same translation action (translating profiles in the positive-time semigroup and spatial directions commutes with this map); the positive H and spatial momentum spectra on these two cyclic anomaly-field subspaces coincide by the spectral theorem, with the factor 36 in their two-point measures. If the mixed correlation vanishes as in §1 the two spans are orthogonal. This is a precise NP statement about these two physical anomaly fields, not the entire scalar/pseudoscalar spectrum or a mass gap.

## 3. Use and scope

The UV check agrees: #1015 coefficient −(4/3) r bar r b for q_top q_top implies +48 r bar r b for trace-trace in (2). If the separately proposed absolute trace normalization r bar r b=3/(16π⁴) is ultimately proved, the literal lattice density coefficient follows numerically; conversely a correct direct density calibration would check it. Equality (2) is all-separation and does not require that coefficient or a small-coupling expansion. It does not fix κ at positive coupling or compare the trace insertion with bare lattice plaquette on the full common source family; those remain independent source-matching questions. No claim of exact one-loop action, nonzero flat coefficient, topological susceptibility, coincident density contact, or unchanged sector-by-sector norms. The #1015 extension remains conditional pending independent exact audit; its source support and all-rank marked recursion are substantive hypotheses. This note does not confer any grade.
Independent audit np-index-trace-exact-anomaly-partners-independent-audit-dec27.md confirms the factors and exact state/domain argument. It also derives, with the same Algebra Corollary 2 spinor normalization but exact e=0 Ward, the all-separated mixed relation ω(X Xbar)=4 r bar r Δ_x ω(φ phibar), hence ω(ΘΘ)=2 r bar r Δ_x ω(φ phibar) and ω(q_top q_top)=−(r bar r/18) Δ_x ω(φ phibar). Derivative is a distributional derivative off the diagonal. These formulas hold with the actual epsilon convention of Algebra; same-chirality vanishing does not depend on its sign. #1015 remains conditional until exact source adoption.
