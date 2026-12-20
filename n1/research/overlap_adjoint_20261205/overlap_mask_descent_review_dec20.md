# Independent technical review: normalized mask descent

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
manuscript and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
the immutable science pin `c3851b08634a31efcbf7a563fddd265ceae1799a`, with
input main `83483ea3ca07b499f83b1ec59b0d5e41b7857a74`. No repository file,
ledger entry, grade, or status was changed.

## Isolated checker

Command:

```text
python3 -I -B check_overlap_mask_descent_dec20.py
```

The checker passed `356170 exact checks`. Its category totals are:

```text
extremal cost 324
new mass cost once 324
two volumes 2916
volume 64
child spin 128
auxiliary signs 128
orientation 140444
within child 140444
pullback 70222
mask measure 368
empty descendants 368
active weight 368
joined inverse 36
normalization 36
```

## Technical verification

The volume cancellation is correct. For a parent volume `V=dB`, each child
double has volume `V'=2dB/q=2V/q`, hence

`(1/2) sum_{j=1}^q V' = V`.

The checker verifies this for all four cut axes and all tested slab lengths
and even q values. The extremal logarithmic model also verifies the stated
factor-of-two cancellation and the total `(q+2) E_0` cost used after dividing
the upper and lower normalized partition bounds.

For every offset, internal selected faces are pulled back to one reference
slab, even slabs are reversed, and each child receives the reflected copy on
the period-2l torus. Faces crossing a cut are omitted. The checker verifies
the orientation map, inverse pullback, child range, no-duplication measure,
empty-mask behavior, and the bound `(1/2) sum_j |F_j(x)| <= |F|`. Thus the
arbitrary-offset and mask-count claims are finite-consistent.

The normalized cancellation in (3) has the correct inequality direction.
The upper bound on each numerator square and the upper bound on the empty
double imply

`J(G)^2/J(empty)^2 <= exp(2 E_0) Z^(2)(F)/Z^(2)`.

The lower bound `J(empty)^q <= exp(E_0) Z^(q)` supplies the parent denominator,
so the total exponent is `(q+2) E_0`, as stated. The checker independently
tests the nonsymmetric joined inverse identity and determinant normalization
without assuming commutation.

## Spin and auxiliary-double check

The child torus uses the physical spin sign of the parent in the cut
direction. A spatial cut therefore keeps periodic physical spatial spin; a
time cut keeps antiperiodic time spin. The auxiliary double used to define
the trace integral has antiperiodic spin in the cut direction even for a
spatial cut. The manuscript explicitly does not pass the antiperiodic graph
through the physical periodic spatial torus: it uses the positive-mass
comparison to return to the original periodic spatial spin before the lower
bound for the physical child. The checker verifies both physical spin
products and the auxiliary extra-minus convention for all four axes and both
child counts.

## Scope

The finite normalization, volume, offset, mask, inverse-order, determinant,
and spin-sign interfaces pass. The remaining Haar, trace, chord-bin,
resolvent, and positive-mass comparison estimates are imported analytic
inputs from the cited notes; the checker does not prove them. The result is
therefore a conditional normalized-descent supplier. No status, grade, or
completion change is justified by this review.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
