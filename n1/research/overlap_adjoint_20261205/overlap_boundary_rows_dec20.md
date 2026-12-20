# Both spin projections and the undivided Majorana insertions at the cuts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [matched layers (1)–(4)](overlap_boundary_bins_dec20.md)
at **74a3a1b959d03c68f76e85015b5eeae9e554cf14** with all
its conventions. We keep the original continuous spectral
variable, full matrix, positive Majorana exponent and thermal
seam. The four observed slices are the endpoints of the two
halves, $1,M,0,1-M$ in [link §1](overlap_cut_observation_dec19.md),
where $M=N/2$. There is no spatial restriction on those slices.

## 1. A bound uniform in the spatial observation cost

The following extension also applies without matching. Assume
only finite $S_A$ on a half with positive internal weight. This
omits a Haar-null set by link §4. We use two possible Fourier
lengths. Here $J$ denotes the positive integer in the Fourier
projection $P_J$ throughout, and $T=1+\log N$ as in the
matched estimate.
$$
 \begin{array}{c|c|c}
   \text{condition}&J&D_*\\ \hline
   S_A\le C_0NT & \lceil C_2NT\rceil & \lceil C_3 N^4T\rceil\\
   S_A<\infty  & \lceil C_2N^4\rceil & \lceil C_3 N^7\rceil
 \end{array}                                                         \tag{1}
$$
Use the same row throughout a comparison. The constants can
be increased. On the second row, for the normalized isometry
$Y=T_A^\dagger F_A^{-1/2}$ of [sign §2](overlap_boundary_sign_dec20.md)
we have $\|(1-P_J)Y\|\le N^{-80}$ uniformly, where $P_J$
is the Fourier projection of [mixed (4)](overlap_cut_mixed_dec19.md).
This estimate avoids the cost of $F_A^{-1}$ even at arbitrarily
small positive eigenvalues.

To verify it put $t=\tan(\theta/2)$ and multiply the function
by $\sec(\theta/2)$ as in mixed §3. The columns of the
transformed $T_A^\dagger$ are combinations with vector
coefficients of
$$
 [\lambda\cos(\theta/2)+\mathrm i\sin(\theta/2)]^{-1},
       \qquad 1/\sqrt2\le|\lambda|\le7 ,
$$
where $\lambda$ runs over eigenvalues of $H_{AA}$.
For $\lambda>0$ the expression is
$$
 \frac{2}{1+\lambda}\,
 \frac{e^{-\mathrm i\theta/2}}{1-r e^{-\mathrm i\theta}},
          \qquad r=\frac{1-\lambda}{1+\lambda}.
$$
Negative eigenvalues give the negative complex conjugate
at the absolute eigenvalue. Thus $|r|\le3/4$. The two
half-frequency lists are orthogonal. For one sign choose
$z=e^{-\mathrm i\theta}$ or its conjugate as appropriate.
For $q\le12V$ distinct real parameters $r_i$ the scalar span
after dropping the half-frequency prefactor has orthonormal
basis
$$
 h_i(z)=\frac{\sqrt{1-r_i^2}}{1-r_i z}
        \prod_{\substack{1\le l<i\\\mathrm{earlier\ parameters}}}
                            \frac{z-r_l}{1-r_l z}.
$$
Each factor in the product has boundary modulus one. The
geometric series shows that pairing with $(1-rz)^{-1}$
evaluates at $r$, so $h_i$ is orthogonal to all earlier
kernels and has norm one. It belongs to the first $i$ kernel
span by partial fractions, including a constant when one
parameter is zero. This proves the basis claim by induction.
At $z=-1$ each $|h_i(z)|^2\le7$. On $|z|=9/8$ each
$|h_i(z)|\le 16^i$ by $1-|r_i|\,9/8\ge5/32$.
The coefficient of degree $k$ is thus at most $16^i(8/9)^k$
in modulus. For vector coefficients use Cauchy–Schwarz on
the basis labels, then sum the squared geometric tail. On
the entire two-sign span the endpoint evaluation has norm
$\le C\sqrt V$, and the Fourier tail after $J$ has norm
$\le C\sqrt V\,16^{12V}(8/9)^J$. Apply this to $Y$, of
operator norm one, proving the claim for large $C_2$.

On the first row of (1), the same $Y$ tail estimate follows
from mixed (4) and the lower bound for $F_A$ of link (3).
Its endpoint evaluation is bounded by $C\sqrt J$ since
the first $2J$ Fourier slots have this evaluation norm,
and the other coefficients are bounded by
$C e^{-c|k|}e^{C N T}$ by the same analytic strip estimate.
The sum of their norms is at most one after increasing $C_2$.
Thus on both rows the endpoint evaluation norm on the
range of $Y$ is at most $C\sqrt J$.

Since $W_A$ has range in $Y$ and norm at most one,
$(1-P_J)W_A$ now has norm $\le N^{-80}$ on either row.
Repeat the common compression of matched §1, using
$\operatorname{rank}P_J\le C N^3 J$. All of (1)–(4) there
persist with $D_*$ from (1) here, with $N^{-60}$ replaced
by $N^{-55}$ throughout on the second row, since
$e^5 D_*^{3/2}N^{-70}\le N^{-55}$ for large $N$.
Matching still concerns only $\lceil C_1T\rceil$ layers.
On the second row no size restriction on any slice cost is
required. The omitted infinite costs give zero in both the
vacuum and the undivided insertion integrals by Haar nullity.

## 2. Recovering the full spin space at either endpoint

Let $L$ be the two-end isometry from link (1), and use
$\Gamma=\mathrm{chir}$ on one half. At $\theta=\pi$ the
transformed $T_A^\dagger$ equals $-\mathrm i\binom{L^\dagger}0$
by the scalar formula. Consequently
$$
 \|F_A^{-1/2}L\|\le C\sqrt J.
$$
Write $Z=K_A+\mathrm i F_A$ on the lattice as in sign §3.
For $b=b_A=\Gamma+Z$ the factor
$F_A^{1/2}b^{-1}F_A^{1/2}=Y^\dagger W_A Y$ has norm at most
one. Thus
$$
 \|T_A^\dagger b^{-1} L\|+\|L^\dagger b^{-1} T_A\|
           \le C\sqrt J,\qquad
       \|L^\dagger b^{-1}L\|\le C J .
$$
These bounds hold also with either $L$ replaced by $ZL$
or $Z^\dagger L$, since $Z$ is unitary and commutes with
$F_A$. For the opposite time spin projection use
$$
 b^{-1}\Gamma L=L-b^{-1} ZL,\qquad
 L^\dagger\Gamma b^{-1}=L^\dagger-L^\dagger Z b^{-1},
 \qquad
 \Gamma b^{-1}\Gamma=b-2Z+Z b^{-1}Z .
$$
Since $\Gamma$ interchanges $\Pi_\pm$,
$E_A=(L\ \ \Gamma L)$ is an isometry onto **all** spin
and color slots at both ends. Therefore
$$
 \boxed{\displaystyle
 \|T_A^\dagger b^{-1}E_A\|+\|E_A^\dagger b^{-1}T_A\|
        \le C\sqrt J,\qquad \|E_A^\dagger b^{-1}E_A\|\le C J .}      \tag{2}
$$
This step uses no inverse of a spatial Laplacian.
It also yields the pointwise bound $C J$ on the compression
of $D_{AA}^{-1}$ to both ends on both legs of the self double.
Indeed use the two combinations $(v,\pm\mathrm i v)/\sqrt2$
of link §3. They change the inverse into the two off-diagonal
inverses of $b,b^\dagger$. The factor of two and the unitary
full chirality preserve the estimate because the full end
space is invariant under chirality. This last assertion is
only for the self double.

## 3. An augmented determinant on the actual pair

Use the original $M_{AB}=2\,\mathrm{diag}(\Gamma,-\Gamma)D_{AB}$
in the reflected coordinates, $\mathcal B=\mathrm{diag}(b_A,-b_B)$,
$\mathcal T=\mathrm{diag}(T_A,T_B)$ on the compressed ranges
of sign §1. Write
$$
 L_1=\binom1{\mathrm i V_-},\qquad
 L_2=C^{-1}\begin{pmatrix}-\mathrm i V_+&1\end{pmatrix}
$$
with the cross projection $C$ of sign (1).
For $r$-column maps $Y_1,Y_2$ supported on the four end
slices with norms at most two, the determinant of
$M_{AB}+Y_1Y_2^\dagger$ divided by $\det\mathcal B$ equals
$$
 \det\begin{pmatrix}
  1+L_2\mathcal T^\dagger\mathcal B^{-1}\mathcal T L_1&
                  L_2\mathcal T^\dagger\mathcal B^{-1}Y_1\\
  Y_2^\dagger\mathcal B^{-1}\mathcal T L_1&
                      1+Y_2^\dagger\mathcal B^{-1}Y_1
 \end{pmatrix}.                                                     \tag{3}
$$
This is the finite cycling argument in sign §3 for
$M_{AB}=\mathcal B+\mathcal T L_1 L_2\mathcal T^\dagger$.
The first diagonal block is unitarily equivalent to the
combined operator $X_{AB}$ by sign (2)–(4). Its norm is
bounded by $1+\sqrt2$. The two off-diagonal norms are at
most $C\sqrt J$ and the last diagonal norm at most $CJ$,
by (2). Enlarge the finite space used for matched (1) by
the ranges of the upper-right block and of the adjoint
lower-left block in the same unitary frame. This costs
at most $2r$ slots already allowed in $D_*$ for $r\le12V$.
Pad the rest by ones.

Multiply the last $r$ rows and columns by $J^{-1/2}$.
The new matrix has bounded norm. The volume of its last
$r$ columns is at most $C^r$. For the first $D_*$ columns
write $B_{21}$ for the lower-left block in (3) after the
unitary change of frame and padding, before scaling.
Those columns, stacked in the two summands, and their Gram
matrix are exactly
$$
 \binom{X_{AB}}{J^{-1/2}B_{21}},\qquad
 \begin{pmatrix}X_{AB}^\dagger&J^{-1/2}B_{21}^\dagger\end{pmatrix}
 \binom{X_{AB}}{J^{-1/2}B_{21}}
       =X_{AB}^\dagger X_{AB}+J^{-1}B_{21}^\dagger B_{21}.
$$
The added term is positive of rank at most $r$ because
$B_{21}$ has $r$ rows. The upper-right block does not occur
in these columns. No Hermiticity of the update is used.
In decreasing order of the eigenvalues of the Gram matrix its first
$r$ eigenvalues are at most $C^2$. Each subsequent one is
at most the eigenvalue $r$ places earlier in the unperturbed
list by min–max on the kernel of the addition. The volume
of the first columns is therefore at most $C^r L_r^2$ with
$L_r$ of matched §2. The combined volume is at most their
product by orthogonal projection of the last columns.
Restoring the scales and taking square roots gives
$$
  2^{-6V}|\det(M_{AB}+Y_1Y_2^\dagger)|^{1/2}
       \le (C J)^{r/2} \sqrt{p_{AA}p_{BB}}\, L_r .                   \tag{4}
$$
This holds also when the mixed massless matrix is singular.

## 4. Physical minors

For $2k$ ordered rows of counting norm at most one on the
four slices let $I$ be their undivided Berezin coefficient
at an admitted pair. The rows can depend on the entire pair.
Use the actual transformed spin frame of link (1). Its
unitary change intertwines the two spin antiunitaries, so
the original charge matrix times $D_{AB}$ becomes
$\mathrm{spinJ}^{-1} M_{AB}/2$ under congruence, with
$\mathrm{spinJ}$ acting on both halves. Indeed for the
unitary change $U$, $U^T\mathrm{spinJ}^{-1}U=\mathrm{spinJ}^{-1}$
by $U\mathrm{spinJ}=\mathrm{spinJ}\bar U$ and unitarity.
The Berezin coordinate change has Jacobian of modulus one.

Orthogonalize the rows, extracting their Gram volume at
most one, with zero for dependent rows. For the orthonormal
row matrix $R$ take $J_k$ block diagonal with $k$ blocks
$\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
Add $z R^T J_k R$ to the skew matrix. The coefficient of
$z^k$ in its Pfaffian is the ordered insertion up to the
common orientation sign, since the added quadratic form
in the exponent is $z$ times the sum of the ordered disjoint
row pairs. On $|z|=1$ this adds
$2z\,\mathrm{spinJ}\,R^T J_k R$ to $M_{AB}$.
It has the form in (3) with $r=2k$ and both column spaces
supported at the four slices. Cauchy's coefficient bound
and (4) thus apply to the pointwise supremum. For $2k>12V$
the coefficient vanishes.

For any collection of the matched class of positive mass
in (1), on both legs, write $Z_\mu$ for its original vacuum
as in matched (3). Equations (2)–(3) of that proof now give
$$
 \boxed{\displaystyle
 \frac{\int_{\rm collection\times collection}
       w_A w_B w_{AB}\,\sup |I|\,dA\,dB}{Z_\mu}
                \le (C J D_*^{3/2})^k \qquad(k\ge1).}               \tag{5}
$$
The supremum includes every gauge spectator of modulus
at most one. It is measurable by compactness of the row
balls and continuity in the rows. The estimate retains
all complementary Pfaffians on vacuum-null fields.
One can sum (5) over the disjoint matched bins, retaining
the same bound. Dividing instead by the original unrestricted
$Z_0$ only decreases that contribution.

At fixed degree the two costs per pair in (1) are respectively
$C N^7 T^{5/2}$ and $C N^{29/2}$. If only the part in units
of $Z_0$ is required, the smaller cost suffices on the entire
matching event by link (6) and the unit complementary-minor
bound on the excluded slice costs. No claim of such a power
bound is made for the unmatched pairs or for general interior
rows, and the powers in (5) do not supply physical-resolution
uniformity.

The [exact tests](check_overlap_boundary_rows_dec20.py)
include both frequency polarities, the orthonormal pole basis,
noncommuting spin blocks, augmented determinants and ordered
insertions with singular original skew matrices.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
