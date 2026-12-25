# Variation with a factorial for each occupied time

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [cuts (1)–(3)](overlap_tube_cuts_dec25.md),
blob **347dbb92829d7eb4eb520cd761241851356fc525**, and
[marks (1)–(3)](overlap_tube_marks_dec25.md) through
**b6b7d2a1fbd89bc194fb34202dc643465270b5ae**.
Keep their real data, periods, shift estimates and
$\alpha=(1+10^{-9})/3$. Take $1\le j<N$.
Use the onset of [division (2)](overlap_gram_division_dec25.md),
blob **2b7cb72a53c6974dfa4e8ec8715ca732257c0b6f**,
increased so that the right side there is at most one.
This is a single onset for the whole exterior polynomial.

## 1. Pair products

For a list $W$ of $m$ marks set
$$
       Q(W)=\prod_{\substack{t\\\mathrm{time\ sites}}}
                          (m(t)!)^\alpha .
$$
This quantity is one for the empty list.
On doubling, $Q(W_+)Q(W_-)=Q(W)^2$.
Thus the absolute normalized comparison reading
divided by $Q(W)$ satisfies cuts (1). To apply
that note take the bound $6n_j^3$ per slice,
without other restrictions. Field order for
the word $W$ only changes its phase.

The difference between the two normalized
readings in source order costs at most
$3^m 2^{-(N-j)}e^{C A_j}$, with $A_j$ of division §1.
Indeed the reading of any single color choice on the
two level-$j$ densities has operator norm at most
one by the canonical anticommutators. All letters
are read at that level. In particular there is
no loss in degree in the exponent $C A_j$.
For $m\ge1$ use $k^k\le e^k k!$ at $k=m(t)>0$.
By marks (1), on the lists occupying at least
$n_j/(32B)$ times the quotient is at most
$$
   e^{C_0 V_0}(C e^\alpha x_j^\varepsilon)^m+3^m
      \le\left(C' x_j^\varepsilon
                    e^{32B C_0 V_0/n_j}\right)^m .
$$
Here $B$ is the fixed buffer of cuts §2.
Apply that lemma to the quotient. Return once
to the original integral on the initial list,
using the same difference estimate. Hence with
fixed constants independent of $m,d,N,j$,
$$
 \boxed{\displaystyle
  0\le\mathcal I_j(W)\le M_j^m Q(W),\qquad
  M_j=C_1 x_j^\varepsilon \exp(C_2 V_0/n_j)\ge1 .}                  \tag{1}
$$
No spatial sign is changed. The left side is
positive in the non-strict sense on every history
before integration. Thus (1) bounds the integral
of any one choice of the colors as well. If
$m(t)$ individual lines include a repeat of a
whole line the signed reading vanishes, including
the case of excessive site multiplicity.

## 2. Arbitrary individual slots

Use $p$ site, spin and color coordinates of the
centered letter at level $j$ on the full history.
Let $T$ denote the unnormalized matrix element on
that history in cell units. Write $p(t)$ for their
time counts and put $\delta=\alpha/2$. Then
$$
 \boxed{\displaystyle
  \frac1{\mathcal Z}\int |T|\,d\mu
     \le (2\sqrt{M_j})^p
           \prod_{\substack{t\\\mathrm{time\ sites}}}(p(t)!)^\delta .} \tag{2}
$$
Indeed in [square (3)](overlap_division_square_dec24.md),
blob **d9abbdc1ba3f43b8fa719d4d302433128f12b480**,
choose for each slot its first spin partner and
use both choices. The original slot is among
them. For a sublist $A$ let $p_A(t)$ count
its slots at time $t$. Each paired scalar $b(A)$
is bounded by (1) at $m(t)=p_A(t)$ because the
real spin-blind row substitution uses a common
draw on both partners. For the complementary
list use
$$
               p_A(t)!\,(p(t)-p_A(t))!\le p(t)! .
$$
Take square roots and add over the $2^p$ sublists.
Both arguments include singular histories without
division by the empty coefficient. The integral is
over the original finest links and all gauge and
auxiliary draws, with any further normalized
sampling included. In particular the bound permits
a different scalar multiplier of modulus at most one
at every term, depending on all these draws.

For nonnegative radii of sum $R$ on a finite
list of individual slots, (2) bounds the sum of
variations at degree $p$ with their product radii by
$$
                    (2R\sqrt{M_j})^p/(p!)^{1-\delta}.              \tag{3}
$$
Indeed the sum of products of radii over subsets
is at most $R^p/p!$, and the product of factorials
is at most $p!$. This series converges at every
finite $R$. At $n_j\ge V_0$ the exponential in
$M_j$ is bounded by a constant. In these units the
remaining growth of $\sqrt{M_j}$ is at most
$C x_j^{\varepsilon/2}$. The scale conversion
for a physical field has not been included in (3).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
