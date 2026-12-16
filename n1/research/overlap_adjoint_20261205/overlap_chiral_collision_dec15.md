# Fixed momentum tests for separated chiral coefficients with unbounded contacts

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**b3da1888b995c2c71798c42c49218e4749b12270**.

## 1. What is measured

Use the original ordered coefficients in
[the position law (1)–(4)](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**
and [point pressure (1)](overlap_chiral_points_dec15.md)
**5c2c9c5bc4d9799a94ebcc4a0486613244929993**
at **47960801fc0a1409411b452b904c64fcb422e450**.
Keep the massless thermal half overlap, smooth collar,
positive Majorana exponent, one chosen Weyl chirality,
$N=32\cdot3^j$, $\beta/\log N$ in a compact positive
interval and the original vacuum normalization $Z_0$.
For order $d=2k\ge2$, $X=(X_1,\ldots,X_d)$ denotes
an ordered list of physical points on the unit
four-torus. On the grid, $B_X$ is the centered
coefficient with the individual point indicators.
For a test $F$ of all positions write

$$
 Z_N(F)=\frac{1}{Z_0}
   \sum_{X\ {\rm grid\ tuples}} F(X)\int B_X\,d\mu_\beta,\qquad
 Z_N(1)=\frac{d!}{Z_0}
      \int_{\substack{4k\ {\rm complex\ zero\ modes}\\
                       {\rm all\ of\ chosen\ chirality}}}
                            p_{\rm red}\,d\mu_\beta.                  \tag{1}
$$

Here $d\mu_\beta$ is the gauge weight and $p_{\rm red}$
is the product of square roots of the positive singular
values. The order is specified by the test. Equation (1)
is a finite positive measure with the original contacts.
For a product of profiles it is exactly the polarized
source, including the ordered factorial. No probabilities
conditioned on a charged sector replace it.

The following result applies to (1) itself and to any
positive multiple $\mu_N$ of (1) specified for testing.
It makes no choice of a physical field normalization.
In particular its bounds need no control of $\mu_N(1)$.
Let $\Delta$ be the union of the pairwise diagonals.
For labels $i<j$ use the squared chord distance

$$
 q_{ij}=\sum_{\ell\ {\rm axes}}
     (2-2\cos(2\pi(X_i-X_j)_\ell)),\qquad
 W_d=\prod_{i<j}q_{ij},\qquad M=\binom d2 .
$$

Thus $W_d$ is positive precisely off $\Delta$. For a
finite measure $\mu$ and tuple $p$ of integer frequency
vectors write $\widehat\mu(p)$ for its integral of
$e_p(X)=\exp(2\pi i\sum_{j\ {\rm labels}}p_j\cdot X_j)$.
For the frequency shift $h_{ij,\ell}$ put a positive
unit in axis $\ell$ of slot $i$, a negative unit in
the same axis of slot $j$ and zeros elsewhere. Use
the commuting differences

$$
 (L_{ij}b)(p)=
 \sum_{\ell\ {\rm axes}}
 [2b(p)-b(p+h_{ij,\ell})-b(p-h_{ij,\ell})].
$$

Multiplication by $q_{ij}$ acts by $L_{ij}$ exactly
at every cutoff. The same formula includes all
frequency aliases. Write $dX$ for product unit Haar
volume, with transform $\delta_{p,0}$.

## 2. Equivalence with a finite order of contact subtraction

Fix $c\ge0$. The following two statements are equivalent.

* For every smooth $F$ supported off $\Delta$,
  $\mu_N(F)\to c\int F\,dX$. In addition, there
  are distributions $U_N$ supported on $\Delta$
  and a fixed nonnegative integer $m$ with
  $|(\mu_N-U_N)(F)|\le C\|F\|_{C^m}$ for every smooth
  $F$. The norm is the maximum of all coordinate
  derivative suprema through order $m$ including
  order zero.
* For some fixed integer $r\ge1$, at every fixed
  integer frequency tuple $p$,

$$
 \boxed{\displaystyle
 \left(\prod_{i<j} L_{ij}^{\,r}\right)\widehat\mu_N(p)
  \longrightarrow c
       \left(\prod_{i<j} L_{ij}^{\,r}\right)\delta_{p,0}.}           \tag{2}
$$

In the first direction **every** $2r>m$ works.
In the reverse direction one can take $m=2rM+1$
and even arrange $(\mu_N-U_N)(F)\to c\int F\,dX$
for every smooth $F$. Here the distributions are
used to characterize growth. Their coefficients
need not be those of a local field prescription.

To prove the first implication, fix a smooth step
$\chi$ equal to zero through one and one from two
onward, valued in $[0,1]$. For $0<\rho<1/4$ set
$\chi_\rho=\prod_{i<j}\chi(q_{ij}/\rho^2)$. Then

$$
 \big\|W_d^r e_p(1-\chi_\rho)\big\|_{C^m}
                     \le C_{p,d,r,m}\rho^{2r-m}.                    \tag{3}
$$

Indeed telescope $1-\chi_\rho$ by pairs. In each
term a specified pair has $q_{ij}\le2\rho^2$.
There $q_{ij}^r$ differentiated $l\le m$ times
is bounded by $C\rho^{2r-l}$ because the chord
square vanishes quadratically. A differentiated
cutoff costs at most $C_l\rho^{-l}$ by the chain
rule since first derivatives of its chord square
are $O(\rho)$ on the transition. All remaining
uncut factors have bounded derivatives. This proves
(3) also at intersections of diagonals.

For each $N$, $\mu_N(W_d^r e_p\chi_\rho)$ equals
$(\mu_N-U_N)(W_d^r e_p\chi_\rho)$. Send $\rho$
to zero at fixed $N$ using finiteness of the measure,
vanishing of $W_d^r$ on $\Delta$ and (3) for the
distribution on the right. Thus the equality also
holds without the cutoff. By (3) the difference
between the two measure tests with and without the
cutoff is at most $C_{p,d,r,m}\rho^{2r-m}$ uniformly
in $N$. First take $N$ to infinity on the separated
test, then $\rho$ to zero. This proves (2).

Conversely (2) at $p=0$ alone bounds
$\mu_N(W_d^r)$ by positivity. All the tests in
(2) therefore imply

$$
                   W_d^r\,d\mu_N \longrightarrow c W_d^r\,dX
                     \quad\text{weakly}.                              \tag{4}
$$

Indeed trigonometric polynomials approximate every
continuous function uniformly. Divide a separated
test by $W_d^r$ and extend by zero to recover the
first assertion. To construct $U_N$, it remains
to divide general tests with a uniform error
estimate at all partial collisions.

## 3. Subtracting at a union of diagonals

Take $l=2rM$. For a pair $(i,j)$ let $T_{ij}F$
be the degree-$l$ Taylor polynomial in the displacement
of $X_j$ from $X_i$ at $X_j=X_i$, with all other
points fixed. Use the shortest coordinate displacements
and multiply by a smooth cutoff of $q_{ij}$ equal to
one through $1/4$ and zero from $1/2$ on. This
choice stays within a single displacement chart.
At larger distances set the polynomial with cutoff
equal to zero. At every tuple,

$$
 |F-T_{ij}F|\le C_{d,r}\|F\|_{C^{l+1}} q_{ij}^{(l+1)/2}.
$$

The constant may depend on $r$. For small chords
this is Taylor's integral remainder along the
displacement since its length is bounded by a
fixed multiple of the chord. Otherwise use the
bounded chart and the lower bound on the chord.
On the complement of $\Delta$ let
$\delta=\min_{i<j}q_{ij}$ and use

$$
 \omega_{ij}=
   \frac{q_{ij}^{-(rM+1)}}
        {\sum_{u<v\ {\rm label\ pairs}}q_{uv}^{-(rM+1)}},
 \qquad
 R F=F-\sum_{i<j\ {\rm label\ pairs}}\omega_{ij}T_{ij}F .
$$

Set $RF=0$ on $\Delta$. Since
$\omega_{ij}\le(\delta/q_{ij})^{rM+1}$,
$W_d^r\ge\delta^{rM}$, we have

$$
 \begin{aligned}
 |RF|&\le C_{d,r}\|F\|_{C^{l+1}}\delta^{rM+1}
             \sum_{i<j\ {\rm label\ pairs}}q_{ij}^{-1/2}\\
     &\le C'_{d,r}\|F\|_{C^{l+1}}\delta^{rM+1/2},\\
 |RF|/W_d^r&\le C'_{d,r}\|F\|_{C^{l+1}}\sqrt\delta .                 \tag{5}
 \end{aligned}
$$

Thus the quotient extends continuously by zero
even at a multiple collision. Apply (4) to that
quotient. Put

$$
      U_N(F)=\mu_N(F-RF)-c\int(F-RF)\,dX .
$$

This is a distribution of order at most $l$
supported on $\Delta$. Indeed $F-RF$ only uses
the values on $\Delta$ and derivatives there through
order $l$, with a sup bound by $C_{d,r}\|F\|_{C^l}$.
It is zero for any $F$ supported off $\Delta$.
Moreover

$$
 \begin{aligned}
 (\mu_N-U_N)(F)&=\mu_N(RF)+c\int(F-RF)\,dX
                           \longrightarrow c\int F\,dX,\\
 |(\mu_N-U_N)(F)|&\le
    C_{d,r}\,[\mu_N(W_d^r)+c]\,\|F\|_{C^{l+1}} .
 \end{aligned}
$$

One can symmetrize in the labels by averaging the
construction over permutations. In particular for
positive measures **a bounded single weighted mass**
for some $r$ suffices for the uniform finite-order
bound alone, taking $c=0$ in the construction.
Conversely (3) at $p=0$ gives such a bounded mass
from the uniform finite-order bound alone.

The order condition matters. At $d=2$ add to unit
product grid probability a positive mass $2^N$
uniform in the first site with second site displaced
one step along an axis. One may average over the
two signs of that step. Every separated smooth
test has the Haar limit. Yet the added term in the
weighted mass is $2^N(4\sin^2(\pi/N))^r\ge
2^N(16/N^2)^r$ for $N\ge2$, unbounded for every
fixed $r$. This example concerns measures only.
Exact coincident masses of arbitrary size instead
drop out of (2) identically.

## 4. Testing one field at all orders

Use the convention of
[the pair separation law (1)–(2)](chiral_bilinear_separation_law.md)
**8293366e08570ef85a84c8eb35f9a8f85281594c**.
Choose two fixed smooth nonnegative profiles $f,g$
positive on nonempty open sets with disjoint supports.
Write $A_N=Z_N(f\otimes g)/[(\int f)(\int g)]$
at order two, with unit torus volume in each integral.
It is strictly positive eventually by point pressure,
using one grid point in each of the two open sets.
For every $k\ge1$, (2) with $c=1$ for the ratio
$Z_N/A_N^k$ at order $2k$ is exactly

$$
 \lim_{N\to\infty}
 \frac{Z_N(W_{2k}^r e_p)}{A_N^k}
                =\int W_{2k}^r e_p\,dX
           \quad\text{at every fixed }p .                            \tag{6}
$$

The exponent $r$ may depend on $k$. Both numerator
and denominator use (1). The numerator carries
$(2k)!$ times the reduced-sector integral of the
conditional test divided by $Z_0$, while the
denominator uses $2^k$ times the $k$th power of
the corresponding order-two reduced integral
divided inside that power by $Z_0(\int f)(\int g)$. Any common nonzero scalar
per insertion cancels. Thus (6) compares orders
without assigning a value to that scalar.

For instance, $d=2,r=1$ and
$p=(n,-n)$ use the pair transform $b_N(n)=Z_N(e_p)$. With $e_\ell$ the integer unit vector
of axis $\ell$ the required combination is

$$
 \frac{8b_N(n)-\sum_{\ell\ {\rm axes}}
        [b_N(n+e_\ell)+b_N(n-e_\ell)]}{A_N}
 \longrightarrow
 8\mathbf1_{\{n=0\}}-\mathbf1_{\{n=\pm e_\ell\ {\rm for\ some}\ \ell\}} .
$$

In particular the zero-frequency test subtracts
the nearest frequencies **before** taking the
limit. A contact constant in $b_N$ cancels even
if it diverges.

In [Kai Xu, arXiv:2612.20720v1](https://arxiv.org/abs/2612.20720v1),
(1.1) and (1.2), $S$ is a chiral gluino bilinear
and $v=\langle S\rangle$ in a pure supersymmetric
vacuum. The separated factorization uses both
the chiral Ward identity and clustering. For
$SU(2)$ the two roots of the stated relation
$s^2-\xi=0$ are $v,-v$ when $\xi=v^2\ne0$.
The equal mixture gives

$$
 \tfrac12[v^{2k}+(-v)^{2k}]=v^{2k},\qquad
 \tfrac12[v^{2k+1}+(-v)^{2k+1}]=0 .
$$

On any geometry where separated constant even
limits are proposed, (6) at every order is
equivalent to their unit relative values with the
finite-order control of §2. More explicitly, if
the proposed common per-insertion factor is $z_N$
and $z_N^2 A_N\to v^2\ne0$, then on separated tests

$$
      z_N^{2k} Z_N(F)
           =(z_N^2 A_N)^k\,\frac{Z_N(F)}{A_N^k}.
$$

The nonzero pair limit together with (6) gives
$v^{2k}\int F\,dX$. Conversely these separated
limits with uniform finite-order bounds modulo
contacts give (6) by §2, dividing by the convergent
nonzero factors. No value of $z_N$ is inferred.

All odd coefficients vanish identically by the
untwisted index selection in the position law.
In particular multiplication alone on this
symmetry-preserving ensemble cannot yield the
one-point value $v\ne0$. Even agreement at every
even order cannot distinguish opposite pure phases
from the equal mixture. A thermal torus at fixed
physical size need not obey the proposed separated
factorization. A vacuum selection and a volume
limit require separate arguments. Even in a chosen
vacuum these numerical tests do not imply Xu's
single-charge local identity (3.6) between excited
states, or fix its collision prescription.

[Exact diagnostics](check_overlap_chiral_collision_dec15.py)
test Fourier shifts, contact cancellation, multiple
collisions, Taylor division and the ordered powers.
The existence of a common nonzero physical pair
limit and the interacting tests (6) are open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
