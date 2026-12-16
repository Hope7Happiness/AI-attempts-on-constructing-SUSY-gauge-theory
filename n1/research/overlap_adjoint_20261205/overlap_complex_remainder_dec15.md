# Uncentered removal of the high overlap pairs with a positive mass comparison

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01–D02.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and exact
checks. 15 December 2026, Los Angeles.
Input main **9f374cc12c16ec9a550708be44304d79e2bf9203**.

## 1. Statement at the full massless polynomial

Keep [joint high modes §§1–4](overlap_joint_high_dec13.md)
**742808ca060c27177223fd7ffa3184691f66f911** and
[complex contact (1), (4)](overlap_joint_complex_contact_dec14.md)
**3747304b6640e4e8f13cf361193d6b7e5b6367ec**.
Thus $N=32\cdot3^i$, $V=N^4$, the adjoint thermal half overlap
$D$ has periodic spatial and antiperiodic temporal spin.
Keep periodic links, the smooth gauge collar $d\mu_\beta$,
positive Majorana exponent, charge $C$, auxiliary division by
$\operatorname{Pf}(-C)$ and the original massless partition $Z_0$.
The physical law will remain unchanged.

At any ternary width $3\le b\le N/32$ take the actual coisometry
$Q$ onto $2R$ tested terminal coordinates, with spin identity.
Write $P=Q^TQ$, $x=2/(b+1)$, $s_b=(1+b^{-1})/2$.
Use independent fine tags with scalar weight $\sqrt s$ for $s\ge0$,
all auxiliary tags with their own charge-pair weights and arbitrary
finite terminal weights $W_t$ constant on each charge pair.
It suffices to take nonnegative weights by isometric sign changes.
Write $G$ for the entire contact Gaussian, including the mixed
contact and the independent auxiliary. Use the coefficient norm
$\|\cdot\|_1$ given by the square root of the sum of squared
moduli. With $H=s_b W_t^2$, outside the auxiliary block put

$$
 A=\binom{\sqrt{s}\,1}{\sqrt{x}\,H^{1/2}Q},
 \qquad U=AA^T+\operatorname{diag}(0,(1-x)H),
 \qquad L=\operatorname{diag}(1,H^{1/2}).
$$

Use the mass polynomial $p(M)$ on the doubled field
$\lambda+\chi$ from [exterior marks (1)–(3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905** at fixed gauge links.
Set $M=s1+xP$. This is a mass argument of a comparison
polynomial only. Write $p_0=p(0)$, $Z_0=\int p_0\,d\mu_\beta$.

For $0<h\le1$ let $K_{\rm hi}$ be $D^{-1}-1$ on singular
values above $h$, zero elsewhere. Take the expansion keeping
the pure fine high term in the cited joint high proof,

$$
 \begin{aligned}
 E&=\begin{pmatrix}
 0&\sqrt{sx}\,K_{\rm hi}Q^T\\
 \sqrt{sx}\,QK_{\rm hi}&xQK_{\rm hi}Q^T
 \end{pmatrix},\qquad
 d=\frac{\|E\|_{\rm HS}^2}{2(1-x)^2}
          \le\frac{R(2sx+x^2)}{(1-x)^2h^2},\\
 F(z)&=\exp\left(\frac{z-1}2\,\eta^T L E L C^{-1}\eta\right)F(1).
 \end{aligned}
$$

Here $\eta$ combines the fine gluino and terminal tags, the
charge acts in both lists, $\|\cdot\|_{\rm HS}$ denotes the
Hilbert–Schmidt norm, and $F(1)$ is the full undivided source
polynomial. At $z=0$ only the two mixed and the terminal high
blocks have been subtracted. All high vacuum factors remain.

For every complex $z$ and $0<\epsilon\le1$ we obtain

$$
 \boxed{\displaystyle
 \sup_{W_t}\frac{\|F(z)\|_1}{\|G\|_1}
 \le e^{(1+1/\epsilon)d|z-1|^2}
                    p(\sqrt{1+\epsilon}\,M).}                       \tag{1}
$$

This compares to a positive polynomial at the **full** spectrum,
including exact zeros. The radius change concerns all of $M$.
It permits estimating $F(1)-F(0)$ without a scalar linear
correction and without a factor $\sqrt R$ in the error.
We also give a bound in terms of the count at $M$ itself.

## 2. Complex changes of the chiral off-diagonal part

First assume $D$ invertible. By the November
[polar and circle identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**,
$K=D^{-1}-1$ is anti-Hermitian and anticommutes with spin
chirality. Before the right charge factor let

$$
 Y=AKA^T+(z-1)LEL .
$$

It anticommutes with chirality even at complex $z$, while $U$
commutes with it. By the skew norm identity in joint contact
(3) of [the original comparison](overlap_joint_contact_dec13.md)
**a12142651cb00a9047d38adf5149cf9e5c763b5d**,

$$
 \frac{\|F(z)\|_1^4}{\|G\|_1^4}
   = |p_0|^4
    \frac{\det\begin{pmatrix}1&U+Y\\-U-Y^\dagger&1\end{pmatrix}}
         {\det\begin{pmatrix}1&U\\-U&1\end{pmatrix}} .
$$

Write $B$ for the denominator matrix, $B_{\rm u}$ for its
unitary polar factor, $J=(1+U^2)^{-1/4}$ and
$J_2=\operatorname{diag}(J,J)$. Since
$B^\dagger B=BB^\dagger=J_2^{-4}$, the determinant ratio
equals $\det(1+T)$, where

$$
 T=B_{\rm u}^\dagger J_2
         \begin{pmatrix}0&Y\\-Y^\dagger&0\end{pmatrix} J_2 .
$$

The two-copy chirality anticommutes with $T$. The diagonal
blocks in this chirality of $(1+T)^\dagger(1+T)$ are exactly
those of $1+T^\dagger T$, which is block diagonal.
For a positive matrix the determinant is at most the product
of the two diagonal determinants, by the Schur complement
and continuity. Consequently

$$
 |\det(1+T)|^2\le\det(1+T^\dagger T)
      =\det(1+(JYJ)^\dagger JYJ)^2 .                                \tag{2}
$$

The two equal determinants on the right use the two orders
of the same singular values. This step allows a complex
coefficient on the entire perturbation.

## 3. Two contractions and the mass argument

We need both estimates

$$
              \|JL\|^2\le\frac{\sqrt2}{1-x},\qquad
              A^T J^2 A\le s1+xP,                                   \tag{3}
$$

where the first norm is the operator norm. For the first use
$\sqrt{1+U^2}\ge(1+U)/\sqrt2\ge(1-x)L^2/\sqrt2$
and multiply on both sides by $J$.

For the second, complete $Q$ orthogonally on the fine space.
On untested directions the value is $s/\sqrt{1+s^2}$.
For each eigenvalue $t$ of $H$ on the tested rows the column
and contact reduce to

$$
 A_t=\binom{\sqrt s}{\sqrt{xt}},\qquad
 U_t=\begin{pmatrix}s&\sqrt{sxt}\\\sqrt{sxt}&t\end{pmatrix}.
$$

For $s>0$, $A_t=U_t(1,0)^T/\sqrt{s}$. Let
$\lambda_-\le\lambda_+$ be the eigenvalues, with an orthogonal
rank-one projection $P_-$ for the smaller. We have
$\lambda_-\le s$, $\lambda_+\ge t$,
$\|P_- A_t\|^2\le\lambda_-^2/s\le s$.
Thus, with $f(r)=(1+r^2)^{-1/2}$,

$$
 A_t^T f(U_t) A_t
 \le f(\lambda_+)(s+xt)+(1-f(\lambda_+))s
 \le s+x .
$$

The same inequality holds at $s=0$ by continuity. This proves
(3) even when the terminal weights are unbounded in the supremum.

It follows that $JA$ factors as a contraction times $M^{1/2}$
by first defining the contraction on the range of $M^{1/2}$.
The singular values of $JAKA^TJ$ are bounded individually by
those of $M^{1/2} K M^{1/2}$, with zeros appended. For matrices
$B_1,B_2$ the quadratic form of their sum squared is bounded by
$(1+\epsilon)B_1^\dagger B_1+(1+1/\epsilon)B_2^\dagger B_2$.
Also $\det(1+S+T)\le\det(1+S)e^{\operatorname{Tr}T}$ for
$S,T\ge0$, by factoring out $1+S$. Use these estimates
on (2) with $B_2=(z-1)JLELJ$. By (3),

$$
 \|B_2\|_{\rm HS}^2\le4d|z-1|^2 .
$$

After the fourth root, the remaining determinant equals

$$
 |p_0|\det\!\left[1+(1+\epsilon)
          (M^{1/2}KM^{1/2})^\dagger M^{1/2}KM^{1/2}\right]^{1/4}
 =p(\sqrt{1+\epsilon}\,M)
$$

by anti-Hermiticity, rectangular interchange and exterior
marks (1). This proves (1) on invertible fields.

## 4. Exact zero modes

An arbitrary phase perturbation of the circle need not preserve
the anticommutation used in (2). To include the kernel take its
projection $\Pi_0$ and replace $D$ on that space alone by
$(1-e^{\pm i\theta})/2$ in two separate algebraic calculations.
Use real $0<\theta<\pi$. The kernel reduces charge transpose,
chirality and $D$ as in [massless visibility §2](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**. The circle and
charge identities hold in each calculation. The two matrices
$K_\pm$ are anti-Hermitian and agree off the kernel, with
values $\pm i\cot(\theta/2)$ on it. Keep $K_{\rm hi}$ fixed.
Writing $\Gamma$ for chirality,

$$
                  \Gamma K_+\Gamma=-K_- .
$$

Therefore in the direct sum of the two calculations the
involution exchanging the summands while applying $\Gamma$
commutes with the two identical contacts and anticommutes with
the direct sum of the two $Y$ matrices, even for complex $z$.
Apply (2) in this space. Its determinants multiply over
the two summands, and (3) is unchanged. The result bounds
the **product** of the two normalized norms by the product
of the two right sides of (1), with absolute mass polynomials
for the deformed matrices. The Pfaffian square identity in
exterior marks (1) uses only charge transpose and auxiliary
completion. The use of absolute values thus requires no
positivity for the two deformations.

Send $\theta$ to zero in both undivided polynomials. All
coefficients are continuous because the perturbing high
quadratic was fixed. Both left factors tend to the same
original norm ratio. Both mass factors tend to the same
nonnegative polynomial by exterior marks §1. Take the
nonnegative square root. This proves (1) on every stratum,
including a deficient image of the kernel under $Q$.

## 5. Uncorrected error and the number of insertions

Put $d_* = R(2sx+x^2)/[(1-x)^2 h^2]$. For an integer $k\ge1$,
let $T_{k-1}$ be the Taylor polynomial of $F$ at $1$ through
order $k-1$. For any $r>1$, coefficientwise Cauchy integration
on the circle of radius $r$ about $1$ in (1) gives

$$
 \sup_{W_t}\frac{\|F(0)-T_{k-1}(0)\|_1}{\|G\|_1}
 \le \frac{r^{-k}}{1-r^{-1}}\,
     e^{(1+1/\epsilon)d_* r^2}p(\sqrt{1+\epsilon}\,M).               \tag{4}
$$

Here Cauchy integration uses the triangle inequality in the
coefficient Hilbert space, with no dimension factor. In
particular $T_0(0)=F(1)$. If $0<d_*\le\epsilon/4$ take
$r=\sqrt{\epsilon/d_*}$. Then

$$
 \boxed{\displaystyle
 \sup_{W_t}\frac{\|F(1)-F(0)\|_1}{\|G\|_1}
       \le 2 e^2\sqrt{d_*/\epsilon}\ p(\sqrt{1+\epsilon}\,M).}        \tag{5}
$$

At $d_*=0$ the difference vanishes. No linear scalar factor
has been removed from $F(0)$.

For a version using $M$ itself, the even polynomial $p(t M)$
has nonnegative coefficients by exterior marks §1. At fields
with $p(M)>0$ denote its mean half-degree by

$$
 \bar j=\frac{\left.\partial_t p(tM)\right|_{t=1}}{2p(M)} .
$$

That is, the probability of $j$ is $[t^{2j}]p(tM)/p(M)$.
Then $p(\sqrt{1+\epsilon}\,M)\le p(M)e^{\epsilon\bar j}$.
Indeed, as a function of $w>0$, $\log p(\sqrt w M)$ is
concave. On the invertible locus it is a constant plus
one fourth the log determinant of
$1+w(M^{1/2} K M^{1/2})^\dagger M^{1/2} K M^{1/2}$.
The individual absolute mass polynomials in §4 satisfy the
same log concavity. Take the logarithmic limit at positive
arguments, where the original polynomial is positive, and
use the tangent at one. If $p(M)=0$ the polynomial vanishes
identically on the ray, and (1) forces all $F(z)=0$.

In (4)–(5) one may replace $d_*$ by $d$ pointwise. With
$\epsilon=1/(1+\bar j)$ this gives

$$
 \boxed{\displaystyle
 \sup_{W_t}\frac{\|F(1)-F(0)\|_1}{\|G\|_1}
       \le 2e^3 p(M)\sqrt{d(1+\bar j)}
      \qquad\big(d(1+\bar j)\le1/4\big).}                           \tag{6}
$$

Even without the condition, the first derivative at $1$ has
normalized norm at most $e^3 p(M)\sqrt{d(1+\bar j)}$ by
Cauchy on radius $1/\sqrt{d(1+\bar j)}$ when $d>0$.
Thus a sparse conditional count can replace the full rank
in this estimate. No uniform count bound is assumed.

## 6. A comparison in the original vacuum units

Use $\beta/\log N$ in a fixed compact positive interval and
$0\le s\le C_0 N^{-2}$. Then

$$
                   d_*\le C_{C_0}\frac{N^4}{b^6 h^2},
$$

because $R\le6N^4/b^4$ and $s/x\le C_0 b/N^2$.
For any fixed $0<\epsilon\le1$, if $b^3h/N^2\to\infty$,
(5) gives for all sufficiently large periods

$$
 \frac1{Z_0}\int \sup_{W_t}\frac{\|F(1)-F(0)\|_1}{\|G\|_1}
                           \,d\mu_\beta
 \le \frac{C_{C_0,\epsilon}N^2}{b^3 h}
         \frac1{Z_0}\int p(\sqrt{1+\epsilon}\,(s1+xP))\,d\mu_\beta .
                                                                         \tag{7}
$$

A common gauge spectator of modulus at most one is allowed.
At fixed $h$ the range for this **absolute comparison in units
of the enlarged positive insertion** is $b/N^{2/3}\to\infty$.
Joint high §4 obtains a relative bound in the norm of the
undilated source after scalar correction at that range and
without correction at $b/N^{4/5}\to\infty$. The distinction
between the denominators matters when $R$ grows.

At $b=N/32$ one can take $h=L_0/b$ with $L_0$ sufficiently
large and $L_0\le b$. The prefactor in (7) is at most
$C_{C_0,\epsilon}/L_0$ independently of $N$. For $s=0$ in
this last case $p(\sqrt{1+\epsilon}\,xP)\le(1+\epsilon)^{R/2}p(xP)$
by the degree bound $R$ and positivity. In fact $\bar j\le R/2$
then, so (6) also applies for large fixed $L_0$.
The positive integrated comparison itself remains to be
bounded. This reduction supplies no absolute low-mode
normalization, terminal limit or milestone change.

[Finite diagnostics](check_overlap_complex_remainder_dec15.py)
test the determinant comparison, contacts, kernel phases,
chiral exchange, count and exponents.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
