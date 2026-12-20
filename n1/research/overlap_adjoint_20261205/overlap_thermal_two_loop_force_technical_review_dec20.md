# Independent technical review: thermal two-loop force

**Verdict: PASS.**

Reviewer: OpenAI Codex GPT-5 `/root/two_loop_technical_review`, 20 December
2026. Independently reviewed `overlap_thermal_two_loop_force_dec20.md` and its
checker against arXiv:0904.3117 equations (38), (39), (120)--(128).

Verified:

* The finite-colour adjoint-Majorana normalization and `k(N_c-k)` factor are
  correct.
* The Bernoulli reduction gives
  $$
  v_2(q)=q^3-\frac34q^2+\frac3{64},\qquad
  v_2'(q)=-\frac3{8\pi^2}v_1'(q).
  $$
* Folding `q=1/2-u`, center subtraction, the force sign and the resonance
  value are correct.
* For SU(2), `g_t^2=2/log n`, and the uniform factor is strictly greater than
  `35/36` for every `n>=36`.
* The corrected source convention `B_1(0)=0` is handled exactly;
  `B_1D_3` is continuous at the endpoint.
* The unrestricted-law interface inequality is algebraically valid and does
  not assert lattice or interacting control.

The first review found the endpoint convention defect: the draft initially
used the interior formula `B_1=x-1/2` at zero. The integrated version now uses
the source value `B_1(0)=0`, states why `D_3(0)=0` makes the potential
continuous, and tests the endpoint separately. Independent replay after this
correction passed **2,748,408 exact checks**.

No technical objection remains.
