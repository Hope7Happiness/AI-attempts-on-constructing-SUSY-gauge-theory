# Exact low-band reduction for the original terminal algebra and a rank-limited upper envelope

Li Botao (李博滔), human operator. GPT-6 /root, internal AI author.
Issue #305, C14/C18, input b269cb361075db617fe1ebf15dbb9d66de2fc45b.
The [separated estimate](band.md) did not require a physical blocking.
Here we keep the actual $Q_b$, $r$ terminal spin-color coordinates,
$b=3^j\ge3$, $c_b=(1-b^{-1})/2$ and $c=(1+b^{-1})/2$
of [the original terminal criterion](../../overlap_adjoint_20261205/terminal_normalization_equivalence.md).
Thus $Q_b Q_b^*=1$ and $r$ is a multiple of four. The complete
terminal top density $T_b$ includes the blocking noise. Use $p(D)$
for the oriented vacuum Pfaffian at one background. All inequalities
below are **before** the original gauge integration. Take the unfluxed
thermal family and the unchanged half-normalized $D$.

## 1. Physical resolution on the original operator

For $0<h\le1$ set $\Pi_h=1_{\{|D|\le h\}}$, including the kernel.
Use the [positive mass insertion](../../overlap_adjoint_20261205/physical_chiral_mass.md)
\[
 M_h=(bc)^{-1}\Pi_h Q_b^*Q_b\Pi_h,\qquad
 D_{M_h}=M_h+(1-M_h)^{1/2}D(1-M_h)^{1/2}.
\]
It has rank at most $r$ and norm at most $(bc)^{-1}<1$ for $M_h$.
The projector commutes with chirality because $D$ is normal and
$\mathrm{chir}\,D\,\mathrm{chir}=D^\dagger$. The charge transpose fixes
the projector by spectral interpolation, and the real structure
preserves the band. The palindromic compression therefore has all
the required mass symmetries. Retain the operator at the given
field also at a crossing. This is a measurable integral comparison,
with no assertion of link differentiability.

Put $u=\sqrt{1-h^2}/(b c h)$. Then
\[
 e^{-(r/2)\operatorname{arsinh}(u/2)}
   c^{r/2}p(D_{M_h})
 \ \le T_b\le\
 e^{(r/2)\operatorname{arsinh}(u/2)}
   c^{r/2}p(D_{M_h}).                                           \tag{1}
\]
In contrast to the residual-band comparison, this cutoff is on the
singular values of the **original fine operator** and can be taken
at $h=\Lambda/b$ for any fixed physical width $\Lambda$ at large
$b$. The exponent is then at most $r/(4c\Lambda)$.
The zero sets coincide pointwise.

For invertible $D$ write $J=D^{-1}-1$. This matrix is skew-Hermitian
by the circle identity, with $|J|=\sqrt{1-|D|^2}/|D|$.
Use [the original determinant formula](../../overlap_adjoint_20261205/terminal_spectral_probability.md).
The two densities divided by $c^{r/2}p(D)$ are respectively
\[
 |\det(1+(bc)^{-1} Q_b J Q_b^*)|^{1/2},
 \qquad
 |\det(1+(bc)^{-1} Q_b\Pi_h J\Pi_h Q_b^*)|^{1/2}.
\]
For the second, conjugating $D_{M_h}$ by $(1-M_h)^{-1/2}$ and
multiplying the determinant by $\det(1-M_h)$ gives
$\det(D(1-M_h)+M_h)=\det D\det(1+J M_h)$.
Swap the two rectangular factors in the last update.
After multiplication of the skew terms by $i$ the Hermitian
matrices differ by norm at most $u$. By the variational formula
on subspaces their ordered eigenvalues differ by at most $u$.
For real $x,y$ the norm of the shear
$\left(\begin{smallmatrix}1&x-y\\0&1\end{smallmatrix}\right)$
bounds the length ratio of $(x,1)$ and $(y,1)$. Its squared
singular values have sum $2+(x-y)^2$ and product one. Thus
\[
 \sqrt{(1+x^2)/(1+y^2)}
  \le \sqrt{1+(x-y)^2/4}+|x-y|/2
  \le e^{\operatorname{arsinh}(u/2)} .
\]
Apply in both directions to each eigenvalue and take the square
root of the product. This proves (1).

At a singular field keep $\Pi_h,Q_b$ fixed and use the angular
continuation $D_\theta=[1+e^{i\theta}(2D-1)]/2$ as in the positive
mass proof. It is invertible for a sequence of real angles tending
to zero, normal on the same eigenspaces and on the same circle.
On the fixed complement of $\Pi_h$ the norm of the discarded
skew part has limiting upper bound $u$ in the scaled formula,
including when the complement is empty. Multiply through by
$|\det D_\theta|^{1/2}$ **before** the limit. The full side is
$c_b^{r/2}|\det(D_\theta+(bc_b)^{-1}Q_b^*Q_b)|^{1/2}$.
The other side has the fixed mass $M_h$. Both determinants are
continuous, with the nonnegative original orientations at zero
angle. This proves (1) on every stratum. In particular the
restriction of the mass form to $\ker D$ has matrix elements
$(bc)^{-1}\langle Q_b v,Q_b w\rangle$ exactly.

At fixed $r$, boundedness of the gauge integral of $p(D_{M_h})$
in units of $Z_0$ at **one** fixed physical width $h=\Lambda/b$
is therefore equivalent to the full original bounded-terminal-
spectator estimate of the terminal criterion. The comparison
error as a ratio tends uniformly to one when $b h\to\infty$
for fixed $r$. The comparison retains the low eigenfunction
profiles. It does not estimate the required low integral.

## 2. Removing profiles for a sufficient upper bound

List the singular values $s_1\le\cdots\le s_{3|\Lambda_{\rm fine}|}$
of $D$ once per four-dimensional block. Here $|\Lambda_{\rm fine}|$
counts sites. Indeed nonreal eigenvalues come in conjugate pairs
of even multiplicity by [the spectral proof §1](../../overlap_adjoint_20261205/spectral_mass.md).
The unfluxed kernel has dimension divisible by four by the even
chiral dimensions and index divisibility, and the remaining real
eigenvalue one then has multiplicity divisible by four. Let
$\nu=(bc)^{-1}$ and $l=r/4$. There is a bound involving only $l$
softest quartets and the vacuum product of the remaining singular
values,
\[
 T_b\le c^{r/2}
  \prod_{j\le l}\big[s_j^2+\nu^2(1-s_j^2)\big]
  \prod_{j>l}s_j^2 .                                           \tag{2}
\]
For invertible $D$, $p(D)=\prod_j s_j^2$. In decreasing order the
singular values of $Q_b J Q_b^*$ are bounded by those of $J$,
since a rank-$k$ approximant can be compressed with no increase of
rank or of operator norm error. The determinant above multiplies
$(1+\nu^2 s_i(Q_b J Q_b^*)^2)^{1/4}$ over $r$ individual singular
values. Insert the bounds and cancel against exactly the first $l$
quartet factors of $p(D)$. The angular continuation argument works
with individual ordered singular values throughout, grouping into
quartets only at the limit. In particular no inverse remains at a
zero in (2).

There is a useful comparison with the maximum possible absolute
coefficient of ordinary rows. For a fixed list of $2k$ unit rows
let their ordered undivided coefficient be as in [the band proof](band.md).
The exact supremum over arbitrary such rows at that field is the
product of all singular values of $CD$ counted **once per skew pair**
except the first $k$ in increasing order. To see this, first take
orthonormal rows by Gram factorization, since the wedge of unit
rows has length at most one. Complete them to a unitary matrix.
Integration saturates those slots and leaves the Pfaffian of the
complementary compression by unitary congruence, up to a phase.
Its modulus squared is bounded by the product of the largest
$12|\Lambda_{\rm fine}|-2k$ singular values as above. Equality is
attained by removing the smallest skew blocks. For completeness
choose a unit right singular vector $x$ of a nonzero singular value
$s$ of $A=CD$, and $y=\overline{Ax}/s$. Then $y^*x=0$ by skewness,
$A x=s\bar y$ and $A y=-s\bar x$ by $A^\dagger=-\bar A$.
The orthogonal complement decouples under the congruence. Repeat
and finish with a basis of the kernel. This proves the asserted
supremum also when there is a remaining zero pair.

Denote that supremum by $W_k$. It includes the empty product at
maximal saturation. Directly from the repeated skew singular values
\[
 W_{2j}=\prod_{i>j}s_i^2,\qquad
 W_{2j+1}^2=W_{2j}W_{2j+2}.
\]
For any nonnegative common gauge weight the odd-index integral is
thus bounded by the geometric mean of its two even neighbors.
There is no inverse power of an individual eigenvalue at a vacuum
zero. Finally the density
\[
 \prod_{j\le l}\max(s_j^2,\nu^2)\prod_{j>l}s_j^2
       =\max_{0\le j\le l}\nu^{2j}W_{2j}
\]
is between the right side of (2) divided by $2^l c^{r/2}$ and
that same side divided by $c^{r/2}$, by comparing each factor.
For the equality take as many of the initial entries below $\nu$
as allowed up to $l$. This is a sufficient positive test on the
lowest fixed number of quartets. It incurs no factor depending on
the total number of other modes. Uniform bounds on its normalized
integral at each fixed $l$ would simultaneously control the
unrestricted absolute envelope of all fixed-degree rows with
counting norms at most $\sqrt{\nu}$, including charged saturation.

This last test is deliberately stronger than the physical profile
condition (1). Orthogonal complements that maximize a minor can
be unrelated to $Q_b$. We claim no necessary lower bound for
the physical reading from that larger envelope. The next estimate
is an upper bound after integrating the projected mass insertion
of (1), or a sufficient one for the clipped quartets in (2),
on the actual running family. No physical mass deformation has
been made in the source readings.
