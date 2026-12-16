# Comparing the chiral quadratic and its variance across physical depths

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Adjoint overlap, overlap-adjoint-20261205, C14–C18 and B08.5.
Li Botao, human operator. OpenAI Codex GPT-6 /root, proof and tests,
with /root/chiral on the singular-field identities. 16 December 2026.
Input **ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57** on #595.

The [quartic sum rule (3)–(4)](overlap_quartic_chiral_flow_dec16.md)
compares nested conditionings at fixed final width. Here the **width,
matrix size and density all change**. There is a contraction in the
two unnormalized densities. We keep the normalization cost explicit.

## 1. A two-history inequality

Keep the full thermal, untwisted, massless adjoint half-overlap measure of
the sum rule, with its original positive exponential convention, smooth
collar and all gauge links. Use widths $3\le b<c$, both powers of three,
with final spatial periods at least two and temporal period even and at
least two. The [physical concatenation](uv20_exact_blocking.md) gives
$Q_c=UQ_b$, where $U$ is the actual intervening coisometry determined
by the gauge links at width $b$. Fix the same intermediate links and
retained frames for two fine histories, the second denoted by a prime.
In particular both use the same $U$. Spin is untouched, and all
transports include the prescribed seam signs.

For either width let $n_b$ be the complex retained dimension and
$x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$, $\alpha_b=x_b/(1-x_b)$.
Denote the body of the blocked density (constant in the retained field,
equivalently the top terminal source coefficient) by $T_b$ and
write $p_b=T_b/s_b^{n_b/2}$ for its contact-normalized value.
Use $A_b$ of sum rule (1), so the conditional mean of $A_b/s_b$
under this density gives the quadratic kernel. For each matrix norm
invariant under left and right unitaries and unchanged by zero padding
(in particular the operator, Hilbert–Schmidt and trace norms),

$$
 \boxed{\begin{aligned}
 0\le p_c&\le p_b,\\
 \sqrt{p_cp'_c}\,\|A_c-A'_c\|
  &\le \frac{x_c}{x_b}\sqrt{p_bp'_b}\,\|A_b-A'_b\|.
 \end{aligned}}                                                       \tag{1}
$$

A matrix multiplied by a vanishing density may be assigned zero there.
This result involves no inverse on the massless kernel. It concerns
the blocked body and its retained coefficients. Independent fine
insertions on a zero-body field can still be nonzero.

## 2. The matrix step without a massless inverse

Write $D$ for the original overlap, $L_b=D+\alpha_bQ_b^*Q_b$,
$Y_b=D+x_b Q_b^*Q_b(1-D)$. By multiplication
$Y_b=(1-x_bQ_b^*Q_b)L_b$. From the top formula of the sum rule,
$p_b=(1-x_b)^{n_b/2}\operatorname{Pf}(CL_b)\ge0$, where $C$ is
the original charge with unit determinant. Thus $p_b^2=\det Y_b$.
If $p_b=0$ the common kernel of $Q_b$ and $D$ persists at $c$.
Otherwise the quadratic formula gives

$$
 x_b Q_b(1-D)Y_b^{-1}Q_b^*
 =\alpha_b Q_b(1-D)L_b^{-1}Q_b^*=1-A_b .
$$

Set $A=A_b$, $t=x_c/x_b$ and $F=A+t U^*U(1-A)$. The difference
$Y_c-Y_b=x_bQ_b^*(tU^*U-1)Q_b(1-D)$ gives, by rectangular
determinant interchange and multiplication,

$$
 (p_c/p_b)^2=\det F,\qquad Y_cY_b^{-1}Q_b^*=Q_b^*F .
$$

On $p_c>0$ this yields
$1-A_c=tU(1-A)F^{-1}U^*$, or $A_c=UAF^{-1}U^*$.
These are exact equalities even when $D$ has topological zero modes.

## 3. Eliminate the complement at unit strength

Complete the rows of $U$ orthogonally, using real color and site
coordinates tensored with full spin. Use the retained and remaining
blocks in this order and write

$$
 A=\begin{pmatrix}P&B\\G&H\end{pmatrix},\qquad
 F=\begin{pmatrix}t+(1-t)P&(1-t)B\\G&H\end{pmatrix}.
$$

The donor circle identity $\operatorname{Re}A=A^*A=AA^*$ gives
$\operatorname{Re}H=H^*H+B^*B=HH^*+GG^*$. Thus a kernel vector of
$H$ is killed also by $B$, forcing $p_c=0$. Otherwise set
$S=P-BH^{-1}G$. Block elimination gives

$$
 F_0=t+(1-t)S,\quad \det F=\det H\det F_0,\quad
 A_c=SF_0^{-1}.
$$

The elimination preserves the circle identity. For
$J=\binom{1}{-H^{-1}G}$ one has $AJ=\binom S0$ and
$\operatorname{Re}S=J^*(\operatorname{Re}A)J=S^*S$.
Thus $2S-1$ is unitary and $S$ is normal.
The relations $S^*=\gamma S\gamma$ and $S^TC=CS$ with chirality
$\gamma$ and the corresponding retained charge follow by taking
adjoints or transposes of the Schur complement. In particular $F_0$
is invertible since $t>0$. Also $J$ identifies $\ker S$ with
$\ker A$ and preserves chirality there by the block adjoint relation
and normality of $A$ (the kernel is invariant under $\gamma$).

Write $\rho_1=|\det H|^{1/2}$, $\rho_2=|\det F_0|^{1/2}$.
The two rectangular elimination factors satisfy

$$
 [1,-BH^{-1}][1,-BH^{-1}]^* \ \text{and}\ J^*J
 \quad\text{have norms at most }\ \|H^{-1}\|_{\rm op}.
$$

Indeed $1+(BH^{-1})^*BH^{-1}=\operatorname{Re}H^{-1}$ and
$1+H^{-1}GG^*H^{-*}=\operatorname{Re}H^{-1}$, with $H^{-*}=(H^{-1})^*$.
Use equality of the two operator norms of a matrix and its adjoint.
All singular values of $H$ are at most one and paired. For the pairing,
$H^TC=CH$ makes $CH$ skew with the same singular values. Equivalently,
for a complex skew matrix $Z$ on a positive singular space of value $s$,
$v\mapsto\overline{Zv}/s$ is antiunitary there and squares to $-1$,
since $\overline Z=-Z^*$. This proves $\rho_1\le s_{\min}(H)\le1$.
The exact difference
$S-S'=[1,-BH^{-1}](A-A')J'$ therefore obeys

$$
 \sqrt{\rho_1\rho'_1}\,\|S-S'\|\le\|A-A'\| .
$$

For a zero-dimensional complement simply take $\rho_1=1$ and use
the identity map in these estimates.

## 4. Decrease the mass strength on the surviving rows

The squared singular operator of $F_0$ is
$t^2+(1-t^2)\operatorname{Re}S$, between $t^2$ and one.
Every singular value below one has multiplicity divisible by four.
Indeed $S$ is normal and each eigenvalue has even multiplicity
because $\det(C(S-z))$ is a polynomial square by skew symmetry.
Nonreal eigenvalues come in conjugate pairs by $\gamma$ and give
equal singular values of $F_0$. The real eigenvalue zero has
multiplicity divisible by four by the kernel identification and the
untwisted index input of [weighted marks §1](overlap_weighted_marks_dec16.md).
The only other possible real eigenvalue is one.
Consequently $\rho_2\le s_{\min}(F_0)^2\le1$, including the case
where every singular value equals one. The exact difference

$$
 SF_0^{-1}-S'(F'_0)^{-1}=t F_0^{-1}(S-S')(F'_0)^{-1}
$$

proves (1) since $\rho_1\rho_2=p_c/p_b$. In using the two rectangular
bounds we used $\|LXR\|\le\|L\|_{\rm op}\|X\|\|R\|_{\rm op}$
for the indicated norms. No exponent proportional to the rank enters
the factor $t$. The fourfold count in the scalar step is essential
to this proof.

There is an extra gain for large kernels. Let $n_0$ be the complex
nullity of $D$ and $\nu$ its index, so $n_0\ge|\nu|$. The kernel of
$S$ supplies $n_0$ singular values equal to $t$. Thus
$\rho_2\le t^{n_0/2}$ and
$\sqrt{\rho_2}\,\|F_0^{-1}\|_{\rm op}\le
t^{\max(0,n_0/4-1)}$ by combining this estimate with the preceding
one. The right side of (1) admits this factor for each history
separately.

## 5. Conditional variance through a change of density

At a fixed intermediate gauge field take the same nonnegative fine
Haar fiber measure with all gauge weights at both widths. Write
$Z_b^{\rm fib}=\int p_b$ and $E_b$ for the associated normalized
expectation when positive. Let $V_b=\operatorname{Re} E_b A_b-
(E_b A_b)^*(E_b A_b)$ and likewise at $c$, conditioning **both**
on these same links. From (1) with Hilbert–Schmidt norm,

$$
 \boxed{\displaystyle
 (Z_c^{\rm fib})^2\operatorname{Tr} V_c
 \le \left(\frac{b+1}{c+1}\right)^2
            (Z_b^{\rm fib})^2\operatorname{Tr} V_b .}                 \tag{2}
$$

Indeed the variance trace is half the expected squared difference
of two independent copies under its own probability. Each side of
(2) uses the product of the corresponding two unnormalized densities.
On a null fiber set that entire side to zero. By the quartic sum rule
this compares the anomaly-corrected combinations of the actual
connected quartics. No matching of the two history indices was used.

For any sequence of nested widths on the **same fixed conditioning**
the squared ratio telescopes. The successive trace costs in the units
of the initial $Z_b^{\rm fib}$ are summable over widths $3^j b$, $j\ge1$,
since $\sum_j[(b+1)/(3^jb+1)]^2\le(1+1/b)^2/8$.
Here the initial trace can grow with rank. When conditioning is
subsequently reduced, the variance of the new conditional means
must also be included by the sum rule (4). Passing to the final
normalized probability requires $Z_b^{\rm fib}/Z_c^{\rm fib}$,
which can be large. The result isolates both losses and does not
prove the all-depth physical induction or an interacting limit.

[Exact diagnostics](check_overlap_chiral_depth_dec16.py) test the
two-history map including unmatched kernels, the density factors
and the normalized variance loss.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
