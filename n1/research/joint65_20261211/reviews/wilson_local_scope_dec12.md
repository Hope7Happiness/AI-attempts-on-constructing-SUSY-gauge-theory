# Wilson local-limit and Ward-sheet scope review

Date: 12 December 2026
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer
Human operator: Li Botao
Proof author: OpenAI Codex GPT-6

This is an independent scope and score audit. A separate technical reviewer is
checking the individual proofs. This report is not external human refereeing,
formal verification, or a different-model-family sign-off for a nondefault
grade. No grade-file edit is proposed.

## Immutable pins and change set

Base GitHub main: 4e13758411b0e111875feb77b2c05c567aabdb09

Audited tip: 5c88ed7a9c493fd699a8a9493cc877a9376e79af

The diff in n1/research/joint65_20261211 adds exactly 16 files and 3,617
lines: eight proof files and eight checker files.

The sixteen file pins at the audited tip are:

| Proof commit | Proof file | Proof blob | Checker file | Checker blob |
|---|---|---|---|---|
| 4d01fefe00c6e817c8ac07ce44c0dd16299f33eb | wilson_all_periods_dec12.md | 8440d56b7047d69a404e39a63de49972ff562650 | check_wilson_all_periods_dec12.py | 68be1838464ff6d03507087c725ae4f53572ec23 |
| 3f24e26da76991bd1818cde603e038a43570ddd8 | wilson_fock_limit_dec12.md | f16b0bda11775e81fbec2a49f78dcd4f758888c7 | check_wilson_fock_limit_dec12.py | 81168e099d94511335f444baae5c461890c4ad4d |
| 575924588ca4bdb50b07ffcb71ad9f89ebf5903d | wilson_odd_spectrum_dec12.md | 1636635cdf20454b26a61d527e62a8ed91c01581 | check_wilson_odd_spectrum_dec12.py | 1aa337e9ddd1774d2beb34c58992cbe773d230de |
| 871e55e5485584950c62382a0ef690c997978b81 | wilson_patch_limit_dec12.md | 626607a1cbf3dc60934ca61aba658e8ec6a4ce16 | check_wilson_patch_limit_dec12.py | 901ce2b8c1190d0335175e0289399e4feaaa58bc |
| 30ff0933db1c2f6d78970fee6d571e58189da144 | wilson_sheet_limit_dec12.md | 4a02a828eed4a2d5f9a73ab9516ac700cc98cc26 | check_wilson_sheet_limit_dec12.py | 936bf104ec3d89d374bf21edb5757d01fbf80e2f |
| 9e455e2e567f9afe4a45af68665d32a9b0cc72b0 | wilson_slice_limit_dec12.md | f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5 | check_wilson_slice_limit_dec12.py | 92d629273a23424a4a3a75d0a19c78a5b8fd5ff3 |
| 03628f8318f037f885b4a27bdcd0ca77234c1db5 | wilson_two_interval_limit_dec12.md | d50a387d31d5d97ee7acae78a7f1fea702ab5124 | check_wilson_two_interval_limit_dec12.py | f3b40614d9506eea156cae0c5c26c48d71b91a76 |
| 5c88ed7a9c493fd699a8a9493cc877a9376e79af | wilson_ward_spectrum_dec12.md | 97f6c47e5794e30a89ba47fc406adecfbc8832a6 | check_wilson_ward_spectrum_dec12.py | 3a1ea52a7f45bf59bcdf61877b0a20ad064a8054 |

Commands below are portable and were run from the repository root.

## Exact checker replays

~~~sh
python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_all_periods_dec12.py)
# Total 26503

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_fock_limit_dec12.py)
# Total 7062

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_odd_spectrum_dec12.py)
# Total 7938

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_patch_limit_dec12.py)
# Total 2274

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_sheet_limit_dec12.py)
# Total 2665

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_slice_limit_dec12.py)
# Total 7502

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_two_interval_limit_dec12.py)
# Total 54922

python3 -I -B - < <(git show 5c88ed7a9c493fd699a8a9493cc877a9376e79af:n1/research/joint65_20261211/check_wilson_ward_spectrum_dec12.py)
# Total 33205
~~~

All eight checkers pass. The aggregate is 142,071 exact finite assertions.
These are finite algebraic checks; they do not certify the analytic limits or
the existing physical acceptance conjunctions.

## Scope findings

### All-period and local-limit chain

The all-period proof extends the transferred signed Wilson estimates to every
integer N at least 36 in the declared logarithmic beta family. It supplies
thermal tails, mixed spatial moments, kinetic transport, pointwise contacts,
and an absolute comparison on the declared compact mass interval.

The Fock, odd-spectrum, slice, and patch proofs then give fixed-degree,
fixed-width local limits with the original Majorana signs, coincident contact
terms, and bounded ordered words. The two-interval proof adds clustering and
scaled finite differences when both cyclic gaps diverge.

These results remain fixed-source and fixed-degree statements. They do not
construct the full renormalized physical source hierarchy, a common critical
mass trajectory, or a scale-induction normalization for all source degrees.

### Physical sheet

The sheet proof genuinely treats spatially summed physical current/probe
profiles whose plane-wave or constant entries are N^(-3/2), so their l2
norm is 1. It retains both temporal half-clovers, the original Clifford
contractions, and the signed transfer measure. It identifies weak
spectral measures and gives small-energy control of the form C u^4 after the
beta limit. It also gives scaled time-difference decay when both cyclic gaps
diverge.

The order of limits is part of the result. The proof explicitly does not give
a finite-cutoff power estimate down to u equal to 1/N, a relative estimate
between two vanishing amplitudes, or a complete renormalized continuum
current family on the critical trajectory. The patch theorem itself restricts
time width; the sheet theorem supplies the stated spatial sums but does not
replace the missing physical source and denominator theorem.

### Positive c2 and the original denominator

The Ward-spectrum proof uses the original signed partition Z_N in every
readout denominator. Its positive two-step transfer identity is an actual
original-measure identity, not an auxiliary denominator substitution:

- c2(t)/g^2 has a positive spectral integral;
- on the stated cap it has the lower bound
  b_epsilon exp(-t(|log(1+m)|+epsilon));
- for m tending to zero, its logarithm divided by N tends to zero;
- fixed centered time differences are small relative to c2.

This is auditable positive c2 evidence. It is not the mixing determinant and
does not establish the Ward root. The proof itself leaves open:

- the sign of the complete P at the lower mass endpoint;
- a cutoff-uniform lower bound on the absolute mixing determinant
  widehat-delta;
- the admissibility of a mass with N times P divided by widehat-delta
  tending to zero.

The absolute comparison in the all-period proof controls the stated vacuum
coefficient on the declared family. It does not, by itself, supply the
complete signed numerator sign and denominator/root conjunction required by
Wilson B08.

## Existing grading implications

The base assessment gives Wilson--Majorana route score 70.1, namely 701/10.
The relevant existing default dispositions are C14 partial, C18 partial, and
B08 open. The following are the only logical implications of this submission:

| Existing gate | Supported implication | Disposition |
|---|---|---|
| B08 | Positive c2 and original-denominator readouts are partial inputs; no negative complete Ward numerator, mixing lower margin, admissible tuned root, or compatible trajectory is proved | Open, unchanged |
| C14 | Fixed-degree local words, sheets, and current spectral bounds are partial source evidence; physical-resolution infrared/source integrability and the full critical source hierarchy remain open | Partial, default 1/2 unchanged |
| C18 | Fixed-lattice pressure and local normalized readings are not extensive vacuum extraction plus uniform retained-source normalization through scale induction | Partial, default 1/2 unchanged |
| D01 | Sheet and local limits are not convergence of the specified complete renormalized two-point family on the actual critical trajectory | Existing partial status unchanged |
| D02--D04 | Fixed-degree bounded words and subsequential spectral limits do not give every higher source coefficient, one common hierarchy, and all physical test seminorms | Existing statuses unchanged |
| D05 | No nonzero separated interaction witness incompatible with the complete Gaussian/Wick hierarchy is established | Existing partial status unchanged |
| E07 | Bounded bare Ward contacts and finite-sheet estimates do not make the physically normalized complete defect tend to zero, including source-weighted reconstruction and fermion-minor terms | Existing partial status unchanged |
| E08 | No local nonperturbative insertion expansion with one uniformly controlled remainder on the full fluctuating measure is supplied | Existing partial status unchanged |
| F03--F10 | No limiting global charge domains, physical adjoint/operator algebra, momentum-normalized anticommutator, or supersymmetric vacuum is constructed | Existing open/partial statuses unchanged |

The physical sheet, positive c2, and retained original denominator therefore
constitute auditable partial evidence only. They do not justify a score
increment or a nondefault grade under the existing workflow. No invented gate
or route criterion is used.

## Final decision

No substantive fatal finite-check issue was found within the declared scopes.
The eight pairs are genuine partial suppliers for Wilson local limits,
physical-sheet spectral information, and original-denominator Ward readouts.
They do not close B08, C14, C18, D, E, or F acceptance conjunctions and do
not change the Wilson--Majorana score 701/10.

Signed: OpenAI GPT-5.6 Luna, distinct internal GPT scope reviewer.
