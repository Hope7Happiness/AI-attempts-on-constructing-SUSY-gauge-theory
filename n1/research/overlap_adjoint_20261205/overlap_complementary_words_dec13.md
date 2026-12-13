# A contractive complementary Pfaffian for every ordered terminal word

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The normalized terminal quadratic

Keep the complete half overlap $D$ with periodic
links and spatial spin, antiperiodic gluino time,
positive Majorana exponent and smooth gauge collar.
Use the actual transported coisometry $Q_b$ at any
ternary width $b\ge3$ dividing $N=32\cdot3^i$.
Its rank is $r=12(N/b)^4$, and $R=r/2$.
With the original charge $C$ on the relevant space
and projection $P=Q_b^T Q_b$, use the physical values

$$
   c_b=(1-b^{-1})/2,\qquad s_b=c_b+1/b,\qquad
           x_b=(b s_b)^{-1},\qquad t_b=(b c_b)^{-1}.
$$

Write $H_U(1,0)=p(x_b P)$ for the centered mass
polynomial of [exterior marks §§1–2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905** at gauge field $U$.
It includes the auxiliary division by $\operatorname{Pf}(-C)$.
The ordered top is $T_b=s_b^R H_U(1,0)$ and
the empty word is $p_0=\operatorname{Pf}(CD)$.

We use [the physical block factorization T1–T2 by Claude W3](claude_donor_transfer/pfaffian_block_factorization.md)
**864076b848d478abc98c41252b3989fdb064582a** and give the
calculation directly. Put $L=D+t_bP$. The real
part of its quadratic form is
$\|D v\|^2+t_b\|Q_b v\|^2$ on a vector $v$, so
$\ker L=\ker D\cap\ker Q_b$. At positive $H_U(1,0)$
the matrix $L$ is invertible. Use the blocked matrix
$D'$ with the original scalar factors kept explicit,

$$
 D'=1-t_b Q_b L^{-1}Q_b^T,\qquad
                           G=(s_b/c_b) D'.
$$

We have

$$
 \boxed{\displaystyle
  G^\dagger G=GG^\dagger=(G+G^\dagger)/2,\qquad
        \|G\|\le1,\qquad p_0=H_U(1,0)\operatorname{Pf}(C G).}      \tag{1}
$$

Indeed the [physical kernel §§2–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4** has scalar $c_b^R$
and exponent $(\chi_b-b^{-1/2}Q_b\lambda)^T C
(\chi_b-b^{-1/2}Q_b\lambda)/(2c_b)$ before integrating
the fine field $\lambda$ with exponent $\lambda^T C D\lambda/2$.
The fine block is $C L$. Completing this block yields
the terminal density polynomial

$$
 c_b^R\operatorname{Pf}(C L)
                \exp[\chi_b^T C D'\chi_b/(2c_b)] .                 \tag{2}
$$

The two cross blocks are $-b^{-1/2}C Q_b^T/c_b$ and
$-b^{-1/2}C Q_b/c_b$ with charge moved across $Q_b$.
The Schur difference in the remaining block is exactly
$C D'/c_b=C G/s_b$. The leading scalar in (2) is
the top insertion. To identify it, by exterior marks
(1) the square of $H_U(1,0)$ is the determinant of

$$
                D+(1-D)x_bP=(D+t_bP)(1-x_bP).
$$

Thus $s_b^R H_U(1,0)=c_b^R\operatorname{Pf}(C L)$
using $1-x_b=c_b/s_b$, nonnegativity and the positive
orientation. For the latter Pfaffian add a positive
scalar to $L$. Its Hermitian part is then strictly
positive and its charge and reality symmetries persist,
so its real nonzero Pfaffian has sign fixed by the
large scalar limit. Send the scalar to zero.
This also proves the invertibility criterion. When
$L$ is singular every terminal word vanishes, since
a common kernel coordinate of $D$ and $Q_b$ is absent
from both exponents and every terminal insertion.

For invertible $D$ put $B=Q_b(D^{-1}-1)Q_b^T$.
By the circle $D+D^\dagger=2D^\dagger D$ we have
$B^\dagger=-B$. Multiplication by
$1+t_b Q_bD^{-1}Q_b^T$ gives identity on $D'$,
using $L=D+t_bP$. Hence

$$
             G=(1+x_b B)^{-1}.
$$

The scalar identity $\operatorname{Re}(1+\mathrm i y)^{-1}
=|(1+\mathrm i y)^{-1}|^2$ proves the circle in (1).
For singular $D$ and invertible $L$, approach by
$D_\theta=(1+e^{\mathrm i\theta}(2D-1))/2$ at nonsingular
phases. The circle persists, $L_\theta$ stays invertible
and $G_\theta$ converges. This proves the first claims
of (1) on every positive top field. Integrating (2)
with no insertion gives its last claim, since the
original blocking kernel integrates to one.

## 2. Complementary rows and their exact sign

For $2a$ ordered terminal rows forming the matrix $F$,
$0\le a\le R$, write $I_F$ for the undivided original
word, including all noise contractions. Dependent rows
give zero. For independent rows let $W$ be a unitary
matrix whose first $2a$ rows equal
$(F F^\dagger)^{-1/2} F$. Let $J$ be the ordered
complement of these first positions. Then

$$
 \boxed{\displaystyle
 I_F=s_b^a H_U(1,0)\sqrt{\det(F F^\dagger)}\ \det W\
       \operatorname{Pf}[(\overline W C G W^\dagger)_{J J}].}       \tag{3}
$$

Here the empty Pfaffian is one. In (2) put
$\xi=W\chi_b$. The Berezin measure acquires the
factor $\det W$, the ordered insertion is the first
$2a$ coordinates of $\xi$ multiplied together in
order times $\sqrt{\det(F F^\dagger)}$, and the
transformed quadratic is $\overline W C G W^\dagger/s_b$.
Only complementary variables can contribute to the
remaining integral. Concatenation already has the
full orientation. This gives (3) with
$s_b^{R-(R-a)}=s_b^a$. A further unitary rotation
of the complementary rows cancels from the two
determinants contributed by the basis and the
Pfaffian congruence.

For unit rows the exterior volume is at most one.
The matrix compressed to the complement in (3) is
a skew contraction by (1) and unitarity of the
charge. Its Pfaffian has modulus at most one by
squaring. In particular

$$
       \sup_{\rm unit\ rows}|I_F|\le s_b^a H_U(1,0).                 \tag{4}
$$

The full top gives equality at $a=R$. This improves
the uniform zero-mass bound $2^a H_U(1,0)$ used in
[terminal sampling §5](overlap_terminal_bridges_dec13.md)
**f67f4f1c4ce34dd983da515408436626f1da1e27**. In fact the sum of
$|I_F|^2$ over the increasing coordinate words of
size $2a$ is bounded by $\binom R a s_b^{2a}H_U(1,0)^2$.
For these rows the complementary Pfaffians in (3)
range over exactly all principal Pfaffians of order
$2(R-a)$ of $C G$, up to signs. Unitary skew congruence
preserves the exterior norm on that degree and reduces
the sum to the elementary symmetric sum of degree
$R-a$ in $R$ squared pair amplitudes each at most one,
as in exterior marks (3).

## 3. Removing the high inverse uniformly in the word

Take $0<h\le1$ and replace $D$ by
$D\Pi_h+(1-\Pi_h)$ with
$\Pi_h=\mathbf1_{\{|D|\le h\}}$. Multiply all resulting
undivided coefficients by the product of squared
singular values once per quartet above $h$, as in
[massless visibility §§2,4](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**. Use subscript
$h$ for the resulting $I_{F,h}$, $H_{U,h}(1,0)$ and
for $G_h$ from the modified matrix. The multiplier
is positive and does not enter $G_h$. Both top
densities vanish on exactly the same fields by
the common-kernel criterion. At positive top,

$$
 \boxed{\begin{aligned}
 \|G-G_h\|&\le x_b/h,\\
 \left|\frac{I_F}{s_b^a H_U(1,0)}
             -\frac{I_{F,h}}{s_b^a H_{U,h}(1,0)}\right|
                           &\le \min(2,(R-a)x_b/h)
                          \qquad\text{for unit rows}.
 \end{aligned}}                                                      \tag{5}
$$

Indeed at invertible $D$, $B-B_h$ is the compression
of $(D^{-1}-1)(1-\Pi_h)$ of norm at most $1/h$.
Use $G-G_h=-x_b G(B-B_h)G_h$. On singular fields
take nonsingular phases only on the low subspace,
keeping the split fixed in both expressions. Both
shifted fine blocks remain invertible near zero
phase and the high difference is unchanged. Thus
the norm bound persists.

For two skew contractions of size $2k$, the difference
of their Pfaffians is at most $k$ times the operator
norm of the difference. Under unitary congruence
put the difference into skew pairs. Along the segment
of contractions, differentiate the Pfaffian in each
pair entry. Each derivative with its skew partner
included is a complementary Pfaffian up to sign
and has modulus at most one. Sum the $k$ amplitudes
and integrate. Apply this estimate to (3), with
$k=R-a$, using also (4), to obtain (5). On the common
null set set both ratios to zero. In particular the
complementary comparison requires no positive lower
bound on the vacuum density. It leaves the size of
the integrated top in vacuum units open.

[Exact checks](check_overlap_complementary_words_dec13.py)
verify compressed contractions, the physical factors,
saturated words, permutations and the sign in (3).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
