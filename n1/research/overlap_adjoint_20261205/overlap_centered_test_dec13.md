# An exact fourth-response test for the full bounded probe class

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **160addf3f62372f35f9bef81ad3b6382faa6ed7f**.

## 1. The cancellation to retain

Keep the [fourth response and probe class §1](overlap_fourth_response_dec13.md)
**4f7fa838ded65a7e19e92a4ebf1567b3e84b1313**
on the same thermal adjoint half overlap, positive
Majorana exponent, original gauge density $\omega$,
first coarse links and frames $y$, and remaining hard
variables $h$. Fix $N=32b$, $b=3^i\ge3$ and finite
$\beta$ on that family. Use either the unrestricted
integral or the integral at prescribed terminal
products $W$. Let $p_0,p_2$ denote the constant and
quadratic mass coefficients of the physical Pfaffian,
$z_0,z_1$ their hard integrals against $\omega\,dh$,
and $h_0,h_1$ their normalized hard means where
defined. Set $\rho(y)=\max_h\omega(y,h)$,
$U=\{\rho>0\}$. At a fixed $y$ use two independent
hard arguments for the antisymmetric product

$$
 A(h,h')=p_2(h)p_0(h')-p_0(h)p_2(h').
$$

Use the [finite hard derivatives §§1–3](overlap_hard_jets_dec13.md)
**b7e0a41127edc8aa2d41653fb5dc53826eb0e506**
for $p_0$ and for $A$ in the two arguments, with
derivative norms $J_0$ and $K$ at the restored
centered comparison and its diagonal pair respectively.
For $A$ include all words in both sets of hard
directions up to stabilization. Define

$$
         F_*(y)=\frac{K(y)^2}{J_0(y)^3}
          \quad (y\in U,\ J_0(y)>0)
$$

and take it to be zero elsewhere. The following
conditions are equivalent at this cutoff.

1. $F_*$ passes [the polynomial volume test (3)](overlap_majorant_test_dec13.md)
   **3309da2d374cd05c7c7c9ef92bb45dedbba7e270**
   with $F_*$ in place of $F$.
2. For **every hard quaternion monomial** $f$ the
   fourth-order loss
   $I(f)=\int_{\{z_0 z_1>0\}}(z_1^2/z_0)|h_1(f)-h_0(f)|^2\,dy$
   is finite. A monomial is one product of nonnegative
   integer powers of the real hard link coordinates.
3. The supremum of $I(f)$ over jointly measurable
   readings with $|f|\le1$ is finite.
4. For every bounded probe $f_m$ analytic on a common
   complex mass disk with uniform bound there, its
   unnormalized integrated first conditional variance
   is four times continuously differentiable with
   Hölder fourth derivative through zero. The exponent
   can be chosen independently of the probe.

Consequently the universal statement is semialgebraic
in $W$ and independent of finite $\beta$. The monomials
test the mathematical probe class. No identification
of arbitrary monomials with physical spinor rows is
needed. Passing implies regularity for the original
first lift. Failure need not imply failure for that
specific lift. The test has not been evaluated on
the whole lattice.

## 2. Exact norm of the centered numerator

Suppress the fixed $y$ and put
$L(h)=z_0p_2(h)-z_1p_0(h)$,
$T=\int\omega(h)|L(h)|\,dh$. Integrating $A$ in its
second variable against the gauge density gives $L$.
On $z_0>0$,

$$
 z_0 A(h,h')=L(h)p_0(h')-p_0(h)L(h'),\qquad
 T\le\iint \omega(h)\omega(h')|A(h,h')|\,dh\,dh'\le 2T .            \tag{1}
$$

The inequalities follow by the triangle inequality
and nonnegativity of $p_0$. At $z_0=0$ both integrals
are zero. With $z_0 z_1>0$, the difference of means
is $\int\omega L f\,dh/(z_0 z_1)$. Hence

$$
 \boxed{\displaystyle
       \sup_{|f|\le1} I(f)
            =\int_{\{z_0>0\}}\frac{T^2}{z_0^3}\,dy .}               \tag{2}
$$

One measurable choice $f(y,h)=\operatorname{sign}L(h)$,
zero at zero, attains equality even for infinite
integrals. The coefficients are real on the support.
When $z_1=0$, $p_2$ vanishes almost everywhere under
that gauge weight and $T=0$.

For every $\epsilon>0$ there are positive constants
with

$$
          c_\epsilon\rho^{2+\epsilon}K\le T
                               \le C\rho^2 K\qquad(y\in U).          \tag{3}
$$

Indeed the polynomial differential system for $A$
uses the two independent positive square roots and
inverse Sylvester maps of the hard derivative proof.
The pair of gapped hard paths connects each supported
pair to the diagonal comparison with bounded length
at fixed $N$. Thus the full derivative list has norm
between $cK$ and $CK$ there, and the next derivatives
are bounded by $CK$. For the lower estimate use the
two hard balls of radius $r=c_\eta\rho^\eta$ at the
same maximizing point, each having weight at least
$\rho/2$. In real hard dimension $d$ per copy, the
Taylor argument of that proof gives an integral of
$|A|$ at least $c K r^{2d+l}$ on the pair, with $l$
the stabilization length. It uses the integral of
the absolute value of the polynomial and absorbs
the remainder. No sign assumption on $A$ is needed.
Take $\eta(2d+l)\le\epsilon$ and apply (1).
For the upper estimate integrate the pointwise bound.

## 3. An endpoint gain and the moving reading

On compact subsets of $U$ the integrand in (2)
is comparable to $F_*$ by (3) and the two bounds
on $z_0$ in the hard derivative proof. Thus 3 implies
local integrability there, equivalent to 1 by the
volume proof §§2–4. Conversely that proof applied
to the semialgebraic function $F_*$ gives some
$q>1$ with $\int_U\rho^{1/2} F_*^q\,dy<\infty$.
It also gives $\int G^\lambda\,dy<\infty$ for
some $\lambda>0$, with $G=1/J_0$ on $U\cap\{J_0>0\}$
and zero elsewhere. Choose $\gamma>0$ with
$(1+\gamma/2)/q+\gamma/(2\lambda)<1$. On $z_0>0$
use the upper bound in (3) and the lower bound on
$z_0$ with $\epsilon=1/(6+4\gamma)$ to obtain

$$
 z_0\left(\frac{T}{z_0^2}\right)^{2+\gamma}
       \le C \rho^{1/2}
               \frac{K^{2+\gamma}}{J_0^{3+2\gamma}}
       = C \rho^{1/2} F_*^{1+\gamma/2}G^{\gamma/2}.                  \tag{4}
$$

Hölder makes the right side integrable. This proves
3 under condition 1 by (2) and the finite measure
$z_0\,dy$.

To obtain 4, in §5 of the volume proof the only
first-label numerator after dividing by $z_0$ and
the complex mass squared is

$$
       \frac{z_1}{z_0}\big(h_1(f_\zeta)-h_0(f_\zeta)\big)
                    =\frac{1}{z_0^2}\int\omega L f_\zeta\,dh .
$$

Use zero for this expression if $z_1=0$. Its modulus
is at most $\|f_\zeta\|_\infty T/z_0^2$ and its
difference from the zero-mass value is at most
$C|\zeta| T/z_0^2$ by Cauchy's bound. Thus (4)
supplies both uses of the exponent $2+\gamma$
for this factor and its reflected conjugate.
The denominator estimate still uses only exponent
$1+\delta$ for the sum of coefficient ratios from
[the fractional proof §§3–4](overlap_fractional_fibers_dec13.md)
**bd683fe679ea957933f596c60816f7427e81fba2**.
The higher numerators and the strata with $z_0=0$
are unchanged. The cross term, denominator error
and Cauchy bounds therefore give (5) of the volume
proof with loss coefficient $I(f_0)$ for every such
probe. If the zero-mass partition is positive the
same regularity holds after normalization.
Condition 4 implies 2 by taking a mass-independent
monomial and applying the fourth-response limit (1).
A four times differentiable variance has a finite
Taylor coefficient there. An infinite negative
limit after the given polynomial subtraction cannot
arise from different lower coefficients here.
Indeed for a constant-in-mass reading the variance
is even, the linear and cubic subtractions are zero,
and the constant and quadratic coefficients agree
by the fractional proof.

## 4. A polynomial witness to failure

Suppose 1 fails. There is a compact subset of $U$
where the integral of $F_*$ diverges, by the volume
criterion. On that subset restrict to $z_0>0$ and
$K>0$. Consider the functions of $h$ given by
$g_y=\omega L/K$, extended by zero off the gauge
support. Their $L^1(dh)$ norms are bounded below by
a common positive constant by (3). They are uniformly
bounded and equicontinuous. Indeed $L$ and each
first hard derivative of $L$ are bounded in modulus
by $CK$ on the support by integrating the corresponding
bound for $A$ in the second argument. The weight
and its derivatives are bounded, and vanish to all
orders where the weight is zero. For each fixed $y$
the product extends smoothly by zero since the support
lies inside the open gap set. The uniform first
derivative bound gives equicontinuity.

Their closure in the uniform norm is compact by
Arzelà–Ascoli, and contains no zero by the lower
bound. Each function in this closure has nonzero
integral against some real coordinate monomial.
Otherwise by uniform polynomial approximation on
the compact hard manifold it is orthogonal to itself.
Here real coordinate polynomials form a unital
point-separating algebra, so the real Stone–Weierstrass
theorem applies. By continuity and compactness there
are finitely many monomials such that the maximum
of the absolute pairings is bounded below by a
common positive constant. For this finite list
$\mathcal P$ we have pointwise on the restricted set

$$
 \sum_{f\in\mathcal P\ \mathrm{monomials}}
          \frac{|\int \omega L f\,dh|^2}{z_0^3}
       \ge c\frac{K^2}{z_0^3}\ge c' F_* .
$$

Consequently some single monomial has infinite loss.
This proves 2 implies 1. No bound on the degree of
that witness, nor any assertion that it occurs in
the prescribed physical reading, follows.

[Finite checks](check_overlap_centered_test_dec13.py)
test the exact signed optimum, the two-copy comparison,
cancellation, monomial witnesses and the exponent gain.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
