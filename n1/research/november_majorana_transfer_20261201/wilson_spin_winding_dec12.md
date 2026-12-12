# Spin boundary conditions in the unrestricted signed Wilson integral

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Signed reflection estimate (2)](wilson_random_reflections_dec12.md)
**ce08a3bb55da57838fadb77aa0df11cd6af9d122**.
[Auxiliary inverse (1)–(4)](wilson_polynomial_inverse_dec12.md)
**ac0672d2f5356ee35085e386657633d7a243f080**.

## 1. The thermal partition and the odd sector

Use $I^\eta$, $Z_4$, $V=N^4$ from the signed reflection
estimate. Keep the original gauge action, full adjoint
Wilson–Majorana action and charge orientation. Take any
integer side, $\beta=4/g^2$ with $\beta/\log N$ in a
fixed compact positive interval, and real
$0<b_0\le |m|\le1/2592$. Write $Z_\eta=I^\eta[1]$ for
each of the sixteen spin choices. For every
$0<\delta<\min_m|\log(1+m)|$ in this range, put
$a=|\log(1+m)|-\delta$. For all sufficiently large $N$,

$$
 \boxed{\displaystyle
     0\le 1-Z_\eta/Z_4\le C V e^{-aN}.}                             \tag{1}
$$

In fact for any two spin choices and any word
$P=\prod_{i=1}^k P_i$ of the normalized local scalar
polynomials from the reflection estimate, including
$l$ distinguished factors there, for every $\epsilon>0$

$$
 \boxed{\displaystyle
       |I^\eta[P]-I^{\eta'}[P]|
               \le C Z_4 e^{\epsilon k}\beta^{-l/4} V e^{-aN}.}      \tag{2}
$$

There is no cutoff on $k$ and no restriction on the
relative positions beyond the stated local supports
and bounded multiplicity for the distinguished list.
In particular the physical thermal partition $Z_1$
with periodic space is positive and $Z_4/Z_1\to1$.
If $\Pi$ is Fock parity and $T$ the original canonical
physical transfer in that space, then

$$
 0\le\frac{\operatorname{Tr}[(1-\Pi)T^N]}{2\operatorname{Tr}T^N}
                     \le C V e^{-aN}.                               \tag{3}
$$

This is a statement in the original normalization also
at $m=-1/2592$, $\beta=4\log N$. No sign hypothesis
on a gauge history is imposed.

## 2. Spin dependence of the auxiliary vacuum

Work first at fixed links. Write $A^\eta=CD_W(m)$,
$J=C\,\mathrm{chir}$ and
$B^\eta(t)=A^\eta+iJ(q+t)$ as in the auxiliary inverse.
Fix a unitary spin congruence at each site making $J$
the sum of canonical skew pairs with upper entry one.
Such a basis exists by unitary skew reduction, since
$J$ is unitary skew. Transform the denominator as well.
There are six pairs per site including color. Below a
pair $p$ labels its two ordered coordinates, and
$x(p)$ its site.

Write $F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)$
and $G_\eta=(B^\eta(0))^{-1}$. For a spin change from
$\eta'$ to $\eta$,

$$
 \frac{F_\eta(0)}{F_{\eta'}(0)}=e^L,\qquad
 L=-\frac12\int_0^\infty
   \operatorname{Tr}\left[
       \big((B^\eta(t))^{-1}-(B^{\eta'}(t))^{-1}\big)iJ
                     \right]dt .                                   \tag{4}
$$

Indeed both functions are nonzero along the entire
ray. The derivative of the Pfaffian logarithm is
half the determinant logarithmic derivative by squaring.
The ratio at infinity tends to one by the common
leading coefficient. Integrating the scalar first-order
equation proves (4) including its phase.

We specify the absolute bounds used **after** expanding
a gauge-dependent quantity as a sum or integral of
products of local polynomials. For a given product
charge each polynomial twice its supremum norm and
multiply these charges, using the absolute value of
the numerical coefficient. Add over all products,
using absolute integration. This convention only
counts terms for the estimate. By the reflection
theorem with parameter at most $\log 2$, such a sum
bounds the integrated expression in $Z_4$ units in
the original signed law. Additional external factors
in (2) can simultaneously be charged $e^{\epsilon}$
each by taking the reflection parameter at most
$\min(\epsilon,\log 2)$. We will use the extra
$\beta^{-1/4}$ for distinguished factors separately.

Expand the inverses by their local series. A trace
word in (4) has a lifted displacement in $N\mathbb Z^4$.
The two choices have identical coefficients except
for the seam signs, and the difference vanishes unless
a changed spin direction has odd winding. Use that
direction as the first axis of the inverse estimate.
The product of the exponential step weights is then
at least $e^{aN}$. Sum the four possible direction
bounds. There are $12V$ starting labels and the last
$J$ costs just a fixed onsite coefficient. On compact
$t$ intervals the series with the specified charges
converges uniformly. On the unbounded tail the term
with no residual step is onsite and cancels. The
remaining bound is $C/(1+t)^2$ per row before the
winding gain. Thus the sum of the charges in $L$
is at most

$$
                              C V e^{-aN}.                          \tag{5}
$$

The analogous bound for $e^L$ is $\exp(C V e^{-aN})$
by multiplying series and the one for $e^L-1$ is this
last quantity minus one.

## 3. Exact removal of the shift by marked cycles

Let $\mathcal P$ be the set of $6V$ pairs. For
$S\subset\mathcal P$ let $A^\eta_S$ be the matrix
$A^\eta$ with the imaginary shift $i q_{x(p)}J$
on just the pairs $p\in S$. Put
$P^\eta_S=\operatorname{Pf}(-A^\eta_S)/\operatorname{Pf}(C)$.
Thus $P^\eta_\varnothing$ is the actual oriented
vacuum at these links and $P^\eta_{\mathcal P}=F_\eta(0)$.
For the original negative exponent the exact identity is

$$
  P^\eta_S= F_\eta(0)
   \sum_{\substack{D\subset\mathcal P\setminus S\\\mathrm{restored\ pairs}}}
        \left(\prod_{p\in D} i q_{x(p)}\right)
               \operatorname{Pf} (G_\eta)_{D,D}.                    \tag{6}
$$

The last block uses both coordinates of each listed
pair. To see the signs, restoring one pair multiplies
the shifted exponential by
$1+i q_{x(p)}\lambda_{p1}\lambda_{p2}$.
The shifted Gaussian two-row covariance is $G_\eta$
by Berezin integration by parts. Wick contraction in
the indicated order gives (6). Whole pairs commute
as Grassmann words, so their listing order does not
affect this Pfaffian.

Expand a matching in (6) by the inverse series for
each edge, with the entry sign prescribed by the
Pfaffian. Use the traversal order specified in §4,
reversing an entry by skewness before expanding it. Join also the two slots inside each
restored pair. This gives disjoint alternating cycles,
including a one-pair cycle when the slots are matched
together. Each edge has a lift. When traversed backwards
its displacement is negated and its real seam sign
is unchanged. The ratio of seam factors for that
cycle is $s_\gamma\in\{1,-1\}$, the product of
the changed spin signs raised to its winding numbers.
Indeed seam signs on a concatenation multiply and
the internal pair steps have zero displacement.

For an individual cycle with specified inverse terms
let $w_{\eta'}(\gamma)$ be its signed Wick contribution
at spin $\eta'$, **including** its restored-pair
coefficients. The Wick sign factors over components:
permute whole pairs to put each component together,
an even permutation. The row ordering inside each
component may be kept in the original order. This
also proves factorization in the presence of
one-pair cycles. Expand each $s_\gamma$ as
$1+(s_\gamma-1)$. For a set $\Gamma$ of marked
cycles denote by $S(\Gamma)$ all their pairs.
Summing the unmarked remainder back by (6) gives

$$
 P^\eta_\varnothing=e^L
 \sum_{\substack{\Gamma\ \mathrm{pair-disjoint}\\\mathrm{marked\ cycles}}}
       P^{\eta'}_{S(\Gamma)}
           \prod_{\gamma\in\Gamma}
                        (s_\gamma-1) w_{\eta'}(\gamma).              \tag{7}
$$

The empty choice contributes $e^L P^{\eta'}_\varnothing$.
Unmarked cycles may wind. No inverse of $A^\eta$,
$A^{\eta'}$ or their partially shifted matrices
has entered (6)–(7). The complementary polynomial remains the full
oriented integral with just the indicated shifts.

## 4. Cost of the marked cycles in the original units

To apply the reflection estimate to a term in (7),
return the remaining Pfaffian to the **original**
exponent at spin $\eta'$:

$$
 P^{\eta'}_S=\frac1{\operatorname{Pf}(C)}
    \int d\lambda\,e^{-\lambda^T A^{\eta'}\lambda/2}
           \prod_{p\in S}
            (1-i q_{x(p)}\lambda_{p1}\lambda_{p2}).                  \tag{8}
$$

Take $0\le q_x\le T_0$ with $T_0>0$ fixed from the
auxiliary inverse. Each marked pair in (7) contributes
$q_x/T_0$ as a distinguished polynomial satisfying
(1) of that theorem. The multiplicity is at most six
per site across **all** marked cycles. The extra
$q_x$ inside (8) can be counted as an ordinary
polynomial. Expanding (8) therefore costs at most

$$
              [\,2T_0\beta^{-1/4}
                    (1+2 T_0 C_{b_0}^{\,2})\,]^{|S|}                \tag{9}
$$

for the two types of pair factors together, in addition
to the charges of the inverse words, the external
factor $e^{\epsilon k}\beta^{-l/4}$ and the common
$Z_4$. We use the maximum of the finitely many
radii and degrees and add six to the external
distinguished multiplicity. This estimate does not
insert $|P^{\eta'}_S|$ into the gauge integral.

Here are details of summing the inverse words in
(7). For each cycle of length $j$ in pairs, start
at a specified slot, follow a matching edge to its
other slot and pass to that slot's unique partner
in its pair. Repeat to close the cycle. For an edge
traversed in reverse Pfaffian order use its reversed
entry with a minus sign by skewness, then expand
that entry by its own row series. The traversal
is fixed by the matching alone, independently of
every inverse term or other cycle, for instance by
starting at its first slot and taking its matching
edge first. This rule commutes with deleting other
components, as required in (7).

With that row convention, there are at most $12V$
starting slots. The sum over the next slot and
all its weighted inverse terms costs at most $C_1$
at each step. The last step is restricted to close
the cycle and can be bounded by the unrestricted
sum. A nonzero $s_\gamma-1$ supplies a winding,
so at least one of the four estimates supplies
$e^{-aN}$ after removing the step weights.
Dropping simplicity restrictions only in the
nonnegative numerical sum gives the upper bound

$$
      8\cdot12 V e^{-aN}
          \sum_{\substack{j\ge1\\\mathrm{cycle\ lengths}}}
                              (C_2\beta^{-1/4})^j
                       \le C_3 V e^{-aN}                            \tag{10}
$$

for a single marked cycle, with (9) included.
There is no factorial in $j$: the traversal specifies
every matching edge and the next slot inside each
pair is determined. For a set of $r$ disjoint marked
cycles take the $r$th power of this numerical bound
divided by $r!$ by counting all orders. All uses
of the distinguished-factor bound precede dropping
the disjointness restriction.

Subtract $P^{\eta'}_\varnothing$ in (7), multiply by
the external word and integrate. The empty-set
difference costs the series of $e^L-1$ from §2.
The other terms cost the series of $e^L$ times
$\exp(C_3 V e^{-aN})-1$. At fixed cutoff (6)
has finitely many matching patterns, the inverse
series are absolutely convergent before gauge
integration and the integrable majorant in (4)
controls its series. Thus all rearrangements can
also be performed by first truncating and then
taking limits. By (5) and (10) the combined estimate
is (2), since $a$ is bounded below by a positive
constant.

Use (2) on the empty word with $\eta'$ all
antiperiodic and the exact empty bound of the
reflection theorem. Reality of the oriented
coefficient follows, for instance, by the charge
congruence and Hermitian inertia calculation in
[§3 of the sign proof](wilson_restricted_sign_dec12.md),
with zero allowed. This gives (1). Finally periodic
time at periodic space inserts $\Pi$ instead of the
identity in the original thermal trace by
[the coherent trace identity §5](signed_pressure_dec12_inputs/source_transfer_theorem.md).
Subtract those two spin integrals and divide by
$2 Z_1$ to obtain (3).

[Finite checks](check_wilson_spin_winding_dec12.py)
test the signed expansion, auxiliary phase, winding
and recovery of partially shifted Pfaffians on
singular as well as nonsingular inputs.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
