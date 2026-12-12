# Real gauge responses of the actual second inherited overlap lift

Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
internal AI agent `/root/overlap_research`. Date: 11 December 2026,
Asia/Shanghai. Issue 305; route `adjoint_overlap`; C15 supplier.
Input main: `9190bc865d835b542d7673c72288c693a22b77cb`.
Additional input: PR 434 at `717cb1e86cf19a9c4639850132b36b4a25331d2b`,
whose separate analytic acceptance is required. No score is requested.

## 1. Result and unchanged physical scope

Use the complete first gauge-integrated logarithm and its literal
`D_1`, `M_1`, `H_1`, `Q_2`, `C_1`, `L_2=D_1+Q_2^dagger Q_2` from
[the second-lift note][lift]. On its reduced intrinsic coarse domain,
at the original overlap mass zero and the stated small coupling,

\[
 \operatorname{Re}L_2\ge\frac3{47029248}\,1,
 \qquad \|L_2^{-1}\|\le15676416.                         \tag{1}
\]

The new result is a volume-independent rooted, exponentially weighted
bound on every prescribed finite order of the **actual integrated**
`L_2^{-1}`, its lifted Pfaffian responses, and all three next Gaussian
source blocks. The proof uses real coarse-link derivatives of the
complete first output, including its first compact complement. It does
not differentiate a chosen fine history in place of that integral.

All fields, source coefficients, orbit integrals, charge forms and
thermal seams stay as in the inputs. The next nonquadratic Gaussian
integral, the next compact complement, original-vacuum-relative source
normalization, and arbitrary-depth admission remain open.

The distinction between the two kinds of support is explicit below.
The new inverse-response networks are summable majorants for actual
derivatives at each real background. This alone does not construct
globally guarded finite-dependency coefficient functions for a later
compact-gas theorem.

## 2. The required first-output derivatives are already quantitative inputs

The original coarse coordinates `z_e` are the right-exponential real
coordinates in [the real-jet supplier][jets], lines 11–38. Work at one
fixed finite jet order `k`, with the factorial-normalized Taylor
coefficients and the supplier's positive mark radius `rho`. Reduce the
coarse cap once more if necessary so the whole coordinate neighborhood
has strict margin to the domain in (1).

The full-output proof [extraction], lines 101–183, bounds its complete
scalar, retained and original-source logarithm in those same jets.
Read the retained degree-two coefficients for `C_1 D_1`, the mixed
degree-two coefficients for `M_1`, and the original-source degree-two
coefficients for `H_1`. This is differentiation of those coefficients
of the unchanged logarithm. Its scalar terms, including `g^(-2)` and
`log g`, have zero such coefficients and do not enter these matrix
bounds. The stationary matrix terms have the actual stationary-center
response trees of [jets], lines 15–21, and the finite-order compact-gas
correction has the complete marked estimates in lines 23–38.

For the quantum correction to `D_1`, the even-coupling theorem
[remainder], equations (R) and (5), gives in this same real-jet norm

\[
 \left\|D_1-D'(U(v^*,B))\right\|_{\le k,\rho}
 \le\frac{a_{\rm gas}g^2}{2r_g^2}.                         \tag{2}
\]

The conservative coefficient constant is the one used in [lift],
equation (12). It follows by the retained radius two, scalar-entry
row and column sums of the skew quadratic, and the unitary charge
matrix. The same extraction, with the original row radii, bounds
the mixed and contact corrections. Arbitrary orbit-dependent rows
keep their actual endpoint orbit integral. They need not give a
Gaussian endpoint at positive original-source degree.

Use the weighted row/column norm `|| ||_s` and the rooted majorant
`B_s` of [networks], lines 5–11. For real derivatives their connected
sets include the actual source endpoints and every stationary or
coarse-mark attachment of [jets]. Matrix products concatenate at the
shared endpoint. Their bounds are, literally,

\[
 \|AB\|_s\le\|A\|_s\|B\|_s,\qquad
 B_s(AB)\le B_s(A)\|B\|_s+\|A\|_sB_s(B).                  \tag{3}
\]

Here these norms are applied to response majorants at the fixed real
background. Their coefficients retain their exact signs. They bound
the sum over every location of every real mark, with any endpoint or
attachment-path site held fixed. No derivative of the physical collar
is divided by that collar.

The finite paths in `Q_2` and their reverse paths have the same bounds
as [C04], lines 52–88, in their actual coarse lattice units. Hence
`L_2`, `M_1`, `H_1`, `Q_2` have finite complete marked row/column and
rooted budgets at a common positive `s,rho`. For `M_1,H_1`, uniformity
in volume and the declared coupling interval applies to fixed raw row
families with the supplied uniform endpoint and derivative budgets.
Restoring physical factors such as `g^(-1)` or `g^(-2)` restores their
corresponding explicit prices in every bound below; such a family is
not assigned a coupling-uniform source radius by this statement.
These are input constants from the first-output proof, rather than an
assumption about an unknown second compact integral.

## 3. Exact spatial and path-rooted constants for the unmarked inverse

Keep `alpha`, `C_0`, `kappa`, and `t` as in [lift], Section 4, with
`alpha=3/47029248`. The entry bound for the actual lifted matrix is
`||(L_2)_{xy}|| <= C_0 exp(-kappa dist(x,y))`, where the block norm
retains the complete twelve spin/color coordinates. The number of
sites at distance `n` on any four-dimensional periodic lattice is
at most `(2n+1)^4`. Thus the sufficient choice is exactly

\[
 0<t\le\min\left\{\frac\kappa2,
 \frac{\alpha}{2C_0\sum_{n=0}^\infty
                  (2n+1)^4 n e^{-\kappa n/2}}\right\}.     \tag{4}
\]

The sum in (4), with argument `q=exp(-kappa/2)`, is

\[
 \frac{81q+764q^2+918q^3+156q^4+q^5}{(1-q)^6}.             \tag{5}
\]

For completeness, multiply at site `y` by `exp(t dist(x,y))`
and conjugate `L_2` by this full diagonal multiplication. The absolute
row and column sums of its difference from `L_2` are at most the
denominator-sum factor in (4) times `t`, hence at most `alpha/2`.
The resolvent identity gives inverse operator norm at most `2/alpha`.
Its entry from column `x` to row `y` is the original inverse entry
multiplied by `exp(t dist(x,y))`. Therefore

\[
 \|(L_2^{-1})_{yx}\|\le31352832 e^{-t\operatorname{dist}(x,y)}.
                                                               \tag{6}
\]

This orientation of the conjugation avoids imposing normality. The
same estimate applies to every pair by varying the fixed site `x`.

Attach one deterministic shortest torus path to each entry, preserving
its endpoints and seam signs. Choose `0<s<t`, below the first-output
response reserve. A path of length `n` has `n+1` sites. If it contains
a fixed root, both endpoints lie within distance `n` of that root;
there are at most `(2n+1)^8` possible endpoint pairs. Consequently

\[
 \|L_2^{-1}\|_s
 \le31352832 e^s\sum_{n=0}^\infty(2n+1)^4e^{-(t-s)n},
                                                               \tag{7}
\]
\[
 B_s(L_2^{-1})
 \le31352832 e^s\sum_{n=0}^\infty(2n+1)^8e^{-(t-s)n}.      \tag{8}
\]

At `q=exp(-(t-s))` these two sums are, in full,

\[
 \frac{1+76q+230q^2+76q^3+q^4}{(1-q)^5},                  \tag{9}
\]
\[
 \frac{1+6552q+331612q^2+2485288q^3+4675014q^4
             +2485288q^5+331612q^6+6552q^7+q^8}{(1-q)^9}.
                                                               \tag{10}
\]

The temporary series argument `q` is exactly the indicated exponential
in each display. Equations (7)–(10) are finite constants on the
infinite comparison lattice; no volume enters them. The assigned
paths are support majorants for inverse entries and responses, not
an assertion that an entry is a function of only those path links.

## 4. All finite real coarse jets of the inverse

Use the exact Taylor jet algebra through the chosen `k`, as in [jets].
Every formula below is an identity for derivatives of the original
matrix. Physical fields and interactions are not truncated.
At the fixed background let `L_2(B(z))-L_2(B)` mean its positive-mark
Taylor polynomial. Its constant coefficient is zero. The exact inverse
jet is the terminating identity

\[
 L_2(B(z))^{-1}
 =\sum_{j=0}^{k}(-1)^j
   [L_2(B)^{-1}(L_2(B(z))-L_2(B))]^jL_2(B)^{-1}.           \tag{11}
\]

In particular the first derivative is

\[
 \partial_1 L_2^{-1}
 =-L_2^{-1}(\partial_1L_2)L_2^{-1},                        \tag{12}
\]

and the complete mixed second derivative is

\[
\begin{aligned}
 \partial_1\partial_2L_2^{-1}={}&
 L_2^{-1}(\partial_1L_2)L_2^{-1}(\partial_2L_2)L_2^{-1}\\
 &+L_2^{-1}(\partial_2L_2)L_2^{-1}(\partial_1L_2)L_2^{-1}
 -L_2^{-1}(\partial_1\partial_2L_2)L_2^{-1}.                \tag{13}
\end{aligned}
\]

For one repeated directional derivative the complete order-`n` formula is

\[
 \partial^nL_2^{-1}
 =\sum_{j=1}^{n}(-1)^j
 \sum_{\substack{\ell_1+\cdots+\ell_j=n\\\ell_i\ge1}}
 \frac{n!}{\ell_1!\cdots\ell_j!}
 L_2^{-1}(\partial^{\ell_1}L_2)L_2^{-1}
 \cdots(\partial^{\ell_j}L_2)L_2^{-1}.                     \tag{14}
\]

All mixed derivatives are the corresponding labeled coefficients of
(11); its noncommutative matrix order is unchanged. Multiple marks on
one link are ordinary coordinate derivatives of the same fixed
right-exponential chart `z_e`. These coordinate derivatives do not
assert that the underlying Lie generators commute. An ordered product
of right-invariant derivatives instead requires the finite pullback
through separate ordered exponentials and its radius reduction, as
specified in [C04], lines 86–88; unchanged constants for that different
derivative convention are not claimed here.

Here is a quantitative common radius. Evaluate the next denominator
using the original supplier mark radius and the unmarked inverse
budgets (7)–(8), and choose the new mark radius to be

\[
 \frac{\text{original mark radius}}
 {2(1+\|L_2(B)^{-1}\|_s)
   [1+\|L_2(B(z))-L_2(B)\|_s
                +B_s(L_2(B(z))-L_2(B))]}.                \tag{15}
\]

Use the already proved uniform upper bounds in the denominator of
(15), or their supremum over the declared real backgrounds and coupling
interval. Thus the same strictly positive radius applies to every
background and volume in that domain. Every positive-mark term gains
at least the ratio of the new and
old radii. At the radius (15) it follows that both

\[
 \|L_2(B)^{-1}\|_s\|L_2(B(z))-L_2(B)\|_s\le\tfrac12,
\quad
 \|L_2(B)^{-1}\|_s B_s(L_2(B(z))-L_2(B))\le\tfrac12.       \tag{16}
\]

Apply (3) to each term of (11) and sum the finite geometric series
by the corresponding infinite positive majorant. The whole inverse
jet has row/column bound

\[
 \|L_2(B(z))^{-1}\|_s\le2\|L_2(B)^{-1}\|_s.              \tag{17}
\]

Its whole rooted bound is

\[
 B_s(L_2(B(z))^{-1})
 \le4B_s(L_2(B)^{-1})+2\|L_2(B)^{-1}\|_s.                 \tag{18}
\]

To verify the factors, the root may fall on the last inverse in (11),
or on any of its `j` repeated product factors. These sums are bounded
by `2 B_s(L_2(B)^(-1))` and
`4 ||L_2(B)^(-1)||_s B_s(L_2(B)^(-1)(L_2(B(z))-L_2(B)))`.
Use (3) and both inequalities (16). This gives (18) exactly.
With `rho` now the reduced radius (15), an `n`-mark coordinate
derivative is bounded by `n! rho^(-n)` times (17) or (18),
including the sums over all mark locations. The radius may depend
on `k`; there is no all-orders analyticity assertion for the
smooth physical collar.

## 5. The lifted Pfaffian and every next Gaussian source block

Accretivity, charge compatibility, and the original Majorana antiunitary
reality persist for the actual `L_2`: the positive real conditional
average preserves the latter two linear identities. The real
charge-compatible homotopy `(1-u)1+uL_2`, `0<=u<=1`, preserves this
same reality and is invertible throughout. Its real Pfaffian therefore
has the fixed sign relative to `Pf(C_1)`.
The following exact real jet uses that same branch:

\[
\begin{aligned}
 &\log\operatorname{Pf}(C_1L_2(B(z)))
                -\log\operatorname{Pf}(C_1L_2(B))\\
 &\quad=\frac12\sum_{j=1}^{k}\frac{(-1)^{j+1}}j
       \operatorname{Tr}
       [L_2(B)^{-1}(L_2(B(z))-L_2(B))]^j.                 \tag{19}
\end{aligned}
\]

In the original full twelve-coordinate trace, (3) and (16) bound
its rooted scalar jet by

\[
 12\left[
 B_s(L_2(B)^{-1})\|L_2(B(z))-L_2(B)\|_s
 +\|L_2(B)^{-1}\|_sB_s(L_2(B(z))-L_2(B))\right].          \tag{20}
\]

Indeed the trace costs twelve, the Majorana logarithm costs one half,
the `j` possible rooted factors cancel `1/j`, and the remaining
geometric sum is at most two. The first two actual derivatives are

\[
 \partial_1\log\operatorname{Pf}(C_1L_2)
 =\tfrac12\operatorname{Tr}[L_2^{-1}\partial_1L_2],       \tag{21}
\]
\[
 \partial_1\partial_2\log\operatorname{Pf}(C_1L_2)
 =\tfrac12\operatorname{Tr}
 [L_2^{-1}\partial_1\partial_2L_2
  -L_2^{-1}(\partial_1L_2)L_2^{-1}(\partial_2L_2)].        \tag{22}
\]

This controls scalar **responses**, with the actual full scalar
normalization still present. It does not replace that scalar by one.

Apply (3), (17) and (18) to the exact blocks of [lift], equation (14):

\[
 3(1-Q_2L_2^{-1}Q_2^\dagger),\qquad
 \sqrt3 M_1L_2^{-1}Q_2^\dagger,\qquad
 H_1+M_1L_2^{-1}C_1^{-1}M_1^T.                            \tag{23}
\]

Every factor in (23) is its complete real jet. Their row/column
bounds are respectively

\[
 3e^s+6\|L_2(B)^{-1}\|_s\|Q_2\|_s^2,
 \qquad 2\sqrt3\|M_1\|_s\|L_2(B)^{-1}\|_s\|Q_2\|_s,
                                                               \tag{24}
\]
\[
 \|H_1\|_s+2\|L_2(B)^{-1}\|_s\|M_1\|_s^2.              \tag{25}
\]

Their rooted bounds are, in the same order,

\[
\begin{aligned}
 3e^s+3\big[&4\|L_2(B)^{-1}\|_s\|Q_2\|_s B_s(Q_2)\\
 &+\|Q_2\|_s^2
       (4B_s(L_2(B)^{-1})+2\|L_2(B)^{-1}\|_s)\big],       \tag{26}
\end{aligned}
\]
\[
\begin{aligned}
 \sqrt3\big[&2 B_s(M_1)\|L_2(B)^{-1}\|_s\|Q_2\|_s\\
 &+\|M_1\|_s(4B_s(L_2(B)^{-1})
                    +2\|L_2(B)^{-1}\|_s)\|Q_2\|_s\\
 &+2\|M_1\|_s\|L_2(B)^{-1}\|_sB_s(Q_2)\big],             \tag{27}
\end{aligned}
\]
\[
\begin{aligned}
 B_s(H_1)&+4\|L_2(B)^{-1}\|_s\|M_1\|_sB_s(M_1)\\
 &+\|M_1\|_s^2(4B_s(L_2(B)^{-1})
                          +2\|L_2(B)^{-1}\|_s).           \tag{28}
\end{aligned}
\]

The fixed onsite unitary charge form changes neither the norm nor
the support. Both differentiated source rows and both differentiated
coisometries occur in these product bounds. The inherited contact
`H_1` and its new contraction are both retained. Physical spacing
and coupling factors of the raw source rows remain inside `M_1,H_1`.
For a fixed finite row family its own supplied endpoint/derivative
budgets multiply the same expressions, exactly as in [C04].

## 6. What this supplies and the next unresolved estimate

This closes the fixed-finite-order real gauge-response estimate for
the actual second Gaussian lift on the stated intrinsic overlap
domain, conditional on the analytic acceptance of PR 434. It also
controls its scalar logarithmic derivatives and all mixed/contact
Gaussian response terms. The original full compact first integration
is already included in `D_1,M_1,H_1`.

It does not bound the exact translated Gaussian integral of `exp(I)`
in [lift], Section 5. That integral changes the scalar and quadratic
coefficients again. The first gas permits any fixed finite retained
bookkeeping radius [extraction, lines 101–108]; therefore a large
inverse constant can be accommodated when formulating its input
radius. A connected bound after that next Gaussian integration must
still pay the actual contractions and source-dependent stationary
terms. The present derivative majorants do not by themselves give
the genuine finite functional-dependency atoms required for the next
compact-gas argument. Neither does (1) cover its next compact
complement.

All C14–C18 grades remain unchanged. This is a new supplier for C15,
not a completed C15 gate or a physical normalized hierarchy.

## 7. Exact checks and source pins

The adjacent `check_inherited_lift_real_responses.py` checks the
noncommuting finite real-jet inverse by an independent adjugate
calculation, the complete mixed second derivative including its
second matrix derivative, the Pfaffian logarithmic responses on a
complete charge-compatible Majorana fixture, and the exact
generating-function constants (5), (9), (10). The fixtures check
finite algebra, not a gauge integral or analytic uniformity.

All sources are in this repository:

| Input | Immutable revision and exact scope |
|---|---|
| `second_inherited_lift.md` | `717cb1e86cf19a9c4639850132b36b4a25331d2b`; lines 179–421; blob `cde935b80c4a3f406d45f17143532f1c40fe3999` |
| `REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` | `1d383577891aae0fb515c86c5817da9657528b94`; lines 11–38; blob `bc584e9c0b2b13110dc5350ff4b01bfa2c514103` |
| `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` | `1d383577891aae0fb515c86c5817da9657528b94`; lines 5–88; blob `8497573c13a93bec3cfa5aca769949ec03b0c01f` |
| `GUARDED_CHUNK_NETWORK_EXPANSION.md` | `1d383577891aae0fb515c86c5817da9657528b94`; lines 5–11; blob `076f60f1139c421823687f582f4d9afa046122e6` |
| `full_real_output_extraction.md` | `9190bc865d835b542d7673c72288c693a22b77cb`; lines 101–183; blob `bc72f6c2bee444a82cdc8f815768874120553b2f` |
| `uniform_even_coupling_remainder.md` | `9190bc865d835b542d7673c72288c693a22b77cb`; equations (R), (5); blob `53376ad07a14fd4da4136cc5ba07044273839811` |

[lift]: ../second_inherited_lift.md
[jets]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md
[C04]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md
[networks]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/GUARDED_CHUNK_NETWORK_EXPANSION.md
[extraction]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9190bc865d835b542d7673c72288c693a22b77cb/n1/research/overlap_adjoint_20261205/continuation40/uv/full_real_output_extraction.md
[remainder]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9190bc865d835b542d7673c72288c693a22b77cb/n1/research/overlap_even_remainder_20261210/uniform_even_coupling_remainder.md
