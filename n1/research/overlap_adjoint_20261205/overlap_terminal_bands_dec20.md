# Which singular values of a reflected interval reach its ends?

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **87320ba54574b4c4839029e4572e9a985be551aa**.

Use [the thermal coordinates §1](overlap_frequency_gauge_dec20.md),
[the doubled sign (1)–(3)](overlap_cut_observation_dec19.md) and
[the local Wilson bound (1)–(3)](plaquette_low_mode_count.md)
at **a60b277b5633f3b91a446cb3b95a9957216342c3**.
Keep the original adjoint, the positive Majorana power, the full
[gauge support](gauge_weight.md), periodic spatial spin and
antiperiodic time. The operator on each double is
$D=(1+\Gamma\,\mathrm{sign}(H))/2$ with $\Gamma=\mathrm{chir}$,
$H$ the Hermitian Wilson matrix, and $D_m=m+(1-m)D$ at
$0\le m\le1$.

## 1. A local count with the two end factors

Take an admitted interval $I$ of $2\le d\le N$ time slices on
spatial side $N$, $A=N^3$. Suppress $I,m$ on the operators
$$
 T=\sqrt{1-m}\,T_I,\quad b=(1+m)\Gamma+(1-m)(K_I+\mathrm i F_I),
 \quad \operatorname{Im}b=TT^\dagger,\quad
 \mathcal B=\begin{pmatrix}0&b\\b^\dagger&0\end{pmatrix},
 \quad \mathcal T=\operatorname{diag}(T,T).
$$
Here $T_I$ is the integrated resolvent row in the doubled sign,
$K_I,F_I$ its two sign blocks. Thus $\|\mathcal B\|\le2$ and
$\|\mathcal T\|\le1$. For a subinterval $J$ write $E(J)$ for
the sum of $1-\operatorname{Tr}U_f/2$ over its internal faces.
For $1/d\le u\le1$ take the left and right end intervals
$J_-,J_+$ of common length $l=\min(d,\lceil C_0/u\rceil)$,
where $C_0$ is a sufficiently large absolute constant. Then
$$
 \boxed{\begin{aligned}
 \#\{|\lambda(\mathcal B)|\le u\}
    &\le C[A d u^4+E(I)],\\
 \|\mathbf1_{[-u,u]}(\mathcal B)\mathcal T\|_{\rm HS}^2
    &\le C[A u^4+u E(J_-)+u E(J_+)] .
 \end{aligned}}                                                     \tag{1}
$$
All slots have their complex multiplicity, including zeros.
The second line is independent of $d$ except in the two end sets
and the lower endpoint of the range.

For the first line the two copies of each singular value of $b$
are the singular values of $2D_m$ on the time double, by
[the massive compression §1](overlap_surface_trace_dec20.md).
They dominate the massless ones slotwise by the overlap circle.
In the heat proof of the local Wilson bound replace the scalar
shift $N^{-2}$ by $d^{-2}$. Indeed the four periods are
$N,N,N,2d$, so each one-dimensional factor is at most
$d^{-1}+\sqrt{\pi/(8v)}$ at heat time $v$. The whole diagonal
times $e^{-v/d^2}$ is bounded by $Cv^{-2}$. The site potential
there has squared sum at most $C E(I)$ by bounded incidence
and identity crossings. The same heat splitting therefore costs
$C[A d(u^4+d^{-4})+E(I)]$. This also gives the first bound
for all $u\ge1/d$, including $u>1$. The input from the
[November gap, lines 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216)
is used before the heat estimate.

For $v=(v_1,v_2)$ the exact imaginary part gives
$$
 \|\mathcal T^\dagger v\|^2
  \le\|v_1\|\,\|b^\dagger v_1\|+\|v_2\|\,\|b v_2\|
  \le\|v\|\,\|\mathcal B v\| .                                     \tag{2}
$$
This proves the second line if $l=d$, by the first and $du\le C_0+1$.
For longer intervals a sharp spectral projection need not be local.
We use a polynomial before passing to the shorter interval.

## 2. Localization of the counting argument

Choose the largest positive odd integer $n\le1/u$. On $|x|\le2$
put
$$
 p_u(x)=\left[\frac{\sin(n\arcsin(x/4))}{n x/4}\right]^4 ,
 \qquad p_u(0)=1 .
$$
It is an even polynomial of degree $4(n-1)$. The sum of the
moduli of its coefficients is at most $C^n$ by expanding
the odd sine polynomial with even powers of the cosine.
Since $1/(3u)\le n\le1/u$, the elementary sine bounds give
$$
 |p_u(x)|\ge c\quad (|x|\le u),\qquad
 |p_u(x)|\le C(1+|x|/u)^{-4}\quad (|x|\le2).
$$
For the first inequality $n|\arcsin(x/4)|\le1/2$ suffices.

Consider the input columns at the left end of $\mathcal T$,
on both spectral components and both copies. Denote this
restriction by $\mathcal T_-$ and use a subscript $J$ on the
operators for $J=J_-$. With $i$ the inclusion of the two copies
on $J$ into those on $I$, we have
$$
   \|p_u(\mathcal B)\mathcal T_-
           -i p_u(\mathcal B_J)\mathcal T_{J,-}\|_{\rm HS}
                         \le C\sqrt A\,e^{-c l}.                    \tag{3}
$$
Here and below end columns use the same coordinates on their
common end. To verify (3) use the depth $j=0,\ldots,d-1$
from the left on each leg of the reflected Wilson matrix.
For $a>0$ small, conjugating its resolvent at $\mathrm i t$
by $e^{\pm a j}$ costs a bound $C(1+t^2)^{-1/2}$. Indeed
the conjugated stencil changes by at most $2(e^a-1)$
and the gap is $1/\sqrt2$. Comparing with the unconjugated
resolvent costs $C a/(1+t^2)$ by the resolvent identity.
Integrating this difference for the sign and using the
square integral for the end row gives
$$
 \|e^{a j}\mathcal B_J e^{-a j}\|\le C,\qquad
 \|e^{a j}\mathcal T_{J,-}\|_{\rm HS}\le C\sqrt A .
$$
The second estimate sums over $O(A)$ input fiber coordinates
inside the integral $dt/\pi$. These bounds hold also on $I$.

In the fundamental Wilson resolvent comparison the defect
$H_{II}i-iH_{JJ}$ has uniformly bounded norm and input only
on the last slice of $J$ on its two legs. The same inclusion
notation is used on the Wilson copies before taking blocks.
Multiplying on its right by the short resolvent and $e^{-a j}$
therefore costs $Ce^{-a(l-1)}(1+t^2)^{-1/2}$.
The other resolvent gives a second decaying factor in $t$.
Consequently
$$
 \|(\mathcal B i-i\mathcal B_J)e^{-a j}\|\le Ce^{-a l},\qquad
 \|\mathcal T_- - i\mathcal T_{J,-}\|_{\rm HS}\le C\sqrt A e^{-a l}.
$$
For the adjoint blocks in $\mathcal B$ use the same sign
comparison on the two legs and the fixed coefficients
$1,-\mathrm i$ instead of $1,\mathrm i$. The chirality
terms intertwine exactly. Telescoping each power now gives
$C^{n+1}\sqrt A e^{-a l}$ after increasing $C$ to include
the coefficients. Choose $C_0$ so the exponential absorbs
$C^{n+1}$ with rate left over. This proves (3).
Measuring $j$ from the right gives the second end comparison.

On the short interval use eigenvectors in (2). At heights
$\le u$ their total contribution to
$\|p_u(\mathcal B_J)\mathcal T_{J,-}\|_{\rm HS}^2$
is at most $C u[A l u^4+E(J)]$. At heights
$2^{h-1}u<|\lambda|\le2^h u$ for integers $h\ge1$, it is at most
$$
        C 2^{-8h}\,2^h u\, [A l (2^h u)^4+E(J)] .
$$
Here $l\ge1/u$ and $l\le(C_0+1)/u$. Both series converge,
giving $C[A u^4+uE(J)]$ in all. Insert (3) and use
$e^{-2cl}\le C u^4$. The orthogonal end inputs add in squared
Hilbert–Schmidt norm. The lower bound on $p_u$ proves (1).

## 3. A finite rank and a trace norm at the original mass

Take $1\ll\beta\le N$, $\tau=\beta^{-1/8}$ and
$d=\lceil\tau^{-5}\rceil$. For the dyadic list
$u_h=2^h\tau^2\le1$ with $h\ge0$ define $J_\pm(u_h)$ as in (1).
Use the cost
$$
  L_I=A+\tau^{-3}\left[E(I)+
      \sum_{\substack{h\ge0,\ u_h\le1\\\mathrm{dyadic\ bands}}}
                     (E(J_-(u_h))+E(J_+(u_h)))\right].
$$
Use the full-measure finite slice costs of the doubled sign.
Thus $b$ is invertible also at $m=0$. The block with lower
row and upper column in $\mathcal T^\dagger\mathcal B^{-1}\mathcal T$
is the contraction $W_{I,m}=T^\dagger b^{-1}T$.
At the **same mass** put
$$
 f_\tau(x)=\frac{x}{x^2+\tau^2}
           +\frac{\tau^2 x}{(x^2+\tau^2)^2}.
$$
Then
$$
 \boxed{\displaystyle
  \mathcal T^\dagger[\mathcal B^{-1}-f_\tau(\mathcal B)]\mathcal T
               =R+S,\qquad \operatorname{rank}R+\|S\|_1
                               \le C\tau^3 L_I .}                   \tag{4}
$$
Here $\|\cdot\|_1$ denotes trace norm. Include all slots
$|\lambda|\le\tau^2$ in $R$, paying their count
$C[A d\tau^8+E(I)]$ by (1). The exact residual for $x\ne0$ is
$\tau^4/[x(x^2+\tau^2)^2]$. For $u_h<|\lambda|\le2u_h$
its compression has trace norm at most
$$
 C\min(1,(\tau/u_h)^4)
       [A u_h^3+E(J_-(u_{h+1}))+E(J_+(u_{h+1}))] .
$$
This follows by factoring the spectral projection on both
sides and using (1) at $2u_h\le1$. The bands with lower
endpoint below $\tau$ and those above it each cost at most
$C A\tau^3$ in the first term by geometric summation.
After the last complete band the height exceeds $1/2$ and
$\|\mathcal T\|_{\rm HS}^2\le C A$, giving $C A\tau^4$.
Summing the second terms proves (4). No gap is needed on a
mixed physical configuration.

## 4. Dependence on the links near one end

For two admitted intervals with the same length and frames
use a prime on the second. For the left end let $j$ again
measure depth from the left. There is a small fixed $c>0$ with
$$
 \boxed{\begin{aligned}
 &\|\mathcal T_-^\dagger f_\tau(\mathcal B)\mathcal T_-
       -(\mathcal T'_- )^\dagger f_\tau(\mathcal B')\mathcal T'_-\|_{\rm HS}\\
 &\hspace{35mm}\le C\tau^{-1}
                   \|e^{-c\tau j}(H_{II}-H_{I'I'})\|_{\rm HS}.
 \end{aligned}}                                                      \tag{5}
$$
For the right end measure depth from the right.

In fact for $S=e^{c\tau j}$, comparison of Wilson resolvents
as in §2 gives
$$
 \begin{aligned}
 \|S^{-1}(\mathcal B-\mathcal B')\|_{\rm HS}
       +\|\mathcal T_- - \mathcal T'_-\|_{\rm HS}
      &\le C\|S^{-1}(H_{II}-H_{I'I'})\|_{\rm HS},\\
 \|S^{\pm1}\mathcal B S^{\mp1}-\mathcal B\|
       +\|(S-1)\mathcal T_-\|&\le C c\tau .
 \end{aligned}                                                       \tag{6}
$$
For the first term insert $SS^{-1}$ just before the Wilson
difference, with weight $S^{-1}$ on the left of the first
resolvent. For the end row use the opposite order, with
the weight to the right of the Wilson difference and
$S$ on the resolvent of the end input. The two weighted
Hilbert–Schmidt norms of the stencil difference agree by
Hermiticity. Square integration of the row in $t$ suffices.
The last term uses $S=1$ at the input end and the conjugated
resolvent difference. Both sign blocks and their adjoints
are covered as in (3).

For $R_z=(\mathcal B-z)^{-1}$ and $z=\pm\mathrm i\tau$,
$\|R_z\|\le1/\tau$ and $\|\mathcal B R_z\|\le1$.
By (2), $\|\mathcal T_-^\dagger R_z\|\le\tau^{-1/2}$.
Moreover, for $p=1,2$,
$$
     \|\mathcal T_-^\dagger R_z^p S\|
                   +\|S R_z^p\mathcal T_-\|
                                      \le C\tau^{1/2-p}.            \tag{7}
$$
For $p=1$ in the second term, write the conjugated resolvent
as $[1+R_z(S\mathcal B S^{-1}-\mathcal B)]^{-1}R_z$
and use $S\mathcal T_-=\mathcal T_-+(S-1)\mathcal T_-$.
Take adjoints for the first and insert one more conjugated
resolvent for $p=2$. All Neumann bounds follow from (6) at
small fixed $c$.

The partial fractions of $f_\tau$ use $R_z$ with coefficient
$1/2$ for either sign and $R_{\mathrm i\tau}^2-R_{-\mathrm i\tau}^2$
with coefficient $\tau/(4\mathrm i)$. For each power first
subtract the rows at the two ends of the product, keeping
the inverse of its own field next to each unchanged row.
The middle difference between these two rows is a sum of
terms
$$
  \mathcal T_-^\dagger R_z^{p_1} S\,
               S^{-1}(\mathcal B'-\mathcal B)
                  (R'_z)^{p_2}\mathcal T'_- ,
            \qquad p_1,p_2\ge1,\qquad p_1+p_2=p+1 .
$$
It costs $C\tau^{-p}$ times the right-hand norm of (6).
The two row differences cost $C\tau^{1/2-p}$ times that
norm by (7). Including the partial-fraction coefficients
proves (5).

The [exact checks](check_overlap_terminal_bands_dec20.py) test
the two imaginary parts, the filter, the order of the
resolvents, the rank and trace sums and both length scales.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
