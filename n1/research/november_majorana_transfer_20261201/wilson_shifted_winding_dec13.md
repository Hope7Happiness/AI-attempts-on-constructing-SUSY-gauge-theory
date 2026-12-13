# Exponential spin comparison up to a shifted Wilson mass

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2d52866867a67410928b43a1cee60bc93e99553d**.

## 1. Full vacuum law

Keep [the Wilson normalization §1](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**
on the periodic gauge torus of integer side $N$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. For any of the sixteen Majorana spin
signs $\eta$, write

$$
 p_\eta=\operatorname{Pf}(-CD_W^\eta(m))/\operatorname{Pf}(C),
 \qquad Z_\eta=\int p_\eta\,d\mu_{\rm g},\qquad
            d\mu_{\rm g}=e^{-S_W/g^2}\,dU
$$

with product probability Haar $dU$ and original charge
matrix $C$. The physical law uses periodic space and
antiperiodic time. Fix $0<c<1/320$. Take real
$|m|\le1/2592$ with $b=m+c g^2>0$ and put $q=(1+b)^{-N}$.
For every sufficiently large $N$ the $Z_\eta$ are
positive. If $N^3 q\le1/1000$, then for every pair
$\eta,\xi$,

$$
 \boxed{\displaystyle
 \frac{\int|p_\eta-p_\xi|\,d\mu_{\rm g}}{Z_\xi}
        \le 384 N^3 q,\qquad
 \int\left|\frac{p_\eta}{Z_\eta}
          -\frac{p_\xi}{Z_\xi}\right|d\mu_{\rm g}
        \le 1152 N^3 q .}                                           \tag{1}
$$

In particular arbitrary bounded gauge spectators are
allowed. The bound has no additive exceptional probability.
At $m=0$ the exponent is $N\log(1+c g^2)$. At positive
mass it exceeds the free exponent $N\log(1+m)$.

## 2. Single-axis Laurent polynomial

Use the [covariant edge theorem (1)](wilson_covariant_edge_dec13.md)
**be16e92015dd5c80f91023adca936f9ce0fb6647**.
On its common good event $G$, in fact the same lower
bound $K>c g^2$ holds with **arbitrary unit complex seam
phases** if $G$ is defined by all the free-boundary box
bounds proved there. Indeed each box omits crossing
edges, and phases on a cut are removable on a box.
Use this box event throughout. The proof of that
theorem bounds $\mathbb P_{|J|}(G^c)$ by
$\varepsilon=N^4 e^{-b_c/g^4}$ simultaneously in
the sense of a common bound for all the indicated
polynomial laws. It also applies to $J=1$ so $G$
has positive Haar volume. On $G$ the original spin
Pfaffians are real and strictly positive by continuation
from positive large mass with
$\operatorname{Re}D_W^\eta(m)\ge b1$.
The leading coefficient is positive since there are
$6N^4$ skew pairs. For the complete signed integral
the angular and box inputs give

$$
   Z_\eta\ge(1-2\varepsilon)\int |p_\eta|\,d\mu_{\rm g}>0 .           \tag{2}
$$

Fix a field in $G$. To compare a single sign, insert
a nonzero complex number $w$ at one seam of the full
Wilson matrix in the corresponding direction, and
$w^{-1}$ on the reverse hop. All other signs stay real.
Write $D(w)$ for the resulting Dirac matrix with
$w=1,-1$ the two desired choices. The auxiliary
calculation uses its determinant only. There is no
Majorana Pfaffian prescription at general $w$.

Each of the two seam coefficients has rank at most
$6N^3$ by the spin projections of rank two and three
adjoint colors. Expansion by columns shows that
$\det D(w)$ is a Laurent polynomial of degree at most
$6N^3$ in either direction. In fact

$$
          \det D(w)=\det D(w^{-1}) .
$$

Transposition exchanges the two hops and
$\gamma_i^T C=-C\gamma_i$ exchanges their spin
projections. Adjoint color matrices are real
orthogonal. Thus $D(w)^T C=C D(w^{-1})$.

Write $w=e^{s+\mathrm i\phi}$ for real $s,\phi$.
By a diagonal similarity along the selected direction
one may distribute the positive modulus uniformly
as $e^{s/N}$ and $e^{-s/N}$ in the two orientations
while keeping the unitary seam phase. For example
the ratios of consecutive diagonal entries can all
be chosen $e^{s/N}$ off the seam, with their product
around the cycle one. The change to the single
selected hopping pair in the Wilson stencil has norm
at most

$$
    \max(|e^{s/N}-1|,|e^{-s/N}-1|)=e^{|s|/N}-1
$$

because the two spin projections are orthogonal
and commute with transport. The unperturbed Dirac
matrix has Hermitian part at least $b1$. Hence
$\det D(w)$ has no zero in $q<|w|<1/q$.

If the actual Laurent degree is $l>0$, multiply by
$w^l$ to obtain a degree-$2l$ polynomial with nonzero
constant coefficient. Its roots occur in reciprocal
pairs. Choosing the $l$ roots $z_j$ with $|z_j|\le q$
and absorbing a constant $A$ gives

$$
       \det D(w)=A
         \prod_{j=1\ {\rm root\ pairs}}^l(1-z_j w)(1-z_j/w).
$$

The formula also holds for $l=0$. At the real signs
the original positive Pfaffians are the square roots
of the determinant, since
$\operatorname{Pf}(C)^2=\det C$. Thus the log of their
ratio has absolute value at most
$6N^3\log((1+q)/(1-q))$. Changing at most four signs
one by one gives

$$
         \left|\log(p_\eta/p_\xi)\right|
                     \le 96 N^3 q \qquad(q\le1/2).                  \tag{3}
$$

## 3. Removing the exceptional event in the difference

On $G$ equation (3) gives $|p_\eta-p_\xi|\le
192 N^3 q\,p_\xi$ in the domain of (1). Apply the
box theorem now to **$J=p_\eta-p_\xi$ itself**.
It has single-link degree at most four by the same
Grassmann rank argument as each summand. If its
absolute integral vanishes there is nothing to prove.
Otherwise,

$$
 \begin{aligned}
   (1-\varepsilon)\int |p_\eta-p_\xi|\,d\mu_{\rm g}
       &\le\int_G |p_\eta-p_\xi|\,d\mu_{\rm g}\\
       &\le\frac{192 N^3 q}{1-2\varepsilon} Z_\xi .
 \end{aligned}
$$

For $\varepsilon\le1/8$ this gives the first inequality
of (1). Subtract the normalized densities by first
using denominator $Z_\xi$ in both, and use
$\int|p_\eta|/Z_\eta\le1/(1-2\varepsilon)$ in the
correction. This proves the second inequality. A
separate absolute bound on the two bad parts before
subtraction would have left an error larger than the
desired exponential.

## 4. Odd states and the necessary shift

Let $T$ be the full physical thermal transfer and
$p_-$ the probability of odd fermion parity for
$T^N/\operatorname{Tr}T^N$. With spatial spin
periodic, the [two time signs §5](../wilson_local_gauge_marginal/README.md)
**8393ae439dccc08b75f87427447bc717fb9dd9af**
differ by insertion of parity in the same trace.
Consequently, for every $b>0$ as above,

$$
     \boxed{\displaystyle
       p_-=\frac12\left(1-\frac{Z_{\rm periodic}}
                                    {Z_{\rm antiperiodic}}\right)
             \le\min(1,1000 N^3(1+b)^{-N}).}                        \tag{4}
$$

For $N^3 q>1/1000$ use the probability bound.
If $p_-\ge hN^{-p}$ along any subsequence with fixed
$h>0$, $p\ge0$, then on that subsequence

$$
       N\log(1+[m+c g^2]_+)
              \le (3+p)\log N+\log(1000/h)
$$

eventually, with $[v]_+=\max(v,0)$. This includes
$m+c g^2\le0$ trivially. Therefore

$$
           \limsup\frac{m}{g^2}\le-1/320                             \tag{5}
$$

along every such subsequence of masses in the stated
interval. Use $1/g^2=O(\log N)$
and increase the fixed $c$ to $1/320$ only **after**
the limit superior.

For every bounded odd slice operator $B$ and integer
$0<s\le N/2$ the full quadratic form satisfies

$$
 0\le \frac{\operatorname{Tr}(T^{N-s}B^\dagger T^s B)}
                     {\operatorname{Tr}T^N}
 \le 2\|B\|^2(1000 N^3)^{s/N} e^{-s\log(1+b)} \qquad (b>0).
$$

Indeed apply trace Hölder in the two opposite parity
blocks to obtain $\|B\|^2(p_+^{1-s/N}p_-^{s/N}+
p_-^{1-s/N}p_+^{s/N})$, with $p_+=1-p_-$. For
$m\ge-c' g^2$, fixed $0<c'<c$, this vanishes for
every $\|B\|\le N^d$ of fixed power $d$ when
$s/(\log N)^2\to\infty$. This includes fixed physical
separations on growing tori of physical side
$o(N/(\log N)^2)$ tending to infinity. In particular
a nonzero limit in this class at such separations
also requires (5), by excluding each $c'<1/320$.

The estimate concerns the complete thermal trace.
It does not assert that all odd transition energies
exceed the shifted mass, or prove existence of a
physical Ward root at the necessary shift.

[Finite checks](check_wilson_shifted_winding_dec13.py)
test the Laurent comparison, spatial multiplicities,
seam similarity and absolute absorption.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
