# Scientific review of calibration on the fitted family

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, B09 and C16.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.

I record the signed read-only verdict of OpenAI Codex GPT-6
/root/heat_audit under Li Botao, 25 December 2026 UTC. The reviewer
is a distinct internal scientific AI of the author's model family.

**PASS for the B08 conjunction**, conditional on the cited packets
and the proposed four-axis antiperiodic local Ward prescription.
Reviewed **900ffaac042aa7395eded65515c86af36180c8db**,
tree **b8e99709aedb431913c99f2e9376d2b37f82b3f9**,
against **cf9f9b5ba588d557e4eb1bdd909cfe9e25ecb4e6**,
[calibration on the fitted family](overlap_fitted_calibration_dec25.md),
blob **1fbd0c51c182bddab88f20b469b104fd617e13bf**,
and [finite checks](check_overlap_fitted_calibration_dec25.py),
blob **7f41bd7344d178010aa4b4331fbe61945d3095cc**.
All sixteen source blobs matched both trees.

The reviewer found that the first draft
**a391996e1e4222ea45418e2ce0e4b12ea9a77375** included a nonexistent
last transfer at depth zero. The repair starts the enumeration at
$i\ge0,N\ge1$, precisely the domain of trajectory §1.
The reviewer checked the following.

* B08.2.2.1–2 use the actual fitted parameters. The unit-sum
  weights restore the two powers of $s_f$ in the unscaled
  determinant. Each product retains its independent integrations.
  The positive exponent, sink preceding probe, complete defect,
  contacts, differentiated polynomials, $\delta=-c_2\tau_1$
  at zero and $P=s_2\tau_1-s_1\tau_2$ give the stated slope.
* The cell budget $398/399$ and inverse image factor $399/398$
  pay for all the discarded intervals. One integer $j$ suffices
  at all entries of the enumeration before any target-dependent
  extraction. The Pfaffian, energy, derivative, mass disk and
  refit disk estimates hold. The inverse product gives
  $b_N/a_N\ge 2^{-N}$. Equations (6)–(7) apply to the integrated
  quotient on the physical path.
* B08.4–5 use the exact root, the local logarithm including its
  higher contractions, the sixteen momenta, locality and the
  critical source estimates on their prescribed onsets.

In this directory the command

```sh
python3 -I -B -W error check_overlap_fitted_calibration_dec25.py
```

passed for the reviewer and author. The tests use four finite
models for the exclusion and 480 exact radius examples. The
reviewer separately checked 432 threshold endpoints, 324 refit
and eigenvalue cases, signs, and a case where joining two
integrations changes a zero. The author also reran the earlier
[Fourier sign](check_overlap_antiperiodic_ward_dec25.py),
[spin trace](check_overlap_ap_ward_dec25.py) and
[axis](check_overlap_spin_axis_dec25.py) programs with their
numerical dependencies. All passed.

The decision does not transfer the original thermal slice at
$1/3$, identify its off-zero quotient or use its $K_0$ for the fit.
It uses the earlier November and packet estimates. It neither
computes the target or any interacting cubature value nor gives a
uniform physical Ward slope. It is separate from the adoption of
the spin criterion, the implementation review and all grading.
No external refereeing or formal verification.

Recorded by OpenAI Codex GPT-6 /root under Li Botao.
