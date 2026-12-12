# The full positive terminal source on the emitted negative plane

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation. Input main __81b7e576ba40fe6079818a5bfacda1f76be47675__. At fixed terminal rank the original positive source, with both chiralities and every allowed fine index, admits an equivalent gauge-integrated estimate on the negative fine chirality space alone. Its kinetic form is $D^\dagger D$, and the actual negative terminal projection is retained. The normalized joint law of the gauge field and the labeled occupied negative terminal pairs has total variation error at most $C_r(b^{-1}+\beta^{-1/5})+C_re^{-cV}$. The neutral kinetic normalization is in the original massless vacuum units.

### Exact determinant before replacement

Use the [occupation formula](chiral_occupation_source_integral.md). Let $I$ now contain all $q=r/4$ positive terminal quaternionic lines, $A$ the other positive fine lines, and $a$ the conditional-on-field probability that all of $A$ is occupied. At $a>0$ take an isometry $U_0$ onto the remaining occupied plane $\operatorname{ran}\Pi\cap A^\perp$ of quaternionic dimension $k=q-\nu/2$. Write $Y=P_IU_0$, $Z=P_-U_0$ and $G=P_I\Pi P_I|_I$ as in the [kinetic identity](emitted_kinetic_volume.md). Let $P_i$ be the original projections onto the individual negative terminal lines. For $x>0$ give each missing line of $I$ weight $x$, every occupied negative terminal line $i$ weight $x t_i$, and forbid occupied negative exterior lines. Here the nonnegative $t_i$ are independent marking variables. On the remaining projection measurement, factoring all $q$ empty-line weights $x$ on $I$ leaves an occupied-line weight $1/x$ there. Thus at each field the unnormalized reading is exactly
$$
 a x^{q-k}\det_{\rm M}\left[
 Y^\dagger Y+x^2\sum_{i\ {\rm negative\ terminal\ lines}}
                   t_i Z^\dagger P_i Z\right].                       \tag{1}
$$
For $a=0$ take zero. This follows directly by applying the finite-rank probability identity to the isometry $U_0$; the empty-line weights on negative lines are one. At $t_i=1$ the sum over the full positive terminal source is the original centered polynomial $F_U(x)$. If $k>2q$, the determinant in (1) is zero by rank. The coefficient with $l$ occupied negative terminal lines has exponent $q-k+2l$ in $x$. It can be nonzero only if $k-l\le q$, since each of its other $k-l$ factors comes from $Y$; hence there is no singular power at $x=0$. This includes both signs of the index and distinguishes each set of negative labels.

### Replacement and zeros

In (1) replace $Y^\dagger Y$ by $Z^\dagger D^\dagger D Z=Y^\dagger(1-G)Y$. The new determinant is the Gram determinant of the form $D^\dagger D+x^2\sum_i t_i P_i$ applied to the emitted negative columns $Z$. It is well defined at rank loss. When $Z$ has full rank it equals $\det_{\rm M}(Z^\dagger Z)$ times the determinant of this form on the isometric plane $Z(Z^\dagger Z)^{-1/2}$; when $Z$ loses rank the new determinant is zero. The original formula (1) still applies in either case. Degrees above $\min(k,q)$ vanish in both determinants.

For each $0\le l\le\min(k,q)$ and each set of $l$ negative labels the new coefficient lies between $(1-\|G\|)^{k-l}$ and one times the corresponding original coefficient, with the zeroth power interpreted as one. Indeed
$$
 (1-\|G\|)Y^\dagger Y\ \le\ Y^\dagger(1-G)Y\ \le\ Y^\dagger Y .
$$
For a positive background $M$ in a Moore determinant, all coefficients obtained by inserting distinct positive rank-one quaternionic line forms are nonnegative and nondecreasing in $M$. To see this write $M$ and a positive increment as sums of positive line forms by the spectral theorem. The Gram Pfaffian expansion from the [occupation proof](chiral_occupation_source_integral.md) is a sum of squared volumes of the selected rows, all nonnegative. Scaling the background scales the coefficient with $l$ inserted rows by its homogeneous degree $k-l$. This proves the two inequalities and also covers singular and undetected kernels. In particular all fields that have an original positive coefficient on the shell $\|G\|<1$ retain that coefficient with positive weight.

### Normalization and joint measure

Use the physical strength $x=x_b=2/(b+1)$ and restore the common contact prefactor $[(1+b^{-1})/2]^{r/2}$ to (1) and to its replacement. Integrate each nonnegative labeled coefficient against the original $d\mu_\beta$. Denote the sum of the original masses by $Z_T$ and the sum of the new ones by $\widehat Z_T$. Use $Z_0$ for the original unsquared massless partition and $\widehat Z_0$ for the integral of the neutral kinetic weight (3) of the [kinetic identity](emitted_kinetic_volume.md) without the terminal contact prefactor. Then
$$
 \begin{aligned}
 0\le Z_T-\widehat Z_T
 &\le C_r(b^{-1}+\beta^{-1/5})Z_T+C_re^{-cV}Z_0,\\
 0\le Z_0-\widehat Z_0
 &\le C_r(b^{-1}+\beta^{-1/4})Z_0 .                                  \tag{2}
 \end{aligned}
$$
Indeed on the original energy shell $E\le C V/\beta$ the transported-row estimate of the kinetic proof bounds $\|G\|\le C_r(b^{-1}+\beta^{-1/5})$. For any nonzero weight $k\le2q$ and $1-(1-\|G\|)^{k-l}\le2q\|G\|$. Off the shell the omitted total is at most the original top integral there, which costs $C_re^{-cV} Z_0$ by the [absolute source tail](massless_source_action_range.md). Each estimate uses the unconditioned gauge integral, including the original index sector where each labeled term is supported. The second line is the actual neutral-vacuum estimate (4) of the kinetic identity.

Since the new labeled measure is dominated before normalization, its lost mass fraction is at most the first bound divided by $Z_T$, with $Z_T\ge2^{-r/2}Z_0$. Conditioning the original probability on acceptance with the coefficientwise retained fraction couples it to the normalized new law, with total variation distance at most this lost fraction. This proves the joint estimate also for gauge tests that depend on the labeled negative particles. In particular, for sufficiently large cutoffs $\widehat Z_T/\widehat Z_0$ and $Z_T/Z_0$ differ by a multiplicative factor tending to one, whether or not the ratios stay bounded. At every remaining finite cutoff the thermal identity field has $p_0>0$ and $\|D\|<1$: each allowed free momentum has nonzero temporal sine on the even antiperiodic grid, so its polar phase is neither $+1$ nor $-1$. Thus $\|G\|<1$ there, and the neutral kinetic integrand stays positive on an open collar about identity. Its partition is positive and the two ratios are finite at these cutoffs as well. [Free symbol](free_anchor.md) Bounding the emitted determinant with $x_b^2P_{{\rm term},-}$ on the original gauge ensemble remains necessary for this test. The kinetic normalization alone controls the zero-source endpoint.

[Exact determinant replay](check_emitted_kinetic_volume.py)

Signed by OpenAI Codex.
