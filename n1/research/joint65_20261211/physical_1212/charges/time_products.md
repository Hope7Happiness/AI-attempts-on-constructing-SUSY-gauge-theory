# Strong ordered products at one growing spatial scale

Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
[Wilson #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and
[#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
[adjoint overlap #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
F01–F10 on each route separately. Input main
`e89007616a452dc27f41307805e909267389404a`.

Use [the compact time tests](time_tests.md) at
`1762643dc11f4397736af7666f29a9ab983d23ec`.
For slots assigned from left to right only the local current and
positive reconstruction assumptions are needed. For arbitrary
permutations of the **same** assigned slots we use the energy bound
for the limiting charges. Neither case needs a separate bound on
higher vacuum distributions at small energy.

## 1. Time parameters and spatial supports

For a fixed product length $d$ use radii $b_j=8^{j-1}b$,
$1\le j\le d$, $b\to\infty$. Use smooth spatial profiles equal to
one on the ball of radius two and supported inside radius three
before dilation. Each slot can use a different such profile.
In slot $j$ use the compact convolution in (1)–(2) there with
$b_j$ the dilation radius and with $b^2$ in the spherical exponent
replaced by the scalar $L_j$ determined by
$$
 L_1=b^2,\qquad L_{j+1}=\exp(12 L_j).
 \tag{1}
$$
All times and spatial radii remain bounded by constants depending
only on $d$ times $b$. The cost in derivatives is large. Only the
selected coefficient of the normalized time test changes.
Use $Q_{\xi,b_j}$ for this version of the integral.

For the temporal vacuum measure of each spin polarization the
estimate $\mu_\xi(E\le r)\le C_\xi r^3$ holds by (5) there.
With $q=b_j E/12$, $q(2L_j+q)\ge b_jL_j E/6$. On replacing
$b^3$ by $b_jL_j$ in the frequency bound, the shell calculation
of (6) gives
$$
 \begin{aligned}
 \|Q_{\xi,b_j}\Omega\|_s
   &\le C_{s,d,\xi} b_j^{3/2} L_j^{-3/2},\\
 \|Q_{\xi,b_j}\psi\|_s
   &\le C_{s,d,\xi} b_j^3 e^{6 L_j}\|\psi\|_{\ell_s}.
 \end{aligned}
 \tag{2}
$$
The first squared bound is $C b_j^6 (b_j L_j)^{-3}$ below energy
one by the geometric series and at most $C b_j^6 (b_j L_j)^{-6}$
above one. The second is the original partition into unit patches.
Here $s$ is any fixed nonnegative integer and $\ell_s$ a finite
energy index independent of $b$.

## 2. Products assigned from left to right

Apply the product to any fixed vector in $\mathcal D$, the span
of fixed compact local words on $\Omega$. Permit fixed local
factors anywhere and choose the polarizations in any order.
Number the charge positions from left to right. For every fixed
$s$ the difference from the product of the limiting actions has
norm bounded by
$$
 C_{s,d}\sum_{\substack{1\le j\le d\\\text{charge positions}}}
 b_j^{3/2} L_j^{-3/2}
        \prod_{\substack{i<j\\\text{earlier positions}}} b_i^3 e^{6 L_i}
 \le C'_{s,d} b^{-3/2}.
 \tag{3}
$$
Constants also depend on the fixed vector, words, polarizations
and profiles. Replace charge slots from right to left.
In slot $j$ all factors to its right have their limiting action.
They give a fixed vector of $\mathcal D$ by (8) of the compact
time tests. On that vector the error in each graph norm is at
most a constant times the first line of (2) by graded locality.
On its left use the second line of (2) for the remaining positions,
increasing the required graph index only finitely many times.
This proves the first bound. Position one costs $b^{-3/2}$.
For $j\ge2$, $L_{i+1}\ge2 L_i$ gives
$$
 6\sum_{\substack{i<j\\\text{earlier positions}}} L_i
                 -\tfrac32\log L_j\le -6 L_{j-1}.
$$
This absorbs all fixed powers of $b$, proving (3). This argument
does not put a limiting operator on the left of any uncontrolled
error vector.

## 3. Arbitrary permutations with the original slot assignments

Now assume all the $K_\xi$ vanish and that the local stress and
translation contacts in [§4 of the charge theorem](README.md#4-from-one-local-symmetric-contact-to-the-full-algebra-and-adjoints)
hold. We use only their consequence
$$
 \|Q_\xi\psi\|_s\le C_\xi\|\psi\|_{s+1},\qquad \psi\in\mathcal D .
 \tag{4}
$$
Indeed the core adjoint identity follows from the zero test as
in [the closability proof](time_tests.md#3-the-exact-obstruction-to-closability).
The contact calculation with one fixed real smear, applied to
each local word, gives (10) of the charge theorem by subtracting
the translation commutator and acting on the cyclic vacuum.
The forward cone then gives (11) there. Commutation with $H$ on
words proves (4). This use of the contact calculation precedes
any simultaneous cutoff limit. Alternatively (4) itself suffices.

Keep the positions assigned to the individual integrals, then
permute the factors arbitrarily. The same (3) holds with the
product over **smaller slot numbers**, independent of their order.
Replace in descending slot number. At the replacement of slot $j$,
some larger indices to its left are now limiting operators.
Keep them there and use (4) after taking the difference.
On its right move all limiting operators to the right by
$$
 Q_\eta A=\delta_\eta A+(-1)^{|A|}A Q_\eta
$$
for the homogeneous local factors $A$. The identity follows on
$\mathcal D$ by the product rule. A charge reaching the fixed
word gives another fixed local vector, possibly zero. Smaller
integrals to the right may acquire iterated variations.

For each such integral of slot $i$, including any fixed number
at most $d$ of variations, we need two bounds.

1. Its graph cost is still $C_{s,d} b_i^3 e^{6L_i}$ with a
   possible increase of the input graph index. Expand each
   variation as a graded commutator with its limiting operator
   on $\mathcal D$. Apply (4) and (2). Every resulting term
   contains the original integral exactly once.
2. Its support radius in $|t|+|\mathbf x|$ is at most
   $4b_i+C_d$. For this purpose partition the original integral
   into translated unit patches. On each patch the first variation
   is realized by a translated fixed-size real current smear
   with a plateau covering the patch's causal cone in its time
   slab. The next variation needs a new fixed-size real smear
   covering the union just obtained. Continue finitely often.
   All centers can be kept at the original patch center, so
   the support increase depends only on the number of variations.
   Linearity and the common local product rule restore the full
   integral. No patch count enters the first bound.

Thus each word on the right of the slot $j$ difference has support
radius at most $4b_{j-1}+C$ for $j>1$ and at most $C$ for $j=1$.
Since $4b_{j-1}=b_j/2$, for sufficiently large $b$ the difference
graded commutes through this whole word until it acts on $\Omega$.
Apply the first bound of (2) there. Every smaller charge on either
side costs the second bound exactly once, possibly with the
variation estimate. Only finitely many words appear, giving (3)
for the permutation. The calculation uses no energy cutoff.

For example both orders in the anticommutator can use the same
two assigned ket integrals, including at conjugate polarizations.
The test on the partner is the same complex prescription.
[The finite adjoint product](time_adjoint.md#1-both-original-weak-windows)
is excluded. On the stated domain the limiting adjoint relation
comes from the zero test. The literal overlap coefficient and
its free matching are unchanged. The interacting contact and
reconstruction inputs remain open.

[Exact checks](check_time_products.py) test the support margins,
products and signs, and a failure of exchanging the replacement
order without graph control.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
