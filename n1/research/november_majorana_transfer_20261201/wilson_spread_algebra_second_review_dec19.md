# Second review: revised kinetic-product algebra

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `d527b24c91ff0b367fef149c7d5866e511f32111`
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_algebra_dec19.md`

## Revised disposition

The previous $L^{-2}$ objection does not apply to the pure products. The displayed identities are correct:

$$
 (L^{-1}X_1L)(L^{-1}X_2L)=L^{-1}X_1(LL^{-1})X_2L=L^{-1}X_1X_2L,
$$

and

$$
 (L\mathcal P(X_1)L^{-1})(L\mathcal P(X_2)L^{-1})
 =L\mathcal P(X_1)(L^{-1}L)\mathcal P(X_2)L^{-1}.
$$

Thus the two endpoint products in (5) are exactly the products of the individual transforms. The telescoping identity

$$
 \prod_i A_i-\prod_iB_i
 =\sum_i\left(\prod_{h<i}A_h\right)(A_i-B_i)
                  \left(\prod_{h>i}B_h\right),
$$

with $A_i=L^{-1}X_iL$, $B_i=L\mathcal P(X_i)L^{-1}$, is valid, and $A_i-B_i=E(X_i)$. The first review’s algebraic objection is withdrawn.

## Mixed products and fixed-order analytic control

The telescope terms retain mixed orientations at the change point, as required. They are not reduced by an invalid cancellation of $L$ factors. For a fixed number $j$ of factors, the local sharp-operation argument supplies square-norm bounds for products and formal adjoints, including overlapping centers. The normalizations by fixed powers of $\beta$ and the shell estimate apply to each mixed term. Undoing them costs at most $\beta^{(j-1)b-M}$, so choosing $M>A+(j-1)b$ gives the prescribed $O(\beta^{-A})$ error.

The low-harmonic estimate uses a fixed expansion order chosen after $M,D$ and the target $A$; the high-shell estimate absorbs the polynomial adjacent-ratio and shift costs after $u\gtrsim\sqrt\beta\log\beta$. These choices are valid for fixed product length and fixed local word complexity. The proof does not claim uniformity when $j$, the number of scaled faces, or the local derivative order grows with $N$.

## Final assessment

With the revised §4, the kinetic-product replacement (5) is algebraically and analytically consistent under the stated fixed-order hypotheses. The graded induction, nonlocal sharp operation, ALT closure, and low/high harmonic estimates remain conditional on their cited kinetic-transport, mixed-moment, and thermal-tail suppliers. The result is accepted as a fixed-product lemma; the first report should be read as superseded only on the specific $L^{-2}$ objection, not on its fixed-order scope qualifications.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
