# A trace price for physical Majorana sources at both thermal cuts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use the full thermal half overlap of [link (1)](overlap_cut_observation_dec19.md)
and [sign (1)–(5)](overlap_boundary_sign_dec20.md), with the adjoint
spin reality of the [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).
Take one [matched class](overlap_boundary_bins_dec20.md), either
line of [rows (1)](overlap_boundary_rows_dec20.md), with its Fourier
length $J$, common compression $\Pi$ and notation for the original
integral $Z_\mu$. Assume $\mu(1)>0$. In the reflected coordinates
fix a complex subspace of dimension $d\ge1$ in the four end slices.
It can be chosen separately for each class. For $2k$ ordered rows
of counting norm at most one with representatives in this subspace
write $I$ for the undivided physical Berezin insertion. Then
$$
 \boxed{\displaystyle
 \frac{\iint w_A w_B w_{AB}\sup |I|\,dA\,dB}{Z_\mu}
                 \le (C J d)^k \qquad (k\ge1).}                      \tag{1}
$$
Here both half integrals are on the given collection as in rows (5).
The supremum includes arbitrary dependence on the pair within
the fixed subspace and bounded gauge spectators of modulus at
most one. For $2k>d$ the insertion is zero. For a fixed list
one may take $d\le2k$. For the unrestricted end-row supremum
$d\le C N^3$. No estimate on the inverse of the mixed massless
operator will be used.

## 1. A common boundary evaluation

Use $L,E,\Gamma$ on the lattice as in link §1 and rows §2.
In the Fourier coordinates of [mixed (4)](overlap_cut_mixed_dec19.md),
let $\delta_J:E\to\mathcal H$ have adjoint $\mathrm i$ times
evaluation at $\pi$ of the **first** component after $P_J$.
Thus $\|\delta_J\|=\sqrt{2J}$ by the $2J$ half-integer frequencies.
For $Y=T_A^\dagger F_A^{-1/2}$, rows §1 gives
$$
 \|Y^\dagger\delta_J-F_A^{-1/2}L\|\le N^{-80}.                       \tag{2}
$$
Indeed evaluation before truncation gives $-\mathrm i L^\dagger
F_A^{-1/2}$ on that component. For the first line of rows (1)
sum the omitted coefficients bounded by $Ce^{-c|k|+C N(1+\log N)}$.
For the second sum the geometric majorant
$C\sqrt V\,16^{12V}(8/9)^{\lfloor |k|\rfloor}$ from the pole basis.
Increase the fixed Fourier constant in either case. This bounds
the error **after** applying $F_A^{-1/2}$.

On the common $E_+\mathcal H$ of sign §1 put
$$
 e_A=X_{A+}P_A\delta_J,\quad h_A=\widehat Z_A^\dagger e_A,\qquad
 v_A=(e_A\ \ -h_A),\quad u_A=(h_A\ \ -e_A).
$$
The lattice injection $E_A=(L\ \ \Gamma L)$ is that of rows §2.
We claim, with an additive operator of norm at most $C N^{-80}$
on each right side,
$$
 \begin{aligned}
 2\mathrm i X_{A+}T_A^\dagger b_A^{-1} E_A
    &=v_A-\widehat R_A u_A ,\\
 2\mathrm i E_A^\dagger b_A^{-1}T_A X_{A+}^\dagger\widehat Z_A
    &=u_A^\dagger-v_A^\dagger\widehat R_A .
 \end{aligned}                                                       \tag{3}
$$
To check both orders write $Z=K_A+\mathrm i F_A$ on the
lattice, $Z_A$ on $P_A\mathcal H$, $f=P_A\delta_J$.
First substitute $L'=T_A f$ for $L$, **including** in $\Gamma L$.
In the $P_A$ frame
$$
 \begin{aligned}
 T_A^\dagger b_A^{-1}L'&=W_A f,&
 {L'}^\dagger b_A^{-1}T_A&=f^\dagger W_A,\\
 T_A^\dagger b_A^{-1}\Gamma L'
       &=(\operatorname{Im} Z_A-W_A Z_A) f,&
 {L'}^\dagger\Gamma b_A^{-1}T_A
       &=f^\dagger(\operatorname{Im} Z_A-Z_A W_A).
 \end{aligned}
$$
Here $T_A Z_A=Z T_A$, $Z_A T_A^\dagger=T_A^\dagger Z$
by sign §2, and $b_A=\Gamma+Z$. Multiply the second
column on the right by $Z_A$ and both columns by $2\mathrm i$.
Using $2\mathrm i W_A=1-U_A$ and $U_A Z_A$ for the sign gives
(3) for $L'$ exactly. By (2) the vector map $F_A^{-1/2}(L-L')$
has norm at most $N^{-80}$. The substitution error is at most
$C N^{-80}$ in all four formulas since
$\|F_A^{1/2} b_A^{-1} F_A^{1/2}\|\le1$,
$Z$ commutes with $F_A$ and $\|F_A\|\le1$.
This proves (3).

Use the class reference $A_0$ of matched §1. Enlarge $\Pi$
there by the ranges of $e_{A_0},h_{A_0}$ and the same images
under the background sign and the fixed pairing. This costs
at most $C N^3$ dimensions, preserving matched (1) after
increasing its dimension constant. Let $D$ here be the
complex dimension of $\Pi$. Retain $R'_A$ of that proof.
Since $X_{A+}P_A=\sqrt2 E_+P_A$ and
$\|P_A-P_{A_0}\|+\|\widehat Z_A-\widehat Z_{A_0}\|\le C N^{-80}$
by the same resolvent comparison,
$$
 \|e_A-e_{A_0}\|+\|h_A-h_{A_0}\|\le C\sqrt J\,N^{-80}.
$$
Thus in (3) divided by $\sqrt J$ one may replace both
$v_A,u_A$ by the reference values and $\widehat R_A$ by
$R'_A$ with error of norm at most $C N^{-80}$. This also
holds for the second half $B$.

## 2. Keeping the relative determinant

Use [rows (3)](overlap_boundary_rows_dec20.md) with $a$ columns
of $Y_1,Y_2$ each, operator norms at most two. Their columns
are supported on the four slices. Assume the columns belong
to the chosen subspace enlarged by its spin antiunitary image.
Write $Y_{l,A},Y_{l,B}$ for their two legs, $l=1,2$.
Conjugate the first space by the unitary
$Z_A X_{A+}^\dagger:E_+\mathcal H\to P_A\mathcal H$.
Divide the last rows and columns by $\sqrt J$ as in rows §3.
Write $\bar Z=(\widehat Z_A+\widehat Z_B)/2$, where this bar
denotes the average. The resulting blocks are
$$
 \begin{pmatrix}
 X_{AB} & \bar Z^{-1}(-\mathrm i D_A-D_B)\\
             G_A-\mathrm i G_B & J^{-1}(1+Y_2^\dagger\mathcal B^{-1} Y_1)
 \end{pmatrix},\quad
 \begin{aligned}
 D_A &= J^{-1/2} X_{A+} T_A^\dagger b_A^{-1} Y_{1,A},\\
 G_A &= J^{-1/2} Y_{2,A}^\dagger b_A^{-1}T_A X_{A+}^\dagger\widehat Z_A .
 \end{aligned}                                                       \tag{4}
$$
The definitions on $B$ use its own $b_B$ with positive sign.
In fact $V_-Z_A=Z_B V_+$, $X_{B+}V_+=X_{A+}$,
$X_{B+} C Z_A X_{A+}^\dagger=\bar Z$ with the cross projection
$C$ of sign §1. These identities give (4), including the
minus from the reversed leg. Every block has bounded norm
by rows (2). The determinant with the rescaling is
$J^{-a}\det(M_{AB}+Y_1Y_2^\dagger)/\det\mathcal B$.

Use matched (1) in the top-left block, and (3) with the
reference values in the off-diagonal blocks. Replace
$\bar Z^{-1}$ there by $\widehat Z_{A_0}^\dagger$.
The total error in norm is at most $C N^{-70}$.
On the complement of $\Pi$ the comparison first block
is identity and the comparison off-diagonal blocks have
no components. The actual complementary block differs from
identity by rank at most $12V$ and norm at most $C N^{-70}$.
Its determinant modulus is at most
$(1+C N^{-70})^{12V}\le2$ and its inverse has norm at most two.
Eliminate this complementary block. This finite Schur step
may be made on the span of $\Pi$, the ranges of $X_{AB}-1$
and its adjoint, the appended columns and adjoint rows in
the first space. The rest is identity.
On $\Pi$ multiply the first rows by the unitary
$\widehat Z_{A_0}|_\Pi$. In modulus there is no change.

Write $R'_A,R'_B$ now for the signs restricted to $\Pi$ and
$S=(R'_A+R'_B)/2$. The resulting first block is
$S+E$ with $\|E\|\le C N^{-70}$.
For each of the two off-diagonal blocks, using the adjoint
for the lower-left, (3) shows that its columns are sums
of the form
$$
             x+R'_A y+R'_B z+\eta,\qquad \|\eta\|\le C N^{-70}.
                                                                    \tag{5}
$$
The matrices of all the $x,y,z$ and the error have respective
norms at most $C,C,C,C N^{-70}$. Their first three ranges
lie in one fixed paired subspace of dimension at most $C d$.
Indeed project the enlarged physical subspace on either leg
of $E_A^\dagger,E_B^\dagger$ and each of the two spin slots,
apply $e_{A_0},h_{A_0}$ and include their partners under
$Q_{\rm H}\mathcal J$. All these injections use the same
lattice coordinates from link (1). Take the span.
The size estimates use the division by $\sqrt J$.

For the upper-right block eliminate $2(S+E)z$ by column
operations. This replaces (5) by
$x+R'_A(y-z)+\eta-2Ez$. For the adjoint lower-left
eliminate $2(S+E)^\dagger y$ by row operations, leaving
$x+R'_B(z-y)+\eta-2E^\dagger y$. The corner still has
bounded norm by the matrix bounds. Neither operation
requires $S+E$ to be invertible.

## 3. Physical normalization

Let $P$ be projection on the fixed paired span just obtained
and set $B_*=(D^{-1}1+d^{-1}P)^{1/2}$ on $\Pi$. Thus
$\operatorname{Tr} B_*^2\le1+C$ and
$\|B_*^{-1}P\|\le\sqrt d$, $\|B_*^{-1}\|\le\sqrt D$.
Write $R'_A=2P_X-1$, $R'_B=2P_Y-1$ using their positive
planes. Then $x+R'_A(y-z)$ splits as
$P_X(x+y-z)+(1-P_X)(x-y+z)$, and likewise on $B$.
The errors cost at most $C\sqrt D N^{-70}$.
Consequently [weighted (5)](overlap_weighted_deletions_dec20.md)
at **8950b3b41f948eb4ace2a308dcec72d38e64124b** applies
with $B_*$ and $l=C\sqrt d$. Since $D\le C N^7$,
$9D^2\|E\|\le1$ eventually. Undoing the rescaling and
using the vacuum self factors in rows (4) gives
$$
 2^{-6V}|\det(M_{AB}+Y_1Y_2^\dagger)|^{1/2}
   \le C (C J d)^{a/2} \sqrt{p_{AA}p_{BB}}\,
                     \sqrt{H_{B_*}^+ H_{B_*}^-}.                     \tag{6}
$$
The right side is independent of the chosen columns inside
the fixed span. It includes singular pairs.

For the ordered insertion orthonormalize its rows as in
rows §4, discarding a Gram volume at most one.
On the coefficient circle its skew update in $M_{AB}$ is
$2z\,\mathrm{spinJ}\,R^T J_k R$, $|z|=1$, where $R$
is the orthonormal row matrix in that calculation. This is
covered by (4) with $a=2k$, since $R^\dagger$ and
$\mathrm{spinJ}\,R^T$ have the required supports.
Cauchy's bound thus gives (6) for $\sup |I|$ with $a=2k$.
Integrate using weighted (6), the original crossing bound
and [matched (3)](overlap_boundary_bins_dec20.md).
The two mean norms cancel against $Z_\mu$ and all fixed
prefactors can be absorbed into $C^k$. This proves (1).

In particular in the first line of rows (1), fixed prescribed
directions cost $C N(1+\log N)$ per pair at fixed degree.
All directions together cost $C N^4(1+\log N)$.
For the contribution of the matching event in units of $Z_0$
these bounds persist at fixed degree by summation over bins
and [link (6)](overlap_cut_observation_dec19.md) on the
exceptional slice costs. These conclusions leave the other
half pairs and the full spacetime terminal averages open.

The [exact checks](check_overlap_fixed_boundary_dec20.py)
test the two evaluation columns, both orders of the sign,
the conjugated block, the row and column operations and the
dimension prices.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
