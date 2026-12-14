# Complex overlap masses and all terminal exterior degrees at every width

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

We prove and extend the [local complex source estimates of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7683242823)
with their [joint diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7683263856).
The exterior estimate below is simultaneous in the
complex mass variables, including those on the complement
of the tested sites. We keep absolute values even on
their individual Taylor coefficients.

## 1. Physical mass scale and single-site counts

Use the original adjoint half overlap $D$ on $N=32\cdot3^i$,
$V=N^4$, with $\beta/\log N$ in a fixed compact positive
interval, $N$ sufficiently large, periodic links
and spatial spin, antiperiodic
time spin and the smooth gauge weight $d\mu_\beta$.
With charge $C$, retain $\psi=\lambda+\chi$ and the
[doubled integral (1)](local_mass_spurion_full_sources.md)
**f147a4b3a61fe622be2d04e432dcf75577bb3149**. Thus the
exponent without odd tags is

$$
 \tfrac12\lambda^T CD\lambda-\tfrac12\chi^T C\chi
                  +\tfrac12\psi^T CM\psi
$$

and the auxiliary division is by $\operatorname{Pf}(-C)$.
Denote the undivided result by $p(M)$, with the gauge
field implicit. At $M=m1$ this is
$p_m=\operatorname{Pf}(C[D+m(1-D)])$.
Write $Z_m=\int p_m\,d\mu_\beta$.
Use the unique positive $m_0$ of
[calibrated sea (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**. It has mean
homogeneous mass degree one, $V m_0^2\le C$ and
$1\le Z_{m_0}/Z_0\le2$. Constants in bounds are
distinct from the charge matrix.

At any ternary width $1\le b\le N/32$ let $n=N/b$.
Use the actual transported rows $Q_b$ of
[exact blocking §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Complete their site and color frame orthogonally,
acting identically on spin. In this frame allow
one complex mass per charge pair, namely the two
spin coordinates paired by $C$ within one chirality.
These are arguments of the displayed insertion only.
For scalar site masses take equal arguments on each
site. In fine coordinates transform $M$ back by the
real orthogonal frame.

By [exterior marks §1, (1)–(2)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**,
$p(M)$ is multiaffine in these arguments, nonnegative
coefficient by coefficient, with only even total degrees.
Indeed the complementary compression in that proof
respects charge and chirality for **each pair** before
matching variables. Equivalently, in (2) reverse one
power per pair using the separate diagonal entries
in $M^{-1}$. The determinant identity extends by
the same auxiliary completion since each argument
commutes with charge. This also gives independent
nonnegative coefficients on the charged components.

At $m_0$ give each monomial and field probability
equal to its value times $d\mu_\beta/Z_{m_0}$.
Let $S$ be its total degree and $A_Y$ the number of
its occupied charge pairs at terminal site $Y$.
Put

$$
 a_n=\min\{n^{-4},\ \beta^{-1/220}(\log\beta)^4\}.
$$

Uniformly over all widths and sites,

$$
   \boxed{\displaystyle 0\le A_Y\le6,\qquad
                 \mathbb E A_Y\le C a_n .}                          \tag{1}
$$

Indeed let $A$ count all terminal pairs in the monomial.
Translation by whole cells permutes sites and conjugates
the seam by signed permutations. The complementary
arguments here are equal, so the completion drops out.
Hence $\mathbb E A_Y=n^{-4}\mathbb E A$.
In particular use $A\le S$ for the first bound.
Given $S=2j>0$ and the links, the conditional mean
fraction $A/(2j)$ is the pairing of the trace-one
matrix $A_j$ of exterior marks (5)–(8) with
$Q_b^TQ_b$. As in [susceptibility gain (1)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**, the matrix
is independent of the chosen origin and covariant
under signed translations. The conditional gauge
law is the homogeneous coefficient law. Therefore
one can average the projection over all fine origins
by [translated frames §5](overlap_translated_frames_dec13.md)
**b148ebff2e2eaeef515ed56939e415a8c227c4b7**.
For $j\le j_{\rm f}(1/2)$, the free mean count at
mass $1/2$, the resulting mean fraction is bounded by
$C n^4\beta^{-1/220}(\log\beta)^4$ by
[translated slices (1)](overlap_translated_slices_dec13.md)
**657578a2cabe486a8636ac620ef87b9526c7b781**.
Above that count use $A\le6n^4$ and
$j_{\rm f}(1/2)\ge cV$ from [coefficient laws §2](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
Averaging with $\mathbb E S=1$ proves (1).
The calibration has not been changed with $b$.

## 2. A joint estimate for complex masses and odd tags

Give each charge pair $i$ a nonnegative mass radius
$m_0 d_i$, $0\le d_i\le1$. Use $R_i=R_Y\ge0$ for
each of the six pairs at terminal site $Y$, zero on
the complement. All radii are deterministic.
In the full integral insert the odd source on
$Q_b\psi$ with tag weight $\sqrt{m_0 R_Y}$ at site
$Y$, tags on the left. Denote the resulting polynomial
by $\Phi(M)$ and its coefficient of the product of
mass arguments indexed by a pair set $L$ by $\Phi_L$.
Thus its constant in the odd tags is $p(M)$.
Write $[\ ]_j$ for degree $j$ in odd tags and
$[\ ]_{\ge j}$ for the tail. Use the Hilbert norm
$\|F\|_1^2=\sum_{J\ {\rm increasing\ tag\ sets}}|F_J|^2$.
For the next inequalities write

$$
 \begin{aligned}
 D_*&=\frac1{Z_{m_0}}\int
       [p(m_0(d+R))-p(m_0d)]\,d\mu_\beta,\\
 E_*&=a_n\sum_{Y\ {\rm terminal\ sites}} R_Y^2,\qquad
 v_L=\prod_{i\in L}m_0d_i .
 \end{aligned}
$$

Here vectors in mass arguments denote diagonal matrices
on the specified pairs. The following estimates have
constants independent of the number of sites,

$$
 \boxed{\begin{aligned}
 \frac1{Z_{m_0}}\int\sum_{L\ {\rm pair\ sets}}
                 v_L\|[\Phi_L]_2\|_1\,d\mu_\beta&\le C\sqrt{E_*},\\
 \frac1{Z_{m_0}}\int\sum_{L\ {\rm pair\ sets}}
             v_L\|[\Phi_L]_{\ge4}\|_1\,d\mu_\beta&\le\sqrt2 D_* .
 \end{aligned}}                                                      \tag{2}
$$

In particular they bound the corresponding parts
of $\Phi(M)$ for all complex $|M_i|\le m_0 d_i$,
with the supremum inside the integral. One may
substitute any field-dependent rectangular contraction
on the weighted tags. Its transpose acts on coefficient
vectors and all exterior powers contract by singular
value decomposition. This includes all substitutions
whose product with their adjoint is bounded above by
the diagonal of squared weights, by dividing nonzero
rows by their weights.

For $d_i+R_i\le1$ throughout, the whole nonconstant
error is at most $C\sqrt{E_*}$. In fact for a monomial
with occupied set $T$, telescoping its product gives

$$
 D_*\le \mathbb E\sum_{i\in T\ {\rm occupied\ pairs}}R_i
      \le C a_n\sum_{Y\ {\rm terminal\ sites}}R_Y\le C\sqrt{E_*}
$$

by (1) and $a_n n^4\le1$. This bound uses the sum
of fourth powers of the tag weights. Even when the
mass radius is $m_0$ on **every** pair, the first
line of (2) still applies without reducing the weights.

## 3. Forcing mass pairs in the exterior identity

At fixed field let $p_L(t)$ be the coefficient of
$\prod_{i\in L}M_i$ in $p(M+t m_0 R)$, and write
$c_j=[t^j]p_L(t)$. Each $c_j\ge0$ and $c_j=0$
unless $j+|L|$ is even. We have exactly

$$
 \sum_{h\ {\rm tag\ pair\ counts}}\|[\Phi_L]_{2h}\|_1^2\,t^{2h}
                   =p_L(t)^2.                                       \tag{3}
$$

Use exterior marks (3) on the complete frame, with
weight variable $s$ on every pair in $L$, and $t m_0R_i$
on every other pair. The same proof works on separate
charge pairs since the weights commute with charge.
Take the coefficient of $s^{2|L|}$. On the left both
slots of every forced pair occur. They give exactly
the inserted mass bilinears up to unit phases and
ordering signs. Repeating either slot among the
remaining tags gives zero. On the right both factors
use every forced pair by multiaffinity. This proves
(3) with no inverse at a singular configuration.

If $c_0>0$, $p_L(t)$ has only imaginary roots.
To see this, first replace the overlap in the
determinant identity by $D_e=e+(1-e)D$, $0<e<1$.
For the polynomial $p(e1+(1-e)M)$, the square
of its ratio to $p_e$ is $\det(1+K_e M)$ for $K_e=D_e^{-1}-1$
accretive by exterior marks (2).
It cannot vanish when all varying arguments have
strictly positive real parts and the others are zero.
Indeed compress $K_e$ to the varying coordinates and
add the diagonal of their inverses, with positive
definite Hermitian part. Put the forced arguments
equal to $s>0$ and the others to $t m_0 R_i$.
Divide the polynomial by $s^{|L|}$ and let
$e\downarrow0$ and $s\to\infty$ together. The coefficients tend to those of $p_L(t)$
by multiaffinity. A zero in the open right
half plane of $t$ would persist on a small surrounding
disk unless the limit vanished identically, by the
argument principle. The final limit has $c_0>0$. Its evenness and reality give the
assertion.

Consequently $p_L(t)=c_0\prod_j(1+\lambda_j t^2)$
with positive $\lambda_j$, allowing the empty product.
Counting the distinguished factor in a product of
$h$ distinct factors gives
$h c_0 c_{2h}\le c_2 c_{2h-2}$.
Put $\Delta_L=p_L(1)-c_0$. By (3),

$$
 \begin{aligned}
 \|[\Phi_L]_2\|_1^2&=c_1^2+2c_0c_2,\\
 \|[\Phi_L]_{\ge4}\|_1^2
   &=\Delta_L^2-c_1^2+
                2c_0(\Delta_L-c_1-c_2)\le2\Delta_L^2 .
 \end{aligned}                                                       \tag{4}
$$

For the last inequality use $2c_0 c_{2h}\le c_2 c_{2h-2}$
for $h\ge2$ when $c_0>0$. When $c_0=0$ it is immediate.
Summing $\Delta_L$ with weights $v_L$ and integrating
proves the second line of (2).

## 4. Two tags without a factor for the size of the support

For this calculation we can replace each $d_i$ by
one by positivity. Let $P_T$ be the coefficient of
the mass monomial on $T$ in $p(M)$. Thus
$P_T m_0^{|T|}d\mu_\beta/Z_{m_0}$ is the joint
probability element of §1. For a family $f_L$ let

$$
 \mathcal I(f)=
 \frac1{Z_{m_0}}\int\sum_{L\ {\rm pair\ sets}}
                     m_0^{|L|} f_L\,d\mu_\beta .
$$

In this expression $c_j$ always refers to the
current $L$. Counting the single extra pair gives
$\mathcal I(c_1)=\mathbb E\sum_{i\in T\ {\rm occupied\ pairs}}R_i
\le C\sqrt{E_*}$. For the other term in (4) use

$$
 \begin{aligned}
 \mathcal I\big((1+|L|)c_0\big)&=\mathbb E(1+S)=2,\\
 \mathcal I\left(\frac{c_2}{1+|L|}\right)
 &=\mathbb E\left[
   \frac{1}{|T|-1}
   \sum_{\substack{i<j,\ i,j\in T\\{\rm occupied\ pairs}}}
                       R_i R_j\right]
 \le \tfrac12\mathbb E\sum_{i\in T\ {\rm occupied\ pairs}}R_i^2
 \le C E_* .
 \end{aligned}                                                       \tag{5}
$$

The bracket is zero for $|T|<2$. Indeed an ordered
increasing choice of two pairs leaves $|L|=|T|-2$.
Each $R_i^2$ occurs $|T|-1$ times on using
$2R_i R_j\le R_i^2+R_j^2$. Cauchy–Schwarz in
$\mathcal I$ now bounds $\mathcal I(\sqrt{2c_0c_2})$
by $C\sqrt{E_*}$. This proves (2) at every width.

## 5. Local complex mass variations

For arbitrary $|M_i|\le m_0d_i$ let $B_i$ be any
complex change of modulus at most $m_0 R_i$. Then

$$
 \boxed{\begin{aligned}
 \frac1{Z_{m_0}}\int\sup_{M,B}
         |p(M+B)-p(M)|\,d\mu_\beta
  &=D_*\\
  &\le C a_n
       \left[\prod_{Y\ {\rm terminal\ sites}}(1+R_Y)^6-1\right].
 \end{aligned}}                                                      \tag{6}
$$

The coefficients of the difference are nonnegative
in the independent $M,B$ arguments. Hence the
positive corner attains the supremum. Increase $d$
to one. At a fixed occupied set, each factor satisfies

$$
 (1+R_Y)^{A_Y}\le
         1+\frac{A_Y}{6}\big[(1+R_Y)^6-1\big]
$$

by convexity in $A_Y$. On expanding this product
each nonempty subset carries a product of fractions
in $[0,1]$, bounded by any one of its factors.
Use (1) on that factor. This proves (6) with
no independence assumption. For $M=m_0 1$ the
integrated partition therefore has modulus at least
$Z_{m_0}/2$ when the upper bound is at most $1/2$.
At $d_i\le\rho\le1$ the unperturbed integral is
within $\rho^2 Z_0$ of $Z_0$ by evenness and
$Z_{m_0}-Z_0\le Z_0$. The additional displacement
in $Z_0$ units costs at most $2D_*$.
The displacement bounds also control the sums
of absolute nonconstant Taylor terms in the changes
on the indicated polydisks by the same expansion.
Divide these bounds by the positive radius powers
and restore factorials for mixed derivatives.

At exactly zero background take $R_Y\ge1$ on a
set of $k$ sites and zero elsewhere. Use $d=0$ and put

$$
   e=C a_n\left(k+\prod_{Y\ {\rm tested\ sites}} R_Y^6-1\right).
$$

Only nonempty monomials wholly in this set remain
in $D_*$. Each has at least two occupied pairs.
Bound their probability by half the expected number
of occupied pairs in the set. For their weight in
excess of one use the convexity argument of (6)
with $R_Y$ in place of $1+R_Y$. Thus in original
massless units, enlarging the absolute constant,

$$
 \boxed{\begin{aligned}
 \frac1{Z_0}\int\sup_B |p(B)-p_0|\,d\mu_\beta&\le e,\\
 \frac1{Z_0}\int\|\Phi(0)-p_0\|_1\,d\mu_\beta
       &\le\min\{\sqrt{e(2+e)},\ C\sqrt{E_*}+\sqrt2 e\}.
 \end{aligned}}                                                      \tag{7}
$$

For the first exterior bound use (3) with $L$ empty
and Cauchy–Schwarz on the difference and sum of
the two nonnegative scalars. The second uses (2).
The same inequalities hold for bounded gauge
spectators after multiplication by their supremum
norm on the error. Absolute integration is taken
before forming any signed expectation.

At $n=32$ these estimates include the proposed
one-site growth $R_Y=c\,a_n^{-1/6}$ at sufficiently
small fixed $c$ for a partition margin. They do
not allow the physical mass $2/(b+1)$ in place
of $m_0 R_Y$. The ordinary blocked field additionally
requires its contact, which is absent from the
doubled tags in (7).

[Exact checks](check_overlap_complex_profiles_dec13.py)
test forced pairs, complementary mass coefficients,
independent phases, singular saturation, the exterior
tail and the counting factors in (5)–(7).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
