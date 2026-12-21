# Independent adversarial review of the Wilson diagonal joint proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `794dee2156f4a2c220caa983d6afc6982dd79403`.

Proof blob: `66cd17d1f7dcf121eb4c3f496c846eacc054aa9a`.

Checker blob: `59cff8caa6e115aa73082aad00c2e722c3d9db6b`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_diagonal_joint_dec21.py
PASS 2439044 exact assertions
```

The finite replay checks monotone ternary endpoints, first-axis prefixes,
pair multiplicities, omitted small fibers, the two alternatives for the
largest empty subcube, the two complete blocks, wrap buffers, adjoint
projection, shifted frequencies, simultaneous indicator masks, band
restoration, the three Cauchy-Schwarz powers, projected exponents, and the
joint spacing identities.

The stated original simultaneous limit is arithmetically consistent. At
`s=j`, `N=36*3^(2j)` and `a^(-1)=36*3^j=6 sqrt(N)`. Therefore the first
term in (2) is bounded by powers `N^(epsilon-1/4)` and `N^(epsilon-3/8)`.
Any fixed `epsilon<1/4` makes both vanish. The second term is bounded by
`N^(-c)(1+6)`. The checker confirms the underlying exponent inequalities.

The ternary geometry and the two-block construction are internally
consistent under the cited forest and path inputs. The count in (6) has the
correct scale `(h/d)^2/(N^3 h^3)`. The pair restrictions in (9) give the
displayed `H^6(q/h^3)^v p_q` bound. The geometric sums in (4) and (5)
produce the displayed `1`, `a`, and `a^(3/2)` powers. No finite count or
spacing-power defect was found.

The critical analytic bridge is explicit but remains conditional. Equation
(3) assumes that the Neumann truncation error is a uniform column error after
the thermal change of basis. Equations (4) and (10) then assume that the
one-path spectral law applies to every joint frequency projection on the
remote blocks, with the local derivative word commuting with those
projections. The proof gives the locality and commutation argument, and the
first-moment treatment avoids an independence assumption, but the required
uniform lifted-column estimate, the thermal ratio bound, and the translation
uniformity are imported analytic statements rather than consequences of the
finite checker. In particular, the claim that all remaining factors are
independent of both selected blocks must be read with the stated exclusion of
ordinary paths and with the row factor removed as in §3.

The translation averaging is valid only when the test values are translated
with the marked configuration and the seminorm is translation invariant, as
stated. The result is not a proof for fixed uncarried test data or arbitrary
volume continuations. The proof also explicitly excludes extra insertions,
temporal averaging-path portions, and a nonzero continuum current.

Verdict: no concrete finite or algebraic defect found. The claimed vanishing
is acceptable within the stated original simultaneous sequence and imported
analytic hypotheses. It should not be promoted to an unconditional theorem
because the lifted one-step error, joint spectral projection estimate,
translation covariance, and operator-boundedness inputs remain conditional.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
