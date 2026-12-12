# Review of physical quartet projections

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/currents, distinct
same-family internal AI reviewer of /root/charges. 12 December 2026 UTC.
Issue #305, adjoint overlap C14 and C18. Main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
I accept the finite-field estimates in the following version. I use
occupation (1) and the original positive terminal comparison as inputs.

| Source | Git blob |
|---|---|
| [Profile estimates](../profile.md) | `ea27c3329c692c8d017abd4c3f876cf64629e60c` |
| [Occupation](../occupation.md) | `c7957d7eae81afc5ebf70ddefc64981795e5e94d` |
| [Terminal](../terminal.md) | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |

1. The two antiunitaries have different roles. The original
   [spin reality](../../../overlap_adjoint_20261205/measure_and_chiral.md)
   alone commutes with $D$ and with $J$ and preserves chiral spaces.
   Inserting chirality makes the antiunitary preserve individual
   nonreal eigenspaces of $D$. The singular frames and pairwise
   projections in this argument correctly use the former. In
   particular $J U_i^+=-j_i U_i^-$ by $J^*=-J$ and the singular
   equation. Kernel detection consumes $d_\pm$ pairs on each side,
   so $m=r/4-\max(d_+,d_-)=r/4-z-|\operatorname{index}(D)|/4$.
   All these counts are valid when a whole chiral output disappears.
2. For (2) the inverse in the update is that of the positive matrix
   **with the selected weight set to zero**. Its compression to the
   two input columns is a nonnegative real scalar times the identity.
   Thus the determinant update has positive square root linear in the
   remaining weight. Taking the indicated highest coefficient gives
   the claimed square root of a complex Gram determinant, including
   zero for dependent columns. This also verifies the row-subset sum
   by transposition to the adjoint.
3. In (3) the quadratic coefficient in one weight is continuous even
   across singular matrices. For an invertible constant part the
   square root of the absolute determinant is a positive constant
   times the Euclidean length of $(1+ua,ub)$. Taking a triangle
   bound and passing to singular constant parts is legitimate.
   Successive limits preserve the other bounds because the allowed
   degree in each other variable stays at most two and the partial
   coefficient operations commute on the determinant. Total degree
   $2k$ leaves exactly $k$ selected pair columns. In diagonal paired
   frames the sum of absolute square-block determinants is precisely
   $e_k(x^2)$. Applying the Euclidean triangle bound across blocks
   gives the first inequality in (1). For the other bounds one may
   apply Cauchy–Schwarz inside each block first. The row sums are at
   most one and the column sums at most $w_I^\pm$ even after dropping
   unused rows. No independence of the two projected frames is used.
4. Restoring $p'(D)$ cancels every removed inverse in (4).
   Completing either contraction on the smaller output space gives a
   coisometry. Its maximal pair minors have weights $|\det B_I|$
   summing to one by (2). The added slots have $j_i=0$, so even if
   the input frame has fewer than $m$ pairs the largest summand in
   (5) uses at most $m$ genuine quartets. The kernel factor already
   costs $z$ of the $r/4$ slots in terminal (2). The factor
   $c^{r/2}$ is restored at full width.
5. For (6) cyclicity in the log determinant gives $t/2$ times the
   indicated trace. Each omitted off-diagonal block together with
   its adjoint has trace norm at most $4 j_i\rho_i$, giving a total
   derivative bound $t\sum_{i\in R}j_i\rho_i$. This holds through
   singularities of the compression since $1+t^2E^2$ stays positive.
   The kernel and vacuum factors are kept outside the logarithm.
   The [hierarchical paths](../../../overlap_adjoint_20261205/uv20_exact_blocking.md)
   supply one transport per site of weight $b^{-2}$, yielding the
   square bound $b^{-4}$ before the support estimate.

The conclusion is a sufficient integral bound and a conditional cost
of deleting weak projections. A uniform bound on the indicated gauge
averages remains open. This is internal review of the stated scope.

I ran `python3 -I -B check_profile.py` in the parent directory on
[the finite checks](../check_profile.py) at Git blob
`deaa58c2e5782a005302b25dd5f22d5460891509`.
All 1,182 checks passed, including 810 fourth roots in real
quaternionic coordinates, 40 mixtures and 80 deletions. Rational
lower bounds on the radicals and on the positive exponential
strengthen the tested inequalities on those fixtures.
