# A single thermal perturbation or a sum of squared Schur responses

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01 and D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **b8c532040053065ea2f7ac75730d706403520c14**.

## 1. Tests at the original field

Keep the separated window $\mathcal W$, low projection $P$,
$G=2N\gamma D$, $q,h,H,d_e,B_0,d\lambda$ and $Z_{\rm red}$
of [low derivatives §1](overlap_low_derivatives_dec21.md) at
**be922047015c9b7e7fec8e3e7df603d1331f013a**. Take $K\eta>4A+2$.
All derivatives in this note are at a base field $U$. For each
positive link $e$ use its three unit Pauli axes $X_i$ and put
$$
 U_e(t)=\exp\left(
      \sum_{\substack{i\\\mathrm{axes\ at}\ e}}
                 t_i X_i/\sqrt{d_e(U)}\right)U_e .
$$
Here $X_i$ inside the exponential denotes its Lie algebra
generator. All $d_e$ stay frozen in this coordinate map.
Take $Q=1-P$ at the base point. On the fixed space $P$ use
the Schur complement
$$
 S(t)=P D(t)P-PD(t)Q\,[Q D(t)Q|_Q]^{-1}Q D(t)P .
$$
For a matrix-valued function $F$ write $F^{(r)}(0)/r!$ for
its symmetric Taylor tensor. Its squared Hilbert–Schmidt norm
sums over **all ordered** input axis slots and both matrix
slots in orthonormal frames. At $r=0$ this is just the
squared matrix norm in the same inner product.

For one paired quartet, also with $2h$ excess complex zeros,
$$
 \boxed{\displaystyle
 \sum_{\substack{0\le r\le K\\\mathrm{orders}}}
      N^{-2r\eta}
        \left\|\frac{(2NS)^{(r)}(0)}{r!}\right\|_{\rm HS}^2
                      \le C(H+N^{-A}) .}                             \tag{1}
$$
For any fixed $q\ge1$, using the ordinary complex exterior power,
$$
 \boxed{\displaystyle
 \sum_{\substack{0\le r\le K\\\mathrm{orders}}}
      N^{-2r\eta}
        \left\|\frac{(\bigwedge^{4q}(2NS))^{(r)}(0)}{r!}
                \right\|_{\rm HS}^2
                       \le C(H^4+N^{-4A}) .}                         \tag{2}
$$
The constants are independent of the number of links.
There is no test on the overlap of the two chiralities in
position space. No choice of a derivative depending on the
field is integrated by parts.

For example at $q=1$ fix $M$ and $\xi>0$. Assume that at
some order $1\le r\le M$,
$$
        \left\|\frac{S^{(r)}(0)}{r!}\right\|_{\rm HS}
                                      \ge c N^{-5+\xi}.              \tag{3}
$$
A single directional derivative suffices. In raw left angles
the first derivative on link axis $i$ and the mixed derivative
on two different links $i,j$ are
$$
  P D_i P,\qquad
  P(D_{ij}-D_iD_h^{-1}D_j-D_jD_h^{-1}D_i)P ,
$$
where $D_h^{-1}$ inverts on $Q$ and is zero on $P$. This follows
by differentiating $S$ and using $QDP=PDQ=0$ at zero.
Divide the first by $\sqrt{d_i}$ and the second by
$2\sqrt{d_i d_j}$ for the corresponding Taylor entries.
In particular a mixed raw response of at least $c/V$ at
just **one** pair with $d_i,d_j\le C(1+\beta)$ satisfies
(3) for every fixed $\xi<1$. The links may be chosen
separately on each field.

For $0<\gamma_*<\min(\xi,4)$ take $A>8$,
$M\eta<\xi-\gamma_*$ and $K\ge M$ as above. On (3) we have
$H\ge c' N^{-8+2\xi-2M\eta}\ge N^{-8+2\gamma_*}$ for large
$N$ by (1). Since $B_0=z_1^2\le H$, low derivatives (1) gives
$$
 \boxed{\displaystyle
 \int_{\mathcal W\cap\{(3)\}}
      p_{\rm hard}(\sigma_1^2+N^{-10+2\gamma_*})\,d\mu_\beta
                                      \le C Z_{\rm red} .}           \tag{4}
$$
This uses $(2N)^2 N^{-10+2\gamma_*}=4N^{-8+2\gamma_*}$.
For the single pair above the integral of $p_{\rm hard}$
itself is at most $C_\rho N^{8+\rho}Z_{\rm red}$ for any
$\rho>0$. The earlier two-link comparison in
[real openings (3)](overlap_quartet_masks_dec19.md) at
**eb9f7a7d3a7ce3c3bcfde03b2c789f3b98ed24f7** used a
positive fraction of regular placements. In (3) the
cost of any small margin enters only through the actual $d_i$.

## 2. Squares of real Taylor polynomials

Here is the dimension estimate needed to pass from a scalar
low product to *sums* of responses. Give each real polynomial
of degree at most $m$ the norm obtained by summing the
squared Hilbert–Schmidt norms of its symmetric Taylor tensors
of all degrees, then taking a square root. For fixed $m$ and
fixed output count $n$, for all real polynomials $f_j$ of
that degree bound in any finite number of real variables,
$$
       \sum_{\substack{1\le j\le n\\\mathrm{outputs}}}\|f_j\|^2
       \le C_{m,n}
       \left\|\sum_{\substack{1\le j\le n\\\mathrm{outputs}}}
                                                  f_j^2\right\| .     \tag{5}
$$
The product of two homogeneous tensors is orthogonal
symmetrization of their tensor product. Hence its norm is
at most the product of the norms. This also bounds products
of fixed bounded degrees by a fixed constant times that
product. Real and imaginary entries are separate real outputs.

First prove (5) for homogeneous polynomials of a common
degree $r$, inducting from $r=0$. Otherwise take a sequence
of input dimensions and symmetric tensors $T_j$ of degree
$r$ with sum of squared norms one and
$\|\sum_j T_j^2\|\to0$ in output counting measure. In a
split into $k$ and $r-k$ slots, view a tensor as a map from
one tensor power into the other by the real inner product.
Choose the least $1\le k\le r$ for which some such map of
some $T_j$ has operator norm bounded below along a subsequence.
The split at $k=r$ permits a scalar factor, so the set is
nonempty. Pass to this subsequence with fixed $j$. Contract
the last $r-k$ slots with a unit tensor to obtain a tensor
of norm at least $c>0$, and normalize this result to a unit
symmetric $k$-tensor $U$. Every split of $U$ into two
nonempty parts has operator norm tending to zero. Indeed
testing $a$ of its slots against a unit tensor, $0<a<k$,
costs at most $1/c$ times the corresponding split norm of
$T_j$, since the original contracted unit tensor acts only
on the other side.

On a symmetric tensor $T$ of degree $d$ define
$$
        \mathcal D_U T=\binom dk
             \,\mathrm{contr}_k(U,T)
$$
by contraction on $k$ slots, zero at $d<k$. It is bounded
at fixed degree. For any bounded homogeneous sequences
$F,L$ of fixed degrees $u,v$,
$$
   \|\mathcal D_U(FL)-(\mathcal D_U F)L-F(\mathcal D_U L)\|
                                                      \longrightarrow0 . \tag{6}
$$
In the symmetrization, taking $a$ slots from $F$ and $k-a$
from $L$ has coefficient $\binom ua\binom v{k-a}$.
The two extreme terms give the displayed products.
For each other term the remaining tensor before symmetrization
is a matrix product between the two flattened tensors with
the $a$ versus $k-a$ matrix of $U$ in the middle. Its
Hilbert–Schmidt norm is at most $\|F\|\|L\|$ times the
middle operator norm. This proves (6), including $k=1$
when there are no middle terms.

Some $\mathcal D_U T_j$ has norm bounded below by the
construction of $U$, by pairing it back with the contracted
unit tensor. Choose the largest integer $s\ge1$ for which
some $\mathcal D_U^s T_j$ does not tend to zero, and pass
to a subsequence with its norm bounded below. Since $sk\le r$,
all these degrees are fixed. Apply $\mathcal D_U^{2s}$ to
the sum of squares. Iterating (6) is valid because the
operators are bounded in each remaining degree. Every
binomial term with one order above $s$ tends to zero.
Consequently
$$
    \binom{2s}{s}
      \left\|\sum_{\substack{1\le j\le n\\\mathrm{outputs}}}
                        (\mathcal D_U^sT_j)^2\right\|
                                            \longrightarrow0 .
$$
The induction hypothesis at degree $r-sk$ contradicts the
lower bound. This proves the homogeneous assertion.

For polynomials of mixed degree take a hypothetical normalized
countersequence again. Pass to a subsequence on which all
finitely many homogeneous component norms have limits.
Choose the lowest degree with a positive limiting norm.
In the sum of squares at twice this degree all other terms
tend to zero by the product bound and the vanishing of a
lower component. The homogeneous assertion again gives a
contradiction. This proves (5).

## 3. Finite matrices in a moving low space

Let $P(t)$ be the separated low projection. Use the isometry
from the base low space to the moving one
$$
 W(t)=P(t)P[PP(t)P|_P]^{-1/2},\qquad E(t)=W(t)^*G(t)W(t) .
$$
All formulas here are local in real parameters. Each fixed
Taylor tensor of $W$ and $E$ has Hilbert–Schmidt norm at
most a constant independent of $N$. To see this, use the
resolvent $R_\zeta$ of $G$ at the base point on the fixed
separating circle. For $P(t)P$ and $G(t)P(t)P$ take the
respective numerators $1,\zeta$ in the Riesz integral.
Each differentiated term ends in $R_\zeta P$ and consists
to its left of a fixed number of factors $R_\zeta X_I G$
with nonempty ordered derivative lists and their weights
$a_I$ of low derivatives §1. Indeed derivatives in the
frozen exponential coordinates symmetrize the ordered
lists, by taking all directions equal and polarizing.
Apply low derivatives (4) to each group from the left,
starting the resulting product on a fixed orthonormal
basis of $P$. Disjoint positions sum independently, also
for repeated links. This gives the assertion for these
two maps, by Cauchy–Schwarz on the circle. For the inverse
square root expand at the identity through the required
finite order. The product rule gives the assertion for
$W$ and $E$. In products of matrix tensors the extra matrix
contraction costs at most the product of the Hilbert–Schmidt
norms by Cauchy–Schwarz.

Define the graph map on the fixed low space by
$$
 L(t)=P-Q[QG(t)Q|_Q]^{-1}QG(t)P .
$$
Its fixed Taylor tensors have the same bound. In the
Neumann expansion around zero use
$R_h=Q[QGQ|_Q]^{-1}Q$, with $|R_h|,|R_h^*|\le C J$.
The factors are now $R_h X_I G$ with nonempty lists,
ending on $P$. The proof of low derivatives (4) only
uses $\|R_h B_e\|\le C\|J B_e\|_{\rm HS}$ for that
resolvent slot, hence applies unchanged. Since $P,Q$
commute with chirality, the graph correction agrees with
the one for $D(t)$. On the low space
$$
 G(t)L(t)=P\,2N\gamma S(t),\qquad
          2N\gamma S(t)=[W(t)^*P]^{-1} E(t) W(t)^*L(t) .            \tag{7}
$$
Here $W^*G(t)=E W^*$ because the moving spectral subspace
reduces $G(t)$. Both outside factors on the right are fixed
size with bounded Taylor tensors at every fixed order,
the inverse being expanded at the identity.

## 4. Recovering the response

For $q=1$, diagonalization in the moving space gives
$\|E(t)\|_{\rm HS}^2=4 B_0(t)$ including the forced zeros.
For all $q\ge1$ put $F(t)=\bigwedge^{4q} E(t)$. Its squared
Hilbert–Schmidt norm is the sum of products of $4q$ squared
singular slots over all subsets of that size. Since $2h$
slots are zero,
$$
        \|F(t)\|_{\rm HS}^2
        =\prod_{\substack{1\le j\le q\\\mathrm{quartets}}}
                                  z_j(t)^8 = B_0(t)^4 .             \tag{8}
$$
This equality includes accidental zeros. Each matrix has
fixed size, essential to the output count in (5).

Replace $t$ by $N^{-\eta}t$ and truncate all Taylor series
through degree $K$. The polynomial norm of the resulting
$B_0$ is at most $H$. Indeed each homogeneous norm before
rescaling is at most $h_r/r!$ by symmetrization and the
definition of $h_r$ in low derivatives §1. The corresponding
polynomial for $B_0^4$ has norm at most $C H^4$ by the
product bound. For the sum of squares of the truncated
entries of $E$ or $F$, the coefficients through $K$ agree
with the respective identity above. Terms of degrees above
$K$ in that sum have total norm at most
$C_K N^{-(K+1)\eta}$ by §3 and the finite exterior expansion.
Apply (5) to the real and imaginary entry polynomials.
The summed squared norms through $K$ of the rescaled
entries of $E$ at $q=1$, or of $F$ at any $q$, are
therefore at most $C(H+N^{-A})$ or $C(H^4+N^{-4A})$,
respectively. Multiplication by the outside factors in
(7), or their exterior powers, costs a fixed constant on
these truncated polynomials. The left chirality is unitary.
This proves (1) and (2).

[Exact checks](check_overlap_schur_derivatives_dec21.py) cover
symmetric multiplication, every split in (6), its mixed terms,
the fourth-power identity, graph compression, chiral response
and the scale in (4). These finite tests do not replace the
dimension argument in §2.

Signed by OpenAI Codex GPT-6 /root.
