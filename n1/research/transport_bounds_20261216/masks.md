# A sparse positive insertion that tests every separated tree moment

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root. 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D02. Input
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/8f2aedb329ce6c829ef812f7db3e3de8fb8064ac)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.

Use the [ordered centered readings](visibility.md) on the full adjoint
half overlap, with smooth gauge collar, periodic links and spatial spin,
antiperiodic spin time, positive Majorana exponent, charge $C$ and the
untwisted quartet input. Use $N=32b$, $b=3^i\ge3$, $x_b=2/(b+1)$,
$\beta/\log N$ in a fixed compact positive interval, and the massless
vacuum denominator $Z_0$. The random choices below specify an auxiliary
test on that law. No new field enters the action.

Fix an even cutoff on the number of lines, $K\ge2$, independent of $N$.
It may be the whole fixed terminal degree in line units. Use either
$$
 a(t)=t^3,\qquad\text{or}\qquad a(t)=t^4(1+\log(1/t))^2.
$$
At $t=0$ set $a(0)=0$. Let $W(X)$ minimize the product of these
costs on a tree with vertices at the ordered positions $X$.
Use $t_{ij}=\min(1,\sqrt{q_{ij}})$ for the chord in
[the mixed derivative test](forest.md). With this zero convention,
$W$ kills every coincidence of two or more slots. It agrees with the
mesh weight on separated lists. Write $A_j^{\rm sep}$ for the
corresponding moment in [pairs (1)](pairs.md), summed over all
ordered chirality assignments. Set $W=1$ on zero or one position.

## 1. A random set of at most K independent line probes

Choose the number $k$ uniformly from $2,4,\ldots,K$.
Choose uniformly a rooted binary tree with labeled leaves $1,\ldots,k$
and ordered children, every internal vertex having two children.
This is a random grouping of the sources, distinct from the minimizing
tree of positions. At every internal vertex $v$, independently choose
$r_v=2^{-l}$ for $l=0,1,\ldots$ with probabilities
$$
                     a(2^{-l})-a(2^{-l-1}).
$$
If any internal child has larger scale than its parent, make every
leaf empty. Otherwise do the following independently at every split.

* Partition the physical torus into cubes of side $r_v/32$ with a
  common shift uniform in one cube. Remove a strip of width
  $r_v/(32\cdot32 k)$ next to each face inside each cube.
* Give each remaining cube interior an independent fair color 0 or 1.
  Its points are assigned to the corresponding child. A removed point
  goes to neither child. Intersect the choices down each root path.

The sets $S_i$ of fine sites surviving to the leaves are disjoint.
For each nonempty $S_i$ select one of its $n_i=6|S_i|$ coordinate
lines $L_i$ uniformly, independently given the sets. There are three
colors in each of two chiralities. Put $P_{L_i}$ for its projection
and omit empty leaves. At nonnegative strength $u$ form
$$
 M(u)=u x_b\sum_i n_i P_{L_i},\qquad
 H_K(u)=\frac1{Z_0}\int {\mathbb E}_{\rm choices}p(M(u))\,d\mu_\beta .
$$
Here $p$ is the original doubled insertion from
[centered minors §§1–2](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md).
In particular its integrand before the gauge integral equals the
undivided Berezin reading of
$$
 \prod_i\left[1+u x_b n_i(\lambda^T C P_{L_i}\lambda/2-1)\right].
$$
Use the polynomial continuation at all real strengths. This identity
for unequal strengths follows by the same line completion as for a
common strength, or by expanding in independent strengths.
Every coefficient is nonnegative by the augmented minor identity,
also on the full massless kernel. The large multiplier $n_i$ pays for
sampling one line. It cancels exactly against its selection probability.
A single sampled source can depend on the color coordinates, but
averaging sums the color frame and restores the original gauge-invariant
site reading. The empty coefficient after integration is one.

For positive constants depending only on $K$ and the choice of weight,
simultaneously at all $u\ge0$,
$$
 \boxed{\displaystyle
 c_K\sum_{2\le j\le K,\ j\ {\rm even}} u^j A_j^{\rm sep}
 \le H_K(u)-1\le
 C_K\sum_{2\le j\le K,\ j\ {\rm even}} u^j A_j^{\rm sep}.}            \tag{1}
$$
The comparison is coefficientwise, even before integrating the
nonnegative undivided sums over the links. In particular the pressure
test needs no complex weights, inverse on a singular field, subtraction
between large partition functions, or derivative of the measure.

## 2. Probability of hitting a specified tuple

For a fixed selection of $j$ leaves and a tuple of $j$ prescribed sites
in that order, the probability they survive to those leaves is at
most $C_K W(X)$. If $k=j$ the probability is at least $c_K W(X)$.
Coincident sites cannot survive to separate leaves, so assume they
are distinct.

For the upper bound fix the binary tree. Prune it to the chosen leaves,
suppressing vertices with just one surviving child. This leaves $j-1$
branching vertices. At any one of them, sites in opposite children
are in different retained cubes. At least one periodic coordinate
distance is at least twice the removed strip width, so their clipped
chord is at least $r_v/(128k)$ by $2\sin(\pi t)\ge4t$ for
$0\le t\le1/2$. The monotonicity of the scales survives pruning.

Take a minimum product tree on the specified positions with edge
lengths $d_1\le\cdots\le d_{j-1}$. On success, sort the surviving
branch scales as $r_{(1)}\le\cdots\le r_{(j-1)}$. Then
$$
                      r_{(a)}\le128k\,d_a .
$$
Indeed the first $a$ tree edges join pairs whose least common ancestors
have scales at most $128k\,d_a$. All descendants of such an ancestor
satisfy the same bound. Inside a maximal qualifying subtree on $l$
leaves at most $l-1$ of the first $a$ edges can occur, by acyclicity.
This equals the number of branching vertices there. Summing gives at
least $a$ qualifying scales. Allow all $(j-1)!$ assignments of scales
to the sorted edges, then drop the other restrictions. The independent
scale tail through $z\le1$ is at most $a(z)$ by telescoping, and
$a(\min(1,c z))\le c^4 a(z)$ for $c\ge1$. This proves the upper bound.

For the lower bound take all $j=k$ leaves. Join the components of
the shortest-edge forest by adding the next shortest edge between
two components, with a fixed tie rule. This constructs a binary merge
tree of the required labels. At each merge of length $d$, every cross
pair of the two components has clipped chord at least $d$. The product
of the costs $a(d)$ is $W(X)$, by the cycle-exchange argument of
[forest §1](forest.md). Select this particular binary grouping, and
at each merge require the unique dyadic scale with $d/2<r_v\le d$.
The order of these scales is allowed. For either edge cost,
$$
  a(r/2)\le \tfrac14 a(r),\qquad a(r)\ge 2^{-4}a(d).
$$
For the logarithmic cost use $(1+\log 2)^2/16<1/4$.
The joint probability of the required scales is therefore at least
$(3/64)^{k-1} W(X)$. At a split the probability that any of its
specified points is removed by the strips is at most
$8k/(32k)=1/4$. A cube has chord diameter at most $4\pi r_v/32<d$,
so no cross pair can ask for two colors in one cube. At most $k$
independent color choices have been prescribed. Conditional on those
points clearing the strips, success has probability at least $2^{-k}$.
Multiply over independent splits and include the positive probability
of choosing this finite grouping.

For a fixed subset of leaves in the expansion of $p(M)$, list its
slots in leaf-label order. Averaging their sampled lines first gives
exactly the ordered sum with each site restricted to its leaf.
The upper tuple bound applies to every subset. For the lower bound
in degree $j$ retain only the draw $k=j$ and that full leaf set.
Thus there is no missing factorial or chirality restriction in (1).

## 3. A bounded observation under one positive law

At $u=1$ keep the choices and links with joint weight proportional to
$p(M(1))\,d\mu_\beta$ times their original sampling measure.
No division by $p_0$ occurs. For each such sample write
$p(M(u))=\sum_j c_j u^j$. Draw a subset size $J$ with probability
$c_j/p(M(1))$ in degree $j$. It counts occupied **lines**. Then
$$
 \Pr(J=0)=
 {\mathbb E}_{\rm joint}\frac{p_0}{p(M(1))}
 =\frac1{H_K(1)} .                                                   \tag{2}
$$
All fields with a zero denominator above have zero joint weight and
every coefficient vanishes there. Detected kernels can have positive
weight with zero empty probability. The ratio in (2) lies in $[0,1]$.
It can be obtained from at most $K$ quaternionic lines after the
fine solve. At invertible $D$ let $R$ include the sampled lines
with columns multiplied by $\sqrt{x_b n_i}$. Then
$$
 \frac{p_0}{p(M(1))}=
 \det\nolimits_{\mathbb C}\bigl[1+R^*(D^{-1}-1)R\bigr]^{-1/2}.
$$
Indeed $M(1)=RR^*$ and the determinant lemma applied to
$D+M(1)(1-D)$ gives the square of the reciprocal. Use the positive
branch by the coefficient expansion. On the positive joint support
where $D$ is singular set the fraction to zero. This law is an
annealed law, including the change of probabilities of the random
choices. Averaging a separately normalized probability for each set
of choices would give a different observable.

For the actual terminal probe on any fixed set of sites, take $K$
at least its degree in centered lines. [Visibility (1)](visibility.md)
and [same-order compression (1)](pairs.md) now give
$$
 0\le T(1)-1\le C_K\beta^{-1/220}
                 \big(\Pr(J=0)^{-1}-1\big).                         \tag{3}
$$
Here $T$ is the [original physical scalar](terminal.md), with no
random masks on its left side. A positive lower bound in (2)
is equivalent to boundedness of all separated tree moments through
$K$. Even a lower bound $c\beta^{-1/220}$ suffices for boundedness of
the terminal algebra. A persistent positive excess forces the empty
probability to be at most $C\beta^{-1/220}$. The test does not require
the number of unscreened fine mass marks at strength $x_b$ to be
bounded. Proving the required lower estimate on this sparse law is
open.

The construction also works for $a(t)=t^2$ with the same proof.
[The pair growth estimate](pair_growth.md) then forces
$\Pr(J=0)\le C_K(\log\beta)^{-K/2}$ at large cutoffs. This last
conclusion diagnoses the weight choice and says nothing by itself
about divergence of $T(1)$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
