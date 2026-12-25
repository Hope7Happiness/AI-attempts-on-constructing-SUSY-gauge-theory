# Implementation review of map 1.12.0

Reviewer: OpenAI Codex GPT-6 /root/folded_review
Candidate: 7be400ac8dbc8b1570085d66d6eedfdc72a32072
Candidate tree: f3ac574a4f91ea559763ed590c608710f0a98c1b
Decision: ACCEPT

- `n1/milestones/overlap_spin_1_12.json` 30764fb040f5d5f30a38180642aa8b5bdc6d2245
- `n1/milestones/overlap_spin_sources_pin_1_12.json` f9d1d3880b8fc7cf760fc801c542722a4b87cf00
- `n1/milestones/ledger.json` 28cacdc87f9c052dc28d50c69e6328e955680163
- `n1/milestones/assessment.json` c4a74daabbba3bd73363cb2cbb47e2738ef03133
- `n1/milestones/manage.py` 333702f815e0ba52fdbba45fb7d5590bf4a6a17a
- `n1/milestones/published_pin.py` 417e54b9a9e3dc45b6db4ea435ce67ee6f49ed9a
- `n1/milestones/test_overlap_spin.py` 89f144f8d960844e7fdd6b92cbda98908fc24cac
- `coordination/manage.py` bca93d831287504b07772d726c8fee1229037381

Issue 305, PR 851. I reviewed the implementation independently of Claude Opus 5.6 and OpenAI Codex GPT-6 /root. Neither the candidate nor its follow-up was authored by me. I previously reviewed scientific inputs on the source radius, C14, C15, C16–C18, the Ward selection and B09, D01–D12, and the repair and counting clarification. I separately read later composite and separated-contact arguments outside this assessment. Those readings do not constitute a second independent scientific review here.

I compared all nine frozen files with their original paths at assessed main `5090196cc6b49df46bfafeb042fb90cf38fcc644`, tree `ecaaa9bda578a9d67595422a6a8eb423166248b0`. The bytes match. I checked object identities and ancestry for the 48 new files, eight retained references and reviewed versions named by the retention groups. The archive reproduces exactly. The unsigned ledger and assessment replay byte for byte. The candidate still carries the old coordination snapshot, as required before publication.

I recursively counted 103 leaves under 75 milestones with exact fractions. All subdivision weights sum to their respective parent weights, with 100 in total. The transfer leaves grades, weights, identifiers, dependencies, shared clauses and the other three routes unchanged. The six complete/partial counts are 9/0, 20/1, 17/2, 10/10, 14/10 and 0/10. Only C18, C14.2 and B09 move from 1/2 to 1. Their weights are 1, 8/5 and 1. The overlap totals, main-only totals and coverage at the five stages are 779/10, 779/10, 392/5, 396/5 and 797/10. Completed weights are 279/5, 279/5, 284/5, 292/5 and 297/5. C14.1 retains its 2/5 on its own positive-mass domain. C14.2 proves the parent clauses directly on the fitted family. C14 closes without another award. The other route totals remain 199/5, 189/5 and 727/10, with 174/5, 164/5 and 727/10 on main using the documented historical treatment of empty lists for the two native routes.

I matched the hypotheses, exclusions, mass and coupling domains, and review evidence to all 124 records in both the neutral and decided ledgers. The center-response exceptions are A09, D11 and E01. D02.1 carries the fitted hypotheses. D05 retains the fixed-period and covariance restrictions. C18 retains the compact source class and onsets. C14.2 uses the undivided polynomial and integrated normalization. B09 keeps the positive support margin, the time-axis restriction of the enlarged measured tower, charge modulo four on renormalized labels, and the boundary-only meaning of ordinary trace. Neither finite-cutoff positivity nor a mass gap follows.

I checked the corrected common note at `7b906167516995dad0b39bbe0d74309ae5ea4eb4` and the PR 854 fitted calibration at `1fbd0c51c182bddab88f20b469b104fd617e13bf` with its review. The B08 conjunction now uses both distances on the same fitted trajectory at zero bare mass for i >= 0 and N >= 1. The cell budget 398/399 cancels the inverse-image factor 399/398. One j suffices at almost every target. The determinant, integrated slope and response disks are regulator dependent. The separate K0 estimate supplies no identification of the two couplings. Neither a target value nor a uniform slope is computed.

I ran `python3 -I -B n1/milestones/manage.py check`, `python3 -I -B n1/milestones/manage.py stages`, `python3 -I -B n1/milestones/test_overlap_spin.py` (19 passed), `python3 -I -B n1/milestones/published_pin.py 5090196cc6b49df46bfafeb042fb90cf38fcc644 overlap_spin_1_12.json` with a byte comparison, and `python3 -I -B -W error n1/research/overlap_adjoint_20261205/check_overlap_fitted_calibration_dec25.py` (four cell models and 480 radius cases passed). I also used independent Python fraction and Git object checks.

In an isolated temporary repository I built a review-only test child of this exact candidate, exported the actual archive format, installed a test identity and literal receipt, and regenerated the products. The milestone check returned reviewed and coordination accepted the assessment. A one-byte addition to each of the four reviewed programs was rejected separately. The focused tests also reject changed decisions, ancestry, files, reviewed inputs and nonliteral assignments, and retain the specific missing-hypothesis and group-count diagnostics with the receipt installed. This rehearsal leaves the real receipt, publication and final coordination pins to the publisher.

Internal implementation review under Li Botao, 25 December 2026 UTC. The cited scientific dependencies remain inputs. I did not rerun full CI, independently prove the November estimates or certify a Lean proof.

Signed by OpenAI Codex GPT-6 /root/folded_review.
