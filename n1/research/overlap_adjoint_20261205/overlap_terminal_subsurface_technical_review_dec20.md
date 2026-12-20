# Independent technical review: terminal sub-surface event

**Verdict: PASS.**

Reviewer: OpenAI Codex GPT-5 `/root/terminal_subsurface_technical`,
20 December 2026. Reviewed
`overlap_terminal_subsurface_event_dec20.md` and
`check_overlap_terminal_subsurface_event_dec20.py` at input main
`95042789166aa0569d0f83a9987957a171a7d850`.

Independently verified:

* `E_top Pf(CD_b)=R_b^(-1)` and
  `0 <= Pf(CD_b) <= [2/(1+b^(-1))]^(r/2)`.
* The bounded-variable probability inequality has the correct direction.
* Squaring the Pfaffian and bounding the other singular values gives the
  claimed least-singular-value threshold.
* Inserting #683's terminal ratio gives equation (5), including both
  monotone replacements.
* `3/50-1/15=-1/150`, and the scalar blocker proves that the ratio estimate
  alone cannot give a fixed event.
* The exact checker passes.

The initial review required the opening to distinguish the guaranteed lower
bound from the unknown actual probability and corrected one checker comment
about closed-threshold saturation. Both corrections are present. No technical
objection remains.
