# Both physical ends detect a nonflat AP quartet

[Issue 908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908), D01.2, adjoint overlap. Second local research increment, 26 December 2026 UTC. Operator Renko6626, analysis and checks by OpenAI Codex (GPT-6). All external relative paths here use the immutable input **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**. The [conventions and fitted law](README.md) and [losses in §4](physical_rows.md) in this directory use first increment **10d8740a2d055d249c8a78aadc6c14aeecd8c7bf**. This note does not use an unmerged result from another branch.

## 1. A high-moment obstruction and a restricted signed estimate

Keep the same massless fit at fixed $d=3^i$, $n=n_0d L^N=d/a$, $V=n^4$, $\beta=\beta_{\rm bare}$ and $g=2/\sqrt\beta$. Use the four antiperiodic spin signs, trivial center background, the original plaquette weights $W_\beta$ on all components, one adjoint Majorana and the actual shared auxiliary gauge history when present. In particular $\beta\asymp y=x_N\asymp\log n$ after delay. The only probability here is the resulting $p_0\,d\mu/\mathcal Z$ of the README. For separated tests take the following pairs of opposite Weyl rows, **including** their original powers and transports.

* $J$ uses the entire odd dictionary of [insertions (1)–(3)](../overlap_adjoint_20261205/overlap_division_insertions_dec24.md), after [inverse (6)](../overlap_adjoint_20261205/overlap_division_inverse_dec24.md). At each end use the twelve orientations of its input chirality.
* $S$ uses the original supercurrent orientation $\gamma^{\rho\sigma}\gamma_\mu$ of [clover §1](../overlap_adjoint_20261205/overlap_clover_current_dec23.md) as the reference, with that same inverse transport. Stack the four vector directions and the two corresponding output spins, keeping the opposite input chiralities at the two ends.
* $B$ uses all two spin and three color coordinates of each specified chirality in two distinct level-$s$ rows of [probe §1](../overlap_adjoint_20261205/overlap_spectrum_probe_dec25.md), at a common fixed $s$. Take $s$ large enough to have separated smoothing supports. The open color matrix transforms by the two adjoints and its norm is gauge invariant. Also use $B_{\rm path}$ as a label for contracting the color indices against the adjoint of one fixed path of level-$s$ links between the roots, leaving a two-by-two spin matrix. Below $T$ on a matrix alone always means ordinary transpose.

Choose any two nonzero, nonnegative smooth bumps supported in separate small balls inside a common physical lift for $J,S$. The balls have fixed positive separation, and diameter less than $d/16$. Use the two balls also to locate the two auxiliary tests if desired. Use the [four-sign prescription](../overlap_adjoint_20261205/overlap_ap_transfer_dec25.md) and [hierarchy §1, items 1–3](../overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md) for these formulas, with the [fitted target](../overlap_adjoint_20261205/overlap_fitted_calibration_dec25.md) of the README, throughout. In particular no thermal mass-response theorem is used.

For $L=J,S,B$ with ends $L_X,L_Y$, on invertible fields write
$$
 \mathcal A_L = L_X E_c K C^{-1} L_Y^T,\qquad K=D^{-1}-1,\qquad
 X_L=\|\mathcal A_L\|_{\rm op}
$$
at the least distinct height $c$ of $|D|$. Denote the spin matrix after the indicated contraction by $\mathcal A_{B_{\rm path}}$ and its norm by $X_{B_{\rm path}}$. Use $+$ input at $X$ and $-$ at $Y$. The matrix is in source order, with opposite sign in field order. Matrix assertions use fixed finite dimensions. The physical low coefficient inside the region below is $p_0\mathcal A_L$ whenever $c\le a\delta$ and is zero otherwise. At a kernel it is the undivided two-row coefficient, which vanishes there. We never use this convention to discard the higher saturation terms.

**Claim.** There is a gauge-invariant neighborhood $\mathcal T$ consisting of the gauge orbits of a fixed finite union of link balls of radius $\epsilon\pi/n$ in maximum fundamental chord. The centers are specified below. There are constants $\delta_0>0$ and $\epsilon>0$ independent of depth such that, at every sufficiently fine cutoff and all $0<\delta\le\delta_0$ simultaneously, for $X=X_J,X_S,X_B,X_{B_{\rm path}}$ or even their minimum, and $0\le m<6$,
$$
 \begin{split}
 \log\mathbb E_0[{\bf1}_{\mathcal T}{\bf1}_{0<c\le a\delta} X^m]
    &= -9 V\log n+\tfrac92 V\log(1+\beta)
                         +(6-m)\log\delta + O_{m,d,s,\epsilon}(V).
                                                               \tag{21}
 \end{split}
$$
Fix the other indicated tests and parameters in the constants. At $m=0$ take the indicator alone. For **every** $m\ge6$ the same restricted expectation is infinite. For one-end costs $\|L_iD^{-1}E_c\|_{\rm op}^2$ replace $m$ by $2m$ on the right and the critical order by three. These conclusions survive multiplication of a cost by any strictly positive finite cutoff-dependent constant as regards divergence. In particular a change to a logarithmic response unit cannot repair the divergent moments. The lower bounds apply to actual gauge integration, with no conditioning on a null set.

For $m=1$ this estimates an integral of the **absolute undivided** physical pair in vacuum units. The upper bound has a further gain for the signed current. Let $\chi$ equal one on the corresponding half-radius tubes, decrease linearly in distance to the union of the center orbits and vanish outside $\mathcal T$. Then for $L=J,S$,
$$
 \left\|\mathcal Z^{-1}\int\chi\,{\bf1}_{c\le a\delta}\,
                         p_0\mathcal A_L\,d\mu\right\|_{\rm op}
 \le \exp\{-9V\log n+\tfrac92 V\log(1+\beta)+O_{d,\epsilon}(V)\}
                                           \delta^6 .            \tag{22}
$$
The same signed estimate holds with $\mathcal A_{B_{\rm path}}$ and an additional scalar spectator of modulus at most one depending only on the level-$s$ gauge array through gauge-invariant data. The absolute estimate (21) holds also with this taper. The extra signed power uses the local oddness of the propagating block, after changing the **actual gauge integration variables**. There is no uniform angular gain asserted for spectators with unrestricted microscopic dependence.

This rules out procedures requiring a sixth absolute vacuum moment of the divided low pair or a third such moment of the one-end square, even at fixed physical separation. For the current it also rules out a pointwise identity converting its full low projection into $O(c^\eta)$ with any $\eta>0$ and finite cutoff-dependent constant. Some individual entries must detect the pole, without a claim about every specified spin component. The small prefactor in (21) makes the restricted first moment harmless. It gives no positive lower bound surviving the continuum limit. In particular neither (21) nor (22) resolves the complementary region in [physical rows §4](physical_rows.md).

**Provenance.** The thermal [quartet seed](../overlap_adjoint_20261205/nonabelian_constant_quartet_seed.md), [transfer](../overlap_adjoint_20261205/smooth_transverse_quartet_transfer.md), [holonomy shift](../overlap_adjoint_20261205/constant_holonomy_quartet_shift.md), [tube probability](../overlap_adjoint_20261205/nonabelian_quartet_tube_probability.md), [source moments](../overlap_adjoint_20261205/thermal_resonance_source_moments.md) and [rough energy](../overlap_adjoint_20261205/thermal_resonance_rough_energy.md) already develop transverse quartets, Haar volume and the sixth-moment obstruction for other spin and test data. In particular the exponent six itself is old. The [flat AP example](toron.md) has identically zero clover. Here we need a curved four-sign realization, a nonzero projection **after** the fitted odd mixing even on the gamma reference, and both actual history-dependent auxiliary ends on the same event. Sections 2–6 prove these facts and the associated signed estimate directly.

## 2. A four-sign seed and an exact finite quartet

Write $t=\pi/n$, distinct from the stencil units $t_j$ below. First take $u_0=(1,1,1,1)/2$ and $p=2tu_0$. Later use two more $u_0$ obtained by flipping any two signs, choosing three distinct lines in all. Both $p$ and $-p$ are actual AP modes. Complete $u_0$ by a real orthonormal triple $u_1,u_2,u_3$ so that in paired chiral bases the lower-left Clifford blocks are
$$
       \gamma(u_0)_{-+}=1,\qquad \gamma(u_j)_{-+}=i\sigma_j .
$$
Choose the frame with $\det[u_0,u_1,u_2,u_3]=-1$ in the lab order of the [donor matrices](../overlap_adjoint_20261205/verify_overlap.py) so the product in lab order has positive chirality first. Indeed use the first unitary to identify the two spin spaces. The other three become anticommuting skew unitaries, hence a Pauli triple after choosing the orientation and common spin basis. In these coordinates the spin antiunitary is $i\sigma_2$ times conjugation on each space, up to a common phase. Varying the triple uses the common $SU(2)$ rotation on the two spin spaces. These are real linear combinations in the link potential and the six clover components. No lattice rotation through an arbitrary angle is needed.

Use fundamental $T_j=-i\sigma_j/2$, real unit color vectors $\mathbf e_j$ and Hermitian $L_j=i\,{\rm ad}_{T_j}$ on the complexified three colors. Let
$$
 \begin{aligned}
 A &= -r u_0\mathbf e_3^T +(b+e)u_1\mathbf e_1^T
                    +(b-e)u_2\mathbf e_2^T + z u_3\mathbf e_3^T,\\
 U_\mu &=\exp(-t A_{\mu j} T_j).
 \end{aligned}                                                     \tag{23}
$$
Use summation over color in the exponential. Fix $b>0$ sufficiently small, then $e>0$ sufficiently small depending on $b$. The forward adjoint transporter is $\exp(it A_{\mu j}L_j)$. For the [original Wilson and half symbols](../overlap_adjoint_20261205/overlap_division_bonds_dec24.md), write $X=\Gamma H$ and
$$
 D=\tfrac12(1+X(X^\dagger X)^{-1/2}),\quad
 Q=\frac{D-D^\dagger}{it},\qquad
 Q^2=\frac4{t^2}|D|^2(1-|D|^2).
$$
$Q$ is self-adjoint and anticommutes with $\Gamma$ and with the spin antiunitary. Only use it on the small-$|D|$ cluster, since it can also vanish at height one. At $p$,
$$
 \begin{aligned}
 X(p)&=-1+it\sum_\mu \gamma_\mu(2u_{0,\mu}+A_{\mu j}L_j)+O(t^2),\\
 Q(p)_{-+}&=W+O(t),\\
 W&=2-rL_3+i\big((b+e)\sigma_1 L_1+
                             (b-e)\sigma_2 L_2+z\sigma_3 L_3\big).
 \end{aligned}
$$
Tensor identities are implicit. These expansions follow by the two signed hops and $X^\dagger X=1+O(t^2)$, with parameter derivatives by analyticity in this fixed block.

Let $c_+=(1,i,0)^T/\sqrt2$, $c_0=\mathbf e_3$, $c_-=\overline{c_+}$. In the triples $(\uparrow c_+,\downarrow c_0,\uparrow c_-)$ and $(\downarrow c_+,\uparrow c_0,\downarrow c_-)$ the two diagonal blocks of $W$ are
$$
 M_1=\begin{pmatrix}
 2-r+iz&-i\sqrt2 e&0\\
 -i\sqrt2 e&2&i\sqrt2 b\\
 0&i\sqrt2 b&2+r-iz
 \end{pmatrix},\qquad M_2=M_1(b\leftrightarrow e,\ z\mapsto-z).
$$
At $z=0$ set
$$
 v=\frac{\sqrt2e}{2+2b^2/(2+r)},\qquad
 w=\frac{\sqrt2 b v}{2+r},\qquad r=2+\sqrt2 e v .
$$
The last equation has a real analytic solution near $r=2,e=0$ by its unit implicit derivative. The right and left null vectors in the first triple are $R=(1,iv,w)^T$ and $S_*=(1,-iv,w)^T$. Its bottom two-by-two minor is invertible, and the other triple has determinant $8b^2$ at $e=0$. Thus this is a simple Weyl zero. The two real derivatives of its scalar Schur complement are
$$
       S_*^\dagger(\partial_r W,\partial_z W) R
                            =(-1+w^2,\ i(1-w^2)).                 \tag{24}
$$
Here the first coordinates are fixed at one. The fixed complementary five-by-five block stays invertible for the exact $Q(p)_{-+}$ at small $t$. Its Schur complement extends analytically through $t=0$, and (24) tunes exact real $r_t=r+O(t),z_t=O(t)$ to zero. The right and left vectors change by $O(t)$. All heights at $p$ are $O(t)$, so this is a zero of $D$ itself. The antiunitary gives the partner at $-p$.

At $b=e=z=0,r=2$ the three effective momenta at $k$ are $k,k-p,k+p$. The free height is comparable to distance from zero on the momentum torus. This follows from the linear zero, the positive Wilson scalar at all other corners and compactness. Except for the two specified modes all heights are thus at least a fixed multiple of $t$. The perturbation in $D$ to (23) after tuning is $O(bt)$ by the uniform Wilson gap and finite-range hopping bound of [AP regulator §1](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md). Choose $b$ small first. On the two exceptional modes use the nonzero singular values of $W$ on the complements. Consequently the exact center $U^\circ$ has kernel dimensions $(2,2)$ with **fifth** singular value $\ge\kappa_0t$ for some fixed $\kappa_0>0$.

## 3. Transverse variables in a full link neighborhood

Augment $A(x)$ in (23) by the periodic forward-link perturbation
$$
        u_3\mathbf e_1^T(\alpha\cos(2p\cdot x)+\nu\sin(2p\cdot x)).
$$
Use four parameters $\theta=(r-r_t,z-z_t,\alpha,\nu)$, writing $U(\theta)$ for the resulting links. For any raw links $G$ near the center vary them by
$$
             G(\theta)_l=G_l(U^\circ_l)^{-1}U_l(\theta).           \tag{25}
$$
This preserves product Haar for each $\theta$.

Take the rank-four spectral projection $P$ by a circle of radius $\kappa_0t/2$ about zero for the Hermitian $\Gamma D$. As $(\Gamma D)^2=|D|^2$, it commutes with chirality and with the antiunitary. From the center bases use polar identification $PP^\circ(P^\circ PP^\circ)^{-1/2}$ on the initial cluster. In each chirality choose the normalized $p$ vector and its antiunitary partner, in that order. In these frames the lower-left block of the compressed $Q$ has form
$$
        M=\begin{pmatrix}q&h\\ \bar h&-\bar q\end{pmatrix},
 \qquad \xi=(\Re q,\Im q,\Re h,\Im h),\qquad \rho=|\xi|.
                                                                    \tag{26}
$$
The sign follows from anticommutation with the antiunitary. Since $M^\dagger M=\rho^2 1$, the whole quartet has a single height $c$, with
$$
        2c\sqrt{1-c^2}=t\rho,\qquad
        K P=\frac{2(1-c^2)}{it}\,\frac{Q P}{\rho^2}\quad(\rho>0).
                                                                    \tag{27}
$$
The last identity follows from $D+D^\dagger=2|D|^2$. In particular the middle unitary after factoring $\sqrt{1-c^2}/c$ depends linearly on the unit direction $\xi/\rho$, up to a fixed phase.

At the center the frame derivatives do not contribute since $QP=0$. The derivative on $q$ is (24) divided by the two vector norms up to $O(t)$. The constants do not couple the two momenta. The two oscillatory perturbations have zero diagonal and give, before the same normalization,
$$
   h'=\tfrac12(\alpha-i\nu)\,
     S_*^\dagger (i\sigma_3\otimes L_1)(i\sigma_2\otimes1)\bar R
         +O(t)(|\alpha|+|\nu|)
       =\tfrac12(\alpha-i\nu)\sqrt2 v(w-1)+O(t)(|\alpha|+|\nu|).
                                                                    \tag{28}
$$
Indeed $2p$ and $4p$ have zero exponential average. In the $(-p)\to p$ matrix element the shifts of the exponential and the backward link change their leading factors by $O(t)$. The two Wilson hops differentiate to $it\gamma_\mu\,\delta A_{\mu j}L_j$ to first order, a skew term including the reverse matrix element. In differentiating $X^\dagger X$ between these modes the order-$t$ terms therefore cancel. The derivative of its inverse square root between them is $O(t^2)$ by the resolvent formula since the unperturbed matrix is Fourier diagonal. This proves (28) for the half overlap. The real four-dimensional derivative has least singular value bounded away from zero, with $b,e$ now fixed.

Here and below small radii can be chosen uniform in the finite set of frames used in §4. On the enlarged raw ball of radius $C_0\epsilon t$ about $U^\circ$, variation of $D$ is $O(C_0\epsilon t)$. Its first and second (25) derivatives are $O(t),O(t^2)$ by bounded degree of each hop, the gap and the inverse-square-root calculus. Dividing $\Gamma D$ by $t$, its resolvent on the fixed scaled circle, its first two derivatives and their changes under a further link displacement $h_0t$ are bounded by constants and $O(h_0)$ respectively. For the latter use the differentiated hoppings and the resolvent identity. The same holds for $P$ and $(\Gamma D/t)P$ by integrating the resolvent and its product by the contour variable. Thus the compressed $Q$ has these bounds **without** paying the full $O(1/t)$ norm. The polar frames have the same regularity since the projections differ by $O(C_0\epsilon)$.

Choose $\epsilon$ small depending on the fixed enlargement $C_0$ and the least derivative bound. On a convex parameter ball of radius $R\ll\epsilon$ the derivative of $\theta\mapsto\xi(G(\theta))$ differs from its center invertible matrix by less than a quarter of its least singular value. This gives a one-to-one map with Jacobian bounded above and below. For a starting ball of smaller radius $\epsilon't$, $\epsilon'\ll R$, the image contains a fixed ball about zero. Indeed solving by the center linear inverse gives a contraction of the closed parameter ball into itself, since the initial offset is $O(\epsilon')$. Throughout it the translated fields stay inside the half-radius tube for these starting points. This also proves the assertions with a smaller fixed $\delta_0$ so that the entire $c\le a\delta_0$ radial ball is covered there, and the next height is outside the window on every enlarged ball.

## 4. The fitted current, including its gamma orientation

Write $H_\pm(f)$ for the raw matrix from the specified Weyl field into the six planes times two spin slots, at smearing $f$. Its entries are the coefficients of
$$
      \frac{\sqrt a}{g}\sum_x f(ax) F_{\mu\nu}(x)\cdot\lambda_\sigma(x),
  \qquad F_{\mu\nu}=\tfrac18\sum_{\text{four leaves}}
                                       (U_\square-U_\square^{-1}).
$$
For constant links (23), every cyclically rooted leaf gives the same quadratic commutator. In particular
$$
  F_{01}^{u}=-t^2 r(b+e)T_2+O(t^3),\quad
  F_{02}^{u}= t^2 r(b-e)T_1+O(t^3),\quad
  F_{12}^{u}= t^2(b^2-e^2)T_3+O(t^3)
$$
at $U^\circ$, where the superscript denotes projection onto the indicated $u_i\wedge u_j$. Others are $O(t^3)$ by $z_t=O(t)$. The $p$ wave is $n^{-2}e^{ip\cdot x}$ times its unit spin-color vector. Its average $n^{-4}\sum_x f(ax)e^{ip\cdot x}$ tends to $d^{-4}\int f(x)e^{2\pi i u_0\cdot x/d}\,dx$, nonzero by the support choice. At plane $01$ the $\mathbf e_2$ contraction of either $R$ or $S_*$ is $i(1-w)\uparrow/\sqrt2$ before normalization. The negative momentum partner is orthogonal in spin for this real plane and profile. Thus on its two-dimensional chirality cluster the raw matrix has **both** singular values comparable to
$$
                  (\sqrt a/g)n^2 t^2=\pi^2\sqrt a/g.               \tag{29}
$$

### A rough-field estimate for the clover projection

This lower bound needs an error of relative size $O(\epsilon)$, including on nonsmooth link perturbations. The crude pointwise error in $F$ is only $O(\epsilon t)$. Let $\psi^\circ$ be a unit cluster vector and $\psi$ its polar identification. With $\nabla$ the ordinary signed AP difference,
$$
 \|\psi-\psi^\circ\|_2\le C\epsilon,\quad
 \|\nabla\psi\|_2\le Ct,\quad
 \|\nabla(\psi-\psi^\circ)\|_2\le C\epsilon t.                     \tag{30}
$$
Indeed $\|\nabla\phi\|_2\le C\|D(1)\phi\|_2$ by the free symbol. Use $\|D-D(1)\|\le Ct$, $\|D\psi\|\le C\epsilon t$ and $\|D-D^\circ\|\le C\epsilon t$ on the two differences. Constants here may depend on the fixed enlargement.

Logarithms in (23) change $A^\circ$ to $A^\circ+E(x)$ with $\|E\|_\infty\le C\epsilon$. Taylor expansion of the bounded four-leaf stencil gives
$$
                  F-F^\circ=t\mathcal L E+O(\epsilon t^2),
$$
where $\mathcal L$ is the constant-coefficient linearized curl including its sign. It annihilates every constant potential, hence each component is a finite sum of fixed differences of link coordinates. Summing these differences against $f\psi$ transfers them to the test times spinor. Use a lift avoiding the cuts on the fixed support and
$\|\nabla(f\psi)\|_1\le C n^2(t+a)\le C_d n^2t$ by (30). Consequently
$$
 \left|\sum_x f(ax)\big(F(x)\psi(x)-F^\circ\psi^\circ(x)\big)\right|
               \le C_d\epsilon n^2t^2.                             \tag{31}
$$
The remainder and $F^\circ(\psi-\psi^\circ)$ use the counting $\ell^2$ bound directly. This proves stability of (29). It is the gauge-dependent derivative in the original clover that gives the second factor $t$. No plaquette smoothness on top of the link ball has been imposed. The same estimates apply to every direction of the cluster and to each plane. For the Lipschitz bound needed in §6 even polynomial losses in $n$ suffice and follow directly by differentiating the finite stencils.

### Passing through the actual inverse and the original supercurrent

Let $A_\pm$ be the two charge blocks of the matrix on input orientations
$$
          L^{-7N/2}\frac{t_0 g}{t_N(2/\sqrt{x_*})}\, C_{N,0}
$$
from [inverse (1),(2),(6)](../overlap_adjoint_20261205/overlap_division_inverse_dec24.md), including the original stencil units. Here $L$ in the formula is the radix, and $C_{N,0}$ is the ordered product there. The full transported stack is $A_\pm^T H_\pm$. Charge preservation and the twelve directions per chirality are those of [insertions §2](../overlap_adjoint_20261205/overlap_division_insertions_dec24.md). On the fixed fitted family the singular values of $A_\pm$ lie between $n^{-C}$ and $n^C$ after delay. Indeed each step and its inverse are bounded at fixed radix by inverse (2), there are $O(\log n)$ steps, and the displayed units and their inverses have at most polynomial growth by [trajectory §§2–3](../overlap_adjoint_20261205/overlap_occupied_trajectory_dec24.md) and [separation (1)](../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md). We need no lower estimate on individual entries.

The gamma stack is $G_\pm A_\pm^T H_\pm$, where $G_\pm$ stacks the maps $v_{\mu\nu}\mapsto\sum_{\mu<\nu}\gamma^{\mu\nu}\gamma_j v_{\mu\nu}$ over $j$. Each $G_\pm$ has complex rank six. In the chiral representation of §2 the six plane matrices on the output spin span the three traceless Pauli matrices. The four matrices $\gamma_j$ between spin spaces form a basis of all two-by-two matrices. If $\sum_{k=1}^3 \sigma_k M v_k=0$ for every such $M$, take $M$ with just one nonzero column and vary that column. Linear independence of the three Pauli matrices gives all $v_k=0$. This proves the rank. The six nonzero singular values after the inverse are at least $n^{-C}$ by multiplying on the right by an invertible matrix with this lower bound. Thus we can first project orthogonally off the six-dimensional kernel in the raw reading space and charge a polynomial factor **after** that projection.

Here is why both projected ends can be made large on common centers even if the inverses vary with depth. In the $e\to0$ limit of the leading small-$t$ formula, the selected $p$ column at either chirality is, up to nonzero factors in (29), proportional to
$$
                  u_0\wedge(u_1+i u_2)\otimes\uparrow .            \tag{32}
$$
Indeed $T_3$ misses $c_+$ and the two electric components give the ratio $i$. This is continuity of the explicit selected vectors, without using a simple kernel at $e=0$. For fixed $u_0$ the span over rotations of the triple is a four-dimensional subspace $D_\pm(u_0)$. In electric coordinates the Pauli contraction $\sum_{j=1}^3 \sigma_j v_j$ annihilates (32) and its simultaneous rotations. It has rank two. Four independent vectors in the kernel are obtained from the identity, $i\sigma_1$ and $(1\pm i\sigma_2)/\sqrt2$ acting by conjugation on $\sigma_1+i\sigma_2$ and on the spinor by their defining action. Equivalently the four cubics of the associated spinors span the symmetric cube. The direct rank check is in [the symbolic test](check_quartet.py).

For distinct chosen lines $u_0,u_0'$ the two electric plane spans intersect in the single complex line of $u_0\wedge u_0'$. The Pauli contraction is injective on this plane direction times spin since its perpendicular coefficient is real and nonzero. Thus $D_\pm(u_0)$ and $D_\pm(u_0')$ intersect trivially. A six-plane can contain at most one of the three four-spaces. Given **any** two six-dimensional kernels, choose one of the three lines for which neither space is contained in its respective kernel. For that line the two continuous projected norms in (32) are simultaneously positive at some common rotation. Indeed each squared norm is real analytic and nonzero somewhere on connected $SU(2)$, so its nonzero set is open dense. On the compact product of the two Grassmannians these positive conditions at fixed frames give a finite open subcover. The maximum over those finitely many frames of the smaller projected norm has a strictly positive minimum.

Fix this finite list of frames first, then choose $e>0$ small, $t$ small and $\epsilon$ small in that order. By (31) and continuity of the center formulas at least one frame at each depth gives both lower bounds, on its **whole** enlarged ball, for the projected raw columns, by a fixed positive multiple of (29). The finite union in §1 uses all these centers. This argument avoids assuming a common limiting orientation, or amplifying a small relative error by an uncontrolled condition number. It treats the original gamma reference separately from the full dictionary.

### Two ends and the directional factor

In orthonormal cluster frames $P_\pm$ (here matrices of columns), $C^{-1}\bar P_-=P_- U_-$ for a unitary $U_-$ constant in the paired bases. This is the same antiunitary pairing, since $C=-J_{\rm spin}\Gamma$. The two-row restriction therefore factors through $L_X P_+$ and $(L_Y P_-)^T$ with middle matrix $\sqrt{1-c^2}/c$ times a phase times $M^\dagger U_-/\rho$. For $J$ both outside matrices are injective on the column side before transposition, with lower bounds (29) times $n^{-C}$. Thus $n^{-C}/\rho\le X_J\le n^C/\rho$ for all directions.

For $S$ apply the two orthogonal projections just proved before charging the two singular-value factors. Normalize the raw end maps by (29). On the chosen frame they have upper bounded norms and each projected map has norm bounded below. For any two such matrices $A,B$, some direction gives $\|A M^\dagger U_- B^T\|$ bounded below at $\rho=1$. For a direct finite check choose a unit left output test on $A$ attaining its norm and a unit right input test on $U_- B^T$ attaining its norm. Write the resulting row as $(x,y)$ and the column as $(r,s)^T$. For $M_i$ at the four coordinate axes of $\xi$,
$$
 \sum_{i=1}^4 |(x,y) M_i^\dagger (r,s)^T|^2
       = |xr-ys|^2+|xr+ys|^2+|xs+yr|^2+|xs-yr|^2
       =2\|A\|^2\|B\|^2 .
$$
Some axis therefore gives a norm at least $\|A\|\|B\|/\sqrt2$. The directional map is uniformly Lipschitz, so the bound persists on a cap of fixed positive angular area. Choose it at the center using the indicated projections for that depth, then use (31) for all nearby fields, reducing $\epsilon$ once. It follows that $X_S\le n^C/\rho$ everywhere and $X_S\ge n^{-C}/\rho$ on this cap in the selected chart. No direction-dependent change of physical coefficients is used.

## 5. Two actual auxiliary ends on the same fields

Use [variation §§2–3](../overlap_adjoint_20261205/overlap_division_variation_dec24.md), [stationary §1](../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md), [repair (1)–(3)](../overlap_adjoint_20261205/overlap_occupied_repair_dec24.md) and [integrand §1](../overlap_adjoint_20261205/overlap_occupied_integrand_dec24.md). With $M_s=L^{N-s}$ the width here, put
$$
 B_s=Z_w^{1/2}M_s^{-1/2}\widehat B_s,\qquad
 Z_w=\exp\left(\sum_{s\le j<N}z_j\right),\qquad
 \widehat B_s=(\sqrt L S_s)\cdots(\sqrt L S_{N-1}).
$$
The waves and their inverses grow at most subpolynomially in $n$ by [trajectory](../overlap_adjoint_20261205/overlap_occupied_trajectory_dec24.md) and [AP raw (3)](../overlap_adjoint_20261205/overlap_ap_raw_dec25.md). Each parenthesis contracts counting $\ell^2$. Its positive envelope has row sum $L^2$ and column sum $L^{-2}$ by the fourfold probability box, since one box already uniformizes the residue classes. Spin signs and adjoint transports have norm one. This handles all draws for the upper bound.

In the raw gauge impose only the following extra event on the sampled coarse arrays. For $s\le j<N$ require every link at level $j$ to be within
$$
             h_j=h_* (N-j)^{-2}(1+x_j)^{-1/2}
$$
of the identity. At $j=N$ the raw links are within $h_N=Ct$ of the identity already. Choose $h_*$ small at fixed radix and $s,d$, and then take $n$ large. Repairs are inactive and every admissible raw tree discrepancy is below the clipping threshold. Indeed the paths in each such comparison have bounded length at fixed radix, and the replicas differ from identity by at most $h_j$ on crossings. Thus the actual column uses the fine paths with no clipping modification. The one-step normalized map differs from its identity-link version by $\le C_L h_{j+1}$ in operator norm by the same Schur estimate applied to the path difference. Telescoping contractions costs $\le C_L(h_*+t)$.

At identity links the signed map on the normalized AP plane wave at $p$ gives at any fixed output root a unit phase times the same spin-color vector multiplied by
$$
              n_s^{-2}\left(\frac{\sin(M_s t/2)}
                                      {M_s\sin(t/2)}\right)^{16},
                  \qquad n_s=n/M_s .                              \tag{33}
$$
There are four directions and four centered boxes, and the uniform centered radix expansions compose across levels. Negative momentum has the conjugate multiplier, including all signs across the cuts. The two output spin-color vectors at a root are orthogonal by the antiunitary square $-1$. The magnitude in (33) has a positive lower bound at fixed $s,d$. First choose $h_*$ and $\epsilon$ sufficiently small compared to this constant, using the $O(\epsilon)$ polar frame error of §3, then delay. Both singular values at **each** tested root are now bounded below by $c_{s,d}\sqrt{a Z_w}$ for $B_s$, since $M_s^{-1/2}=\sqrt{a/a_s}$. This holds simultaneously at both ends, regardless of the direction in (26). It yields $X_B\ge n^{-C}/\rho$ on this event and $X_B\le n^C/\rho$ always on the tube. Multiplying the two ends by the fixed $a_s^{-3/2}$ field factors would only change constants.

For clarity the event just used has conditional probability at least $\exp(-C_{s,d}V)$ uniformly over the raw starting fields in these balls. The exact kernel is the one of [November §7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02), [conditional (1)](../overlap_adjoint_20261205/overlap_division_conditional_dec25.md) and [density §3](../overlap_adjoint_20261205/overlap_mixed_density_dec25.md). For given actual predictor choices the bond law has density proportional to
$\exp[-\beta_{j+1}\kappa\,s(U Q^{-1})]$ with $s(W)=1-\operatorname{Tr}(W)/2$, $\kappa$ here the fixed noise stiffness. On weak input links the local predictor has distance at most $C_L h_{j+1}$ from identity. Use the comparison of the minimizing objective with the axial transports in the proof of [repair (3)](../overlap_adjoint_20261205/overlap_occupied_repair_dec24.md). The bounded tree and axial products are within $C_L h_{j+1}$ of identity. All allowed local trees and weak alternatives use a bounded window. The Haar normalizer is at most $C_L(1+\beta_{j+1})^{-3/2}$ by integrating in angle with the $\sin^2$ density. On the desired link ball the exponent costs at most $C_L\beta_{j+1}(h_j+h_{j+1})^2\le C_L$ since $\beta_{j+1}\asymp x_{j+1}$ and $\beta_Nt^2$ is bounded. Thus each bond pays at most the inverse of a probability $c_L h_*^3 (N-j)^{-6}$, uniformly over choices. Use the product conditional law and then integrate the normalized choices and repair tags once. With $V_j=V L^{-4(N-j)}$, the sum of $4V_j(1+\log(N-j))$ is $O_L(V)$. This proves the probability claim. Under an arbitrary site gauge the conditional law pushes forward with the root gauges. Hence for the norm lower bound we may use the event in any one representative. The event itself need not be gauge invariant.

### Closing the color indices

Let $T$ denote the adjoint path transport from $Y$ to $X$ at level $s$, with the fixed spin winding sign included if the lift crosses a seam. In the weak event the color part is within $C_{s,d}h_*$ of identity. For each spin entry pair the color contraction is $\sum_{i,j}T_{ij}(\mathcal A_B)_{ij}$ in real color bases. Take the leading $e\to0$ center columns in §4 and the zero-link multiplier of (33) in each root. The two normalized output columns are unit phases times $\uparrow c_+$ and $\downarrow c_-$, up to fixed signs. The bilinear color dot products within one sign vanish, while $c_+^Tc_-=1$. Thus the trace retains exactly the two off-diagonal entries of $M^\dagger U_-$ in these column labels. Each has magnitude $|q|$ since $U_-$ interchanges the labels. The phases at the separate roots have modulus one. The resulting spin matrix has norm $|q|/\rho$ after the common multipliers and inverse height factor are removed.

Every cap used for $S$ contains a smaller cap of uniformly positive area with $|q|/\rho$ bounded below, since the initial radius is fixed and the zero set on the unit sphere is a proper great circle. After fixing this bound one can shrink $e,h_*,\epsilon$ and delay as above. More explicitly, take the uniform lower bound of the Grassmannian argument at $e=0$, reserve half of it in the estimates and take a cap radius using those limiting upper and lower bounds. The smaller cap and its threshold are then independent of $e$. Errors in each normalized column are $O_{s,d}(e+t+h_*+\epsilon)$ by the same contraction and projection estimates. The contraction against the actual path still detects the pole on that smaller cap. Its upper bound follows from bounded color dimension. This proves the simultaneous lower comparison also for this fixed gauge-invariant contraction.

## 6. Normalized integration and the signed extra power

First keep the original shifted gauge density and the hard vacuum. For the whole enlarged raw ball and its orbit,
$$
 \begin{split}
 e^{-C V}&\le e^{-6\beta V}\prod_{\square}W_\beta(U_\square)\le 1,\\
 p_0&=c^2 p_{\rm hard},\qquad e^{-C V}\le p_{\rm hard}\le1 .
 \end{split}                                                       \tag{34}
$$
Indeed the plaquette chord is $O(t)$ and $\beta t^2=O(1)$. The real convolution collar is bounded below by a positive constant here by [normalization](../overlap_adjoint_20261205/quantitative_normalization.md). For the hard product use the square root of the product of the remaining singular values. At identity the whole product with this exponent is at least $2^{-12V}$ by [AP regulator §1](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md). Comparing ordered heights with additive error $Ct$, all free heights above $2Ct$ retain at least half their value. There are only boundedly many others by the free symbol, and from the fifth onward they retain at least $\kappa_0 t/2$. This proves (34) including its continuous hard-factor interpretation at $c=0$. The two powers of $c$ are essential for a single Majorana. For the denominator,
$$
       \log(e^{-6\beta V}\mathcal Z)
                =-\tfrac92 V\log(1+\beta)+O(V)                     \tag{35}
$$
by [massless pressure (1)](../overlap_adjoint_20261205/massless_vacuum_pressure.md) at radius $2^{-22}/\sqrt{1+\beta}$ and its four-sign free anchor in AP regulator §1. The upper-bound surface term $O(n^3\log(1+\beta))$ fits in $O(V)$ on this fit. The extra history kernels integrate to one.

For the upper bound cover the site gauge group by a product net of mesh $\epsilon t$ with at most $(C_\epsilon n)^{3V}$ points, using the round three-sphere. These fixed transformations enlarge each raw link ball to radius $3\epsilon t$. After integrating histories, the norms and gauge weights are invariant. In each such chart, average the integral by (25) over the parameter ball with a fixed bounded probability density. Starting fields contributing to this integral are in a further enlarged raw ball, of Haar measure $\le(C_\epsilon/n)^{12V}$ by the $4V$ links. Choose $C_0$ in §3 large enough for these fixed enlargements. For each starting field change the four parameters to $\xi$ there. By (27) the radial upper limit $c\le a\delta$ is
$$
               \rho_\delta=\frac{2a\delta}{t}\sqrt{1-a^2\delta^2}
                                  \asymp_d\delta .
$$
Use (34), the bounds on the physical matrices and the bounded Jacobian. Up to polynomial factors in $n$, the remaining integral is bounded by
$$
                     \int_0^{\rho_\delta}\rho^{3+2-m}\,d\rho .      \tag{36}
$$
The 3 is the angular Jacobian exponent. Any fixed polynomial loss is absorbed by $\exp(C_m V)$.

For the lower bound take the selected center of §4. Fix a spanning tree of $V-1$ oriented links to its **center values** by site gauges, fixing the gauge at the initial vertex to one. The remaining $3V+1$ links have independent Haar measure before weighting, by successive tree elimination and bi-invariance. Start those links in the smaller balls of radius $\epsilon't$ around the center. Their total volume is at least $(c_{\epsilon'}/n)^{9V+3}$. To average (25) on the tree slice, apply the translation on every link, then restore the prescribed tree values by site gauges. For each fixed $\theta$ these restoring gauges depend only on the translated tree, hence on $\theta$ alone. The map preserves product Haar on the other links. Gauge invariance after integrating histories allows evaluation in the translated raw gauge **before** restoration. The image in §3 covers the entire radial ball and the cap of §4. Restrict histories as in §5, paying at most $\exp(CV)$. Now (36) is also a lower bound up to $\exp(-C_m V)$, retaining a fixed angular fraction. These comparisons apply by Tonelli also at and beyond the critical order. At each end the norm of the restricted inverse is exactly the norm of the projected row divided by $c$. This gives the corresponding one-end assertion. Combining (34)–(36) proves (21), with the extra $3\log n$ in the tree lower cost absorbed into $O(V)$. The fixed scalar example of a required finite sixth moment can also be read entrywise. If all finitely many entries had finite sixth moments, the matrix norm would as well. Some same choice of indices must recur on an infinite subsequence.

### The extra signed power

For (22) integrate out all unused histories first. Localize the taper $\chi$ to the same finitely many net charts without differentiating a hard chart boundary. Use a separated net in each site copy, bumps one on radius $3\epsilon t$ and zero by $4\epsilon t$ of each transformed center, linear in between. Multiply each bump by $\chi$ and divide by the maximum of one and the sum of the bumps. The sum of these weights equals $\chi$. The multiplicity near any field is at most $C^V n^3$ per center, even allowing a further fixed radius enlargement. Indeed choose the root net point freely. Given the gauge at one vertex, the link condition along a tree edge constrains the next gauge to a ball of radius $C\epsilon t$, containing at most $C'$ net points by packing. This proves the claimed count along the tree. Each bump and $\chi$ are $C/(\epsilon t)$-Lipschitz in maximum chord, using distance to the compact center orbits for $\chi$. The partition weights have Lipschitz constants $\le e^{C V}$ in the four translation variables by this local count and (25). In particular the net cost $(C n)^{3V}$ is paid only once.

Work in a fixed chart after its constant site transformation. Average (25) with a smooth parameter density supported strictly inside the parameter ball. Use (26) as variables for each starting field. After (27) the undivided integrand depends on the small block through
$$
                    c^2 K P=-\frac{it}{2}\,QP .                   \tag{37}
$$
Its frame matrix is **linear** in $\xi$, with no division. All other factors, including the hard Pfaffian, the current matrices in the moving frames, shifted gauge weight, chart weight, density and inverse Jacobian, have bounds and Lipschitz constants $\le e^{C V}$ in $\xi$. To check the hard factor explicitly,
$$
       p_{\rm hard}=\det\big(D^\dagger D(1-P)+P\big)^{1/4}.
$$
The matrix is positive with inverse norm $O(t^{-2})$, and the derivative of the log determinant costs at most its dimension times that norm times a bounded derivative. The factor itself is at most one. On these balls the real collar is smooth and bounded below, and differentiation of the shifted density costs at most $C V(1+\beta)$ by (34). For the currents use the finite clover sums, polynomial inverse bounds and §3. For the Jacobian use the uniform second derivative there. The smooth translation density gives a uniform interior buffer, so the weight times the other factors extends by zero outside the image with the same type of Lipschitz bound. This remains valid when the starting field itself has no zero in the translation image.

Thus the shifted integral for a given starting point is of the form $\int_{|\xi|\le\rho_\delta}\sum_i \xi_i A_i(\xi)\,d^4\xi$ with these Lipschitz bounds. Replace $A_i$ by $(A_i(\xi)-A_i(-\xi))/2$ using the exact radial cutoff. This costs at most $e^{C V}\rho_\delta^6$. Integrating the starting links and summing charts as in the upper bound gives (22) after (35). This argument uses neither a sign assumption on the physical pair nor a symmetry of the full gauge law under a chirality exchange.

For the path-contracted auxiliary version of (22), first hold all links and random labels below the microscopic level fixed. In the raw charts the first fine predictors stay on their analytic minimizing branches since all fine links are uniformly close to identity. The weak-input argument in [conditional §1](../overlap_adjoint_20261205/overlap_division_conditional_dec25.md) uses only fine links to obtain those branches. The extra small-noise condition there serves the conditional Hessian, which is not needed here. The choice densities on those branches equal one. The first output links may now be arbitrary. With them held fixed, the logarithmic derivative of their probability density under (25) is $O(C_L V\beta_N)$ by density (3), the fixed windows and bounded derivatives of the predictors. The normalized first kernel at $\theta=0$ thus dominates the kernels and their first derivatives on this ball up to $\exp(CV\beta_N t)$ times polynomial factors, because the predictor displacement under (25) is $O_L(t)$ per bond. This cost fits $\exp(CV)$. All subsequent probability transitions have no such dependence. The first column with the [raw tree](../overlap_adjoint_20261205/overlap_occupied_integrand_dec24.md) is smooth in the fine links for **any** fixed repaired output array by the clipping formula, with bounded first derivative at fixed radix. Later columns contract after the normalizations in §5. Consequently the weight in (37) has the same Lipschitz bound relative to that reference probability, with no derivative on the history-only test or the observed path. Integrate the reference histories with their total mass one after the antipodal estimate. In reducing net charts the scalar path contraction and the stipulated spectator are gauge invariant. This proves the auxiliary assertion.

### Saturation, contact terms and the boundary of the result

At $\rho=0$ the centered quartet has the compulsory factor
$-\eta_{+,1}\eta_{+,2}\eta_{-,1}\eta_{-,2}$ in the paired convention of [saturation (1)](../overlap_adjoint_20261205/overlap_mixed_saturation_dec25.md). Multiply it by the entire complementary polynomial and the required contact exponent. Upon substitution use all choices of four slots, their determinant and permutation sign. The rank computation above shows that for the full $J$ stack, or for the $B$ stack on the described histories, some two rows of each chirality already give a nonzero such determinant. Thus the kernel rule cannot be inferred by setting every marked word to zero with the vacuum. In (21) high powers are diagnostics of a divided variable on invertible fields. They do not represent multiple independent Grassmann insertions.

The actual two-slot identity contact vanishes by opposite chirality. The $B$ centering exponential of probe (1) is kept with the shared draw and has zero cross entry here. There is no birth for the currents. At separated current supports the mixed scalar counterterms vanish and the odd single scalar is zero by [separation §1](../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md). An equation, if present in a larger word, keeps its own contact and subtraction unfiltered. The [summed separated high filter](../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md) uses polynomial row norms and is compatible with these powers. On the present tubes a smooth low filter equal to one on the physical window leaves the displayed pole unchanged. At fixed cutoff the other heights on these tubes stay uniformly away from zero and cannot remove the divergent high moments by a bounded addition.

Equivalently the obstruction to a pointwise derivative shortcut is already present at the centers. A purported row identity $L_i=R_iD$ there with a finite matrix $R_i$, or a bound $\|L_i E_c\|\le C_n c^\eta$ extending up to those centers from invertible fields for any $\eta>0$, fails for the full transported stack and the gamma stack by §4. The same applies to the auxiliary stack on the indicated draws, where §5 works all the way to $\rho=0$. This does not preclude integration by parts in gauge variables with additional terms.

The result pays the full physical low pair **on these neighborhoods** after any fixed polynomial losses, first at fixed $d$ and then with a period-dependent delay. Outside them neither the endpoint mass-response logarithm for two $B$ ends nor the $a^{-2-2/100}$ power in the existing sufficient current bound has been paid. In particular there is no replacement of a signed Ward estimate by (22), no uniform bound for the full first moment derived here, no work on the stress domain, and no closure or grade claim for D01.2.

## 7. Checks and handoff for this increment

The fitted hierarchy and the inverse estimates are upstream inputs on their stated hypotheses. The analytic local calculation uses their finite prescriptions and size bounds. A reviewer can check the rank and cap argument independently for **arbitrary** invertible charge blocks with polynomial inverse and norm bounds. Important checks are the factor two in (27), the rough curl estimate (31), the common projected directions for the gamma stack, the history probability in §5, the Haar restoration on the tree slice and the distinction between the hard indicator in (21) and the taper in (22).

Run from this directory at the original input plus both increments, with Python 3.12.14, SymPy 1.14.0, NumPy 2.3.5, SciPy 1.17.0 and Lean 4.19.0 (Linux x86_64, 6caaee842e94) on PATH.

~~~sh
python3 -I -B -W error verify_pins.py
lean --version
lean -o /tmp/Quartet.olean Quartet.lean
python3 -I -B -W error check_quartet.py
lean -o /tmp/OppositeWeyl.olean OppositeWeyl.lean
python3 -I -B -W error check.py
python3 -I -B -W error ../overlap_adjoint_20261205/check_overlap_window_border_dec25.py
~~~

All passed. [The pin checker](verify_pins.py) compared 60 distinct inputs including 55 distinct external references in the local Markdown files. The counts in the original README apply at its own commit. The last three commands reproduce the first increment including 864 upstream bordered checks.

* [Quartet.lean](Quartet.lean) checks integer identities usable on rational data after clearing denominators. The printed axioms for **scaled_isometry**, **four_axes**, **detect_axis**, **curl_pair** are **propext** and **Quot.sound**. For **pair_antipodes** the output is **propext**. For **critical_shell** it is **propext**, **Classical.choice** and **Quot.sound**. No proof holes or custom axioms. The shell comparison only checks the powers given their geometric exponents. The gauge analysis and continuum statements are outside Lean.
* [check_quartet.py](check_quartet.py) checks the oriented chiral Clifford convention, the two Weyl triples, kernel equations, real opening Jacobian, four clover leaves to quadratic order, electric Gram, the gamma ranks and spin span, the paired charge transpose and the contracted color trace, and finite centered digits by exact algebra. In developing the numerical test an initially opposite orientation of the last frame vector interchanged the lab grading labels. The final fixture checks the lab gamma product against the donor grading explicitly.
* Separately, the numerical regression uses the actual two AP Fourier blocks at constant links, solves the two real Schur equations and compares the polar formula with the Hermitian Wilson sign. It tests the first harmonic by differentiating the link exponential and differencing the polar map on the two modes. The last column below is the rescaled norm of the clover-plane upper-right propagator in the $p$ block at $r_t+10^{-6}$, multiplying by $10^{-6}t$ and using the tuned clover divided by $t^2$ on each end. The test also uses offsets $10^{-4}$ and $10^{-5}$.

| $n$ | tuned $r_t$ | second-smallest Weyl singular value of $Q(p)$ | harmonic matrix element magnitude | rescaled pole |
| --- | --- | --- | --- | --- |
| 96 | 2.00159197531 | 0.0139149 | 0.0198784 | 0.108724 |
| 288 | 2.00159357680 | 0.0139168 | 0.0198812 | 0.108794 |
| 864 | 2.00159375457 | 0.0139170 | 0.0198816 | 0.108801 |

These are regressions with $b=1/8,e=1/25$. They do not choose the fitted sequence, certify the implicit uniform constants or numerically simulate the gauge average. In particular the lower bound for the actual fitted supercurrent follows from the analytic two-kernel argument in §4, independently of these three blocks.
