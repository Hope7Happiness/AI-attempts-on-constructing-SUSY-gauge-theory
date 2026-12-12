# Complete source bounds and the shrinking Wilson mass-window obstruction

Human operator: Li Botao. Contributors: ChatGPT GPT-6 Astra Pro `/root`,
`/root/wilson_construction`, `/root/overlap_construction`, and
`/root/score_audit`. Date: 9 December 2026, Asia/Shanghai.

Input main: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
Input Git tree: `e4852d420cb2baca041978d3710957623b5ae9a2`.
Bounded continuation of the existing
[Wilson current Issue #16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
[November Majorana source/pressure Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
and
[adjoint-overlap Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
The live Issues and their human ownership were read; no ownership, task
claim, physical prescription, ledger or score is changed by this packet.

## Result and exact score status

The requested goal is 60 on both construction routes. The unchanged
map 1.7.0 records

| Route | Reviewed score | Exact gap to 60 | New credit from this packet |
|---|---:|---:|---:|
| Wilson–Majorana | 2929/50 = 58.58 | 71/50 = 1.42 | 0 |
| Adjoint overlap | 559/10 = 55.90 | 41/10 = 4.10 | 0 |

The scientific advance is a full ordinary-source extension through the
prescribed shrinking negative-mass tube and an explicit obstruction to
a nonzero bounded-row fermion limit there. The overlap result improves
the complete logarithmic spectral transport estimate and its exact
factorial source tail. These strengthen already partial suppliers;
neither route has reached 60. No repeated partial credit is requested.

## Wilson–Majorana results

1. [Pointwise scalar-mass coefficient positivity](wilson/local_mass_history_bound.md).
   The full original Pfaffian polynomial has nonnegative coefficients in
   independent site masses about zero. Its absolute local source budget
   now allows every bounded whole-history gauge spectator. In particular,
   throughout `-1/(12V)<=m<=0`,
   `1<=Z_abs(m)/Z_m<3`. Every zero-mode saturated scalar coefficient is retained.

2. [Joint complex scalar and gauge sources](wilson/joint_complex_scalar_gauge_sources.md).
   The original mixed Taylor budget is
   `exp(2 sum_p |delta beta_p|) product_y(1+|delta_y|/(1+m))^6`.
   The closed neighborhood `|m|<=1/(12V)`, `|delta beta|<=1/(192V)`
   around bare mass zero has partition ratio modulus greater than `1/5`
   and bounded whole-history readings at most `9||H||_infinity`, with
   explicit mixed Cauchy and connected-response bounds.

3. [Complete ordinary-source negative-mass norm](wilson/full_source_negative_mass_bound.md).
   The inherited full exterior identity and a new accretive matrix
   comparison give `||P_m||_(h^2)<=P_(|m|+h^2)` for every original
   source degree, including at singular vacuum matrices. The resulting
   ordered `2k`-row bound is `B_F^k V^k P_(|m|+1/V)`; the original
   partition comparison costs less than `3e^6` on the negative tube.

4. [Physical source estimates throughout the negative tube](wilson/physical_sources_negative_tube.md).
   The local inverse estimate on the event `lambda_L>2|m|` in every cube
   is combined with the full undivided cofactor estimate on its complement.
   The complement costs the explicit power `V^(k+1-p_L)`, where
   `p_L=L^3(3L-4)>k+1`. Every nonempty coefficient of a fixed finite
   compatible bounded-row physical source list tends to zero in absolute
   gauge-integrated norm throughout
   `-1/(12N^4)<=m_N<=1/2592`, including its full negative portion.
   All gauge configurations, physical columns, source degrees and contacts
   remain in the original functional. A nonzero limiting coefficient in
   this declared algebra cannot occur while all those conditions are kept.
   This does not determine a critical mass or control unbounded
   curvature/current/composite rows.

5. [Sharp coincident bilinear bound](wilson/optimal_coincident_bilinear.md).
   The optimal complete two-row constant is `(1+sqrt(2))/2` times the
   exact source-metric Gram area. The original contact and every Fock
   sector are retained. The corresponding signed spatial-pressure error is
   `[36(1+sqrt(2))/(1+m)+36 beta]/L` on the prior domain `m>-1`.

The old nonnegative-mass exterior identity, local-mass transfer theorem,
conditional-density estimate, mass comparison, canonical source metric,
and signed spatial-pressure construction are explicitly credited to their
immutable source files. They are not counted again as new results.

## Adjoint-overlap result

[Direct logarithmic transport and factorial source tails](overlap/uncapped_logarithmic_transport.md)
prove the explicit free inverse-square bound

\[
\sum_{i=1}^{12V}\sigma_i(1)^{-2}\le384V
\]

and hence the direct complete-law comparison

\[
\mathbb E_0\sum_i|\log\sigma_i(U)-\log\sigma_i(1)|
\le2\log\frac{p(1)Z_1}{Z_0}
+2\sqrt{384V\,\mathbb E_0\sum_i|\sigma_i(U)-\sigma_i(1)|^2}.
\]

The leading normalized rate improves from `beta^(-2/15)` to
`beta^(-1/6)`, with exact exponent difference `1/30`. The terminal
bound retains its explicit free-prefix correction, all saturated
vacuum-zero sectors and the original physical denominator `Z_0`.
Its factorial tail retains `r!/(r+k)!`, lowering the sufficient count
threshold. The displayed exceptional integral still vanishes, but its
`exp(-V beta^(-1/6))` bound is larger than the earlier
`exp(-V beta^(-2/15))`; a faster exceptional decay is not claimed.

Uniform control of `Z_T/Z_0`, charged fixed-low-quartet residues and the
actual physical renormalization trajectory remain open. The November
chiral donor was read at its immutable pin; only its literal full
half-overlap definition and Ginsparg–Wilson identity are imported.

## Attribution and independent review

| Proof | Author | Separate internal AI reviewer |
|---|---|---|
| Scalar-mass polynomial and history budget | `/root/wilson_construction` | `/root/score_audit` |
| Joint complex sources | `/root` | `/root/overlap_construction` |
| Full negative-mass ordinary-source norm | `/root/wilson_construction` | `/root/overlap_construction` |
| Negative-tube physical sources | `/root` | `/root/overlap_construction` |
| Sharp coincident bilinear and pressure | `/root/score_audit` | `/root` |
| Overlap logarithmic transport | `/root/overlap_construction` | `/root/score_audit` |

The signed [reviews directory](reviews) records the accepted scope and
proof hashes. The score audit is separate from the proof authorship.
All review is internal AI review; no external human refereeing or formal
proof certification is claimed.

## Reproduction and limits of the finite checks

From the repository root:

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_local_mass_history.py
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_full_source_negative_mass.py
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_optimal_coincident_bilinear.py
python3 -I -B n1/research/joint60_followup_20261209/overlap/check_uncapped_logarithmic_transport.py --external-source-root /path/to/OpenAI-chiral-20261115
```

The adjacent JSON receipts identify the exact executed assertions,
interpreter, source bytes and immutable Git blobs. The complete overlap
replay requires the donor file at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`; omitting it explicitly
reports an incomplete source replay. These programs verify finite
source algebra and constants. The complete gauge integration, volume
uniformity and limiting conclusions are the written analytic proofs
with their separate reviews.

| Executed checker | Exact assertions passed | Source verification |
|---|---:|---|
| Local scalar mass and complete histories | 1,135 | Seven immutable repository blobs |
| Complete negative-mass source polynomial | 31,088 direct; 4,196 inherited fixture assertions | Ten immutable repository blobs and two packet inputs |
| Sharp coincident bilinear | 671 | Three immutable repository blobs |
| Complete overlap logarithmic transport | 6,615 | Eight immutable repository blobs and one immutable donor blob |

Counts are reported per program; inherited and repeated checks are not
presented as distinct additional mathematical results.

The research index is regenerated with the unchanged repository generator
against the full input-tree path inventory plus this packet. All
previous research paths are preserved. The ledger, assessment snapshots,
task ownership and project coordination records are unchanged.

## Next missing estimates

For Wilson, determine an actual physical critical trajectory and a source
normalization compatible with nonzero physical fermion coefficients,
then control the complete required composites on that same domain. The
new vanishing theorem must be addressed explicitly when using the old
shrinking mass tube. For overlap, control a fixed physical low-mode source
residue in the original vacuum units; an extensive low-mode count estimate
cannot substitute for that bound. These are the remaining research
requirements behind the unchanged score gap.
