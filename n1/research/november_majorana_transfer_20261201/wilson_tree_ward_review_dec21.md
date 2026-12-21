# Independent review of the Wilson tree-Ward proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17`.

Base commit claimed by the proof: `035f63a16d01120ddf89b6474b41fbacd49fc285`.

Proof blob: `14dc91671039550ee192cdc147098a3e33500d90`.

Checker blob: `6b3488fb33b3020c1a284f99a36777fb5c2e3718`.

The checker was extracted from the pinned commit into a scratch directory and
replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_tree_ward_dec21.py
PASS 1016637 exact assertions
```

The finite replay checks ternary tree endpoints, edge and variation counts,
common prefixes, subcube prefixes and suffixes, Fourier shells, two-end
derivative signs, reflected kernel signs, single-kernel Hessians, central
multiplication hits, two-kernel placement, exterior-curl projection and rank,
leaf incidence, time-group counts, Ward powers, gap placement, Holder
reciprocal sums, contact economy, leaf powers, and bad-time bounds.

The Ward normalization is consistent with the signed Wilson convention. The
factor `a^(-1/2)/g` on the breaking produces the displayed `a^(-1/2)` Ward
terms, and the current term retains `S_mu/g`. The original negative Majorana
left-derivative rule is used throughout. The proof retains the force,
point-split cubic, gluino variation, and current terms separately rather than
dropping them.

The tree estimate is sound under the stated forest construction. The sum of
the square roots of descendant counts is `O(b^3)`, and the number of support
cells converts this to `O_R(a^(-3))`. The edge-variation power in equation (5)
is exactly
`a^((p+1)/2) a^(-1/2) g a^(3/2) a^(-3)=g a^((p-3)/2)`.
The checker verifies the underlying edge counts and powers.

The equal-time compression and Fourier handling are properly ordered. Spatial
Fourier expansion is done after fixing the times, chronological signs are
retained at ties, and the four-dimensional shell count is summable with the
`(1-Delta)^4` test norm. The odd free-group anticommutator cancels the
uncontracted products and gives the square-root gain. This relies on the cited
joint odd-block inverse-Gram estimate and the signed transfer bound, which are
analytic inputs rather than finite-checker conclusions.

The electric Hubbard--Stratonovich column has the stated derivative placement.
The final endpoint derivative has the negative oriented leaf sign, the initial
endpoint has the positive sign, inversion reverses the coefficient, and the
adjoint derivative supplies the skew sign. The finite central-hit detector
confirms that derivatives cannot be moved past a nonconstant multiplication
without a correction. The two-kernel test confirms the use of the two distinct
transitions adjacent to the central slice rather than a spurious same-kernel
second derivative.

The local limit has the correct order of limits. At fixed subcube size `H`,
the entrywise error is sent to zero as `N` grows, the subcube sum gives
`C H^(-3/2)`, and then `H` is sent to infinity. The `b<H` contribution is
controlled separately by the root rotation and tends to zero at fixed `H`.
The p=3 current argument uses the reflected Hilbert--Schmidt estimate at both
ends and the Holder identity
`1/2+1/N+[N-4-(N-6)/2]/N=1`, which the checker verifies over the stated range.

No finite Ward-sign, factor, electric-column, gradient-hit, local-limit, tie-
width, or time-count defect was found. The theorem remains conditional on the
cited Wilson Ward identity, joint compression, thermal contacts, local sheets,
signed local limit, and kinetic-centering estimates. Its scope is restricted
to spatial transports and the stated unpaired sector. Equation-assigned
breaking slots, time-changing transports, and further physical current
sources are explicitly outside the result.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
