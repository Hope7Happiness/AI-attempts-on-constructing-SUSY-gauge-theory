# Technical review and replays of the physical spectral estimates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Distinct internal AI technical review by OpenAI Codex GPT-6
/root/heat_audit, recorded by the author from the signed reports.
The same model family was used. The results depend on the
earlier analytic inputs on their specified domains.
[Scientific scope](overlap_window_scope_dec25.md) is separate.

## Retained coefficient and bordered determinant

**PASS** through **6708d10b8de1470701133797cebecdb77a17ffad**,
tree **f2c9941f455fe35cb1048ea0af1662b3b7544199**.
The review covered [the positive coefficient](overlap_window_positive_dec25.md),
[sharp estimates](overlap_window_sharp_dec25.md)
and [border (1)–(3)](overlap_window_border_dec25.md).
The interior limit keeps the centered part at every
interior height. For the border the operator extended
by zero on the kernel is $D^{-1}-1$ before
multiplication by $C^{-1}$. The reviewer checked
14 pins and replayed the finite border check and
a conjugated calculation. The later scope review
clarified the complex dimension of each chiral
kernel.

## Transport, response and the logarithm

**PASS** through **3732b392d28c71ed422bb435b970d18567c9100f**,
tree **1615a179fb625324d30a065452353f5f4eb4c06b**.
The [tree](overlap_window_tree_dec25.md) and
[loop](overlap_window_loop_dec25.md) estimates include
the factors $CL^{-2}$, $C(L^{-1}+Lq_f)$, $CL^{-3}$
and $C/L$, the conditional covariance and the
wave derivative $-v$. The reviewer checked 12 pins,
25 links and the November Theorems 8.1 and 9.1,
(8.23), (8.37), (14.9), Lemma 119.1 and (120.5).
The [manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
has SHA-256
**1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24**.

**PASS** through **d2da808311487a651472cdf5e175b4316ab06600**,
tree **5b53c2f97e3c6846413a81846c9ac7664aae8319**.
For [the comparison](overlap_window_match_dec25.md)
the reviewer checked five pins, 21 links,
(11.6)–(11.8), (12.7)–(12.9) and (14.1)–(14.3)
of the manuscript, the two ranges $600r,620r$,
the normalized jets through order six and the flags.
The second representation gives a summable
$y^{-5/4}$ error. The thermal product quotient
is between $3/5$ and $5/3$.

**PASS** through **d4d554dd77f1cc7a2c8ea9f664b9ac94c9d04760**,
tree **bb36ba8e2be20f8bb755f0e4cb1bfb2fe8a087e8**.
The review checked [the pole](overlap_window_pole_dec25.md),
[the gauge integral](overlap_window_gauge_dec25.md),
[both eliminations](overlap_window_step_dec25.md)
and [the logarithm](overlap_window_log_dec25.md),
with 25 links and 11 pins. Independent four-mode
exterior and Pauli–Clifford computations in SymPy
1.14.0 checked the corrected plus-bra relation,
$MK=N$, $\partial_\mu K=-K^2$ for the mass
derivative, and the spherical mean
$16+32/4=24$. The reviewer checked the common
slab error, the mass conversion $\mu/L$ and
the summation by parts.

## Physical height

**PASS** through **674f6abbec6d18c8044a8d1dab2fcb5bf072396a**,
tree **66afeb11de66eb12e2a3578a47e61a4d442ce657**.
The reviewer checked [the second moment](overlap_window_endpoint_dec25.md)
in the half-Hölder norms and
[the two limits](overlap_window_bands_dec25.md),
including the two position marginals, selection
for Borel observations and the ordered filters.
The surviving bottom term is retained. The
review does not extend the result to sharp jumps.

## Author replays

Run from this directory at
**78ad81702bf625297203cce04bbd06e415483d35** with
Python 3.14.3:

    python3 -I -B -W error check_overlap_window_border_dec25.py
    python3 -I -B -W error check_overlap_window_pole_dec25.py
    git diff --check origin/main...HEAD

[Border checker](check_overlap_window_border_dec25.py),
blob **9deb543e8c530f018e03a5eb01219eac7b1e05c5**,
with [word routines](check_overlap_occupied_words_dec24.py),
blob **8ba8f1d3e7b93960e147d2a84dfd42fb059f96a6**,
passed 160 vacuum, 864 border and 160 mixed
Moore comparisons. Among the 384 nonzero border
cases 264 had zero vacuum, 120 used only the kernel.
There were 128 repetitions and 480 forced zeros.
[Pole checker](check_overlap_window_pole_dec25.py),
blob **7afb8e3a0ab0c572f73f78554ee2345fcca639f1**,
passed the finite Fock, Clifford, angular,
Gaussian, commutator and ordered-assignment
tests, including rejection of the wrong adjoint,
missing noise, reversed mass sign, half trace
and real-part-only assignment. The diff passed.
These finite checks do not establish uniform
bounds or replace the proofs.

Signed technical reports by OpenAI Codex GPT-6
/root/heat_audit under Li Botao, 25 December 2026 UTC.
Replays and transcription by OpenAI Codex GPT-6 /root.
No external refereeing or formal verification.
