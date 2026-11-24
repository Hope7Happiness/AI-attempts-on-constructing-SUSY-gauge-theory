# Exact all-degree compact cumulants and a retained-kernel contraction bound

**24 November 2026. Human operator: Li Botao. AI author: GPT-6 Astra Pro,
extraction agent. Wilson–Majorana first step on the complete common bare
mass interval, with a sharper bound at nonnegative mass.**

The law here is exactly the full averaged-kernel lifted probability law
in equation (2) of
[`actual_compact_quartic.md`](../quartic/actual_compact_quartic.md).
All compact fine fields, the complete fine Pfaffian and all normalized
kernel denominators remain. The retained field has not yet been integrated.
The original full-source polynomial is that note's equation (3).

## 1. A contraction bound on the full retained quadratic

The contraction estimate was already proved in equation (6) and the
following paragraph of
[`coarse_source_bound.md`](../../stage35_20261124/quartic/coarse_source_bound.md).
It is recalled here to derive the all-degree connected cumulant interface
for the actual full compact law.

Let `m>=0`. The complete Wilson matrix satisfies
`Re D_W(m)>=0`. For any complete retained vector `v`, put
`lambda=L^(-1)Q^dagger v` only as a vector in the following matrix estimate.
The defining equation gives

\[
 \operatorname{Re}\,v^\dagger QL^{-1}Q^\dagger v
 =\operatorname{Re}\,\lambda^\dagger L\lambda
 \ge\|Q\lambda\|^2.
                                                               \tag{1}
\]

Using this inequality in the complete square,

\[
\begin{aligned}
 \|(\mathbf1-QL^{-1}Q^\dagger)v\|^2
 &=\|v\|^2
   -2\operatorname{Re}v^\dagger QL^{-1}Q^\dagger v
   +\|QL^{-1}Q^\dagger v\|^2\\
 &\le\|v\|^2-\|QL^{-1}Q^\dagger v\|^2
 \le\|v\|^2.
\end{aligned}                                                    \tag{2}
\]

Consequently the actual full retained matrix obeys the uniform estimate

\[
 \boxed{\|D'(U)\|=
 3\|\mathbf1-QL^{-1}Q^\dagger\|\le3.}                        \tag{3}
\]

This does not invert the retained matrix. It holds on every complete
compact configuration, every compatible finite volume and every retained
coarse background, regardless of physical retained zero modes. The same
proof applies to the whole-cell cut matrices and their interpolation,
because their real Wilson quadratic remains nonnegative. It is a
nonnegative-bare-mass statement; no identification with the interacting
critical trajectory is made.

For arbitrary normalized complete retained rows, (3) bounds each of their
alternating pair coefficients by three. The complete source identity remains
unchanged; this is a norm bound on its full kernel, not a field truncation.

## 2. The exact coefficient at every even retained degree

Consider any `2n` complete retained rows. Introduce an ordered odd test
variable for each row only to extract the corresponding coefficient of
the full polynomial. For each pair `i<j`, let its bilinear coefficient be
`v_i^T C D'(U) v_j`, exactly as in the quartic formula. A pairing of the
`2n` ordered labels means a partition into `n` unordered pairs; orient each
pair increasingly and use its usual alternating exterior sign.

For any finite list of scalar random variables, their joint cumulant is
defined by the complete finite partition formula

\[
 \operatorname{cum}(X_1,\ldots,X_n)
 =\sum_{\pi}(-1)^{|\pi|-1}(|\pi|-1)!
      \prod_{B\in\pi}\mathbb E\!\left[\prod_{i\in B}X_i\right].
                                                               \tag{4}
\]

The sum is over all set partitions of `{1,...,n}`. Expectations in (4)
are under the actual lifted law, with no complex conjugation. Expanding
the finite exterior logarithm gives the exact complete coefficient

\[
\boxed{
 (-1)^{n+1}
 \sum_{\text{all pairings}}\operatorname{sign}(\text{pairing})
 \operatorname{cum}\!\left(
   v_{i_1}^TCD'v_{j_1},\ldots,
   v_{i_n}^TCD'v_{j_n}\right).}
                                                               \tag{5}
\]

This is the degree-`2n` coefficient of the **negative** logarithm of the
full retained density divided by its scalar coefficient. It retains all
pairings and all connected gauge cumulants. The factor `n!` from ordering
the even bilinears cancels the exponential cumulant factor `1/n!`.
At `n=2` it gives exactly the three signs `-,+,-` in the quartic packet.

The formula is finite at every finite cutoff and extends to every allowed
degree. Its higher terms are not determined by the conditional mean of
`D'`; their joint cumulants are actual additional data of the complete
gauge law.

## 3. A volume-independent bound for each complete coefficient

Suppose the rows in (5) have norm at most one. Equation (3) and (4) give

\[
 |\operatorname{cum}(X_1,\ldots,X_n)|
 \le3^n\sum_{k=1}^n
   \#\{\text{partitions into }k\text{ blocks}\}\,(k-1)!.
                                                               \tag{6}
\]

An explicit bound for this finite count follows by writing each ordered
block size as a positive integer. For each `k`, its contribution is

\[
 \frac1k
 \sum_{n_1+\cdots+n_k=n\atop n_i\ge1}
       \frac{n!}{n_1!\cdots n_k!}
 \le n!\binom{n-1}{k-1}.
                                                               \tag{7}
\]

Summing (7) gives `n! 2^(n-1)`. There are exactly
`(2n)!/(2^n n!)` pairings. Hence every complete coefficient in (5) satisfies

\[
 \boxed{\left|[\text{the specified }2n\text{ rows}]
          \left(-\log\frac{\rho(\bar U,\chi,0)}{\rho(\bar U,0,0)}\right)
          \right|
       \le\frac{(2n)!}{2}\,3^n.}                              \tag{8}
\]

The constants are independent of lattice volume and the retained coarse
background. For nonunit rows multiply the right side by the product of
all `2n` row norms. This is a complete multilinear coefficient bound,
without a color or spinor contraction replacing the original arguments.

## 4. All original source contacts

The same pairing/cumulant identity applies to the complete even quadratic
in `(chi,eta)` in the original source formula. Every mixed and contact
coefficient must be included in its pair matrix; it is not just `CD'`.

For example, let `||F||<=R` for the complete original source row map in
the convention of that formula. On the common mass interval
`0<=m<=1/2592`, equation (1) and `Re L>=1/2592` give

\[
 \|GQ^\dagger\|\le\sqrt{2592},\qquad
 \|FGQ^\dagger\|\le\sqrt{2592}\,R,
 \qquad\|FGC^{-1}F^T\|\le2592R^2.
                                                               \tag{9}
\]

Together with (3), the complete joint pair matrix has the sufficient norm
bound

\[
 3+72\sqrt6\,R+2592R^2.                                     \tag{10}
\]

For normalized joint test rows, replace `3^n` in (8) by the `n`th power
of (10). The factor `72 sqrt(6)` includes both off-diagonal mixed blocks
and the original `sqrt(3)` coefficient. All original odd sources and
their contact matrix remain. A larger or gauge-dependent original source
map uses its actual uniform operator norm; locality of that map is a
different hypothesis.

## 5. The complete positive and negative mass interval

Equations (8)–(10) of the same stage-35
[`coarse_source_bound.md`](../../stage35_20261124/quartic/coarse_source_bound.md)
give, throughout `|m|<=1/2592`,

\[
 \|D'(m)\|\le6,\qquad
 \|G(m)Q^\dagger\|\le72,\qquad
 \|G(m)\|\le2592.
                                                               \tag{11}
\]

These estimates use only the stabilized fine inverse. The full compact
lifted measure remains positive throughout this interval. Equations
(4)–(7) therefore apply without a change in their finite sums. For every
degree and every normalized complete set of retained rows,

\[
 \boxed{\left|[\text{the specified }2n\text{ rows}]
          \left(-\log\frac{\rho(\bar U,\chi,0)}{\rho(\bar U,0,0)}\right)
          \right|
       \le\frac{(2n)!}{2}\,6^n,
       \qquad |m|\le1/2592.}                                 \tag{12}
\]

For the joint retained and original sources with `||F||<=R`, the
corresponding sufficient pair-matrix bound is

\[
 6+144\sqrt3\,R+2592R^2.                                    \tag{13}
\]

Replacing `6^n` by the `n`th power of (13) in (12) bounds every normalized
joint coefficient. The mixed term uses both blocks of size at most
`72 sqrt(3) R`; the contact term uses the full last bound in (11).
Thus the complete all-degree interface covers the entire original mass
interval. Equations (8) and (10) retain their sharper nonnegative-mass
values. None of these estimates assumes a physical retained mass gap.

## 6. Why this does not close the local-interaction milestone

Equation (8) bounds one complete coefficient on arbitrary normalized rows.
It gives no decay when two response pairs move apart. Summing it over
spatial insertion positions can therefore grow with volume. Neither a
rooted exponential kernel norm nor a connected compact activity expansion
follows from (8) or (12).

The normalization is the positive scalar **retained-density** coefficient,
as required to compute its interaction. Integrating the retained fields
to obtain the source-free physical gauge functional introduces the
explicit retained Pfaffian discussed in the quartic packet; no estimate
on that later physical denominator is asserted by (8).

The theorem supplies exact all-degree full compact identities and uniform
individual-coefficient bounds. The connected boundary theorem supplies
deterministic background locality. The remaining joint requirement is their
spatially summable connected estimate after the complete gauge integration.
**C13 remains partial, with zero new points.**
