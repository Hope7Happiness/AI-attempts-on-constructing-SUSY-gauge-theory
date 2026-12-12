# Independent implementation review: 7 December source exchange

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/score_audit`. Implementation author: ChatGPT GPT-6 Astra Pro,
`/root`. Date: 7 December 2026, Asia/Shanghai. Routes:
`wilson_majorana` and `adjoint_overlap`; scientific workstreams #270
and #305. This is a distinct internal AI implementation review, not
external human refereeing or formal proof certification.

**Decision: accept the four default partial-status changes and their
exact generated scores. No atomic gate becomes complete.**

## Frozen inputs and outputs

The scientific publication is merged PR #410, commit
`0ae1ee7f77a6c5c5fa0fa2c26223755685f58e26`, tree
`31a769c86adbf68af73c889bd6c4ce69025b837e`.
The comparison baseline is the ledger and assessment at that exact
commit, before the separate scoring implementation. I independently
checked that both saved baseline JSON files equal those Git objects.

This acceptance binds the following complete file contents:

| File | Git blob |
|---|---|
| [ledger.json](ledger.json) | `3a2e8ba5099defa4eda009ba133d136f72dc01a1` |
| [assessment.json](assessment.json) | `2c3664612c66f2236f0ca41fe94d04f768f17666` |

The published proof blobs remain:

| Accepted scientific supplier | Git blob |
|---|---|
| Wilson physical equation distributions | `3e30c28545f76b2563ca8681e35fe39fafca7275` |
| Wilson center data in the controlled joint limit | `a9ef7422941179c775e4336fc60915bd769c071f` |
| Complete overlap connected-source Legendre transform | `6bf054b919411cb4bde43e428df8ca2a752c26c7` |

The Wilson full-field quadratic-amputation companion, proof blob
`0fa2e28964fa6c31669f3cb57891e88e66e4af18`, is published but receives
no additional credit and has no newly registered scoring evidence.

## Exhaustive preservation and source audit

I compared every recursively nested ledger record against the baseline,
independently of the canonical renderer. The map still has 75 milestones,
86 atomic gates, four routes, 344 atomic route records and exactly
100 points. All acceptance statements, route-specific acceptance
clauses, weights, divisors, credit units, dependencies, conjunctions,
scope boundaries, category budgets and scoring instructions are
unchanged. Every historical assessment update, revision record,
evidence-branch record and guardrail is preserved.

Exactly 340 atomic route records are unchanged. The remaining four
change from `open` to `partial`, with no explicit grade override:

| Route | Atom | Unchanged weight | Default grade | New credit |
|---|---|---:|---:|---:|
| Wilson–Majorana | D03 | 2 | 1/2 | 1 |
| Wilson–Majorana | D04 | 1 | 1/2 | 1/2 |
| Wilson–Majorana | D11 | 2 | 1/2 | 1 |
| Adjoint overlap | B08.5 | 1/5 | 1/2 | 1/10 |

Each changed record has the previously reviewed full-criterion scope
review, its named remaining conditions, additional hypothesis checks
and explicit exclusions. Existing closure evidence, hypothesis checks
and exclusions remain exact prefixes. The only other route-record
edit is the explanatory `adjoint_overlap` B08 parent closure note;
its status remains `partial` and it receives no separate credit.
The parent B08 evidence list additionally indexes its child's six new
sources. No Wilson B08.5 credit is added.

All 955 prior evidence records, including their availability labels,
are preserved exactly and in their original order. The registry appends
16 distinct entries: five for the Wilson contact packet, five for the
center packet and six for the overlap packet. For every new entry I
verified its identifier, repository URL, path, PR number 410, publication
commit, `assessed_main` availability and Git blob against the actual
merged Git tree. The proof, finite checker, actual receipt and signed
reviews match the sources used in the scientific acceptance. There
are 971 evidence entries after the append, without duplicate identifiers.

The assessed-main anchor, date and two affected route-assessment scopes
are updated; the earlier Wilson assessment anchor is retained explicitly.
The native route scopes are unchanged. The common review narrative is
appended, preserving its previous text. This is not a fresh availability
audit of earlier open-pull-request evidence.

## Scope and exact arithmetic

The implementation preserves the acceptance boundary of the published
reviews. Wilson D03/D04 concern the controlled balanced equation-source
family and bounded gauge-cylinder dictionaries along one common physical
subsequence, with the original negative Gaussian sign and complete
unnormalized source polynomial. They do not establish an unrestricted
interacting hierarchy or the actual critical Wilson mass. D11 retains
global SU(2) data, the zero angle and the declared center-source covariance
within that controlled hierarchy. It does not assert relative continuum
flux weights or full reconstruction.

During this implementation review I requested that the D11 closure note
say explicitly “source pullbacks within the controlled hierarchy.” The
final bound ledger contains that correction. Full arbitrary-source
pullback covariance at finite cutoff is thereby distinguished from
continuum passage for the proved source family.

Overlap B08.5 credits complete connected-source inversion, its nonlinear
axial identity and original mass insertion on the actual previously
proved Ward family, with the fixed-positive-terminal-spacing quadratic
bound. Its local physical soft-mass identification, uniform higher
interaction bounds and locality remain open. The scalar body and every
higher saturated source degree are retained. No criterion is weakened
to fit these partial results.

I independently recomputed the recursive atomic sums with Python
`Fraction`, without calling the canonical score function:

\[
 \frac{1177}{25}
 +2\cdot\frac12+1\cdot\frac12+2\cdot\frac12
 =\frac{1177}{25}+\frac52
 =\frac{2479}{50}=49.58,
\]

\[
 \frac{513}{10}+\frac15\cdot\frac12
 =\frac{514}{10}=\frac{257}{5}=51.40.
\]

The newly credited evidence is published on the assessed main commit,
so the same increments enter the main-only sums:

\[
 \frac{33}{5}+\frac52=\frac{91}{10}=9.10,
 \qquad
 \frac{373}{10}+\frac1{10}=\frac{187}{5}=37.40.
\]

Native original and native four-corner remain respectively
`199/5 = 39.8` and `189/5 = 37.8`; their main-only values remain
`174/5 = 34.8` and `164/5 = 32.8`. Completed atomic weights stay
`25`, `26`, `1012/25 = 40.48` and `184/5 = 36.8` in the four-route
order. No complete count increases. The headline is `257/5 = 51.40`
and the main-only headline is `187/5 = 37.40`. Cross-route coverage
remains `287/5 = 57.4`; its main-only value remains `479/10 = 47.9`.
Coverage is an inventory and is not substituted for a coherent route.

The independently calculated decimal and rational totals, grade counts,
completed-weight decomposition and main-only contributions agree with
every corresponding generated assessment field. The canonical read-only
validation was also executed:

```sh
python -I -B n1/milestones/manage.py check
```

It returned `valid: true`, 75 milestones, 86 atomic gates, 100 points,
Wilson–Majorana `49.58`, adjoint overlap `51.4`, and the stated unchanged
native scores. Generated assessment, catalog and README consistency
passed. No scientific fixture was unnecessarily rerun for this
implementation audit; their separately recorded exact replays remain
finite algebra checks.

The coordination snapshot is outside this frozen implementation review.
It must subsequently pin the actual scoring commit and pass its own
provenance validation; this review does not pre-certify that later edit.

I previously wrote the six scientific analytic/scope reviews for the
three credited packets and suggested the named scope clarifications.
I did not author the ledger implementation or its generated files.
All reviewers here are internal AI reviewers from the same model family;
only the existing default grades are used, so no different-family
grade-override certification is represented.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`, distinct internal
AI implementation reviewer.
