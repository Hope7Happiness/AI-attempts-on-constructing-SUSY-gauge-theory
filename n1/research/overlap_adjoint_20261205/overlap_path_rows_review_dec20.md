# Independent technical review: overlap path rows

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `d4312f41686e59c2fe91e03d5d6bf9fc92c88858`.

Proof blob: `ce2da2dbd6f781b1b1d980ae0a8c01a55903b91a`.
Checker blob: `0b2c19e17d6ff302bbb00642fb80c4e57cf71f7c`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_rows_dec20.py
```

Result: `total 3156`, with all named checks passing.

## Technical audit

The terminal weights are normalized by their Euclidean norm, so the inner
half-box and support estimates give the stated `c d^2` to `C d^2` bounds.
The averaged terminal columns are contractions, and periodicity follows from
permuting the offset classes under a lift translation. The checker covers
translation, norm, terminal-weight, and cutoff identities.

The path comparison couples identical offsets and uses meetings before the
column square sum. The `min(1,2h/k)` meeting and `h/d` miss probabilities are
inserted linearly in the coupled averages. Splitting the dyadic sum at `h`
gives the uniform `C alpha sqrt(h)` term, while the fourth-mean errors sum to
`C ell h epsilon`. The exceptional deficit estimate uses the independent
offset pair and the same translated rectangle shapes; it does not require a
global frame.

The color recursion preserves the exact identity. Since `c_d^2+s_d^2=1`
and the normalized first block is a partial isometry, the concatenated rows
satisfy `F_d F_d^dagger=1_3`; the zero first block fallback is explicit. The
inverse-square-root Lipschitz bound applies whenever the deficit is at most
the nonexceptional threshold. In the iterated estimate, the indicator
`E_{2d}` is the parent-level fallback coefficient multiplying the child scale
`d`, so its indexing is consistent with the recursion. Orthogonality of the
adjoint transport preserves the estimate for every displacement.

The final dyadic sum has only logarithmically many levels. The top weight
change and lower-level exceptional fourth means each contribute the stated
`h epsilon` scale after the cutoff, and the fixed row construction retains
the original spin and terminal-row interpretation.

## Verdict

No defect was found in the deterministic offsets, terminal columns,
normalization fallbacks, transport scale, meeting/miss probabilities, site
norms, or recursive color identity. The finite checker receipt validates the
listed combinatorial and norm tests. The result is a scale-dependent color-row
construction on the declared full-law event; it does not itself prove a full
physical source hierarchy or continuum closure.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
