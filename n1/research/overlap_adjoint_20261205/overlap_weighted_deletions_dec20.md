# Prescribed rows in the paired exterior estimate

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use the paired exterior volumes of [sign §4](overlap_boundary_sign_dec20.md)
and the contraction convention of [minors §1](overlap_boundary_minors_dec20.md).
This is a finite-dimensional estimate for the one-Majorana
power. Its row cost will involve a trace on the **prescribed**
directions. We allow arbitrary complex row choices after seeing
both planes. Throughout, inner products are linear in their
second entry.

## 1. Weighted contractions

Let $j$ be the fixed antiunitary of square $-1$ on a complex
Hilbert space of finite dimension $D$. Take a positive
semidefinite operator $B$ commuting with $j$. In a paired
orthonormal basis $v_i,jv_i$ set
$$
 \Lambda_B=\sum_{\substack{1\le i\le D/2\\\mathrm{basis\ pairs}}}
                \iota_{Bjv_i}\iota_{Bv_i},\qquad
 \|\Lambda_B\|\le\tfrac12\operatorname{Tr}(B^2).
$$
Indeed the adjoint bivector is the exterior square of $B$
applied to the invariant bivector of minors §1. This proves
basis independence. An eigenbasis paired within each eigenspace
gives the stated norm by the unit contraction bound.

Let $X,Y$ be isometries onto two $j$-invariant planes, in
paired columns. Write $g_X,g_Y$ for their paired volumes and
$$
 H_B(X,Y)=\langle e^{\Lambda_B}g_X,e^{\Lambda_B}g_Y\rangle .
$$
For lists $U,V$ of $r,s$ unit-ball vectors respectively,
assume the following border is square. The lists can be
empty. We claim
$$
 \boxed{\displaystyle
 \left|\det\begin{pmatrix}X^\dagger Y & X^\dagger B U\\
                         V^\dagger B Y &0\end{pmatrix}\right|
                                  \le H_B(X,Y).}                    \tag{1}
$$
No independence or reality of either list is required.

First take each list from a paired orthonormal basis, in
whole pairs. The two bases can differ. Expand the exponential
on each side of $H_B$ in its own basis. The pair contractions
commute and square to zero. Each subset occurs once, with
its contraction vectors multiplied by $B$. The summand for
$U,V$ is the determinant in (1) before absolute values.
Indeed expand in the last $r$ columns and the last $s$ rows.
This gives the two ordered contractions and the exterior
overlap of the remaining columns. Moving the $r$ columns
first and moving the $s$ contracted directions past the
remaining directions both have even parity. Unequal
remaining degrees contribute zero.

Each square matrix here intertwines the paired antiunitaries
on the column and row coordinates. Its determinant is
nonnegative. For the invertible case the polar decomposition
has a pairing-preserving unitary of determinant one by sign §4
and a positive factor. Singular determinants vanish.
Consequently **each** such paired choice is bounded above
by $H_B$, in any two paired orthonormal frames.

## 2. Why complex borders have the same bound

For arbitrary $U,V$ first orthonormalize each list separately.
Rank deficiency gives zero. The two extracted volumes are at
most one by the column length assumptions. Let $m,n$ be
the numbers of columns of $X,Y$, and $\ell$ the rank of
$X^\dagger Y$. Use paired singular frames of this cross
matrix. They exist by diagonalizing its squared modulus in
pairs, transporting the nonzero vectors and completing
paired bases in the kernels. In particular $\ell$ is even.
Write $X=(X_1\ X_0)$ and $Y=(Y_1\ Y_0)$ in these frames,
with $\Sigma=X_1^\dagger Y_1$ the positive $\ell$-square
diagonal. Factoring out $\det\Sigma$ gives the determinant
of
$$
 \begin{pmatrix}
          0 & A U\\
          V^\dagger C^\dagger & V^\dagger K U
 \end{pmatrix},\qquad
 A=X_0^\dagger B,\quad C=Y_0^\dagger B,\quad
 K=-B Y_1\Sigma^{-1}X_1^\dagger B .                                \tag{2}
$$
For $\ell=0$ take $K=0$ and the empty determinant one.
Put $p=m-\ell$, $q=n-\ell$. Both are even.
If $A,C$ lack full row rank, or $AU,CV$ lack it, the
determinant is zero. Otherwise
$h=r-p=s-q\ge0$ by squareness.

Change the orthonormal columns of $U$ so the last $h$
span the kernel of $AU$ in these coordinates. Do the same
for $V$ and $CV$. Call the resulting last columns $U_2,V_2$.
Expansion of (2) in the first $p$ rows and first $q$ columns
bounds its modulus by
$$
 \sqrt{\det(AA^\dagger)\det(CC^\dagger)}
       \,|\det(V_2^\dagger K U_2)|
 \le \sqrt{\det(AA^\dagger)\det(CC^\dagger)}
       \prod_{\substack{1\le i\le h\\\mathrm{singular\ slots}}}\sigma_i ,
                                                                    \tag{3}
$$
where the $\sigma_i$ are the decreasing singular values
of the compression of $K$ from $\ker A$ to $\ker C$.
For the first factor use $AUU^\dagger A^\dagger\le AA^\dagger$
and the corresponding inequality for $C$. For the second
use the norm of the $h$th exterior power, by singular
decomposition.

For even $h$ this bound is attained by paired lists. Choose
the first $p,q$ columns as paired orthonormal bases of
$\operatorname{ran} A^\dagger,\operatorname{ran} C^\dagger$.
For the last columns choose paired singular vectors of the
compression in (3), which intertwines the antiunitaries.
If the product vanishes the desired bound already holds.
Thus (3) times $\det\Sigma$ is one of the nonnegative
summands in §1. For odd $h$ the two kernel dimensions are
even, so $h-1$ and $h+1$ both fit. Since
$\sigma_h=\sigma_{h+1}$, the right side times $\det\Sigma$
is the geometric mean of the corresponding two even bounds.
Both occur in the same exponential estimate even though the
list lengths change. This proves (1), also for rectangular
crosses and simultaneous null spaces.

## 3. An augmented average of signs

Let $P_X=XX^\dagger$, $P_Y=YY^\dagger$ and use paired
orthonormal complements $X^\perp,Y^\perp$. Write
$$
 S=P_X+P_Y-1,\qquad
 H_B^+=H_B(X,Y),\qquad H_B^-=H_B(X^\perp,Y^\perp).
$$
In the row frame $(X\ X^\perp)$ and column frame
$(Y\ Y^\perp)$, $S$ has diagonal blocks $X^\dagger Y$ and
$-(X^\perp)^\dagger Y^\perp$ and both off-diagonal blocks
zero. The diagonal blocks can be rectangular.

Consider $a$ appended columns and rows. Suppose each
column of $L$ has the form $P_X B u+(1-P_X)B v$,
and each column of $F^\dagger$ has the form
$P_Y B u'+(1-P_Y)B v'$, with the four vector lengths at
most $l\ge1$. Let $\|T\|\le l^2$. Then
$$
 \left|\det\begin{pmatrix}S&L\\F&T\end{pmatrix}\right|
             \le (9l^2)^a H_B^+ H_B^-.                              \tag{4}
$$
Indeed group the determinant permutations by which appended
rows and columns meet the first block, the second, or $T$.
For each of at most $3^{2a}$ assignments the signed sum
factors, up to reordering, into two determinants of type (1)
and a minor of $T$. A minus on the second cross contributes
only a fixed sign since the number of cross entries is fixed
in each assignment. Assignments of incompatible sizes give
zero. Each appended row or column costs at most $l$ by
multilinearity, including $l^{2k}$ for a $k$-square minor
of $T$. This proves (4).

If $B\ge D^{-1/2}1$ for $D>0$, a perturbation $E$ on the
first block with $\|E\|\le\epsilon$ gives
$$
 \boxed{\displaystyle
 \left|\det\begin{pmatrix}S+E&L\\F&T\end{pmatrix}\right|
    \le (9l^2)^a \exp(9D^2\epsilon)\, H_B^+ H_B^-.}                  \tag{5}
$$
Factor $-E$ as the product of two matrices of norm at most
$\sqrt\epsilon$ by singular decomposition. Use them as new
columns and rows on the first block with bottom identity
and no other couplings. Schur elimination returns $S+E$.
In the expansion in the new identity entries, retaining
$k$ new rows and columns with zero corner gives
$\binom Dk$ choices. Each new row or column has cost
$\sqrt{D\epsilon}$ by applying $B^{-1}$ and using the
same vector for both projections. Applying the counting
proof of (4) gives the additional factor
$(1+9D\epsilon)^D\le\exp(9D^2\epsilon)$.

For a finite positive law $\mu$ of planes let
$g_\mu=\int g_X\,d\mu$ and use the same convention for
another law $\nu$. Since
$\langle g_{X^\perp},g_{Y^\perp}\rangle
 =\langle g_X,g_Y\rangle$ by sign §4 applied to $S,-S$,
the two mean norms agree for each law. Hence
$$
 \boxed{\displaystyle
 \iint\sqrt{H_B^+ H_B^-}\,d\mu\,d\nu
 \le \exp(\operatorname{Tr} B^2)\|g_\mu\|\|g_\nu\| .}              \tag{6}
$$
Use nonnegativity, Cauchy–Schwarz on the two kernels,
then on the mean vectors after the two exponentials.
The operator $B$ must be common to the laws. Equations
(5)–(6) take the square root only after bounding both
complementary determinants. In particular there is no
estimate on an inverse at a mixed zero.

The [exact checks](check_overlap_weighted_deletions_dec20.py)
test the two independent paired frames, weighted exponential,
odd and unequal borders and the perturbed block expansion.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
