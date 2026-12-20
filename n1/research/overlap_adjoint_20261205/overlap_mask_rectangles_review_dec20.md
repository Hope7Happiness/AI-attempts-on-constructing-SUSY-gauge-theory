# Independent technical review: rectangular face costs

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
manuscript and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
the immutable science pin `f0325abf8d7c8371e63b739fcbf266bd2954d7b7`, with
input main `83483ea3ca07b499f83b1ec59b0d5e41b7857a74`. No repository file,
ledger entry, grade, or status was changed.

## Isolated checker

Command:

```text
python3 -I -B check_overlap_mask_rectangles_dec20.py
```

The checker passed `139391 exact checks`. The category totals were:
`cuts=12444`, `one interval=18088`, `reflected interval=18088`,
`face cover=36176`, `mean splits=1156`, `half offsets=68`,
`trace intersection=68`, `child charge=732`, `decrease=16590`,
`no reentry=8565`, `sum bound=8565`, `product=16590`, `scale=119`,
`terminal=119`, `last term=119`, and `stage budget=1904`.

## Verified finite structure

The interval checker confirms the cut count (u-1), seam handling, reversal,
reflected-image containment, and face coverage for both offset parities. The
weight checker confirms the no-reentry rule, geometric growth bound, and
product control through the (q=6) and (q=18) schedules. The stage checker
confirms the (L_0^2/N=32) or (32/3) branches, terminal threshold, last-term
sum, and the expanded stage budget. The active-weight factors

`product_j (1+r_j/d_j)`

and the costs in (4)--(5) are dimensionally consistent. Expanding the three
spatial factors and the time factor gives the stated (N^3T_N^3),
(r_4N^{5/2}T_N^2), and rectangle-volume terms. The finite tests support
these integer and geometric claims.

## Critical optional-offset issue

There is one genuine gap in the written proof. Section 2 requires choosing
offsets from a prescribed subset containing at least half of all offsets,
while Section 3 retains only at least half of the offsets after imposing the
interval-splitting condition. Two half-sized subsets can be disjoint. Thus
the assertion that the splitting-good set intersects the prescribed half is
not implied by the stated bounds.

The trace-cost set is described as having at least three quarters of offsets,
so the intersection with the splitting-good half is guaranteed to have at
least one quarter, but not the half required by the normalized descent lemma.
The checker tests `half offsets` and `trace intersection` separately; it does
not test their simultaneous intersection. A repair is needed, for example by
retaining at least three quarters of offsets for the splitting condition
(increase the Markov threshold from (2ka_j/l) to (4ka_j/l)), or by proving
that the prescribed subset is chosen compatibly with the split-cost set.

## Scope

Apart from this optional-offset intersection gap, the finite interval,
orientation, active-weight, length-sum, and deletion bookkeeping is coherent.
The note remains conditional on the normalized descent, trace, pressure, and
mass-comparison inputs. The optional-offset gap prevents unconditional
acceptance of the rectangle extension as written. No status, grade, or
completion change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
