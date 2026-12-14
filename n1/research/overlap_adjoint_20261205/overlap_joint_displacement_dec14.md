# A square-root rank estimate for the whole overlap contact and a finite terminal test

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact checks. 14 December 2026, Los Angeles.
Input main **7a038c7d8093a3654e7c7b6b8106b8771df52725**.

## 1. Comparing all the original weights at once

Keep [complex contact (1)–(5)](overlap_joint_complex_contact_dec14.md)
**3747304b6640e4e8f13cf361193d6b7e5b6367ec**.
Take the original thermal adjoint half overlap at physical
mass zero, positive exponent, charge $C$, auxiliary divisor
$\operatorname{Pf}(-C)$ and smooth gauge collar $d\mu_\beta$.
Use periodic gauge and spatial spin, antiperiodic time,
$N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in a compact
positive interval. At any ternary width $1\le b\le N/32$
take any nonempty set of tested sites, $2R$ complex terminal
coordinates of $\chi_b$, $P=Q^TQ$ for their original
transported coisometry, $x=2/(b+1)$ and $s_b=(1+b^{-1})/2$.

Use the complete undivided polynomial $F(s,W_t)$ of
[mixed normalization §1](overlap_mixed_normalization_dec14.md)
**08012032d23edca6f72ad207a18ce7b22dd0fdd8**
with fine weight $\sqrt s$ on all independent gluino and
auxiliary tags. Use arbitrary finite nonnegative weights
$W_t$ constant on each terminal charge pair. The Hilbert
coefficient norm is $\|\cdot\|_1$. The whole contact
$G(s,W_t)$ includes the pure fine, auxiliary, mixed and
terminal factors. Write $G_t=G(0,W_t)$ and

$$
 J(s,W_t)=\frac{\|F(s,W_t)\|_1}{\|G(s,W_t)\|_1},\qquad
 p_*=p(xP),\qquad m_s=\frac{s}{\sqrt{1+s^2}},\qquad
 H=p(xP+m_s(1-P)).
$$

Here $p$ is the untagged mass polynomial on $\lambda+\chi$.
The massless vacuum integral is $Z_0=\int p(0)\,d\mu_\beta$.
Put $u=R(s/x)^2$. At each field and $0\le s\le x$,

$$
 \boxed{\begin{aligned}
 J(s,W_t)&\le e^u H,\\
 \sup_{W_t}|J(s,W_t)-J(0,W_t)|
   &\le e^u(H-p_*)+(e^u-1+4\sqrt u\,e^u)p_* .
 \end{aligned}}                                                     \tag{1}
$$

The first bound is imported. The second estimates
displacement at the **same** arbitrary weights including
zero entries. The complementary mass remains at $m_s$.
In particular the linear terminal cost is $\sqrt R\,s/x$.
Simply increasing every positive terminal mass from $x$
to $x+s$ in the positive polynomial can cost
$(1+s/x)^R$.

For any common terminal value $t=s_bW_t^2>0$ on all
tested pairs we also have

$$
           J(s,W_t)\ge (1+t^{-2})^{-R/2}p_* .                        \tag{2}
$$

## 2. A phase common to all terminal monomials

In the completed real frame the exact norm ratio is
$|p(M)|$ by complex contact §2. Its two-copy identity
uses the [November polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**.
The safe sign is a self-adjoint involution. Thus
$2D-1$ is unitary, with the singular case of $D$
retained by continuity of the undivided coefficients.
On a positive chirality line of terminal value $t$
the complex mass is

$$
 \ell_s(t)=\frac{s+xt+i s(1-x)t}{1-s(1-x)t+i(s+t)} .
$$

Use the conjugate on negative lines and $t=0$ on the
complement. Then $|\ell_s(0)|=m_s$ and
$|\ell_s(t)|\le x e^{(s/x)^2}$ by complex contact (3).
All coefficients of $p$ are nonnegative. The total
cost of monomials involving any complementary line
is at most $e^u(H-p_*)$, and they vanish at $s=0$.

On the terminal lines put $d=1-x$,
$f=(1+i d t)/(1+it)=d+x/(1+it)$,
$\rho=(1+t^2)^{-1/2}$ and
$c=\ell_s(\infty)/\ell_0(\infty)$. Then

$$
 \begin{aligned}
 \ell_s(t)&=\ell_0(t)+\frac{s f^2}{1+i s f},
 \qquad c=1+\frac{i s d^2}{x(1+i s d)},\qquad
      1\le|c|\le e^{(s/x)^2},\\
 \ell_s(t)-c\ell_0(t)
   &=s\left[\frac{(f-d)(f+d+i s f d)}
                     {(1+i s f)(1+i s d)}
              +\frac{d^2}{(1+i s d)(1+it)}\right],\\
 |\ell_s(t)-c\ell_0(t)|&\le4s\rho,\qquad
 |\ell_0(t)|=x\sqrt{1-\rho^2}.
 \end{aligned}                                                       \tag{3}
$$

Indeed $|f|\le1$, its imaginary part is nonpositive,
$|f-d|=x\rho$ and both denominators involving $s$ have
modulus at least one. The lower bound on $|c|$ follows
by taking $t\to\infty$ in

$$
 |\ell_s(t)|^2
   =1-\frac{1+(1-x^2)t^2}
            {1+t^2+2sxt+s^2[1+(1-x)^2t^2]}
   \ge|\ell_0(t)|^2 .
$$

Take any monomial of degree $k\le R$ supported on
terminal lines and order its factors. Telescope the
change from the factors at $s$ to $c\ell_0$ or their
conjugates. In every summand keep the reduction
$\sqrt{1-\rho_i^2}$ on the preceding changed factors.
The sum of the absolute errors on this product is at most

$$
 4(s/x)x^k e^u\sum_{j=1}^{k}
      \rho_j\prod_{i<j}\sqrt{1-\rho_i^2}
 \le 4(s/x)x^k e^u\sqrt{k}.
$$

The sum is over the ordered factors. The squares of
its summands telescope to $1-\prod_i(1-\rho_i^2)$.
By [occupation (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**
the difference between positive and negative mark counts
is fixed by the two projection ranks. Hence the phase
contributed by $c$ and its conjugate is **common**
to every pure terminal monomial. Its removal leaves
the additional factor $|c|^k$, between $1$ and $e^u$.
Summation against the positive coefficients and the
reverse triangle inequality prove (1).

For (2) rotate $\ell_s(t)$ to its positive modulus
on positive lines and use the opposite phase on negative
lines. The complementary positive chirality mass becomes
$z+i v$ with $z\ge0$, because $\ell_s(0)$ and $\ell_s(t)$
are both in the closed fourth quadrant. For the latter
fact use the compression of $(1+iU)^{-1}$ by a real
column in complex contact §2 with positive contact
matrix $U$. The negative mass is the conjugate.
By the Hermitian determinant argument in complex
contact §4, removing $iv$ and its opposite cannot
increase the modulus. Explicitly after compressing
off $\ker(1-D)$ and multiplying the mass form by
chirality, the imaginary change is $iv$ times the
positive compression of $1-P$. For Hermitian $B$
and $A\ge0$, $|\det(B+i v A)|\ge|\det B|$ by the
real eigenvalues of $A^{1/2}B^{-1}A^{1/2}$ at invertible
$B$, followed by continuity. Positivity now allows
dropping $z$, leaving $p(|\ell_s(t)|P)$. Use (3)
and degree at most $R$ to get (2).

The square root in (1) is required by these algebraic
hypotheses. In a balanced chiral projection model take
$D=0$ on $R$ tested pairs and the identity off them.
Take $R$ even and $x\le1/2$. Then $H=p_*=x^R$ and
$J(s,W_t)=|\ell_s(t)|^R$ at the common test. Direct
differentiation at $t=\sqrt R$ gives

$$
 \left.\frac{1}{p_*}\frac{d J}{ds}\right|_{s=0}
 =(1+1/R)^{-R/2}\frac{\sqrt R}{x}
                 \left(1-\frac{x^2R}{1+R}\right).
$$

This model tests the projection identities alone. No
such gauge background is assumed to be realizable.

## 3. A positive calibration uniform in the number of tested rows

Suppose $12V\ge192(2R)$, in particular at every
$b\ge9$. Fix $0<\lambda\le1/2$ and solve for the
positive complementary mass $m$ at terminal mass $x$
by setting the mean complementary mass degree $B$
in the integrated polynomial $p(xP+m(1-P))$ equal
to $\lambda$. Use all its coefficients as the law
on monomials and gauge fields. For all sufficiently
large $N$ this has a unique solution in $(0,x)$,
and

$$
 \begin{aligned}
 V m^2 &\le (512/12)\lambda,\qquad
       s=m/\sqrt{1-m^2}\le x,\\
 T&=\frac1{Z_0}\int p_*\,d\mu_\beta,\qquad
 T\le\frac1{Z_0}\int H\,d\mu_\beta\le T/(1-\lambda).
 \end{aligned}                                                       \tag{4}
$$

Indeed the rank argument of
[fixed complement (4)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**
only uses this dimension inequality. The change of
the inverse under the terminal mass has rank at most
$2R$, so its Hermitian part changes by rank at most
$4R$. On the remaining complementary subspace use
the homogeneous lower matrix $m^2D^\dagger D(1-D^\dagger D)$
of trace at least $12V m^2/128$ before compression and
operator norm at most $m^2/4$. Losing at most $6R$
directions and taking half the trace gives
$\mathbb E B\ge 12V m^2/512$ as there. At $m=x$ this
tends to infinity uniformly since $x\ge1/b$. At zero
the mean is zero. Strict increase at positive mass
follows from the variance and the positive term with
$B=0$. This step needs no bound on the terminal mean
and permits $\lambda$ independent of $R$. The first
line now follows as $x\ge1/b$ and $b\le N/32$.
Finally the probability of $B>0$ is at most $\lambda$,
giving (4).

With $s$ from (4), $u\le C\lambda/b^2$ by $R\le6V/b^4$.
Consequently at $t=\sqrt{R/\lambda}$ on every terminal
pair, writing $W_*$ for this finite test,

$$
 \boxed{\begin{aligned}
 e^{-\lambda/2}T&\le
 \frac1{Z_0}\int J(s,W_*)\,d\mu_\beta
 \le\frac1{Z_0}\int\sup_{W_t}J(s,W_t)\,d\mu_\beta
 \le\frac{e^{C\lambda/b^2}}{1-\lambda}\,T,\\
 \frac1{Z_0}\int\sup_{W_t}|J(s,W_t)-J(0,W_t)|\,d\mu_\beta
 &\le C(\lambda+\sqrt\lambda/b)\,T .
 \end{aligned}}                                                      \tag{5}
$$

Use (1),(2),(4) and $\log(1+\lambda/R)\le\lambda/R$.
The same bounds hold at all smaller fine weights by
monotonicity of $H$ and the upper estimates on $u$.

## 4. Returning to the difference of original polynomials

For $s$ at most the calibrated squared weight of §3
also require $R s x\le1$. With just the original terminal
contact in the divisor we have

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\sup_{W_t}
   \frac{\|F(s,W_t)-F(0,W_t)\|_1}{\|G_t\|_1}\,d\mu_\beta
   \le C T\,(\lambda+\sqrt\lambda/b+R s x)^{1/2}.}                   \tag{6}
$$

Indeed mixed normalization §2 gives
$1\le\|G(s,W_t)\|_1/\|G_t\|_1\le\exp(6Vs^2+R s x/2)$
by multiplying the exact pair determinants. This is
bounded here, and its excess costs $C(\lambda+R s x)$.
By (5) the integrated supremum of the difference of
norms in terminal contact units therefore costs
$C T(\lambda+\sqrt\lambda/b+R s x)$.
The squared norm of the difference equals the difference
of squared norms by orthogonality in fine degree.
Factor and apply Cauchy–Schwarz using the first line
of (5) for the sum. This proves (6). No constants in
(4)–(6) grow with rank. For example if $b\ge N^{2/5}$,
then $R s x\le C\sqrt\lambda N^2/b^5\le C\sqrt\lambda$
and (6) costs $C T\lambda^{1/4}$ at small $\lambda$.

[Exact checks](check_overlap_joint_displacement_dec14.py)
cover the phase removal, products, rank cost, calibration
and finite test. These bounds are relative to the pure
terminal integral. They leave its absolute boundedness
in the massless vacuum units open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
