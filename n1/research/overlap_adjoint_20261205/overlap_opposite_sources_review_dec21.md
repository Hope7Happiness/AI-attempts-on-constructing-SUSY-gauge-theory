# Independent review of the opposite-source row estimate

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `37f352bac67bcaae89c34bc2a8f5293a2c230d32`.

Proof blob: `9d688719697470a01e979ec533d6953b78cbdaf1`.

Checker blob: `836578e3f7604a4336bf0961f11839ad92bd5998`.

The pinned checker was extracted with `git archive` and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_opposite_sources_dec21.py
PASS 483660 exact assertions
```

The finite replay checks ternary path parents, segment partitions and full
coverage, terminal suffix containment, two-branch diameter, complementary
products, paired product identities, frame and height exponents, outer-row
powers, saturation and partial-saturation costs, and suffix-mask costs.

The nested spectral cutoff is internally consistent. The source length
`L=N^theta` is below the spectral separation scale `N^kappa`, the relaxed
rotation length is `M=sqrt(L)`, and the derivative bounds preserve the active
rank and outer lower tests after the stated fixed relaxations. The profile
cutoff uses only the global tests and introduces no suffix regularity into the
spectral cutoff. The Riesz and inverse derivatives are applied only on the
open rank-separated region.

The terminal replacement is correctly localized. Compressing the `2p` paths
into at most `6p` segments and using their final `min(L,length)` links gives
the stated speed masks. A positive terminal suffix on two occurrences forces
each descending branch after the last common vertex to have length below `L`,
which yields graph diameter at most `2L`. The resulting group count and
`C_p(L^4/V)^p` factor match the displayed estimates. The conversion from the
masked quantity `X_A` to `X` uses the weighted bad-site sum directly.

The complete ordered-row bound has the correct product structure. The active
minor uses `(X/b)^h`, active singular factors use `sigma_i+X/b`, and outer
factors use `1+X/(b sigma_i)` without dividing by active singular values. The
identity `w=L^4/(bV)` gives `w<=C N^(-5+4theta)`, and the exponent
`8d+(10-delta)m-5(2j+h)=-2d-delta m` is exact. The checker confirms the
partial-saturation inequalities.

The auxiliary cardinality sentence has the correct direction. If at most
`C L^4` sites are bad, the fixed-rank squared evaluation sum and
Cauchy-Schwarz give a bad-site norm sum bounded by `C L^2`, which is exactly
the condition in (1). It is a sufficient example for the event, not an
inference from (1). No concern remains at this point.

No finite cutoff, terminal suffix, ordered-row, or exponent defect was found.
The analytic result remains conditional on the cited image-counting,
rotation-derivative, cluster-tree, free-limit, hard-density, and terminal-tree
estimates, as well as the uniform measurable cutoff construction. It is
explicitly silent on missing profiles, arbitrary intermediate spectral scales,
and configurations outside the event (1).

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
