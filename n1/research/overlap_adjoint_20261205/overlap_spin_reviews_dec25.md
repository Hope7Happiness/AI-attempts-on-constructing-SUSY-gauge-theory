# Review record for the change of spin structure

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap A01–F10.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **bb3044668f073ab7a7d6a5c0dda5e36255bf351a**.

I record the signed read-only decisions of OpenAI Codex GPT-6
`/root/heat_audit` and `/root/folded_review`, both under Li Botao,
25 December 2026 UTC. These are distinct internal AI reviewers of
the same model family as the author. The [criterion reading](overlap_spin_criterion_dec25.md)
by the author is a cross-family AI review of the Claude Opus 5.6
proposal and common-trajectory argument. No decision here is
external human refereeing or formal verification.

## 1. Frozen inputs

The [inventory program](check_overlap_spin_evidence_dec25.py)
resolves every closure citation of the overlap route on
**ae488a8fc812ecec4a2e87af6e2953581db3f38d** at the historical commit and path
given in that ledger. The rows in each group include any
citation used by that group. Count the uses *within* the
group and the bytes once per citation row before deduplication.

| Group | Rows | Blobs | Bytes | Uses |
|---|---:|---:|---:|---:|
| A–C | 214 | 205 | 2309107 | 438 |
| D | 87 | 85 | 774037 | 185 |
| E–F | 153 | 150 | 1973227 | 561 |
| Union | 420 | 395 | 4694625 | 1184 |

These are the review lists. The program verifies their
SHA-256 digests, in particular the union
`8a2a1a73a2544dab7095667b564eaed2251b2121827372933e834c698d96ee79`.
Rows 000, 040, 041 and 071 differ from the file at the
same path at the aggregate input. Their historical versions
are used. Reading for a changed hypothesis and verifying
provenance do not independently derive every upstream result.

## 2. Technical decisions

* **PASS**, `/root/heat_audit`, [pressure](overlap_spin_pressure_dec25.md)
  at **0ef96b1610c3509faf7129222a2f3c358f69eac5**. The rank
  and trace bounds use 36 and 72 times the area. The lower
  event, thermal tilt, time cut and small-mass surface estimate
  keep the original real mass windows. The sharp moment is
  sufficient for the current residue. It requires a distinct
  argument for the extension, reviewed below.
* **PASS**, `/root/folded_review`, [axis](overlap_spin_axis_dec25.md)
  at **98be5750ad6b2e6bbcf5da535cd6bfb76c965bc9**.
  Independent gamma-matrix differentiation of the inverse
  agreed with all six integer enclosures. The exceptional
  $N=6,t=2$ sign does not invalidate nonidentity. The exact
  zero suffices. Use the fitted slope only after the onset.
  Clarifications to the pressure and axis arguments are in
  **afe088cf02536040d4ac19f51265ba2f45cce5ee**.
* **PASS on the stated inputs**, `/root/folded_review`,
  [Gaussian integration](overlap_spin_gaussian_dec25.md)
  at **581ff6779697d1bd0a622e1dbc81715d5a50be7d**.
  The modified November §§10–13 and Lemma 16.1 use the
  normalized complex marginal and the held set of all
  read hard variables, also on the zero branch. The startup
  decay and the curvature estimates for a single odd insertion
  use the stated real Wilson bounds. The fine projected band
  and mask clarification are in
  **3a1f61cc9e2883098b6cb7aab4c0a2bdbf84c60e**.
* **ACCEPT**, `/root/folded_review`, [repair](overlap_spin_repair_dec25.md)
  at **0d066eb712aa606483cdec138b00b0fc1c07c6b1** against
  November pp. 943–947. The single shared instruction field
  gives the required covariance and independence before
  weighting. Both readers accepted the finite coordinate
  multiplier in blocking §4. The filled reference obeys
  $X_i\Omega_+=0$, with adjoint annihilating the bra.
  The contraction at position $j$ has sign $(-1)^{k-j}$.

## 3. Scientific acceptance on the new prescription

1. **A–C, ACCEPT**, `/root/heat_audit`, [regulator](overlap_spin_regulator_dec25.md)
   and [blocking](overlap_spin_blocking_dec25.md) through
   **52ab4c6f7f674b3348d3f99836c6b2c61d34dbe1**,
   with the reference harmonics and factor two at
   **6bd084477ae55d1110e0824db0c7454d78715e59** and the
   supporting limits §§1–2. Retain the holonomy witnesses,
   angular and reflection domains, lifted ranks, coisometric
   contacts, positive-mass folded comparison and the separate
   fixed-resolution estimates of the physical induction.
   The prior B09 evidence stays partial by itself. C14.2
   and C18 have separate acceptance under four-direction
   antiperiodicity. The corrected B08.1 choice for the new
   prescription is in criterion §2.
2. **D, ACCEPT**, `/root/folded_review`, [limits](overlap_spin_limits_dec25.md)
   through **5ff567229d70e7b15797b370869868bc03058b4f**,
   blob **c6e4c1918bb588a343d9d1e9d32e0a35983d266a**.
   Retain 11 complete and 17 partial records including
   parents. The D02.1 alternative uses unmodified rows.
   D05 is the matched Wick test on a fixed unit torus.
   D10.1 has the specified positive window and local
   restriction only. No uniform massless spectral
   conclusion, bulk reconstruction or extremal vacuum.
3. **E–F, ACCEPT**, `/root/heat_audit`, [currents](overlap_spin_currents_dec25.md)
   through **006822dd63273732f5d081b283918881c331626e**,
   blob **ff99dc9d737bb2273a0f3797c23706b79753916d**.
   Independent signed character counts, two-position
   divergence matrices and spin derivatives reproduced
   the E01 quotients and E04 coefficient. The correction
   in §5 retains the derivative of the averaging operator.
   The corner in §6 survives in the chiral square. The two
   equation contact has scaled limit $3/2$. E01–E06,
   E07.1, E08.1, E10.1 and E12.1–E16.1 keep their full
   scope, including the two different positive windows
   for E13.1. The other twenty leaves stay partial.
   F08 still has magnitude four versus the required two.
4. **B09, ACCEPT**, `/root/folded_review`, on the corrected
   [common note](overlap_antiperiodic_common_dec25.md) at
   **bb3044668f073ab7a7d6a5c0dda5e36255bf351a** and the proposal and scope
   pins in [criterion](overlap_spin_criterion_dec25.md).
   One massless fitted trajectory, compact fixed-resolution
   source class, local scalar response, buffered Gram
   comparison and explicit order of limits. Only the time
   axis carries the enlarged measured tower. The finite
   Ward determinant need not remain nonzero in the limit.
   The microscopic index statement becomes a congruence
   after mixing. Ordinary trace specifies the boundary.
5. **Criterion, ACCEPT**, `/root/heat_audit`, at
   **2be9a7e269270d72c148feb5959c9e62896833b6**,
   blob **5f2d0c083f1fe7b37c6dfaa36431b5ef55a1def2**.
   All twelve corrections in the cited proposal, the
   charged and kinetic readings, absolute cubature and
   four replacement citations were checked. H10 retains
   the real Wilson and occupied inputs. H11 has the
   repair proof. B09 meets the three clauses after the
   change with the restrictions of criterion §5. No
   nondefault grade is proposed.

## 4. Checks run

From this directory in a full clone, with Python 3.13.2,
NumPy 2.3.2 for the earlier numerical programs, and
Python 3.14.3 for the standard-library inventory:

```sh
for file in check_overlap_antiperiodic*dec25.py check_overlap_ap*dec25.py check_overlap_spin*dec25.py
do
    python3 -I -B -W error "$file" || exit 1
done
```

The nine algebra and free-field programs passed at
**006822dd63273732f5d081b283918881c331626e**. The inventory
passed with the program at **814194ebd25dfaa3bd3deb9a4fe994a18e0aeb58**.
The [axis program](check_overlap_spin_axis_dec25.py) uses
1296 periodic gauge and 1296 four-sign spin momenta at
nine positions. The [current program](check_overlap_spin_currents_dec25.py)
gives quotient dimensions $16,8,4,2,0$ and sixteen equal
derivatives $3(1-\mathrm i)/(832\sqrt{13})$ on 192 columns.
The earlier programs include 128 positive antiperiodic
and 112 indefinite periodic free-axis tests, 936 contact
entries, 600 reflected-chain words, 109 transfer tests,
294 spin identities, 12960 summation-by-parts checks and
28224 restored minors. These are finite checks alone.

## 5. Accounting boundary

Map 1.11.0 remains at 77.9 for this route. The separate
versioned reassessment should first replay the old map
and transfer the prior grades. With all retained, the
three proposed new decisions give the arithmetic
$$
 77.9+\frac12\left(1+2\frac8{10}+1\right)=79.7 .
$$
The middle term is the child C14.2. Its parent earns no
additional award. Neither an assessment implementation nor
a score change is made here. The next open tests include
D01.2 on shrinking physical windows and D03.2.2 for the
complete composite family.

Recorded by OpenAI Codex GPT-6 /root under Li Botao.
