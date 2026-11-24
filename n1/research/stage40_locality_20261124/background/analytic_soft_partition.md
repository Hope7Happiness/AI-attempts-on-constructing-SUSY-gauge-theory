# An analytic local good/bad partition with complete coefficient tails

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, background-locality agent.**
The soft-partition mechanism was proposed by the coordinating agent.
Task: Issue 27; Wilson–Majorana C12/C13 interface.
Input commit: `87d00813a98f6242ccf32d16198f39d3de8b7e2f`.

This note proves a local analytic replacement for hard good/bad labels.
Its complete marked bad-weight estimate has a positive, explicit coarse
radius. It does **not** prove a connected expansion with these weights.
Section 6 gives the exact algebraic reason the previous hard-label
expansion cannot simply be reused.

The original compact fine Haar variables, their complete Pfaffian and
normalized 81-path kernel remain unchanged. This is a partition of one
inside that same integral. The estimates concern the positive lifted
law, before the retained physical Majorana integral, as in the input
[compact marginal theorem](../../stage40_followup_20261124/integration/curved_compact_marginals.md).

## 1. A globally analytic local relative chord

Use the exact staircase `E(bar U)` of
[staircase_reconstruction.md](../../stage35_followup_20261124/compact/staircase_reconstruction.md).
For each complete side-three cell, use the sum of the squared fundamental
chords of its 244 nonforest links:

\[
 \sum_{e\in x}\|\mathbf1-E_e(\bar U)^{-1}U_e\|^2
 =\sum_{e\in x}\left[2-
                   \operatorname{Tr}(E_e(\bar U)^{-1}U_e)\right].
 \tag{1}
\]

The norm in (1) is the operator chord convention of the input coercivity
proof. For an SU(2) matrix with eigenvalues `exp(±it)`, both sides for one
link equal `2-2 cos(t)`. The trace expression supplies its holomorphic
continuation to the complexified coarse link variables; no conjugate
coarse variable or principal logarithm appears.

There are 136 internal nonforest links and 108 boundary-crossing
nonforest links in a cell. The former have `E_e=1`. The latter use its
four outgoing coarse links, each repeated at 27 transverse offsets.
Hence (1) is a function of exactly those local coarse arguments and the
declared fine links. It has no stationary-mean dependence.

For a positive integer `k` and a positive real radius `r`, define the
good weight and its bad complement by the **full** expressions

\[
 \begin{split}
 w_x^{\rm good}(U,\bar U)
 &=\exp\left[-\left(
   \frac{\sum_{e\in x}\|\mathbf1-E_e(\bar U)^{-1}U_e\|^2}
                       {g^2r^2}\right)^k\right],\\
 w_x^{\rm bad}(U,\bar U)&=1-w_x^{\rm good}(U,\bar U).
 \end{split}                                                   \tag{2}
\]

Both are entire functions of the local coarse Pauli increments. On real
compact fields,

\[
 0\le w_x^{\rm good}\le1,
 \qquad 0\le w_x^{\rm bad}\le1,
 \qquad w_x^{\rm good}+w_x^{\rm bad}=1.
 \tag{3}
\]

Thus (2) never deletes a rough or topological fine configuration. The
principal-coordinate hard domain and original Haar measure remain
where they were in the complete physical integral. All forest orbit
variables and source endpoints remain.

## 2. A uniform complex bad-weight inequality

For this elementary scalar calculation only, let `x >= 0` be real and
let `z=x+delta` with `|delta| <= epsilon <= 1/(2k+1)`. Then

\[
 \boxed{\quad |e^{-z^k}|\le e,
       \qquad |1-e^{-z^k}|\le e(x+\epsilon)^k.\quad}
 \tag{4}
\]

Here is the complete proof. If `x >= 2k epsilon`,

\[
 |\arg z|\le\arctan\frac1{2k-1}
      \le\frac1{2k-1},\qquad
 k|\arg z|\le\frac{k}{2k-1}\le1<\frac\pi2.
\]

Consequently `Re(z^k) >= 0`. The exponential in (4) has modulus at
most one, and the exact identity

\[
 1-e^{-z^k}=z^k\int_0^1e^{-t z^k}\,dt
\]

gives `|1-e^{-z^k}| <= |z|^k <= (x+epsilon)^k`.
If `x < 2k epsilon`, then

\[
 |z|\le(2k+1)\epsilon\le1.
\]

Now `|exp(-t z^k)| <= e` for `0 <= t <= 1`, which proves both
inequalities in (4). This estimate avoids an exponentially large
constant obtained by bounding the exponent on the entire compact
domain before using its sign.

## 3. The actual simultaneous moment input at the local center

Let `B >= 1` be enlarged to dominate both the constant `B` in the
published compact-marginal estimate and the constant `B` in the
published stationary-mean bound. This harmless enlargement preserves
both inequalities. Keep

\[
 t_0=\frac1{122688\pi^2}.
\]

The cited input proves, for every specified collection of nonforest
links and its original full positive lifted law,

\[
 \mathbb E\exp\left[t_0\sum_{e\in K}\left|\frac{u_e-v_e}{g}\right|^2\right]
                         \le B^{|K|}.
 \tag{5}
\]

The full stationary coordinate obeys the component supremum estimate

\[
 \|v\|_\infty\le2B(F\delta+124416g^2).
 \tag{6}
\]

For this local-center application impose the same coupled condition
`delta <= g^2` as in the companion
[zero-centered theorem](zero_centered_compact_support.md), and impose

\[
 12t_0 B^2(F+124416)^2g^2\le1.
 \tag{7}
\]

For every link, the elementary sine bound and `|a+b|^2 <= 2|a|^2+2|b|^2`
give

\[
 \frac{\|\mathbf1-e^{iu_e\cdot\sigma/2}\|^2}{g^2}
 \le\frac{|u_e|^2}{4g^2}
 \le\frac12\left|\frac{u_e-v_e}{g}\right|^2
          +\frac12\left|\frac{v_e}{g}\right|^2.
 \tag{8}
\]

There are three real gauge coordinates at a link. Equations (6)–(7)
therefore give

\[
 t_0\left|\frac{v_e}{g}\right|^2
 \le12t_0B^2(F+124416)^2g^2\le1.
\]

Every set of `|K|` whole cells has `244|K|` such links. Combining this
with (5) and (8) proves the actual simultaneous local-center moment
bound

\[
 \boxed{\quad
 \mathbb E\exp\left[
  \frac{2t_0}{g^2}\sum_{x\in K}\sum_{e\in x}
               \|\mathbf1-E_e^{-1}U_e\|^2\right]
                         \le(eB)^{244|K|}.
 \quad}                                                       \tag{9}
\]

This uses the full fine Pfaffian and the exact kernel normalization in
the law. It is not a source-free action estimate substituted for a
normalized compact probability bound.

## 4. Explicit coarse radius and every Taylor coefficient

Take

\[
 r^2\ge\frac2{t_0},\qquad
 k=\left\lfloor\frac{t_0r^2}{2}\right\rfloor\ge1.
 \tag{10}
\]

Perturb each of the four coarse links of a cell by its full three
Pauli-coordinate exponential. At coordinate radius `rho`, the complete
coefficient majorant of the change of one exponential is
`exp(3 rho/2)-1`. Normalized unitary factors do not change its operator
norm. The trace costs at most two. Hence the complete change of the
244-link sum (1) has the bound

\[
 108\cdot2\,(e^{3\rho/2}-1)
                     =216(e^{3\rho/2}-1).
 \tag{11}
\]

Choose the outer Cauchy radius and final coefficient radius by

\[
 \rho=\frac23\log\left(1+\frac{g^2}{432t_0}\right),
 \qquad
 \boxed{\quad\sigma=\frac\rho2
        =\frac13\log\left(1+\frac{g^2}{432t_0}\right)>0.\quad}
 \tag{12}
\]

At radius `rho`, the change of the argument of the `k`th power in (2)
is at most

\[
 \frac{216(e^{3\rho/2}-1)}{g^2r^2}
                         =\frac1{2t_0r^2}.
 \tag{13}
\]

Since `2k+1 <= t_0r^2+1 <= 2t_0r^2`, this meets the hypothesis of
(4). Denote the real argument of the `k`th power in (2) by `x` just
inside the following estimate. Cauchy's coefficient inequality, summed
at half its outer radius over the twelve coordinates of four complete
coarse links, gives the pointwise complete norm bound

\[
 \|w_x^{\rm bad}\|_{\sigma,\mathrm{all\ coarse\ coefficients}}
       \le2^{12}e\left(x+\frac1{2t_0r^2}\right)^k.
 \tag{14}
\]

The factor `2^12` is exactly the product of twelve geometric sums
`sum_(n>=0) 2^(-n)`. Every Taylor factorial is already included in its
coefficient. No selected coarse derivative is substituted for the full
coefficient series.

If another already specified radius is smaller than (12), use that
radius; the bound only improves. The holomorphic estimate for the weight
itself requires no complex Pfaffian probability law: it is integrated
against the real positive law at the fixed coarse center.

## 5. Simultaneous complete bad-weight estimate and source decorations

The simultaneous exponential moment (9) implies, for nonnegative
integers `j_x`,

\[
 \mathbb E\prod_{x\in K}x^{j_x}
 \le(eB)^{244|K|}
         \prod_{x\in K}\frac{j_x!}{(2t_0r^2)^{j_x}}.
 \tag{15}
\]

Indeed `y^j <= j! exp(y)` for `y >= 0`; applying it to each scaled
cell chord and then (9) proves (15).

Expand the complete polynomial in (14). At each cell, with
`epsilon=1/(2t_0r^2)`, its binomial-moment sum is bounded by

\[
 \begin{split}
 \sum_{j=0}^k\binom{k}{j}\epsilon^{k-j}
                 \frac{j!}{(2t_0r^2)^j}
 &=\frac{k!}{(2t_0r^2)^k}\sum_{l=0}^k\frac1{l!}\\
 &\le e\frac{k!}{(2t_0r^2)^k}
 \le e\left(\frac{k}{2t_0r^2}\right)^k
 \le e\,4^{-k}.
 \end{split}                                                    \tag{16}
\]

Combining (14)–(16) proves the full simultaneous coefficient estimate

\[
 \boxed{\quad
 \mathbb E\prod_{x\in K}
       \|w_x^{\rm bad}\|_{\sigma,\mathrm{all\ coarse\ coefficients}}
 \le\left[2^{12}e^2(eB)^{244}4^{-k}\right]^{|K|}.
 \quad}                                                       \tag{17}
\]

Every constant is independent of volume. Increasing `r` makes `k`
increase and yields an explicit exponentially small bound. In
particular, for a desired factor `exp(-tau)` per chosen cell it suffices
to require

\[
 k\log4\ge12\log2+2+244(1+\log B)+\tau.
 \tag{18}
\]

If a particular **complete** even source decoration on those cells and
their specified collars has pointwise canonical norm at most
`exp(K_N |K|)`, including its complete coarse coefficient norm whenever
the decoration itself has an additional coarse argument, multiply the
bracket in (17) by `exp(K_N)`. This step
uses the entire coefficient norm at retained radius two and every
positive original-source radius, with the source theorem's actual
collar constant. It does not bound an arbitrary volume-extensive source
polynomial by a local constant. It also does not divide by a physical
retained Pfaffian. Odd sources, contact coefficients and higher
generated degrees are retained through that complete norm.

Equation (17) is stronger than a finite set of coarse-response moment
estimates: it bounds every local coarse Taylor coefficient of every
selected bad-weight product. Nevertheless it is an integrated
bad-weight bound, not a connected-activity theorem.

## 6. The exact remaining algebraic step

The weights obey (3), but they are not hard indicators. For example, at
argument one their good value is `e^(-1)` and its square is `e^(-2)`.
Therefore the published hard-label Mayer identity cannot be used with
these functions merely substituted into its indicators.

For a single scalar interaction `Phi`, the discrepancy is already exact:

\[
 w^{\rm good}e^{-\Phi}
 -w^{\rm good}\big[1+w^{\rm good}(e^{-\Phi}-1)\big]
  =w^{\rm good}(1-w^{\rm good})(e^{-\Phi}-1).
 \tag{19}
\]

This is generally nonzero. An argument that inserts the soft factor
into the earlier `w_X^good` and then declares the old connected identity
unchanged would drop (19) and its many-factor analogues.

A valid next step must either use an exact weighted integration norm
for the unbounded Mayer factors under the soft good reference, or
construct a different exact factorization keeping every compensating
term. In original local coordinates the Gaussian Hessian is correlated;
its cross-cell quadratic terms remain strong and must also be retained.
The local positive Hessian and (17) alone do not give that factorization.

Thus this note proves the proposed analytic-weight mechanism and its
complete coefficient tail, while leaving the new connected contraction
explicitly open. It does not upgrade C12 or C13. The coupled coarse
condition `delta <= g^2` and first-block scope also remain in force.

No numerical check is offered in place of these analytic proofs.
A separately attributed AI review is required before using the result
as an accepted research input.
