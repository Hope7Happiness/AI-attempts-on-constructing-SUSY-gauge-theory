# Independent review of the Wilson adjacent-path proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `c606e19268d0746e68bb3ae5df936192134efa5d`.

Proof input main: `d3529c68751f59cd7086b320c8e428fb224bf428`.

Proof blob: `9aed8a9d258dc4423ebd78c1d5dc19e46114447f`.

Checker blob: `00c84e2aa4c62862c4c10c70739571ed1f0dccf3`.

The checker was extracted from the pinned commit into a scratch directory and
replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_adjacent_path_dec21.py
PASS 90587 exact assertions
```

The finite replay checks repeated angular Casimirs, skew signs, radial moments,
ordered path hits, reverse-path identities, frequency split arithmetic,
noncommuting split placement, logarithmic mixture conjugation, Neumann walk
truncation, adjoint truncation, and contraction bounds.

The growth and derivative estimates are internally consistent under their
stated inputs. The Casimir contraction gives the product of scaled angular
derivatives, the low-label moment is controlled by the all-period tail, and
the high-label trace is controlled by the coarse static-pressure bound. The
ordered path differentiation keeps repeated link hits in their original
order. The full Fock mixture is retained through the output trace and the
two-weight Holder estimate. The finite tests confirm these algebraic signs and
truncation identities.

There is one material analytic gap in the frequency-projection step. The proof
uses a one-parameter circle `exp(L t' X)` and states that averaging over this
circle recovers `H` because the selected segment lies in a nontrivial
irreducible representation. It then concludes that all frequencies shift by a
nonzero element of `L Z`, so `P_0 H_delta P_0=0`. This is not true for every
nontrivial irreducible representation. An integer-spin representation has a
zero weight for every Cartan generator. The adjoint representation is the
first relevant example. A matrix entry or contracted component can have a
zero-weight component, which survives the circle average and does not move
out of the low-frequency projector. Nontriviality alone therefore does not
justify the asserted annihilation.

The gap can be repaired by restricting the selected entry to a representation
and component with no zero weight for the chosen circle, by projecting out and
separately controlling the zero-weight component, or by replacing the circle
average with a full compact-group averaging argument together with the needed
high-frequency estimate. Until one of these repairs is supplied, the final
exponential estimate is not established for the stated class, which allows
fixed nontrivial representations and adjoint factors.

No additional finite defect was found in the charge growth, repeated
derivatives, high-label tail arithmetic, Neumann truncation, Fock-sector
mixture, or direct-sum Holder bookkeeping. Those parts remain conditional on
the cited one-step polynomial estimate, static-pressure bounds, and thermal
path law.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
