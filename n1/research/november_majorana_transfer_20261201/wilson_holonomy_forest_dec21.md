# All terminal Wilson coefficients under a single spatial spin comparison

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main
**a4065830a63d45ff15c18121d1506483eef66137**.

## 1. Normalizations and estimates

Use the signed law and $c_1$ of [paths (2),(5),(6)](wilson_holonomy_paths_dec21.md)
at **92279d9f356b0f74e4c3d5662d16669b942cae02**. Keep the periodic
gauge links and spatial spin, antiperiodic gluino time, negative
exponent, original charge divisor, $m\in J\Subset(-1,\infty)$ and
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval.
Write $Z_1$ for this thermal vacuum, $Z_2$ for that with one more
antiperiodic axis and $D=\log(Z_2/Z_1)$. Use either of the following
divisors for the **same** physical numerator:
$$
 \begin{array}{c|c}
 \text{divisor}&\text{required spin estimate}\\ \hline
 Z_1 & D\le c_1N/(2\beta)\\
 Z_2 & \text{none}
 \end{array}                                                        \tag{1}
$$
Write $Z$ for the chosen divisor. Use $N=nb$, $n\ge2$, $b=3^j$,
$j\ge1$, $v=n^4$. Keep all $4v$ terminal gauge products $W$ and
all $12v$ mean coordinates of the
[successive kernels (1)–(4),(9)–(10)](../stage30_20261124/wilson/exact_blocking.md),
blob **e002bf79664cbee709479407f7ae9a9728935fc1**. Thus in cell $X$
$$
 M_X=b^{-5/2}
 \sum_{\substack{x\in bX+\{0,\ldots,b-1\}^4\\\mathrm{fine\ sites}}}
       \operatorname{Ad}(U_{\rm root\leftarrow x})\lambda_x .
$$
Use the descending ternary places, increasing axes at each place and
all spin signs of [forest density §1](wilson_forest_density_dec19.md)
at **0ba66701471f66b9cff9017b3a1c36733e412ac6**.

Write $H_I(W)$ for the signed density of an ordered subset $I$ of
the mean coordinates relative to probability Haar $dW$, here divided
by $Z$. Use $H(W,z)$ with the corresponding left odd tags $z$ and
their permutation signs. For the unintegrated field $\chi_b$ take
$U$ from forest density (3),(4) with this same divisor. In detail
the two full polynomials, with $c_b=(1-b^{-1})/2$ and charge matrix
$C$, are
$$
 \begin{aligned}
 e^{-c_b z^T C^{-1}z/2}H(W,z),\qquad
 c_b^{6v} e^{-\chi_b^T C\chi_b/(2c_b)} U(W,\chi_b),\\
 U(W,\chi_b)=
     \sum_{I\ {\rm ordered\ subsets}} L_I(\chi_b) H_I(W),\qquad
 e^{\chi_b^T CM/c_b-M^T CM/(2c_b)}
     =\sum_{I\ {\rm ordered\ subsets}} L_I(\chi_b)M_I .
 \end{aligned}                                                       \tag{2}
$$
Thus $L_\emptyset=1$. These identities are before any conditional
division.

For $P=H$ or $U$ let $\bar P=\int P\,dW$ and use the sum of the sup
norms of the ordered coefficients times $r$ to their degree, denoted
$\|\cdot\|_r$, with fixed $r>0$. There are $c,C_r>0$ uniform in the
cutoffs, the number of cells and the degrees, such that for large $N$
and $b\ge\beta^4$, putting $\epsilon=C_r e^{-cb/\beta}$,
$$
 \boxed{\begin{aligned}
 \|\bar P-Z_1/Z\|_r
      &\le (1+C_r\beta^4/b)^v-1,\\
 \|P-\bar P\|_r
      &\le C_r v(\epsilon+\beta^8/b^5)
                         \exp[C_r v(\beta^4/b+\epsilon)],\\
 \|P-Z_1/Z\|_r
      &\le (1+C_r\beta^4/b+\epsilon)^v-1=:\Delta .
 \end{aligned}}                                                       \tag{3}
$$
The gauge error for the empty mean subset alone is at most
$(1+\epsilon)^v-1$. The first line of (1) allows even an
exponentially growing $Z_2/Z_1$. The second gives an absolute error
in $Z_2$ units, with scalar reference $Z_1/Z_2$.

## 2. One decomposition per arm

At doubled-spin list $l$ on the terminal edges write $\mathcal F_I(l)$
for the sum of absolute Fourier entries of $H_I$ including the dimensions
for inversion. Use $p_X$ for the degree in $X$, at most twelve, and
$L_X$ for its four outgoing labels. We prove the following majorants
already when $b\ge\beta$:
$$
 \begin{aligned}
 \mathcal F_I(l)&\le\prod_{X\ {\rm cells}}w(p_X,L_X),\qquad
 w(0,0)=1,\quad
 \sum_{L\ne0\ {\rm lists}}w(0,L)\le C e^{-cb/\beta},\\
 w(p,0)&\le C\,\beta^{2p+2(p\bmod2)}
                     b^{-p/2-2(p\bmod2)},\\
 \sum_{L\ne0\ {\rm lists}}w(p,L)
      &\le C\,\beta^{2p+4-2(p\bmod2)}
                     b^{-p/2-4+2(p\bmod2)}\qquad(1\le p\le12).
 \end{aligned}                                                       \tag{4}
$$
The last bound applies also to the portion at $L=0$ with a mean
occurrence connected to the root by active arms, allowing zero
distance.

Use [forest graph §§2–3](wilson_forest_graph_dec19.md) at
**02b1bd9b71a12aade84bdeedd0ce704d6fb3ffd2**. In each occupied
cell first fix the $p$ fine sites. Mark the root, sites, branching
vertices and terminal ends. The four outgoing terminal paths and
the paths to sites have identical prefixes up to each meeting
point. Split at the marks. On each of the at most $2(p+4)$ arms
decompose the product of $q$ adjoints with its terminal label $l_e$
(take zero if absent). Each output label $l'$ lies in
$[l_e-2q,l_e+2q]$. Keep the intertwiners intact at internal marks
until removing all terms with just one nontrivial incident
representation, counting site triplets too. A nonzero label makes
the arm active. Expand the end indices on an active arm once. All
choices and the absolute changes of basis cost at most a fixed power
of $3^p(l_e+1)$ per arm. The remaining matrix traverses the entire
arm.

Apply paths (5) for the first divisor of (1), or paths (6) for the
second, **once** to the union of all active arms and all nontrivial
terminal edges of empty cells. Their bonds are disjoint and in the
lift each coordinate span is at most $b<N$. Every arm of length
$L>0$ has a straight piece of length at least $L/14$ by forest graph
(3), taking its threshold down to the longest piece from above.
Rows at the chosen sites are deterministic unit rows. The factors
$1+l'$ in paths (5) are covered by the same polynomial costs.
There is no price per turn. Only one divisor is used.

Let $\Lambda_X$ be the sum of active lengths in the cell, without
labels. The resulting exponential is a product of factors bounded
by $e^{-c\Lambda_X/\beta}$. In addition, reserving half the weighted
exponent, an edge with $l_e>4p$ gives $e^{-c b l_e/\beta}$ after
decreasing $c$. Indeed every arm on that edge has $l'>l_e/2$.
This includes $p=0$. Inversion costs at most $(1+l_e)^3$ per edge.
For any fixed exponent $s$ and $b\ge\beta$,
$$
  \sum_{l\ge1\ {\rm doubled\ spins}}(1+l)^s e^{-c b l/\beta}
   \le e^{-cb/(2\beta)}
          \sum_{l\ge1\ {\rm doubled\ spins}}(1+l)^s e^{-cl/2}.
$$
All other labels in occupied cells are bounded by 48. This proves
the empty-cell bounds and leaves only the position sums in occupied
cells. The argument majorizes integrated coefficients, without any
independence between cells. The same proof pays any fixed number
of invariant derivatives in specified terminal links by increasing
the polynomial powers at those links.

## 3. Counting positions with the first position already fixed

Erase the inactive arms and include isolated marked vertices. Call
a component anchored when it contains the root or a terminal end.
By the internal selection above every unanchored component carrying
sites has at least two occurrences. Indeed a tree with an edge
has at least two leaves, each needing an occurrence, and a single
isolated triplet is forbidden. For $u$ unanchored components carrying
sites and $\Lambda_X\le T$, the number of tuples is bounded by
$$
           C_p b^{4u}(1+T)^{4(p-u)},\qquad
                        u\le\lfloor p/2\rfloor .                   \tag{5}
$$
Partition the ordered occurrences into components and designate
one fixed vertex for each anchored component with sites. For each
mobile component choose its first site freely. Only the other
$p-u$ sites still have to be chosen, each within distance $T$ of
the corresponding first site or fixed vertex. This overcounts also
at coincidences. The tuple determines its tree and marks. Multiple
representation choices were already bounded in §2.

If $L_X\ne0$ a last bond on a terminal path is active. Its
component either reaches the root, with $\Lambda_X\ge b$, or
has a site occurrence. A different terminal end can only be
reached through the root. Thus for $\Lambda_X<b$ at least one
site is anchored and $u\le\lfloor(p-1)/2\rfloor$.

Sum over $q\beta\le\Lambda_X<(q+1)\beta$, $q\ge0$, using (5).
For each $u$ the cost including the means is at most
$$
 C_p b^{-5p/2+4u}\beta^{4(p-u)}
       \sum_{q\ge0\ {\rm intervals}}(q+2)^{4(p-u)}e^{-cq}.
$$
The largest power factor occurs at the largest allowed $u$ since
increasing $u$ multiplies it by $(b/\beta)^4$. For $\Lambda_X\ge b$
use half the damping to bound $(b/\beta)^4 e^{-cb/(2\beta)}$ by
a constant. This pays the loss of one anchor. Substitution of
the two integer bounds on $u$ gives (4).

## 4. The second cell and the physical divisor

Use the exact fine gauge covariance in forest density §2 before
taking absolute values. At zero labels an isolated single triplet
at a terminal root is forbidden. In (2) the cell expansion costs
at most $e^{432(r+1)p}$ for $p>0$ by forest density §3, since
$1/c_b\le3$. For $H$ it costs $r^p$. Sum over the at most
$\binom{12}p$ selections. For $b\ge\beta^4$ the factor
$\beta^2/\sqrt b$ is at most one. At zero outgoing list the cost
for all occupied choices is at most $C_r\beta^4/b$ including
$p=1$, and at nonzero outgoing list at most
$C_r\beta^4/b^{5/2}$. The latter also applies to the anchored
portion in (4). This proves the first and third lines of (3)
by multiplication, removing only the empty subset at zero labels
with exact coefficient $Z_1/Z$.

For the second line a nonzero outgoing list at any empty cell
costs at most $v\epsilon$ times the unrestricted product. Otherwise
choose a nontrivial edge from $X$ to $Y$. Its origin pays the
nonzero occupied cost. If $Y$ has a nontrivial outgoing label
it also pays this cost. If there is another nontrivial incoming
label its origin differs from $X$ since $n\ge2$. That origin
then pays the second cost. In the remaining case at $Y$, only
one incoming representation is nontrivial. A site at its root
or an active root arm is necessary, since otherwise the independent
fine gauge rotation there kills the lone incoming matrix. This
uses the final bond of the incoming edge, which is used by no
mean. The active root component at $Y$ must meet a site, as no
outgoing terminal last bond there is active. Thus the anchored
bound applies. There are at most $4v$ choices of edge and at
most five choices of partner. The product of the two charged
costs is at most $C_r\beta^8/b^5$. This proves (3). Absolute
Fourier summability and continuity by solving one fine link per
terminal edge give the estimates at every $W$.

With $Z=Z_1$ and $\Delta<1$, the real scalar body is in
$[1-\Delta,1+\Delta]$ by the conjugation check of forest density
§3. Submultiplicativity and the series at one give
$$
   \|\log P\|_r\le-\log(1-\Delta),\qquad
   \|P/P(W,0)-1\|_r\le\Delta/(1-\Delta).
$$
At fixed physical terminal spacing $R$ use $R^{-3/2}r$ for the
physical mean tags. The displayed errors vanish if
$v\beta^4/b\to0$, equivalently $N^4\beta^4/b^5\to0$.
In the original $|m|\le1/2592$ domain the physical condition in
(1) holds whenever $|m/g^2+\alpha_*|\ge\varepsilon$ for any fixed
$\varepsilon>0$ by [rectangles (2),(3)](wilson_holonomy_rectangles_dec20.md)
at **8b63983f6013323e94d9a6e656999bd02916e4d0**, with the
one-loop coefficient $\alpha_*$ there.

Conversely on a fixed grid and at fixed physical radius, a positive
uniform lower bound on any positive-degree coefficient of $P$ in
physical thermal units forces $D>c_1N/(2\beta)$ eventually. This
concerns the coefficients **after** removing the explicit contacts
in (2). It does not assert the existence of such a lower bound.
Neither the physical comparison inside the remaining mass window
nor a renormalized composite hierarchy follows from (3). The proof
keeps saturation in the original signed polynomial at every zero
of the fine Pfaffian.

[Exact checks](check_wilson_holonomy_forest_dec21.py) test the
tree, count, charging, normalization and contact estimates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
