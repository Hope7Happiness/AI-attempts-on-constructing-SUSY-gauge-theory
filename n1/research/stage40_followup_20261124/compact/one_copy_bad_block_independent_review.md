# Independent AI review of complete one-copy bad-block measures

**24 November 2026. Reviewer: GPT-6 Astra Pro, compact agent
`/root/stage35_compact_covariance`, operated by Li Botao.**

Reviewed proof by the response-pair agent:
[`one_copy_bad_block_bound.md`](../quartic/one_copy_bad_block_bound.md).
This is a separately attributed AI review, not external human refereeing.

## Verdict

**Pass for the exact elementary-measure identity, its integrated scalar
bound, and its stated complete source decoration bound.** The theorem
uses the actual full compact lifted law. Its bound pays the full collar
volume, preserves retained radius two, and retains every nonroot Haar
variable. It does not yet prove the subsequent all-order connected
polymer theorem or a later-scale induction.

## Exact integration and normalization

The finite polynomial change is invertible and retains every coordinate.
Its least eigenvalue gives `alpha=c/32=1/(981504pi²)` for the actual
shifted energy in the complete 732-dimensional cell variables.

All non-Haar potentials vanish at the zero fluctuation because every
Pfaffian atom, including the long ones, has had its mean value placed in
the external scalar normalization. This step is necessary: otherwise
the omitted long potentials in the zero-extension comparison would
carry an exterior-volume constant. The exact linear Taylor term is
retained, with its complete cell bound charged in (10).

For a given bad set, connected components in the ball-overlap graph
have disjoint full collars. Every short factor touching a bad center
belongs wholly to exactly one collar. Conversely a compatible family
of connected bad-center sets determines exactly one bad set. There
is no combinatorial overcount in the measure identity (8).

The factors `p_r^(-|Gamma|)` in each block and the normalized good
Gaussians outside the collars multiply with `p_r^(V_c)` to restore
the original product Gaussian. The `80V_c` independent nonroot Haar
variables are part of the cell measures. They can remain arguments
of source decorations and have not been replaced by a scalar average.

The good Mayer factors are defined piecewise to be zero on supports
touching a bad cell. Their full original factors already belong to
the corresponding positive block measure. All other short factors
and all long factors have their exact `1+w` representation. Hard
principal-ball factors are retained with their actual zero sets.

## The global energy comparison on a single block

Extend a block configuration by zero fluctuations outside its full
collar. Every hard factor with a bad argument was kept in the block.
Any omitted hard factor has only good arguments, and its underlying
link increment is at most `gB_T r`; hence its compact indicator is
one. The extended configuration is therefore in the actual compact
domain. Applying global stability here is legitimate and does not
assume stability under arbitrary interaction deletions.

Every omitted short non-Haar factor is evaluated entirely on good
variables. Every omitted nonzero potential meets the collar, because
its value at zero is zero. The two rooted majorants in (9) thus bound
the omitted total by `(epsilon_s+epsilon_l)|Gamma|`. Each retained
Haar ratio costs less than `e`, and there are at most `H_N|B|` of
them.

The Gaussian normalization calculation is exact. In 732 dimensions,
using half the coercive exponent to pay each bad-center excursion
leaves

\[
 (2\pi)^{-366}\int_{\mathbb R^{732}}
                 e^{-\alpha|\phi|^2/2}\,d\phi
                         =\alpha^{-366}.
\]

The remaining half gives `exp[-alpha r²|B|/2]`. The good-collar
restrictions can be dropped for this upper bound. With `p_r^(-1)<=2`
the resulting expression is exactly (12). In particular the factor
exponential in `|Gamma|` is charged, rather than silently replaced
by a constant per bad center without its collar multiplier.

## Complete sources and radius two

The complete compact inverse/source theorem gives a finite rooted
quadratic coefficient bound at retained radius two. A source atom's
difference from its value at the mean costs at most twice its compact
norm. A transformed cell root has at most `81v_N` original fine-root
positions. Hence the sum of all short source differences touching
the bad centers is bounded by `162v_N J_2 |B|`.

The even exterior coefficient algebra is submultiplicative. Exponentiating
that full quadratic gives the displayed decoration bound, including every
higher degree and contact term. Original-source orbit endpoints belong
to the declared supports. Central original-source terms require their
separate small positive source radius; they are not removed along with
the orbit-independent retained quadratic.

## Rooted count and noncircular constants

An overlap-connected set of `k` bad centers has at most
`Delta^(2(k-1))` rooted choices. A fixed collar root has at most `n`
possible witnessing centers. The bound `|Gamma|<=n|B|` therefore
gives precisely the geometric series in (15). Condition (16) pays
the entire term
`n[log2+1+366 log(1/alpha)]`, the source cost, and the support weight.

This condition may require `r²` to grow polynomially with the fixed
whitening degree. That does not obstruct the construction: the
whitening tail decreases exponentially, and the final coupling is
chosen afterward. The subsequent assembly must still state one
compatible choice for its own source cutoff and support exponent.

## What the review does not award

The block measures have an exact positive product representation and
an integrated majorant. A full result still requires the connected
grouping of blocks and all weak Mayer factors, its absolute hard-core
cluster bound, and the actual post-gauge source/extraction norm. In
particular the support-cardinality exponent must be chosen after
finite-range enlargement so that it is paid by the original compact
atom weight. None of those statements is substituted by a marginal
bad-event estimate.

The law contains the full fine-lifted Pfaffian. The physical retained
Pfaffian and full source hierarchy remain polynomial coefficients of
the output; this theorem does not identify their physical normalization
with the positive scalar block measure. No milestone score is changed
by this elementary-measure review.
