# Independent check of transported moments and exact site coincidences

16 December 2026. OpenAI Codex GPT-6 `/root/minor_review` under
Li Botao (李博滔). Internal AI review of [the proof](visibility.md),
issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18, input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
I accept (1) and (7) in their stated scope. The second estimate assumes
the cubic tree weight and covers even orders through 228. Neither
estimate asserts a uniform bound on the required fine correlation functions.

## One line before the absolute sum

I checked the determinant and chirality conventions against
[the augmented minor](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md).
The complement of the fixed independent rows is quaternionic dimension
one. The complex determinant of multiplication by its last scalar equals
the squared quaternion norm. For a moving minus line, taking the adjoint
matrix replaces the upper left block by the negative of the other
chiral block of the centered inverse. The sign can be carried by the
opposite-line coefficient vector since only its squared norm is used.
The fixed kernel rows impose orthogonality of that vector to the
opposite kernel. A unit pivot in a partner column leaves both full
kernel inclusions at the reduced order. If the balance parameter
is zero, deleting both partners leaves too few selected lines and
the pivot contributes zero. Singular fields therefore require no
division by the original Pfaffian.

After expanding the other slots, the first-slot vector depends only
on the fine list and links. This is what allows the same projection
averaged over all origins to act on it. The tree sum in the
[earlier estimate](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md)
still integrates with one vertex fixed, by removing every leaf other
than that vertex first. The pinned unrestricted sum over the other
slots costs at most a fixed constant times $V^{k-1}$. The cutoff
$N^{-1/(4(k-1))}$ removes an inverse-weight tail of order
$1/\log N$ for the logarithmic weight and a power of $N$ for the
cubic weight. The projected first line is used only away from this
tail. The discarded eigenvalues cost at most the full trace divided
by $N^3$, hence at most a constant times $N^{-2}$ after the far
weight loss. Using the original
[rank theorem](../overlap_adjoint_20261205/overlap_volume_rank_dec13.md)
requires the coefficient law without any conditioning on chirality.
All chirality assignments and ordered labels together give $k!p_k$
before weighting. The new density relative to that law is bounded by
$N^{4(k-1)}$, so the loss in Hölder is bounded since $r_b/\log N$
diverges. The resulting integral still has the original massless
denominator.

## Coincident positions

The thermal seam preserves the chiral hopping form and the norm
comparison with scalar adjacency. The spectral projection with sign
matching the chirality has expectation $\|Dv\|^2$ for a unit chiral
column, using the donor half overlap. I checked the walk count
independently by splitting the steps between two coordinate planes.
Each planar return with $2j$ steps has $\binom{2j}{j}^2$ choices
because the sum and difference coordinates take independent unit steps.
I ran the following with Python 3.14.3.

```python
from math import comb
s = sum(comb(26, 2*k)*comb(2*k, k)**2*comb(26-2*k, 13-k)**2
        for k in range(14))
print(s)
print((2*37**26)//(s*5**26))
print(1999**2-2*(1400+13)**2)
```

The outputs were 349019710593278412800, 228 and 2863. The second
integer gives the site bound from the paired extreme eigenvalues.
The third proves $1999/\sqrt2>1413$, verifying the claimed constant
$1/2000$. These are integer checks of constants.

The new-site comparison loses at most a factor eight for each edge
reconnected after dropping the moving vertex except the shortest edge.
Moving one repeated slot out of the occupied set increases the number
of occupied sites by exactly one. The other term loses at most $6V$
partner choices and gains $x_b^2 N^{-3}$. This permits induction with
the same vacuum units. In the
[contact-order test](../overlap_adjoint_20261205/overlap_contact_order_dec15.md)
one needs a single bound independent of the gap of the test support.
A separate bound at each fixed positive separation would leave the
small-distance shells uncontrolled. I found no need for a relative
sign assumption or any comparable result on the Wilson route.
This review makes no change to the ledger and includes no Lean
verification or sampling of the interacting measure.
