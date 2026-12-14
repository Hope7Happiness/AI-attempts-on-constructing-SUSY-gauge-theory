# Restoring the high overlap modes in the original scalar and all contact errors

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

We prove [the quadratic comparison of Li Botao
and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7685283634)
with the [joint finite diagnostics](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7685293660).
The following version removes the dilation on the
forced kernel factors and charges only the high
matrix acting on the remaining rows.

## 1. The full field

Keep [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1**, the full thermal adjoint
half overlap $D$, $N=32\cdot3^i$, periodic gauge
and spatial spin, antiperiodic time spin, the
positive Majorana exponent, the original doubled
auxiliary division, and the smooth gauge measure
$d\mu_\beta$. Keep $2R$ prescribed rows $Q$ at
ternary width $b\le N/32$, $s_b=(1+b^{-1})/2$,
$x_b=2/(b+1)$, and $0<h\le1$. Write $p(x),p_h(x)$
for the full and low scalars at $xQ^TQ$ with
the same high vacuum factors, $p_0=p(0)$.
Let $2r=\dim\ker D$.

For $K_{\rm hi}=Q(D^{-1}-1)(1-\Pi_h)Q^T$
with $\Pi_h$ the spectral projection of $|D|$
through $h$, use only the indicated high inverse.
Let $J$ be the compression of $K_{\rm hi}$ to
$(Q\ker D)^\perp$. For the squared Hilbert–Schmidt
norm $H_2=\operatorname{Tr}(K_{\rm hi}^\dagger K_{\rm hi})$,

$$
    \operatorname{Tr}(J^\dagger J)\le H_2\le 2R(h^{-2}-1).
$$

Indeed $\|(D^{-1}-1)u\|^2=(v^{-1}-1)\|u\|^2$
on a high space with squared singular value $v$
by the circle identity. The maps $Q^T$ and the inclusion
of the complement are isometries. Their adjoints
are contractions.

For $x\ge0$, $\delta>0$, put $d=\sqrt{1+\delta}$.
Then, with all fourth roots positive,

$$
 \boxed{\displaystyle
   \frac{d^r p_h(x/d)}
    {\det(1+x^2 J^\dagger J/\delta)^{1/4}}
       \ \le\ p(x)\ \le\
   d^{-r} p_h(dx)
        \det(1+(1+\delta^{-1})x^2 J^\dagger J)^{1/4}.}               \tag{1}
$$

If $Q$ fails to be injective on $\ker D$, all
three expressions vanish. Otherwise write $A$ for
the compression of $K_{\rm lo}$ from saturated
rows to the same complement. For any matrices
$S,T$ of the same size the nonnegative square
of $\sqrt\delta S-T/\sqrt\delta$ gives

$$
  (S+T)^\dagger(S+T)\le
          (1+\delta)S^\dagger S+(1+\delta^{-1})T^\dagger T .
$$

For positive semidefinite $X,Y$ use

$$
 \frac{\det(1+X+Y)}{\det(1+X)}
       =\det(1+Y^{1/2}(1+X)^{-1}Y^{1/2})\le\det(1+Y).
$$

This is the rectangular determinant identity,
then eigenvalue monotonicity since $(1+X)^{-1}\le1$.
Take $S=xA,T=xJ$ and use saturated rows (1) at
$t=x/x_b$. The factor $\omega t^r$ there stays
unchanged when we replace $x$ by $dx$ only in
the determinant. This gives the right inequality
with $d^{-r}$. For the left take $S=x(A+J)/d$,
$T=-xJ/d$. Now $(1+\delta^{-1})/d^2=1/\delta$.
No step divides by an insertion polynomial.

## 2. Contact subtraction

Set $Z_0=\int p_0\,d\mu_\beta$ and

$$
    T=\frac1{Z_0}\int p(x_b)\,d\mu_\beta,\qquad
    L_h(t)=\frac1{Z_0}\int p_h(t x_b)\,d\mu_\beta.
$$

Using $\log(1+y)\le y$ at $y\ge0$ and $d\ge1$
in (1) proves

$$
 \boxed{\displaystyle e^{-R x_b^2(h^{-2}-1)/(2\delta)}L_h(1/d)
          \le T\le e^{(1+\delta^{-1})\tfrac12 R x_b^2(h^{-2}-1)}L_h(d).}                    \tag{2}
$$

For the ordinary source $F$ of $\chi_b$, its noise
and direct contact $G$ together, take the original
degree norm $N_a$ with divisor $s_b^a\sqrt{\binom R a}$,
$0\le a\le R$. By
[ordinary degrees (1)–(2)](overlap_ordinary_degrees_dec13.md)
**267cf8fcbc8ae51faf3076381eb5244caede2cf7**, the squared norm
is between $p_0^2$ and $p(x_b)^2$, and the real
inner product with $G$ in these units is at least
$p_0$. Thus $N_a(F-p_0G)^2\le p(x_b)^2-p_0^2$.
Cauchy–Schwarz on the two nonnegative factors
$p(x_b)-p_0,p(x_b)+p_0$ gives

$$
 \boxed{\begin{aligned}
  1\le \frac1{Z_0}\int N_a(F)\,d\mu_\beta &\le T ,\\
  T-1\le\max_{0\le a\le R}\frac1{Z_0}\int N_a(F-p_0G)\,d\mu_\beta
                 &\le\sqrt{(T-1)(T+1)} .
 \end{aligned}}                                                       \tag{3}
$$

The lower bound uses $N_R(F)=p(x_b)$ and the
reverse triangle inequality. In particular simultaneous
vanishing of the integrated errors is equivalent to
$T\to1$. This includes all zero-mode contributions.

## 3. Growing ranks

On all terminal sites $R=6(N/b)^4$, so

$$
     \tfrac12 R x_b^2(h^{-2}-1)=\frac{12N^4(h^{-2}-1)}{b^4(b+1)^2}.
$$

For fixed $0<h<1$ with $b$ between fixed positive
multiples of $N^\alpha$, this quantity is between
fixed positive multiples of $N^{4-6\alpha}$.
At fixed $\delta$ the upper multiplier in (2)
is bounded when $\alpha\ge2/3$. In contrast the
linear estimate $(1+x_b/h)^R$ from ordinary
degrees (4) has bounded multiplier precisely at
$\alpha\ge4/5$, by $y/(1+y)\le\log(1+y)\le y$.
For (2) to imply $T\to1$ it suffices that
$\tfrac12 R x_b^2(h^{-2}-1)(1+\delta^{-1})\to0$ and $L_h(d)\to1$.
In the latter integral each low mass order $2j$
carries exactly $(1+\delta)^j$ times its value
at $x_b$. On each field (1) only charges
$(1+\delta)^{j-r/2}$ in the upper bound.
The original low polynomial at physical scale
remains to be estimated.

[Exact checks](check_overlap_quadratic_restoration_dec13.py)
test the two determinant comparisons, kernel
cost, contact bounds and equality at the top.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
