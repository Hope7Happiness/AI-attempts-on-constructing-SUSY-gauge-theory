# All weighted mass coefficients in the noncommuting holonomy tube

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. The original restricted integrals

Use the actual Haar coordinates of
[the radial theorem (1)–(4)](noncommuting_radial_source_normalization.md)
**db7ea5ed4db655072f3827dd3896957c268ddb3a**
and [the integrated tube (2)–(3)](holonomy_tube_terminal_hierarchy.md)
**6a3cb58a375e9cd3d23817bbbcbd667c1f869676**.
Keep the massless adjoint half overlap $D$ on
$N=32b$, $b=3^i\ge3$, $V=N^4$, periodic space
and gauge links, thermal spin seam, smooth collar
$d\mu_\beta$, positive Majorana exponent,
$\beta/\log N$ in a fixed compact positive interval.
Write $p_0$ for the vacuum Pfaffian and $p(1)$ for
its value at identity links.

In direction $\mu$ the link at bond $e$ is
$\exp(\mathrm i H_\mu/N)\exp Y_e$. The four traceless
Hermitian generators $H_\mu$ run over a fixed ball
$|H|\le A$ in the twelve Pauli coordinates, $A>0$.
The anti-Hermitian logarithms $Y_e$ vanish at one
marked bond per direction, with $\|Y_e\|\le M/N^2$
otherwise, $M>0$ fixed. No commutativity is imposed.
At fixed transverse $Y$ integrate the full marked
ball with the original Haar Jacobian, action and
collar, denoted by $d\mu_\beta(H\mid Y)$.
Write $Z_0(Y)$ for this integral of $p_0$.

Use $x_b=2/(b+1)$ and the weight of
[weighted marks (1)–(6)](overlap_weighted_marks_dec16.md)
**987b5b12a2dbaf658d1f35061965bf92008011e0**,
$\chi(z)=1$ through $z=1$ and
$\chi(z)=z^{-4}(1+\log z)^2$ above one.
For the squared singular values $v_l$ of $D$
once per quartet define the test in the mark
variable $y$,

$$
      F_N(y;U)=\prod_{l\ {\rm quartets}}
         [v_l+y x_b^2(1-v_l)\chi(N\sqrt{v_l})].
$$

All its coefficients are undivided. Write
$\|F\|_R=\sum_{j\ge0,\ {\rm powers}}R^j|[y^j]F|$
for $R\ge0$. This norm estimate uses ordinary
power-series multiplication, including at $R=0$
where it tests only the constant term.

For thermal momentum labels $n\in
\mathbb Z^3\times(\mathbb Z+1/2)$, with Euclidean
length $|n|$, put

$$
 F_\infty(y)=
   \prod_{n\ {\rm thermal\ labels}}
      \left[1+y\,\frac{64^2(1+\log(\pi|n|))^2}{(\pi|n|)^6}
      \right]^3 .
$$

The power three counts the adjoint colors.
For every fixed $R\ge0$ the product has finite
$\|\cdot\|_R$, and for all sufficiently large $N$,

$$
 \boxed{\displaystyle
 \sup_Y \frac1{Z_0(Y)}\int
      \|F_N(\,\cdot\,;U)-p_0(U) F_\infty\|_R\,d\mu_\beta(H\mid Y)
       \le\frac{C_{A,M,R}}{\log\log N}.}                             \tag{1}
$$

This gives convergence in all degrees simultaneously,
including under bounded gauge spectators multiplying
the difference, and after integration over any common
positive-measure transverse subset in the tube.
This statement is relative to the vacuum on that
domain. It imposes no lower bound on its share of
the unrestricted vacuum.

## 2. Controlling all marked degrees through a resonance

Use the thermal momentum split of the radial theorem
at a fixed sufficiently large $\kappa$. Write $m$
for the complex dimension of momenta $|p|\le\kappa/N$
including spin and color. It is bounded in $N$ and
a multiple of four. Denote the complementary compression
of $D$ by $D_{hh}$. Let $\mathbf h_\mu$ be the three
Pauli coefficients of $H_\mu$, and write

$$
 S(H)=2\sum_{\substack{\mu<\nu\\{\rm coordinate\ planes}}}
         |\mathbf h_\mu\times\mathbf h_\nu|^2,\qquad
 c(H)=\frac{2S(H)}{3\pi^2}.
$$

Uniformly on the whole tube we claim

$$
       F_N(R;U)\le C_{A,M,R}\,p(1)\exp[-c(H)\log N].                 \tag{2}
$$

Here is the determinant step. The radial theorem
gives $\|D-D_0\|\le C_{A,M}/N$ for the free $D_0$,
$\|D_{hh}^{-1}\|\le C N$, and the operator norms
of the other three blocks are at most $C_\kappa/N$.
The block Schur factorization is

$$
 D=
 \begin{pmatrix}1&D_{sh}D_{hh}^{-1}\\0&1\end{pmatrix}
 \begin{pmatrix}D_{ss}-D_{sh}D_{hh}^{-1}D_{hs}&0\\0&D_{hh}\end{pmatrix}
 \begin{pmatrix}1&0\\D_{hh}^{-1}D_{hs}&1\end{pmatrix}.
$$

Each outer matrix has bounded norm and differs
from the identity by rank at most $m$. It has at
most $m$ singular values above one by restriction
to the null space of the difference. Consequently
the product of its largest $12V-m$ singular values
is bounded by a fixed constant. For the middle
matrix, the largest $12V-m$ singular values have
product at most $C_\kappa'|\det D_{hh}|$.
Indeed each of at most $m$ replacements of a hard
singular value by a Schur singular value costs
at most $(C_\kappa/N)/(c/N)$.

The product of the largest $12V-m$ singular values
is the operator norm on that exterior power by
singular value decomposition. Thus with the $v_l$
in increasing order,

$$
       \prod_{l>m/4}v_l\le C_\kappa''|\det D_{hh}|^{1/2}.
$$

Moreover $\sqrt{v_l}\ge c/N$ for $l>m/4$ by restricting
the domain to hard vectors and projecting the output
onto the hard space. On the first $m/4$ quartets one
has $\sqrt{v_l}\le C_\kappa/N$ by the free comparison.
These facts require no lower bound on a Schur singular
value or on $p_0$.

By [the free symbol §1](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**
the free singular value is bounded below by
$c|p|$ on the principal cube. Thus the number of
quartets with $N\sqrt{v_l}\le z$ on the tube is at
most $C_{A,M}(1+z)^4$ by the operator norm comparison.
For $z=N\sqrt{v_l}>0$ the coefficient relative
to $v_l$ is

$$
          a_N(z)=(Nx_b)^2(z^{-2}-N^{-2})\chi(z).
$$

On $l>m/4$ the sum of these coefficients is bounded
uniformly. The values with $c\le z\le1$ cost a
constant and each band $t<z\le2t$, $t\ge1$, costs
at most $C t^{-2}(1+\log t)^2$, summable over powers
of two. Bound the product of $1+R a_N(z)$ using
the exponential of the sum. On the first $m/4$
quartets each full factor of $F_N$ is at most
$C_{\kappa,R}/N^2$, including at zero. Thus

$$
      F_N(R;U)\le C_{\kappa,R}' N^{-m/2}|\det D_{hh}|^{1/2}.
$$

Apply the hard determinant bound including transverse
links from the radial theorem (2) and the stability
argument following it. At free links the omitted
soft determinant contributes at least $(c/N)^{m/2}$
to $p(1)$. This proves (2).

## 3. Convergence in the inner ball

On $|H|\le\delta$ for a sufficiently small fixed
$\delta>0$, the radial estimate gives
$\|D-D_0\|\le C_M(|H|+1/N)/N$ with the full gap
at least $c/N$. Consequently the ordered lists of
scaled singular values $z_l=N\sqrt{v_l}$ and
$z_{l,\rm f}$ differ entrywise by at most
$C_M(|H|+1/N)$. For $c\le z\le N$ the piecewise
derivative of the continuous $a_N$ satisfies

$$
         |a_N'(z)|\le C_c\frac{(1+\log(1+z))^2}{(1+z)^7}.
$$

This follows on $z>1$ by differentiating
$(Nx_b)^2(z^{-6}-N^{-2}z^{-4})(1+\log z)^2$
and on $z<1$ by the positive lower bound.
A segment crossing one can be split there. The
free count through $z$ is at most $C(1+z)^4$.
The endpoints differ by a bounded amount, so
summing this derivative estimate on doubled
bands gives

$$
       \sum_{l\ {\rm quartets}}
       |a_N(z_l)-a_N(z_{l,\rm f})|\le C_M'(|H|+1/N).                 \tag{3}
$$

In the free spectrum use $p=2\pi n/N$ in the
principal cube. Every thermal label has
$|n|\ge1/2$ and there are three quartets per
momentum. The free symbol gives
$\left|z_{l,\rm f}-\pi|n|\right|\le C |n|^3/N^2$
where the inner bars on $n$ denote its length.
Indeed the squared symbol has quadratic part
$|p|^2/4$ and error bounded by $C |p|^4$.
Both arguments are bounded below by $c|n|$.
When $\pi|n|>N$ the same derivative estimate
continues through $2\pi N$ with an enlarged
constant. Hence the sum of the errors from
replacing $z_{l,\rm f}$ by $\pi|n|$ is at most
$C(1+\log N)^3/N^2$. Each doubled band of
$|n|$ through $N$ costs at most
$C(1+\log(1+|n|))^2/N^2$ using its upper endpoint.

The term with $N^{-2}$ in $a_N(\pi|n|)$ has
absolute sum bounded by the same quantity.
Since $Nx_b=64N/(N+32)$, replacing its square
by $64^2$ in the leading term costs at most
$C/N$ after summation. The omitted infinite
tail $|n|\ge N/2$ of the positive majorant costs
at most $C(1+\log N)^2/N^2$. This also proves
summability of the weights in $F_\infty$.
For the products telescope one factor at a time.
The norm of each difference is $R$ times the
absolute difference of the weights, and the
product of the remaining norms is bounded by the
exponential of $R$ times the two bounded sums
of absolute weights. Thus in the inner ball

$$
  \|F_N(\,\cdot\,;U)-p_0 F_\infty\|_R
                 \le C_{M,R}p_0(|H|+1/N).                           \tag{4}
$$

## 4. Returning to Haar measure

Write $\lambda=\beta+2\log N/(3\pi^2)$.
In the notation of the integrated tube, put
$W(Y)=p(1)e^{-S(0,Y)}N^{-12}$ where $S(0,Y)$
is the negative log gauge weight at the central
marked links. The radial gauge comparison (4)
together with (2) gives

$$
       F_N(R;U)\,d\mu_\beta(H\mid Y)
           \le C_R W(Y)e^{-\lambda S(H)}d^{12}H .
$$

It bounds $p_0$ as well, by positivity.
The integrated tube (2)–(3) gives

$$
 \begin{aligned}
 Z_0(Y)&\ge c W(Y)\lambda^{-3}\log\lambda,\\
 \int_{|H|\le A}(1+|H|\log\lambda)e^{-\lambda S(H)}d^{12}H
                    &\le C_A\lambda^{-3}\log\lambda .
 \end{aligned}
$$

On the outer part bound the integrand of (1) by
$F_N(R;U)+p_0\|F_\infty\|_R$ and use
$\mathbf1_{\{|H|>\delta\}}\le |H|/\delta$.
Integrate (4) inside. After division by the same
$Z_0(Y)$ the cost is at most
$C_{A,M,R}(1/\log\lambda+1/N)$, proving (1).

For the original ordered centered positions in this
tube, (2) of weighted marks now bounds **every**
fixed tree moment in units of $Z_0(Y)$. Its proof
is pointwise through the final positive integral,
so restriction is permitted. In particular the
contribution of $|H|>\delta$ to each of those
moments is at most $C_{k,A,M,\delta}/\log\lambda$
by the preceding outer bound at $R=1$.
This includes true kernel saturation and is
independent of how many fields are resonant.

[Exact diagnostics](check_overlap_tube_marks_dec16.py)
test the exterior determinant estimate, resonances,
products of distinct marks, the free power sums
and the radial loss. The complement of the tube
in the original ensemble remains open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
