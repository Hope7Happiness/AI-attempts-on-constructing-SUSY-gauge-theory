# The physical top on every measurable shell of a detected quartet

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Input main __711338ace6871c9688902a2d48390da301a02b10__. On the [full gauge-orbit tube](nonabelian_quartet_tube_probability.md) about the [tuned thermal connection](constant_holonomy_quartet_shift.md), the physical top density and vacuum density share the same product of hard singular values. This yields a comparison in the original vacuum units for every measurable subset of a thin quartet shell, with constants independent of the cutoff and the shell radius.

Fix the radius coefficient $\epsilon>0$ small enough for [quartet isolation and detection](smooth_transverse_quartet_transfer.md). On this entire neutral tube of side length $N=32b$, write $D_l,D_h$ for the restrictions of the actual half overlap $D$ to the four-complex-dimensional low singular space and its orthogonal complement. They reduce $D$ by normality. The physical tree coisometry $Q_b$ on the $r=12\cdot32^4$ terminal rows has respective restrictions $Q_l,Q_h$ on these spaces. There are constants $d,g,G>0$ such that, throughout the tube at all sufficiently large $N$,
$$
 Q_l^\dagger Q_l\ge d^2\,1,\qquad
 \|D_h^{-1}\|\le N/g,\qquad \|D_l\|\le G/N .
$$
These follow in raw frames by uniform perturbation of the tuned quartet, and hold on the full orbit by gauge covariance. The hard inverse here acts only on the complement; the low quartet may be exactly zero. Let $p_h$ be the product of the square roots of the hard singular values and put $z=2N\sigma_{\min}(D)$. Since the low singular values are all equal, the full oriented single-Majorana vacuum density is exactly
$$
 p_0=p_h\,\frac{z^2}{4N^2}.                                         \tag{1}
$$

**Hard elimination.** The original physical top is $T_b=c_b^{r/2}|\det(D+t_b Q_b^\dagger Q_b)|^{1/2}$ with $c_b=(1-b^{-1})/2$ and $t_b=1/(bc_b)$. Thus $1/3\le c_b\le1/2$ and $64\le Nt_b\le96$ for $b\ge3$. Introduce the terminal matrix
$$
 M=1+t_b Q_hD_h^{-1}Q_h^\dagger,\qquad H=1+96/g .
$$
The overlap circle gives $\operatorname{Re}D_h^{-1}=1$, where $\operatorname{Re}A=(A+A^\dagger)/2$. Then
$$
 \operatorname{Re}M=1+t_b Q_h Q_h^\dagger\ge1,\quad
 \|M\|\le H,\quad \|M^{-1}\|\le1,\quad
 \operatorname{Re}M^{-1}=M^{-*}(\operatorname{Re}M)M^{-1}\ge H^{-2}\,1 .
$$
Eliminating the hard block in the shifted fine determinant yields
$$
 \begin{aligned}
 \det(D+t_b Q_b^\dagger Q_b)
 &=\det D_h\;\det M\;\det\!\left(D_l+t_b Q_l^\dagger M^{-1}Q_l\right).
 \end{aligned}                                                       \tag{2}
$$
Indeed the hard determinant update is $\det D_h\det M$ by the rectangular determinant identity. In the low Schur complement the factor acting between the physical rows is $1-t_b Q_h(D_h+t_b Q_h^\dagger Q_h)^{-1}Q_h^\dagger=M^{-1}$, by multiplying by $M$. No inverse of $D_l$ occurs.

All singular values of $M$ belong to $[1,H]$. The low Schur complement has Hermitian part at least $t_b d^2 H^{-2}$, because $\operatorname{Re}D_l\ge0$. Its norm is at most $(G+96)/N$. Taking the square root of the absolute determinants, with exactly four low complex coordinates in (2), therefore gives at every field in the tube
$$
 L\,N^{-2}p_h\ \le\ T_b\ \le\ U\,N^{-2}p_h,\qquad
 L=3^{-r/2}(64d^2/H^2)^2,\qquad
 U=H^{r/2}(G+96)^2 .                                                \tag{3}
$$
In particular at $z=0$ the original vacuum vanishes while the original top is bounded below by the positive undivided quantity $L N^{-2}p_h$. The constants refer to this fixed terminal resolution, fixed tuned family and fixed tube coefficient.

**Every measurable shell subset.** Let $E$ be any measurable subset of the tube on which $s/2\le z\le s$ with $s>0$. Let $d\mu_\beta$ be the original unrestricted Haar and plaquette measure and $Z_0=\int p_0\,d\mu_\beta$ its massless vacuum partition. By (1)–(3),
$$
 \frac{4L}{s^2}\frac{\int_E p_0\,d\mu_\beta}{Z_0}
 \ \le\ \frac{\int_E T_b\,d\mu_\beta}{Z_0}
 \ \le\ \frac{16U}{s^2}\frac{\int_E p_0\,d\mu_\beta}{Z_0}.          \tag{4}
$$
This includes zero-measure subsets without taking ratios. Each indicator may be multiplied by any common nonnegative measurable weight by the same pointwise comparison. On the punctured tube the stronger pointwise interval is $4L\le z^2 T_b/p_0\le4U$. The top in (4) is in original vacuum units. To express it as a separately normalized top probability one multiplies by $Z_0/Z_T$, where $Z_T=\int T_b\,d\mu_\beta$. The inequality determines the enhancement on each shell of this detected neutral quartet. Other gauge fields are needed for a cutoff-uniform upper bound on $Z_T/Z_0$.

For an independent algebra check, I used two paired real circle blocks with singular parameters $2x/(1+x^2)$, with $x=7/N$ in the hard pair and $x=0,1/(5N),2/(5N)$ in the low pair. Taking $Q_l=\operatorname{diag}(3/5,4/5)$, $Q_h=\operatorname{diag}(4/5,-3/5)$ on the corresponding quaternionic line coordinates makes the two physical rows orthonormal. At $N=96,288,864$ exact rational arithmetic verifies (2), the hard accretivity identity and strict positivity of the full top in all nine cases, including each of the three vacuum-null cases.

Signed by OpenAI Codex, investigator __phase_review__.
