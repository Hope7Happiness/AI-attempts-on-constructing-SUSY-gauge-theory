# Absolute terminal counts in homogeneous overlap coefficients below volume powers

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. Counting marks on the original projected rows

Use [the full mark law (1)–(8)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**,
[the exterior calculation (5)–(8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**,
[the homogeneous coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
and [the volume rank estimate (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**.

Take $N=32b$, $b=3^i$, $V=N^4$, $\eta=\beta^{-1/220}$,
$\beta/\log N$ in a fixed compact positive interval.
Keep the positive-exponent thermal adjoint half overlap
$D$, periodic gauge and spatial spin, antiperiodic time
spin and the original gauge collar $d\mu_\beta$.
Let $P_{b,x}=Q_{b,x}^TQ_{b,x}$ use the original
transported rows at fine origin $x$ and set $Q_b=Q_{b,0}$.
Their complex rank is $r=12\cdot32^4$, with $R=r/2$ and
$x_b=2/(b+1)$. At terminal and complementary masses
$x_b s,x_b t$ let $H_b(s,t)$ be the integrated polynomial,
$A,B$ the respective nonnegative monomial degrees,
$S=A+B$ even and $A\le R$. Write $\mathbb P_{s,t}$
for the normalized joint law, with expectation
$\mathbb E_{s,t}$. On the diagonal its gauge marginal
is $\mathbb P_m$ at mass $m=x_b t$,
$Z_m=H_b(t,t)$. All supported counts are used with
their true weights, including contributions from fields
where the zero-mass Pfaffian vanishes.

For every fixed $0<\epsilon<4$ put
$K=\lfloor N^{4-\epsilon}/2\rfloor$. Uniformly in
$0<m\le1$, on every supported count,

$$
 \boxed{\displaystyle
    \mathbb E_{t,t}[A\mid S=h]
                 \le C_{\epsilon,r}\eta\ \mathbf1_{\{h>0\}}
                   \qquad(0\le h\le K).}                            \tag{1}
$$

This bounds the **number** of terminal marks. For
comparison the [previous count estimate (1)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**
gave $C_r\eta(\log\beta)^4 h$ or the rank bound $R$.

For $h=2j>0$ the gauge marginal conditional on the
count is the homogeneous coefficient probability
$\mathbb P^{(j)}$ with density $p_{2j}/P_{2j}$ against
$d\mu_\beta$. Here $p_{2j}$ is the coefficient of
$m^{2j}$ in $p_m=\operatorname{Pf}(C D_m)$ for the
original charge $C$ and $D_m=D+m(1-D)$, and $P_{2j}$
is its integral. The count derivative at the given
field is exactly

$$
       \mathbb E_{t,t}[A\mid S=2j,U]
                   =2j\operatorname{Tr}(A_j P_{b,0}),
            \qquad 0\le4j A_j\le1,\quad\operatorname{Tr}(4j A_j)=4j .
$$

Indeed $A_j$ of exterior (8) is obtained by assigning
to each four-dimensional quartet projection its inclusion
probability among the $j$ selected quartets, then dividing
by $4j$. This representation includes every exact kernel.
Set the matrix to zero on any coefficient null set.
It is covariant under the signed fine translations,
independently of the choice of terminal origin.
The homogeneous coefficient law is translation invariant.
A change of variables by the translation in the pairing
therefore gives

$$
 \begin{aligned}
   \mathbb E_{t,t}[A\mid S=2j]
    &=\tfrac12\mathbb E^{(j)}
               \operatorname{Tr}(4j A_j\overline P_b)\\
    &\le\tfrac12\mathbb E^{(j)}
                          \operatorname{Tr}_{4j}\overline P_b ,
    \qquad
    \overline P_b=\frac1V\sum_{x\ {\rm fine\ origins}}P_{b,x}.
 \end{aligned}                                                       \tag{2}
$$

Each output sign cancels in the projection. The trace
on the right adds the leading $4j$ eigenvalues.
Here $j\le j_{\rm f}(1/2)$ eventually since that free
count is at least $cV$ by the intermediate band of the
coefficient proof. Also $4j=2h\le N^{4-\epsilon}$.
The first moment of (1) in the volume rank estimate
gives (1) here. The zero count is immediate.

More generally, if $\Pi$ is any signed-translation
covariant orthogonal projection of rank at most
$N^{4-\epsilon}$, the identical calculation at a
**fixed** origin gives

$$
   \mathbb E\|Q_b\Pi\|_{\rm HS}^2
       =\mathbb E\operatorname{Tr}(\Pi\overline P_b)
       \le C_{\epsilon,r}\eta .                                     \tag{3}
$$

The squared Hilbert–Schmidt norm is the trace of the
matrix times its adjoint. Equation (3) holds in
$\mathbb P_m$ for $0\le m\le1$ and every
$\mathbb P^{(j)}$ through $j_{\rm f}(1/2)$.
One may set a spectral projection to zero on a rank
exception, retaining all degeneracies elsewhere.
The fixed-origin top law need not be translation
invariant and is not used in (2) or (3).

## 2. Arbitrary mixtures, all factorial orders and positive tilts

Let $\mathbb P$ be **any** mixture of the homogeneous
conditional laws just used, including counts above
$K$. Put

$$
        e=C_{\epsilon,r}\eta\,\mathbb P(0<S\le K)
                                   +R\,\mathbb P(S>K).
$$

Then $\mathbb E A\le e$. In particular for every
$1\le l\le R$,

$$
       \mathbb E\binom Al\le\frac{\binom Rl}R\,e ,
       \qquad
       \mathbb P(A\ge l)\le e/l .                                   \tag{4}
$$

Use $\binom Al/A=\binom{A-1}{l-1}/l$ for $A>0$.
If $y\ge1$, the tilted law has density
$y^A/\mathbb E y^A$. Its mean of $A$ is at most
$y^R e$. Moreover

$$
 \begin{aligned}
       0\le\mathbb E y^A-1&\le (y^R-1)e/R,\\
    \mathbb E\left|y^A/\mathbb E y^A-1\right|
                                &\le2(y^R-1)e/R .                    \tag{5}
 \end{aligned}
$$

Use the chord on $[0,R]$ of $x\mapsto y^x$ and triangle
inequality. Thus (5) bounds the change of every bounded
unit test, including arbitrary gauge and count events.
For the homogeneous law it compares the full law at
$(yt,t)$ with the one at $(t,t)$ and the first left
side is $H_b(yt,t)/Z_{x_b t}-1$.

For example whenever $\mathbb E S\le N^{4-2\epsilon}$,
the tail in $e$ is at most $C N^{-\epsilon}$ by Markov.
Consequently for $1\le y\le\eta^{-\theta/R}$,
$0<\theta<1$, the tilted terminal mean and variation
mass in (5) are at most $C_{\epsilon,r}\eta^{1-\theta}$.
This allows a growing count budget at the **same**
terminal accuracy for all these mixtures.

## 3. An unconditional mass range and the integrated response

Let $0<\alpha<4$ be fixed and now take $\epsilon=\alpha$.
Write $L=\log(Z_{x_b}/Z_0)$. For $0<t\le1$,

$$
  \mathbb P_{t,t}(S>K)\le e^L t^{K+1},\qquad
                  L\le C_r V\beta^{-221/220}.                       \tag{6}
$$

The first estimate compares the positive monomials
with their weights at $t=1$, using $Z_{x_b t}\ge Z_0$.
The second is susceptibility (3), from the actual
homogeneous pressure estimate. Hence for all large $N$,

$$
 \boxed{\displaystyle
      \mathbb E_{t,t} A\le C_{\alpha,r}\eta
             \qquad
        0<t\le \exp(-N^\alpha/\beta) .}                             \tag{7}
$$

In fact $(K+1)N^\alpha/\beta\ge V/(2\beta)$, so the
tail in (6) is at most $\exp(-V/(4\beta))$ eventually.
All the mixture conclusions above hold on this range.
No mean-count hypothesis and no lower bound on $t$
are required.

For $y\ge1$ use the original ray integral
$I(y)=\int_0^{1/y}\mathbb E_{yt,t} A\,dt/t$.
Take the physical homogeneous calibration $u$ of
[the calibrated sea (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**,
so that $\mathbb E_{u,u}S=1$, $Z_{x_bu}\le2 Z_0$
and $u\le C/N$ for large $N$. We obtain for any
fixed $0<\epsilon<4$ and $K$ of §1,

$$
 \boxed{\displaystyle
 I(y)\le C_{\epsilon,r} y^R\eta\,[1+\log(1/u)]
                          +\frac{R L}{K+1}.}                        \tag{8}
$$

Indeed at each $S=h\le K$ the tilt in (1) costs at
most $y^R$. For the tail one may instead compare
the full probabilities by
$\mathbb P_{yt,t}(S>K)\le y^R\mathbb P_{t,t}(S>K)$,
but this is avoidable. Work directly in the tilted
mixture, using

$$
 \begin{aligned}
 \mathbb E_{yt,t} A
   &\le C_{\epsilon,r} y^R\eta\,\mathbb P_{yt,t}(S>0)
                                 +R\,\mathbb P_{yt,t}(S>K),\\
 \int_0^{1/y}\mathbb P_{yt,t}(S>K)\,\frac{dt}t
   &\le\frac{\log(H_b(1,1/y)/Z_0)}{K+1}\le\frac{L}{K+1}.
 \end{aligned}
$$

The latter uses the logarithmic derivative with respect
to $t$ along the ray, equal to the mean of $S$.
For $0<t\le u/y$ the positive-degree mass relative to
$Z_0$ is at most $(yt/u)^2$ by evenness and calibration.
For $u/y\le t\le1/y$ simply bound the probability by one.
This gives (8). The second term is at most
$C_r N^\epsilon\beta^{-221/220}$ for every fixed positive
$\epsilon<4$.

At the calibration (4) improves the logarithmic factors
in [the factorial tests (2)–(3)](overlap_factorial_test_dec13.md)
**07e3017d2422e4beeb811f6c749926c4b64f39fa**. It supplies no factor
$u^l$ for a pure terminal degree $l$. A uniform estimate as
$y$ increases without bound, the massless top in units
of $Z_0$, and an upper count of order $N^{4-\epsilon}$
at a fixed positive physical mass remain open.

[Exact checks](check_overlap_absolute_counts_dec13.py)
test the marked trace factor, mixtures, conditional
tilting, the calibration and logarithmic integral bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
