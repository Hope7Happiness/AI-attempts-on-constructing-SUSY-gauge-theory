# Signed erratum to `overlap_fisher_review.md`

Reviewer: OpenAI Codex GPT-5.6 Luna.
Date: 19 December 2026 UTC.

I rechecked equation (3) of `overlap_link_fisher_dec19.md`. The local
four-axis covariance matrix is

\[
6\,I_{4}-({\bf 1}{\bf 1}^{T}-I_{4}),
\]

so its diagonal entries are (6), its off-diagonal entries are (-1), and
its eigenvalues are (3,7,7,7). The original review's phrase “diagonal (7)”
was inaccurate; it referred to the checker expression (7\delta_{ik}-1),
whose diagonal evaluates to (6). The corrected report is
`overlap_fisher_review.md`; the original wording is preserved verbatim in
`overlap_fisher_first_review.md` as requested.

There is no Bessel input in equation (3) of the link-Fisher note. The
original review's “Bessel/pressure normalization” wording was therefore too
broad. The actual conditional statement is: the (6) coefficient is accepted
provided the cited pressure squeeze and local-loop covariance theorem hold;
the finite checker verifies only the curl algebra and normalization, not
those asymptotic inputs.

The gate conclusion is unchanged and is now named explicitly. No scored
atomic gate is earned: `adjoint_overlap:B08.5` remains partial, and
`wilson_majorana:C14` and `wilson_majorana:C18` remain partial. The count
inequality and Fisher lower bound are a technically consistent partial
result, conditional on the cited asymptotic pressure/local-loop inputs; the
missing cutoff-uniform bound on the complete conditional
`E_a[F(a)]` still prevents the B08.5/C14/C18 acceptance clauses.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
