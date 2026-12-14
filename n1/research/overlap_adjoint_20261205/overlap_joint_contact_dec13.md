# One positive insertion for the joint fine and terminal overlap sources

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. Full joint norm

We use the simultaneous source proposed by
[Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7687360465).
Keep the thermal adjoint half overlap $D$ with positive
exponent, smooth gauge collar $d\mu_\beta$, periodic links
and spatial spin, antiperiodic time spin, $N=32\cdot3^i$,
$V=N^4$. Use [independent fine tags §1](overlap_independent_fine_tags_dec13.md)
**bd52858354b8feea035e0cf37c3842c9bbb785a3**, including the
auxiliary division by $\operatorname{Pf}(-C)$ for charge $C$.
At physical mass zero put independent tags on all $12V$
coordinates of $\lambda$, all $12V$ coordinates of $\chi$,
and the $2R$ tested coordinates of the ordinary terminal
field $\chi_b$. Use the same ternary width $1\le b\le N/32$,
nonempty site subset and real transported coisometry $Q$
as in [all weights (1)](overlap_all_weight_supremum_dec13.md)
**d602d6f8eb6379a033603e6922dfbb6c0ac78212**.

Use a common weight $\sqrt s$ on $\lambda$ for $s\ge0$,
any nonnegative charge-compatible diagonal $W_{\rm aux}$
on $\chi$ and finite nonnegative site weights $W_t$ on
$\chi_b$. Denote the joint undivided polynomial by $F$,
its auxiliary Gaussian by $G_{\rm aux}$ and the terminal
contact Gaussian of [contact norm §1](overlap_contact_norm_dec13.md)
**f9921d0b30d1b33cee589d0f434ef490b15dbc20** by $G_t$.
Use the Hilbert norm $\|\cdot\|_1$ of all coefficients.
Thus $s_b=(1+b^{-1})/2$, $H=s_b W_t^2$,
$\|G_t\|_1^4=\det(1+H^2)$ and
$\|G_{\rm aux}\|_1^4=\det(1+W_{\rm aux}^4)$.

Let $p(M)$ be the mass insertion on $\lambda+\chi$ of
[exterior marks (1)–(3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**,
$p_0=p(0)$ and $Z_0=\int p_0\,d\mu_\beta$.
Write $x_b=2/(b+1)$ and $P=Q^TQ$. At every field,

$$
 \boxed{\displaystyle
 2^{-R/2}p(s1+x_bP)
 \le \sup_{W_t}\frac{\|F\|_1}{\|G_t\|_1\|G_{\rm aux}\|_1}
 \le e^{3Vs^2+R s x_b/2}p(s1+x_bP) .}                               \tag{1}
$$

The lower estimate already holds at $H=1$.
No factor enlarges the mass arguments on the right.
The auxiliary factor is exact, even for large weights.
The same two bounds hold on deleting the high covariance
above any singular threshold $0<h\le1$, keeping its
vacuum factor on **both** sides. Use $p_h$ in that case.

In particular, at $b=N/32$ and $0\le s\le m_0$ with
$m_0$ the [calibration (1)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**,
the integral of this supremum in $Z_0$ units is bounded
uniformly if and only if

$$
         \frac1{Z_0}\int p(s1+x_bP)\,d\mu_\beta\le C .               \tag{2}
$$

This includes $s=m_0/2$ with all independent fine tags.
Here $\beta/\log N$ is in a fixed compact positive
interval, $Vm_0^2\le C$, $R\le6\cdot32^4$.
The upper estimate in (1) also costs a bounded factor
for $b\ge c N^{2/5}$ since $R s x_b\le C N^2/b^5$.
The lower factor in (1) depends on the rank.

## 2. A compression of the full contact

First take $D$ invertible. Write $K=D^{-1}-1$.
The [November polarity and circle identities, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86** give $2D-1$
unitary on the admitted fields. Hence $K^\dagger=-K$,
and gamma-five Hermiticity gives anticommutation with
chirality. At zero mass the independent $\chi$ integral
factors exactly since $\chi_b$ uses $\lambda$ and its
own blocking noise. With $x=x_b$ put

$$
 A=\binom{\sqrt s\,1}{\sqrt x\,H^{1/2}Q},\quad
 U=A A^\dagger+\begin{pmatrix}0&0\\0&(1-x)H\end{pmatrix},
 \qquad Y=A K A^\dagger .
$$

In fact $\sqrt x H^{1/2}=b^{-1/2}W_t$ and
$(1-x)H=(1-b^{-1})W_t^2/2$. The joint quadratic after
the auxiliary factor is $(U+Y)C^{-1}$ with the charge
on the combined list. In particular the off-diagonal
contact $\sqrt{sx}\,Q^T H^{1/2}$ remains in $U$.
The unitary skew congruence of exterior marks §2 gives

$$
 \frac{\|F\|_1^4}{\|G_{\rm aux}\|_1^4}
     =|p_0|^4\det[1+(U+Y)^\dagger(U+Y)] .                           \tag{3}
$$

Take the block matrix with identity diagonal and
off-diagonals $U+Y,-U+Y$. Its determinant is the one
in (3). Its contact part has determinant $\det(1+U^2)$.
Factoring out this part and exchanging the rectangular
factors of the remaining perturbation gives the ratio

$$
 \det(1+J),\qquad
 J=\begin{pmatrix} A^\dagger&0\\0&A^\dagger\end{pmatrix}
   \begin{pmatrix}1&U\\-U&1\end{pmatrix}^{-1}
   \begin{pmatrix} A&0\\0&A\end{pmatrix}
   \begin{pmatrix}0&K\\K&0\end{pmatrix}.
$$

In the completed transported frame let $M=s1+xP$.
It is diagonal and the mass on a tested fine coordinate
is $s+x$. For now $s>0$. Conjugate $J$ by the two copies
of $M^{-1/2}$ on the left and $M^{1/2}$ on the right.
In the resulting product the last factor has $K$ replaced
by $M^{1/2}K M^{1/2}$. The preceding factor has norm
at most one. Indeed diagonalize the constant two-copy
rotation. Its two compressed matrices are

$$
         M^{-1/2} A^\dagger (1\pm iU)^{-1} A M^{-1/2}.
$$

On untested coordinates they give $1/(1\pm i s)$.
On each tested coordinate with $H$ value $t$ the contact
block and the compression before division by $s+x$ are

$$
 \begin{pmatrix}s&\sqrt{sxt}\\\sqrt{sxt}&t\end{pmatrix},
 \qquad
 \frac{s+xt\ \pm i s(1-x)t}
      {1-s(1-x)t\ \pm i(s+t)} .
$$

The squared denominator is
$1+s^2+t^2+2sxt+s^2(1-x)^2t^2\ge1+t^2$.
The squared numerator is at most $(s+x)^2(1+t^2)$,
using $t\le1+t^2$ in the cross term. This proves
the contraction simultaneously at **all** weights.

Denote the conjugated product by $J'$. The determinants
of $1+J'$ and $1-J'$ are equal. Indeed the latter
corresponds to replacing $Y$ by $-Y$ with contact fixed.
Since $U-Y=(U+Y)^\dagger$, this preserves the singular
values in (3). This proof of equality needs only
anti-Hermiticity of $Y$, so it applies even to the
phase perturbation below. By the maximal-minor Cauchy
argument of all weights §2,

$$
 |\det(1+J)|^2=|\det(1-(J')^2)|
   \le\det(1+(J')^\dagger J')
   \le\det(1+|M^{1/2}K M^{1/2}|^2)^2 .
$$

Here $|B|^2=B^\dagger B$. Since the weighted $K$ is
anti-Hermitian, the last determinant before squaring is
$|\det(1+KM)|^2=|p(M)/p_0|^4$.
Finally the squared denominator above divided by
$1+t^2$ is at most $1+s^2+sx$, by $2t\le1+t^2$.
The untested contact costs $1+s^2$ per coordinate.
Thus $\det(1+U^2)/\det(1+H^2)\le e^{12Vs^2+2R s x}$,
proving the upper bound in (1).

## 3. Lower bound and saturated sectors

For any $U\ge0$ and $Y^\dagger=-Y$ switch the two-copy
matrix of (3) to sum and difference coordinates. Its
diagonal is then $1+Y,1-Y$ and the off-diagonals are
$-U,U$. Schur complementation gives

$$
 \frac{\det[1+(U+Y)^\dagger(U+Y)]}{\det(1+Y^\dagger Y)}
  =\det(1+B^\dagger B)\ge1,\qquad B=U^{1/2}(1+Y)^{-1}U^{1/2}.
$$

At $H=1$ we have $A^\dagger A=M$. Consequently
$|p_0|^4\det(1+Y^\dagger Y)=|p(M)|^4$ by rectangular
interchange and the mass identity. The terminal contact
norm at this weight is $2^{R/2}$. This proves the lower
bound, also at $s=0$ by continuity.

For a singular field take the circle perturbation
$D_\theta=(1+e^{i\theta}(2D-1))/2$ of exterior marks §2.
Choose angles tending to zero that avoid the finite
singular set modulo $2\pi$. The perturbed $K$ retains
anti-Hermiticity and the charge transpose, even though
it need not anticommute with chirality. Apply both
comparisons there with absolute values of the two
Pfaffians, then let $\theta$ tend to zero in the
undivided Berezin polynomials. Use nonnegativity
at the original field. This covers forced kernel
wedges and deficient images.

For the high deletion replace $D$ by one above $h$
in the spectral splitting, with every zero kept, and
multiply by the original product of high vacuum values.
All the identities still apply to that half-circle
operator since its charge, normality and circle identities
hold on each summand. The high product is positive.
This proves (1) also for that deletion.

[Exact checks](check_overlap_joint_contact_dec13.py)
test the compression, signed contact, determinant and
joint exterior, including deficient and saturated images.
The physical expectation in (2) is still to be bounded.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
