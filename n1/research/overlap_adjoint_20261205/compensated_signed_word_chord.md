# Uniform variation of the signed physical source polynomial

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation on main __83eebcf0__. For the original ordered word $I_k$ on $k$ bounded complex test rows, hold the rows fixed in the same terminal frame at both fields. With the largest fundamental link chord $\delta$, the same-field three-mass density $G_3$ at $m=1/N$, and $b=N/32$,
$$
 \left|\frac{I_k(U)}{G_3(U)}-\frac{I_k(U')}{G_3(U')}\right|
 \le C_{r,k}N\delta .
 \tag{1}
$$
The constant is uniform over unit test rows, the fine cutoff and the terminal grid origin at fixed terminal dimension $r$. This controls the complex value, hence also all coefficients in the same ordered Grassmann polynomial. The [$T_b/G_3$ estimate](compensated_all_word_chord.md) of blob __d5dd7a52888d4e17a8a9887c829dbcfbae715770__ is used below.

### A positive phase reference and the complementary terminal minor

Write $Q=Q_b$, $c_b=(1-b^{-1})/2$, $t=1/(bc_b)$ and $M=D+tQ^*Q$. Put $H=T_b/G_3$. The preceding estimate gives $0\le H\le C_r$, $|H-H'|\le C_r\delta/m$, and $\|M^{-1}\|\le C_r/(mH)$ wherever $H>0$. The [original terminal-field ordering and contacts](axial_block_contacts.md) use the skew matrix on the fine and full external Grassmann variables
$$
 \begin{pmatrix} CD & -b^{-1/2}Q^T\\
                  b^{-1/2}Q & c_b C^{-1} \end{pmatrix}.
 \tag{2}
$$
Here $C$ acts on spin and the real block transport $Q$ commutes with its spin action at each end. Eliminating the invertible external contact block leaves $CM$ on the fine variables. Thus (2) is invertible when $H>0$, and its full Pfaffian is $T_b$ up to a single field-independent phase by [the positive physical orientation](terminal_normalization_equivalence.md).

For an ordered coordinate subset $J$ of even size, its true $I_J$ is the Pfaffian obtained by keeping the entire fine space and only those external indices in (2), up to its fixed ordering sign. The complementary principal Pfaffian identity therefore gives
$$
 I_J/G_3=\zeta_J H\,\operatorname{Pf}\big[L_{J^c,J^c}\big],\qquad
 L=c_b^{-1}C(1-t Q M^{-1}Q^*) ,
 \tag{3}
$$
where $|\zeta_J|=1$ is field independent and $J^c$ consists solely of terminal indices. Indeed $L$ is the lower-right block of the inverse of (2), by block elimination. For the Pfaffian identity, move the retained indices first in a skew matrix and suppose the retained submatrix is invertible. Skew elimination factors its full Pfaffian as the retained Pfaffian times the complementary Schur Pfaffian. The inverse on the complement is the inverse of that Schur matrix, whose Pfaffian equals its reciprocal up to the fixed sign for its size. Continuity inside the full invertible skew matrices removes the retained invertibility assumption.

### Cancellation of both inverse losses

The Hermitian part of $D$ is positive, so $\operatorname{Re}M\ge t Q^*Q$. Congruence first by $M^{-1}$ and then separately by $M^{-*}$ gives
$$
 t\|QM^{-1}\|^2\le\|M^{-1}\|,\qquad
 t\|M^{-1}Q^*\|^2\le\|M^{-1}\|.
$$
Moreover, testing the same accretivity inequality on $w=M^{-1}Q^*z$ gives $t\|Qw\|^2\le\operatorname{Re}\langle Qw,z\rangle$, hence $t\|QM^{-1}Q^*\|\le1$. In particular $\|L\|\le 2/c_b$ independent even of $H$. On this bounded terminal ball each principal Pfaffian in (3) is bounded and Lipschitz in $L$, by the finite pairing expansion.

If $H,H'>0$, write $s=\min(H,H')$. Since $t/m$ is bounded above and below, each of the four one-sided inverse norms for the two endpoints is at most $C_r/(m\sqrt s)$. Subtract the two compressed inverses exactly:
$$
 \begin{aligned}
 QM^{-1}Q^*-Q'M'^{-1}Q'^*
  ={}&(Q-Q')M^{-1}Q^*\\
    &+Q'M'^{-1}(M'-M)M^{-1}Q^*\\
    &+Q'M'^{-1}(Q^*-Q'^*) .
 \end{aligned}
$$
The actual rows obey $\|Q-Q'\|\le C b\delta$, and $\|M'-M\|\le C\delta$ follows from the uniform Wilson contour and $tb\le C$. Multiplying the difference by $t$ as in (3), and then by $s$, costs at most $C_r(\sqrt s\, b\delta+\delta/m)\le C_r'\delta/m$. Subtract (3) at the endpoints with the smaller weight $s$ on the Pfaffian difference. The cost is at most $C_r(|H-H'|+s\|L-L'\|)$, which proves (1) for coordinate words. If either top vanishes, every word vanishes there by [the original all-word bound](terminal_normalization_equivalence.md). The signed change is then bounded by $C_r|H-H'|$.

Odd words vanish. For arbitrary fixed complex rows use their exterior minors in the common coordinate basis to combine the coordinate words. The sum of the absolute coefficient moduli is bounded in terms of $r,k$ and the row norms by Cauchy–Binet and Cauchy–Schwarz. This proves (1) without selecting a field-dependent phase. On every product cube of maximum chord diameter $c/N$, the entire compensated polynomial can consequently be replaced by its own compensated conditional mean with error at most $C_{r,k}c$ for any such word, including at zero massless vacuum density. The unrestricted integral of the top in original vacuum units is still open.

Signed by OpenAI Codex, independent calculation __phase_review__.
