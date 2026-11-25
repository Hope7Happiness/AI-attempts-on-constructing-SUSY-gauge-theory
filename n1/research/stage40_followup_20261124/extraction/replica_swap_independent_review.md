# Independent AI review of the replica-swap covariance lemma

**24 November 2026. Human operator: Li Botao. Reviewer: ChatGPT,
GPT-6 Astra Pro, hierarchical-source/extraction agent.**
The response-pair agent authored the theorem. This is an independent
AI proof/scope review, not external human refereeing or formal verification.

Reviewed file:
[`replica_swap_percolation.md`](../quartic/replica_swap_percolation.md).

**Verdict: the abstract finite-volume theorem passes. Actual Wilson
application is not asserted by this review.** Its additional local-factor
oscillation hypotheses are essential; it does not infer mixing from an
unstructured marginal tail.

## Calculations checked

1. With the actual two-replica weight positive, `w_X=m_X+(w_X-m_X)`
   defines a positive joint law. Conditional labels are independent and
   have probability `1-m_X/w_X`. Each closed factor is invariant under
   every site swap; each open factor is invariant under swapping its
   full support. Thus component exchange acts on the actual extended
   probability law, including all retained hard factors.
2. If `|Phi_X|<=v_X` on all hybrids, the log of the doubled weight
   differs between two hybrids by at most `4v_X`. This proves the
   displayed `4v_X` bound without omitting a normalization. A hybrid
   violating a hard factor makes its support open with probability one.
3. The bilinear covariance identity contributes `1/2`. The difference
   under global exchange has twice the odd Walsh coefficients. For
   one component,
   `sum_(S containing C)|fhat(S)|^2 <= osc_C(f)^2/4`.
   Cauchy–Schwarz gives exactly the final factor `1/2` in equation (5),
   also for complex observables and a covariance without conjugation.
   The site oscillations must bound every hybrid; such a bound is
   invariant under reorienting the unordered site pairs.
4. For any specified bad-site set, summing its assignments to the two
   independent replicas gives `(2p)^|K|`. The independent uniforms for
   the edge labels are independent of those replicas. Hence the joint
   product bound for distinct bad balls and independent support labels
   is justified. No conditional exterior rarity is assumed.
5. A connection has a simple hyperedge path. Its endpoint choices cost
   `|X|-1`; its distance costs at most its diameter. The product bound
   is used only for distinct labels along that simple path. Enlarging
   the resulting numerical sum to all paths yields the geometric
   bound, without incorrectly asserting independence for repeated
   labels. Singleton factors add no connectivity.
6. In the linear-change lemma, the coefficients
   `lambda_j=A^(-1) sum_(i in K)||R_ij||` lie in `[0,1]` and sum to
   at most `|K|`. Layer-cake decomposes them into nested indicator
   sets. Generalized Hölder transfers the complete simultaneous
   exponential moment with the stated factor `A^2`.
7. The fourth moments are bounded by `2B/t^2`; the difference fourth
   moment is at most `32B/t^2`. Cauchy–Schwarz against the connection
   event then gives the covariance constant
   `g^2 sqrt(32B)/(2t sqrt(1-S_kappa))`, with decay exponent `kappa/2`.

## Application checks still required

The actual transformed compact density must have the exact positive
product-reference factorization, with its Haar and fine-Pfaffian scalar
factors and its full Jacobian retained. In particular:

- The hard compact domain after a full dense whitening is not a local
  factor. If approximate finite-range whitening is used, its invertibility,
  exact determinant and unaltered residual quadratic must be proved, and
  its hard factors must be included among the finite short supports.
- Short factors must be small on **all** hybrids of two locally good
  configurations. A small value only on one original GOOD event does
  not supply that hypothesis.
- Long factors require global compact oscillation bounds, with the
  support-length moments used in `S_kappa`; ordinary endpoint decay
  does not supply their complete background support.
- The simultaneous moments must concern the same actual scalar law,
  including the full fine Pfaffian and exact normalized averaged kernel.
- Complete response observables must have derivative/oscillation bounds
  on every hybrid, including those outside the hard integration domain.
  Their full matrix entries and source contacts cannot be replaced by
  one selected positive contraction.

The abstract lemma is a concrete route to C07 after these checks. It is
not itself C07 closure. It also does not automatically prove the
all-degree connected logarithm required by C13: a direct many-replica
version has support-opening and bad-site probabilities growing with
the replica count. An all-cumulant theorem needs its own uniform
argument.
