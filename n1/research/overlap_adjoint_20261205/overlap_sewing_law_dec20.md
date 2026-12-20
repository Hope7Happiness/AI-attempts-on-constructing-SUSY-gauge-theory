# An exponential moment for the entire singular logarithm at translated thermal cuts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Keep the original normalized thermal adjoint law
$\mathbb P_m$ of [translated tests (1)–(6)](overlap_sewing_tests_dec20.md)
at **c07fc1efb4f212839eaa40ec03451a0f5a368076**.
In particular $0\le m\le1$, $N=32\cdot3^i$, $A=N^3$,
$V=N^4$, $\beta/\log N$ lies in a fixed compact positive
interval and $N$ is sufficiently large. Use
$$
    \tau=(\log\beta/\beta)^{1/4},\qquad H=A\tau^3,\qquad
    T=1+\log(A/H).
$$
For the half beginning at the time slice $y$ and its reflected
complement use $R,Z,K_{XY}$ of [trace cancellation (1)–(6)](overlap_sewing_trace_dec20.md)
at **a3cee61544f702b9dea73aaba31f8ab2b84550cf**.
Thus $K_{XY}=|\det(R Z^{-1})|^{1/2}
=p_m/\sqrt{p_{XX,m}p_{YY,m}}$, $p_m$ the positive
one-Majorana weight of the original thermal pair. Write
$$
 B_y=\sum_{j\ {\rm complex\ singular\ slots}}
                      |\log\sigma_j(R Z^{-1})|,\qquad
 \overline B=\frac1N\sum_{y\ {\rm time\ slices}}B_y .
$$
Only the finite part of the relative operator contributes.
Set $B_y=+\infty$ at a zero singular value. The masses
in $R$ and $p_m$ are the same. For every fixed
$0<\lambda<1/2$ we have
$$
 \boxed{\displaystyle
              \log\mathbb E_m e^{\lambda\overline B}
                                         \le C_\lambda H T .}       \tag{1}
$$
This controls the sum with absolute values **inside**
the singular list and the time average. In particular
$$
 \left|\log p_m-\frac1N\sum_{y\ {\rm time\ slices}}
          \tfrac12(\log p_{XX,m}+\log p_{YY,m})\right|
                                             \le\overline B/2 .
$$
The finite exceptional slices and the vacuum zeros are
null under $\mathbb P_m$. The argument below also gives
conditional estimates on the unsquared original density.

## 1. Both estimates at every test level

Use the auxiliary split and tests $L_X,L_Y$ of translated
tests §3. At a common auxiliary value $\xi$ restrict each
half by $L_X\le L$ for any real $L\ge1$. For every pair
of these halves and any independent pair drawn with the
same half probability on this restriction,
$$
 \boxed{\begin{aligned}
 \sum_{j\ {\rm complex\ singular\ slots}}
                       \log^+\sigma_j(R Z^{-1})&\le C L H,\\
                     \mathbb E K_{XY}&\ge e^{-C L H T} .
 \end{aligned}}                                                       \tag{2}
$$
Here $\log^+ x=\max(0,\log x)$ on positive arguments,
extended by zero at $x=0$.

Apply translated tests (5). Its symbol estimate suffices
since $A/\beta\le C H T^{-14}$ for large $\beta$.
In the proof of trace cancellation replace the upper
budgets $A,H$ by $L A,L H$ throughout. The actual
Fourier dimensions and shell counts are unchanged and
bounded above by the ones with $L A$ since $L\ge1$.
The quotient of the budgets, hence $J=\lceil C_2 T\rceil$,
is unchanged. In its §2 the trace-norm bound on
$(R Z^{-1})^\dagger R Z^{-1}-1$ becomes $C L H$ by
the Hilbert–Schmidt product and the trace tail there.
Use $2\log s\le s^2-1$ on $s>1$ for the first line.

For the second line the Fourier multiplier now used
in the test is $(1+|v|)^{1/8}$. The only use of its
positive exponent after (4) of trace cancellation is in
the weighted minor list. Take
$$
 \Lambda'=2(1+\sqrt{H/A}\,\Lambda^{1/2}),\qquad
 p=32+12\lceil\log_2(A/H)\rceil .
$$
Then $\|\Lambda'U_X\|_{\rm HS}^2\le C L H$ there by
trace duality and the two squared estimates. Moreover
$$
  \operatorname{Tr}(\Lambda')^{-p}
        \le C A\,2^{-p}(A/H)^8\le C H
$$
by rescaling frequency by $(A/H)^8$ and integrating
$(1+x^{1/16})^{-32}$. The analytic variable count still
satisfies the same bound. Every log cost in the proof
is therefore at most $C L H T$, including the class
count. No factor depends superlinearly on $L$.
This proves (2), including exact mixed zeros.

## 2. A conditional integral with the physical denominator

At one fixed cut use the open internal shifted gauge product
$\widehat w_X$, the split factors $F_\xi(X)$ and the
original Haar measure $dX$ of [mixture (2)–(3)](overlap_frequency_mixture_dec20.md)
at **0d2c5b89adaf78a1555d00d82bd4487c86ea3dd4**.
At each $\xi$ put
$$
   d\nu_\xi(X)=F_\xi(X)\widehat w_X\sqrt{p_{XX,m}}\,dX,\qquad
   Z_\xi=\iint K_{XY}\,d\nu_\xi(X)d\nu_\xi(Y).
$$
Thus $\int Z_\xi\,d\xi=e^{-6\beta V}Z_m$ exactly. On fibers
of positive $Z_\xi$ the conditional probability of the two
halves under $\mathbb P_m$ has density $K_{XY}/Z_\xi$
relative to $\nu_\xi\otimes\nu_\xi$. Both factors in the
split are nonnegative and the conditional measure occupies
only the positive $K_{XY}$ set. The **whole** product measure
on the fiber may also give weight to zeros.

For every integer $j\ge1$ use the second line of (2) with
the normalized restriction of $\nu_\xi$ to $L_X\le j$,
skipping empty restrictions. This yields
$$
               \nu_\xi(L_X\le j)\le e^{C j H T/2}\sqrt{Z_\xi} .
$$
Let $\alpha=C_1 H T$ with $C_1$ sufficiently large. On
$j-1<L_X\le j$ we have $L_X\ge j/2$, including $j=1$.
Since $H T\ge1$, geometric summation proves
$$
 \boxed{\displaystyle
       \left(\int e^{-\alpha L_X}\,d\nu_\xi(X)\right)^2
                                                 \le Z_\xi .}       \tag{3}
$$
In particular, for the full conditional probability,
$$
        \mathbb E_m[
         e^{-\log K_{XY}-\alpha(L_X+L_Y)}\mid \xi]\le1 .
$$
Cancellation takes place only on the positive set and
the resulting integral is bounded above by (3) on the
entire product space. Hence the sign of this inequality
continues to hold on fibers with zero sectors.

## 3. Entropy of arbitrary changes of law

Lift any probability $\rho$ of finite relative entropy
$D(\rho\mid\mathbb P_m)$ by the same conditional auxiliary
sampling given its links. The density ratio of the lifted
laws equals the original density ratio before any coordinates
are dropped. Writing $D_\rho=D(\rho\mid\mathbb P_m)$, we have
$$
 \frac1N\sum_{y\ {\rm time\ slices}}\mathbb E_{\rho,\xi}
             (L_X+L_Y)\le C(1+D_\rho/A).                            \tag{4}
$$
For $D_\rho\le A$ this is translated tests (4). Otherwise
apply that result to the probability
$(A/D_\rho)\rho+(1-A/D_\rho)\mathbb P_m$, whose entropy is
at most $A$ by convexity. The tests are nonnegative and
the same for both input laws, giving (4).

At each cut $B_y=2\sum_{j\ {\rm complex\ singular\ slots}}\log^+\sigma_j(R Z^{-1})-2\log K_{XY}$
on the positive set. Take $L=\max(L_X,L_Y)$ in the first
line of (2). After increasing $\alpha$ by $C H$, (3) gives
$$
        \mathbb E_{m,\xi}
                 \exp[B_y/2-\alpha(L_X+L_Y)]\le1 .
$$
Apply the entropy inequality of translated tests (1)
to the lifted laws, then average over $y$ using (4).
The negative part is integrable by (4), giving
$$
 \boxed{\displaystyle
     \mathbb E_\rho\overline B
             \le C H T+(2+C H T/A)D_\rho .}                        \tag{5}
$$
For a finite truncation $M$ choose $\rho$ with density
$e^{\lambda\min(M,\overline B)}$ divided by its expectation
under $\mathbb P_m$. Its log normalization is exactly
$\lambda\mathbb E_\rho\min(M,\overline B)-D_\rho$.
Since $H T/A=\tau^3 T\to0$, (5) bounds this by
$C_\lambda H T$ for each fixed $\lambda<1/2$ and all
sufficiently large $N$. Increase $M$ to prove (1).

## 4. Dependence between the halves

At each cut normalize $e^{-\alpha L_X}\nu_\xi$ to a
probability on each positive fiber. Its integral is
strictly positive there by the finite-slice property.
Write $\pi_\xi$ for this probability. By (3) the conditional
density of the original pair relative to
$\pi_\xi\otimes\pi_\xi$ is at most
$K_{XY} e^{\alpha(L_X+L_Y)}$.
For a changed law $\rho$ take the average over its own
$\xi$ distribution of the relative entropy of its
conditional pair with respect to this same product.
The chain rule for density ratios bounds this average by
$$
           D_\rho+\mathbb E_{\rho,\xi}
                      [\log K_{XY}+\alpha(L_X+L_Y)] .
$$
Indeed dropping the crossing coordinates cannot increase
entropy by conditional Jensen, and the change of marginal
density in $\xi$ contributes nonnegative entropy.
By (2) and (4) its mean over cuts is at most
$D_\rho+C H T(1+D_\rho/A)$. The same bound holds for
the conditional mutual information, the relative entropy
against the product of the two actual conditional marginals.
Subtracting the two marginal entropies against $\pi_\xi$
gives that quantity. This estimate concerns the dependence
left over after the shared gauge variables are given.
It does not change the physical density or assert independence.

The [exact checks](check_overlap_sewing_law_dec20.py)
test the conditional denominator including mixed zeros,
the two signs in (5), entropy under changes of marginal,
and the smaller Fourier exponent.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
