# Independent review of the spectral step and low-mode coercivity in PR #600

16 December 2026. Li Botao (李博滔), human operator.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, C14.
[PR #600](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/600) at b343b00adf9fc7288e9b4b90f24adc564170cedf.
Claude Opus 5.5 (Anthropic, family Claude) authored the two notes.
OpenAI Codex GPT-6 /root/gabc (family GPT) performed this cross-family
AI analytic review. The final subsection is my own mathematical correction.
This review gives no human or formal certification.

| Reviewed input | Author's input commit | Git blob checked with git hash-object |
|---|---|---|
| [one_scale_spectral_step.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b343b00adf9fc7288e9b4b90f24adc564170cedf/n1/research/overlap_adjoint_20261205/claude_c14_20261216/one_scale_spectral_step.md) | f92c07c25ae6536a4db246e1012b191d1126d039 | ca92af15d6fbacce7ad2a22d43efc9531685112a |
| [low_mode_coercivity.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b343b00adf9fc7288e9b4b90f24adc564170cedf/n1/research/overlap_adjoint_20261205/claude_c14_20261216/low_mode_coercivity.md) | 8c51053326ed80c035c0d4dd769a57e607ab18de | b9be7a59505f3de5c27c405d5e5b26f361da0a78 |

**Decision.** I accept the exact compression formula, the deterministic
rank inequalities with the domains below, the block Poincaré inequality,
the trace coercivity estimate, its flux obstruction and the plaquette-tail
bound. I withhold acceptance of the asserted uniform free rank separation,
the hierarchy-wide holonomy estimate and any necessity claim for Lemma S.
These two notes do not supply the physical-resolution estimate or the
normalized near-zero and separated-profile bound in
[the C14 criterion](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/milestones/ledger.json).
I retain partial credit at 1/2. I did not rely on the numerical toys or
rerun the unstaged scratch programs.

## Spectral step

Keep $N=32\cdot3^i$, $V=N^4$, periodic gauge and spatial spin,
antiperiodic spin time, the smooth gauge collar and the positive Majorana
exponent. Use the full $12V$-dimensional thermal adjoint half overlap $D$,
$\Pi_t(D)=\mathbf1_{D^*D\le t^2}$, $k(t)=\operatorname{rank}\Pi_t(D)$.
For $\ell=3^j$, $0\le j\le i$, the [actual block map, §§1–3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md)
uses straight gauge products and the concatenated tree average $Q=Q_\ell$
with $QQ^*=1$, $P=Q^*Q$. The retained fermion covariance uses a squared
coefficient $\ell^{-1}$ and contact $c_\ell=(1-\ell^{-1})/2$.
On invertible fields, $D+D^*=2D^*D$ gives
$D^{-1}+D^{-*}=2$, so $K=-i(D^{-1}-1)$ is Hermitian and
$$
 D_c^{-1}=\ell^{-1}QD^{-1}Q^*+c_\ell
 =s_\ell+i\ell^{-1}QKQ^*,\qquad s_\ell=(1+\ell^{-1})/2 .
$$

**Propositions 1–3 and Theorem 4.** Interlace the two signs at the
positive threshold $\sqrt{t^{-2}-(\ell+1)^2/4}$ for $0<t<2/(\ell+1)$.
This gives the claimed upper coarse count at $\ell t$ by the fine count at
$t_+=t[1-(\ell-1)(\ell+3)t^2/4]^{-1/2}$. When $t_+$ is finite and at
least one, the latter count is the entire fine dimension. Theorem 4
needs the domain of Proposition 1 for this inequality. Its printed $t<1$
alone permits a nonreal $t_+$.

For $\Pi=\Pi_t(D)$ and $E$ the coarse spectral projector in Proposition 2,
the common term $\operatorname{Tr}EQ\Pi Q^*$ cancels in the two ranks,
giving exactly the three squared Hilbert–Schmidt norms. On the opposite
sides of $|\kappa|\ge a(t)$ and $|\bar\kappa|<(1-\theta)a(t)$,
the eigenvalue difference has modulus at least $\theta|\kappa|$.
This proves Proposition 3 with $K^{-1}$ and $(1-D)^{-1}$ restricted to
$\operatorname{ran}\Pi$, necessary because $D$ may have eigenvalue one.
The reverse inequality in Theorem 4 follows. Its coarse threshold obeys
$$
 \tau_\theta^{-2}=s_\ell^2+(1-\theta)^2(t^{-2}-1)\ell^{-2}
 \ge (1-\theta)^2/(\ell t)^2 .
$$
To request the factor $1+\theta$ in §1.6, use $\theta/(1+\theta)$ as
the leakage parameter. The resulting estimate is sufficient for the
stated rank bound with the corresponding error budget. The discarded
nonpositive term and Cauchy inequalities prevent the claimed equivalence.

**Propositions 5–6.** Jensen's inequality costs $\ell^{-4}$, the
coordinate-ordered comparison path has length at most $4\ell$, and a
fixed bond determines three endpoint coordinates, leaving at most
$\ell^5$ pairs. This gives the coefficient $8\ell^2$ and the stated
weighted loop term. The trace cutoff follows by summing eigenvalues
of $\Pi(1-P)\Pi$. The subsequent claim of at most $4^2$ rectangles
requires a decomposition for the actual hierarchical paths, which may
change axis at every ternary level. Also, for fixed endpoint offsets
the rectangle bases sample translates of the block roots. A full-site
fourth moment does not directly give that same normalized moment on
such a sublattice. I leave the weighted holonomy term (S-b) open.

**Scope of §1.** The free-symbol check for the freshly constructed coarse
overlap concerns $\bar D$, a separate object from $D_c$. For $p=rn$,
$|n|=1$, the free symbol of the second note gives
$$
 \begin{aligned}
 S_0^2&=1+\tfrac14r^4(1-\textstyle\sum_i n_i^4)+O(r^6),\\
 s(p)^2&=\tfrac14r^2+r^4(\tfrac1{16}-\tfrac1{12}\textstyle\sum_i n_i^4)+O(r^6),\\
 r(t,n)&=2t[1-(\tfrac12-\tfrac23\textstyle\sum_i n_i^4)t^2+O(t^4)].
 \end{aligned}
$$
The spherical average of $\sum_i n_i^4$ is $4\cdot3/(4\cdot6)=1/2$.
The relative $t^2$ coefficient in the continuum radial volume is
$-4(1/2-1/3)=-2/3$. A grid lower bound from this expansion needs the grid
and higher-order errors smaller than the leading difference. At fixed
$N$ both thermal ranks vanish for sufficiently small positive $t$.
The [rectangle tail, (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/overlap_adjoint_20261205/overlap_rectangle_moments_dec13.md)
uses $\sigma=\beta^{-1-1/440}$, whereas the
[spectral window, §1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/overlap_adjoint_20261205/overlap_spectral_windows_dec13.md)
uses $1/[\beta(\log\beta)^2]$. An upper tail estimate with a defect
allows exceptional sites. It proves no lower bound on their frequency
or necessary weakening of the probability target in §1.4.

## Low-mode coercivity

**Lemmas 1–2 and Theorem A.** In this note $S=|H_0|$,
$-\Delta_U=2L$ and $W$ is thirty times the specified local maximum
adjoint plaquette chord. The [local gap and polar identity, (2)–(3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/overlap_adjoint_20261205/plaquette_low_mode_count.md)
give $L=2DSD^*+1-(S+\mathrm{chir}\,S\,\mathrm{chir})/2$.
Since $\Pi$ commutes with $D,D^*$ and chirality, cyclicity gives
$$
 \begin{aligned}
 \operatorname{Tr}\Pi(-\Delta_U)\Pi
 &=4\operatorname{Tr}SD^*D\Pi+2\operatorname{Tr}(1-S)\Pi\\
 &=4\operatorname{Tr}D^*D\Pi+2\operatorname{Tr}(1-S)G,\qquad
 G=(1-2D^*D)\Pi .
 \end{aligned}
$$
For $0<t\le 1/\sqrt2$, $0\le G\le\Pi$. By operator monotonicity
and $0\le W\le1/2$, $1-S\le1-\sqrt{1-W}\le(2-\sqrt2)W$.
Taking traces against $G$ justifies the estimate without commutation
of $S,W$ with $\Pi$. With $h$ the largest fundamental chord, $W\le60h$
gives $(240-120\sqrt2)h$. Use this exact constant or $71h$ in §§2.4
and 6. The printed $70.29h$ rounds downward.

**Proposition B.** For the [admitted flux family](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/overlap_adjoint_20261205/fixed_resolution_saturation.md)
and its [nonzero index](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/overlap_adjoint_20261205/in_range_thermal_zero_modes.md), the neutral
thermal block is free and invertible. In either charged block the
commutator and triangle inequalities give
$g\ge c(1-\sqrt{2g})$, $c=2\sin(2\pi/N^2)$. If $g<c$, this implies
$g\ge c(1-\sqrt{2c})$, and if $g\ge c$ the same conclusion is immediate.
Orthogonality combines the two sectors. Taking $t$ below the positive
spectrum and then to zero forces
$\delta_1(h_N)/h_N\ge 2\cos(\pi/N^2)(1-\sqrt{2c})$ along
$h_N=2\sin(\pi/N^2)$. This excludes a uniform quadratic error on all
admitted fields. The example alone says nothing about its probability.

**Proposition C.** Each pair has absolute path coefficients at most
two for $R_A$ and three for $R_B$. The endpoint translation bounds the
squared norm of each path difference by $\langle u,(W/30)^2u\rangle$.
Weighted Cauchy gives $\|Ru\|^2\le30^2\langle u,(W/30)^2u\rangle$
directly. The scalar remainder
$r^2/[2(1+\sqrt{1+r})^2]$ is at most $(3-2\sqrt2)r^2$ for $r\ge-1/2$.
The stated Young estimate for $R_A$ gives $3\eta/2$ and
$3/(900\eta)=1/(300\eta)$. Spin trace cancellation applies to a
spin-scalar projection only. To check the converse implicit in §2.5,
both $\|\mathrm{lap}_i u\|$ and $\|\mathrm{diff}_i u\|$ are bounded by
$\|(1-T_i)u\|$ by unitarity. Each of the three commutator forms per
pair is at most $2\|(1-T_i)u\|\|(1-T_j)u\|$ in modulus. The spin
matrices commute with the shifts and have norm one. Using $2ab\le a^2+b^2$
and counting each direction three times gives
$|\operatorname{Tr}\Pi R_B\Pi|\le9\operatorname{Tr}\Pi(-\Delta_U)\Pi$.
Thus the converse holds up to the stated $t^2k$ allowance.

**Proposition D.** On the rectangle event in (1), each face occurs at
most $4\cdot9^4$ times, there are six planes, and
$\operatorname{tr}\Pi(x,x)\le12$. For
$a\ge60\sqrt{(1+1/440)\log\beta/(c\beta)}$ the two unit-rectangle tail
terms sum to at most $2C\sigma/\beta$. Multiplying by $3600/a$ and
those multiplicities gives $24C_WCV\sigma/(a\beta)$ as claimed.
This controls the gradient contribution to $S_1$ in §6. It does not
bound the weighted loop term, identify $D_c$ with $\bar D$, or supply
the inverse moments and scalar normalization required at C14.

## Reviewer correction to Theorem 4 by the min–max principle

This is a deterministic alternative to the reverse rank bound. Use
exactly the spectral-step conventions above, $0<t<1$, $0<\delta<1/2$,
$a(t)=\sqrt{t^{-2}-1}$ and $S_1(t)=\operatorname{Tr}\Pi(1-P)\Pi$.
For invertible $D$,
$$
 \boxed{\displaystyle
 k(t)\le\operatorname{rank}\Pi_{\tau_{2\delta}}(D_c)
          +\frac{2S_1(t)}{\delta},\qquad
 \tau_{2\delta}\le\frac{\ell t}{1-2\delta}.}
$$
The bound needs no estimate on $\Gamma_t$. It controls the rank alone.

On $\operatorname{ran}\Pi$, remove the $b$ eigenvectors of $\Pi P\Pi$
with eigenvalue below $1-\delta$. Then $b\delta\le S_1(t)$.
Let $U$ be an isometry onto the retained space, $M=U^*PU$ and
$W_g=QUM^{-1/2}$. If this space is zero the bound is immediate.
Otherwise $1-\delta\le M\le1$, $W_g^*W_g=1$ and
$\Pi Q^*W_g=UM^{1/2}$ by spectral invariance under $\Pi P\Pi$.
For $J=(1-\Pi)Q^*W_g$ one has
$J^*J=W_g^*QQ^*W_g-M=1-M\le\delta$.
Because $\Pi=\mathbf1_{|K|\ge a(t)}$ reduces $K$,
$$
 W_g^*QKQ^*W_g
 =M^{1/2}U^*KUM^{1/2}+J^*KJ,\qquad
 \|J^*KJ\|\le\delta a(t).
$$
For each sign take the subspace where $\pm K\ge a(t)$ and intersect
it with $\operatorname{ran}U$. This loses at most $b$ dimensions per
sign inside $\operatorname{ran}\Pi$. Pull each intersection back by
$UM^{1/2}$. For every vector $z$ in that inverse image,
$$
 \begin{aligned}
 \langle W_g z,(\pm QKQ^*)W_g z\rangle
 &\ge a(t)\|UM^{1/2}z\|^2-\delta a(t)\|z\|^2\\
 &\ge(1-2\delta)a(t)\|z\|^2 .
 \end{aligned}
$$
Min–max for each sign gives at least $k(t)-2b$ eigenvalues in the two
disjoint closed tails combined. Converting by $D_c^{-1}$ proves the box.

**Detected kernels.** For $\ell\ge3$ the same box holds if
$\ker D\cap\ker Q=0$ with $D_c=A(1)/s_\ell$ in
[the terminal convention, §1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research/transport_bounds_20261216/terminal.md).
Let $\Pi_0$ be the kernel projection and $D^+$ the inverse on its
orthogonal complement extended by zero. As an auxiliary matrix limit set
$$
 K_R=-i[D^+-(1-\Pi_0)]+R\Pi_0,\qquad
 D_R=(1+iK_R)^{-1},\qquad R>0 .
$$
Here $K_R$ is Hermitian, $D_R\to D$ and $\Pi_t(D_R)=\Pi_t(D)$ once
$R\ge a(t)$. This changes no physical weight. Write
$x_\ell=(\ell s_\ell)^{-1}=2/(\ell+1)$,
$Y_R=D_R+x_\ell P(1-D_R)$. Then
$$
 \begin{aligned}
 (s_\ell D_{c,R})^{-1}
 &=1+x_\ell Q(1-D_R)D_R^{-1}Q^*,\\
 s_\ell D_{c,R}
 &=1-x_\ell Q(1-D_R)Y_R^{-1}Q^* .
 \end{aligned}
$$
Multiplication verifies the second line using
$D_R^{-1}-Y_R^{-1}=x_\ell D_R^{-1}P(1-D_R)Y_R^{-1}$.
The limit of $Y_R$ is
$(1-x_\ell P)(D+x_\ell P/(1-x_\ell))$. Its first factor is invertible.
A null vector $u$ of the second must satisfy
$\|Du\|^2+x_\ell\|Qu\|^2/(1-x_\ell)=0$ by taking the real part,
so the detection condition makes it zero. The same argument applies
to each invertible $D_R$. Hence $s_\ell D_{c,R}\to A(1)$. Continuity
of ordered singular values preserves the lower bound on the number at
or below the closed threshold in the limit. There is no assertion for
a kernel invisible to $Q$, nor any permission to drop its fine tags.
For $\ell=1$ the rank comparison is immediate with $D_c=D$.

Signed 16 December 2026 by OpenAI Codex GPT-6 /root/gabc, AI reviewer
and author of the min–max correction. The first remaining input for
this comparison is the weighted holonomy estimate (S-b). No C14 grade
increase is recommended on these two papers.
