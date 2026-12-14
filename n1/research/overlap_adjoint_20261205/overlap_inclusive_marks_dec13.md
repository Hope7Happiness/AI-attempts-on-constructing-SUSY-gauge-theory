# Inclusive ordered marks for the joint physical overlap source

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. One law, no restriction on additional marks

Use the thermal half overlap $D$, $Q$, $P=Q^T Q$,
mass polynomial $p(M)$ and $Z_s=\int p_s\,d\mu_\beta$,
$p_s=p(s1)$, of [joint contact §§1–3](overlap_joint_contact_dec13.md)
**a12142651cb00a9047d38adf5149cf9e5c763b5d**.
Keep periodic links and spatial spin, antiperiodic time,
the smooth collar, original positive exponent and auxiliary
division, $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in
a compact positive interval. Use $k$ sites on the grid of
ternary width $b\le N/32$, hence $4l=12k$ tested rows
and $l\le3V/b^4$. Take fixed $0<\epsilon<4$,
$l\le K\le N^{4-\epsilon}/4$, $\eta=\beta^{-1/220}$.

Use the [calibrated mass (1)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556** with
$V m_0^2\le C$ and $1\le Z_{m_0}/Z_0\le2$.
In the probability $p_{m_0}\,d\mu_\beta/Z_{m_0}$ order
the $3V$ squared quartet singular values $v_i$ increasingly,
and mark independently conditional on the links with
probabilities $m_0^2(1-v_i)/(v_i+m_0^2(1-v_i))$.
Let $S$ be the set of marks and $J=|S|$.
Use the **inclusive** probabilities

$$
    a_{i,j}=\Pr(\{i,\ldots,i+j-1\}\subseteq S).
$$

No threshold or exact count is imposed. This is a
different event from [two ordered events (1)](overlap_two_ordered_events_dec13.md)
**a05b3ec9bc40f537f29699b7626f3e79619a7873**.

Uniformly for $0\le s\le m_0/2$, $x\ge0$ and all large $N$,

$$
 \boxed{\begin{aligned}
 0&\le\frac1{Z_0}\int [p(s1+xP)-p_s]\,d\mu_\beta\\
 &\le 2\sum_{\substack{1\le j\le l\\{\rm marked\ quartets}}}
    \binom lj\left(\frac{x(x+2s)}{m_0^2}\right)^j
    \left[C_\epsilon j\eta\,a_{1,j}
      +\min\left(a_{K+1,j},
                  \frac{(4/3)^{j+1}}{\binom{K+j}{j}}\right)\right].
 \end{aligned}}                                                       \tag{1}
$$

The proof retains the events $J>j$ and uses no higher
moments of the calibrated count. The extra $2sx$
is needed before the massless limit.

## 2. Positive mass and singular pairs

For $s>0$ set $D_s=D+s(1-D)$, $L_s=(1-D)D_s^{-1}$,
$q_i=s^2(1-v_i)/(v_i+s^2(1-v_i))$ and $t=x(x+2s)/s^2$.
Every exact zero of $D$ has $q_i=1$.
The mass determinant of [exterior marks (1)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
and rectangular interchange give

$$
  \frac{p(s1+xP)}{p_s}=|\det[Q(1+xL_s)Q^T]|^{1/2}.
$$

Here the determinant is taken on the entire compressed
matrix. The normal operator $1+x L_s=D_{s+x}D_s^{-1}$
has singular values $\sqrt{1+t q_i}$ four times each
by the circle and the thermal quartet law. For any
normal matrix $A$ the determinant of $QAQ^T$ in
modulus is at most $\det(Q|A|Q^T)$, where
$|A|=(A^\dagger A)^{1/2}$. In fact sandwich a unitary
polar factor between $|A|^{1/2}$ on each side. The
determinant is a scalar product between a maximal wedge
and its unitary image, bounded by the squared wedge norm.

Split each quartet into two orthogonal charge pairs
in the full space. This uses the antiunitary with
square minus one commuting with $D^\dagger D$ and
the real spin-independent row projection as in
[consecutive marks §2](overlap_consecutive_marks_dec13.md)
**797f02f5e6892ae68f61860e22e739eb0ddeefce**.
At zero and unit singular values one need not split into
opposite chiralities. Choose successive unit vectors
and their antiunitary images in each remaining invariant
orthogonal complement. The dimension is a multiple of
four on each full eigenspace. Fix this choice over
translations of the test at fixed field.

For pair projections $\Pi_i$, $1\le i\le6V$, and
nonnegative pair weights $d_i$, the continuous positive
square root of $\det(Q(\sum_{i\ {\rm pairs}}d_i\Pi_i)Q^T)$
is a mixture of products over $2l$ distinct pairs.
Indeed with positive weights it is affine in each
separate weight. Relative to the identity-weight value
of that argument and with the others fixed positive,
the increment after positive congruence has rank at
most two and paired eigenvalues. Thus the determinant
ratio is the square of a single affine factor positive
for all positive settings. Continuity and homogeneity
give the multiaffine polynomial of degree $2l$.
Evaluation on indicators of subsets of that size gives
nonnegative coefficients, summing to one by coisometry.
Differentiation at all ones gives inclusion probability
$\operatorname{Tr}(\Pi_i Q^TQ)/2$.

Use $d_{2i-1}=d_{2i}=\sqrt{1+t q_i}$. Within a selected
list of $2l$ pairs in order group adjacent entries two
at a time. Each product costs at most the **square of
the first entry**. Those first entries are from distinct
quartets since their pair labels differ by at least two.
Thus each list costs a product of $l$ factors $1+t q_i$
with distinct quartet indices. In particular no repeated
power of a single small singular value is needed.

Write $\overline P_b$ for the projection of the entire
grid averaged over origins with signed seams. Use
$X_b=\operatorname{Tr}_{4K}\overline P_b/(12(N/b)^4)$
of [ordered pressure §§2–3](overlap_ordered_pressure_dec13.md)
**b30da85504cc1ef6536556dc39f2144760a0b0b0**,
where the trace sums the leading $4K$ eigenvalues.
The averaged expected number of selected pairs from
the first $K$ quartets is at most $6kX_b$ by the
inclusion formula and the translation count there.
For any list with $r$ such pairs, at most
$r\binom{l-1}{j-1}$ of the size-$j$ products from
the grouped list use one of these quartets. Every
other product is bounded by $q_{K+1}\cdots q_{K+j}$.
Consequently averaging the test over origins, denoted
by angle brackets, gives

$$
 \left\langle\frac{p(s1+xP)}{p_s}-1\right\rangle
 \le \sum_{\substack{1\le j\le l\\{\rm quartet\ products}}}
 \binom lj t^j \left(
      2j X_b\prod_{\substack{1\le i\le j\\{\rm first\ quartets}}}q_i
       +\prod_{\substack{K<i\le K+j\\{\rm later\ quartets}}}q_i\right).
                                                                         \tag{2}
$$

Nonnegativity of the left side holds even without
averaging by mass coefficient positivity.

## 3. Paying the first set and summing every other mark

For a specified set $I$ of $j$ quartet positions,
conditional expansion of the full mass polynomial gives,
at $r=s/m_0$,

$$
 p_s t^j \prod_{i\in I}q_i
  =p_{m_0}\left(\frac{x(x+2s)}{m_0^2}\right)^j
        \mathbb E\!\left[\mathbf1_{\{I\subseteq S\}}
                    r^{2(J-j)}\mid U\right] .                       \tag{3}
$$

Only terms with $J\ge j$ occur. This is a polynomial
identity after cancellation, valid also at $s=0$ with
$0^0=1$. It includes sectors of positive index and
all additional zero quartets. Since the gauge integral
is unchanged by signed translations we can integrate
(2) with the same event probabilities in (3).

First take $I=\{1,\ldots,j\}$. Given $J=n\ge j$
every set of $j$ specified positions has probability
at most that for $I$. To verify it at fixed field,
exchange a lower label outside the set with a higher
one inside. Terms containing both are unchanged and
the difference for a single exchange has sign given by
$(1-v_i)v_k-v_i(1-v_k)=v_k-v_i\ge0$ for $i<k$.
It follows by summing over all size-$j$ sets that
$\Pr(I\subseteq S\mid J=n)\ge\binom nj/\binom{3V}j$
whenever the conditioning has positive probability.

In the [coefficient law (1)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
given $J=n$ up to $j_{\rm f}(1/2)$, the free mean
quartet count at mass $1/2$, ordered pressure §3
gives $\|X_b\|_{L^{r_b}}\le C_\epsilon\eta$ at
$r_b=\lceil V\eta/b\rceil$. The conditional density
on further requiring $I\subseteq S$ is bounded by
$\binom{3V}j$ relative to this law. Hölder thus costs
at most $\binom{3V}j^{1/r_b}$, uniformly bounded since

$$
 \frac{j\log(3V)}{r_b}
 \le 3^{1/4}(j/V)^{3/4}\log(3V)/\eta\longrightarrow0
$$

by $j\le3V/b^4$ and $j\le N^{4-\epsilon}/4$.
This part of the first expectation with $X_b$ inserted
is at most $C_\epsilon\eta\,a_{1,j}$ since $r\le1$.

For the remaining counts use $0\le X_b\le1$.
Coefficient laws §2 gives $j_{\rm f}(1/2)\ge cV$,
$Z_1/Z_0\le e^{CV}$ and, at mass $m_0$, probability
at least $3/4$ of at least $d V$ quartets in
$[d,1-d]$ for a small fixed $d>0$. Hence

$$
 \Pr(J>j_{\rm f}(1/2))\le m_0^{2cV}e^{CV},\qquad
        a_{1,j}\ge(3/4)(d m_0^2)^j .
$$

The first bound follows by setting the remaining
mass factors equal to one in the coefficient sum.
The second follows by conditional independence since
$j\le dV$ eventually. As $m_0\le C/\sqrt V$ and
$j=o(V)$ uniformly, the first quantity is at most
$\eta a_{1,j}$ eventually, however small $m_0$ is.

For $I=\{K+1,\ldots,K+j\}$ success given $J=n$ has
probability at most $\binom nj/\binom{K+j}j$. Indeed
each subset of the first $K+j$ labels has probability
at least this success probability, by the same exchange.
The number of included subsets is at most $\binom nj$.
For $r\le1/2$,

$$
 r^{2(n-j)}\binom nj
   \le\sum_{\substack{a\ge0\\{\rm additional\ marks}}}
                      4^{-a}\binom{a+j}j=(4/3)^{j+1}.
$$

The identity follows by differentiating the geometric
series $j$ times. The alternative bound is $a_{K+1,j}$
itself upon averaging. Use $Z_{m_0}/Z_0\le2$ in
(2)–(3), absorbing the first numerical factors into
$C_\epsilon$. Continuity at $s=0$ concludes (1).

## 4. Fixed physical resolution

Take $b=N/32$, $x=x_b$, $K=\lfloor N^{4-\epsilon}/4\rfloor$
and $u=m_0/x_b$. At fixed $l$ the sufficient conditions

$$
   \inf_{N\ {\rm large}}K u^2>0,\qquad
   \eta\,a_{1,j}\le C_j u^{2j}\quad(1\le j\le l)
$$

give (2) of joint contact at every $0\le s\le m_0/2$,
since $x(x+2s)/m_0^2\le(1+u)/u^2$, $u\le C/N$,
$\binom{K+j}j^{-1}\le j! K^{-j}$ and $Z_s/Z_0\le2$.
This controls the full joint exterior with its original
mixed contacts, arbitrary terminal weights in terminal
contact units, all calibrated fine tags and the independent
auxiliary Gaussian. If $Ku^2\to\infty$ and
$\eta a_{1,j}/u^{2j}\to0$ for each $j$, the integrated
mass insertion excess in (1) tends to zero in $Z_0$ units.
This last conclusion concerns the scalar excess.
Neither probability condition is proved for the actual
continuum family.

[Exact checks](check_overlap_inclusive_marks_dec13.py)
test the compression, distinct quartet selection,
conditional exchanges, forced sectors and count weights.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
