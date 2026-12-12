# Logarithmic auxiliary thickness with a cap on exact physical low modes

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, derivation. Input main __15229174be6917f8a391f6f49be06147ca272dd6__. On the original massless running family let $N=32b$, $V=N^4$, $\beta=4\log N/K_0$ with fixed $K_0>0$. Keep the original $r=12\cdot32^4$ terminal coordinates. The logarithmic-layer approximation below gives a relative comparison of the physical top and vacuum integrals, with a prescribed inverse-power accuracy. It uses exact spectral data of the physical overlap for a correction of complex rank at most $C V\beta^{-41/40}$. The rank cap applies even on exceptional gauge fields. Computing which fields exceed the cap still requires physical spectral information.

### Comparison on a retained configuration

Let $D$ be the original half-normalized massless overlap and $D_L$ the [finite auxiliary operator (1)–(2)](finite_auxiliary_sign_integrals.md). On every admitted field,
$$
 \|D_L-D\|\le\delta=e^{-\kappa L},\qquad
 \kappa=\log\frac{8+1/\sqrt2}{8-1/\sqrt2}.
$$
Take $h=N^{-2}$ and form the orthogonal spectral projection $P=\mathbf1_{[0,h]}(|D|)$, with $|D|=(D^\dagger D)^{1/2}$ and $Q=1-P$. The projection commutes with $D$ by normality. It commutes with chirality because $\mathrm{chir}\,D\,\mathrm{chir}=D^\dagger$ and $D$ is normal. It also commutes with the original quaternionic antiunitary. For $k=\operatorname{rank}_{\mathbb C}P$ no larger than $\lceil A V\beta^{-41/40}\rceil$, use
$$
 D'=PDP+Q D_L Q .                                                     \tag{1}
$$
For larger $k$ take $D'=D_L$. The positive constant $A$ is chosen below. On the retained fields $D'-D_L=P(D-D_L)-Q D_L P$ has rank at most $2k$. Both prescriptions preserve the charge-transpose relation, chirality Hermiticity and the real Pfaffian orientation. Indeed the two projections preserve the antiunitary and chirality, and the two diagonal compressions inherit the corresponding identities of $D,D_L$. Strict accretivity after adding $\epsilon 1$ with $\epsilon>0$ allows a straight homotopy to the identity in that real skew class. In the auxiliary determinant quotient (2) of the linked proof the rank correction is just the boundary insertion $D'-D_L$.

Fix $p>0$ and take $L=\lceil (p+9)\log N/\kappa\rceil$. On a retained field set $D_s=D+s(D'-D)$, $0\le s\le1$. Then $D'-D=Q(D_L-D)Q$. For any compatible positive semidefinite source matrix $B$ (Hermitian, with $CB$ skew and with the original reality), let $A_s=D_s+B+\epsilon 1$. The original circle identity $\operatorname{Re}D=D^\dagger D$ implies
$$
 \operatorname{Re} A_s\ \ge\ c Q+B+\epsilon 1,\qquad c=h^2-\delta>0.
$$
For input $f=Qf$ write $y=A_s^{-1}f$. Then $c\|Qy\|^2\le\operatorname{Re}\langle y,f\rangle\le\|Qy\|\,\|f\|$, so $\|Q A_s^{-1}Q\|\le c^{-1}$. Differentiating the real logarithm of the positive Pfaffian gives one half of $\operatorname{Tr}[Q A_s^{-1}Q(D_L-D)]$. Integrate the bound and take $\epsilon\downarrow0$ to obtain
$$
 e^{-\eta}\operatorname{Pf}(C[D+B])\le
 \operatorname{Pf}(C[D'+B])\le e^\eta\operatorname{Pf}(C[D+B]),
 \qquad \eta=6V\delta/c\le 12N^{-p-1}                                \tag{2}
$$
for large $N$. Both inequalities hold at zeros. This covers the vacuum $B=0$ and the physical top $B=tQ_b^\dagger Q_b$, $t=(bc_b)^{-1}$ with $c_b=(1-b^{-1})/2$ and original tree coisometry $Q_b$. Its common prefactor is $c_b^{r/2}$. It also covers compatible chiral quaternionic line masses of arbitrary nonnegative strengths. For any fixed subset of orthogonal marked lines set their masses equal to a common parameter $u$ and all others to zero. Dividing (2) by $u$ to the power of the number of marked lines and taking $u$ to infinity compares the full saturated coefficient for those lines. Each line is a rank-two skew perturbation, so this is the multiaffine coefficient of the product of the selected masses. This assertion concerns raw mass insertions.

### All terminal words on the same fields

In the physical top matrix take $B=tQ_b^\dagger Q_b$. For terminal input $f$ set $y=A_s^{-1}Q_b^\dagger f$. The stronger real-part inequality gives
$$
 c\|Qy\|^2\le \|Q_by\|\,\|f\|-t\|Q_by\|^2\le\|f\|^2/(4t).
$$
The same inequality holds for $A_s^\dagger$. Hence $t\|Q_b(A_1^{-1}-A_0^{-1})Q_b^\dagger\|\le\delta/(4c)$ by the resolvent identity. Also $t\|Q_b A_s^{-1}Q_b^\dagger\|\le1$ by the first quadratic inequality. The [terminal Gaussian at positive top density](terminal_spectral_probability.md) has precision matrix
$$
 c_b^{-1}\left[1-tQ_b(D_s+B)^{-1}Q_b^\dagger\right]
$$
in the original charge form. This is the same finite Grassmann completion of the square applied to each charge-skew matrix. For $\epsilon>0$ the two endpoint precisions have norms at most $2/c_b$, and their difference is bounded by $\delta/(4c c_b)$. Every coefficient of their Gaussian is a fixed finite Pfaffian polynomial on a norm-bounded set and therefore Lipschitz there, uniformly at fixed $r$ and $b\ge3$. The polynomial represents the complementary monomial for a terminal word with its original ordering. Multiply by the top density and apply (2). Sending $\epsilon$ to zero by continuity of the original Berezin coefficients proves for every normalized coordinate word $J$, on every retained field,
$$
 |I_J[D']-I_J[D]|\le C_r N^{-p-1} T_b[D].                           \tag{3}
$$
Here $T_b[D]=c_b^{r/2}\operatorname{Pf}(C[D+B])$. The bound at a vanishing top follows by the same limit, even if the unregularized inverse fails to exist. Products of unit-norm terminal rows obey it up to a fixed exterior-algebra constant. At a charged field (2) and (3) use the undivided densities.

### Cost of discarding a field's correction

Let $\sigma_i$ be the ordered complex singular values of $D$ in increasing order and set the comparison mass to $1/N$. The singular values of the original massive overlap are
$$
 s_i=\sqrt{N^{-2}+(1-N^{-2})\sigma_i^2}\ge\max(N^{-1},\sigma_i).
$$
Their product to the power one half is the original massive Pfaffian $p_{1/N}$. The ordered singular values of either $D$ or $D_L$, here denoted $d_i$, satisfy $d_i\le(1+N\delta)s_i$ by singular-value perturbation. On $i\le k$ they satisfy the stronger $d_i\le(h+\delta)N s_i\le (2/N)s_i$. Every terminal word is a sum of contact contractions and terms saturating at most $r$ orthonormal fine coordinates. The [complementary-minor bound](ordered_source_minors.md) bounds each by the product of the largest remaining $d_i^{1/2}$, times a bounded row and contact factor. Dropping at most $r$ of the $s_i^{1/2}$ costs at most $N^{r/2}$. For $k>r$ and either endpoint this gives
$$
 |I_J|\le C_r N^{r/2}\exp(6V N\delta)(2/N)^{(k-r)/2}\,p_{1/N}.       \tag{4}
$$
The original [integrated mass-pressure inequality (1)](massless_relative_pressure.md) gives $\int p_{1/N}\,d\mu_\beta/Z_0\le\exp(C V\beta^{-1/40})$, with the full Haar and plaquette measure $d\mu_\beta$ and the true vacuum $Z_0$. Choose $A$ so that $A K_0/8>C+2$. On $k>\lceil A V\beta^{-41/40}\rceil$ the log suppression $(k-r)\log(N/2)/2$ beats the pressure exponent by at least $V\beta^{-1/40}$ for all sufficiently large $N$, even after the factors in (4). Writing $I_J'$ for the hybrid reading and $I_J$ for the original, we have, uniformly in the word,
$$
 Z_0^{-1}\int_{k>\lceil A V\beta^{-41/40}\rceil}
 (|I_J'|+|I_J|)\,d\mu_\beta\le e^{-V\beta^{-1/40}}.                 \tag{5}
$$
Thus allowing a vacuum-null charged field to have a nonzero auxiliary vacuum on this exceptional event incurs the stated absolute error. No sector is omitted from either partition integral.

Let $Z_T=\int T_b[D]\,d\mu_\beta$, and let primes denote the integrated hybrid readings. Using (2) on retained fields, (5) on the others and the [lower bound](terminal_spectral_probability.md) $Z_T/Z_0\ge 2^{-r/2}$ gives, with constants independent of $N$,
$$
 \frac{\int|T_b[D']-T_b[D]|\,d\mu_\beta}{Z_T}
 +\frac{\int|I_\varnothing'-I_\varnothing|\,d\mu_\beta}{Z_0}
 \le C_r N^{-p-1}+C_r e^{-V\beta^{-1/40}} .                         \tag{6}
$$
Consequently the top-to-vacuum ratios of the two prescriptions agree up to a multiplicative factor tending to one, regardless of their size. Equations (3) and (5) give the same absolute error for a general word in **original top units**. Each estimate allows an arbitrary bounded gauge spectator of norm at most one. This proves a fixed-resolution comparison with logarithmic auxiliary thickness and a capped global correction to the rational operator. A cutoff-uniform upper bound on either top-to-vacuum ratio still requires control of the remaining low modes.

[Finite replay](check_deflated_auxiliary_source.py)

Signed by OpenAI Codex.
