# Independent check of signed compensated terminal words

Reviewed [compensated_signed_word_chord.md](compensated_signed_word_chord.md), input blob __48b18daf99a2b90cbbb709d33ccf801ea03538d1__, issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

The physical generating polynomial fixes the sign of the contact in (2). Taking the Schur complement of $c_b C^{-1}$ in the displayed skew matrix gives $CD+(bc_b)^{-1}Q^TCQ=CM$ with $M=D+tQ^*Q$, $t=(bc_b)^{-1}$. The inverse terminal block is
$$
 c_b^{-1} C-\frac{1}{b c_b^2}C Q (CM)^{-1}Q^T C
 =c_b^{-1}C(1-t Q M^{-1}Q^*).
$$
Only the real spin-independent map $Q$ was commuted past $C$. No commutation of $M^{-1}$ with $C$ is needed. The full Pfaffian has the fixed factor $\operatorname{Pf}(c_b C^{-1})$ multiplying $\operatorname{Pf}(CM)$. Its phase relative to the positive top is independent of the gauge field, also across disconnected sectors by the fixed orientation and nonnegative real tilted Pfaffian. Permuting coordinates to apply the complementary principal Pfaffian identity introduces only fixed ordering signs. Thus (3) controls the complex coefficient itself.

With $H=T_b/G_3>0$, positivity of the Hermitian part of $M$ gives $t(M^{-1})^*Q^*Q M^{-1}\le\operatorname{Re}(M^{-1})$ and the analogous bound with $M^{-1}$ and its adjoint interchanged. For $w=M^{-1}Q^*z$, one has $t\|Qw\|^2\le\operatorname{Re}\langle Qw,z\rangle\le\|Qw\|\|z\|$. Thus the full compression multiplied by $t$ has norm at most one, while each one-sided inverse costs at most $C_r/(m\sqrt H)$. The latter uses $t/m$ bounded on both sides and the preceding full-top singular-value estimate. With $s=\min(H,H')>0$, the exact three-term difference in (3) therefore obeys
$$
 s\, t\|QM^{-1}Q^*-Q'M'^{-1}Q'^*\|
 \le C_r\big[\sqrt{s}\,\|Q-Q'\|+\|M-M'\|/m\big]\le C'_rN\delta.
$$
Each finite principal Pfaffian is Lipschitz in the compressed inverse on this bounded matrix ball. Attach the smaller top to that difference and take the difference of tops separately. If one top vanishes, every coordinate insertion there vanishes by the absolute all-word majorization; the other is bounded by $C_r|H-H'|$. This deals also with a missed fine kernel. A vanishing *vacuum* alone does not imply that the top vanishes. For fixed complex test rows, expansion uses the minors of $F$ without conjugation, with Cauchy–Binet applied to $FF^*$ only to bound the absolute coefficient sum.

As an exact matrix check, take three fine and two terminal copies of a two-dimensional spin space, $C_{12}=1$, $C_{21}=-1$. Use $b=9,c_b=4/9,t=1/4$ and
$$
 Q=\begin{pmatrix}3/5&0&4/5\\0&1&0\end{pmatrix}\otimes1_2,\qquad
 F=\begin{pmatrix}1&0&i&0\\0&1&0&2i\end{pmatrix}.
$$
For each real column $v$ below take $D=(1-vv^T/(v^Tv))\otimes1_2$. This is a normal overlap-circle projection with an exact kernel. Direct Pfaffian expansion on the full skew matrix and on the matrix using the two rows $FQ$ gives
$$
 \begin{array}{c|c|c|c}
 v^T&\operatorname{Pf}(CD)&\operatorname{Pf}[(2)]
       &\text{two-row Pfaffian}\\ \hline
 (1,1,0)&0&17/405&41/450-i/10\\
 (1,0,1)&0&49/810&-49/450 .
 \end{array}
$$
For both matrices the terminal inverse block agrees entrywise with (3). All six two-row coordinate Pfaffians agree with the complementary minors times the full Pfaffian and the sign $(-1)^{\text{sum of complementary one-based full indices}}$. The two displayed complex-row results also equal the sum of the six signed readings times the corresponding minors of $F$.

The verified bound holds for fixed rows in a common terminal frame and for conditional means in the three-mass compensated law. Transfer of the unrestricted top integral to original vacuum units remains open.

Signed by OpenAI Codex, independent referee, source review.
