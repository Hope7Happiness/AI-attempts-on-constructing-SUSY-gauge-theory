# The exact order of a uniform bound after contact subtraction

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. Distance to a coincidence

Keep [the ordered measure and differences §§1–4](overlap_chiral_collision_dec15.md)
**2707f9c1a667840613584bb2a4e78e625a6f18bc**.
This argument applies to the positive measure $Z_N$
there, to its positive scalar multiples and more generally
to any sequence of finite positive measures $\mu_N$ on
$d\ge2$ copies of the unit four-torus, with $d$ fixed.
For a tuple $X=(X_1,\ldots,X_d)$ use

$$
 q_{ij}=\sum_{\ell\ {\rm axes}}
      (2-2\cos(2\pi(X_i-X_j)_\ell)),\qquad
 \delta=\min_{i<j}q_{ij},\qquad \Delta=\{\delta=0\}.
$$

Thus $\sqrt\delta$ is the shortest chord between two
labels and $\Delta$ is the union of the pair diagonals.
For a nonnegative integer $m$, $\|F\|_{C^m}$ is the
maximum of all coordinate derivative suprema through
order $m$ including the function itself.

**At the same order $m$ the following are equivalent.**

1. There is a uniform $C$ with
   $|\mu_N(F)|\le C\|F\|_{C^m}$ on smooth tests supported
   off $\Delta$.
2. The following quantity is bounded independently of $N$,

$$
             \boxed{\displaystyle
              \int_{\Delta^c}\delta^{m/2}\,d\mu_N .}                 \tag{1}
$$

3. There exist distributions $U_N$ supported on $\Delta$
   with $|(\mu_N-U_N)(F)|\le C'\|F\|_{C^m}$ on **all**
   smooth tests, with $C'$ uniform.

At $m=0$ the moment in (1) counts the mass strictly off
$\Delta$. The contacts in assertion 3 may have order
at most $m-1$ for $m\ge1$ and zero for $m=0$. Their
coefficients need not be uniformly bounded.

In addition, assume convergence on all smooth separated
tests to $c\,dX$, where $dX$ is product unit Haar volume
and $c\ge0$. Then one can choose contacts of order at
most $m$ giving convergence to $c\,dX$ on all smooth
tests, **with the same uniform bound order $m$**.

## 2. Necessity at the endpoint

Assertion 3 implies 1 by support. To derive 2 from 1 take
a smooth nondecreasing step $\chi$, zero through one,
one from two onward, and set

$$
 \chi_\rho=\prod_{i<j}\chi(q_{ij}/\rho^2),\qquad
 \rho_j=2^{-j}/4\quad(j\ge0).
$$

The difference $\chi_{\rho/2}-\chi_\rho$ is nonnegative,
supported where $\rho^2/4\le\delta\le2\rho^2$. Each
derivative of order $l$ has magnitude at most
$C_{l,d}\rho^{-l}$. Indeed first derivatives of $q_{ij}$
on a transition are bounded by $C\rho$, higher ones
by fixed constants, so each differentiated step obeys
this bound and the product rule preserves it.
For every integer $J\ge0$ the nonnegative test

$$
 F_J=\chi_{\rho_0}+
        \sum_{\substack{0\le j\le J\\{\rm dyadic\ shells}}}
                  \rho_j^m(\chi_{\rho_{j+1}}-\chi_{\rho_j})
$$

is supported off $\Delta$ and has uniformly bounded
$C^m$ norm. At any positive $\delta$ the ratio of the
largest to the smallest active shell radius is at most
$\sqrt8$. This controls overlap even at a multiple
collision. For each $X\notin\Delta$ the unweighted
partition telescopes to one in the limit. On each active
shell $\rho_j^m\ge(\delta/2)^{m/2}$, and
$1\ge(\delta/16)^{m/2}$ since $\delta\le16$.
Consequently $F_J$ increases to a function at least
$(\delta/16)^{m/2}$ off $\Delta$. Apply assertion 1
and monotone convergence. The argument requires
positivity of $\mu_N$.

## 3. Explicit contacts and convergence

For $l\ge0$ use $T_{ij}^{l}F$, the degree-$l$ Taylor
polynomial in the shortest displacement of $X_j$ from
$X_i$ based at $X_j=X_i$, other arguments fixed.
Multiply by a smooth cutoff of $q_{ij}$ equal to one
through $1/4$ and zero from $1/2$ on. Use zero beyond
its chart. This is smooth since no coordinate
displacement reaches a half period on the cutoff support.
For $l=-1$ take zero. Off $\Delta$ put

$$
 \omega_{ij}=
     \frac{q_{ij}^{-(m+1)}}{\sum_{u<v\ {\rm label\ pairs}}q_{uv}^{-(m+1)}},
 \qquad
 R_lF=F-\sum_{i<j\ {\rm label\ pairs}}\omega_{ij}T_{ij}^{l}F .
$$

Set $R_lF=0$ on $\Delta$. For $l=m-1,m$ the following
bounds hold off $\Delta$,

$$
 \begin{aligned}
 |R_lF|&\le C_{d,m}\|F\|_{C^m}\delta^{m/2},\\
 |R_mF|&\le C_{d,m}\|F\|_{C^{m+1}}\delta^{(m+1)/2}.
 \end{aligned}                                                       \tag{2}
$$

Indeed, within the inner chart the displacement has
length at most $\sqrt{q_{ij}}/4$, by the chord lower
bound on each half period. Taylor's integral remainder
after degree $m-1$ is bounded by
$C\|F\|_{C^m}q_{ij}^{m/2}$, and the degree-$m$ term
has the same bound. For $m=0$ use the sup norm directly.
The degree-$m$ remainder also has the bound
$C\|F\|_{C^{m+1}}q_{ij}^{(m+1)/2}$. Outside the inner
chart these estimates follow by bounded displacements
and $q_{ij}\ge1/4$. For $0\le a\le m+1$ one has

$$
       \omega_{ij} q_{ij}^a
          \le (\delta/q_{ij})^{m+1}q_{ij}^a\le\delta^a .
$$

Sum the weighted remainders to get (2). With
$U_N(F)=\mu_N(F-R_{m-1}F)$, (1) now gives assertion 3.
Only jets on $\Delta$ through degree $m-1$ enter,
with the measure on $\Delta$ itself included. For
$m=0$ only that measure enters. For every fixed $N$
finiteness suffices for this to define a distribution.

For convergence choose instead

$$
 U_N(F)=\mu_N(F-R_mF)-c\int(F-R_mF)\,dX .
$$

This uses jets through order $m$. The first estimate
in (2) bounds $(\mu_N-U_N)(F)$ uniformly by a constant
times $\|F\|_{C^m}$. On the smooth separated function
$\chi_\rho R_mF$ the assumed limit holds. The discarded
integrals against either measure are bounded by

$$
 C_{d,m}\rho\|F\|_{C^{m+1}}
   \int_{\Delta^c}\delta^{m/2}\,(d\mu_N+c\,dX)
$$

by the second estimate. Let $\rho$ decrease to zero after
taking the separated limit. This proves convergence of
$(\mu_N-U_N)(F)$ to $c\int F\,dX$ at the asserted
uniform order. The construction commutes with common
translations and may be averaged over label permutations
for symmetric measures.

## 4. Sharpness for the fixed momentum criterion

Write $M=\binom d2$ and $W_d=\prod_{i<j}q_{ij}$ as
in the fixed momentum criterion. At fixed integer
$r\ge1$ even the zero-frequency bound
$\sup_N\mu_N(W_d^r)<\infty$ implies (1) at $m=2rM$ since

$$
                    \delta^{rM}\le W_d^r .
$$

All the frequency limits of that criterion give the
separated limit by weak convergence of the positive
weighted measures. Thus $m=2rM$ suffices also for
convergence after contact subtraction, removing one
derivative from the previous sufficient order.

This exponent cannot be reduced for general positive
grid measures even with all those limits. On the grid
of side $N=32\cdot3^j$ with $N>2d$, take the tuple
of consecutive points $0,1/N,\ldots,(d-1)/N$ along
one axis and average over translations and permutations
with unit total mass. Multiply by $N^{2rM-1/2}$ and
add unit product grid probability. Each pair in the
added term has chord between $4/N$ and $2\pi(d-1)/N$.
Its $W_d^r$ integral is at most
$(2\pi(d-1))^{2rM} N^{-1/2}$, so every weighted Fourier
limit is unchanged. But at $m=2rM-1$ the added term in
(1) is at least $4^{2rM-1}\sqrt N$. This example tests
the general positive-measure implication only. For
the interacting lattice the actual moment (1) in
physical units remains to be bounded.

[Exact diagnostics](check_overlap_contact_order_dec15.py)
test the shell argument, Taylor estimates on simultaneous
collisions and the endpoint powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
