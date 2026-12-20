# High Fourier frequencies from the determinant lost at two interior cuts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Keep [frequency gauge §1](overlap_frequency_gauge_dec20.md)
and [frequency offsets (1)](overlap_frequency_offsets_dec20.md)
at **0d7684ceb0c5843385ce1dd1e10bf20cc196adc0**. Use the full
thermal probability $\mathbb E_{n,m}$, $0\le m\le1$, and an
interval $Y$ of length $2\le k\le n/2$. Suppress $m$ on the
boundary matrices $T_{Y,m},b_{Y,m},W_{Y,m}$, so $T$ below
includes the factor $\sqrt{1-m}$. The projection $P_j$ keeps
the frequencies of absolute value at most $j$ on the full
spectral boundary space.

For any integer $d\ge2$, if $k\ge2d+2$ partition $Y$ into its
two ends of length $d$ and the remaining middle. Otherwise
retain $Y$ as the single interval. Denote the pieces by $I$.
Define the following real quantity at finite slice costs,
with $C_0$ a sufficiently large absolute constant,
$$
 L(Y,d)=
       \log\frac{\prod_{I\ {\rm pieces}}|\det b_I|}{|\det b_Y|}
                 +C_0\sum_{I\ {\rm pieces}}\|W_I\|_1 .
$$
The estimate is
$$
 \boxed{\displaystyle
   L(Y,d)\ge0,\qquad
   \mathbb E_{n,m}\|(1-P_{\lceil C_1 d^4\rceil})W_Y\|_1
             \le\frac{C}{d}\,[A+\mathbb E_{n,m} L(Y,d)] .}          \tag{1}
$$
Here $C_1$ is a sufficiently large fixed constant. Large
inverse norms can occur. The cost in (1) uses their logarithms
with multiplicity.

## 1. Composition without a lower bound on the join

On the direct sum of the physical spaces of $I$ let
$\mathcal B,\mathcal T,\mathcal W$ be the direct sums of
$b_I,T_I,W_I$. By [interval observation (3)–(4)](overlap_interval_observation_dec20.md)
there are bounded factors $R,L$ with
$$
 \begin{aligned}
      T_Y^\dagger&=R\mathcal T^\dagger,\qquad
                  b_Y=\mathcal B+\mathcal T L\mathcal T^\dagger,\\
       \|R\|+\|L\|&\le C,\qquad
                    \|R_{\rm middle}\|\le C e^{-c d}.
 \end{aligned}                                                       \tag{2}
$$
The last inequality applies when there is a middle. Use the
single-interval factorization separately for each column of
$R$, with separation $d$ for the middle, zero for the ends.
The real correction uses (4) there with its two row factors.
The imaginary correction has middle factor
$\mathrm i(R^\dagger R-1)$. For the one-piece case take
$R=1,L=0$, treating the piece as an end.
The common rescaling of both rows introduces no inverse power
of $1-m$. At $m=1$ all responses vanish and the determinants
factor exactly.

Set $G=1+L\mathcal W$. Finite cycling and multiplication by
$b_Y$ give
$$
 \det G=\frac{\det b_Y}{\prod_{I\ {\rm pieces}}\det b_I},\quad
 b_Y^{-1}\mathcal T=\mathcal B^{-1}\mathcal T G^{-1},\quad
               W_Y=R\mathcal W G^{-1}R^\dagger .                    \tag{3}
$$
All finite-rank determinants and singular counts away from
one may be taken on a common finite space containing the
ranges of $G-1$ and its adjoint. The first identity and the
slab inverses give invertibility. By the singular-value
trace inequality as in [surface trace §2](overlap_surface_trace_dec20.md),
$$
      \sum_{\substack{v\ {\rm singular\ values\ of}\ G\\v>1}}
                     \log v
         \le \|L\mathcal W\|_1\le C_0
                          \sum_{I\ {\rm pieces}}\|W_I\|_1 .
$$
Hence $L(Y,d)$ bounds the sum of $\log(1/v)$ on $v<1$.
For any fixed $\epsilon>0$, $G^{-1}$ is a sum of an operator
of norm at most $e^{\epsilon d}$ and one of rank at most
$L(Y,d)/(\epsilon d)$. We will take $\epsilon<c/2$ in (2).

## 2. The short pieces

For each end $I$ of length at most $2d+1$, $b_I^{-1}$ is
a sum of an operator of norm at most $e^{C_2 d^4}$ and one of
rank $r_I$ satisfying
$$
                         \mathbb E_{n,m}r_I\le C A/d .              \tag{4}
$$
For $d\le N$ this rank bound holds pointwise. On each spatial
slice remove the modes below $d^{-4}$ of the adjoint Laplacian
on the positive time spin. The heat comparison of
[slabs §2](overlap_cut_slabs_dec19.md) at time $d^4$ bounds
their number by
$$
 C\left(1+2\sum_{\substack{s\ge1\\\mathrm{positive\
                                      spatial\ frequencies}}}
              e^{-8d^4 s^2/N^2}\right)^3
                       \le C(1+A/d^6).
$$
This uses $e^{-1}$ as the lower heat weight for the removed
modes and an integral bound for the decreasing Gaussian.
As in that proof impose the vanishing of these projections
on the corresponding slices of $H_I^j v$ for every Wilson
power $0\le j\le2|I|$ of the Dirichlet Wilson matrix. The
codimension is at most $C d^2(1+A/d^6)\le C A/d$ because
$d\le N$. On the resulting subspace use
[link (4)–(5)](overlap_cut_observation_dec19.md) in order.
The inverse of the spatial Laplacian on the surviving range
costs at most $d^4$ per slice. This gives the unscaled
$F_I$ lower form bound $e^{-C d(1+\log d)}$ there. The
imaginary part of $b_I$ for $m\le1/2$, and the bound
$\sigma_{\min}(b_I)\ge2m$ for $m>1/2$, give (4) by min–max.

For $d>N$, frequency offsets (1) gives
$\mathbb E_{n,m} S_I\le C d^2$. When $S_I\le d^4$ use
link (3) with this length and the same imaginary part or
positive mass bound to obtain the claimed norm on all slots.
Otherwise charge the entire rank $12A|I|$. The probability
of this alternative is at most $C/d^2$ by Markov, proving (4).

## 3. Only the output is projected

For the first factor of (3) after applying $1-P_j$, the
middle piece contributes trace norm at most
$C e^{-cd}\|W_{\rm middle}\|_1$. For an end with physical
inclusion $i_I$, use the identity
$$
       (1-P_j)R_I W_I
           =(1-P_j)T_Y^\dagger i_I b_I^{-1} T_I .                    \tag{5}
$$
In particular no assertion that $P_j$ commutes with $R_I$
is needed. By [mixed (4)](overlap_cut_mixed_dec19.md),
each output Fourier coefficient of $T_Y^\dagger$ has
operator norm at most $C e^{-c'|v|}$ at frequency $v$.
Its output dimension is at most $C A$, independently of
the length of $Y$. Summing squared Hilbert–Schmidt norms gives
$$
       \|(1-P_j)T_Y^\dagger\|_{\rm HS}\le C\sqrt A e^{-c'j},
                  \qquad \|T_I\|_{\rm HS}\le C\sqrt A .
$$
The same Fourier estimate gives the second bound by summing
all frequencies. Use (4) in (5), retaining a trace norm
$C A\exp(C_2 d^4-c' j)$ and discarding rank at most $r_I$.

Now take $j=\lceil C_1 d^4\rceil$. First remove the large
part of $G^{-1}$ in (3), then the two end remainders just
bounded. The trace norm of the retained product is at most
$$
              C e^{-c''d}(A+\|W_{\rm middle}\|_1)
$$
for fixed sufficiently large $C_1$ and the indicated small
$\epsilon$, omitting the middle term if absent. The removed
rank is at most $L(Y,d)/(\epsilon d)+\sum_{I\ {\rm ends}} r_I$.
Since $(1-P_j)W_Y$ is a contraction, its trace norm is bounded
by this rank plus the retained trace norm. Indeed each of
the first removed-rank many singular values is at most one,
and the remaining list is bounded term by term by the
retained list by rank interlacing. Taking expectations using
(4) and frequency offsets (1) proves (1).

The [exact checks](check_overlap_frequency_trim_dec20.py)
cover the inverse order, a near-singular join, unequal pieces,
Fourier output on the left of the connecting map, rank costs
and the dyadic exponent.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
