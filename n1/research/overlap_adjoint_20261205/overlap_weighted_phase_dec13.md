# High overlap modes and the phase of the full ordinary exterior at unequal weights

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

We prove the [common weight phase and absolute
estimates of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7686224884)
with their [finite tangent checks](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7686233613).
The uniform phase estimate extends to arbitrary
nonnegative terminal site weights, with no upper
bound on any weight.

## 1. Full polynomial

Use [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1** at $N=32\cdot3^i$ for the thermal adjoint
half overlap $D$, periodic links and spatial spin,
antiperiodic time, original positive exponent,
doubled auxiliary division and full smooth gauge
collar $d\mu_\beta$. Keep its $0<h\le1$ split,
ternary width $b\le N/32$, $s_b=(1+b^{-1})/2$,
$x_b=2/(b+1)$ and matrix $K_{\rm hi}$.

Use [contact norm (1)–(4)](overlap_contact_norm_dec13.md)
**f9921d0b30d1b33cee589d0f434ef490b15dbc20** with
a real diagonal weight $W$ constant on the twelve
slots of each tested site. Omit the zero-weight
tags from the matrix calculation. Denote the
remaining prescribed rows by $Q$, with $2R$
coordinates. The full and low ordinary exterior
vectors $F,F_h$ now include $W$, the contact
$G$ with $H=s_b W^2$ and all high scalar factors.
The Hilbert norm $\|\cdot\|_1$ uses the ordered
coefficients in every degree. Set a unit vector
to zero on a field where its polynomial vanishes.
Then, in the actual phases,

$$
 \boxed{\displaystyle
    \left\|\frac{F}{\|F\|_1}-\frac{F_h}{\|F_h\|_1}\right\|_1
       \le\frac{x_b}{2\sqrt2}\|K_{\rm hi}\|_{\rm HS}
       \le \frac{x_b}2\sqrt{R(h^{-2}-1)} .}                          \tag{1}
$$

Here $\|\cdot\|_{\rm HS}$ is the Hilbert–Schmidt
norm. For $W=w\,1$ the first bound can be reduced to

$$
      \frac{w^2\|K_{\rm hi}\|_{\rm HS}}
                          {\sqrt2\,b(1+s_b^2 w^4)} .                 \tag{2}
$$

If there are no positive weights the two sources
are just $p_0$, the massless vacuum, and the
difference is zero.

## 2. The phase after saturating the kernel

Use $F(t)$ obtained from $F_h$ by restoring a real
multiple $t$ of the high quadratic, $0\le t\le1$.
In saturated rows §3 multiplying all tag weights
by $W$ replaces the kernel image by
$\mathcal V_H=H^{1/2}Q\ker D$ and replaces $B$ in
the pole coefficient by $H^{1/2}B H^{1/2}$ after
taking out $x_b$. Rank deficiency forces $F(t)=0$
for every $t$. Otherwise let $\iota$ include the
orthogonal complement of $\mathcal V_H$ in the
tested coordinates. Put $U=H^{1/2}\iota$ and

$$
   T(t)=U^\dagger[1+x_b(K_{\rm lo}+t K_{\rm hi})]U,
        \qquad T'=x_b U^\dagger K_{\rm hi} U .                       \tag{3}
$$

Indeed the most singular kernel term again uses
all its image tags. In an adapted orthonormal
charge basis, what remains is the Gaussian with
skew matrix $A=T(t)C^{-1}$ for the compressed
charge $C$. Its prefactor is a fixed nonzero
complex number times a fixed unit exterior vector
on the image, independent of $t$. This argument
applies also on an empty complement. It preserves
the relative phase of the original polynomials.

On the complement the antiunitary $v\mapsto C^{-1}\bar v$
conjugates $T$ to $T^\dagger$ by the transpose
charge relation. The chirality matrix does the
same since the centered terms are anti-Hermitian
and anticommute with chirality. Both statements
hold for $T'$ as well. Indeed $H$ is spin independent
and $\mathcal V_H$ is invariant under both symmetries.
Their product is therefore an antiunitary commuting
with $T,T^\dagger,T'$ and $T'^\dagger$. The trace
of any real rational expression in these matrices,
when defined, is real by conjugation.

## 3. The Gaussian derivative

For complex skew matrices $A,B$ on the same
coordinates let $g(A)=\exp(\eta^T A\eta/2)$
in odd tags $\eta$. Denote by $g'$ its derivative
at zero in $g(A+zB)$ with $z$ complex. Let
$M=1+A^\dagger A$, $P=1+AA^\dagger$. Using the
inner product conjugate linear on the left,

$$
 \begin{aligned}
 \frac{\langle g,g'\rangle}{\|g\|_1^2}
     &=\tfrac12\operatorname{Tr}(M^{-1}A^\dagger B),\\
 \frac{\|g'\|_1^2}{\|g\|_1^2}
       -\frac{|\langle g,g'\rangle|^2}{\|g\|_1^4}
     &=\tfrac12\operatorname{Tr}(M^{-1}B^\dagger P^{-1} B).
 \end{aligned}                                                       \tag{4}
$$

Indeed unitary skew congruence into independent
pairs gives $\log\|g(A)\|_1^2=\tfrac12\log\det M$.
Take the $z$ derivative and then the $\bar z$
derivative at zero. Holomorphicity gives the
left sides. For the mixed derivative of the
determinant logarithm the middle factor between
$B^\dagger$ and $B$ is $1-AM^{-1}A^\dagger=P^{-1}$.

Take $B=T'C^{-1}$ in (4). The first trace
becomes $\operatorname{Tr}[(1+T^\dagger T)^{-1}T^\dagger T']$
before its factor $1/2$, so it is real by §2.
Consequently the second line of (4) is the squared
speed of the actual unit vector. In fact differentiation
of the normalization subtracts only the square of
the real parallel component, and that is the full
parallel square here. The fixed image factor
and any fixed complex phase preserve this speed.

## 4. No loss from unequal weights

By (3), $T+T^\dagger=2U^\dagger U$. Therefore

$$
       1+T^\dagger T\ge2U^\dagger U,\qquad
       1+T T^\dagger\ge2U^\dagger U
$$

by expanding both squares of $1-T$. Thus each of
$U(1+T^\dagger T)^{-1/2}$ and $U(1+T T^\dagger)^{-1/2}$
has operator norm at most $1/\sqrt2$. Removing the
unitary charge in the second line of (4) yields
the speed

$$
   \tfrac1{\sqrt2}\|(1+TT^\dagger)^{-1/2}T'
                           (1+T^\dagger T)^{-1/2}\|_{\rm HS}
       \le\tfrac{x_b}{2\sqrt2}\|K_{\rm hi}\|_{\rm HS}.
$$

Integrate from zero to one. Use
[quadratic restoration §1](overlap_quadratic_restoration_dec13.md)
**3884d7539f9c773d7aea2d245f5d59cf9ec483e9** for the last bound of (1).
At common weight $H=s_b w^2\,1$, the two positive
matrices before inversion are at least
$(1+s_b^2 w^4)1$ since $T-s_b w^2\,1$ is
anti-Hermitian. Substituting (3) gives (2).
The same real-trace calculation applied with $A,B$
both multiplied by any real scalar shows that
$\langle [F(t)]_{2a},[F'(t)]_{2a}\rangle$ is real
in **every** ordinary degree. Indeed take separate
coefficients of the resulting real polynomial in
the common scalar, after clearing the squared norm.
The fixed image only shifts its degrees.

## 5. Absolute error at common weight

For $W=w\,1$, set
$x=w^2/(b\sqrt{1+s_b^2 w^4})\le x_b$ and
$L_h(t)=\int p_h(t x)\,d\mu_\beta/Z_0$ with the
original $Z_0=\int p_0\,d\mu_\beta$. Let $\delta>0$,
$d=\sqrt{1+\delta}$ and $c=R x^2(h^{-2}-1)/2$.
Then

$$
 \boxed{\begin{aligned}
  \frac1{Z_0}\int\frac{\|F-F_h\|_1}{\|G\|_1}\,d\mu_\beta
     \le{}&\frac{x_b}2\sqrt{R(h^{-2}-1)}\,L_h(1)\\
           &+e^{(1+\delta^{-1})c}L_h(d)-e^{-c/\delta}L_h(1/d).
 \end{aligned}}                                                       \tag{5}
$$

Indeed the norms divided by $\|G\|_1$ are $p(x)$
and $p_h(x)$ by contact norm (1).
Quadratic restoration (1) puts both between
$e^{-c/\delta}p_h(x/d)$ and
$e^{(1+\delta^{-1})c}p_h(dx)$ by nonnegativity
of the low mass coefficients. For two vectors
subtract the smaller norm times each unit vector
first. The remaining difference has norm the
absolute difference of the norms. This proves
(5) with (1), including fields of zero norm.

The right side increases weakly in $x$ since
the difference of the two scaled low polynomials
does and both exponential costs widen the interval.
Thus the same bound at $x_b$ covers every common
weight. This result still requires the actual
low integral, including its variation across the
two arguments. For unequal weights (1) itself
is independent of any low estimate.

[Exact checks](check_overlap_weighted_phase_dec13.py)
test the skew derivative, its phase, the two
weighted contractions and the common-weight gain.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
