# Translated perimeter tails under the original overlap source laws

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. All translates in the pure probability

Use the two pure probabilities, or the positive all-antiperiodic
Wilson probability in [perimeter (1)–(5)](overlap_path_perimeter_dec20.md)
at **7141e276b4565e432fc255eb049d30129dcb6c3f**.
For a fixed axis rectangle of longer side $L\le\beta$ and short
side $1\le d\le L$, let $U_I(x)$ be its translated fundamental
product at site $x$. Write
$$
             X_I(x)=\beta|1-U_I(x)|^2/L,\qquad \ell=1+\log\beta.
$$
For each $a\ge0$, with $V=N^4$,
$$
 \boxed{\displaystyle
 \log\mathbb E\exp\left[
   \frac c{L^3}\sum_{x\ {\rm sites}} X_I(x)\mathbf1_{\{X_I(x)\ge a\}}
                    \right]
     \le CN^3\ell+CV e^{-c'a}/L^3 .}                               \tag{1}
$$
This version keeps the surface term. It needs no choice of a
dividing grid.

Indeed by the deterministic expansion in perimeter §3, $X_I(x)$
is at most 100 times a convex mean of the squared normalized
tests $Y(x)$ of [path tilt (5)](overlap_path_tilt_dec20.md) at
**43bad947b6213595f0c9b4cd7a83900e988aabb6**.
Take the **same** term, translated, at all sites of the lattice.
The test supports of each fixed term lie in translates of one
axis box of side counts at most
$$
                   C L,\quad C L,\quad C\sqrt L,\quad C\sqrt L .
$$
For a leaf with span $D$ and transverse endpoint separation $k$
the corresponding counts are $D+1,k+1,1+\lfloor\sqrt k\rfloor,
1+\lfloor\sqrt k\rfloor$, or smaller for straight paths.
The dimensions may be permuted and the box displaced from the
original rectangle. Both $k,D$ are at most $L$. This bound applies
to the entire path family of that test.

Two translations can conflict only if their difference belongs
to the box difference set, of size at most $C L^3$. Greedy coloring
therefore suffices with at most $C L^3$ colors. Split each color
further according to which of two opposite gaps it avoids, possible
since $D\le\beta<N/3$. With these splits and padding by empty
classes use $b=\lceil C_1 L^3\rceil$ classes. On each class the
supports for common gaps are disjoint, with one fixed omitted gap.
For any subset $J$ in a class and positive $h_x$, path tilt (5)
bounds the joint upper tail by
$$
           \exp(CN^3\ell+C|J|-c_0\sum_{x\in J\ {\rm sites}}h_x).
$$
If $0<c_2<c_0$ and $s\ge0$, expand the product of
$1+\int_0^{(Y(x)-s)_+}c_2 e^{c_2 h}\,dh$ over a class of size $j$,
using thresholds $s+h$. The log moment of $c_2$ times the sum
of the positive parts is at most $CN^3\ell+Cj e^{-c_0s}$.
Hölder at exponent $b$ gives the log bound
$CN^3\ell+CV e^{-c_0s}/b$ for $c_2/b$ times the sum over all sites.
Use
$$
 X_I(x)\mathbf1_{\{X_I(x)\ge a\}}
 \le2(X_I(x)-a/2)_+\le200\,\mathbb E_{\rm term}(Y(x)-a/200)_+
$$
and Jensen for the exponential. This proves (1). Choosing
independent displaced terms at distinct sites would not give the
difference-set argument above.

## 2. A common event for the overlap integrals

Now take $N=32\cdot3^i$ and the original collared adjoint
half overlap $D$ with periodic links and spatial spin,
antiperiodic time and positive Majorana exponent. Keep the
coupling range of [corner pressure (1)–(3)](overlap_corner_pressure_dec19.md)
at **2308b625ea94d9812a908e29ab7cac40c6e59246**, with
$s=\ell^{33}/\beta^{3/2}$. Write $p_m=|\det D_m|^{1/2}$,
$D_m=m+(1-m)D$, $Z_m=\int p_m\,d\mu_\beta$, $Z_{\rm g}=\int d\mu_\beta$.
Let $p_m^{[k]}$ delete the smallest $k$ complex singular slots
in this half product. Keep the original coefficients $p_{2j}$
of $m^{2j}$ in $p_m$ and their integrals $P_{2j}$ as in corner
pressure §2. In this coefficient notation $j$ runs through the
free mean mark count $j_{\rm f}(1/2)$ there.

For each fixed $B>0$ there is a single event $\mathcal E$ such that
for all $0\le m\le1$, integers $0\le k\le V s/\ell$, and all the
indicated coefficients,
$$
 \boxed{\begin{aligned}
 \int_{\mathcal E^c}p_m^{[k]}\,d\mu_\beta&\le e^{-B V s} Z_m,\\
 \int_{\mathcal E^c}p_{2j}\,d\mu_\beta&\le e^{-B V s} P_{2j}.
 \end{aligned}}                                                      \tag{2}
$$
On $\mathcal E$ every such rectangle, at every orientation and
threshold $a\ge0$, satisfies
$$
 \boxed{\displaystyle
 \left\langle |1-U_I|^2\mathbf1_{\{X_I\ge a\}}\right\rangle
             \le C_B\left(\frac L\beta e^{-c'a}
                              +\frac{L^4 s}{\beta}\right),}         \tag{3}
$$
where brackets denote the site mean with weight $1/V$.
In particular for any fixed sufficiently large $K$ and
$\epsilon=(s/\beta)^{1/4}$, write any translated adjoint chord
$1-\operatorname{Ad}U_I$ as a sum of two arrays with respective
bounds
$$
       \|\,\cdot\,\|_\infty\le C\sqrt{L\ell/\beta},\qquad
       \left\langle\|\,\cdot\,\|_{\rm HS}^4\right\rangle^{1/4}
                                                \le C_B L\epsilon . \tag{4}
$$
Use $X_I\le K\ell$ for the first array, and the complementary
array for the second. The adjoint chord is bounded by a constant
times the fundamental chord and also absolutely bounded. Since
$L\ge1$, (3) implies (4) for $K$ large enough. The estimates
are unchanged by site shifts, reversal, and orthogonal matrices
on either side, including field-dependent ones.

For the proof apply (1) to the pure overlap law and use exponential
Markov with additional log budget $A V s$. Here $A$ can be chosen
arbitrarily large and fixed. Since $N^3\ell=o(Vs)$, multiplying
by $L/\beta$ after taking the site mean gives (3). Take a union
over the finitely many orientations, integer sides through $\beta$
and integer thresholds through $4\beta$ and round thresholds down,
adjusting the constant. The log size of this union is $O(\ell)$.
Thus $\mathbb P_{\rm g}(\mathcal E^c)\le e^{-A V s/2}$ eventually.

For the original floor $u=\beta^{-1}$, pointwise
$p_m^{[k]}\le u^{-k/2} C_m(u)$. By the uniform second moment
of corner pressure (1) and Cauchy–Schwarz, the first log ratio
in (2) is at most
$$
                \tfrac12 k\log\beta+C V s-A V s/4 .
$$
The same proof for coefficients uses corner pressure (3) at
zero imaginary shift, omitting the first term. Choose $A$
large after $B$. This argument holds also where the ordinary
massless density is zero.

In particular (2) applies to a rank $k$ update $D_m+Y_1Y_2^*$
of norm of the added matrix at most $b$ with the extra factor
$(1+b)^{k/2}$. Indeed the largest $k$ singular values of the
updated matrix are at most $1+b$ and all subsequent values are
bounded by the original decreasing list shifted by $k$ by
min–max. The actual fixed-resolution top word uses $k=12\cdot32^4$,
$b=1/(b_{\rm cell}c_{b_{\rm cell}})$ with
$b_{\rm cell}=N/32$, $c_{b_{\rm cell}}=(1-1/b_{\rm cell})/2$,
and the [contact factor](terminal_normalization_equivalence.md)
$c_{b_{\rm cell}}^{k/2}$. In its own probability the same exception
is negligible since the top integral is at least that contact
factor times $Z_0$ by the nonnegative mass insertion coefficients.

[Exact checks](check_overlap_path_law_dec20.py) test support
multiplicity, both omitted gaps, the threshold comparison, floor
deletion, rank updates and the fourth moment conversion.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
