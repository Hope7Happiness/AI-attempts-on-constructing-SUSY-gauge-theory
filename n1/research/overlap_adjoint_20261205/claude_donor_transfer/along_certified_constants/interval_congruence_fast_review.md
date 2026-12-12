# Independent inclusion proof for accelerated interval congruences

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`. Date: 12 December 2026, Asia/Shanghai.
This review concerns `interval_congruence_fast.py`, SHA-256
`4298965d9c91b985db0e82ad01ef826424ed3547437097bef88cf07a8b4e799b`.
The test and executed receipt are `check_interval_congruence_fast.py`
and `interval_congruence_fast_review_receipt.json` in this directory.

**Verdict: accept the accelerated products as outward enclosures under
the specified binary64 arithmetic assumptions.** This is an arithmetic
implementation review. It neither certifies a momentum cover nor
supplies an analytic all-level spectral theorem.

## 1. Arithmetic assumptions and exact target

The interval endpoints and the fixed real/imaginary matrix entries
are finite binary64 values, interpreted as their exact represented
real numbers. The contracted length is an integer between 1 and 4096.
The calculation uses binary64 standard matrix dot products and
correctly rounded basic arithmetic with gradual underflow; fused
multiply-add or a shorter summation tree does not worsen the bounds
below. It does not assume correctness of a transcendental library
evaluation or accuracy of a numerical eigenvector as an eigenvector.

The executed runtime was NumPy 2.3.5 with OpenBLAS 0.3.30. The fixed
congruence matrices supplied by `numpy.linalg.eigh` are simply treated
as fixed binary64 matrices. Their needed invertibility is checked
separately by the original interval bound on the full matrix
V adjoint times V minus the identity.

The implementation intentionally rejects unsupported contraction
lengths. Nonfinite arithmetic widens the affected output interval
to the whole real line. Consequently an overflow cannot produce a
false finite certificate. Such an interval can make a later test
inconclusive, which is the required behavior.

## 2. Real endpoint bounds

Split every fixed real coefficient into its nonnegative part and its
nonpositive part. This is exact on the represented values. For right
multiplication the exact lower endpoint is the dot product of the
lower input endpoints with the positive part, plus the dot product
of the upper endpoints with the negative part. Interchanging lower
and upper gives the exact upper endpoint. The left product has the
same statement with its factors reversed.

Write u=2 to power -53. For a positive integer r with r u less than
one, use the usual rounding quantity

\[
\gamma_r=\frac{ru}{1-ru}.
\]

Ignoring underflow temporarily, the error in either computed endpoint
is at most gamma with index 2n+1 times the exact absolute dot product
formed from the largest absolute input endpoint and the absolute
fixed coefficient. This index is conservative: each contribution
passes through its multiplication, no more than n accumulation
roundings, and the addition of the two endpoint products.

Let the computed absolute dot product be the nonnegative magnitude
used by the implementation. Its exact counterpart is bounded above
by that computed value divided by 1 minus gamma with index n.
Therefore the endpoint error is at most

\[
\frac{\gamma_{2n+1}}{1-\gamma_n}
\;\text{computed magnitude}.
\]

For every n between 1 and 4096, all denominators are positive,
gamma with index 2n+1 is less than twice (2n+1)u, and
1/(1-gamma with index n) is less than two. Hence

\[
\frac{\gamma_{2n+1}}{1-\gamma_n}
<4(2n+1)u\le12nu<16nu.
\]

The implementation's coefficient 16n times 2 to power -53 is itself
exactly representable in binary64 throughout this integer range.
The checker verifies the rational inequality and exact representation
separately for all 4096 allowed lengths.

## 3. Gradual underflow and final rounding

Use the full smallest positive binary64 number, 2 to power -1074,
as an upper bound on each absolute underflow rounding error. A
standard n-term dot product has at most 2n basic product/addition
roundings; an endpoint is the sum of two such products. Propagating
these errors through the remaining additions multiplies their
total by less than two, since (1+u) to power 2n+1 is at most
1/[1-(2n+1)u], which is less than two.

Thus an endpoint's extra absolute error is at most
2(4n+1) times 2 to power -1074. The absolute magnitude dot has extra
error at most 2(2n+1) times that number. Substitution into the previous
magnitude comparison produces a total underflow allowance less than
2 to power 20 times 2 to power -1074, uniformly in the allowed range.
This is deliberately larger than the direct operation count needs.

The stored binary64 value of `1e-300` is strictly larger than this
allowance. This comparison is checked as an exact Fraction inequality.
Its slight binary representation error cannot invalidate the bound.

The two `up` operations used to form the final error enclose both the
coefficient-magnitude multiplication and the addition of this stored
absolute allowance. Finally `dn(lo-error)` and `up(hi+error)` enclose
the subtraction and addition themselves. Overflow, NaN, or reversed
endpoints are detected and replaced by the whole real line.

## 4. Complex products and composition

The real part of a complex product is the real-real product minus
the imaginary-imaginary product. Its imaginary part is the sum of
the two mixed products. Each of the four real products is enclosed
by the preceding proof. The imported interval addition/subtraction
then rounds outward with `nextafter`. Therefore both rectangular
complex output intervals contain the exact product on all enclosed
input matrices.

Applying the left multiplication to the enclosed right product
contains the exact full congruence, even though intermediate entries
are correlated. Treating them independently can widen the enclosure;
it cannot remove an attainable matrix. This argument retains every
matrix entry. It does not infer a congruence from approximate
eigenvalues and does not replace a full matrix by selected entries.

## 5. Independent exact tests

Ran:

```sh
python3 -I -B check_interval_congruence_fast.py
```

Exit code zero; 21,512 assertions passed. The expected endpoints were
computed using `Fraction.from_float` for every input value and exact
rational operations for every real and imaginary contribution.
No floating-point reference product was used as the enclosure oracle.

The controls include:

- Every real and imaginary output entry in random left/right products
  at contraction lengths 1, 2, 3, 4, 7, 8, 12, 24, 25, 64 and 128,
  using both ordinary and widely separated binary exponents.
- Additional exact products at length 4096, the supported endpoint.
- Severe cancellation, one-ulp intervals, signed zero, subnormal
  inputs, underflowing products and overflowing products.
- Direct exact complex congruence endpoints for all sixteen entries
  at dimension four and six disclosed entries at dimension twenty-four.
- All 4096 rational rounding-constant inequalities, exact stored
  coefficients, the underflow allowance, whole-line failure behavior,
  and rejection of lengths zero and 4097.

These finite tests support the implementation. The inclusion proof
is the preceding operation-by-operation error argument, not the
number of passing cases.

One descriptive performance sample used sixteen full matrices of
dimension twenty-four. The accelerated congruence took
0.010219605000202137 seconds; the original interval-loop congruence
took 0.22989493400018546 seconds in that run. Timing is not an
accuracy certificate and is recorded separately from the assertions.

The accelerated arithmetic can now be used in a fresh complete
momentum-cover replay. Its output may differ in width from the old
interval loops, so no old coverage result is inherited merely from
this arithmetic review.

Signed: ChatGPT GPT-6 Astra Pro `/root/gate_audit`, distinct internal
AI arithmetic and implementation review.
