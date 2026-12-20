# Averaging all paired minors at the one-Majorana power

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [the finite identity (5)](overlap_boundary_sign_dec20.md)
at **c074590b967f538138163da9e285cc41ee204696**.
We first work in finite dimension with no gauge restriction.
Take a complex Hilbert space of dimension $2d$ equipped with
a fixed antiunitary of square $-1$. Let the subspaces indexed
by $A$ be invariant under it. Use the paired volumes $g_A$
of (5) in the orthogonal direct sum of all exterior degrees.
Write $a$ for half the complex dimension of the plane of $A$
and $b$ for its partner $B$. These integers can vary among
samples. The zero plane has volume $1$ in degree zero.
Use the Hermitian involution with value $+1$ on each plane
and $-1$ on its complement.

## 1. The contraction which deletes a pair

In any paired orthonormal basis $v_i,jv_i$ with $j$ the
antiunitary, write $\iota_v$ for contraction by the covector
$\langle v,\cdot\rangle$. Take
$$
 \Lambda=\sum_{\substack{1\le i\le d\\\mathrm{basis\ pairs}}}
                       \iota_{jv_i}\iota_{v_i},\qquad
             \|\Lambda\|\le d .
$$
This is the adjoint of exterior multiplication by the paired
two-vector with summands $v_i\wedge jv_i$. The latter is
independent of the paired basis. In fact it is half the sum
of $u\wedge ju$ over the full complex orthonormal basis,
invariant by unitarity of the change of basis and antilinearity
of $j$. Contraction on a wedge of orthonormal vectors has
operator norm at most one for each unit covector, as is seen
in a basis beginning with its dual vector. This gives the
norm bound. In a paired basis adapted to the plane the operator
$\Lambda^k/k!$ deletes all choices of $k$ occupied pairs with
coefficient one, since the pair deletions commute and square
to zero. In particular the vacuum component of $e^\Lambda g_A$
is one for every $A$.

Let $c_1,\ldots,c_s$ be the singular overlaps between the two
planes counted once per paired slot, $s=\min(a,b)$. Include
zeros. Use $e_l(c^2)$ for the sum of the products of $l$
distinct $c_i^2$, with $e_0=1$. Then
$$
 \begin{aligned}
 \left\langle\frac{\Lambda^{a-l}}{(a-l)!}g_A,
              \frac{\Lambda^{b-l}}{(b-l)!}g_B\right\rangle
     &=e_l(c^2) &&(0\le l\le s),\\
 \langle e^{t\Lambda}g_A,e^{t\Lambda}g_B\rangle
     &= t^{|a-b|}\!
              \prod_{\substack{1\le i\le s\\\mathrm{paired\ angles}}}
                       (c_i^2+t^2) &&(t\ge0).
 \end{aligned}                                                       \tag{1}
$$
Use the paired principal vectors of sign §4 on the smaller
plane. In the larger plane complete the projected pairs with
orthogonal paired vectors, including the unmatched directions.
The cross matrix is rectangular diagonal in these frames.
Only identical retained subsets of matched pairs contribute,
and each contributes the product of its squared overlaps.
This proves both identities, with $0^0=1$ in the second.
In particular all coefficients in this polynomial are
nonnegative, including when the two degrees differ.

## 2. Relative control under independent integration

Let $D\ge\max(1,2d)$ be an integer upper bound for the
total number of complex slots in use. Denote the singular
values of the average of the two involutions by $x_i$,
padded by ones through $D$. For $u\ge0$ set
$$
 H_u(A,B)=
   (1+u)^D u^{|a-b|}
   \prod_{\substack{1\le i\le s\\\mathrm{paired\ angles}}}(c_i+u)^2 .
$$
In the padded list there are four occurrences of each
$c_i<1$, an additional $2|a-b|$ zeros, and otherwise ones.
Indeed the principal planes of (5) give the four slots,
the excess complex directions give one zero each, and
common directions give ones. Thus
$$
 H_0=\langle g_A,g_B\rangle,\quad
 \prod_{\substack{1\le i\le D\\\mathrm{complex\ slots}}}
       (x_i+u)^{1/2}\le H_u .
$$
The redundant factors at $c_i=1$ increase only the upper
bound, preserving equality at zero.

For any finite positive laws $\mu,\nu$ on these samples
write $g_\mu=\int g_A\,d\mu(A)$ and likewise for $\nu$.
For $u_0=D^{-3/2}$ we claim
$$
 \boxed{\displaystyle
 \iint H_{u_0}\,d\mu\,d\nu\le e^5\|g_\mu\|\|g_\nu\| .}              \tag{2}
$$
In fact $(c+u_0)^2\le(1+1/D)(c^2+D u_0^2)$ by the scalar
square inequality. Take $t=\sqrt D\,u_0=1/D$ in (1).
Then $u_0\le t$, $(1+u_0)^D(1+1/D)^s\le e^2$ and
$\|e^{t\Lambda}\|\le e$. Integration of the upper bound
in (1) followed by Cauchy–Schwarz gives even $e^4$.
The mean $g_\mu$ cannot vanish for positive total mass since
its image under $e^\Lambda$ has vacuum component $\mu(1)$.

Now let $M_{AB}$ be any measurable matrix with singular
values $y_i$ in the same order, padded through $D$,
satisfying $|y_i-x_i|\le\epsilon$ for $0\le\epsilon\le u_0$.
The comparison needs no positivity of this matrix. For
$0\le r\le D$ delete its first $r$ singular values in
increasing order, putting
$$
 L_r(A,B)=\prod_{\substack{r<i\le D\\\mathrm{complex\ slots}}}
                                                    y_i^{1/2}.
$$
Then
$$
 \boxed{\begin{aligned}
 \iint |L_0-H_0|\,d\mu\,d\nu
     &\le e^5 D^{3/2}\epsilon\|g_\mu\|\|g_\nu\|,\\
 \iint L_r\,d\mu\,d\nu
     &\le e^5 (2D^{3/2})^{r/2}\|g_\mu\|\|g_\nu\|
                           &&(\epsilon\le u_0/2).
 \end{aligned}}                                                       \tag{3}
$$
For the first line the upper error is bounded by
$H_\epsilon-H_0$. For a lower error only $a=b$ matters.
The lower product is at least
$(1-\epsilon)^D\prod_i(c_i-\epsilon)_+^2$ on the paired
angles, where $x_+=\max(x,0)$. If any $c_i\le\epsilon$,
$H_\epsilon-H_0\ge H_0$ since $(c_i+\epsilon)^2\ge4c_i^2$
and the other factors increase. Otherwise the lower product
just displayed is the evaluation of the polynomial $H$ at
$-\epsilon$. Its decrease from $H_0$ is bounded by the
increase at $+\epsilon$, by nonnegative coefficients.
Since $H_\epsilon-H_0\le(\epsilon/u_0)H_{u_0}$, (2) proves
the first line. For the second, shift every $y_i$ by
$u_0/2$ and pay $(u_0/2)^{-r/2}$ to restore the omitted
slots. The resulting full product is bounded by $H_{u_0}$.
This also covers zero determinants and a nonzero deleted
product on the same pair.

For the same law on both sides, (3) compares the average
absolute error to $\|g_\mu\|^2=\iint H_0\,d\mu\,d\mu$.
In particular there is no reciprocal of the dimension of
an exterior space in the relative bound. The [exact checks](check_overlap_boundary_minors_dec20.py)
include unequal ranks, degenerate angles and a genuinely
complex change of paired frame.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
