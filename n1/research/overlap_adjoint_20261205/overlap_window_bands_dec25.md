# The two charged orientations at fixed physical spectral height

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [endpoint (1)–(5)](overlap_window_endpoint_dec25.md)
through **59b5b26645edc98830c041fa817e58f9c8a98597**.
Keep the birth at $N$ in the centered scheme of
[family §1](overlap_mixed_family_dec25.md) and
the same physical trajectories. We prove the
iterated smooth spectral limit for these two
bilinears at fixed positive separation, with
every assignment of a low or complementary
filter to the two propagating matches.

## 1. A single commutator

On invertible draws use $R=\mathrm i q_N K$ of
[minors §1](overlap_charged_minors_dec25.md),
blob **fd0a24d26947f5480af426e3e9fdd890adcdca2d**,
in the original counting Hilbert space, and
$\mathbb E_0$ in the original vacuum. Write
$w(c/a)$ for a scalar multiplier on a height
$c>0$ of the half overlap. For $w$ continuously
differentiable on the positive axis let
$$
       M(w)=\sup_{v>0}\big(|w(v)|+|v w'(v)|\big).
$$
Allow a finite bound on this quantity. The
corresponding function on $R$ is exactly
$$
  f_{N,w}(t)=t\,w\!\left(
           \frac{q_N}{a\sqrt{t^2+q_N^2}}\right),\qquad a=a_N .      \tag{1}
$$
In fact the modulus on the height is
$q_N\sqrt{1-c^2}/c$, by
[filter §3](overlap_charged_filter_dec25.md),
blob **c1fffdd3ea5de8bdefdbe0e2eb94baa286c2025a**.
The derivative of (1) is $w(v)-
t^2 v w'(v)/(t^2+q_N^2)$ at the displayed
argument $v$, so its modulus is at most $M(w)$.

For any scalar site multiplication $\phi$,
diagonalizing $R$ on each draw gives
$$
         \|[\phi,f_{N,w}(R)]\|_2^2
                  \le M(w)^2\|[\phi,R]\|_2^2,                       \tag{2}
$$
where the norm is Hilbert–Schmidt. Indeed the
two entries in the spectral coordinates are
$\phi_{ij}$ times the differences of function
values and of eigenvalues. This also works with
repeated eigenvalues and covers an arbitrary
link-dependent $w$ subject to the same bound.
Use $\phi(x)=e^{2\pi\mathrm i x^\nu/d}$ on
each axis $\nu$ and sum (2). The resulting
position weight lies between $16r^2/d^2$ and
$16\pi^2 r^2/d^2$. Thus pointwise
$$
 \sum_{\substack{o,o'\\\mathrm{site\ pairs}}}
 r(ao,ao')^2\|f_{N,w}(R)(o,o')\|_2^2
 \le \pi^2 M(w)^2
 \sum_{\substack{o,o'\\\mathrm{site\ pairs}}}
                  r(ao,ao')^2\|R(o,o')\|_2^2 .                      \tag{3}
$$
By endpoint (5) the right side has expectation
at most $C_d M(w)^2$. On separated sets at
distance at least $\Delta$ this gives the
unweighted bound $C_d M(w)^2/\Delta^2$.
The inequality holds for the pointwise supremum
over profiles with $M(w)\le1$ on the left.
There is no inverse power of $q_N/a$ in (3).

## 2. Arbitrary bounded observations of the retained history

Keep any fixed levels $s$ through zero and
all their links and choices $A$ as in
[density §3](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.
The right side of (3), without its numerical
factor, integrated on any Borel set of $A$
is bounded by the positive measure on $A$
obtained from
$$
          2\sum_{\sigma\in\{+,-\}\ {\rm orientations}}
                    \int r^2\,d\mu_{N;\sigma,-\sigma}.             \tag{4}
$$
Use [measures (2)](overlap_charged_measures_dec25.md)
with the same positive restriction before projection
onto $A$. The singular terms of (4) only increase
it. In fact (4) converges in total variation on
$A$ on the common subsequence. To prove this,
first cut $r^2$ smoothly away from $r=0$,
using smooth approximation on the remaining
compact set. On a product of separated smooth
profiles the full positive measure agrees with
the renormalized physical coefficient including
the observations, since every contact vanishes
on the common diagonal in its arguments. Use
density §§1–3 at the empty final coordinate
and the convergent reference vectors of
measures §2. This gives variation convergence
for each such product. A continuous joint
weight away from the diagonal is uniformly
approximable by a finite sum of such products
on a separated product cover, using a partition
of unity. Endpoint (1) bounds the error of this
approximation in variation by its supremum
times a constant for that separation. Finally
(1) there removes the neighborhood of the
diagonal, uniformly in $N$. The identical
argument works for the full equal-sign measures
weighted by $r^2$.

Consequently after a common refinement the
following scalar products have limits. In the
Hilbert space at cutoff $N$ with expectation
of the squared entry norm, take
$$
           X_N(w)=\mathbf1_{B_1,+}\, f_{N,w}(R)
                                      \mathbf1_{B_2,-}.
$$
Here $B_1,B_2$ are separated physical boxes.
Include the reverse orientation, selections of
first spin rows, the prescribed $-\mathrm i$
and $C^{-1}$ on the indicated leg, continuous
position weights on both arguments and any
bounded Borel multiplier of $A$. Use one draw
for both vectors of a scalar product. Allow
$w=1$ and smooth profiles constant on each
of the two complementary ends of a compact
subinterval of $(0,\infty)$. Include also the
separate saturated coefficients on the same
tests.

For detail first take countable dense position
tests, separated boxes on a countable basis,
and a countable dense family for $M$ on each
compact transition range with the two end
constants. Use the diagonal for these lists,
all fixed levels and periods, all fixed
coordinate projections, and simple rational
weights from a countable algebra generating
the history on its standard Borel space.
All scalar products are bounded by (3) and
Cauchy–Schwarz. All saturated coefficients
are bounded on these tests by endpoint (1)
on their original positive measures. The
countable list of gauge tests extends to
all bounded Borel functions on the same
subsequence. Indeed for a change of a vector
multiplier by $Y$, (3)–(4) bound the squared
error by a fixed constant times the integral
of $|Y|^2$ against (4). The limiting measure
of (4) admits bounded simple approximations
in $L^2$ from that algebra. The limsup for
a fixed approximation is bounded by the
limiting error by variation convergence of
(4). The same argument in $L^1$ works for
saturated scalar coefficients by domination
by the corresponding full measures.
To extend the boxes beyond the countable
basis use translation invariance of the two
spatial marginals of the unrestricted positive
measure in the left side of (3) after gauge
expectation. Indeed for fixed $w$ a microscopic
translation conjugates the kernel by the signed
translation, and the spin signs drop out of
the norm. Integrating the unobserved auxiliary
laws costs one. Either marginal is therefore
uniform site probability times a bounded total
mass. The unrestricted saturated measures
weighted by $r^2$ obey the same assertion by
endpoint (1). Approximate each box by rational
boxes within boundary strips of arbitrarily
small limiting volume, preserving half the
separation. The marginal bounds control the
squared vector errors and the saturated scalar
errors there, also after bounded multipliers
by their supremum costs. This uses no translation
invariance at fixed observed history.
There is no claim of variation convergence
of every **filtered** coefficient here.
These are limits against every fixed bounded
Borel multiplier on the common selection.
## 3. Shrinking the physical height after removing the cutoff

Quotient and complete the limiting positive
Gram form as in [tails §1](overlap_charged_tails_dec25.md),
blob **5cb7a840c2536dbd6e95b0c3e2a541d264147750**.
Write $X(w)$ for the vectors at fixed selections.
Choose a smooth real function $\chi$ equal
to one for $0\le v\le1$ and zero for $v\ge2$.
For $\delta>0$ let $w_\delta(v)=\chi(v/\delta)$.
By (1) this is the actual low transition on
$c/a$, with the exact positive height rule
at every cutoff. Use the annuli
$w_{2^{-j}}-w_{2^{-j-1}}$ for $j\ge0$.
For any finite selection and arbitrary scalar
coefficients of modulus at most one, the
$M$ cost of their sum is bounded by a constant
depending only on $\chi$, by bounded overlap.
Thus every such sum of limiting vectors is
bounded in norm by (3). The series converges
unconditionally. Otherwise some successive
disjoint finite blocks with allowed coefficients
would each have norm at least $\epsilon>0$.
Assigning independent signs to $k$ blocks
would give a mean squared norm at least
$k\epsilon^2$, contradicting the uniform bound.

It follows that the low vectors converge
in this norm along the dyadic heights. To
pass to any $\delta\downarrow0$, subtract
the adjacent dyadic transition. Each such
difference is supported between fixed multiples
of that dyadic height, with a uniform $M$ bound.
If their norms failed to tend to zero, a
subsequence at geometrically separated heights
would again contradict the same signed-sum
argument. The same proof gives independence
of the transition shape with a common scaled
bound and a common compact transition range
inside $(0,\infty)$. Explicitly,
$$
 \boxed{\displaystyle
   \lim_{\delta\downarrow0}X(w_\delta)
      = X(w_1)-\sum_{\substack{j\ge0\\\mathrm{bands}}}
                       X(w_{2^{-j}}-w_{2^{-j-1}}).}                \tag{5}
$$
The complement converges to $X(1)$ minus (5).
In particular we keep any surviving vector
in (5). Exactly the same argument at the
large-height end treats $1-w_D$ for $D\to\infty$.
These are limits **after** the cutoff limit.

Take the two matching filters independently.
The ordered signed bilinear coefficient on
invertible draws is the inner product of the
first rows specified by filter §3. Indeed on
an ordered two-by-two quaternionic block the
entry is $u_f\bar u_g+v_f\bar v_g$ for the
two first rows $(u_f,v_f),(u_g,v_g)$ of the
real filtered kernels, before linear extension.
Thus all four low and complementary assignments
have the iterated limits, even with independent
transition widths tending to zero. Their sum
is the unfiltered coefficient on this stratum.
For equal signs the invertible coefficient is
zero. On singular draws opposite signs require
two kernel coordinates on each chirality, and
equal signs require four on the specified
chirality and zero on the other. Keep these
whole top coefficients on the low term with
the previously selected limits. No saturated
coefficient is divided by $p_0$. In the
positive-height term a quartet contributing
both matches was included at every stage
in the matrix product itself, with its
diagonal and mixed assignments.

Use the retained reference change of measures
§2 for fixed charged columns. The coefficients
are bounded with a convergent subsequence and
the limiting change is invertible, so the
same conclusions hold in both directions.
The unfiltered sum agrees with the original
joint tests by finite linearity and the limits
above. At a positive fixed separation no
coincident counterterm contributes. None has
been modified on the full distribution.

This establishes the physical smooth spectral
limit for the two charged bilinears at their
original birth, with $A$ as specified. A
separate estimate is needed for neutral and
odd insertions, for auxiliary rows at both
ends and for insertions made at another birth.
The assertion does not cover a jump function
of $c/a$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
