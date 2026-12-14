# Exact complex mass for the joint overlap exterior at every fine and terminal weight

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 14 December 2026, Los Angeles.
Input main **9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4**.

## 1. Scalar identity

Li Botao and ChatGPT GPT-6.2 proposed the
[undilated comparator with the entire contact](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7688415201).
We give an equality at each weight, with a quadratic
change in the terminal argument of its positive upper
bound. The calculation uses both Wilson projections
even when the massless vacuum vanishes.

Keep [joint contact §§1–3](overlap_joint_contact_dec13.md)
**a12142651cb00a9047d38adf5149cf9e5c763b5d**.
Use the complete thermal adjoint half overlap $D$,
positive Majorana exponent, auxiliary divisor
$\operatorname{Pf}(-C)$ for charge $C$, smooth collar,
periodic gauge and spatial spin, antiperiodic spin time,
$N=32\cdot3^i$ and $V=N^4$. At any ternary width
$1\le b\le N/32$ test any nonempty set of terminal sites
with $2R$ coordinates. Write $Q$ for the original real
coisometry, $P=Q^T Q$, $x=x_b=2/(b+1)$ and
$s_b=(1+b^{-1})/2$.

In the original joint polynomial $F$ at physical mass zero
use weight $\sqrt s$ on every fine gluino, $s\ge0$.
Keep the independent auxiliary tags with their own
charge-pair weights and Gaussian $G_{\rm aux}$. Use finite
nonnegative terminal weights $W_t$ constant on each
charge pair of $\chi_b$. Signs act isometrically.
Take the **whole** contact Gaussian $G$, including
$G_{\rm aux}$ and the mixed fine and terminal blocks.
On the gluino and terminal tags its skew matrix is
$UC^{-1}$ with the combined charge, where

$$
 H=s_b W_t^2,\qquad
 A=\binom{\sqrt s\,1}{\sqrt x\,H^{1/2}Q},\qquad
 U=AA^T+\operatorname{diag}(0,(1-x)H).
$$

Thus the squared Hilbert coefficient norm satisfies
$\|G\|_1^2=\|G_{\rm aux}\|_1^2\det(1+U^2)^{1/2}$.

Complete the tested rows on site and color with spin
identity. For the value $t$ of $H$ on a tested charge
pair use

$$
 \ell_s(t)=\frac{s+xt+i s(1-x)t}{1-s(1-x)t+i(s+t)}.
$$

On the complementary rows use $t=0$. In this frame
let $M$ have entries $\ell_s(t)$ on positive chirality
and $\overline{\ell_s(t)}$ on negative chirality.
Use the untagged mass polynomial $p(M)$ of
[complex profiles §1](overlap_complex_profiles_dec13.md)
**b8801bf3fe7797648958d08e70afbd4595ad6c47** on
$\lambda+\chi$. Then at each field,

$$
             \boxed{\displaystyle
                 \frac{\|F\|_1}{\|G\|_1}=|p(M)| .}                   \tag{1}
$$

In particular both sides are defined at every deficient
kernel image. This equality also holds on deleting
the high covariance while keeping every high vacuum
factor as in joint contact §3.

## 2. Clearing the determinant before separating the copies

Take first $D$ invertible. By the November
[polarity and circle identities](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**,
$2D-1$ is unitary. Thus $K=D^{-1}-1$ is anti-Hermitian.
Put $Y=AKA^T$. After removing the auxiliary Gaussian,
joint contact (3) gives

$$
 \frac{\|F\|_1^4}{\|G\|_1^4}
 =|\det D|^2
 \frac{\det\begin{pmatrix}1&U+Y\\-U+Y&1\end{pmatrix}}
      {\det\begin{pmatrix}1&U\\-U&1\end{pmatrix}} .
$$

Use the orthonormal copy vectors $(1,i)/\sqrt2$ and
$(1,-i)/\sqrt2$. The rotation with entries $1,-1$
above and below the diagonal has eigenvalues $i,-i$.
The exchange matrix sends the first vector to $i$
times the second and the second to $-i$ times the
first. Multiplying the second basis vector by $i$
makes this matrix the ordinary exchange again.

After factoring out $1\pm iU$ on the left, interchange
the rectangular factors by $\det(1+XY)=\det(1+YX)$.
With $L_\pm=A^T(1\pm iU)^{-1}A$, this leaves the
determinant of the two-copy matrix with diagonal one
and off-diagonals $L_+K,L_-K$. By the two-row inverse
in joint contact §2, $L_+$ has entries $\ell_s(t)$ and
$L_-=\overline{L_+}$. These diagonal formulas hold
individually on each charge pair. Multiply both block
columns on the right by $D$. Taking absolute values,

$$
 \frac{\|F\|_1^4}{\|G\|_1^4}
 =\left|\det
   \begin{pmatrix}
        D&L_+(1-D)\\
        L_-(1-D)&D
   \end{pmatrix}\right|.                                            \tag{2}
$$

For singular $D$, do this step at invertible angles
$D_\theta=(1+e^{i\theta}(2D-1))/2$ and pass to zero.
Both charge transpose and the circle persist. The
squared vacuum identity contributes $|\det D_\theta|^2$.
Equation (2) is continuous in the undivided polynomials
and requires no chirality of $D_\theta$.

Now return to the **original** field. Let $P_+$ and
$\Pi$ be the positive projections of chirality and of
the Hermitian Wilson kernel. By [occupation (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**,

$$
 D=P_+\Pi+(1-P_+)(1-\Pi),\qquad
 1-D=P_+(1-\Pi)+(1-P_+)\Pi .
$$

On the rows of (2) exchange the copies on $1-P_+$.
On its columns exchange them on $1-\Pi$. These are
unitary changes even at unequal projection ranks.
The $D$ blocks connect equal signs and hence remain
diagonal in the copies. The $1-D$ blocks connect
opposite signs and exchange copies already, so they
also become diagonal. Since $L_\pm$ commute with
$P_+$ the first copy has diagonal block
$D+[P_+L_++(1-P_+)L_-](1-D)=D+M(1-D)$.
The second has $D+\overline M(1-D)$.

For any such complex diagonal mass the determinant of
$D+M(1-D)$ is $p(M)^2$ by [exterior marks (1)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
and complex profiles §1. The order follows also by
transposition and the charge relations. The coefficients
of $p$ are real and nonnegative. Multiplication of the
two determinants proves (1). The deletion in joint
contact replaces $D$ by one on a reducing subspace
invariant under chirality and charge. The same projection
argument applies there, with $\Pi=P_+$ on that subspace.
Multiply back the untouched high vacuum on both sides.

## 3. Positive upper bound for all widths

Write $m_s=s/\sqrt{1+s^2}$. For every $0<x\le1$,

$$
 \begin{aligned}
 |\ell_s(0)|&=m_s,\qquad
 |\ell_s(t)|\le\min(s+x,\sqrt{x^2+2s^2}),\\
 |\ell_s(t)-\ell_0(t)|&\le s .
 \end{aligned}                                                       \tag{3}
$$

In fact the squared denominator is
$D_t=1+t^2+2sxt+s^2[1+(1-x)^2t^2]$. Direct subtraction gives

$$
 \ell_s(t)-\ell_0(t)
   =\frac{s[1+i(1-x)t]^2}{(1+it)[1-s(1-x)t+i(s+t)]} .
$$

Use $D_t\ge1+t^2$ and $|\ell_0(t)|\le x$.
For the quadratic bound,

$$
 \begin{aligned}
 D_t(|\ell_s(t)|^2-x^2)
 &=(1-x^2)s^2[1+(1-x)^2t^2]+2(1-x^2)sxt-x^2\\
 &\le s^2[1+(1-x)^2t^2+(1-x^2)^2t^2]\le2s^2D_t .
 \end{aligned}
$$

By coefficient positivity and degree at most $R$ on the
tested rows, (1)–(3) imply

$$
 \boxed{\displaystyle
 \sup_{W_t}\frac{\|F\|_1}{\|G\|_1}
 \le \min\left\{p(s1+xP),\
       e^{R(s/x)^2}p(xP+m_s(1-P))\right\}.}                          \tag{4}
$$

For $Vs^2\le C_0$ one has $R(s/x)^2\le6C_0/b^2$
since $R\le6V/b^4$ and $x\ge1/b$. This controls the
increase of the terminal argument even when the whole
tested grid grows. The complementary mass stays at
$m_s$ in the second bound. No rank-dependent constant
was absorbed. At $s=0$ the uniform weights tending to
infinity attain $p(xP)$ in the limit, also by §4 below.

## 4. A positive lower bound without a rank factor

For $s>0$ take one common tested weight and let $t$
tend to infinity. Define

$$
 \ell_\infty=\frac{x+i s(1-x)}{i-s(1-x)},\qquad
 y=|\ell_\infty|=\sqrt{\frac{x^2+s^2(1-x)^2}{1+s^2(1-x)^2}},
 \qquad
 z=\frac{\operatorname{Re}(\ell_s(0)\overline{\ell_\infty})}{y}.
$$

Then $y\ge x$ and

$$
 z=\frac{s^2[1-x+x^2+s^2(1-x)^2]}
         {(1+s^2)[1+s^2(1-x)^2]y}>0 .
$$

We obtain

$$
 \boxed{\displaystyle
 p(xP+z(1-P))\le p(yP+z(1-P))
       \le\lim_{t\to\infty}\frac{\|F\|_1}{\|G\|_1}.}                 \tag{5}
$$

Indeed a common phase on all positive chirality masses
and the conjugate phase on all negative ones preserves
$|p|$. In occupation (1) every mismatch monomial has
positive minus negative mismatch count equal to the
number of positive reference lines minus the number of
occupied lines, fixed at each field. The identity extends
to complex masses by polynomiality. Rotate $\ell_\infty$
to $y$. The complementary positive chirality mass becomes
$z+i v$ with $v$ real and the negative one $z-i v$.

To remove $v$, let $\Gamma$ denote chirality. Compress
to the orthogonal complement of $\ker(1-D)$, a reducing
subspace also for $\Gamma$. In $\det[D+(1-D)M]$ the
removed rows form an identity block with zero off that
block, so only the compression of $M$ matters. Factor
out $1-D$ on the retained space and multiply on the
left by $\Gamma$. The result is the determinant of

$$
 \Gamma(1-D)^{-1}D + \Gamma[yP+z(1-P)] + i v(1-P),
$$

where the last two terms are compressed. The first
matrix is Hermitian by $D^\dagger=\Gamma D\Gamma$,
and so is the second. For Hermitian $B$ and $J\ge0$,

$$
             |\det(B+i v J)|\ge|\det B|.
$$

If $B$ is invertible divide by $|\det B|$ and use
the eigenvalues of the Hermitian $J^{1/2}B^{-1}J^{1/2}$.
Each factor has modulus at least one. Continuity
covers singular $B$. The compression of $1-P$ is
positive, proving (5) by taking square roots. At
$s=0$ set $z=0$ by continuity. The limiting masses
on $P$ are then already real after rotation.

[Exact checks](check_overlap_joint_complex_contact_dec14.py)
compare the direct bordered Berezin expansion, the
two projection exchanges, the singular determinants,
the undilated upper bound and the complementary lower
bound. The lower and upper complementary masses can
differ. Their interacting gauge integrals still require
control in the massless vacuum units.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
