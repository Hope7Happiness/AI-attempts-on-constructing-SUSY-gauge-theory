# Independent technical review: Wilson pairing-range estimate

Date: 2026-12-12. Human operator: Li Botao. Label: independent internal AI
review. Reviewer: `/root/scope`, GPT-5.6 Luna, a different model family from
the GPT-6 author. No repository files were changed and nothing was published.

## Inputs and immutable identifiers

- Input commit named by the author: `46e4833947d6dbacaab3a176084274671ddeb27a`.
- Proof file `wilson_pairing_range_dec12.md`: Git blob
  `0f9075a883fe9708c7e0e1def46393239f88e92e` (computed with
  `git hash-object`. The file is untracked.)
- Checker `check_wilson_pairing_range_dec12.py`: Git blob
  `d8ac1b5edc8dd88011996bb3158de57e9d4fdf4b` (computed with
  `git hash-object`. The file is untracked.)
- Imported signed source estimate: `n1/research/joint65_20261211/physical_1212/wilson_band.md`
  at the stated input tree, with its strict-subpole hypotheses.

## Verdict

The analytic pairing argument is sound at its stated finite-regulator,
strict-subpole scope. I found no sign, skewness, range, or pairing error that
would invalidate the displayed estimate. The checker passes 38,047 exact
checks. It verifies Chebyshev identities/bounds on tested rational points,
the finite pairing-distance monotonicity examples, and exact diagonal
mass-restoration Pfaffian identities, including zero and negative test
coefficients.

The checker does not prove the operator Sobolev bounds, the matrix-series
norm estimate, Gram/Pfaffian inequality, or the all-lattice range argument.
those remain analytic claims and must not be described as machine verified.

## Analytic checks

Let \(H=\gamma_5D_{\rm lift}\). Wilson \(\gamma_5\)-Hermiticity and the
real scalar lift make \(H\) Hermitian, while
\(\|D_{\rm lift}^{-1}\|\le A_0\beta\) gives
\(|x|\ge(A_0\beta)^{-1}\) on its spectrum. Since \(\|H\|\le16\), the odd
Chebyshev polynomial used in the proof satisfies

$$
R(0)=1,\qquad |R(x)|\le\frac12,\qquad |xR(x)|\le\frac{16}{n}
$$

for the chosen odd \(n\ge32\beta\max(1,A_0)\). The identity
\(H^{-1}(1-R(H))R(H)^j\) gives the displayed polynomial degree and local
range. The estimate in equation (2) is valid because

$$
H^{-1}R(H)^j=H^{-1}[HR(H)^j]H^{-1},
$$

with the commuting spectral functions on the right. No commutation with
\(B_1=W+\beta^{-1}1\) is used.

The series \(K(1)=D_{\rm lift}^{-1}C^{-1}\) follows from the geometric sum.
The relation
\(H^T(C\gamma_5)=(C\gamma_5)H\) implies that each polynomial term times
\(\gamma_5C^{-1}\) is skew. On \(|z|\le e^{\kappa/\beta}\), the series ratio is
at most \((4/3)(1/2)=2/3\). The constants in the displayed norm sum are
consistent:

$$
\frac43\left(C_3+\frac12C_2^2\right)
 +\frac43\frac32C_2^2\sum_{\substack{j\ge1\\\mathrm{geometric\ series}}}(2/3)^j
 =\frac43\left(C_3+\frac72C_2^2\right).
$$

For a fixed restoration subset, adding a zero-length edge between the two
rows created at each marked site makes every connected component a cycle or
a path with two original-row endpoints. A nonzero matrix element of a
degree-\(q\) local polynomial can connect sites only at graph distance at
most \(q\), while its series power is at least \(q\). Therefore every path
power is at least the ordinary graph distance between its endpoint supports.
The paths induce a perfect pairing of all original rows, so every Pfaffian
monomial has power at least the minimum pairing length \(L_*\). This remains
valid for disconnected support sets because the endpoint distance is the
minimum over their sites. Inserted pairs are at one site and cannot provide a
shortcut. Maximum modulus applied after division by \(z^{L_*}\) gives the
factor \(e^{-\kappa L_*/\beta}\).

The Gram/Hadamard step uses the full skew matrix and hence does not sum
absolute Wick matchings. Each inserted pair has row cost one, and the six
canonical pairs per marked site give
\(\prod_x(1+C_1h_x)^6\le e^{6C_1h_0M/\beta}\). The imported exponential
marked-volume moment is used once with the fixed parameter \(u=6C_1h_0\), so
the resulting constant is independent of source degree \(k\).

## Scope and grade decision

The result improves Wilson source decay and correctly retains the original
signed denominator, seam, singular Pfaffian strata, and all source degrees.
The first imported signed regime covers all periods with
\(b_0\log N\le\beta\le BN^2\) and \(-c/\beta\le m\le1/2592\), with its
fixed sufficiently small \(c\). The second imported regime is the wider
negative interval \(-b/\beta\le m\le1/2592\) at
\(\beta=4\log N/K\). Only this second regime requires
\(\sqrt\beta\le L\le2\sqrt\beta\), even \(N/L\), and fixed strict
\(b<b_{\rm pole}\). No estimate is uniform as \(b\) approaches the pole.
Neither regime establishes a physical Ward numerator sign, an admissible
critical zero or residual, or an interacting mass trajectory.

Therefore C14 remains `partial`, default grade `1/2`: the bound is a
strict-subpole/source-budget result, not physical-resolution integrability
on a domain containing the interacting critical trajectory. C18 remains
`partial`, default grade `1/2`: no accumulated vacuum normalization or
uniform normalized source-ratio theorem is supplied. No nondefault grade or
score change is justified.

**Signed:** `/root/scope`, GPT-5.6 Luna, independent internal AI technical
reviewer, 2026-12-12.
