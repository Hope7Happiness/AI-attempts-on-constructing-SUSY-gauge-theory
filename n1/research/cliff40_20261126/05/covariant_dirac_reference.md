# Covariant interacting Dirac reference and irrelevant bilinear contraction on curved histories

Task `cliff40-05`, [Issue #139](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/139), parent [#118](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/118), umbrella [#134](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/134). Route: `wilson_majorana`, frozen gate `C16` (feeding `C15` via `cliff40-03`).
Human operator: Li Botao (`lbotao399-stack`). Authoring AI system: Google Antigravity (`Gemini`, main research agent). Separate mathematical and scope review: distinct internal AI review subagent (`independent_review.md`), not external human refereeing or formal Lean verification.
Branch base on `main`: `1393f147044ca7e3357b55e805cbdd4beca172c6` (incorporating declared baseline `8a3955f7e378c1e7779e4e9123f4a83a8ce63e84`).

## 1. Conventions, pinned inputs, and summary of proved statements

All spinor, color, block-averaging, seam, and Gaussian-rescaling conventions match [N15], [W4], [Bridge], [W2], and [C03] verbatim:

- Lattice spacing and precision: fine torus \(\Lambda_N = \prod_{\nu=0}^3 \mathbb{Z}/N_\nu\mathbb{Z}\), coarse torus \(\Lambda_n = \prod_{\nu=0}^3 \mathbb{Z}/n_\nu\mathbb{Z}\) with \(N_\nu = L n_\nu\) for odd block ratio \(L \ge 3\) (specifically \(L = 3^j\), \(j \ge 1\)), and Majorana kernel precision \(a = 1\).
- Euclidean Clifford and charge matrices on \(\mathbb{C}^4_{\mathrm{spin}}\) ([N15], Section 1.3):
  \[
  \gamma_0 = \sigma_3 \otimes \mathbf{1}_2,\qquad
  \gamma_i = -\sigma_2 \otimes \sigma_i\ (i=1,2,3),\qquad
  C = \sigma_1 \otimes (\mathrm{i}\sigma_2),\qquad
  \gamma_5 = \gamma_0\gamma_1\gamma_2\gamma_3 = -\sigma_1\otimes\mathbf{1}_2,
  \]
  satisfying \(\gamma_\nu^\dagger = \gamma_\nu\), \(\{\gamma_\nu,\gamma_\rho\} = 2\delta_{\nu\rho}\mathbf{1}_4\), \(C^{\mathsf T} = -C\), \(C^2 = -\mathbf{1}_4\), \(C\gamma_\nu C^{-1} = -\gamma_\nu^{\mathsf T}\), and quaternionic reality \(B := C\gamma_5 = -\mathbf{1}_2\otimes(\mathrm{i}\sigma_2)\) with \(B\gamma_\nu B^{-1} = \gamma_\nu^{\mathsf T} = \overline{\gamma_\nu}\), \(B^{\mathsf T} C B = C\), \(\det B = 1\).
- Adjoint color and antiperiodic temporal seam ([N15], Section 1.2): for compact link field \(V : \Lambda_n \times \{0,1,2,3\} \to \mathrm{SU}(2)\), \(\operatorname{Ad}(V_{X,\nu})_{ab} = \frac{1}{2}\operatorname{tr}(\sigma_a V_{X,\nu}\sigma_b V_{X,\nu}^\dagger) \in \mathrm{SO}(3)\), seam factor \(s_\nu(X) = -1\) if \(\nu = 0\) and \(X_0 = \tau_c\) (and \(+1\) otherwise), and signed orthogonal link \(\widetilde{V}_{X\to X+e_\nu} := s_\nu(X)\operatorname{Ad}(V_{X,\nu}) \in \mathrm{O}(3)\), \(\widetilde{V}_{X+e_\nu\to X} := \widetilde{V}_{X\to X+e_\nu}^{\mathsf T}\).
- Physical Schur step with retained Grassmann rescaling \(\chi = \sqrt{L}\,\chi'\) ([W4] Section 1, [C03] Eq. (1)):
  \[
  \mathcal{S}_L(D; U) := L\Bigl[\mathbf{1} - Q_L(U)\bigl(D + Q_L(U)^{\mathsf T} Q_L(U)\bigr)^{-1} Q_L(U)^{\mathsf T}\Bigr],
  \tag{1}
  \]
  where \(Q_L(U) : \mathcal{H}_N \to \mathcal{H}_n\) is the literal centered shortest-path block map of [N15]. All scalar/Pfaffian normalizers and Berezin Jacobians of the conditional measure remain untouched in the body factor; Eq. (1) transforms the quadratic kernel without dividing out any partition scalar.
- Exponential spatial operator and Grassmann norms ([Bridge] Section 6, [W1] Definition N): for an operator \(A\) on \(\mathcal{H}_n = \mathbb{C}^{\Lambda_n}\otimes\mathbb{C}^3\otimes\mathbb{C}^4\) with matrix blocks \(A(X,Y) \in \operatorname{End}(\mathbb{C}^3\otimes\mathbb{C}^4)\) and torus \(\ell^1\)-distance \(\operatorname{dist}_1(X,Y) = \min_{\ell\in\mathbb{Z}^4} |X - Y + n\ell|_1\), define for \(\alpha \ge 0\):
  \[
  \|A\|_{\mathrm{op},\alpha} := \max\!\left\{
  \sup_{X\in\Lambda_n}\sum_{Y\in\Lambda_n}\mathrm{e}^{\alpha\operatorname{dist}_1(X,Y)}\|A(X,Y)\|,\;
  \sup_{Y\in\Lambda_n}\sum_{X\in\Lambda_n}\mathrm{e}^{\alpha\operatorname{dist}_1(X,Y)}\|A(X,Y)\|
  \right\}.
  \tag{2}
  \]
  By Schur's test and triangle inequality for \(\operatorname{dist}_1\), \(\|A\| \le \|A\|_{\mathrm{op},0} \le \|A\|_{\mathrm{op},\alpha}\) and \(\|AB\|_{\mathrm{op},\alpha} \le \|A\|_{\mathrm{op},\alpha}\|B\|_{\mathrm{op},\alpha}\). When \(C_c A\) is skew-symmetric, the complete Majorana bilinear \(\mathcal{B}_A(\psi) := \frac{1}{2}\psi^{\mathsf T} C_c A \psi\) obeys ([Bridge] Eq. (24))
  \[
  \|\mathcal{B}_A\|_{h,\alpha} \le 48 h^2 \|A\|_{\mathrm{op},\alpha}.
  \tag{3}
  \]

This packet proves four bounded theorems inside `n1/research/cliff40_20261126/05/`:

1. **Joint strip holomorphy and signed-mass exponential kernel bounds (Theorem 2.1):** Across the complex mass disk \(|\mu| \le 2^{-16}\), the entire kinetic interval \(1/2 \le z \le 2\), and the complex momentum strip \(\max_\nu |\operatorname{Im} p_\nu| \le 2^{-24}\), the free reference symbol \(D_{\mu,z}(p)\) is jointly holomorphic in \((\mu, p)\), satisfies the exact kinetic resolvent identity \(D_{\mu,z}(p) = z D_{\mu,1}(p)[\mathbf{1}_4 + \frac{z-1}{2} D_{\mu,1}(p)]^{-1}\), and obeys \(\|D_{\mu,z}(p)\| \le 3\). Its \(\mathbb{Z}^4\) Fourier kernel \(K_{\mu,z}(r)\) satisfies \(\|K_{\mu,z}(r)\| \le 3\mathrm{e}^{-2^{-24}|r|_1}\) and \(\|\partial_\mu K_{\mu,z}(r)\| \le 3\cdot 2^{17}\mathrm{e}^{-2^{-24}|r|_1}\) on \(|\mu| \le 2^{-17}\).
2. **Gauge-covariant reference \(D_{\mu,z}(V)\) on curved thermal histories (Theorem 3.1):** Lifting \(K_{\mu,z}(r)\) via symmetric averages \(W_V(X;r)\) over all shortest lattice paths \(\mathcal{P}(r)\) with the literal thermal seam produces a local, gauge-covariant operator \(D_{\mu,z}(V)\) on every compact link field \(V\) that restricts at \(V = 1\) (and on flat holonomies) to the complete invariant family, satisfies exact Majorana skew-symmetry \((C_c D_{\mu,z}(V))^{\mathsf T} = -C_c D_{\mu,z}(V)\) and quaternionic reality \((I\otimes B)D_{\mu,z}(V)(I\otimes B)^{-1} = \overline{D_{\mu,z}(V)}\), preserves the 96-element thermal hypercubic group, and has explicit compatible-frame Lipschitz and gauge-invariant plaquette-spread bounds.
3. **Exact mass/kinetic coordinate bijection and weighted spatial contraction of the complete irrelevant bilinear (Theorem 4.1):** Matching \(D_k^{\mathrm{in}}(1;0) = m_{\mathrm{lat}}\mathbf{1}\) and \(\partial_{p_\nu} D_k^{\mathrm{in}}(1;0) = z_{\mathrm{lat}}\mathrm{i}\gamma_\nu\) via the exact bijection \(z = z_{\mathrm{lat}}(1 - m_{\mathrm{lat}}/2)^{-2}\), \(\mu = m_{\mathrm{lat}}(1 - m_{\mathrm{lat}}/2)/z_{\mathrm{lat}}\) isolates the complete second-order-vanishing remainder \(R^{\mathrm{flat}}(p) = D_k^{\mathrm{in}}(1;p) - D_{\mu,z}(p)\) without discarding any higher-derivative or Wilson axial-defect channel. Under ratio \(L = 3^j\) blocking, the complete remainder contracts by \(O(3^{-j})\) on the real torus and by \(O(3^{-j/2})\) in \(\|\cdot\|_{\mathrm{op},\alpha_{\mathrm{out}}}\), uniformly across both signs of real \(\mu\).
4. **Curved Combes–Thomas Schur forcing and quantitative next-step admission into Task 03 (Theorem 5.1):** On any curved fine/coarse pair \((U,V)\) satisfying the fluctuation gap and link-error hypotheses, Combes–Thomas exponential conjugation yields a volume-independent weighted bound on \(\|D_{k-j}^{\mathrm{out}}(U,V) - D_{3^j\mu,z}(V)\|_{\mathrm{op},\alpha_{\mathrm{out}}}\) with explicit fine-link (\(\epsilon_U\)), coarse-link (\(\epsilon_V\)), and interaction-quadratic (\(\|\Delta^{\mathrm{int}}\|_{\mathrm{op},\alpha}\)) forcing, directly supplying a checkable sufficient condition in the actual norm for [C03] Eq. (19) and Eq. (24) at the next scale.

---

## 2. Joint strip holomorphy and signed-mass spatial bounds for \(D_{\mu,z}\)

Recall [W4] Eq. (4) at \(a = 1\): for \(z \in [1/2, 2]\), \(\mu \in \mathbb{C}\), and \(p \in \mathbb{C}^4\) away from singularities,
\[
D_{\mu,z}(p)^{-1} = \frac{1}{2}\mathbf{1}_4 + \frac{1}{z}\sum_{n\in\mathbb{Z}^4} w_n(p)\,\bigl[\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot(p + 2\pi n)\bigr]^{-1},
\qquad
w_n(p) := \prod_{\nu=0}^3 \left[\frac{2\sin(p_\nu/2)}{p_\nu + 2\pi n_\nu}\right]^2,
\tag{4}
\]
with removable quotients given by their entire values. Notice immediately from (4) that \(D_{\mu,z}(p)^{-1} - \frac{1}{2}\mathbf{1}_4 = \frac{1}{z}\bigl(D_{\mu,1}(p)^{-1} - \frac{1}{2}\mathbf{1}_4\bigr)\), which rearranges wherever invertible to the exact kinetic resolvent identity
\[
\boxed{
D_{\mu,z}(p) = z\,D_{\mu,1}(p)\!\left[\mathbf{1}_4 + \frac{z-1}{2}\,D_{\mu,1}(p)\right]^{-1}.
}
\tag{5}
\]

**Lemma 2.1 (Exact Parseval filter identities on the complex strip).** Let \(p = k + \mathrm{i}\eta\) with \(k \in [-\pi,\pi]^4\) and \(\eta \in \mathbb{R}^4\). Then:
\[
\sum_{n\in\mathbb{Z}^4} w_n(p) = 1,
\qquad
\sum_{n\in\mathbb{Z}^4} |w_n(k+\mathrm{i}\eta)| = \prod_{\nu=0}^3 \frac{\sinh\eta_\nu}{\eta_\nu} \le \mathrm{e}^{4\|\eta\|_\infty},
\qquad
\sum_{n\in\mathbb{Z}^4} |w_n(k+\mathrm{i}\eta) - w_n(k)| \le \mathrm{e}^{4\|\eta\|_\infty} - 1,
\tag{6}
\]
where \(\sinh(0)/0 := 1\).

*Proof.* Define \(G_{k,\eta}(s) := \exp\bigl(-(\mathrm{i}k - \eta)\cdot s\bigr)\) for \(s \in [-1/2, 1/2]^4\). Its Fourier coefficient at \(n \in \mathbb{Z}^4\) relative to the orthonormal basis \(\{\mathrm{e}^{\mathrm{i}2\pi n\cdot s}\}_{n\in\mathbb{Z}^4}\) of \(L^2([-1/2,1/2]^4)\) is
\[
\widehat{G_{k,\eta}}(n) = \int_{[-1/2,1/2]^4} \mathrm{e}^{-\mathrm{i}(k + \mathrm{i}\eta + 2\pi n)\cdot s}\,\mathrm{d}^4 s
= (-1)^{n_0+n_1+n_2+n_3} \prod_{\nu=0}^3 \frac{2\sin\bigl((k_\nu+\mathrm{i}\eta_\nu)/2\bigr)}{k_\nu + 2\pi n_\nu + \mathrm{i}\eta_\nu},
\]
so \(w_n(k+\mathrm{i}\eta) = \bigl(\widehat{G_{k,\eta}}(n)\bigr)^2\). Evaluating the fourfold tent convolution \((G_{k,\eta} * G_{k,\eta})(0) = \int_{[-1/2,1/2]^4} G_{k,\eta}(s)G_{k,\eta}(-s)\,\mathrm{d}^4 s = 1\) by Poisson/Fourier inversion gives \(\sum_{n\in\mathbb{Z}^4} w_n(p) = 1\) for all \(p \in \mathbb{C}^4\). Parseval's identity on \(L^2([-1/2,1/2]^4)\) gives
\[
\sum_{n\in\mathbb{Z}^4} |w_n(k+\mathrm{i}\eta)| = \|G_{k,\eta}\|_{L^2}^2 = \prod_{\nu=0}^3 \int_{-1/2}^{1/2} \mathrm{e}^{2\eta_\nu s}\,\mathrm{d}s = \prod_{\nu=0}^3 \frac{\sinh\eta_\nu}{\eta_\nu} \le \mathrm{e}^{\|\eta\|_1} \le \mathrm{e}^{4\|\eta\|_\infty}.
\]
Finally, Cauchy–Schwarz gives \(\sum_n |w_n(k+\mathrm{i}\eta) - w_n(k)| \le \|G_{k,\eta} - G_{k,0}\|_{L^2}\bigl(\|G_{k,\eta}\|_{L^2} + \|G_{k,0}\|_{L^2}\bigr)\). For \(s \in [-1/2,1/2]^4\), \(|\eta\cdot s| \le 2\|\eta\|_\infty\), hence \(|\mathrm{e}^{\eta\cdot s} - 1| \le \mathrm{e}^{2\|\eta\|_\infty} - 1\) and \(\|G_{k,\eta}\|_{L^2} \le \mathrm{e}^{2\|\eta\|_\infty}\), yielding \((\mathrm{e}^{2\|\eta\|_\infty}-1)(\mathrm{e}^{2\|\eta\|_\infty}+1) = \mathrm{e}^{4\|\eta\|_\infty} - 1\). \(\square\)

**Theorem 2.1 (Joint strip holomorphy and signed-mass kernel decay).** For every \(z \in [1/2, 2]\), every \(\mu \in \mathbb{C}\) with \(|\mu| \le 2^{-16}\), and every \(p \in \mathbb{C}^4\) in the strip \(\mathcal{T}_{2^{-24}} := \{p \in \mathbb{C}^4 : \max_\nu |\operatorname{Im} p_\nu| \le 2^{-24}\}\), \(D_{\mu,z}(p)\) extends to a \(2\pi\mathbb{Z}^4\)-periodic mapping jointly holomorphic in \((\mu, p^\circ)\) with
\[
\boxed{
\|D_{\mu,z}(p)\| \le 3 \qquad \bigl(|\mu| \le 2^{-16},\; \tfrac{1}{2} \le z \le 2,\; \max_\nu |\operatorname{Im} p_\nu| \le 2^{-24}\bigr).
}
\tag{7}
\]
Consequently, its \(\mathbb{Z}^4\) Fourier coefficients \(K_{\mu,z}(r) := (2\pi)^{-4}\int_{[-\pi,\pi]^4} \mathrm{e}^{\mathrm{i}p\cdot r} D_{\mu,z}(p)\,\mathrm{d}^4 p\) satisfy
\[
\|K_{\mu,z}(r)\| \le 3\,\mathrm{e}^{-2^{-24}|r|_1} \quad (|\mu| \le 2^{-16}),
\qquad
\|\partial_\mu K_{\mu,z}(r)\| \le 3\cdot 2^{17}\,\mathrm{e}^{-2^{-24}|r|_1} \quad (|\mu| \le 2^{-17}).
\tag{8}
\]

*Proof.* For any \(\mu \in \mathbb{C}\) and \(q = u + \mathrm{i}\eta \in \mathbb{C}^4\) (\(u,\eta \in \mathbb{R}^4\)), the Euclidean Clifford relation gives \((\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot q)(\mu\mathbf{1}_4 - \mathrm{i}\gamma\cdot q) = (\mu^2 + \sum_{\nu=0}^3 q_\nu^2)\mathbf{1}_4\). Whenever \(|u|_2^2 > |\mu|^2 + |\eta|_2^2\), \(\operatorname{Re}(\mu^2 + \sum_\nu q_\nu^2) \ge |u|_2^2 - |\mu|^2 - |\eta|_2^2 > 0\), so
\[
\left\|\bigl[\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot(u+\mathrm{i}\eta)\bigr]^{-1}\right\|
\le \frac{|\mu| + |u|_2 + |\eta|_2}{|u|_2^2 - |\mu|^2 - |\eta|_2^2}.
\tag{9}
\]
We split \(\operatorname{Re} p = k \in [-\pi,\pi]^4\) into two overlapping regions:

*Region A (principal polydisc \(|p_\nu| \le 1/32\) for all \(\nu\), \(|\mu| \le 2^{-16}\)).* Here \(|k_\nu| \le 1/32\) and \(|\eta_\nu| \le 1/32\), so \(|k|_2 \le 1/16\), \(|\eta|_2 \le 1/16\), and \(\mathrm{e}^{4\|\eta\|_\infty} \le \mathrm{e}^{1/8} \le (1 - 1/8)^{-1} = 8/7\). For every \(n \in \mathbb{Z}^4 \setminus \{0\}\), \(u = k + 2\pi n\) has \(|u|_2 \ge 2\pi - 1/32 > 6\), so (9) gives \(\|[\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot(p+2\pi n)]^{-1}\| < 1/5\), making the \(n \ne 0\) sum in (4) jointly holomorphic on \(|p_\nu| \le 1/32\), \(|\mu| \le 2^{-16}\). Moreover \(w_0(p) = \prod_{\nu=0}^3 \bigl(\int_{-1/2}^{1/2} \mathrm{e}^{\mathrm{i}p_\nu s}\,\mathrm{d}s\bigr)^2\) satisfies \(|w_0(p) - 1| \le \mathrm{e}^{4\cdot(1/32)} - 1 \le 1/7\), hence \(|w_0(p)| \ge 6/7\) and \(\sum_{n\ne 0} |w_n(p)| = \sum_n |w_n(p)| - |w_0(p)| \le 8/7 - 6/7 = 2/7\). Left-multiplying (4) by \(z(\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot p)\) cancels the principal complex Dirac cone \(\mu^2 + \sum_\nu p_\nu^2 = 0\) identically and yields
\[
D_{\mu,z}(p) = \left[
w_0(p)\mathbf{1}_4 + (\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot p)\left\{
\frac{z}{2}\mathbf{1}_4 + \sum_{n\ne 0} w_n(p)\,\bigl[\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot(p+2\pi n)\bigr]^{-1}
\right\}
\right]^{-1} z(\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot p).
\tag{10}
\]
Since \(\|\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot p\| \le 2^{-16} + 1/16 + 1/16 = 8193/65536\) and the curly-brace factor has norm at most \(1 + (2/7)(1/5) = 37/35\) for \(z \le 2\), the square-bracket matrix differs from \(\mathbf{1}_4\) by at most \(1/7 + (8193/65536)(37/35) = 630821/2293760 < 1/3\). Thus (10) is jointly holomorphic on Region A with \(\|D_{\mu,z}(p)\| \le \frac{3}{2}\cdot 2\cdot\frac{8193}{65536} = \frac{24579}{65536} < 1\).

*Region B (\(\|k\|_\infty \ge 1/64\), \(\|\eta\|_\infty \le 2^{-24}\), \(|\mu| \le 2^{-16}\)).* Every image \(u = k + 2\pi n\) (\(n\in\mathbb{Z}^4\)) satisfies \(|u|_2 \ge \|k\|_\infty \ge 1/64\), while \(|\eta|_2 \le 2^{-23}\). By (9), \(\|[\mu\mathbf{1}_4 + \mathrm{i}\gamma\cdot(u+\mathrm{i}\eta)]^{-1}\| \le \frac{16}{15|u|_2} \le \frac{1024}{15}\). Comparing \(D_{\mu,z}(k+\mathrm{i}\eta)^{-1}\) with \(D_{0,z}(k)^{-1}\) via Lemma 2.1 and \(1/z \le 2\) gives
\[
\begin{aligned}
\left\|D_{\mu,z}(k+\mathrm{i}\eta)^{-1} - D_{0,z}(k)^{-1}\right\|
&\le 2(\mathrm{e}^{4\cdot 2^{-24}} - 1)\frac{1024}{15}
+ 2\sup_{|u|_2 \ge 1/64} \frac{16}{15|u|_2}\bigl(|\mu| + |\eta|_2\bigr)\frac{1}{|u|_2} \\
&\le \frac{2048}{15}\frac{4\cdot 2^{-24}}{1 - 4\cdot 2^{-24}}
+ \frac{32\cdot 64^2}{15}(2^{-16} + 2^{-23})
= \frac{541196159}{4026530880} < \frac{1}{6}.
\end{aligned}
\tag{11}
\]
At real momentum \(k \ne 0\) and \(\mu = 0\), the image sum in (4) is anti-Hermitian, so \(\operatorname{Re} D_{0,z}(k)^{-1} = \frac{1}{2}\mathbf{1}_4\) and \(\|D_{0,z}(k)\| \le 2\). Perturbation by (11) proves invertibility and \(\|D_{\mu,z}(k+\mathrm{i}\eta)\| \le 2/(1 - 2/6) = 3\) across Region B. If \(\|k\|_\infty < 1/64\) and \(\|\eta\|_\infty \le 2^{-24}\), then \(|p_\nu| \le 1/64 + 2^{-24} < 1/32\), so Region A applies and agrees with Region B on their overlap. Shifting the Fourier integration contour to \(\operatorname{Im} p_\nu = \pm 2^{-24}\operatorname{sgn}(r_\nu)\) yields the first inequality in (8), and Cauchy's integral formula on the disk \(\{|\zeta - \mu| = 2^{-17}\} \subset \{|\zeta| \le 2^{-16}\}\) yields the second. \(\square\)

---

## 3. Gauge-covariant lift \(D_{\mu,z}(V)\), Majorana reality, and curvature bounds

For each lattice displacement \(r \in \mathbb{Z}^4\), let \(\mathcal{P}(r)\) denote the set of all \(M(r) := \frac{|r|_1!}{|r_0|!\,|r_1|!\,|r_2|!\,|r_3|!}\) shortest nearest-neighbor paths on \(\mathbb{Z}^4\) from \(0\) to \(r\) (monotone in each coordinate). Given a compact link field \(V\) on \(\Lambda_n\) with signed orthogonal links \(\widetilde{V}_{X\to X\pm e_\nu} \in \mathrm{O}(3)\) incorporating the antiperiodic seam \(s_\nu(X)\), define the symmetric shortest-path parallel transport from \(X \in \Lambda_n\) along \(r \in \mathbb{Z}^4\) by
\[
W_V(X; r) := \frac{1}{M(r)} \sum_{\wp \in \mathcal{P}(r)} \widetilde{V}(X; \wp) \in \operatorname{End}(\mathbb{R}^3_{\mathrm{color}}),
\qquad
W_V(X; 0) = \mathbf{1}_3,
\tag{12}
\]
where \(\widetilde{V}(X;\wp)\) multiplies the \(|r|_1\) signed link matrices along the projection of \(X + \wp\) onto \(\Lambda_n\). Define the curved reference operator \(D_{\mu,z}(V)\) on \(\mathcal{H}_n = \mathbb{C}^{\Lambda_n}\otimes\mathbb{C}^3\otimes\mathbb{C}^4\) by
\[
\boxed{
\bigl(D_{\mu,z}(V)\psi\bigr)(X)
:= \sum_{r\in\mathbb{Z}^4} \bigl(W_V(X; r) \otimes K_{\mu,z}(r)\bigr)\,\psi(X + r \bmod n),
}
\tag{13}
\]
so its torus matrix blocks are
\[
D_{\mu,z}(V)(X, Y) = \sum_{\ell\in\mathbb{Z}^4} W_V(X; Y - X + n\ell) \otimes K_{\mu,z}(Y - X + n\ell).
\tag{14}
\]
For any translation-invariant \(\mathbb{Z}^4\) kernel \(K(r)\) with \(\sum_r |K(r)| < \infty\) (such as the free Wilson step kernels \(K_{k-j}(r)\)), write \(\mathcal{L}_V(K)\) for the same lift (13). At \(|r|_1 \le 1\), \(M(r) = 1\), so \(\mathcal{L}_V(K_{D_W(m)}) = D_W(m; V)\) is literally the original curved Wilson–Majorana operator.

**Theorem 3.1 (Structural, reality, and curvature properties of \(D_{\mu,z}(V)\)).** Fix \(z \in [1/2, 2]\) and \(|\mu| \le 2^{-16}\). For every compact \(\mathrm{SU}(2)\) link configuration \(V\) on \(\Lambda_n\) and every thermal seam slice \(\tau_c\):

1. *Free and flat-holonomy inclusion:* At \(V = \mathbf{1}\), \(W_{\mathbf{1}}(X; Y - X + n\ell) = (-1)^{\ell_0}\mathbf{1}_3\) (selecting seam \(\tau_c = n_0 - 1\) with \(0 \le X_0, Y_0 \le n_0 - 1\)), so \(D_{\mu,z}(\mathbf{1}) = D_{\mu,z}^{(n)}\) is identically the thermal-periodized invariant family of [W4] and [Bridge] Eq. (22). On any flat periodic \(\mathrm{SU}(2)\) connection \(V_{\mathrm{flat}}\), simultaneous diagonalization of commuting cycle holonomies identifies \(D_{\mu,z}(V_{\mathrm{flat}})\) with the holonomy-shifted free family.
2. *Exact \(\mathrm{SU}(2)\) gauge covariance and thermal hypercubic covariance:* For every gauge transformation \(g : \Lambda_n \to \mathrm{SU}(2)\) (\(V_{X,\nu}^g = g_X V_{X,\nu} g_{X+e_\nu}^{-1}\)),
   \[
   D_{\mu,z}(V^g) = \operatorname{Ad}(g)\,D_{\mu,z}(V)\,\operatorname{Ad}(g)^{-1},
   \tag{15}
   \]
   and changing the seam slice \(\tau_c\) conjugates \(D_{\mu,z}(V)\) by the corresponding \(\mathbb{Z}_2\) slab gauge sign. Moreover, \(D_{\mu,z}(V)\) is equivariant under the full 96-element spatial-cubic plus time-reversal spinor/coordinate group.
3. *Exact Majorana skew-symmetry and quaternionic reality:* On every curved link configuration \(V\),
   \[
   \bigl(C_c D_{\mu,z}(V)\bigr)^{\mathsf T} = -C_c D_{\mu,z}(V),
   \]
   and for real \(\mu \in [-2^{-16}, 2^{-16}]\),
   \[
   (\mathbf{1}_{\Lambda_n}\otimes\mathbf{1}_3\otimes B)\,D_{\mu,z}(V)\,(\mathbf{1}_{\Lambda_n}\otimes\mathbf{1}_3\otimes B)^{-1} = \overline{D_{\mu,z}(V)}.
   \tag{16}
   \]
4. *All-compact exponential locality, compatible-frame Lipschitz bound, and gauge-invariant path spread:* Since \(\|W_V(X;r)\| \le 1\) for all compact \(V\), for every \(0 \le \alpha < 2^{-24}\),
   \[
   \|D_{\mu,z}(V)\|_{\mathrm{op},\alpha} \le 3\,S(2^{-24} - \alpha),
   \qquad
   S(\beta) := \sum_{r\in\mathbb{Z}^4}\mathrm{e}^{-\beta|r|_1} = \left(\frac{1 + \mathrm{e}^{-\beta}}{1 - \mathrm{e}^{-\beta}}\right)^4.
   \tag{17}
   \]
   If each oriented adjoint link satisfies \(\|\widetilde{V}_e - \widetilde{V}_{\mathrm{flat},e}\| \le \epsilon_V\) in a common gauge frame, then for every \(0 \le \alpha < 2^{-24}\),
   \[
   \|D_{\mu,z}(V) - D_{\mu,z}(V_{\mathrm{flat}})\|_{\mathrm{op},\alpha}
   \le 3\,M_1(2^{-24} - \alpha)\,\epsilon_V,
   \qquad
   M_1(\beta) := \sum_{r\in\mathbb{Z}^4}|r|_1\mathrm{e}^{-\beta|r|_1}
   = \frac{8\mathrm{e}^{-\beta}(1+\mathrm{e}^{-\beta})^3}{(1-\mathrm{e}^{-\beta})^5}.
   \tag{18}
   \]
   Furthermore, on any curved field \(V\) with elementary plaquette chord \(\delta_{\mathrm{plaq}}(V) := \max_\square \|\operatorname{Ad}(V_\square) - \mathbf{1}_3\|\), any two shortest paths \(\wp, \wp' \in \mathcal{P}(r)\) satisfy the frame-free bound
   \[
   \|\widetilde{V}(X;\wp) - \widetilde{V}(X;\wp')\| \le \sum_{0\le\mu<\nu\le 3}|r_\mu|\,|r_\nu|\,\delta_{\mathrm{plaq}}(V) \le \frac{3}{8}|r|_1^2\,\delta_{\mathrm{plaq}}(V).
   \tag{19}
   \]

*Proof.* Items (1) and (2) follow because every shortest path \(\wp \in \mathcal{P}(r)\) transforms homogeneously as \(\widetilde{V}^g(X;\wp) = \operatorname{Ad}(g_X)\widetilde{V}(X;\wp)\operatorname{Ad}(g_{X+r})^{-1}\), while signed permutations of spatial axes and time reversal permute \(\mathcal{P}(r)\) bijectively.

For Item (3), decompose \(D_{\mu,z}(p) = S_{\mu,z}(p)\mathbf{1}_4 + \mathrm{i}\sum_{\nu=0}^3 V_{\mu,z;\nu}(p)\gamma_\nu\). From (4), \(S_{\mu,z}(-p) = S_{\mu,z}(p)\) and \(V_{\mu,z;\nu}(-p) = -V_{\mu,z;\nu}(p)\), so Fourier inversion \(\mathrm{e}^{\mathrm{i}p\cdot r} = \cos(p\cdot r) + \mathrm{i}\sin(p\cdot r)\) gives \(K_{\mu,z}(r) = S_{\mu,z;r}\mathbf{1}_4 + \sum_{\nu=0}^3 A_{\mu,z;\nu;r}\gamma_\nu\) with \(S_{\mu,z;-r} = S_{\mu,z;r}\) and \(A_{\mu,z;\nu;-r} = -A_{\mu,z;\nu;r} = -(2\pi)^{-4}\int_{[-\pi,\pi]^4}\sin(p\cdot r)V_{\mu,z;\nu}(p)\,\mathrm{d}^4 p\). Using \(C^{\mathsf T} = -C\) and \((C\gamma_\nu)^{\mathsf T} = \gamma_\nu^{\mathsf T} C^{\mathsf T} = (-C\gamma_\nu C^{-1})(-C) = +C\gamma_\nu\), we obtain
\[
\bigl(C K_{\mu,z}(r)\bigr)^{\mathsf T} = -S_{\mu,z;r} C + \sum_{\nu=0}^3 A_{\mu,z;\nu;r} C\gamma_\nu = -C K_{\mu,z}(-r).
\]
In the color factor, path reversal \(\wp \mapsto \wp^{-1}\) is a bijection \(\mathcal{P}(r) \to \mathcal{P}(-r)\) mapping paths from \(X\) to \(X+r\) onto paths from \(X+r\) to \(X\). Because each link matrix lies in \(\mathrm{O}(3)\), \(\widetilde{V}(X;\wp)^{\mathsf T} = \widetilde{V}(X+r;\wp^{-1})\), whence \(W_V(X;r)^{\mathsf T} = W_V(X+r;-r)\). Summing (14) over \(\ell\in\mathbb{Z}^4\) and substituting \(\ell' = -\ell\) gives \((C_c D_{\mu,z}(V))^{\mathsf T}(Y,X) = -C_c D_{\mu,z}(V)(Y,X)\). For real \(\mu \in [-2^{-16}, 2^{-16}]\) and real \(p\), \(S_{\mu,z}(p)\) and \(V_{\mu,z;\nu}(p)\) are real-valued, so \(S_{\mu,z;r}, A_{\mu,z;\nu;r} \in \mathbb{R}\); since \(\overline{\gamma_\nu} = B\gamma_\nu B^{-1}\) and \(W_V(X;r)\) has real entries, \(\overline{K_{\mu,z}(r)} = B K_{\mu,z}(r) B^{-1}\) and the second part of (16) holds.

For Item (4), \(\operatorname{dist}_1(X,Y) \le |Y - X + n\ell|_1\) and the disjointness of cosets \(Y - X + n\mathbb{Z}^4\) as \(Y\) varies over \(\Lambda_n\) yield \(\sum_{Y\in\Lambda_n}\mathrm{e}^{\alpha\operatorname{dist}_1(X,Y)}\|D_{\mu,z}(V)(X,Y)\| \le \sum_{r\in\mathbb{Z}^4}\mathrm{e}^{\alpha|r|_1}\|K_{\mu,z}(r)\|\), proving (17) from (8). Along each path \(\wp \in \mathcal{P}(r)\) of length \(|r|_1\), telescoping ([C03] Eq. (17)) gives \(\|\widetilde{V}(X;\wp) - \widetilde{V}_{\mathrm{flat}}(X;\wp)\| \le |r|_1\epsilon_V\), proving (18). Finally, any path \(\wp \in \mathcal{P}(r)\) is sorted to the axis-ordered path \((0^{|r_0|} 1^{|r_1|} 2^{|r_2|} 3^{|r_3|})\) by at most \(\frac{1}{2}\sum_{\mu<\nu}|r_\mu||r_\nu|\) adjacent swaps of orthogonal unit steps (by choosing either ascending or descending axis order, or between any two paths at most \(\sum_{\mu<\nu}|r_\mu||r_\nu|\) swaps since the inversion distance between two words of multiset lengths \((a_0,a_1,a_2,a_3)\) is at most \(\sum_{\mu<\nu} a_\mu a_\nu = \frac{1}{2}(|r|_1^2 - \sum_\mu r_\mu^2) \le \frac{3}{8}|r|_1^2\) by Cauchy–Schwarz \(\sum_{\mu=0}^3 r_\mu^2 \ge \frac{1}{4}|r|_1^2\)). Each elementary swap replaces two sides of a unit square by the other two, changing the orthogonal product by a factor of norm \(\|\operatorname{Ad}(V_\square) - \mathbf{1}_3\| \le \delta_{\mathrm{plaq}}(V)\), proving (19). \(\square\)

*Remark 3.1 (Why path symmetrization is mandatory).* If \(W_V(X;r)\) is replaced by a single axis-ordered corner path \(\wp_{\mathrm{lex}}(r)\), reversing \(e_1\) then \(e_2\) yields \(-e_2\) then \(-e_1\), which differs from \(\wp_{\mathrm{lex}}(-r)\) (\(-e_1\) then \(-e_2\)) by a non-identity plaquette holonomy. Thus \(C_c D^{\mathrm{lex}}(V)\) fails skew-symmetry on curved \(\mathrm{SU}(2)\) backgrounds (`NC1` in `verify_covariant_reference.py`), invalidating Pfaffian definition and positivity.

---

## 4. Exact mass/kinetic extraction and weighted contraction of the complete irrelevant bilinear

Let \(D^{\mathrm{flat}}\) be any translation-covariant spinor operator on \(\mathbb{Z}^4\) (or its thermal periodization) satisfying the spinor parity/charge symmetries \(D^{\mathrm{flat}}(0) = m_{\mathrm{lat}}\mathbf{1}_4\) and \(\partial_{p_\nu} D^{\mathrm{flat}}(0) = z_{\mathrm{lat}}\,\mathrm{i}\gamma_\nu\) with real \(m_{\mathrm{lat}} \in (-2, 2)\) and \(z_{\mathrm{lat}} > 0\).

**Proposition 4.1 (Exact zero-momentum extraction bijection).** The unique continuum parameters \((\mu, z) \in \mathbb{R}\times(0,\infty)\) for which \(D_{\mu,z}(0) = m_{\mathrm{lat}}\mathbf{1}_4\) and \(\partial_{p_\nu} D_{\mu,z}(0) = z_{\mathrm{lat}}\,\mathrm{i}\gamma_\nu\) (\(\nu=0,1,2,3\)) are
\[
\boxed{
z = \frac{z_{\mathrm{lat}}}{(1 - m_{\mathrm{lat}}/2)^2},
\qquad
\mu = \frac{m_{\mathrm{lat}}(1 - m_{\mathrm{lat}}/2)}{z_{\mathrm{lat}}}.
}
\tag{20}
\]
Under this extraction, the complete irrelevant remainder \(R^{\mathrm{flat}}(p) := D^{\mathrm{flat}}(p) - D_{\mu,z}(p)\) satisfies \(R^{\mathrm{flat}}(0) = 0\) and \(\partial_{p_\nu} R^{\mathrm{flat}}(0) = 0\) for all \(\nu = 0,1,2,3\). Under a free ratio-\(L\) Schur step (\(L = 3^j\)), \((\mu, z) \mapsto (L\mu, z)\), equivalently
\[
m_{\mathrm{lat}}' = \frac{L m_{\mathrm{lat}}}{1 + (L - 1)m_{\mathrm{lat}}/2},
\qquad
z_{\mathrm{lat}}' = \frac{z_{\mathrm{lat}}}{\bigl[1 + (L - 1)m_{\mathrm{lat}}/2\bigr]^2}.
\tag{21}
\]

*Proof.* By [W4] Eq. (8) at \(a = 1\), \(D_{\mu,z}(0) = \frac{z\mu}{1 + z\mu/2}\mathbf{1}_4\) and \(\partial_{p_\nu} D_{\mu,z}(0) = \frac{z}{(1 + z\mu/2)^2}\mathrm{i}\gamma_\nu\). Solving \(m_{\mathrm{lat}} = \frac{z\mu}{1 + z\mu/2}\) gives \(z\mu = \frac{m_{\mathrm{lat}}}{1 - m_{\mathrm{lat}}/2}\) and \(1 + \frac{z\mu}{2} = \frac{1}{1 - m_{\mathrm{lat}}/2}\); substituting into \(z_{\mathrm{lat}} = \frac{z}{(1+z\mu/2)^2}\) yields (20). Replacing \(\mu\) by \(L\mu\) gives \(z(L\mu) = \frac{L m_{\mathrm{lat}}}{1 - m_{\mathrm{lat}}/2}\), whose substitution into \(\frac{L z\mu}{1 + L z\mu/2}\) and \(\frac{z}{(1 + L z\mu/2)^2}\) yields (21), matching [W4] Eqs. (9)–(10). \(\square\)

**Theorem 4.1 (Uniform signed-mass spatial contraction of the complete irrelevant bilinear).** Let \(L = 3^j\) (\(j \ge 1\)), \(\alpha_{\mathrm{in}} \in (0, 2^{-24}]\), \(z \in [1/2, 2]\), and real \(\mu\) satisfy \(|L\mu| \le 2^{-16}\). Suppose \(D^{\mathrm{flat}}(p) = D_{\mu,z}(p) + R^{\mathrm{flat}}(p)\) has matched zero-momentum parameters (so \(R^{\mathrm{flat}}(0) = 0\) and \(\partial_{p_\nu} R^{\mathrm{flat}}(0) = 0\)) and obeys the small-remainder condition
\[
\alpha_{\mathrm{in}}^{-2}\,\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}} \le \frac{1}{144}.
\tag{22}
\]
Then:

1. *Real-torus \(3^{-j}\) contraction:* Across all real momenta \(p \in [-\pi,\pi]^4\) and both signs of \(\mu\),
   \[
   \sup_{p\in[-\pi,\pi]^4} \left\|\mathcal{S}_L(D^{\mathrm{flat}};\,\mathbf{1})(p) - D_{L\mu,z}(p)\right\|
   \le \frac{778}{L}\,\alpha_{\mathrm{in}}^{-2}\,\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}.
   \tag{23}
   \]
2. *Exponential spatial \(3^{-j/2}\) contraction:* If in addition \(\|\mathcal{S}_L(D^{\mathrm{flat}};\,\mathbf{1})(p)\| \le M_{\mathrm{strip}}\) on the strip \(\max_\nu |\operatorname{Im} p_\nu| \le \alpha_{\mathrm{strip}}\) (\(0 < \alpha_{\mathrm{strip}} \le 2^{-24}\)), then for every \(0 < \alpha_{\mathrm{out}} \le \alpha_{\mathrm{strip}}/4\) (with \(\alpha_{\mathrm{strip}} \ge 4\alpha_{\mathrm{out}}\)), the periodized thermal operators on \(\Lambda_n\) satisfy
   \[
   \boxed{
   \left\|\mathcal{S}_L(D^{\mathrm{flat}};\,\mathbf{1})^{(n)} - D_{L\mu,z}(\mathbf{1})\right\|_{\mathrm{op},\alpha_{\mathrm{out}}}
   \le S\!\left(\frac{\alpha_{\mathrm{strip}}}{2} - \alpha_{\mathrm{out}}\right)
   \sqrt{\frac{778\,(M_{\mathrm{strip}} + 3)}{3^j}\,\alpha_{\mathrm{in}}^{-2}\,\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}},
   }
   \tag{24}
   \]
   and the complete Majorana bilinear remainder satisfies (3) with \(48 h^2\) times the right-hand side of (24).
3. *Unconditional initial massive Wilson orbit (\(j \ge 1\)):* For the initial bare Wilson operator \(D_W(m_0; \mathbf{1})\) with real bare mass \(|m_0| \le 3^{-j}\cdot 2^{-18}\) (either sign of \(m_0\)), its matched parameters \((\mu_0(m_0), z_0(m_0))\) from (20) satisfy \(|3^j\mu_0(m_0)| \le 2^{-17}\), \(z_0(m_0) \in [1/2, 2]\), and without imposing the smallness hypothesis (22) at \(j = 0\), the \(j\)-step Schur output \(D_{k-j}(m_0; \mathbf{1})\) is holomorphic on \(\max_\nu |\operatorname{Im} p_\nu| \le 2^{-24}\) with \(\|D_{k-j}(m_0; \mathbf{1})(p)\| \le 5\) and obeys
   \[
   \left\|D_{k-j}(m_0;\,\mathbf{1})^{(n)} - D_{3^j\mu_0(m_0),\,z_0(m_0)}(\mathbf{1})\right\|_{\mathrm{op},2^{-26}}
   \le \bigl(15\cdot 3^{-j/2} + 2^{21}\,3^j|m_0|\bigr)\,S(2^{-26}),
   \tag{25}
   \]
   retaining the entire Wilson axial defect of [W4] Eq. (28) without truncation.

*Proof.* For (1), expand \(R^{\mathrm{flat}}(q) = \sum_{r\in\mathbb{Z}^4} \mathrm{e}^{\mathrm{i}q\cdot r}\widehat{R}(r)\). Since \(R^{\mathrm{flat}}(0) = 0\) and \(\partial_{q_\nu} R^{\mathrm{flat}}(0) = 0\), \(R^{\mathrm{flat}}(q) = \sum_{r\in\mathbb{Z}^4} (\mathrm{e}^{\mathrm{i}q\cdot r} - 1 - \mathrm{i}q\cdot r)\widehat{R}(r)\). For every real \(\theta = q\cdot r\), \(|\mathrm{e}^{\mathrm{i}\theta} - 1 - \mathrm{i}\theta| \le \frac{1}{2}\theta^2 \le \frac{1}{2}|q|_2^2|r|_1^2\), and \(\frac{1}{2}(\alpha_{\mathrm{in}}|r|_1)^2 \le \mathrm{e}^{\alpha_{\mathrm{in}}|r|_1}\), hence
\[
\|R^{\mathrm{flat}}(q)\| \le \alpha_{\mathrm{in}}^{-2}\,|q|_2^2\,\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}
\qquad \forall q \in [-\pi,\pi]^4.
\tag{26}
\]
For real \(q \in [-\pi,\pi]^4\setminus\{0\}\) and real \(\mu\), each image \(q + 2\pi n\) in (4) has \(|q + 2\pi n|_2 \ge |q|_2\), and \(\mu^2 + |q + 2\pi n|_2^2 \ge |q|_2^2\). With \(w_n(q) \ge 0\), \(\sum_n w_n(q) = 1\), \(1/z \le 2\), and \(|q|_2 \le 2\pi\),
\[
\|D_{\mu,z}(q)^{-1}\| \le \frac{1}{2} + \frac{2}{\sqrt{\mu^2 + |q|_2^2}} \le \frac{\pi + 2}{|q|_2} < \frac{6}{|q|_2}.
\tag{27}
\]
Under (22), \(\|D_{\mu,z}(q)^{-1} R^{\mathrm{flat}}(q)\| \le 6|q|_2 \alpha_{\mathrm{in}}^{-2}\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}} \le \frac{12\pi}{144} < \frac{1}{3}\) for all \(q \ne 0\), so \(\|[\mathbf{1}_4 + D_{\mu,z}(q)^{-1} R^{\mathrm{flat}}(q)]^{-1}\| \le 3/2\) and
\[
\left\|D^{\mathrm{flat}}(q)^{-1} - D_{\mu,z}(q)^{-1}\right\|
\le \frac{3}{2}\cdot\frac{36}{|q|_2^2}\cdot\alpha_{\mathrm{in}}^{-2}|q|_2^2\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}
= 54\,\alpha_{\mathrm{in}}^{-2}\,\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}} \le \frac{3}{8}.
\]
Applying the exact free alias identity [W4] Eq. (13) across \(L = 3^j\) cancels the contact and multiplies the covariance difference by \(1/L\):
\[
\Delta_{\mathrm{cov},L} := \sup_{p\in[-\pi,\pi]^4\setminus\{0\}}
\left\|\mathcal{S}_L(D^{\mathrm{flat}};\,\mathbf{1})(p)^{-1} - D_{L\mu,z}(p)^{-1}\right\|
\le \frac{54}{L}\,\alpha_{\mathrm{in}}^{-2}\,\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}} \le \frac{1}{8}.
\]
By Theorem 2.1, \(\|D_{L\mu,z}(p)\| \le 3\) on \([-\pi,\pi]^4\) since \(|L\mu| \le 2^{-16}\). Hence \(\|D_{L\mu,z}(p)\|\Delta_{\mathrm{cov},L} \le 3/8\), giving \(\|\mathcal{S}_L(D^{\mathrm{flat}};\mathbf{1})(p)\| \le 3/(1 - 3/8) = 24/5\) and \(\|\mathcal{S}_L(D^{\mathrm{flat}};\mathbf{1})(p) - D_{L\mu,z}(p)\| \le 3\cdot\frac{24}{5}\,\Delta_{\mathrm{cov},L} = \frac{3888}{5L}\alpha_{\mathrm{in}}^{-2}\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}} < \frac{778}{L}\alpha_{\mathrm{in}}^{-2}\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}\), which extends by continuity to \(p = 0\), proving (23).

For (2), let \(\delta(r)\) be the \(\mathbb{Z}^4\) Fourier kernel of \(\mathcal{S}_L(D^{\mathrm{flat}};\mathbf{1}) - D_{L\mu,z}\). Contour shifting to \(\pm\alpha_{\mathrm{strip}}\) gives \(\|\delta(r)\| \le (M_{\mathrm{strip}} + 3)\mathrm{e}^{-\alpha_{\mathrm{strip}}|r|_1}\), while (23) gives \(\|\delta(r)\| \le \frac{778}{L}\alpha_{\mathrm{in}}^{-2}\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}\). Taking the geometric mean \(\min\{A,B\} \le \sqrt{AB}\) gives \(\|\delta(r)\| \le \sqrt{\frac{778(M_{\mathrm{strip}}+3)}{L}\alpha_{\mathrm{in}}^{-2}\|R^{\mathrm{flat}}\|_{\mathrm{op},\alpha_{\mathrm{in}}}}\,\mathrm{e}^{-(\alpha_{\mathrm{strip}}/2)|r|_1}\); summing against \(\mathrm{e}^{\alpha_{\mathrm{out}}|r|_1}\) yields (24).

For (3), at \(m_0 = 0\), [Bridge] Eq. (23) proves \(\|D_{k-j}(0;\mathbf{1})^{(n)} - D_{0,1}(\mathbf{1})\|_{\mathrm{op},2^{-26}} \le 15\cdot 3^{-j/2} S(2^{-26})\) with strip bound \(\|D_{k-j}(0;\mathbf{1})(p)\| < 4\) on \(\mathcal{T}_{2^{-24}}\). Repeating the two-region argument of [Bridge] Sections 3–4 for \(D_W(\zeta; p) = \zeta\mathbf{1}_4 + D_W(0; p)\) across the complex mass disk \(|\zeta| \le 3^{-j}\cdot 2^{-17}\) shows \(D_{k-j}(\zeta; \mathbf{1})(p)\) is jointly holomorphic on \(\{|\zeta| \le 3^{-j}\cdot 2^{-17}\}\times\mathcal{T}_{2^{-24}}\) with \(\|D_{k-j}(\zeta;\mathbf{1})(p)\| \le 5\) (in Region A, \(\|L D_W(\zeta; p/L)\| \le L|\zeta| + 65/496 \le 2^{-17} + 65/496 < 66/496\), keeping the bracket perturbation below \(1/3\); in Region B, \(\|D_W(\zeta; q) - D_W(0; q)\| = |\zeta| \le 2^{-17} L^{-1}\), adding less than \(1/64\) to [Bridge] Eq. (16)). Cauchy's estimate on \(|\zeta| \le 3^{-j}\cdot 2^{-17}\) bounds \(\|D_{k-j}(m_0;\mathbf{1})(r) - D_{k-j}(0;\mathbf{1})(r)\| \le 5\cdot 2^{18}\,3^j|m_0|\,\mathrm{e}^{-2^{-24}|r|_1}\) for \(|m_0| \le 3^{-j}\cdot 2^{-18}\), while (8) and (5) bound \(\|K_{3^j\mu_0, z_0}(r) - K_{0,1}(r)\| \le 3\cdot 2^{18}\,3^j|m_0|\,\mathrm{e}^{-2^{-24}|r|_1}\) (since \(|\mu_0(m_0)| \le \frac{9}{8}|m_0|\) and \(|z_0(m_0) - 1| \le 2|m_0|\)). Adding \((5 + 3)\cdot 2^{18} = 2^{21}\) and summing against \(\mathrm{e}^{2^{-26}|r|_1}\) proves (25). \(\square\)

---

## 5. Curved Combes–Thomas Schur forcing and quantitative admission into Task 03

We now couple the covariant reference \(D_{\mu,z}(V)\) to curved fine/coarse gauge histories \((U, V)\) and feed the exact admission inequality [C03] Eq. (19) and generated-residual slot [C03] Eq. (24).

**Lemma 5.1 (Volume-independent Combes–Thomas bound for gapped curved fluctuations).** On \(\mathcal{H}_N\), let \(F\) satisfy \(\operatorname{Re} F \ge \frac{\gamma}{2}\mathbf{1}\) (\(\gamma > 0\)) and \(\|F\|_{\mathrm{op},\alpha_1} \le M_F < \infty\) (\(\alpha_1 > 0\)). Set
\[
\beta := \frac{\gamma\,\alpha_1}{\gamma + 4 M_F} \in (0, \alpha_1).
\tag{28}
\]
Then for every \(x, y \in \Lambda_N\) and every \(0 \le \sigma < \beta\),
\[
\|F^{-1}(x,y)\| \le \frac{4}{\gamma}\,\mathrm{e}^{-\beta\operatorname{dist}_{1,\Lambda_N}(x,y)},
\qquad
\|F^{-1}\|_{\mathrm{op},\sigma} \le \frac{4}{\gamma}\,S(\beta - \sigma),
\tag{29}
\]
with constants completely independent of the torus periods \(N_\nu\).

*Proof.* Fix \(y \in \Lambda_N\) and let \((M_\beta\psi)(x) := \mathrm{e}^{\beta\operatorname{dist}_{1,\Lambda_N}(x,y)}\psi(x)\). For all \(d \ge 0\) and \(0 < \beta < \alpha_1\), \(\mathrm{e}^{\beta d} - 1 \le \beta d\,\mathrm{e}^{\beta d} = \frac{\beta}{\alpha_1 - \beta}[(\alpha_1 - \beta)d]\mathrm{e}^{\beta d} \le \frac{\beta}{\alpha_1 - \beta}\mathrm{e}^{\alpha_1 d}\). By the reverse triangle inequality \(|\operatorname{dist}_1(x,y) - \operatorname{dist}_1(z,y)| \le \operatorname{dist}_1(x,z)\), Schur's test gives
\[
\|M_\beta F M_\beta^{-1} - F\|
\le \|M_\beta F M_\beta^{-1} - F\|_{\mathrm{op},0}
\le \frac{\beta}{\alpha_1 - \beta}\,\|F\|_{\mathrm{op},\alpha_1}
\le \frac{\beta}{\alpha_1 - \beta} M_F = \frac{\gamma}{4}.
\]
Hence \(\operatorname{Re}(M_\beta F M_\beta^{-1}) \ge \frac{\gamma}{4}\mathbf{1}\) and \(\|M_\beta F^{-1} M_\beta^{-1}\| \le \frac{4}{\gamma}\), proving the first inequality in (29). For each fixed \(x \in \Lambda_N\), choosing for every \(z \in \Lambda_N\) a minimal-\(\ell^1\)-norm representative \(r^*(z) \in \mathbb{Z}^4\) of \(z - x \pmod N\) defines an injection \(r^* : \Lambda_N \hookrightarrow \mathbb{Z}^4\) with \(|r^*(z)|_1 = \operatorname{dist}_{1,\Lambda_N}(x,z)\). Summing \(\mathrm{e}^{-(\beta - \sigma)|r^*(z)|_1}\) over the image of \(r^*\) is bounded by the full \(\mathbb{Z}^4\) sum \(S(\beta - \sigma)\), proving the second inequality in (29) (and identically for column sums). \(\square\)

**Lemma 5.2 (Coarse-to-fine exponential norm transfer for \(Q_L(U)\)).** For every odd \(L \ge 3\), every compact fine link field \(U\) on \(\Lambda_N\) (\(N_\nu = L n_\nu\)), every operator \(G\) on \(\mathcal{H}_N\), and every \(\sigma \ge 0\),
\[
\bigl\|Q_L(U)\,G\,Q_L(U)^{\mathsf T}\bigr\|_{\mathrm{op},\,L\sigma}
\le \mathrm{e}^{4(L-1)\sigma}\,\|G\|_{\mathrm{op},\sigma}.
\tag{30}
\]
Furthermore, if \(\|\widetilde{U}_e - \widetilde{U}_{\mathrm{flat},e}\| \le \epsilon_U\) on all fine links in a compatible frame, then for every \(\sigma \ge 0\),
\[
\|Q_L(U)^{\mathsf T} Q_L(U) - Q_L(U_{\mathrm{flat}})^{\mathsf T} Q_L(U_{\mathrm{flat}})\|_{\mathrm{op},\sigma}
\le 4(L - 1)\,\mathrm{e}^{4(L-1)\sigma}\,\epsilon_U,
\tag{31}
\]
and for any \(G\) on \(\mathcal{H}_N\),
\[
\bigl\|Q_L(U) G Q_L(U)^{\mathsf T} - Q_L(U_{\mathrm{flat}}) G Q_L(U_{\mathrm{flat}})^{\mathsf T}\bigr\|_{\mathrm{op},\,L\sigma}
\le 4(L - 1)\,\mathrm{e}^{4(L-1)\sigma}\,\|G\|_{\mathrm{op},\sigma}\,\epsilon_U.
\tag{32}
\]

*Proof.* For \(X, Y \in \Lambda_n\) and \(x = LX + r \in B(X)\), \(y = LY + r' \in B(Y)\) (\(r, r' \in I_h^4\)), every periodic lift obeys \(|(LY + r') - (LX + r) + N\ell|_1 \ge L|Y - X + n\ell|_1 - |r' - r|_1 \ge L\operatorname{dist}_{1,\Lambda_n}(X,Y) - 4(L-1)\), hence \(L\operatorname{dist}_{1,\Lambda_n}(X,Y) \le \operatorname{dist}_{1,\Lambda_N}(x,y) + 4(L-1)\). Since \((Q_L(U) G Q_L(U)^{\mathsf T})(X,Y) = L^{-4}\sum_{x\in B(X)}\sum_{y\in B(Y)} \Pi_U(X\leftarrow x) G(x,y) \Pi_U(Y\leftarrow y)^{\mathsf T}\) with \(\|\Pi_U\| \le 1\), summing over \(Y \in \Lambda_n\) and \(y \in B(Y)\) covers \(\Lambda_N\) disjointly for each of the \(L^4\) choices of \(x \in B(X)\):
\[
\sum_{Y\in\Lambda_n}\mathrm{e}^{L\sigma\operatorname{dist}_1(X,Y)}\bigl\|(Q_L G Q_L^{\mathsf T})(X,Y)\bigr\|
\le L^{-4}\mathrm{e}^{4(L-1)\sigma}\sum_{x\in B(X)}\sum_{y\in\Lambda_N}\mathrm{e}^{\sigma\operatorname{dist}_1(x,y)}\|G(x,y)\|
\le \mathrm{e}^{4(L-1)\sigma}\,\|G\|_{\mathrm{op},\sigma}.
\]
The identical cancellation \(L^{-4}|B(Y)| = 1\) holds for column sums, proving (30). Likewise, since \(\|\Pi_U(X\leftarrow x) - \Pi_{U_{\mathrm{flat}}}(X\leftarrow x)\| \le |r|_1\epsilon_U \le 2(L-1)\epsilon_U\), each block entry of \(Q_L(U)^{\mathsf T} Q_L(U) - Q_L(U_{\mathrm{flat}})^{\mathsf T} Q_L(U_{\mathrm{flat}})\) is supported on a single cell \(B(X)\) of \(L^4\) sites with entry norm \(\le 4(L-1)L^{-4}\epsilon_U\), proving (31), and replacing each outer \(Q_L\) in turn yields (32). \(\square\)

**Theorem 5.1 (Curved weighted remainder bound and quantitative Task 03 admission test).** Fix \(z \in [1/2, 2]\), real \(\mu\) with \(|L\mu| \le 2^{-16}\) (\(L = 3^j\)), fine decay rate \(\alpha_1 = 2^{-26}\), and let \((U, V)\) be a fine/coarse link pair with compatible-frame errors \(\|\widetilde{U}_e - \widetilde{U}_{\mathrm{flat},e}\| \le \epsilon_U\) and \(\|\widetilde{V}_e - \widetilde{V}_{\mathrm{flat},e}\| \le \epsilon_V\) relative to a compatible flat holonomy pair \((U_{\mathrm{flat}}, V_{\mathrm{flat}})\). Write the curved input as
\[
D_{\mathrm{in}}(U) = D_{\mu,z}(U) + R_{\mathrm{in}}(U) + \Delta_{\mathrm{in}}^{\mathrm{int}}(U),
\tag{33}
\]
where \(R_{\mathrm{in}}(U_{\mathrm{flat}})\) satisfies the zero-momentum extraction condition of Proposition 4.1 and (22), and suppose the Task 03 fine admission condition holds with margin \(\gamma_{\mathrm{in}} > 0\):
\[
\operatorname{Re}\!\left[D_{\mathrm{in}}(U) + Q_L(U)^{\mathsf T} Q_L(U)\right] \ge \frac{\gamma_{\mathrm{in}}}{2}\mathbf{1},
\qquad
\operatorname{Re}\!\left[D_{\mathrm{in}}(U_{\mathrm{flat}}) + Q_L(U_{\mathrm{flat}})^{\mathsf T} Q_L(U_{\mathrm{flat}})\right] \ge \frac{\gamma_{\mathrm{in}}}{2}\mathbf{1}.
\tag{34}
\]
Let \(D_{\mathrm{out}}(U, V) := \mathcal{S}_L(D_{\mathrm{in}}(U); U) + \Delta_{\mathrm{out}}^{\mathrm{int}}(V)\) include the complete generated quadratic interaction \(\Delta_{\mathrm{out}}^{\mathrm{int}}(V)\) of [C03] Eq. (24). Set \(M_F := 3 S(3\cdot 2^{-26}) + \|R_{\mathrm{in}}(U)\|_{\mathrm{op},\alpha_1} + \|\Delta_{\mathrm{in}}^{\mathrm{int}}(U)\|_{\mathrm{op},\alpha_1} + \mathrm{e}^{4(L-1)\alpha_1}\) (and the smaller bound for \(U_{\mathrm{flat}}\)), \(\beta := \frac{\gamma_{\mathrm{in}}\alpha_1}{\gamma_{\mathrm{in}} + 4 M_F}\), \(\sigma := \beta/2\), and choose coarse spatial rate \(\alpha_{\mathrm{out}} := \min\bigl(2^{-26},\, L\beta/2\bigr)\). Then:

1. *Curved weighted remainder inequality:*
   \[
   \boxed{
   \begin{aligned}
   \bigl\|D_{\mathrm{out}}(U,V) - D_{L\mu,z}(V)\bigr\|_{\mathrm{op},\alpha_{\mathrm{out}}}
   &\le \mathcal{C}_{\mathrm{free}}\!\left(L;\,\|R_{\mathrm{in}}(U_{\mathrm{flat}}) + \Delta_{\mathrm{in}}^{\mathrm{int}}(U_{\mathrm{flat}})\|_{\mathrm{op},\alpha_1}\right) \\
   &\quad + L\,\mathrm{e}^{4(L-1)\sigma}\!\left[
     \frac{16(L-1)}{\gamma_{\mathrm{in}}} S(\sigma)\,\epsilon_U
     + \frac{16}{\gamma_{\mathrm{in}}^2} S(\sigma)^2\,\delta_{\mathrm{in}}(U)
   \right] \\
   &\quad + 3\,M_1(2^{-24} - \alpha_{\mathrm{out}})\,\epsilon_V
   + \|\Delta_{\mathrm{out}}^{\mathrm{int}}(V)\|_{\mathrm{op},\alpha_{\mathrm{out}}},
   \end{aligned}
   }
   \tag{35}
   \]
   where \(\mathcal{C}_{\mathrm{free}}(L;\,\cdot\,)\) is the \(O(3^{-j/2})\) contraction bound of Theorem 4.1 (Eq. (24), or (25) at depth zero) and
   \[
   \delta_{\mathrm{in}}(U) := 3 M_1(3\cdot 2^{-26})\,\epsilon_U
   + \|R_{\mathrm{in}}(U) - R_{\mathrm{in}}(U_{\mathrm{flat}})\|_{\mathrm{op},\sigma}
   + \|\Delta_{\mathrm{in}}^{\mathrm{int}}(U) - \Delta_{\mathrm{in}}^{\mathrm{int}}(U_{\mathrm{flat}})\|_{\mathrm{op},\sigma}
   + 4(L - 1)\mathrm{e}^{4(L-1)\sigma}\,\epsilon_U.
   \tag{36}
   \]
2. *Direct feed into Task 03 next-step admission ([C03] Eq. (19)):* At the next ratio \(L_{\mathrm{next}} \ge 3\) with free reference margin \(\gamma_{\mathrm{ref}}(L\mu, z; L_{\mathrm{next}}) := \frac{2}{(2+\pi)^2 L_{\mathrm{next}}^3(L_{\mathrm{next}}^2 - 1)}\) (valid whenever \(|L\mu| \le \frac{1}{256(2+\pi)^2 L_{\mathrm{next}}^3(L_{\mathrm{next}}^2 - 1)}\)), if the sum of the right-hand side of (35), \(3 M_1(2^{-24})\epsilon_V\), and \(4(L_{\mathrm{next}} - 1)\epsilon_V\) is at most \(\frac{1}{2}\gamma_{\mathrm{ref}}(L\mu, z; L_{\mathrm{next}})\), then
   \[
   \operatorname{Re}\!\left[D_{\mathrm{out}}(U, V) + Q_{L_{\mathrm{next}}}(V)^{\mathsf T} Q_{L_{\mathrm{next}}}(V)\right]
   \ge \frac{1}{2}\gamma_{\mathrm{ref}}(L\mu, z; L_{\mathrm{next}})\,\mathbf{1},
   \tag{37}
   \]
   establishing the exact curved fluctuation gap and positive Majorana Pfaffian line at the next step (whenever \(C_c \Delta_{\mathrm{out}}^{\mathrm{int}}(V)\) retains skew-symmetry and quaternionic reality).

*Proof.* Decompose \(D_{\mathrm{out}}(U,V) - D_{L\mu,z}(V)\) into the four telescoping differences:
\[
\begin{aligned}
D_{\mathrm{out}}(U,V) - D_{L\mu,z}(V)
&= \bigl[\mathcal{S}_L(D_{\mathrm{in}}(U); U) - \mathcal{S}_L(D_{\mathrm{in}}(U_{\mathrm{flat}}); U_{\mathrm{flat}})\bigr]
+ \bigl[\mathcal{S}_L(D_{\mathrm{in}}(U_{\mathrm{flat}}); U_{\mathrm{flat}}) - D_{L\mu,z}(V_{\mathrm{flat}})\bigr] \\
&\quad + \bigl[D_{L\mu,z}(V_{\mathrm{flat}}) - D_{L\mu,z}(V)\bigr]
+ \Delta_{\mathrm{out}}^{\mathrm{int}}(V).
\end{aligned}
\tag{38}
\]
Since \(\alpha_{\mathrm{out}} \le L\sigma\), \(\|\cdot\|_{\mathrm{op},\alpha_{\mathrm{out}}} \le \|\cdot\|_{\mathrm{op},L\sigma}\). Let \(F(U) := D_{\mathrm{in}}(U) + Q_L(U)^{\mathsf T} Q_L(U)\) and \(F_0 := F(U_{\mathrm{flat}})\). By Lemma 5.1, \(\|F(U)^{-1}\|_{\mathrm{op},\sigma} \le \frac{4}{\gamma_{\mathrm{in}}} S(\sigma)\) and \(\|F_0^{-1}\|_{\mathrm{op},\sigma} \le \frac{4}{\gamma_{\mathrm{in}}} S(\sigma)\). Using the exact identity [C03] Eqs. (21)–(23) together with submultiplicativity of \(\|\cdot\|_{\mathrm{op},\sigma}\) and Lemma 5.2 (Eqs. (30)–(32)):
- Replacing the outer \(Q_L(U)\) factors around \(F_0^{-1}\) costs \(L\cdot 4(L-1)\mathrm{e}^{4(L-1)\sigma}\|F_0^{-1}\|_{\mathrm{op},\sigma}\epsilon_U \le L\mathrm{e}^{4(L-1)\sigma}\frac{16(L-1)}{\gamma_{\mathrm{in}}} S(\sigma)\epsilon_U\).
- Replacing \(F(U)^{-1} - F_0^{-1} = -F(U)^{-1}[F(U) - F_0]F_0^{-1}\) inside \(Q_L(U)(\cdots)Q_L(U)^{\mathsf T}\) costs \(L\mathrm{e}^{4(L-1)\sigma}\|F(U)^{-1}\|_{\mathrm{op},\sigma}\|F(U) - F_0\|_{\mathrm{op},\sigma}\|F_0^{-1}\|_{\mathrm{op},\sigma}\), where \(\|F(U) - F_0\|_{\mathrm{op},\sigma} \le \delta_{\mathrm{in}}(U)\) by (18) and (31).
- The second term of (38) is bounded by \(\mathcal{C}_{\mathrm{free}}\) via Theorem 4.1 (shifted by commuting flat holonomy momenta as in [C03] Section 3), and the third term is bounded by \(3 M_1(2^{-24} - \alpha_{\mathrm{out}})\epsilon_V\) via (18). This proves (35).

For (2), combining [W4] Eq. (19) (\(\operatorname{Re} D_{0,z}(p) \ge \frac{1}{2(2+\pi)^2}\sum_\nu |\mathrm{e}^{\mathrm{i}p_\nu} - 1|^2\mathbf{1}_4\)) with [C03] Eq. (13) (\(\|\psi\|^2 \le \|Q_{L_{\mathrm{next}}}(\mathbf{1})\psi\|^2 + \frac{L_{\mathrm{next}}^3(L_{\mathrm{next}}^2 - 1)}{8}\sum_\nu \|(T_\nu - 1)\psi\|^2\)) and [W4] Eq. (21) (\(\|D_{L\mu,z} - D_{0,z}\| \le 512|L\mu|\)) gives \(\operatorname{Re}[D_{L\mu,z}(V_{\mathrm{flat}}) + Q_{L_{\mathrm{next}}}(V_{\mathrm{flat}})^{\mathsf T} Q_{L_{\mathrm{next}}}(V_{\mathrm{flat}})] \ge \gamma_{\mathrm{ref}}(L\mu, z; L_{\mathrm{next}})\mathbf{1}\). Since \(\|A\| \le \|A\|_{\mathrm{op},\alpha_{\mathrm{out}}}\), the stated inequality implies \(\|D_{\mathrm{out}}(U,V) - D_{L\mu,z}(V_{\mathrm{flat}})\| + \|Q_{L_{\mathrm{next}}}(V)^{\mathsf T} Q_{L_{\mathrm{next}}}(V) - Q_{L_{\mathrm{next}}}(V_{\mathrm{flat}})^{\mathsf T} Q_{L_{\mathrm{next}}}(V_{\mathrm{flat}})\| \le \frac{1}{2}\gamma_{\mathrm{ref}}\), proving (37). \(\square\)

---

## 6. Axial-defect preservation and explicit exclusions

1. **Full Wilson and curvature axial defects retained:** At \(\mu = 0\), \(D_{0,z}(\mathbf{1})\) satisfies the free Ginsparg–Wilson relation \(D_{0,z}(\mathbf{1})\gamma_5 + \gamma_5 D_{0,z}(\mathbf{1}) = z^{-1}\dots\) — specifically, by [W4] Eq. (26) at \(a = 1\), \(D_{0,z}(\mathbf{1})\gamma_5 + \gamma_5 D_{0,z}(\mathbf{1}) = D_{0,z}(\mathbf{1})\gamma_5 D_{0,z}(\mathbf{1})\) for every \(z > 0\) (since the \(z\)-dependent continuum sum in (4) anticommutes with \(\gamma_5\), leaving only \(2\cdot\frac{1}{2}\gamma_5 = \gamma_5\) in \(D_{0,z}^{-1}\gamma_5 + \gamma_5 D_{0,z}^{-1}\)!). On curved links \(V \ne \mathbf{1}\), however, \(D_{0,z}(V)\gamma_5 + \gamma_5 D_{0,z}(V) - D_{0,z}(V)\gamma_5 D_{0,z}(V)\) is **not** zero: noncommuting plaquettes enter the quadratic product \(D_{0,z}(V)\gamma_5 D_{0,z}(V)\) (`NC3` in `verify_covariant_reference.py`). Furthermore, in the split \(D_k^{\mathrm{in}}(U) = D_{\mu,z}(U) + R_{\mathrm{in}}(U) + \Delta_{\mathrm{in}}^{\mathrm{int}}(U)\), the entire Wilson axial defect of [W4] Eq. (28) resides intact inside \(R_{\mathrm{in}}(U)\); neither defect is set to zero or discarded.
2. **Scope boundaries and excluded conclusions:**
   - This packet constructs the gauge-covariant reference class \(D_{\mu,z}(V)\) and proves deterministic weighted contraction and curved Schur forcing on admitted link pairs \((U, V)\). It does **not** integrate the conditional compact gauge measure \(\nu_V(\mathrm{d}U)\) of [C03] Eq. (34); conditional gauge integration of \(\epsilon_U\), large-field complement invoices, and gauge-field jet budgets belong to `#138` (`cliff40-04`), `#142` (`cliff40-08`), `#144` (`cliff40-10`), and `#146` (`cliff40-12`).
   - Equation (20) matches zero-momentum lattice coefficients \((\mu, z)\) to \((m_{\mathrm{lat}}, z_{\mathrm{lat}})\); it does **not** identify \(\mu = 0\) with the nonperturbative Ward-defined zero soft-gluino-mass root (`#150` / `B08`).
   - No Lean 4 code or build is claimed here (`new_lean_declarations = []`, `lean_build_run = false`). No official canonical milestone status or score changes (`Wilson–Majorana` remains `40/100`).

---

## 7. References to pinned repository sources

- **[N15]** `17afe8b9a789252b287ff4faab11af546ad16052:n1/research/october_recovery_20261125/15_majorana_block.md` (Git blob `e1a695158d0d8dc34b9537e7fa439afc77c68f79`).
- **[ROUTE]** `cfdabc5d342474f46eaf425c24367afaa7c2d2e3:n1/research/october_recovery_20261125/ROUTE.md` (Git blob `afa5de471f474bf3beb66b2f3694ff5f44965bc6`).
- **[W1]** `f01793f6d1f7635210d5a1b0de8629b5596e675c:n1/research/october_route_20261125/w1_body_soul/README.md`.
- **[W2]** `72cd7b4a952082f23555239bfa7ea9eef3b4bca4:n1/research/october_route_20261125/w2_fermion_block/CONTINUE.md` (Git blob `51cd48092ea766cddad28858a88f7f72e42d0ca7`).
- **[W4]** `6214ef4bd12e1bfae8d15e0c5611489f4ca7ee4f:n1/research/october_route_20261125/w4_fermion_rg_map/free/free_invariant_family.md` (Git blob `90f291c7c02118caeefe61dd9f6e2abd41f908fa`).
- **[Bridge]** `8014eea95b68db9e201be6f1b2e8929e86e68a15:n1/research/october_route_20261125/w5_soul_step/review/free_reference_bridge.md` (Git blob `96e4f88f2e2c52479e133e58e20f41558b168fe1`).
- **[C03]** `origin/work/134-cliff40-analytic-advance:n1/research/cliff40_20261126/03/admitted_curved_history.md` (Git blob `75ed57ac564ec4296b8d05c090e3c1bb965c16db`).
