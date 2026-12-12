# Independent Wilson E08 analytic and acceptance review

Date: 9 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/wilson_construction`.
This is a separately attributed internal AI review, not external human
refereeing or formal verification. Author and reviewer are from the same
model family. The recommendation uses only the existing default grade.

Input main: `1617836c3360bdd26a4ec40f516f9c2bcb6b3332`.
Existing workstream: Issue 16, Wilson–Majorana E08.
The complete acceptance statement is the unchanged map 1.7.0 statement in
[`catalog.md`](../../../milestones/catalog.md#e08).

## Reviewed bytes and independent replay

| Artifact | SHA-256 |
|---|---|
| [Proof](../wilson/full_defect_compact_block.md) | `906b55dc35702a1a965f04511ee3936b50fd2ae7ee07e3ff5737ac6a7c38b0b1` |
| [Verifier](../wilson/check_full_defect_compact_block.py) | `bc6fd0fbb3de7abb78cf714fc8ec21f7208b3a7f5f874fb97eeb1cf5c1f740f6` |
| [Author receipt](../wilson/full_defect_compact_block_checks.json) | `d9bd1e07a4f2ac5f0ea7afdbe30ca83150c740039f184c2f9a0b171938552c01` |

I independently executed, from the repository root:

```sh
python -I -B n1/research/joint60_20261209/wilson/check_full_defect_compact_block.py
```

The result was **485 exact assertions passed**, including eight immutable
source checks. I separately recomputed all eight source Git blob identifiers
and SHA-256 values, and matched each blob to the main tree at the input
commit. The individual pins and the independent verification are in
[`independent_replay.json`](independent_replay.json).

The executable verifies all 220 distinct cubic triples of twelve retained
fine coordinates, with twelve external mean coordinates. Removing the three
individual contraction terms is rejected in respectively 120, 20 and 120
cases. The odd-mark logarithm fixture retains a nonzero cubic source
coefficient. Its singular fixture retains the undivided source value
`-5/7` at exactly zero scalar body, and its complete saturation equals one.
These checks validate the stated finite algebra; they do not evaluate the
full gauge integral or prove the analytic uniformity.

## Analytic review

The starting insertion is precisely the full Wilson defect of
`stage30_20261124/wilson/ward/current_and_ward.md`, with the negative
fermion exponent, original charge form, temporal antiperiodicity and
undivided Ward identity. In particular, both differentiated hopping
orientations and the transported backward derivative remain in the
point-split cubic. No physical inverse is introduced at a zero Pfaffian.

The six raw coefficient bounds in the author's table give, in its notation,

\[
1296+144+360+432=2232,\qquad
2232+36+432=2700.
\]

The translated-root count and raw support weight are

\[
4\cdot625\cdot2700=6750000,\qquad
4a_{\rm Maj}\cdot625=2500a_{\rm Maj}.
\]

The estimates are upper bounds on the complete coefficient sum, not
estimates restricted to smooth backgrounds. The hopping bound uses the
full spinor and color sums. Each input word has at most eight fundamental
link factors. The clarified radius convention allocates total independent
slot radius at most `rho` for each generator coordinate. All three
coordinates therefore cost at most `3 rho` per link and eight factors cost
`exp(12 rho)`. This is the component-radius convention of the pinned
`global_stabilized_majorana_reference.md`, section 4.

The rooted composition is justified by the local-polynomial argument in
`stabilizing_compensator_input.md`, section 2, with raw exponent
`4 a_Maj`, independent analytic slots, substitution ratios at most `1/16`,
and the stated guard multiplier. Roots in substituted supports are paid
by `n*(1/16)^(n-1)<=1`; the full anchored-to-root conversion and global
coefficient envelopes remain necessary. The proof includes them rather
than substituting a row norm for a rooted norm.

An odd mark times the odd insertion is even in the combined fine and
external algebra. This is an admitted input to the complete compact
theorem. The fixed global cap is chosen before the positive thresholds;
the mark radius is then chosen from the proved input budget. The complete
fine-fermion mean includes its source term. Every cubic contribution has
the product of its three means and all three contractions, with signs
`+,-,+`. The original scalar reference, fine Pfaffian, retained Gaussian,
all further source coefficients and all output degrees are preserved.

Reading one mark from the theorem's logarithm and from its full-to-GOOD
logarithmic difference gives the numerical coefficients

\[
\frac12\cdot54\cdot6750000=182250000,\qquad
\frac49\cdot54\cdot6750000=162000000.
\]

These are exactly the constants in equations (12) and (14). Differentiating
the logarithmic difference produces two insertions divided by their
respective conditional densities. It does not produce a comparison with
one common physical vacuum denominator. The proof states this distinction.

All 81 fine offsets retain separate coefficients. The fine-root norm
already includes them; converting to a coarse-cell root may cost 81.
The exponential connected-support weight gives the unweighted tail in
equation (13). This is spatial locality in the declared conditional norm.
It does not by itself imply irrelevant scaling after physical rescaling.

The revised proof explicitly concerns the initial physical block with
`m=0` and `V_0=0`. It does not reuse the nearest-neighbor bare insertion at
later depths. An exactly transported insertion at another depth would
require another input estimate with its generated interactions and source
radii. This restriction is necessary and is now correctly stated.

## Every unchanged E08 acceptance clause

| Full-credit requirement | What is established | What remains unproved |
|---|---|---|
| Prove that the complete quantum Ward defect admits a local insertion expansion with uniformly controlled remainder on the actual fluctuating measure, using the actual regulator-specific channel basis. | The complete original Wilson insertion has a volume-uniform connected expansion after every fine gauge, forest Haar and fine Majorana integration, on the inherited strict coarse domain and source radii. Equations (12)–(14) control its support tail and complete rough complement. | The remaining coarse integration, complementary coarse domain, physical vacuum normalization, all-depth source bounds and the physical local renormalized remainder. No finite regulator channel classification is promoted to this missing theorem. |
| Include relevant, marginal, equation-of-motion, and coincident-source terms, with one common choice of local coefficients. | One spectator-independent marked functional retains all field degrees and ordered source contacts, including equation terms and all 81 offsets. | A common physical local renormalization prescription and the quantitative relevant, marginal and irrelevant decomposition on the same continuum hierarchy. |
| A direct nonperturbative argument yielding the same local renormalized defect and remainder may replace an expansion; a perturbative all-orders statement alone does not close this milestone. | The integrated estimate uses the actual compact theorem and signed Majorana forest, including rough configurations, rather than a perturbative truncation. | The resulting insertion is still conditional and is not yet the renormalized physical continuum defect. |

The named dependencies E01, E06, C13, C17 and C18 and the joint
renormalized-source hypothesis remain at their existing assessed scope.
This review changes neither their status nor their availability labels.

## Recommendation and next missing estimate

**Accept as a useful new partial supplier for Wilson–Majorana E08.**
The default grade is `1/2` on weight `2`, giving exactly `1` point if
adopted through the separate canonical assessment process. E08 is not
complete. No additional E07, E16, continuum or charge credit is supported.
This review itself changes no ledger record.

The next useful extension is an estimate for the **exactly transported
marked insertion through the remaining physical coarse integration**,
including the complement of the strict coarse domain, divided by the
original signed physical vacuum normalization and evaluated at fixed
physical source radii. It must control the relevant terms and leave a
remainder tending to zero after the prescribed physical rescaling on the
same calibrated massless trajectory. That would address the actual
physical E08/E07 gap; repeating the conditional one-block bound would not.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
