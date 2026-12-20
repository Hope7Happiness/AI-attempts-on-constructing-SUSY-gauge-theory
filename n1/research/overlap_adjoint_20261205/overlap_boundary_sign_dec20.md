# Two Hermitian boundary signs for the full thermal Majorana weight

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use the original [measure and spin reality, §§1–2](measure_and_chiral.md),
[thermal link cuts (1)–(6)](overlap_cut_observation_dec19.md),
[mixed resolvents (1)–(3)](overlap_cut_mixed_dec19.md) and
[relative determinant (1)](overlap_cut_graphs_dec19.md) at the input.
Keep $D=(1+\mathrm{chir}\,\mathrm{sign}(H))/2$, the adjoint
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64),
one positive-exponent Majorana field, the periodic spatial spin and
antiperiodic time spin. Use the original charge and orientation.
Throughout take admitted $AB$ and finite slice costs $S_A,S_B$.
The latter condition omits a Haar-null set by link §4. There is
no lower bound imposed on the mixed massless singular values.

## 1. The two common spaces

Use $\mathcal H=L^2(\mathbb R,dt/\pi;E\oplus E)$, $J$ and
$\mathcal R$ of mixed (1)–(2). Write $S=J\mathcal R$,
$E_\pm=(1\mp\mathrm i S)/2$ for its spectral projections
at $\pm\mathrm i$, and $P_A$ for multiplication by $O_{AA}$.
In particular $P_A$ acts on functions of the spectral variable.
The projection $LL^\dagger$ of link (1) acts on lattice fields.
For $B=\mathrm{diag}(L,L)$ in the following self formula and
$R(t)=(H_{AA}-\mathrm i t)^{-1}$,
$$
 P_A(t)=\begin{pmatrix}1&0\\0&0\end{pmatrix}
               +J B^\dagger R(t)B,\quad
 S^\dagger=-S,\quad S P_A S^\dagger=1-P_A,\quad T_A P_A=T_A .
$$
These follow from the two complementary frames of mixed §1.
Use $X_{A\pm}=\sqrt2 E_\pm|_{P_A\mathcal H}$. These maps
are unitary onto $E_\pm\mathcal H$ since $P_A S P_A=0$
and $2P_A-1$ interchanges the two eigenspaces of $S$.
In particular $2E_\pm P_A E_\pm=E_\pm$.

Use $V_\pm=X_{B\pm}^\dagger X_{A\pm}$ from $P_A\mathcal H$
to $P_B\mathcal H$, and write $C=(V_++V_-)/2$ for the
cross projection $P_B|_{P_A\mathcal H}$ in this calculation.
The oblique inverse formula of mixed §1 gives
$O_{AB}|_{P_B\mathcal H}=C^{-1}$, zero on the complement,
and $\|C^{-1}\|\le1+\sqrt2$. Write $C^{-*}=(C^\dagger)^{-1}$.
On these two ranges the compression of $Q+\mathcal E_{AB}$
of graph (1) is
$$
 \begin{pmatrix}
 -\mathrm i C^{-1}V_+&C^{-1}\\
 C^{-*}&\mathrm i C^{-*}V_+^\dagger
 \end{pmatrix}
 =\binom{1}{\mathrm i V_-}C^{-1}
                          \begin{pmatrix}-\mathrm i V_+&1\end{pmatrix}.
                                                                    \tag{1}
$$
Indeed $V_+=C-\mathrm i P_B S|_{P_A\mathcal H}$ and
$V_+ C^\dagger V_-=C$. Thus $V_- C^{-1}V_+=C^{-*}$,
$V_- C^{-1}=C^{-*}V_+^\dagger$. These identities also give
the bottom-right sign from $+\Delta_{BA}S$ in mixed (2).

Retain $b_A=\mathrm{chir}+K_A+\mathrm i F_A$ and
$U_A=1-2\mathrm i W_A$, $W_A=T_A^\dagger b_A^{-1} T_A$
on $P_A\mathcal H$. The inverse exists by link (3).
Write $p_{AB}=|\det D_{AB}|^{1/2}$. In the relative determinant,
$\mathcal W=\mathrm{diag}(W_A,-W_B)$ has the minus sign
from the reversed spin frame. Use (1) and cycle the factors
in the determinant of identity plus finite rank. The result is
$$
 \begin{aligned}
 \frac{p_{AB}}{\sqrt{p_{AA}p_{BB}}}
 &=\left|\det\left[1-\mathrm i C^{-1}
                         (V_+ W_A+W_B V_-)\right]\right|^{1/2}\\
 &=\left|\det\left[(V_++V_-)^{-1}
                         (V_+U_A+U_B V_-)\right]\right|^{1/2}.
 \end{aligned}                                                       \tag{2}
$$
In particular the two $U$ factors occur on different sides.
Only the combined operator has been assigned a determinant.

## 2. The sign in the spectral variable

On $\mathcal H$ take the Hermitian involution $Q_{\rm H}$
with kernel $-\mathrm i\,\mathrm{pv}/(t-u)$ against $du/\pi$,
where $\mathrm{pv}$ denotes principal value. On $e^{\mathrm i t\xi}$
its multiplier is $-\mathrm{sign}(\xi)$, by integrating the odd
part with factor $e^{-\epsilon|t-u|}$ and taking
$2\arctan(\xi/\epsilon)/\pi\to\mathrm{sign}(\xi)$.
Plancherel gives the involution and $Q_{\rm H}S=-S Q_{\rm H}$.
For real $\lambda\ne0$ the scalar identity is
$$
 Q_{\rm H}(\lambda+\mathrm i t)^{-1}
      =\mathrm{sign}(\lambda)(\lambda+\mathrm i t)^{-1}.
$$
Indeed the integrand factors into $(\lambda+\mathrm i t)^{-1}$
times $-\mathrm i/(t-u)+1/(\lambda+\mathrm i u)$.
Use principal value at $t$ and symmetric truncation at infinity.

The following operator identity includes the full orthogonal
complement of the boundary rows:
$$
 S[Q_{\rm H},P_A]
       =T_A^\dagger T_A+S T_A^\dagger T_A S^\dagger .                \tag{3}
$$
Its left kernel is
$$
 \frac{\mathrm i J(P_A(u)-P_A(-t))}{t+u}
   =-\mathrm i B^\dagger\frac{R(u)-R(-t)}{t+u} B
   =B^\dagger R(-t)R(u)B .
$$
The quotient extends across $u=-t$ by the resolvent identity.
The last kernel factors through a finite-dimensional space with
square-integrable factors by the doubled Wilson gap. This proves
the operator equality first on smooth compactly supported tests,
then by density. In fact the two block columns of $B^\dagger R(-t)$
are $T_A^\dagger$ and $-S T_A^\dagger$ as maps to functions.
This uses anticommutation of $H_{AA}$ with the same block
rotation $J$ on the two lattice copies.

By link (2)–(3), $F_A=T_AT_A^\dagger>0$. Put
$Y=T_A^\dagger F_A^{-1/2}$. This is an isometry to the
projection range. The doubled sign has diagonal $K_A,-K_A$
and off-diagonal $F_A$, so $K_A F_A=F_A K_A$ and
$K_A^2+F_A^2=1$. Acting on the first column by the scalar
sign formula gives
$$
               Q_{\rm H}Y=Y K_A-SY F_A .
$$
Now define on $P_A\mathcal H$ the unitary
$$
 Z_A=X_{A-}^\dagger Q_{\rm H} X_{A+}
     =P_A(1+\mathrm i S)Q_{\rm H}P_A .
$$
Unitarity follows since $Q_{\rm H}$ exchanges $E_\pm$.
By compressing (3),
$$
 \operatorname{Im} Z_A=P_A S Q_{\rm H}P_A=T_A^\dagger T_A,\qquad
 Z_A Y=Y(K_A+\mathrm i F_A).
$$
Here $\operatorname{Im}Z_A=(Z_A-Z_A^\dagger)/(2\mathrm i)$.
The range of $Y$ reduces $Z_A$ since its restriction there
is unitary. On the remaining space $Z_A$ is a Hermitian
involution and $U_A=1$.

## 3. The physical sign and its real structure

On the range of $Y$ write $Z=K_A+\mathrm i F_A$ in lattice
coordinates. There $U_A Z_A$ acts by
$$
 Z-2\mathrm i F_A^{1/2}(1+Z^\dagger\mathrm{chir})^{-1} F_A^{1/2}.
$$
Indeed $b_A^{-1} Z=(1+Z^\dagger\mathrm{chir})^{-1}$ and
$F_A$ commutes with $Z$. For a unitary $V$ with invertible
$1+V$, $(1+V)^{-1}+(1+V^\dagger)^{-1}=1$.
Apply this to $V=Z^\dagger\mathrm{chir}$. The imaginary
part of the displayed operator is $F_A-F_A=0$. Thus on
the whole projection range $U_A Z_A$ is a Hermitian involution.

Transport both operators to the same $E_+\mathcal H$:
$$
 \widehat R_A=X_{A+}U_A Z_A X_{A+}^\dagger,\qquad
 \widehat Z_A=X_{A+}Z_A X_{A+}^\dagger
             =(2P_A-1)Q_{\rm H}|_{E_+\mathcal H}.
$$
For the last expression use $2E_+P_A E_-=E_+(2P_A-1)E_-$.
The full denominator obeys
$\|[(\widehat Z_A+\widehat Z_B)/2]^{-1}\|\le1+\sqrt2$.
Indeed $V_- Z_A=Z_B V_+$, by cancellation of the common
$E_-$ frame, and $X_{B+} C Z_A X_{A+}^\dagger$ is this
average. Multiply the numerator and denominator in (2)
on the left by $X_{B+}$ and on the right by $Z_A X_{A+}^\dagger$.
This conjugates their relative operator by a unitary and proves
$$
 \boxed{\displaystyle
 \frac{p_{AB}}{\sqrt{p_{AA}p_{BB}}}
   =\left|\det\left[(\widehat Z_A+\widehat Z_B)^{-1}
                            (\widehat R_A+\widehat R_B)\right]\right|^{1/2}.}
                                                                    \tag{4}
$$
Only $\widehat R_A-\widehat Z_A$ and its partner are required
to have finite rank. The numerator may be singular. In detail
if $1+K$ denotes the combined operator in (4), then
$$
 K=(\widehat Z_A+\widehat Z_B)^{-1}
   [(\widehat R_A-\widehat Z_A)+(\widehat R_B-\widehat Z_B)],
 \qquad \operatorname{rank}K\le12N^4 .
$$
The range of $K$ plus that of $K^\dagger$ is finite and
reduces $1+K$, which is identity on the orthogonal complement.
Define the determinant on that finite sum. Enlarging it by
any finite space of extra directions leaves the determinant
unchanged. The same definition commutes with unitary changes
of frame. For the cycling used in (2), if $D$ is finite rank
and $B$ bounded between the relevant spaces, write $D=LM$
through a finite coordinate space. Both $\det(1+BD)$ and
$\det(1+DB)$ reduce to $\det(1+MBL)$ by finite elimination
on the ranges and adjoint ranges of the factors through this
coordinate space. Hence (4) uses no regularization limit.
The square root of the absolute value is the continuous
nonnegative real function including zero. A common finite
space for a *family* of pairs is a separate requirement for
the application of (5).

Use $j v=\mathrm{spinJ}\,\bar v$ on each spin-color copy.
The donor reality, real thermal sign and real adjoint shifts
give $j^2=-1$ and commutation with the Wilson matrices,
chirality and the end projections. Write
$\mathcal J f(t)=j f(-t)$ on both components of the boundary
space. Then $\mathcal J$ commutes with $S,Q_{\rm H},P_A$
and intertwines $T_A^\dagger$ with $j$. For the Hardy kernel
both conjugation of $\mathrm i$ and reversal of $t-u$ change
sign. Consequently $\mathcal J$ interchanges $E_\pm$,
$\mathcal J Z_A\mathcal J^{-1}=Z_A^\dagger$ and
$\mathcal J U_A\mathcal J^{-1}=U_A^\dagger$
by $j b_A j^{-1}=b_A^\dagger$. On the common positive space
the fixed antiunitary $Q_{\rm H}\mathcal J$ has square $-1$.
In the $X_{A+}$ frame it is $Z_A^\dagger\mathcal J$. Hence
$$
 (Z_A^\dagger\mathcal J)(U_A Z_A)
                  (Z_A^\dagger\mathcal J)^{-1}
   = Z_A^\dagger U_A^\dagger Z_A^\dagger Z_A
   =(U_A Z_A)^\dagger=U_A Z_A .
$$
Thus every $\widehat R_A$ commutes with one common
antiunitary. The same conjugation sends $\widehat Z_A$ to
$\widehat Z_A^\dagger$.

## 4. The exponent in finite dimension

For two Hermitian involutions with this same antiunitary
in a finite space, take their positive eigenspaces. The
complex dimension of each is even. Take unit exterior
volumes $g_A,g_B$ of orthonormal bases ordered in pairs
$v,(Q_{\rm H}\mathcal J)v$. This choice is intrinsic.
A unitary preserving the pairing has conjugate spectral
pairs and even multiplicities at real eigenvalues, hence
determinant one. For different degrees use orthogonal
exterior summands. Then
$$
 \left|\det[(\widehat R_A+\widehat R_B)/2]\right|^{1/2}
                        =\langle g_A,g_B\rangle\ge0                  \tag{5}
$$
for such finite signs. For unequal dimensions a positive
vector of the larger plane perpendicular to the smaller
gives zero. Otherwise diagonalize the compression of the
second plane projection to the first, in paired orthonormal
vectors. Project each pair into the second plane and divide
by its common positive length $c_i$, completing the missing
pairs for length zero. This gives cross products $c_i,c_i$
for each paired slot $i$, so the exterior overlap is
$\prod_{i\ {\rm paired\ slots}} c_i^2$. On each ordinary
two-dimensional angle block the involution average has
eigenvalues $c_i,-c_i$ by writing the second unit vector
as $(c_i,\sqrt{1-c_i^2})$. Common and orthogonal directions
give factors one and zero respectively. The pairing gives
the fourth power before taking the square root. This proves (5).

Equation (5) alone cannot be applied to the individual
infinite factors in (4). A reduction to finite dimension
must control the two backgrounds as well as small mixed
singular values. The [exact tests](check_overlap_boundary_sign_dec20.py)
use both noncommuting phases and an opposite pair of planes.
They test the finite identities and kernel signs only.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
