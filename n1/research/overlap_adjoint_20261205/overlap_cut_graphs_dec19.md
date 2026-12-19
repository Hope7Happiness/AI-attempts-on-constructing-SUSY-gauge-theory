# Relative determinants and the two finite graph subspaces

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use [the mixed sign (1)–(5)](overlap_cut_mixed_dec19.md)
at **7f042502578332a56505dbca857b0eb9fd1502ba**. We keep
the exact thermal half overlap at mass zero. In this note the
two reflected halves satisfy $S_A,S_B\le C_0 N\log N$ of
[the link estimate (3)](overlap_cut_observation_dec19.md).
The singular-value exception (6) there is integrated separately.
Write $m=6V$ for the complex dimension of a half only in this
calculation. The constants may depend on $C_0$. We use ordinary
finite determinants and determinants of identity plus finite
rank, evaluated on any finite space containing the ranges
of the correction and its adjoint. The equality
$\det(1+XY)=\det(1+YX)$ used below follows by eliminating
either identity diagonal in the two by two block matrix with
off-diagonal entries $X,-Y$.

## 1. Two boundary unitaries

With $b_A=a_A+\mathrm i T_AT_A^\dagger$ from the link estimate,
put
$$
     W_A=T_A^\dagger b_A^{-1}T_A,\qquad
     U_A=1-2\mathrm i W_A
                        \quad\text{on }\mathcal H .
$$
Here $U_A,W_A$ refer to the integrated operators, distinct
from the pointwise factors in the proof of mixed (1).
The inverse exists and $\|b_A^{-1}\|\le e^{C N\log N}$.
The two orders of the inverse identity give
$$
       W_A-W_A^\dagger=-2\mathrm i W_A^\dagger W_A
                       =-2\mathrm i W_A W_A^\dagger .
$$
Thus $U_A$ is unitary, $\|W_A\|\le1$, and
$\operatorname{rank} W_A\le m$. The same facts hold for $B$.

In mixed (2) subtract the diagonal
$\mathcal B=\mathrm{diag}(b_A,-b_B)$. Write
$$
 Q=\begin{pmatrix}-\mathrm i&1\\1&\mathrm i\end{pmatrix}
       =\binom{-\mathrm i}1(1\ \ \mathrm i),\qquad
 \mathcal W=\mathcal T^\dagger\mathcal B^{-1}\mathcal T
                           =\mathrm{diag}(W_A,-W_B).
$$
In particular the sign in the second component of $\mathcal W$
is negative. Since $p_{AA}=2^{-m}|\det b_A|$ by the off-diagonal
form in the link estimate, the exact identity is
$$
 \boxed{\displaystyle
 \frac{p_{AB}}{\sqrt{p_{AA}p_{BB}}}
        =\left|\det\big[1+\mathcal W(Q+\mathcal E_{AB})\big]
                                                        \right|^{1/2}.} \tag{1}
$$
This follows from $M_{AB}=\mathcal B+
\mathcal T(Q+\mathcal E_{AB})\mathcal T^\dagger$,
$p_{AB}=2^{-m}|\det M_{AB}|^{1/2}$. Neither $D_{AB}$ nor a
massive deformation is inverted. The right side may be zero.

## 2. The upper comparison with arbitrary insertions

For $0\le r\le 2m$ let $p_{AB}^{[r]}$ be the product of
the square roots of all but the $r$ smallest singular values
of $D_{AB}$. This bounds the absolute value of a complete
$2k$-row coefficient at unit row norms when $2k\le r$,
including the saturated case. Indeed orthogonalize the rows,
extracting their exterior volume, and use the complementary
Pfaffian. Its square is bounded by the product of the largest
$2m-2k$ singular values by the exterior power inequality.
All singular values are at most one.

For integers $j\ge C_1\log N$ and some fixed $c>0$,
$$
 \boxed{\displaystyle
    p_{AB}^{[r]}\le
       \sqrt{p_{AA}p_{BB}}\exp\left\{C\left[
         r N\log N + N^3 j + n_{D_{AB}}(e^{-c j})\right]\right\}.}   \tag{2}
$$
To verify the count, take $c_0$ from mixed (4) and split the
singular expansion of $b_A^{-1}$ into the part on singular
values of $b_A$ at most $e^{-c_0 j/2}$ and the rest. In the
first part retain the entire sandwiched matrix of rank at most
$n_{b_A}(e^{-c_0 j/2})$. In the second part compress both
boundary factors by $P_j$ of mixed (4), making a rank
$\le C N^3 j$ term with error $\le C e^{-c_0 j/2}$. Do this for
both halves. By mixed (5), taking $c<c_0/4$ and $C_1$ large,
$\mathcal W$ is a sum of a rank
$$
                   k\le C N^3 j+n_{D_{AB}}(e^{-c j})
$$
operator and an error of norm at most $N^{-30}$.
The full norm is at most one, irrespective of either rank.
Consequently the determinant bound
$|\det(1+X)|\le\prod_i(1+\sigma_i(X))$, with multiplicity,
applied in (1) costs $\exp(C k+C mN^{-30})$ before the
square root. This bound follows by expanding in exterior
powers and using their trace norms.

For the deletion of $r$ singular values add a rank $\le r$
matrix $Y Z^\dagger$ to $M_{AB}$ in its singular basis,
raising the selected values to two. We may take $\|Y\|\le2$,
$\|Z\|\le1$, with $r$ columns each. The resulting absolute
determinant to the power $1/2$ times $2^{-m}$ equals
$p_{AB}^{[r]}$. Eliminating $\mathcal B$ now gives identity
plus
$$
 \begin{pmatrix}
 \mathcal W(Q+\mathcal E_{AB})&
             \mathcal T^\dagger\mathcal B^{-1}Y\\
 Z^\dagger\mathcal B^{-1}\mathcal T(Q+\mathcal E_{AB})&
                         Z^\dagger\mathcal B^{-1}Y
 \end{pmatrix}.                                                       \tag{3}
$$
The additional blocks together have rank at most $2r$
and norm at most $C e^{C N\log N}$. After those first $2r$
singular values the remaining ones are bounded by those of
the upper left block in order, by rank interlacing. This proves
(2), also when more than $r$ singular values vanish. In that
case both the majorant $p_{AB}^{[r]}$ and the modified
determinant are zero.

## 3. A finite graph for each half

Fix $J=\lceil C_2 N\log N\rceil$ with $C_2$ sufficiently large.
Use the same space $P_J\mathcal H$ for every half and put
$D_*=\dim P_J\mathcal H\le C N^4\log N$. There is a unitary
$V_A$ on this space for which
$$
               \|U_A-(V_A\oplus1)\|\le N^{-60}.                      \tag{4}
$$
Indeed (4) of the mixed calculation and $\|b_A^{-1}\|\le e^{CN\log N}$
bound the difference from $P_J U_A P_J+1-P_J$ by $N^{-65}$
at large $C_2$. The compressed singular values then differ
from one by at most $N^{-65}$. Use its polar unitary, which
gives a measurable choice.

Let $G_A$ be the isometry $v\mapsto (v,V_Av)/\sqrt2$ into two
copies of $P_J\mathcal H$. For a fixed unit volume element of
the domain let $g_A$ be its image under $\bigwedge^{D_*}G_A$.
For two halves
$$
         |\langle g_A,g_B\rangle|
           =\left|\det\frac{1+V_A^\dagger V_B}2\right|
           =\left|\det\frac{V_A+V_B}2\right| .                       \tag{5}
$$
For $C_1\log N\le j\le J$ use the count of §2. Project the
exterior space onto basis wedges with at most
$C N^3 j+n_{D_{AB}}(e^{-c j})$ slots in the negative graph
$(v,-v)/\sqrt2$, taking all other slots from $(v,v)/\sqrt2$.
Then the squared norm of the discarded part of $g_A$ is at
most $C D_*N^{-58}$, and likewise for $g_B$. In fact the
negative projection of $G_A$ in those coordinates is
$(1-V_A)/2$. By (4) and the rank approximation of §2 its
singular values after that count are bounded by $2N^{-30}$.
Choose the right singular basis for the domain. Replacing
all those later columns by their positive projections changes
the unit wedge by at most $2D_* N^{-30}$ by telescoping,
and the replacement is in the stated subspace. Squaring
gives $4D_*^2 N^{-60}$, or use the sharper bound
$4D_*N^{-60}$ by orthogonality: in that singular basis
the positive components of distinct columns are orthogonal
since the negative components are orthogonal. The total
discarded squared norm is at most the sum of the negative
squared norms of the later columns.
The integer count can always be capped at $D_*$.

## 4. A lower bound for two similar collars

Suppose $\|\mathcal E_{AB}\|\le N^{-50}$ and
$\sigma_{\min}((V_A+V_B)/2)\ge N^{-10}$. Then
$$
        \boxed{\displaystyle
           p_{AB}\ge \tfrac12\sqrt{p_{AA}p_{BB}}\,
                             |\langle g_A,g_B\rangle|^{1/2}.}        \tag{6}
$$
To prove this, factor $1+\mathcal W\mathcal E_{AB}$ first
in (1). Its determinant has modulus at least
$(1-N^{-50})^{2m}$. The remaining determinant, using the
rank-one block form of $Q$ in §1, is the determinant of
$$
  1+(1\ \ \mathrm i)(1+\mathcal W\mathcal E_{AB})^{-1}
                    \mathcal W\binom{-\mathrm i}1 .
$$
This differs by at most $4N^{-50}$ in norm from
$1-\mathrm i(W_A+W_B)=(U_A+U_B)/2$. The difference from
$[(V_A+V_B)/2]\oplus1$ is thus at most $5N^{-50}$ and
has rank $\le 2m+D_*$, by the common ranges of $W_A,W_B$
and the finite compression. Divide by that invertible
finite approximation. The relative error has norm at most
$5N^{-40}$, so the extra determinant has modulus at least
$(1-5N^{-40})^{2m+D_*}$. Together with (5) and (1) this
proves (6) for sufficiently large $N$.
The tolerance on the smallest graph singular value is a
condition on the **two** halves. It will be estimated in
the paired integral.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
