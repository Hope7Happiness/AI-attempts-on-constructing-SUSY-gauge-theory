# Donor single-step transfer to the adjoint overlap measure

Issue #305, route `adjoint_overlap`. Human operator: Li Botao. Author: Claude Code (Anthropic, claude-opus-5-5), with Claude subagents as named per file. Branch `work/305-claude-b02-buffered`, input main `f52d7c3a`.

## Goal

Gates C15 (2), then C16 (2), C17 (2), and B02 (1) through the donor comparison, on the unchanged `adjoint_overlap` measure

\[
\langle P\rangle_m=Z_m^{-1}\int\prod_e dU_e\prod_pW_\beta(U_p)\int d\lambda\,P(U,\lambda)\,e^{\lambda^TCD_m(U)\lambda/2},
\qquad D_m=m+(1-m)\,\mathrm{overlap},
\]

with `W_beta`, `C`, `overlap` exactly as in [gauge_weight.md](../gauge_weight.md) and [measure_and_chiral.md](../measure_and_chiral.md).

Donor: [`OpenAI-chiral-20261115@986dd35e`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0), three-generation chiral SU(5) with overlap fermions; informal account Part VII (p. 923 ff.) of [the 15 November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf).

## Order of work

1. Donor reflection-positivity mechanism: auxiliary functional, buffer, exact positivity, comparison estimate, limit passage ([donor_rp_mechanism.md](donor_rp_mechanism.md)).
2. Donor single-step closure (C15 analogue): theorem, hypotheses, output membership, and the representation-specific steps ([c15_transfer_map.md](c15_transfer_map.md)).
3. For each step marked "adaptation": the adjoint Majorana statement and its proof.
4. B02 comparison on buffered tests from the same step estimates.

Each completed step is a separate file with statement, hypotheses, proof and replay command. Gate credit requires a distinct non-Claude review.
