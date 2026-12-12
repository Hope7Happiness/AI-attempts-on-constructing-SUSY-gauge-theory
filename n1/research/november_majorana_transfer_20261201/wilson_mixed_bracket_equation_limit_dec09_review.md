# Independent analytic review of the Wilson equation-tested mixed bracket

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/scope_audit_dec09`, distinct from author `/root/wilson_dec09`.
Date: 9 December 2026, Asia/Shanghai. Issue #270, coordination #134.
Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.

**Accepted at its declared equation-probe scope.** The quantitative
interacting limit is proved for the vector-polarized temporal mixed
bracket, tested by the stated odd Fourier combination of full Wilson
equation insertions and every bounded gauge spectator. It is not a
renormalized closure theorem for arbitrary physical sources.

I independently read the complete proof and checker, checked the
original normalization and immutable inputs, and replayed the full
finite suite and the separate source audit. This is internal AI
scientific review, not external human or formal verification.

## 1. Exact reviewed objects and input scope

| Object | Git blob |
|---|---|
| `wilson_mixed_bracket_equation_limit_dec09.md` | `e05d08ff1cd9cca0bf64479b2b5ebef267d1eb86` |
| `check_wilson_mixed_bracket_dec09.py` | `3225b16b5619220c7e3e4ad582c1ca7a6918c465` |
| `wilson_mixed_bracket_checks_dec09.json` | `00c4c0672fac23ddaf0b0f945e0d7ddb2c6260b7` |
| `wilson_mixed_bracket_source_audit_dec09.json` | `f59e309b3cb6893f47991a39834964c6cad6e9d3` |

The manifest `wilson_mixed_bracket_sources_dec09.json` pins six
immutable inputs and the same-packet stress definition. The original
`current_and_ward.md`, blob
`05529a8a27a14f7d99d927dc5f1daac5a51e85f5`, fixes the negative
fermion exponent, charge form, endpoint average, clover and
\(Q_\xi\lambda=-\gamma(F)\xi/g\). The original equation theorem,
blob `3e30c28545f76b2563ca8681e35fe39fafca7275`, supplies the
undivided ordered contact and positive zero-mass vacuum marginal.

I separately retrieved and read the original mass-normalization
theorem at commit `8a3955f7e378c1e7779e4e9123f4a83a8ce63e84`,
blob `4ee9b8002ebc3b729d54cf3f2a25879079a0f901`. Its complete
positive-transfer comparison and large-mass limit give
\(Z_m\ge(1+m)^{6V}Z_{\mathrm{gauge}}\) with the canonical
normalization retained. At \(m=0\) this is the precise lower
bound needed here; it is not a pointwise lower bound on a
background Pfaffian.

The displacement is the explicitly Wilson-normalized part of
`covariant_translation_stress_dec09.md`, blob
`c0622959cf28b586e86b71bf18abdea4ca146998`, independently reviewed
in the E14 packet. I also read the actual overlap equation-probe
comparison, blob `84a95f8129a1c65992843f77a7feef07014648d9`, and
the accepted temporal chiral-mass result, blob
`4b46c97a65c48a73057fabbb276a0561a7f601f8`.
The overlap positive-exponent sign, coefficient, collar and chiral
ordinary-source identities are not valid Wilson inputs.

The actual November `Lamplight.lean`, blob
`0ae62a3467ce55f848a06db09427304a11500ea4` at commit
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`, was independently
read in the source audit. Its `poly_num`, lines 26–28, transports
complete marked readings under its supplied-step hypotheses. Here
the original undivided Wilson equation supplies the needed identity
directly. No donor continuum theorem or Lean build is claimed.

## 2. Full graded bracket and the physical displacement

The symmetric ghost dyad is used by linear polarization of the
original transformations. It does not restrict a dynamical spinor.
Every input and output spinor position remains. Ghosts have the
original temporal continuation, and the gluino stencil is evaluated
in the explicitly stated patch away from its seam.

The gluino bracket differentiates six curvature planes, four leaves
per plane, four edge occurrences per leaf and both link endpoints:
\(6\cdot4\cdot4\cdot2=192\) terms. The coefficient \(-1/4\)
comes from the actual Wilson gluino variation, the link endpoint
factor and the vector dyad. All inverse-edge signs are retained.

I independently checked the link bracket by the odd Leibniz rule.
The four crossed-endpoint terms cancel pairwise. The remaining
two-gluino term is the negative endpoint anticommutator on the left
and the positive endpoint anticommutator on the right. The ghost
dyad gives the spin matrix
\(C[2v_\mu\gamma_\mu-\gamma(v)]/2\); the antisymmetry of
the two color labels supplies the further factor \(1/2\) multiplying
their color commutator. This gives the stated \(H\) coefficient
\(1/4\). The curvature spin trace gives \(2F_{v\mu}/g\)
before multiplying the endpoint factor \(g/2\), hence the
curvature coefficient is exactly one.

Consequently the curvature part of the link bracket is exactly twice
the previously defined displacement. For a temporal vector the
spatial \(H\)'s coincide, so they act by one simultaneous site
gauge variation on a gauge-invariant spatial-link spectator. The
temporal-link term is retained and has not been declared gauge zero.
The full change-of-variables identity retains all source, row and
action variations; its algebraic existence alone would add no E15
credit.

## 3. The intensive original-measure estimate

The physical massless Pfaffian is nonnegative and the full Wilson
matrix has norm at most eight. Thus \(\log Z_{\beta/2}\le6V\log8\).
The lower estimate uses the full original domain, restricting links
only to estimate an integral from below. A link ball of radial
angle \(1/(4\sqrt\beta)\) has normalized Haar measure at least
\((24\pi^3\beta^{3/2})^{-1}\). Its four-link plaquette deficit is
at most \(1/(2\beta)\). The \(4V\) links and \(6V\)
plaquettes therefore give

\[
\log Z_\beta\ge
-V[3+4\log(24\pi^3)+6\log\beta].
\]

Convexity in \(\beta\), with derivative minus the total plaquette
deficit, gives the displayed supporting-line bound. Translation
invariance makes each orientation constant over its base point;
nonnegativity then bounds each orientation by the sum of the six.
No unjustified thermal rotation symmetry or division by six occurs.
For each elementary plaquette the resulting bound is exactly

\[
\left\langle1-\tfrac12\operatorname{tr}U_p\right\rangle_\beta
\le\frac{6+12\log8+8\log(24\pi^3)+12\log\beta}{\beta}.
\]

The extensive Pfaffian cost has thus been converted to an intensive
energy bound before any local-row estimate. This is the new physical
measure input; neither an overlap collar nor a pure-gauge normalized
expectation has been substituted.

## 4. Equation sign, finite residue and complete error constant

With the negative Wilson exponent, the ordered physical
ordinary-equation pair followed by \(C\) gives the positive identity
matrix times the original oriented Pfaffian. Left Berezin integration
by parts proves the author's equation (12) without division. It holds
on every null-Pfaffian field. The two-row coefficient vanishes there;
higher saturated coefficients remain in the full polynomial and are
not assigned the same estimate.

The physical powers are
\(a^4a^{-3/2}a^{-5/2}a^{-1}=a^{-1}\). The factor in the probe
therefore has the stated physical normalization.
The complete flat Clifford sum is

\[
\sum_{\sigma\ne\rho}
\gamma^{\rho\sigma}\gamma_0\gamma_\sigma
=\gamma_0\gamma_\rho-4\delta_{0\rho}1.
\]

It gives translation coefficient two and equation coefficient
\(-\gamma_0/2\) in the bracket. The odd residual has precisely
the extra \(\sin^2(k_\sigma/2)\) factor. Its full color factor
is three, giving the flat error

\[
\frac{3a^2}{8}\sum_\rho|p_\rho|
                        \sum_{\sigma\ne\rho}|p_\sigma|^2.
\]

For the displayed finite thermal fixture the complete spin/color
trace is \(-6i\sin^3(\pi a)/a=-9i/2\) at \(a=1/6\).
It is nonzero on an open positive-weight neighborhood. The indicated
bounded conjugate-row spectator turns its traced expectation into a
strictly positive integral, so the claimed limit is not an identity
made zero by averaging a symmetry-odd integrand.

The nonabelian root-path argument expresses each local-cube edge
through at most three conjugated plaquettes. The color derivative of
one leaf has entry bound \(1/4\) and matrix norm bound \(3/4\).
Writing the inverse-leaf derivative as the reversed four-link word
shows that its difference uses the same four link errors; the extra
inverse factors do not add uncontrolled occurrences. Four leaf links,
at most three endpoint/return links, the adjoint comparison factor two
and the complete color trace give

\[
3\left[\frac34\,4\,3+
         \frac34\,2\,3\,3\right]=\frac{135}{2}.
\]

Every endpoint has distance at most two, so
\(|\sin(ap\cdot d)|/a\le2\|p\|_\infty\).
There is no inverse-cutoff roughness loss. Including all terms gives
\(192(1/4)2(135/2)=6480\). The returned Wilson and central-shift
rows cancel their own one-link transport exactly. Hence they require
no further gauge roughness estimate.

These calculations prove equation (21), including its supremum over
all bounded gauge spectators. On the actual sequence
\(a_n=(36\,3^n)^{-1}\), \(L_n=3^n\),
\(N_n=36\,3^{2n}\), \(\beta_{N_n}=4\log N_n\), both terms
in that explicit bound tend to zero. The allowed momenta are common
to every box because \(3^n\) is odd.

The even flat residual
\(\gamma_0\sum_\rho(1-\cos k_\rho)/2\) remains in the full
row. The chosen odd test removes its contribution. The theorem does
not bound an even probe or the operator norm of \(a^{-1}R\) on
fluctuating fields. I required this limitation to be explicit in the
final proof.

## 5. Independent replay and remaining conditions

I executed both commands in the manifest independently. The complete
finite suite passed **815** assertions, including all 192 nonlinear
stencil terms, full spin symbols, noncommuting gauge covariance, 216
local-cube edges, the 24-generator link calculation and all 144
curvature cases. Its receipt was byte-identical, SHA-256
`ecfbb999514f6e573e7d6e85279e6ccf38370c19e40be65dbadf3a6a02929948`.
The separate immutable-input audit passed **six** assertions and was
also byte-identical, SHA-256
`a16a47a94d8a77a62467d7aae66764307dcd68ca6aeceabefe2f9233096e7231`.

The frozen exterior engine has blob
`394152980e48d91ff013443d881c3150be2de82a` and is used only for
finite algebra. No physical Haar simulation was performed. The
plaquette bound and continuum estimate are established by the written
analytic argument, not by a finite fixture.

Ordinary-gluino probes, arbitrary higher saturated coefficients,
general ghost/source profiles, current collisions, permitted
counterterm control, renormalized anomaly matching and physical charge
domains remain open. The separately signed scope review permits only
the existing default E15 partial grade, with no companion award.

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
