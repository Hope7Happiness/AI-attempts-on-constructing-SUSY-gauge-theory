# Power bounds for centered overlap readings with arbitrary row overlap

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6 /root, derivation.
12 December 2026, Los Angeles. Input main **4d16821dcebe99b088e373f47f168b5dfcee938e**.
[Sign representation (1)–(9)](overlap_source_signs_dec12.md)
**47a8dc5385bcc85e35d34b62880f32ca896d5eb1**.
[Arbitrary rows (1)–(5)](overlap_arbitrary_rows_dec12.md)
**aef30e8778451c3777519b40004ed4cee4d90f24**.

## 1. Statement in the original positive-mass law

Keep the original thermal adjoint half-overlap law of the sign
representation, $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a
compact positive interval. Gauge links and spatial spin are
periodic, time spin antiperiodic. Use the original collar,
positive exponent, $D_m=m+(1-m)D$, charge matrix $C$ and
$\mathbb P_m=\operatorname{Pf}(CD_m)d\mu_\beta/Z_m$ at
$0<m\le1$. Here $\mathbb E_m$ denotes expectation in this law.

Take $p$ words $W_x$, with $L$ selected fine links in each,
satisfying [the disjointness and conditional measurability
hypotheses](many_line_cancellation_dec12.md) of that proof.
Let $\mathcal F$ record all unselected links.
For each copy $x$, $G_x(W_x,\mathcal F)$ is real, bounded by
one and centered in $W_x$ under normalized Haar measure.
Take $2l$ fine rows $h_{xi}$ of norm at most one per copy,
Borel in $\mathcal F$. No frame bound is assumed.
Use the original ordered readings normalized at fixed $U$,

$$
 J_x=m^l\left\langle\prod_{i=1}^{2l}\lambda(h_{xi})
                                        \right\rangle_{m,U}.
$$

Assume $L\ge C_0\beta$ and (7) of the sign representation
at integer $1\le k_0\le p/2$. Write

$$
 d=\left(\frac1p+\frac{k_0}p\log\frac{ep}{k_0}\right)^{1/2}.
$$

Then for every fixed $l\ge0$,

$$
 \boxed{\displaystyle
 \mathbb E_m\left|\frac1p\sum_{x\ \mathrm{copies}}G_x J_x\right|
        \le C_l d^{\alpha_l},\qquad
 \alpha_0=1,\quad \alpha_1=\frac13,\quad
 \alpha_l=\frac{2l-1}{2((2l)^{2l+1}-1)}\quad(l\ge2).}                \tag{1}
$$

For example under the parameters of the previous arbitrary-row
bound, $k_0=\lceil p\beta^{-1/880}\rceil$, $p\ge\beta$, this gives
$C_l\beta^{-\alpha_l/1760}(\log\beta)^{\alpha_l/2}$.
The improvement comes from assigning each of the finitely
many row slots a spectral interval **before** choosing the gap.
There is no discarded middle part to estimate by its mean energy.

## 2. Recalled estimates and the single-pair improvement

The ordered reading is the Pfaffian on the given rows of
$R=-m(CD_m)^{-1}$, a skew contraction by the full mass identity.
This retains all original coordinates. Thus only $0<d<1/2$
needs proof by the fixed pairing bound.

The scalar case $l=0$ is (9) of the sign representation and
conditional Jensen, with fair-sign mean at most $p^{-1/2}$
for the absolute average. More generally a list of $2i$
rows with stacked squared norm at most $B\ge1$ gives auxiliary
signs $\xi_x$ whose conditional means at $U$ are
$(16B)^{-i} G_x$ times the real or imaginary part of its
weighted reading. For any nonnegative bounded test $f$
of the signs and exterior, with bound $C_l$ and cost at most
$C_l/p$ per sign change, that same argument gives

$$
 \mathbb E f(\xi,\mathcal F)
     \le \sup_{\mathcal F}\mathbb E_0 f(\epsilon,\mathcal F)
                                                    +C_l d .        \tag{2}
$$

Here $\mathbb E_0$ uses independent fair signs. The high-order
moment assumption (7) there with $l$ also works for $i\le l$,
taking common constants over this finite set.

Use the positive matrix
$K=\sum_{x,i\ \mathrm{row\ slots}} h_{xi}^\dagger h_{xi}$
on fine columns, with $\operatorname{Tr}K\le2lp$.
For $l=1$ split both slots by the spectral intervals $[0,B]$
and $(B,\infty)$ of $K$, where $B=d^{-2/3}$. All four
assignments are included in the bilinear expansion.
The low-low term is bounded in expectation by $C B d$,
applying (2) to the absolute sign average with $i=1$.

In each of the other three terms put the high slot first by
skewness. Its row $u_x$ lies in a common subspace of dimension
$r\le2p/B$. The other row $v_x$ can be arbitrary. Conditional
Jensen with the **scalar** signs bounds its contribution by
the expectation of

$$
 f(\xi,\mathcal F)=\sup_{\|T\|\le1}
        \left|p^{-1}\sum_{x\ \mathrm{copies}}
                                  \xi_x u_x T v_x^T\right|.
$$

Indeed the actual $R$ is admitted in this supremum at every $U$.
For independent signs the expectation is at most $\sqrt{r/p}$.
The restriction of $T$ on its output to the high subspace
has Hilbert–Schmidt norm at most $\sqrt r$, and

$$
 \mathbb E_0\left\|\sum_{x\ \mathrm{copies}}
          \epsilon_x v_x^T u_x\right\|_{\rm HS}^2
        =\sum_{x\ \mathrm{copies}}\|u_x\|^2\|v_x\|^2\le p.
$$

The supremum is measurable using a countable dense set
and changes by at most $2/p$ per sign. Equation (2) gives
$C(B^{-1/2}+d)$. Together with $B d=d^{1/3}$ this proves
the single-pair claim.

## 3. The gap for an individual multilinear term

Let $l\ge2$. Use numbers $a_0=0$ and
$a_{j+1}=2l a_j+2\alpha_l$ for $0\le j\le 2l$.
Then $a_{2l+1}=1$ by the finite geometric sum. Put
$B_j=d^{-a_j}$. Split the row in each slot, at every
copy, by the spectral projections of $K$ on

$$
 [0,1],\quad (B_j,B_{j+1}]\quad(0\le j\le 2l),
                   \qquad(B_{2l+1},\infty).
$$

Expand the entire reading multilinearly. In each of at most
$(2l+3)^{2l}$ terms the choice of interval at each slot
is the same over copies. At most $2l$ of the $2l+1$ displayed
middle intervals were used. Choose any unused interval
$(B,M]=(B_j,B_{j+1}]$ for this term. Thus every slot is
either low, at most $B$, or high, greater than $M$.
The choice depends only on the interval indices of this
term. This expansion is exact even when several rows coincide.

For the stacked low rows the squared norm is at most $B$.
Indeed within any one spectral interval with projection $P$
the selected row sum of squares is at most $PKP$. Distinct
intervals have orthogonal ranges. The common high subspace
has rank $r\le 2lp/M$ by the trace of $K$.
For one low slot $u_x$ and one high slot $v_x$ write $U,V'$
for their respective stacks over copies. At every field,

$$
 \frac1p\sum_{x\ \mathrm{copies}} |u_x R v_x^T|
 \le\frac{\sqrt r}{p}\|U R(V')^T\|_{\rm HS}
 \le\sqrt{2lB/M}.                                                     \tag{3}
$$

The sum of absolute diagonal entries is bounded by the
trace norm and the matrix has rank at most $r$. Use
$\|U\|\le\sqrt B$ and $\|V'\|_{\rm HS}\le\sqrt p$.
Every pairing containing a crossed pair is therefore
bounded by (3) in the absolute average, since each other
factor has modulus at most one.

If either remaining group is odd, all pairings were
crossed. Otherwise let $2i$ be the number of low slots.
The uncrossed sum is the product of the low and high
Pfaffians in their original orders with the sign of
that shuffle. The high factor is a Pfaffian $H_x(T)$
on rows of norm at most one in dimension $r$, with a
common skew contraction $T$. In a measurable orthonormal
basis $E$ of that subspace one uses $T=E^\dagger R\bar E$.
Use a fixed coordinate order in Gram–Schmidt to select
$E$. For zero high slots $H_x=1$.

Apply the low-slot sign representation to real and
imaginary parts separately. Take the high supremum
before removing $U$ from the conditioning. By (2) and
[the independent supremum estimate (2)](overlap_arbitrary_rows_dec12.md)
the uncrossed contribution is bounded by

$$
 \begin{aligned}
 C_l B^i\,\mathbb E
   \sup_{\|T\|\le1,\ T^T=-T}\left|
      p^{-1}\sum_{x\ \mathrm{copies}}\xi_x H_x(T)\right|
 &\le C_l B^i\left(\sqrt{1/p+2l/M}+d\right)\\
 &\le C_l B^l(M^{-1/2}+d).
 \end{aligned}                                                       \tag{4}
$$

The conditional fair-sign bound uses $\sqrt{(1+r)/p}$
pointwise in the exterior. We used $r\le 2lp/M$ before
taking the supremum in (2).
For (2) the one-sign cost is bounded by $C_l/p$
by the finite pairing expansion. The dependence of $R$
on all selected links is preserved inside the supremum.
Finally the deterministic spacing gives

$$
 B^l M^{-1/2}=d^{\alpha_l},\qquad
 \sqrt{B/M}\le B^l M^{-1/2},\qquad
 d\le M^{-1/2}.
$$

Sum (3) and (4) over the finitely many terms. This proves
(1). The same bound up to a factor two applies to complex
centered $G_x$ by splitting into real and imaginary parts.

The original weight $m^l$ remains. The bound does not allow
division by $m$ at the massless endpoint.

[Exact checks](check_overlap_frame_powers_dec13.py)
verify the gap arithmetic, all spectral assignments in
small degrees, and signed multilinear reconstruction.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
