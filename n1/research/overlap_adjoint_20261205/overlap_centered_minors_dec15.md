# A single minor for mixed centered lines including the full kernel

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. The fixed-field reading

Use the [massless thermal adjoint half overlap](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**,
[centered factors and signs](reflected_chiral_powers.md)
**d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1**,
[the kernel residue (1)](profile_ordered_terminal_source.md)
**9f78f2452f12f2c231836867c4c2dcbc4851b49d** and
[the matched chiral decomposition](terminal_paired_visibility.md)
**a6935f243e4caccd35704daf009ba82e8409b710**.
Fix any admitted field on $N=32\cdot3^j$ with the
original seam. Keep the massless operator $D$, charge
$C$, positive exponent $\lambda^T C D\lambda/2$ and
$\operatorname{Pf}(C)=1$. All line counts below are
quaternionic. A line is a complex two-plane preserved
by the paired antiunitary.

Let $E_\pm$ include the entire zero spaces of the two
chiralities, with $h_\pm$ orthonormal lines respectively,
and $E=(E_+,E_-)$. Let $D^+$ be the inverse on the
kernel complement, zero on the kernel. Write
$K=D^+-(1-EE^*)$, skew Hermitian and reversing chirality,
and $K_{+-}$ for its block from minus to plus.
Let $R_\pm$ include selected orthonormal lines of their
respective chiralities, $k_\pm$ in number. Put
$R=(R_+,R_-)$ and $k=k_++k_-$. For the projections
$P_i$ on the selected individual lines use $B(R_+,R_-)$
for the **undivided** Berezin integral of

$$
          \prod_{i\ {\rm selected\ lines}}
                       (\lambda^T C P_i\lambda/2-1) .
$$

For the empty selection this is the original vacuum
Pfaffian. The selected lines may be fine coordinate
lines or transported physical rows. Write $p_{\rm red}$
for the product of square roots of the nonzero singular
values of $D$, counting complex multiplicities. The
reading is zero unless

$$
                 k_+-h_+=k_--h_-=m\ge0 .                           \tag{1}
$$

With (1) the following square quaternionic matrix and
its **complex** determinant give the exact reading,

$$
 \boxed{\displaystyle
 B(R_+,R_-)=p_{\rm red}
       \left|\det_{\mathbb C}\!
          \begin{pmatrix}
           R_+^*K_{+-} R_- & R_+^* E_+\\
           -E_-^*R_- & 0
          \end{pmatrix}\right| .}                                    \tag{2}
$$

The empty determinant is one. The entries use the full
inverse on the complement, including its relative
phases. All color-frame rotations within a selected
subspace leave (2) unchanged.

## 2. Proof by a finite determinant

For $0<\eta\le1$ replace $D$ by $D+\eta EE^*$.
Its Pfaffian with charge is $p_{\rm red}\eta^{h_++h_-}$
by the paired positive orientation and normality.
Its inverse minus identity is
$K+(\eta^{-1}-1)EE^*$. Give every selected line the
same scalar strength $u$ in the product
$\prod_i[1+u(\lambda^TCP_i\lambda/2-1)]$.
The square of the fixed-field integral divided by
the squared regularized vacuum is

$$
       \det_{\mathbb C}\left(1+u R^*
                  [K+(\eta^{-1}-1)EE^*]R\right) .
$$

Indeed the line quadratic squares to zero. For
$0\le u<1$ pull out $(1-u)^k$, insert $uRR^*/(1-u)$
in the operator and use the determinant lemma. Continue
the resulting polynomial. For all real $u\ge0$ the
matrix in the determinant is strictly accretive and
paired. The real unsquared polynomial starting at one
therefore stays positive, and its coefficient of degree
$k$ is nonnegative. The coefficient at $u^{2k}$ in
the square is that coefficient squared.

Let $h=h_++h_-$, $A=R^* K R$ and $Z=R^*E$.
For $0<\eta<1$ the Schur complement gives

$$
 \eta^{2h}\det_{\mathbb C}\left(A+(\eta^{-1}-1)ZZ^*\right)
  =(1-\eta)^{2h}
      \det_{\mathbb C}
       \begin{pmatrix} A&Z\\-Z^*&\eta(1-\eta)^{-1}1\end{pmatrix}.
$$

Passing to $\eta=0$ on the right gives
$B(R_+,R_-)^2/p_{\rm red}^2$ since the original integral
is polynomial in the operator entries. Group selected
plus and zero minus together, then selected minus and
zero plus together. In that order the limiting matrix
has zero diagonal blocks and opposite off-diagonal
blocks $T,-T^*$ with $T$ the matrix in (2).
Unequal block sizes force a null vector. So does
$k_+<h_+$ or $k_-<h_-$ by the kernel columns.
Otherwise the complex determinant is
$|\det_{\mathbb C}T|^2$. Nonnegativity proves (1)–(2)
also on accidental kernels, including image rank loss.

## 3. One chirality fixed

Assume (1) throughout this section.
For nonnegative quaternionic Hermitian matrices write
$\det_{\mathbb H}$ for the positive square root of the
complex determinant, continued by zero at singularity.
Fix $R_-$. If $E_-^* R_-$ lacks full row rank all
readings vanish. Otherwise choose a paired isometry
$J$ onto its null space of dimension $m$, and put

$$
             Y_+=(E_+,\ K_{+-}R_-J) .
$$

Completing $J$ to a paired unitary in the minus
coordinates makes $T$ block triangular up to column
order. On the remaining columns the bottom row block
has squared Gram matrix $E_-^* R_-R_-^*E_-$. Therefore

$$
 B(R_+,R_-)=p_{\rm red}
      \det_{\mathbb H}(E_-^*R_-R_-^*E_-)
      \det_{\mathbb H}(Y_+^*R_+R_+^*Y_+) .                           \tag{3}
$$

An identical assertion holds upon exchanging the two
chiralities and using $-K_{+-}^*$.
If $Y_+$ has full column rank, normalize it to
$Y_+(Y_+^*Y_+)^{-1/2}$. Summing (3) over all
$k_+$-element sets of fine plus lines replaces
$R_+R_+^*$ in the determinant by identity by the
[paired position expansion §3](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**.
After division by this positive sum, the conditional
law on plus sets is precisely that of the normalized
frame. If the column rank fails, the sum is zero.
The same expansion for a subset of an orthonormal
basis replaces $R_+R_+^*$ by the projection onto
the span of the available basis lines.

## 4. Expanding transported rows without splitting the poles

Use [the physical averaging convention](separation_moment_physical_source.md)
**a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30**
at width $b=N/32$. Take each selected line to be a
terminal coordinate pulled back by $Q_b^*$. These
are paired orthonormal lines. For an ordered list
$I$ of $k_+$ fine plus lines and $J$ of $k_-$ fine
minus lines let $B(I,J)$ denote (2) on those lines.
Give repeated copies of an identical fine line weight
zero, and keep different lines at the same site.

$$
 \boxed{\displaystyle
 \sqrt{B(R_+,R_-)}
       \le b^{-2k}
         \sum_{I,J\ {\rm ordered\ fine\ lists}}\sqrt{B(I,J)} .}       \tag{4}
$$

To verify (4), for any square quaternionic $T$ the
function $|\det_{\mathbb C}T|^{1/2}$ is subadditive
in one quaternionic row with all others fixed. If the
other rows are dependent it is identically zero.
Otherwise use a right quaternionic unitary to put their
span in all but the last coordinate. Expanding in that
coordinate gives the absolute quaternion norm of the
last entry of the moving row times a fixed factor,
since a single quaternion has complex determinant
equal to its squared norm. This proves subadditivity
and homogeneity in absolute norm. Apply it also to
columns by adjunction.

Each transported plus line enters only one row of $T$,
each minus line only one column. Expand them one by
one in the fine coordinate lines. Each quaternion
coefficient has norm at most $b^{-2}$ by unitary
transport, also across the real spin seam. Terms with
a repeated row or column vanish. Extending the
nonnegative sum to all fine lists proves (4). It holds
also outside (1) with both sides zero.

In particular the right side is taken **after** adding
all positive-mode amplitudes in each fine matrix entry
and taking its minor. This retains cancellations in the
fine minors. The triangle inequality can lose cancellation
between different transported coordinates. No interacting
estimate for the resulting positive sum is asserted.

[Exact checks](check_overlap_centered_minors_dec15.py)
compare Berezin coefficients, the two kernel orientations,
mixed minors, rank losses and transported expansions.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
