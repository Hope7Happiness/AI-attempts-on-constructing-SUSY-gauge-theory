# Technical decisions on the four-seam source estimates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9**.
The author records the signed read-only decisions
of OpenAI Codex GPT-6 /root/heat_audit under
Li Botao. The reviewer and the author are distinct
agents in the same family. The separate reading
of the Claude Opus 5.6 input in [Ward](overlap_ap_ward_dec25.md)
and [transfer](overlap_ap_transfer_dec25.md) is
by the author of this packet.

## 1. Read-only checks and decision

1. **PASS** through **76295de84c1627986ffdc1468a15d9fe7fd728c8**,
   tree **3f34996fb43229b3ff08d781b5b862523ab7216f**.
   The separate spin matrices, ordered minus
   sign and curl Hessians give the leading
   $(-72y_4,144,144y_4,-72y_4)$ in the common
   units of Ward §3 and zero for the first
   current divergence. The differentiated
   second traces use $-K^2$. The relative
   error bound uses $C((\rho/\ell)^2+a/\rho)$
   on the weighted product. The two integrated
   factors in the determinant are separate.
   The displacement derivative of the bare
   coupling is between $398/399$ and $400/399$.
   Both diagnostic weights therefore permit
   countable zero exclusion. The [target](overlap_ap_target_dec25.md)
   now distinguishes the scaled diagnostic
   support from a compact source test.
2. **PASS** through **bc55bb63ba6f08f5285d1966fa0795d2192a8239**,
   tree **2df3d50dbad909ee5ec112deecdef8d23f11e8cd**.
   The reviewer read the two tree laws in
   November §§7.1 and 118.3, checked the
   signed reversal and clipping, the shifted
   free grid, convexity, corner lower event
   and density comparison. The pure exceptional
   exponents give the two powers $-14/15$
   and $-29/15$ in the ratios. The single
   direction-one link derivative in E04 is
   $3(1-\mathrm i)\operatorname{Pf}(A_0)/(832\sqrt{13})$.
   For [radius](overlap_ap_radius_dec25.md)
   the finite positive form is that of the
   separately fitted heat comparison. The
   two scalar sums have exponents $-11/25$
   and $-46/25$. The lower row telescope costs
   at most a constant times $M 2^{-(N-t)}$.
   One delay handles the replicated observation
   before taking the root. The probability of
   full occupancy is $1/M$. Complex duality
   can be applied separately to each coefficient.
   The degree cost at $\eta\le r/(16e)$ is
   bounded by a fixed constant times $2^{-k}$.
   A further degree-independent delay gives
   the exponent $1/40$ in the microscopic return.
3. **PASS** through **05b5dac546a5b0cfb4fefe20bb9470eece362d1a**,
   tree **ef5d5450c53a31d4462970a8d706d84af45d1037**,
   with program and order rechecked at
   **571d330c155a74cbc6f081101aa2ecba14f93fab**,
   tree **d1d75c07290b51d5e6d4a8b5d2b225de128b5bfc**.
   The [measured](overlap_ap_measured_dec25.md)
   calculation retains the signed adjoints
   and shared birth coefficient. The first
   error keeps $a^{\varepsilon/2}$ before
   [raw restoration](overlap_ap_raw_dec25.md).
   One equation row acts on the whole output
   polynomial, and the $12V_t$ output variables
   bound the remaining powers. The logarithm
   of the cost divided by $\log(1/a)$ tends
   to zero at fixed period. The [graph](overlap_ap_graphs_dec25.md)
   embedding fixes the retained arguments and
   the ket under rotations off grid corners.
   The remaining multiplier is bounded by
   averaging on the invariant coefficient
   variation of the difference. The [continuation](overlap_ap_continuation_dec25.md)
   uses the signed pullback before projection,
   the positive $1/6$ noise exponent and the
   corrections on the whole extended list.
   The old remainder is restricted to the old
   tests. The enlarged comparison is paid once.

The reviewer requested precision on the observation
stop, connector class, simultaneous evaluation and
ordering. The proofs specify the extra step for
incoming predictor choices, the original descending
paths in the nested connector table, alternating
evaluation of simultaneous rows, and the
$(-1)^{pq}$ permutation with the output.

## 2. Finite programs

In this directory the author ran, with Python 3.14.3,

    python3 -I -B -W error check_overlap_ap_ward_dec25.py
    python3 -I -B -W error check_overlap_ap_sources_dec25.py

The [Ward program](check_overlap_ap_ward_dec25.py),
blob **1737bf2b58b15876bce72acdba0c0238a31e5e02**,
passed 16 Clifford checks, six bivectors, 96
current entries, 16 sink polynomials, 20 traces,
four slope identities, 12960 summations by parts,
384 signed permutations and 6912 lift signs.
The [source program](check_overlap_ap_sources_dec25.py),
blob **e2d90bdb5a17f4e8b1848d00e28b2c3038e9227b**,
passed 6561 digit paths, 385 width pairs,
28224 restored minors, 252 saturation inputs,
820 degree sums, 5448 nonconstant arrays and
3840 tile counts. Of the paths 3193 have negative
lift sign. The wrong order and straight replacement
differ in 5283 and 5316 cases. Redrawing noise
would change 240 cross entries. Omitting the
equation contact is detected in all 18 polynomial
experiments.

The author also ran the following on the input
files of main, using Python 3.13.2, NumPy 2.3.2
and SymPy 1.14.0. The last program is from
[PR 841](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/841)
at **dd197c5fe98773df8d5f995abbf06803627ce9b6**,
integrated at **7ffd2cae0e4e69f72057494728fb1972ea928b42**.

    python3 -I -B -W error check_overlap_antiperiodic_dec25.py
    python3 -I -B -W error check_overlap_antiperiodic_transfer_dec25.py
    python3 -I -B -W error check_overlap_antiperiodic_ward_dec25.py
    python3 -I -B -W error check_overlap_antiperiodic_tags_dec25.py

All passed. The [finite forms](check_overlap_antiperiodic_dec25.py)
included 128 positive antiperiodic axes and
112 indefinite periodic axes. The [transfer program](check_overlap_antiperiodic_transfer_dec25.py)
reported 109 checks. The [Ward program](check_overlap_antiperiodic_ward_dec25.py)
reported 294 spin identities and 1080 zero
readings on random links among its tests.
The [tags program](check_overlap_antiperiodic_tags_dec25.py)
reported 936 contact entries, 948 reflected
tags and entries, nine operator and spin
identities and 30 word identities.

The reviewer reported separate tests including
160 cubic entries, 24 jets, 16 momentum
blocks, 16641 order cases, 104976 lifted
endpoint signs, 10752 direct Berezin coefficient
comparisons, 540 finite majorants, 32 reentry
identities, 221184 conditioned chain cases and
32854 short-edge splits. Both changing the noise
sign and dropping the old mixed correction
failed all 32 reentry controls. The reviewer
also replayed the [joint](check_overlap_division_joint_dec24.py),
[retained](check_overlap_division_retained_dec25.py),
[equation](check_overlap_mixed_equation_dec25.py)
and [family](check_overlap_mixed_family_dec25.py)
checks on the unchanged programs.

## 3. Limits of the decisions

These finite calculations check identities. The
uniform estimates rest on the written arguments
and their cited occupied, heat and November
inputs. No physical finite-cutoff positivity,
uniform interacting slope, full open-ket estimate
on growing tori, unrestricted index projection
through all renormalized labels, or uniqueness
of the continuum functional is inferred. This
internal AI review is neither formal verification
nor external refereeing. It makes no grade decision.

Signed technical decisions by OpenAI Codex GPT-6
/root/heat_audit under Li Botao, 25 December 2026 UTC.
Recorded by OpenAI Codex GPT-6 /root.
