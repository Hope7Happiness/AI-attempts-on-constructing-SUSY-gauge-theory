# Projected errors of both transported inverses and the low singular-value count

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.
[Joint strip estimate](joint_strip_law_dec12.md)
**6e5b6762b4bffa3de8b90c625bcbe481766b7842**.

## 1. A count on a common set of links for all mass and spectral tests

Use $V=N^4$, $N\ge4$, $\beta\ge1$ and $\beta/\log N$ in a compact positive
interval, periodic gauge fields and space, antiperiodic
spin in time. All estimates below are for sufficiently large $N$.
For Wilson use either parity of $N$ and the
canonical negative exponent at real $m\in J\Subset(-1,\infty)$.
For overlap use $N=32\cdot3^j$, the positive exponent,
[full original collar](../overlap_adjoint_20261205/gauge_weight.md)
and $0\le m\le1$. Below $A=\mathrm{chir}\,D_m$ with
$D_m=D_W(m)$ or $D_m=m+(1-m)D$ respectively, as in
[the transported inverse §1](transported_resolvent_dec12.md).
Use the positive gauge locus on overlap. The probability
at this step is each **pure** gauge probability.

Write $q=\beta^{-1/3}$. Given $B>0$, except on a set of
probability at most $e^{-B V q^2}$, simultaneously in
the indicated masses and all $t\ge0$,

$$
 \boxed{\#\{\sigma_i(D_m)\le t\}\le C_B V(t^4+q^4).}                 \tag{1}
$$

Count every complex slot, including the kernel. Constants
can also depend on the compact intervals. This improves
the [averaged curvature remainder](averaged_curvature_count_dec12.md)
near zero. Its Wilson dependence on $(t^2-m^2)_+$ is
still useful away from zero. The new ingredient in (1)
is a bound on the error after **arbitrary** spectral
compression, including compressions chosen from the same
gauge field.

## 2. All translates at a variable threshold

For each axis order take the strip $U_{1\times j}(y)$
with positive length $j\le N/2$ based at $y$, and write
$X_j(y)=\beta|1-U_{1\times j}(y)|^2/j$. Use (5) and
[the exponential bound (4)](joint_strip_law_dec12.md).
On the same event, increasing the log allowance from $B$
to $B+2$ before taking unions, require for all $h\ge0$

$$
 \sum_{y:\,X_j(y)\ge h}|1-U_{1\times j}(y)|^2
 \le C_B V \left[\frac j\beta e^{-h/8}
                         +\frac{j^2}{\beta^{5/3}}\right].              \tag{2}
$$

Indeed apply Markov as there at integer thresholds up to
$4\beta$ and round $h$ down, using $X_j\le4\beta$.
There are at most $C N(1+\beta)$ conditions. For later
bounds on the exceptional set we can take a union over
orientations and seams. The conditions are translation
invariant.

At column $y$ let $g_y(x)$ map color from $x$ back to $y$
on the centered increasing-coordinate path. Keep the
spin seam separately. Write $b_y(x)$ for the largest
Hilbert–Schmidt distance from identity of the eight
incident adjoint hops in this frame. For $x=y+a$ with
$d(x,y)\le N/3$ and $r=1+d(x,y)$, split its upper bound
as $b_y(x)\le b_y^{(1)}(x)+b_y^{(2)}(x)$, for any
$h\ge1$, with

$$
 \begin{aligned}
 b_y^{(1)}(x)&\le C\sqrt{r h/\beta},\\
 \sum_{y\ \mathrm{sites}} b_y^{(2)}(y+a)^2
        &\le C_B V\left[\frac r\beta e^{-h/8}
                             +\frac{r^2}{\beta^{5/3}}\right].
 \end{aligned}                                                       \tag{3}
$$

Indeed exchange the appended step across each later run
as a whole. This uses at most three strips per hop, each
of length at most $r$ and at a fixed translated offset.
The represented chord is at most a constant times the
fundamental chord, by adjoint conjugation. Telescoping
unitary products costs the sum of the chords. Use the
portions $X_j<h$ and $X_j\ge h$ of these finitely many
strips, respectively, and square the latter using (2).
In particular the squared sum of $b_y$ itself has bound
(3) with the exponential replaced by one.

## 3. Arbitrary orthogonal compressions

For $-1\le s\le1$ keep the [free kernels, cutoff and
residual (3)–(7)](transported_resolvent_dec12.md),

$$
 G_{{\rm f},s}=(A_{\rm f}-is)^{-1},\qquad
 K_s(x,y)=g_y(x)^*\chi(x,y)G_{{\rm f},s}(x,y),\qquad
 L_s=(A-is)K_s-1 .
$$

The free thermal grid has no zero even at $m=s=0$.
The Fourier proof of the cited (3) works at $s=0$ by
its last shell of radius $1/N$, for both parities of $N$.
It gives for $r=1+d(x,y)$ and $k\ge8$

$$
 \begin{aligned}
 \|G_{{\rm f},s}(x,y)\|
    &\le C_k r^{-3}(1+|s|r)^{-k},\\
 \|(G_{{\rm f},s}-G_{{\rm f},-s})(x,y)\|
    &\le C_k r^{-3}(1+|s|r)^{-k}\min(1,|s|r).
 \end{aligned}                                                       \tag{4}
$$

For the second estimate use also the difference
$2is(A_{\rm f}^2+s^2)^{-1}$. On a momentum piece of
radius $h'$ in that proof the order $l$ derivatives cost
$C_l |s|(h')^{-2-l}$ by the product of two resolvents,
also on the final ball using the subgrid cutoff if
needed. The resulting bound per piece is
$C_l |s|(h')^2(1+h'd)^{-l}$. Sum and take the smaller
of the two bounds. All estimates apply at the Wilson
mass on the full interval since the [free grid bound (2)](thermal_mass_response_dec12.md)
uses $1+m$ bounded below, including negative $m$.

For any orthogonal projection $P$ of rank at most $V v^4$
with $q\le v\le 4$, one has

$$
 \boxed{\begin{aligned}
 \|P K_s\|_{\rm HS}&\le C\sqrt V\,v,\\
 \|P L_s\|_{\rm HS}&\le C_B\sqrt{Vv/\beta},\\
 \|P(L_s-L_{-s})\|_{\rm HS}
    &\le C_B\sqrt{Vv/\beta}\min(1,\sqrt{|s|/v})
                           +C_B\sqrt V\,\beta^{-5/6}(1+\log\beta).
 \end{aligned}}                                                       \tag{5}
$$

To prove the first inequality, decompose into dyadic shells
$R\le r<2R$, $R=1,2,4,\ldots$. The shell has row and column
sums of block norms at most $CR$ and squared Hilbert–Schmidt
norm at most $CV/R^2$. Its projected norm thus costs
$C\sqrt V\min(v^2R,1/R)$. Sum below and above $1/v$.

For the residual the commutator with $\chi$ has squared
Hilbert–Schmidt norm bounded by an absolute constant as in
[the original proof §3](transported_resolvent_dec12.md).
The same holds for the difference of its two signs.
In the column frame the other term is precisely

$$
 (A^{(y)}-A_{\rm f})\chi(\cdot,y)G_{{\rm f},s}(\cdot,y)
$$

where $A^{(y)}$ is conjugated by $g_y$. Its block norm
is bounded by

$$
 C_k r^{-3}(1+|s|r)^{-k}
                  \sum_{z\ \mathrm{sites}} e^{-c d(x,z)} b_y(z).
                                                                         \tag{6}
$$

For Wilson this is the range-one stencil. For overlap it
follows from one changed stencil between the two Wilson
contour resolvents, which are exponentially bounded on
the entire admitted support by the gap. The difference
of the two signs gains $\min(1,|s|r)$ by (4). In transferring
the estimate from a nearby site to $x$, ratios of the
polynomial factors and of the minimum cost at most a fixed
power of one plus their distance, absorbed in the exponential.
For $r>N/4$ or terms with $d(z,y)>N/3$ when $r\le N/4$,
the cutoff support and the exponential give exponentially
small total cost.

For $R>\beta$ use just $b_y\le C$ in (6). The sum of the
Hilbert–Schmidt bounds over these shells is at most
$C\sqrt V/\beta$. On each smaller shell use (3) with
one threshold $h$ throughout the shell. Split blocks in
proportion to the two nonnegative bounds from (6),
putting both parts zero if their sum is zero. For the
first part the operator norm by row and column sums
is bounded by $C R^{3/2}\sqrt{h/\beta}$. For the second
part the squared Hilbert–Schmidt cost is at most

$$
    C_B V\left[(\beta R)^{-1}e^{-h/8}+\beta^{-5/3}\right].
$$

Indeed square by weighted Cauchy–Schwarz in $z$, sum
over $y$ at fixed $x-y,z-x$ using (3), then sum at most
$C R^4$ displacements $x-y$ against $R^{-6}$. Powers of
$1+d(x,z)$ are summable. Both norm estimates gain
$\min(1,|s|R)$ before squaring for the difference.
Without splitting the full squared bound uses one in
place of $e^{-h/8}$.

For $vR<1$ choose $h=1+16\log(1/(vR))$. Multiply the
operator estimate by $\sqrt V v^2$ and use
$(vR)^2\sqrt h\le C vR$. For $vR\ge1$ use the full
Hilbert–Schmidt estimate. The total projected cost
per shell is therefore bounded by

$$
 C_B\sqrt{V/\beta}\,R^{-1/2}\min(1,vR)
                          + C_B\sqrt V\,\beta^{-5/6}.                 \tag{7}
$$

The second term summed over $R\le\beta$ and the earlier
commutator and distant terms fit the final additive
term of (5). The first sum costs $C_B\sqrt{Vv/\beta}$.
With the sign difference, replace $\min(1,vR)$ in that
sum by $\min(1,\min(v,|s|)R)$ using both minima. Finally
$\beta^{-5/6}(1+\log\beta)\le C\sqrt{v/\beta}$ since
$v\ge q$. This proves (5) without a logarithm on its
second line.

## 4. Counting the lowest slots

Take $P=\mathbf1_{\{|A|\le t\}}$, of rank $k_0$. If
$k_0<Vq^4$ there is nothing to prove. Otherwise put
$v=(k_0/V)^{1/4}$, at most $12^{1/4}$. The identity
$P=P A K_0-P L_0$ and (5) give

$$
       \sqrt V v^2\le Ct\sqrt V v+C_B\sqrt{Vv/\beta}.
$$

One term pays at least half. Thus $v\le 2Ct$ or
$v^3\le 4 C_B^2/\beta$. This proves (1). The proof uses
the actual kernel of $D_m$ and never estimates its inverse.
A change to the physical normalization and a matching
asymptotic coefficient require further estimates.

[Finite checks](check_joint_projected_residual_dec12.py)
verify the projected identity, the strip decomposition
and the optimized dyadic sums.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
