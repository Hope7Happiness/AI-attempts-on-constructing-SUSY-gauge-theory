# Closing the recursion over all deleted singular ranks in the massless integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use [slabs (1)–(3)](overlap_cut_slabs_dec19.md) and
[the circle estimate (4)](overlap_cut_circle_dec19.md) at
**e1461a4cab078d1ad35e20a86fd45ed65aa87a11**. The
[boundary identities (1)](overlap_cut_mixed_dec19.md)
include the distinct scalar checks at
**a0b90fa4235c4ffd7dfc7a7de51f677ab7d759c0**.
Use the same gauge collar, original oriented adjoint
Majorana law and $Z_0$. In this note $V=N^4$, $N=32\cdot3^i$,
$T=\log N$ and $\beta/T$ belongs to a compact positive
interval. For $0\le r\le12V$ take the original singular
product $p^{[r]}$ after deleting the $r$ smallest complex
slots as in [the two-cut integral §1](overlap_cut_integral_dec19.md).

## 1. All ranks

For the positive root $a=(\sqrt5-1)/2$ of $a^2+a=1$,
$$
 \boxed{\displaystyle
  A_r=\log\frac{\int p^{[r]}\,d\mu_\beta}{Z_0}
       \ \le\ C\left[N^{4-a}T^2+ V^a r^{1-a}T^{1+a}\right] .}       \tag{1}
$$
This holds simultaneously for all ranks at sufficiently
large $N$. In particular at fixed rank the exponent on $N$
in the first term is strictly less than $7/2$. No input
pressure expansion beyond the gauge integral
$\int d\mu_\beta\le e^{C V}Z_0$ of two-cut §3 is used.
That integral and $0\le p_0\le p^{[r]}\le1$ give the
initial bounds $0\le A_r\le C_0 V$.

## 2. One inequality from a choice of slab width

Use any allowed $l=N/(2s)$ with $l\ge C_1 T$, any integer
$C_5 T\le j\le J$ in slab (3), and any integer
$1\le h\le12V-r$. Then
$$
 \boxed{\displaystyle
 e^{A_r}\le e^{-VT}
      +\exp\left\{C_6 T\left[\frac{Vj}{l}
                                   +r l+h+N^3\right]\right\}
      +\exp\{A_{r+h}-c j h/2\}.}                                     \tag{2}
$$
Indeed first discard the spatial exception of slabs §2 at
the indicated cost. On $n_D(e^{-cj})\le r+h$, use the
second inequality of slab (3) and $w_{\rm crossing}
\le\exp(C s\beta N^3)$. Group by the $2s$ nonnegative
integers $h_X$ in that note, whose sum is at most $r+h$
by the first inequality. For each fixed list the integral
of the product of internal weights and square roots of
reflected Pfaffians is bounded by
$$
 \begin{aligned}
  \prod_{X\ \mathrm{slabs}}
        \int_{\mathcal D(h_X)} w_Y\sqrt{p_{YY}}\,dY
       &\le Z_0
         \exp\left[C\left(2sN^3j+
                   \sum_{X\ \mathrm{slabs}}h_X\right)T\right].
 \end{aligned}
$$
Here $\mathcal D(k)$ uses the individual spatial exception
bound and $h_Y\le k$. The estimate follows by taking the
$2s$-th root of circle (4) in each factor. The reflected
even variables have the same Haar measure and internal
weight in their own coordinates. There are at most
$(12V+1)^{2s}$ lists. Their log cost, and that of the crossing
faces, are absorbed since $2s=N/l$.
On the remaining event the next $h$ slots after $r$ each
have singular value at most $e^{-c j}$. The pointwise
inequality $p^{[r]}\le e^{-c jh/2}p^{[r+h]}$ is valid also
at zero and gives the last term of (2).

## 3. Descending induction

Put $p=1-a=a^2$, so $1/a=1+a$, $1/p=2+a$ and $a/p=1+a$.
Take large fixed constants $K,M$ to be chosen below. Define
$$
           x_r=M\max\{T N^{-a},\,T^a (r/V)^p\}.
$$
We prove $A_r\le K V T x_r$ by descending induction.
If $x=x_r\ge1$, use the initial bound. Otherwise $r/V\le x$,
$Vx\to\infty$ uniformly in this case, and
$h=\lceil Vx\rceil\le2Vx$ gives $r+h\le3Vx<12V$.
Then $x_{r+h}\le 3^p M T^a x^p$, since the first branch
$x\le x^p$ and $M,T\ge1$.
Thus the induction hypothesis gives
$$
                A_{r+h}\le 3^p K M V T^{1+a} x^p.
$$
Choose a fixed $C_7$ large enough that $c C_7/2\ge3^p$ and put
$$
          j=\left\lceil C_7 K M T^{1+a} x^{-a}\right\rceil .
$$
This makes the last term of (2) at most one, since
$1-a=p$. Also $C_5 T\le j\le C_{K,M} T N^{a^2}\le J$
eventually, using $x\ge M T N^{-a}$.

Choose $L\ge1$ fixed, and take $l$ the largest ternary
power at most
$$
              l_0=L M T^{1+a} x^{-(1+a)} .
$$
For $L M^{-a}\le1/32$ we have $l_0\le N/32$ by
$a(1+a)=1$. Thus $l$ divides $N$ with even quotient,
$l_0/3<l\le l_0$, and $l\ge C_1 T$ eventually. The two
competing terms of (2) satisfy
$$
 \frac{V j}l\le \frac{6 C_7 K}L V x,\qquad
 \frac{r l}V\le
    \left(\frac{x}{M T^a}\right)^{1/p} L M T^{1+a}x^{-(1+a)}
                   = L M^{1-1/p}x .
$$
Also $h+N^3\le3 Vx$ eventually. Take
$K\ge\max(1,C_0,24C_6)$, then $L\ge24 C_6 C_7$,
then $M\ge1$ sufficiently large to meet the slab constraint
and $C_6 L M^{1-1/p}\le K/8$. The middle exponent in (2)
is at most $K V T x/2$. The two remaining terms together
are at most two, absorbed since $VTx\to\infty$.
This completes the induction and proves (1).

## 4. Actual massless consequences

For the complete physical terminal list, including its ordered
noise contacts, the proof of [two-cut (4)](overlap_cut_integral_dec19.md)
now gives
$$
  \log\frac{\int\sup |I|\,d\mu_\beta}{Z_0}
                \le C N^{4-a}(\log N)^2.                             \tag{3}
$$
The supremum includes all unit terminal rows at fixed resolution,
all sites of the original transported trees, and bounded fine
spectators of modulus at most one. This includes the top word
and the terms on vacuum-null fields. For an individual list of
$2k$ fine rows multiply $e^{A_{2k}}$ by the product of their
pointwise norm bounds. No absolute inverse of a propagator is used.

For a further direct tail consequence at fixed $r$ and
any integer $h\ge1$ with $r+h\le12V$, at level $e^{-t}$
with $t>0$ we have
$$
 \frac1{Z_0}\int_{\{n_D(e^{-t})\ge r+h\}}
       p^{[r]}\,d\mu_\beta
 \le\exp\left\{C\left[N^{4-a}T^2+
            V^a(r+h)^{1-a}T^{1+a}\right]-t h/2\right\}.              \tag{4}
$$
This is the last comparison in (2) with the full induction
bound. For example for $0<\theta<1$ fixed and $t=N^\theta$,
one may take $h=\lceil C' V(T^{1+a}/t)^{1/a}\rceil$
with large fixed $C'$. Then the exponent is at most $-th/4$
eventually: the ratio of the first positive cost to $th$
is bounded by a constant times
$N^{-a(1-\theta)}T^{2-(1+a)/a}$ and the other ratio by
$C''(C')^{-a}$. All kernel and index multiplicities are
included. The estimate is not uniform control of the source
ratio by a constant, or an inverse-moment bound in a
physical $1/N$ window. C14 and C18 remain open at full scope.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
