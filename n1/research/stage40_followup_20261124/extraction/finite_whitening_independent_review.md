# Independent AI review of finite-range whitening for the actual compact law

**24 November 2026. Human operator: Li Botao. Reviewer: ChatGPT,
GPT-6 Astra Pro, hierarchical-source/extraction agent.**
The response-pair agent authored the proof. This is an independent AI
review, not external human refereeing or formal verification.

Reviewed file:
[`finite_range_whitening_and_actual_law.md`](../quartic/finite_range_whitening_and_actual_law.md).

**Verdict: the exact representation, support accounting and numerical
inequalities pass, conditional on the stated actual curved simultaneous
moment input.** Its separate review and the full response-observable
application are still required before making the full C07 claim.

## Quantitative checks

1. The relative energy bound at its interior stationary coordinate
   gives a lifted Hessian between `2c` and `2C`. Adding back the full
   fine-Pfaffian Hessian with norm at most `c` gives
   `c<=H<=2C+c<32`. This is the **gauge** Hessian; its finite range
   follows from the actual plaquette and 81-path supports even though
   its evaluation point also depends on the fine Pfaffian.
2. Every eigenvalue of `P=1-H/32` lies in `[0,q]`. All binomial
   coefficients in `T_N` are positive, so `T_N>=1/sqrt(32)` and is
   invertible on the whole space. The block endpoint count is a fourth
   power, and the weight converts `q^n` to `q^(n/2)`. The displayed
   sum and tail therefore prove `B_T` and `epsilon_N` as written.
3. The weighted block row/column norm is submultiplicative. The
   resolvent series for the inverse finite polynomial costs at most
   two when `B_R epsilon_N<=1/2`. The exact residual quadratic has
   norm at most `2B_H B_T epsilon_N`; it is retained rather than
   dropped from the action.
4. `L_N` grows at most linearly in `N` plus a logarithm. So do the
   displayed diameter and `r_N^2`; the factor `epsilon_N` decays
   exponentially against a polynomial. The least integer in (11)
   therefore exists using only the fixed input constants. None of
   these choices depends on volume or is made after inspecting the
   desired covariance conclusion.
5. With the displayed `r_N`,
   `p=e^(-t_0/A^2)e^(-2kappa D_N)/(32n_N^2)`.
   Hence `2p n_N(n_N-1)e^(2kappa D_N)<1/16` exactly. The moment
   transfer is through the full invertible matrix, not a truncation
   of the probability measure.

## Exact-factor and support checks

The principal coordinate domain becomes one hard factor for each
original link. Its dependence is a finite radius-`R_N` neighborhood
because the **change itself** is the finite polynomial `T_N`. The
inverse change may have infinite range; it is used for the moment
bound and does not enlarge the support of these hard factors.
The full determinant, the Haar constants and Jacobians, all scalar
classical terms, every fine-Pfaffian atom and the normalized gauge
kernel are retained.

The linear term `g^(-1)S'(v)T_N phi` is exactly a sum of singleton
functions of the new coordinates. Its coefficients may depend on the
fixed coarse background, but that does not connect distinct fluctuating
sites in the replica graph. Its omission would be wrong; retaining it
without a graph-connectivity cost is correct.

For a fine support `Y`, its transformed support has size at most
`4b_N|Y|`, and a fixed new root needs at most `b_N` possible old roots.
Together with the factor four in the opening probability, the long-tail
estimate has prefactor `16 b_N^2`. The additional inequality
`|Y|exp[-(a-kappa)|Y|]<=(4/a)exp[-a|Y|/2]` gives exactly `64/a`.
The chosen `L_N` reduces that complete globally bounded contribution
to `1/16`. This uses the compact **background-support** atoms, not
endpoint decay alone.

The short-support enlargement costs
`16 b_N^2 L_N^short exp(kappa D_N)`. The Wilson/kernel Taylor
majorants, Haar differences and complete short-Pfaffian coefficient
differences give the stated `G_N g`. Their estimates apply to every
hybrid with all its involved coordinates bounded by `r`. In particular
the hard factors are positive throughout those hybrids. Long factors
stay globally bounded because arbitrary real Pauli exponentials are
compact matrices even outside the principal coordinate domain.

For an off-diagonal residual quadratic block, symmetry combines the
two ordered terms into one pair function bounded by `r^2||E_ij||`.
Its opening bound is `4r^2||E_ij||`; diagonal terms are singletons.
This verifies the constant in (20). The four contributions of size
`1/16` give the actual bound `S_kappa<=1/4`.

## Remaining gates and scope

The first input is the same actual full compact lifted law, with the
fine Pfaffian included, in the curved Ruelle moment theorem. It must
have the uniform constants asserted in (2). The separately reviewed
abstract replica lemma can then be applied to this representation.

The final response application must retain the entire spinor/color
kernel and prove its hybrid derivative bounds; a selected contraction
would not establish C07. The present calculation does not prove a
physical retained-Pfaffian partition ratio, a later-scale reference
gap, the complete all-cumulant logarithm, or iteration through C15.

No numerical experiment was used or claimed for these analytic checks.
