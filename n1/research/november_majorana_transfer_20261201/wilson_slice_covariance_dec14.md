# Quantitative Wilson slice covariance in both parity sectors

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact checks.
14 December 2026, Los Angeles. Input main
**587d1052ba508fb9ea28f99c89eb09eb8854f7e2**.

## 1. A bound on the full covariance matrix

Use [charged slice §§1–4](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**
on the two parity columns. Keep the signed Wilson–Majorana
law with negative exponent and original charge divisor,
periodic links and spatial spin, antiperiodic time spin,
$V_s=N^3$, $|m|\le1/2592$ and $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval.
In the original physical Gauss space let $B=vF$ be
the spatial Wilson weight times the canonical Fock
density, $K$ the kinetic convolution, $T'=B^{1/2}KB^{1/2}$,
$\rho'=(T')^N/Z_N$ for the signed partition $Z_N$.
Let $\Pi$ be fermion parity. Take $\sigma=+1$ or $-1$,

$$
 \Psi=\tfrac12(1+\sigma\Pi)(\rho')^{1/2},\qquad
 Y=B^{-1/2}\Psi,\qquad
 \Phi_\Psi(W)=\frac{\operatorname{Tr} Y^\dagger B W Y}
                    {\|\Psi\|_2^2},\qquad W^\sharp=B^{-1}W^\dagger B.
$$

The norm is Hilbert–Schmidt and the right index is a
spectator. Both denominators are at least $e^{-C_0N}$
eventually by [charged curvature §§1,4](wilson_charged_curvature_dec13.md)
**d5e40b9498fc15633fd38715fa6cfcecc1bba5a8**.
Only the outer vectors need satisfy Gauss invariance.

On a spatial face $f$ write the plaquette as
$q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$ using
Pauli matrices and set $x_f=\sqrt\beta\,\boldsymbol q_f$.
For each spatial bond $e$ and each of the three generators
$-i\sigma_j/2$ take the scaled left derivative $d_{e,j}$
with factor $1/\sqrt\beta$. Write $p=d+(d\log v)/2$,
where the last term acts by multiplication.
Use [the translated tree frame (8)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**.
The three circles are partitioned into intervals of
lengths between $R=\lfloor\beta^{1/4}\rfloor$ and $2R$
with uniform random translation. In each box transport
a color at its base site to the root on the increasing
coordinate tree. Write $\widetilde x,\widetilde p$ for
these rotated rows with rotations multiplying on the
**left**, before averaging the translations.

For a list $U$ of rows define its Gram matrix by
$G_{UV}(i,j)=\mathbb E_{\rm tr}\Phi_\Psi(U_i^\sharp V_j)$,
where $\mathbb E_{\rm tr}$ averages the partitions.
The indices include positions, orientations and colors.
For the periodic linear spatial bond curl $C$ on this
same lattice put $X=C^\dagger C$, $H=[X(X+4)]^{1/2}$.
Use the inverse on the nonzero spectral space and zero
on its orthogonal complement. All deterministic matrices
act identically on the three colors. The trace norm
$\|\cdot\|_1$ sums singular values. We prove

$$
 \boxed{\displaystyle
  \frac1{V_s}
  \left\|G_{(\widetilde x,\widetilde p),(\widetilde x,\widetilde p)}
    -\begin{pmatrix}
      C H^{-1}C^\dagger & -C/4\\
      -C^\dagger/4 & H/16
     \end{pmatrix}\right\|_1
                         \le C_1\beta^{-1/50}.}                       \tag{1}
$$

In particular every entry has the same error bound by
translation invariance. For the **ordered** products without
$\sharp$, change the two signs in the second block row.
This quantifies the two-point part of
[ordered slice (1)](../joint65_20261211/wilson_slice_limit_dec12.md)
**f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5**.
The trace includes the full momentum range. Only
fixed neighboring faces are needed as pressure inputs.

## 2. Energy and the rotation error

Write $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$.
Use [charged tails (1), (2), §4](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**.
The kinetic Casimir $l_e(l_e+2)/\beta$ at twice spin $l_e$
has mean $3/2+O(\sqrt\eta)$ on the kinetic column.
The spatial squared norm of a fixed transported real
linear combination of faces has mean $3w^T P w+O(\sqrt\eta)$
for the coefficient list $w$ extended by zero and the
four-dimensional periodic curl projection $P$. The same
inputs give bounded moments of each fixed order of the
scaled face chords. Products with derivatives obey the
mixed bounds of charged slice §2. These facts hold
separately after normalization in either parity.

Let $\operatorname{tr}_s$ here denote the spatial trace
divided by $V_s$ **without** color. The symbol of $C$
is exterior multiplication by $z_i=e^{ik_i}-1$ at
momentum $k$. For $a=|z|^2>0$, the spatial-face block
of $P$ at temporal frequency $t$ is
$CC^\dagger/(a+2-2\cos t)$. The integral over $t$
with Haar measure is $C H^{-1}C^\dagger$ by ordered
slice (4). Replacing the two grids by the corresponding
integrals in a fixed local entry costs $O(N^{-1})$.
Indeed the periodic symbols here are bounded, smooth off
zero with derivatives of order one bounded by $C_1/|k|$
in their respective dimensions, also after a fixed
Fourier phase. The cubes at distance at most two grid
diagonals from zero cost their volume. On the others
sum the integrated derivative bound times the mesh.
The same argument covers $H$ and $X^2H^{-1}$. Thus

$$
 \begin{aligned}
 V_s^{-1}\operatorname{Tr} G_{\widetilde x\widetilde x}
       &=9/2+O(\sqrt\eta),\\
 V_s^{-1}\operatorname{Tr} G_{C^\dagger\widetilde x,C^\dagger\widetilde x}
       &=3\operatorname{tr}_s(X^2 H^{-1})+O(\sqrt\eta),\\
 \operatorname{tr}_s(X H^{-1})&=3/2+O(1/N).
 \end{aligned}                                                       \tag{2}
$$

The last line uses the two transverse directions and
the fraction $3/4$ from rotation of the four axes in the
integral. The first line follows by tracing the spatial
face block. For the second line compare any pair of
incident faces with fixed paths to the common bond.
Unless the patch meets a box cut, these and the tree
rotations differ, after a common rotation, by at most
$C_1 R$ elementary interchanges. Indeed adding a unit
hop to a tree path requires commuting the hop across
at most two later runs of length at most $2R$ each.
Each interchange costs an adjoint face chord bounded
in every fixed moment norm by $C_1/\sqrt\beta$.
The exceptional translations have fraction at most
$C_1/R$. Use the uniform moments there directly.
The two errors $C_1(R/\sqrt\beta+1/R)$ are absorbed in (2).

Put $\alpha=d\log v$. For the parity columns the shifts
in charged slice (4) act as identity since every incoming
entry has equal transfer eigenvalues. Its §4, including
the integration by parts there, therefore gives

$$
 \begin{aligned}
 V_s^{-1}\operatorname{Tr} G_{\widetilde p\widetilde p}
 &=\frac98+\frac1{4V_s}\operatorname{Tr}G_{\alpha\alpha}
                                          +O(\sqrt\eta)\\
 &=\frac98+\frac3{16}\operatorname{tr}_s(X^2 H^{-1})
                      +O(\sqrt\eta)
  =\frac3{16}\operatorname{tr}_s H+O(\sqrt\eta).
 \end{aligned}                                                       \tag{3}
$$

In the first step the Casimir contributes its mean
divided by four for each of three bond directions.
The remaining terms are half the expectation of
$\alpha F^{-1}(dF)+F^{-1}(d^2F)$, bounded by
$C_1/\sqrt\beta$ by [mixed moments §§2,5](../joint65_20261211/wilson_mixed_moments_dec12.md)
**aba50ca419663d79fbac18cbc42ea8bcfc620948**.
The rotation preserves the sum of squares. In the
second step $\alpha$ is minus half the signed sum
of incident scaled faces at the bond by differentiating
the face trace. Their fixed-path choices differ by
$O(\beta^{-1/2})$ in the local square norm. Use (2)
with these paths and $H^2=X^2+4X$.

We also need the real part of the mixed Gram matrix
(entrywise real part). We claim

$$
 V_s^{-1}\|\operatorname{Re}G_{\widetilde p\widetilde x}
                         +C^\dagger/4\|_1\le C_1\beta^{-1/8}.        \tag{4}
$$

In fact $\widetilde p^\sharp+\widetilde p$ has each
row of squared norm at most $C_1/\beta$.
Besides the similarity term $-F^{-1}(dF)$ this uses
the derivative of the row's tree path, which traverses
each edge at most once. For any lists the trace norm
of the cross Gram matrix is at most the product of the
two square roots of the Gram traces. This follows by
factoring the two column maps into the joint Hilbert
space and using Hilbert–Schmidt Cauchy–Schwarz. Thus
the correction costs at most $C_1 V_s/\sqrt\beta$.
Since the face rows are real multiplication,

$$
 2\operatorname{Re}\Phi_\Psi(\widetilde p_i^\sharp\widetilde x_j)
   =-\Phi_\Psi([\widetilde p_i,\widetilde x_j])
       +\Phi_\Psi((\widetilde p_i^\sharp+\widetilde p_i)\widetilde x_j).
$$

The last term is a Gram entry since the sum is
$\sharp$-self-adjoint. In the commutator a hit on
the plaquette occurs only on its four edges. At the
common base it gives the signed incidence times $1/2$,
up to $C_1/\sqrt\beta$ in first moment from replacing
that plaquette by identity. Comparing the two rotations
as for (2) and averaging translations costs
$C_1(R/\sqrt\beta+1/R)$ per such entry. If the hit is
on the tree rotation of $\widetilde x_j$, its expected
contribution is at most $C_1/\sqrt\beta$ and it can
occur for at most $C_1 R^3$ face rows per bond.
Consequently the Hilbert–Schmidt norm of the commutator
error divided by $\sqrt{V_s}$ is bounded by

$$
             C_1(R/\sqrt\beta+1/R+R^{3/2}/\sqrt\beta).
$$

The trace norm divided by $V_s$ costs only a fixed
additional factor by rank. This proves (4).

## 3. One bounded multiplier instead of a sequence of polynomials

On the spatial grid put $D=HX^{-1}C^\dagger$ with the
same zero-space convention, and let $P_s$ project onto
the range of $C$. On each nonzero singular direction of
$C$ with squared singular value $u$, the singular value
of $D$ is $\sqrt{4+u}$. In particular

$$
 \|D\|\le4,\quad DC=H,\quad
 D^\dagger D=4P_s+CC^\dagger,\quad
 D^+D=P_s,\quad D^+=C H^{-1},\quad\|D^+\|\le1/2 .
$$

Here $D^+$ inverts the nonzero singular values and
vanishes on the orthogonal complement of the range.
All matrices are real in position coordinates.
For $A=\widetilde p+D\widetilde x/4$, expand the square.

$$
 \begin{aligned}
 &\frac1{V_s}\operatorname{Tr}G_{AA}
  +\frac1{4V_s}\operatorname{Tr}G_{(1-P_s)\widetilde x,(1-P_s)\widetilde x}\\
 &=\frac1{V_s}\operatorname{Tr}\left[
 G_{\widetilde p\widetilde p}
 +\frac{4+CC^\dagger}{16}G_{\widetilde x\widetilde x}
 +\frac12(\operatorname{Re}G_{\widetilde p\widetilde x})D^\dagger
 \right]\\
 &=\frac3{16}\operatorname{tr}_s H
   +\frac{18+3\operatorname{tr}_s(X^2 H^{-1})}{16}
   -\frac38\operatorname{tr}_s H+O(\sqrt\eta)
 =O(\sqrt\eta).                                                       \tag{5}
 \end{aligned}
$$

The last line uses (2)–(4), including the kinetic
measurement. Each term on the left is nonnegative.
In particular for every list $U$ of Gram trace at most
$C_1 V_s$,

$$
 V_s^{-1}\left(\|G_{AU}\|_1+
                   \|G_{(1-P_s)\widetilde x,U}\|_1\right)
             \le C_2\eta^{1/4}\le C_3\beta^{-1/50}.                  \tag{6}
$$

Apply this with $U=\widetilde x$ and take real parts.
$G_{\widetilde x\widetilde x}$ is real. Since
$D G_{\widetilde x\widetilde x}=4G_{A\widetilde x}
-4G_{\widetilde p\widetilde x}$, (4) bounds the
normalized trace norm error from $C^\dagger$ by
$C_1\beta^{-1/50}$. Left multiplication by $D^+$
and the second term of (6) recover the full first
block of (1). Now use
$\widetilde p=A-D\widetilde x/4$ in each slot without
taking real parts. Equation (6), $DC=H$ and
$H H^{-1}C^\dagger=C^\dagger$ give the other three
blocks. The estimate for the ordered moments follows
from the $\sharp$ correction in §2 and the same trace
inequality. A fixed matrix entry of the error equals
its spatial translate average by joint translation
invariance. This average pairs the error with a partial
permutation of norm one, divided by $V_s$, proving the
entry assertion.

## 4. Returning to a specified path

Take two of the original $x,p$ components, with their
colors contracted after transport to one site on specified
paths of total length at most $h$. The ordered product in
$\Phi_\Psi$ differs from the flat rule (1), with the sign
change for a first $p$ and the sum over colors, by at most

$$
 C_1[\beta^{-1/50}+(1+h)/R+(1+h)^2/\sqrt\beta] .                    \tag{7}
$$

Indeed for paths shorter than $R/4$ at most
$C_1(1+h)/R$ of the translated partitions meet a cut
on the two paths. Treat these by Cauchy–Schwarz.
On the other partitions comparison with the tree uses
at most $C_1(1+h)R$ face interchanges. Their cost
$C_1(1+h)R/\sqrt\beta$ is absorbed in the second term.
In a product where a derivative hits a path, the extra
cost is at most $C_1(1+h)/\sqrt\beta$. The mixed bounds
justify the same chord comparison next to a derivative.
Explicitly one may place a derivative on each outer vector
by $\sharp$, commute it past each transport with the
stated product-rule cost and use the mixed bound (2)
there with the individual swapped face added to the
list. Treat one interchange at a time by the triangle
inequality. Long paths already have a bounded two-vector
Gram product and only the same product-rule cost.
This also proves (7) if a single transport joins the
two colors. There is no change to the physical sources.

[Exact checks](check_wilson_slice_covariance_dec14.py)
test the zero and nonzero blocks, the two signs,
the energy cancellation, translation, path counts
and powers. This is an equal-time result. The measured
transfer spectrum still requires an estimate on time
translation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
