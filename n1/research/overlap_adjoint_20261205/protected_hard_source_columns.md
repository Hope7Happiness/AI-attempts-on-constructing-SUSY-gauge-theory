# Exact physical terminal Gaussian from protected hard response columns

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex, derivation. Input main __15229174be6917f8a391f6f49be06147ca272dd6__. Use the half-overlap $D$, its rational approximation $D_L$, and the rank cap of [the logarithmic-layer comparison](deflated_auxiliary_source.md). On each retained gauge field the following correction makes every signed, undivided physical terminal word equal to its exact value times one common positive scalar. The additional cost in the protected space is at most twice the number of physical terminal coordinates.

Let $P=\mathbf1_{[0,h]}(|D|)$ with $h=N^{-2}$ on the thermal lattice of side $N$, and $Q=1-P$. Write $D_Q$ for $D$ restricted to $\operatorname{ran}Q$. Its inverse on this space has norm at most $1/h$. The tree transport $Q_b$ takes the fine variables to the original $r=12\cdot32^4$ terminal coordinates; its adjoint intertwines the respective chiralities and quaternionic antiunitaries. Protect the hard responses to just those physical rows. Specifically let $F$ be the orthogonal projection onto
$$
 \operatorname{ran}(D_Q^{-1}Q Q_b^\dagger)
 +\mathrm{chir}\,\operatorname{ran}(D_Q^{-1}Q Q_b^\dagger)
 \ \subset\operatorname{ran}Q.                                       \tag{1}
$$
The second space exchanges with the first under chirality. Each is invariant under the quaternionic antiunitary: $D_Q$, $Q$ and the physical rows intertwine the corresponding antiunitaries, and chirality commutes with them. Orthogonal projection then gives $[F,\mathrm{chir}]=0$ and antiunitary invariance of $F$. The space in (1) is specified by at most $2r$ complex columns. In fact the overlap circle gives $D_Q^{-1}+D_Q^{-*}=2\,1$ on $\operatorname{ran}Q$; together with $\mathrm{chir}\,D_Q^{-1}\mathrm{chir}=D_Q^{-*}$ this also identifies (1) with the span of $\operatorname{ran}(Q Q_b^\dagger)$ and $\operatorname{ran}(D_Q^{-1}Q Q_b^\dagger)$. All projections are measurable at rank changes, for example by taking the spectral support of the product of the displayed column matrix and its adjoint.

For the retained event $\operatorname{rank}_{\mathbb C}P\le\lceil A V\beta^{-41/40}\rceil$ of the linked proof, where $V=N^4$, set
$$
 \widehat D=D+(Q-F)(D_L-D)(Q-F).                                      \tag{2}
$$
Elsewhere use $\widehat D=D_L$. Since $Q-F$ is an orthogonal projection preserving chirality and the antiunitary, (2) has the original reality and charge-transpose symmetry. In particular $C\widehat D$ is skew for the original Majorana charge form $C$. On retained fields $\|\widehat D-D\|\le\delta=e^{-\kappa L}$ with $\kappa$ from the rational sign estimate. The difference $\widehat D-D_L$ has rank at most $2(\operatorname{rank}P+2r)$: for $X=D-D_L$ and $S=Q-F$, $X-SXS=(1-S)X+SX(1-S)$. Thus (2) is a finite-rank boundary insertion in the rational determinant quotient. Its construction uses the exact spectral test and hard inverse in (1).

Both $P$ and $Q$ reduce $\widehat D$, and $\widehat D$ agrees with $D$ on $\operatorname{ran}P$. On $\operatorname{ran}Q$ use the straight interpolation from $D_Q$ to $\widehat D_Q$, its restriction there. Its least singular value is at least $h-\delta>0$ by norm perturbation. The perturbation in (2) kills every column $D_Q^{-1}Q Q_b^\dagger$. Therefore
$$
 \widehat D_Q^{-1}Q Q_b^\dagger=D_Q^{-1}Q Q_b^\dagger.                 \tag{3}
$$

### Integration before taking any low-mode inverse

Choose paired orthonormal bases of each chirality on the two reducing spaces. Their mutual Majorana charge pairings vanish, since $P^TC=C P$ and $PQ=0$. The fine Grassmann integral factors into its two Gaussian integrals with their projected linear source tags. Its low-space polynomial, including its ordered saturation of every low zero, is identical for $D$ and $\widehat D$. It is integrated without using an inverse. For the hard Gaussian the source-dependent part is the exponential of the terminal covariance obtained by contracting the restricted inverse with the two physical rows. In the original coordinates $Q_b$ is a real spin-independent transport, so $C^{-1}Q_b^T=Q_b^\dagger C^{-1}$, with the rightmost charge matrix acting on the terminal space. Also $C^{-1}Q^T=Q C^{-1}$. Thus the hard contribution to that covariance is
$$
 b^{-1} Q_b Q D_Q^{-1}Q Q_b^\dagger C^{-1}.
$$
It agrees for both matrices by (3). Multiplication by the original terminal noise exponential leaves this equality of source-dependent parts unchanged. The orientation factors and any Jacobian of the common paired basis change cancel between the two calculations. Consequently for each original word $J$, with either sign, on every retained field,
$$
 I_J[\widehat D]=
 \frac{\operatorname{Pf}(C_Q\widehat D_Q)}{\operatorname{Pf}(C_QD_Q)}
 I_J[D].                                                              \tag{4}
$$
Here $C_Q$ is the charge form in the common hard basis. The denominator is nonzero and the ratio is real positive along the interpolation from $D_Q$ by its reality and invertibility. An empty hard space has ratio one. The formula includes charged configurations and zero coefficients. It also gives the same scalar for any centered quaternionic terminal mass coefficient. Indeed each additive terminal source coefficient is a linear combination of terminal-row insertions before the common noise is added, and centering is a linear recombination of these coefficients with source-independent numerical factors at fixed cutoff. These operations preserve the common scalar in (4).

Writing the hard perturbation on the right of $D_Q^{-1}$, every singular value of the resulting identity plus perturbation lies in $[1-\delta/h,1+\delta/h]$. Taking one half of the logarithm of its determinant in modulus bounds the scalar in (4) by
$$
 \left|\log\frac{\operatorname{Pf}(C_Q\widehat D_Q)}
                      {\operatorname{Pf}(C_QD_Q)}\right|
 \le -6V\log(1-\delta/h).
$$
For any $p>0$, at $L=\lceil (p+7)\log N/\kappa\rceil$ the last bound is at most $12N^{-p-1}$ for sufficiently large $N$. This estimate uses the hard singular-value gap $h$. The fieldwise multiplier in (4) is independent of the terminal contact, word, or spectator.

### Integrated signed accuracy

Let $d\mu_\beta$ be the full original gauge measure, $Z_0$ its massless vacuum integral, and $\beta=4\log N/K_0$ at fixed $K_0>0$. The tail estimate (4)–(5) of [the rank-cap proof](deflated_auxiliary_source.md) continues to hold with the present $L$: $h+\delta\le 2N^{-2}$ eventually and $6VN\delta\le6N^{-p-2}$. On the complement of the retained event both constructions there use the same $D_L$. Thus for the original words at this fixed terminal rank,
$$
 \int |I_J[\widehat D]-I_J[D]|\,d\mu_\beta
 \le (e^{12N^{-p-1}}-1)
       \int |I_J[D]|\,d\mu_\beta
       +e^{-V\beta^{-1/40}} Z_0.                                    \tag{5}
$$
A bounded gauge spectator of modulus at most one may multiply the difference. The first term is measured in the absolute integral of that particular word. Cancellations in its signed integral can make a relative comparison to the signed integral weaker or undefined. The second term is an absolute bound in the original vacuum units. Bounding the physical terminal top integral divided by $Z_0$ remains necessary for C14.

In a rational eight-quaternionic-line check, the exact overlap had two low zero lines, the hard space had six lines and (1) protected four. Equation (2) changed the original hard matrix by rank two in quaternionic coordinates. Its Pfaffian multiplier was positive and different from one. Exact arithmetic verified the response identity (3), the charge symmetry, and (4) at nine pairs of terminal line masses, both with the low block massless and after adding the identity on that block.

Signed by OpenAI Codex, investigator __phase_review__.
