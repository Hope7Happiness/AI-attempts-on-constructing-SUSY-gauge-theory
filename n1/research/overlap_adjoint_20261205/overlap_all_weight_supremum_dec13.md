# The exact supremum of the contact-normalized overlap exterior over all site weights

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. The scalar at the original terminal scale

Use [weighted phase §§1–2](overlap_weighted_phase_dec13.md)
**ffd95467b92ed25d5cc8d2b91951e63679ef0f14**, [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1** and
[contact norm (1)–(4)](overlap_contact_norm_dec13.md)
**f9921d0b30d1b33cee589d0f434ef490b15dbc20**.
Keep the full thermal adjoint half overlap $D$ on
$N=32\cdot3^i$, periodic links and spatial spin,
antiperiodic time spin, original positive exponent,
auxiliary division and smooth gauge collar $d\mu_\beta$.
Use the same tested rows $Q$ on any nonempty set
of terminal sites, $2R$ coordinates at ternary width
$b\le N/32$, $s_b=(1+b^{-1})/2$, $x_b=2/(b+1)$.
Unlike a restriction to the positive support, the
row set in the formulas below stays fixed even at
zero weights.

Let $W$ range over all finite nonnegative diagonal
site weights, the same on the twelve slots of each
site. Let $F(W)$ be the ordinary weighted source
of $\chi_b$, $G(W)$ its contact with $H=s_bW^2$,
$\|\cdot\|_1$ the Hilbert norm on all coefficients,
$p_0$ the massless vacuum and $p(x_b)$ the full
doubled mass insertion at $x_b Q^T Q$. Then on
each gauge field,

$$
 \boxed{\displaystyle
  \sup_W\frac{\|F(W)\|_1}{\|G(W)\|_1}
     =\lim_{w\to\infty}\frac{\|F(w\,1)\|_1}{\|G(w\,1)\|_1}
     =p(x_b).}                                                       \tag{1}
$$

For the low factor $F_h(W)$ retaining the full
high scalar the same equality holds with $p_h(x_b)$
at any spectral split $0<h\le1$. The estimate is
uniform when some weights tend to zero while others
grow. There is no factor depending on their ratio.

## 2. A weighted determinant

Let $A$ be positive definite and commute with a
Hermitian involution $\Gamma$. Suppose $X$ anticommutes
with $\Gamma$. No adjoint symmetry of $X$ is needed.
Write $T=A^{1/2}(1+X)A^{1/2}$. Then

$$
 \boxed{\displaystyle
      \det(1+T^\dagger T)
         \le\det(1+A^2)\det(1+X^\dagger X).}                        \tag{2}
$$

Indeed use two copies and put

$$
 D_0=\begin{pmatrix}1&-A\\ A&1\end{pmatrix},\qquad
 U=\begin{pmatrix}A^{1/2}&0\\0&A^{1/2}\end{pmatrix},\qquad
 B=\begin{pmatrix}0&-X^\dagger\\X&0\end{pmatrix}.
$$

The determinant on the left of (2) is
$\det(D_0+UBU)$ by the Schur complement. Its
ratio to $\det(1+A^2)$ is $\det(1+Y)$ with
$Y=UD_0^{-1}UB$ by cyclic interchange.
The factor $UD_0^{-1}U$ has squared singular
values those of $A^2(1+A^2)^{-1}$ twice, hence
$Y^\dagger Y\le B^\dagger B$. Moreover $Y$
anticommutes with $\operatorname{diag}(\Gamma,\Gamma)$.
Thus

$$
 \begin{aligned}
 |\det(1+Y)|^2
    &=|\det(1-Y^2)|\\
    &\le\det(1+Y^\dagger Y)\le\det(1+B^\dagger B)
      =\det(1+X^\dagger X)^2 .
 \end{aligned}
$$

For the first inequality apply Cauchy–Schwarz
to the lists of maximal minors of the columns
$\binom{1}{Y}$ and $\binom{1}{-Y^\dagger}$.
Their cross Gram determinant has modulus
$|\det(1-Y^2)|$, and their two Gram determinants
are equal. This proves (2).

## 3. The kernel cost at unequal weights

Use $2r=\dim\ker D$, $\mathcal V=Q\ker D$,
$\mathcal W=\mathcal V^\perp$ and the coefficient
$\omega$ of saturated rows (1). For complex $z$
write $F(z,W)$ for the weighted polynomial with
the high quadratic multiplied by $z$, so
$F(0,W)=F_h(W)$, $F(1,W)=F(W)$. At deficient
image rank these polynomials and both scalars
in (1) vanish. Assume full image rank and
first take every weight positive. Write $H$
in the order $\mathcal V,\mathcal W$ and define
the Schur complement on $\mathcal W$ by

$$
      A=H_{22}-H_{21}H_{11}^{-1}H_{12}.
$$

It is positive and commutes with chirality.
The restriction $H_{11}$ is also positive.
Use determinant one on a zero-dimensional block.
With $L,E$ the **unweighted** compressed matrices
including $x_b$ in saturated rows (1), put
$X=L+zE$ on $\mathcal W$. Then

$$
 \boxed{\displaystyle
 \frac{\|F(z,W)\|_1}{\|G(W)\|_1}
      \le \omega\det(1+X^\dagger X)^{1/4}.}                         \tag{3}
$$

To check the kernel factor, the top wedge on
$\mathcal V$ acquires the volume of $H^{1/2}$
there, namely $\sqrt{\det H_{11}}$, after
replacing $s_b^{1/2}1$ by $H^{1/2}$ on the
individual tags. Thus its coefficient has
modulus $\omega\sqrt{\det H_{11}}$. As in
weighted phase (3), let $\iota$ include
$(H^{1/2}\mathcal V)^\perp$ in the output.
The range of $H^{1/2}\iota$ is $\mathcal W$
by orthogonality and dimension. Its product
with its adjoint is

$$
    H^{1/2}\iota\iota^\dagger H^{1/2}
      = H-\binom{H_{11}}{H_{21}}H_{11}^{-1}
                                 \begin{pmatrix}H_{11}&H_{12}\end{pmatrix}
      =\begin{pmatrix}0&0\\0&A\end{pmatrix}.
$$

Use the orthogonal projection onto the columns
of $H^{1/2}$ from $\mathcal V$ for the subtracted
term. The remaining Gaussian matrix before the
unitary charge is therefore unitarily equivalent
to $T=A^{1/2}(1+X)A^{1/2}$ by polar decomposition.
Its norm is $\det(1+T^\dagger T)^{1/4}$.
Both $L$ and $E$ anticommute with chirality.
Consequently (2) proves (3) once we show

$$
       (\det H_{11})^2\det(1+A^2)\le\det(1+H^2).
$$

The left side equals $|\det(H+iP_{\mathcal W})|^2$
by the Schur complement with $P_{\mathcal W}$
the orthogonal projection. For any $0\le P\le1$,

$$
 |\det(H+iP)|^2
      =(\det H)^2\det(1+(H^{-1/2}P H^{-1/2})^2)
      \le(\det H)^2\det(1+H^{-2}).
$$

Use eigenvalue monotonicity before squaring
each nonnegative eigenvalue. The right side is
$\det(1+H^2)$, as required. Finally the undivided
polynomials are continuous in the weights and
$\|G(W)\|_1\ge1$. Thus (3) holds also at zero weights.

At $z=0,1$ the right side of (3) equals the
indicated low or full scalar. For $W=w\,1$
contact norm (1) gives that same scalar at
$x=w^2/(b\sqrt{1+s_b^2 w^4})$. Let $w$ tend to
infinity. This proves (1) on every field.

## 4. Original vacuum units

Write $Z_0=\int p_0\,d\mu_\beta$ and
$T=\int p(x_b)\,d\mu_\beta/Z_0$ here. The supremum
in (1) can be placed inside or outside the original
integral with the same value $T$ after division
by $Z_0$. Indeed its upper bound is fieldwise and
the common-weight sequence increases to it by
positivity of the mass coefficients. Also

$$
 \boxed{\displaystyle
   T-1\le \frac1{Z_0}\int
     \sup_W\frac{\|F(W)-p_0G(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta
                  \le \sqrt{(T-1)(T+1)} .}                          \tag{4}
$$

The same inequalities hold for a supremum outside
the integral. Use the reverse triangle inequality
along common weights and the contact inner product
of contact norm (1), which divided by $\|G(W)\|_1^2$
is real and at least $p_0$. Apply Cauchy–Schwarz
to the two factors of $p(x_b)^2-p_0^2$ as in
[quadratic restoration (3)](overlap_quadratic_restoration_dec13.md)
**3884d7539f9c773d7aea2d245f5d59cf9ec483e9**. All fieldwise suprema are measurable by
continuity and restriction to rational weights.
Thus this class of uniform estimates requires
exactly the original terminal scalar bound. Its
physical gauge integral remains open.

[Exact checks](check_overlap_all_weight_supremum_dec13.py)
test noncommuting weights and complex chiral
increments, the kernel Schur factor, the determinant
bounds and the large common-weight limit.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
