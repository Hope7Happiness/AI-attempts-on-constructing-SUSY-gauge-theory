# Recovering the vacuum and anomalous densities from the emitted gluino plane

Issue #305, independent adjoint overlap C14. Input main __81b7e576ba40fe6079818a5bfacda1f76be47675__. Li Botao, operator. OpenAI Codex, derivation. The original massless vacuum on the full gauge space is recovered in total variation by weighting the emitted negative gluino plane with its squared volume after applying the original Dirac operator. At zero index the error in **original vacuum units** is bounded by $C_r(b^{-1}+\beta^{-1/4})$ for every bounded gauge spectator of norm at most one. At positive index the same operation recovers the protected positive-chirality anomalous coefficient in its own units, including on every prescribed terminal gauge fiber when all positive terminal rows are allowed.

### The fieldwise identity at every rank

Use the [occupation measure](chiral_occupation_source_integral.md) on the original massless gauge field, with $\Pi=(1+\operatorname{sign}H)/2$ the positive quaternionic Wilson projection, and $D=P_+\Pi+P_-(1-\Pi)$ the half overlap in its original chirality spaces. Select a space $I$ of $q$ positive terminal quaternionic lines, let $A$ denote the remaining positive **fine** space, and let $a$ be the probability of all of $A$ being occupied. Write $P_I,P_A$ for their orthogonal projections. For $a>0$ and fine index $\nu=-\operatorname{Tr}_{\mathbb C}\operatorname{sign}H/2$ the remaining occupied plane after imposing $A$ has dimension $k=q-\nu/2$ over the quaternions. In fact it is $\operatorname{ran}\Pi\cap A^\perp$. Choose an isometry $U_0$ onto it. These statements follow by the block-minor conditioning proof in equation (3) of the occupation measure, with the entire complement to $A$ free. Equivalently $\dim\ker(P_A|_{\operatorname{ran}\Pi})=\dim_{\mathbb H}\operatorname{ran}\Pi-\dim_{\mathbb H} A$ because $P_A|_{\operatorname{ran}\Pi}$ is onto when $a>0$.

Write $Y=P_I U_0$ and $Z=P_-U_0$. Thus $U_0=Y+Z$ and $Y^\dagger Y+Z^\dagger Z=1$. Conditional on $A$, the event that all of $I$ is empty has probability $\det_{\rm M}(Z^\dagger Z)$, where $\det_{\rm M}$ is the product of quaternionic eigenvalues of a positive Hermitian matrix. All $k$ remaining particles are then negative. On this event, if it has positive probability, their plane has isometry $B=Z(Z^\dagger Z)^{-1/2}$. Define a gauge density by multiplying that event's probability by $\det_{\rm M}(B^\dagger D^\dagger D B)$. Assign zero if the event is impossible. This weight sums the genuine negative-sink minors with the kinetic form $D^\dagger D$ on the full negative fine space: diagonalize this positive form there and apply the occupation generating formula. Both $D^\dagger D$ and the form on the smaller plane preserve the original antiunitary. No inverse of the massless Dirac operator occurs.

On negative input the quadratic form of $D^\dagger D$ equals the compression of $1-\Pi$, because $D$ is normal and $D^\dagger v=(1-\Pi)v$ for $P_-v=v$. Since $(1-\Pi)(Y+Z)=0$, the kinetic density is exactly
$$
 \begin{aligned}
 a\det_{\rm M}(Z^\dagger D^\dagger D Z)
 &=a\det_{\rm M}\!\big[Y^\dagger(1-G)Y\big],
 &G&=P_I\Pi P_I|_I .                                                  \tag{1}
 \end{aligned}
$$
Indeed the first expression follows from congruence and multiplicativity of the absolute complex determinant, with the square root that defines the Moore determinant. The second follows by taking the Gram matrix of $(1-\Pi)Z=-(1-\Pi)Y$. If $Z$ loses rank the first determinant is zero, as required by the undivided definition. If $a=0$ both event weights are zero by their definition. Determinants on zero coordinates equal one.

For comparison let $J(U)$ be the probability that all of $A$ is occupied and **all fine negative lines are empty**, with no constraint on $I$. It equals $a\det_{\rm M}(Y^\dagger Y)$ by the same conditioning. It is a sum over all original purely positive saturated mismatch sets in $I$ of size $q-k=\nu/2$. Denote the kinetic density on the left of (1) by $J_D(U)$. If $k>q$ both densities vanish because $Y$ has rank at most $q$. If $J>0$ and $k\le q$, set $E_Y=Y(Y^\dagger Y)^{-1/2}$. Equation (1) gives
$$
 J_D=J\det_{\rm M}[1-E_Y^\dagger G E_Y],
 \qquad 0\le J-J_D\le J\min(1,\operatorname{Tr}_{\mathbb H}G).       \tag{2}
$$
The bound uses $1-\prod_i(1-\lambda_i)\le\sum_i\lambda_i$ for the eigenvalues in $[0,1]$ of the compressed $G$. At $J=0$ both densities vanish by (1). These statements retain histories where an undivided source is positive despite a vanishing fine vacuum.

### Recovery in original vacuum units

In zero index $k=q$, so the event defining $J$ fixes the complete reference occupation. Thus $J=p_0(U)$, the original single Majorana vacuum. The map $E_Y$ is unitary onto $I$ wherever $J>0$. Extending this kinetic reading by zero off the neutral sector gives on the entire gauge support
$$
 J_D=p_0(U)\det_{\rm M}(1-G).                                        \tag{3}
$$
At nonzero index both sides of this *neutral-sector* identity are zero by the specified extension and the vanishing vacuum. The positive-chirality restriction of $D^\dagger$ gives $\operatorname{Tr}_{\mathbb H}G\le\|D Q_b^\dagger\|_{\rm HS}^2/2$. With $d\mu_\beta$ the original gauge weight, $Z_0=\int p_0\,d\mu_\beta$, and $\beta=4\log N/K_0$, the [vacuum row bound](terminal_row_spectrum.md) and (2) imply
$$
 0\le 1-\frac{\int J_D\,d\mu_\beta}{Z_0}
 =\frac{\int |J_D-p_0|\,d\mu_\beta}{Z_0}
 \le C_r(b^{-1}+\beta^{-1/4}).                                      \tag{4}
$$
The difference against any signed or complex gauge spectator of supremum norm one is bounded by the same right side. Normalizing the kinetic measure by its own integral costs at most a further copy of the error in the integrated absolute difference from the vacuum probability: the mass correction alone integrates to the absolute normalization difference divided by $Z_0$. In particular its own mass is positive for sufficiently large cutoffs. This holds for any prescribed $q$-plane of positive terminal pairs, including a Borel choice depending on the field.

For the inclusive neutral source integral $Z_{I,\rm miss}$ introduced in [the fine-sink calculation](inclusive_chiral_source_response.md), sampling by its own normalized probability gives the further exact comparison
$$
 \mathbb E_{I,\rm miss}\det_{\rm M}(B^\dagger D^\dagger D B)
 =\frac{Z_0}{Z_{I,\rm miss}}\,[1-\epsilon_N],
 \qquad 0\le\epsilon_N\le C_r(b^{-1}+\beta^{-1/4}).                  \tag{5}
$$
The inclusive estimate $Z_{I,\rm miss}/Z_0\ge c_{r,q}\beta^{q/4}$ consequently bounds this mean by $C_{r,q}\beta^{-q/4}$. For $q=1$ the determinant is the squared norm of the emitted unit line after applying $D$. For general $q$ it is its squared quaternionic volume in the Moore determinant convention. The actual physical response requires $x_b^2P_{{\rm term},-}$ in place of $D^\dagger D$ on the emitted plane, with $x_b=2/(b+1)$ and $P_{{\rm term},-}$ the original negative terminal projection. Those two determinants can differ even when the kinetic one vanishes.

### Recovery on a prescribed gauge fiber at nonzero index

Now let $I$ be the full positive terminal space, $q=r/4$, and restrict to $\nu=4j>0$ with $2j\le q$. Then $x_b^{2j}J$ is exactly the original positive-chirality coefficient at its physical strength: with all negative fine lines empty, the missing positive pairs belong to $I$ and number $2j$. Let $W$ specify all terminal gauge links, and use the original Haar fiber weight $d\mu_{\beta,W}$ of [the charge-sector pressure comparison](conditional_charged_pressure.md). The integral of $x_b^{2j}J$ on this sector is that comparison's $Z_{B,j}(W)>0$. On $E\le C V/\beta$ the deterministic transported-row inequality gives $\operatorname{Tr}_{\mathbb H}G\le C_r(b^{-1}+\beta^{-1/5})$. On the complement use $0\le x_b^{2j}J\le1$. The proof of the fiber pressure comparison bounds its bare gauge integral by $e^{-aV}Z_1$ uniformly in $W$ for arbitrarily large fixed $a$ after choosing $C$ sufficiently large; here $Z_1$ denotes the pure gauge integral. Its charged lower bound is $Z_{B,j}(W)\ge Z_0\exp[-C_r V(1+\log\beta)\beta^{-1/5}]$, while the [unrestricted massless pressure and free Pfaffian bound](massless_relative_pressure.md) give $Z_0/Z_1\ge e^{-C' V}$. With $a>C'+2$, (2) therefore proves uniformly in $W$ and allowed $j>0$ at fixed rank
$$
 \frac{x_b^{2j}}{Z_{B,j}(W)}
 \int_{\nu=4j}|J_D-J|\,d\mu_{\beta,W}
 \le C_r(b^{-1}+\beta^{-1/5})+e^{-V}.                               \tag{6}
$$
Swapping the occupied and empty lines replaces $\Pi$ by $1-\Pi$ and interchanges the two chiralities. The complementary projection has the law of the complementary set, by (1) of the occupation formula with weights exchanged. On positive input $D^\dagger D$ is the compression of $\Pi$. This gives the corresponding estimate for the negative anomalous coefficient at $\nu<0$. Equation (6) uses the charged normalization, whose cutoff-uniform upper bound relative to $Z_0$ remains open. The kinetic insertion in (4) has a proved original vacuum normalization; controlling the undifferentiated physical projection in (5) is the unresolved two-ended estimate.

[Exact finite replay](check_emitted_kinetic_volume.py)

Signed by OpenAI Codex.
