# Independent review of the Wilson root-breaking proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `64917a51f5b26d19bb1e499e35c89e2d8212cbaf`.

Base commit claimed by the proof: `035f63a16d01120ddf89b6474b41fbacd49fc285`.

Proof blob: `20e1e0bdd03c6a20815e3f1a9b5912800793bd62`.

Checker blob: `1f7fc91992d0e057fda35613a34c68c45119d044`.

Checker dependency blob:
`check_equation_surplus_defect_dec09.py` at
`dccfb2bc6596e4bdb57fd501543dac5eeab2b485`.

The checker was extracted from the pinned commit into a scratch directory and
replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_root_breaking_dec21.py
PASS 122919 exact assertions
```

The finite replay checks root partitions, ordinary grouping and parity,
power exponents, macroscopic-root loss, surplus cases, shell summability,
Cauchy group counts, cross-anticommutator counts, adjoint incoming-generator
signs, projected hop identities, thermal seams, skew charge, ordered contacts,
opposite ordering, and singular contact sensitivity.

The gauge-covariance argument is coherent under the stated restrictions. All
equation and ordinary rows at a site use the same adjoint transport to the
root, so a root gauge rotation acts on the complete external color tensor.
The Wilson force and differentiated hops are equivariant. A root with one
unpaired adjoint label has zero Haar average because the adjoint has no
invariant vector. This requires the stated gauge-invariant scalar factors and
the common-contact convention. It does not apply to arbitrary separately
transported rows or non-gauge-invariant multipliers outside that scope.

The equal-time compression is used in the correct order. Temporal signs remain
fixed by chronological ordering, while spatial Fourier expansion and zero
extension are performed after times are fixed. The CAR compression gives
`sum_z m_z^(d/2) <= C a^(-3) M^(d/2-1)`. For odd free groups the
anticommutator cancellation supplies the square-root gain
`C a^(-3/2) M^((d-1)/2)`. The checker covers the corresponding root-count and
cross-anticommutator arithmetic. The gain remains conditional on the cited
inverse spatial Gram estimate and the signed transfer bound.

The table in the proof follows from the displayed powers. For `q=0`, the odd
ordinary group gives `a^(p/2-1) M/g`. For `q=1`, parity forces the stated
bound and removes `p=0`. For `q=2`, the exceptional `p=1` case has the
separate `g a` estimate. For `q=3`, the bound is `g a^(p/2)`. Using
`M <= C_R a^(-3)` gives the claimed arbitrary-`M` decay for `k>l`.

The temporal equation step has the correct sign structure. The outgoing and
incoming marked link derivatives give the same quadratic form because
`C(XD_W)` is skew. The incoming inverse-link derivative contributes the extra
minus sign, which becomes the displayed plus sign for the negative orientation.
The temporal projector identity
`P_(0,-sigma) T_0^sigma lambda = P_(0,-sigma)(D_spatial lambda-D_W lambda)`
then produces the contact subtraction with the stated sign. The checker
verifies the projected-hop, derivative, swapped-coefficient, two-order, skew,
and singular-contact identities in a thermal finite model.

The physical powers are exact. The exceptional two-partner cost is
`g a^(-1/2+3+5/2-4)=g a`. All other table entries follow from the same
spacing factors and the remaining time and root sums. No critical Ward tuning
condition is used.

No finite covariance, equal-time, Fourier, anticommutator, temporal-EOM sign,
physical-power, or stated-scope defect was found. The proof remains conditional
on the cited signed product, static transfer, joint odd-block compression,
spatial Gram, and Wilson coefficient estimates. It does not claim arbitrary
independent transports, unrestricted gauge-dependent row maps, or a complete
continuum renormalization result. Large preimages are controlled only in the
stated `k>l` and fixed-order table, while the general `k<=l` case retains the
declared macroscopic-root loss.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
