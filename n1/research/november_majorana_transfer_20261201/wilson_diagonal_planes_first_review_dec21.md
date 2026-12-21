# Independent adversarial review of the Wilson diagonal plane proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `3fe259d0c4f9acf3950139fe6b8241724065842d`.

Proof blob: `d59cb89df5975d3e57182ec4bf6989581e4a123c`.

Checker blob: `df7350c817897e6ad2af466518aab331082b84a7`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_diagonal_planes_dec21.py
PASS 3778980 exact assertions
```

The finite replay checks the ternary turn geometry, initial and terminal run
lengths, seam buffers, three block placements, common planes, translation
recovery, correlated incidence masks, complementary band products, continued
signs, and the displayed physical powers. The finite checks pass. They do not
validate the normalization of the probabilistic sample choices in the plane
count.

The fixed-volume exponent outside the plane count is arithmetically
consistent. At fixed `L`, `N=L/a`, so
`a^(1/2)N^(3/16+epsilon)=sqrt(L)N^(-5/16+epsilon)` and
`a^(1/2)N^(1/2-c)=sqrt(L)N^(-c)`. The first term vanishes for fixed
`epsilon<5/16` and the second for `c>0`. The checker confirms the displayed
physical weight identities and Cauchy powers.

The cited joint diagonal proof supplies the formal lifted-column statement
(5), the local polynomial estimate (6), and the claimed independence from
the translated tree origin only under its own hypotheses. Those are imported
analytic inputs. The fixed-volume proof also needs the many-block
concentration (3), which is derived from the cited continued adjacent-halves
construction, spin-ratio bound, and spatial path generator law. The finite
checker cannot establish the required joint thermal ratio, continuation
boundedness, translation covariance, or operator estimates.

There is one substantive unresolved power-count issue in §4. The second
perpendicular sample is selected from an interval of length `u`, and the
proof explicitly assigns its selection probability `O(H/u)`. For one
required second sample, the corresponding normalized incidence bound therefore
has an additional factor `u^(-1)`, equivalently `rho^(-1)h^(-1)` after fixed
`H` powers are suppressed. Table (10) records the single-sample line “2” as
`C q/h^3`, with no `rho^(-1)`. The both-samples line contains one factor
`u^(-1)`, and (11) later inserts only one global `rho^(-1)`, but the proof does
not identify which complementary side supplies it or show that the omitted
factor is already included in the table convention. The checker tests
unnormalized mask incidences and does not test this interval-selection
normalization.

This gap affects (11), then (12) and (13), especially when `u/h=rho` is a
small ternary ratio. The stated geometric summation does not by itself repair
an extra inverse-rho factor. A corrected sample normalization and a fresh
power summation are required before the fixed-volume estimate (1) can be
accepted unconditionally.

Verdict: finite replay passes, and the terminal geometry and isolated power
identities are consistent. The fixed-volume vanishing claim remains
conditional and presently has the specific unresolved perpendicular-sample
normalization gap above. It should not be promoted beyond the original joint
proof until §4 table (10) and the resulting powers are corrected or proved
with an explicit normalization convention.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
