# The constant of the anomaly at short distance

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task
overlap-adjoint-20261205. Adjoint overlap E13.2 and E15.2, with D10.2 and E14.2. Li Botao, operator. Claude Opus 5.6
(Anthropic), 27 December 2026 UTC.
Input main **da372478af49823b152676f8c5c9a2e6a20e0d32**. Use

* *Trace*: [the trace of the tensor](overlap_trace_action_dec26.md), blob
  **284a9a4bed0cebab61dec2d7a4937ac08386d964**,
* *Short*: [short distance](overlap_short_distance_dec25.md), blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
* *Algebra*: [the multiplet](overlap_supercharge_algebra_dec25.md), blob
  **5d6e73239bb2937d3225e85794f27910c7446791**,
* *Running*: [the running witness](overlap_running_witness_dec25.md), blob
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**,
* *Coinciding*: [coinciding points](overlap_coinciding_ward_dec25.md), blob
  **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**,
* *Step*: [one step for dimension four](overlap_composite_step_dec25.md), blob
  **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
* *Startup*: [the exact density](overlap_occupied_startup_dec24.md), blob
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**,
* *Reset*: [the integrated step](overlap_occupied_reset_dec24.md), blob
  **24c9d1a2838b102f244d857bf10b0a29ab61f043**,
* *Local*: [marked increments](overlap_division_local_dec24.md), blob
  **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**,
* *Trajectory*: [the couplings](overlap_occupied_trajectory_dec24.md), blob
  **861e6c03a5bd8857304e336f339076d1115f7b58**,
* *Stationary*: [the retained action](overlap_occupied_stationary_dec24.md), blob
  **be6db9289afcec35ad04616a858153b785a437dd**,
* *Window*: [the metric](overlap_window_gauge_dec25.md), blob **25bba83cdbfe256887b59afe61ea52c6561beb53**,
* *Target*: [the choice of the coupling](overlap_division_target_dec24.md), blob
  **6936a3f4221a396b3ca9ba879d862c113940fb99**, with §3 of [the hierarchy](overlap_antiperiodic_hierarchy_dec25.md), blob
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
* *Supercurrent*: [the conserved current](overlap_supercurrent_separated_dec25.md), blob
  **c7243f773b7215c5e43a3654569860108ad099b8**,
* *Older fields*: [the common functional](overlap_schedule_older_fields_dec26.md), blob
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**, and
* *Density*: [the index density](overlap_index_density_separated_dec27.md), blob
  **14948bf5509560b6dc919eb226cfba7070bbb6ba**.

By Algebra the supercurrent has a multiplet with an anomaly. The size of the anomaly is given by two numbers
$r,\bar r$, and its short-distance law contains the product $r\bar r\,\mathfrak b$. This number was not known. Here it
is computed:
$$
 \boxed{\ r\,\bar r\;\mathfrak b=\frac3{16\pi^4}\ },\qquad
   \Big(\log\frac1\rho\Big)^2\,\omega_\infty\big(\Theta_{\mu\mu}\,\Theta_{\nu\nu};F_\rho\big)\longrightarrow\frac9{\pi^4}\int\!\!\int\frac{F(x,y)}{|x-y|^8}\,\mathrm dx\,\mathrm dy .                  \tag{1}
$$
For the two-point function of the lattice index density this gives the value of the leading order of perturbation
theory (Corollary 2).

The value was proposed in [PR
1010](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1010). The proof there
differentiates the whole integration with a profile, and it leaves one step open: the accounting of the labels in this
derivative. The proof here is different and does not need this step. Only the derivative with a **constant** profile
is used. It is exact, because it is the derivative of the density in the coupling.

The result is conditional on the packets cited and on their November inputs. In particular it uses (31) of Trace, and
so the marked estimates at complex couplings. Spin is antiperiodic on all four axes. No grade is changed here.

## 1. Setting and idea

Take one box of Trace §1: a torus of side $d$, a real displacement $\delta^0$ with $D(\delta^0)>0$, and a subsequence
of cutoffs $N$ on which everything converges, also (19) there. $\omega_N$ and $\omega$ are the functional at $N$ and
its limit. $\theta=\Theta_{\mu\mu}$ is centered. $\mathsf M$ is the charged bilinear (6) there, and a prime is
$\partial_\delta$ at $\delta^0$. $C$ depends on the box, $C_\varepsilon$ also on $\varepsilon$. $p_q$ and
$x_q,t_q,\beta_q,r_q,w(x)$ are as in Short and Trace, with $\log p_q\le C(1+\log\log x_q)^2$.

By Reset (1) and Startup (1) the density at the level $t$, after the exact integration of the levels above it, is
$$
   \rho_t=e^{u_t}\,e^{-\beta_tS_t(U)-S^{\rm loop}_t(U)}\,E_H\big(e^{R_t}\mathcal P_t\big)\,v_t .                                        \tag{2}
$$
$S_t$ is the clipped gauge action with the unit coefficient. $R_t$ is the sum of the regular entries $E_t$ with their
good indicators. $\mathcal P_t$ is the sum over the packings with the exceptional entries $K_t$.
$S_t,S_t^{\rm loop},v_t$ and all tests do not depend on $\delta$. So the derivative of $\rho_t$ is given by
$\beta_t'$, $E_t'$, $K_t'$ and a number. The wave factors, the tags and the normalizations of the labels depend on
$\delta$ only through $E_t,K_t,u_t$ and the marked columns. $\beta_t'$ and the array $D_t$ below depend on $N$ before
the limit.

In the box the derivative of $\omega_N(\mathsf M\mathsf M)$ in $\delta$ can be computed at each level $t$. The
derivative of the density is one more label. Its main part is $-\beta_t'$ times the action $S_t$ at **this** level. By
symmetry it is a multiple $X_t$ of $\theta$ up to a null field. By (31) of Trace $X_t$ does not depend on the level in
the limit. So $\theta$ is known at the level $t$, with its normalization. Take $t$ a little above the scale of the
profiles. Then the theory between the two scales is free up to a small error, and the two-point function of $S_t$ is a
free one.

## 2. The derivative of the density is a label

Give the terms of $S_t$ the roots of their first plaquettes, averaged over the signed permutations. So
$S_t=\sum_oS_t^o$, and each $S_t^o$ is a sum of rows $S_Y$ with supports $Y\ni o$.

**Lemma 1.** *At each level $t\le N$ there is an even one-label array $D_t$ of the marked integration, covariant under
the group $\Gamma$ of Trace §2 and under translations, such that $\partial_\delta\rho_t$ is $\rho_t$ with the
increment $\sum_oD_t^o$, plus a number times $\rho_t$. It is the sum of $-\beta_t'S_t$ and of an array of size at most
$Cw(x_t)/r_t$. Its norm is at most $p_tt_t^2$.*

*Proof.* *The entries $E_t',K_t'$.* By Reset (1) and continuation §1, as cited in Trace §1, $E_t$ and $K_t$ are
holomorphic functions of $\beta_{t+1},\dots,\beta_N$. These couplings are functions of $\eta=\beta_t-c_t$ by (17) of
Trace, on $|\eta|\le\frac12r_t$. The norms are at most $w(x_t)$. By Cauchy's estimate and (18) there $E_t'$ and $K_t'$
have norms at most $Cw(x_t)/r_t$. They have the supports, slots, flags and covariances of $E_t$ and $K_t$, and the
short zeros. So they are marked increments in the sense of Local §1.

*The action.* Multiply $e^{R_t}\mathcal P_t$ by a row $S_Y$. The support $Y$ contains the neighborhoods of the relaxed
tests of its selectors, as for the unit classical atoms in Reset §2. So the good indicator of $Y$ implies the
selection, and the row is smooth there. Let $\mathcal F$ be the set of the flagged sites. If
$Y\cap\mathcal F=\varnothing$, the row is a regular increment with the good indicator of $Y$. If not, consider a
packing in $\mathcal P_t$. Its supports $X_i$ are disjoint, and its flag sets $J_i\subseteq X_i$ have exactly the
union $\mathcal F$. Join $Y$ with all $X_i$ that meet $Y$. Then
$$
   S_Y\,\mathcal P_t=\sum_{X'}K'_{X'}\;\mathcal P_t^{(X')},\qquad X'=Y\cup\bigcup_{X_i\cap Y\ne\varnothing}X_i,\quad J'=\bigcup_{X_i\cap Y\neq\varnothing}J_i,\quad
        K'_{X'}=S_Y\prod_{X_i\cap Y\neq\varnothing}K_{X_i} ,                                                                      \tag{3}
$$
where $\mathcal P_t^{(X')}$ is the sum over the packings of $\mathcal F\setminus J'$ with supports outside $X'$.
Indeed a flag in $Y$ belongs to some $J_i$, and then $X_i$ meets $Y$. So $J'=X'\cap\mathcal F$, and it is not empty.
(3) is an exact identity. So $K'$ is an exceptional increment.

*Size.* On good links $S_t$ is a sum of plaquette prices, of products of two curvature rows and of rows of higher
order, with coefficients that decay exponentially in the length. This costs $p_tt_t^2$ with six normalized
derivatives. $S_t$ is clipped: a flagged plaquette has the price $b_{\rm f}t_t\|1-U_p\|$ and not its square, by
Startup §2. So the rows with a flag are at most $p_tt_t$. In (3) there is at least one factor $K$. The sum over the
disjoint sets $X_i$ that meet $Y$ is at most $|Y|\,\|K_t\|\,e^{|Y|\,\|K_t\|}$, and $\|K_t\|\le Ce^{-cS_t^2}$. The
decay of the coefficients pays $|Y|$ and the cover. The arrays of Reset have the cover exponent one, and Short uses
two. One step of Local (2) gives any fixed exponent, so the arrays are used from the level $t-1$ on. $\square$

**The label with a profile.** For $f\in C^\infty$ let $D_t(f)$ be the label with the array $f(a_to)D_t^o$ at the level
$t$. This is a definition. $D_t(f)$ is integrated from the level $t$ downwards with the marked steps at $\delta^0$.
Only $D_t(1)$ is a derivative of the density. For a nonconstant profile no relation with a derivative is claimed or
used.

**Its vector.** By Lemma 2 (b) of Trace the space $\mathcal S$ of the $\Gamma$-invariant vectors of charge zero in
$\mathcal V$ has dimension two. The readings of $D_t$ and of its images at lower levels lie in $\mathcal S$. In
particular $P_3D_s(1)=0$ and $P_3D_s(\ell_\mu)=0$, because the neutral bilinears are a vector that is odd under
$\varpi$. Expand $D_t$ from the level $t$ downwards as in the proof of Lemma 4 of Trace, with $t$ in the place of $N$.
This proof uses only that the first array is covariant and bounded. It gives a vector $v_t^{(N)}\in\mathcal S$ with
$|v_t^{(N)}|\le C_\varepsilon L^{\varepsilon t}$, and the arrays of $D_t(f)$ and of the renormalized field
$O_N(v_t^{(N)};f)$ at the levels $s\le t$ differ by at most
$$
                           C\,\|D_t\|\,L^{-\frac13(t-s)}\,\|f\|_s .                                                               \tag{4}
$$

**The null direction.** By Lemma 4 of Trace the vector $\hat y_N\in\mathcal S$ of the equation of motion
$\mathsf Y_N$, with norm one, has limit points in $\mathcal N$ only. $\theta\in\mathcal S$ is not in $\mathcal N$. So
$\mathcal S\cap\mathcal N$ is a line. On a further subsequence $\hat y_N\to\hat y\in\mathcal N$, and
$$
     v_t^{(N)}=X_t^{(N)}\theta+Y_t^{(N)}\hat y_N\ \longrightarrow\ v_t=X_t\theta+Y_t\hat y ,\qquad |X_t|+|Y_t|\le C_\varepsilon L^{\varepsilon t} .               \tag{5}
$$

## 3. The number $X_t$

Let $f,g\ge0$ and $F_r$, $G_N(r)$, $\widehat G(\tau)$ be as in (15) of Trace, with $\tau=\log\frac1r$ in the place of
$t$.

**Lemma 2.** *There are numbers $c_t^{(N)}$ that do not depend on $r$ such that for $N\ge t$*
$$
  \partial_\delta\omega_N(\mathsf M\mathsf M;F_r)=\omega_N\big(T(O_N(v_t^{(N)})\,\mathsf M\,\mathsf M)(1\otimes F_r)\big)
          +c_t^{(N)}\,\omega_N(\mathsf M\mathsf M;F_r)+O\big(e^{C\tau}L^{-t/4}\big) .                                            \tag{6}
$$
*$T$ is the scheme of Lemma 5 of Trace.*

*Proof.* *One more label.* Let $A_t(1),A_t(2),A_t(12)$ be the arrays at the level $t$ of the bare operators
$\mathsf M(f_r)$, $\mathsf M(g_r)$ and of the pair, with the scalars of the levels above $t$. The integration is exact
for each $\delta$, with the auxiliary laws at this $\delta$. So for each $\delta$ near $\delta^0$ the unnormalized
value is the integral over the level $t$ of the coefficient of $\eta_1\eta_2$ in the density with the increments
$\sum\eta_IA_t(I)$. Differentiate it. The arrays $A_t(I)$ have a regular part and an exceptional part
$A^{\rm e}_t(I)$. The latter changes the packing coefficients to $\mathcal K_X=K_X+\sum_I\eta_IA^{\rm e}_t(I)_X$. (3)
holds with $\mathcal K$ in the place of $K$, since it is an identity for all packing coefficients. So a row of
$-\beta_t'S_t$ that meets a flag is joined with entries that may be marked. Let $\mathcal J_t[\,\cdot\,]$ be the sum
of $-\beta_t'S_Y\prod_i\mathcal K_{X_i}$ over the rows $Y$ and over the disjoint $X_i$ that meet $Y$, as in (3), and
let $[\,\cdot\,]_I$ be the coefficient of $\eta_I$. By Lemma 1 $\partial_\delta\omega_N(\mathsf M\mathsf M)$ is the
connected value in the label $0$ of the family
$$
     A_t(0)=D_t(1),\qquad A_t(0i)=\partial_\delta A_t(i)+[\mathcal J_t]_i,\qquad A_t(12),\qquad A_t(012)=\partial_\delta A_t(12)+[\mathcal J_t]_{12} .               \tag{7}
$$
$[\mathcal J_t]_i$ has exactly one factor $A^{\rm e}_t(i)$. $[\mathcal J_t]_{12}$ has one factor $A_t^{\rm e}(12)$, or
one factor $A^{\rm e}_t(1)$ and one factor $A_t^{\rm e}(2)$. All other factors are $K$. Below $t$ the family is
integrated at $\delta^0$, without subtractions. All integrals are over compact groups at a finite cutoff, with fixed
tests, so the derivative may be taken inside.

*Size of (7).* $A_t(i)$ is a fixed number times $\Lambda_t(\delta)D^{(3)}_t(\cdot)v_{\mathsf M}$ with
$\Lambda_t=\prod_{t\le j<N}\lambda_j$. By (21), (22) and (18) of Trace $|\partial_\delta\log\Lambda_t|\le C$. The
column $D_t^{(3)}$ is holomorphic in $\eta$ on $|\eta|\le\frac12r_t$ and bounded, so its derivative is at most
$C/r_t$. The part $[\mathcal J_t]_i$ is at most $p_tt_t$ times the size of $A_t(i)$ by the count in Lemma 1. It has
the same covariance and is linear in the profile. Hence $A_t(0i)$ is at most $C$ times the size of $A_t(i)$, that is
$C_\varepsilon L^{-(1-\varepsilon)t}$ on profiles of norm one. $A_t(12)$ divided by $\Lambda_t^2$ is holomorphic in
$\eta$ too. By the cover bound it is at most $C\exp(-cL^{19t/20}e^{-C\tau})$, with the scalars, and so is
$\partial_\delta A_t(12)$ up to a factor $C$. In $[\mathcal J_t]_{12}$ the support contains descendants of both
profiles, and a long row $Y$ has an exponentially small coefficient. So this part has the cover bound too.

*Comparison.* Let $B_s(I)$ be the arrays of $O_N(v_t^{(N)};1),\mathsf M(f_r),\mathsf M(g_r)$ in the scheme $T$. They
are the same as $A_s(I)$ if $0\notin I$. For $I=\{0\}$ the difference is (4). For $I=\{0,i\}$ the difference
$\Delta_s$ obeys the linear recursion with a forcing from (4) and $A(i)$, up to the subtractions of $T$. For $s\le t$
the forcing is at most
$$
   p_s\,C_\varepsilon L^{\varepsilon t-\frac13(t-s)}\,L^{-(1-\varepsilon)s}\le C_\varepsilon L^{-(\frac13-\varepsilon)t}L^{-(\frac23-2\varepsilon)s} ,
$$
which is (14) of Trace with $t$ in the place of $N$. The start is $|\Delta_t|\le C_\varepsilon L^{-(1-\varepsilon)t}$,
by the size of (7) and by the bound of $T$. The subtractions are in the dimension three only. So as in the proof of
Lemma 5 of Trace
$$
     \Delta_s=\text{the array of }c_t^{(N)}\,\mathsf M(f_i)\ +\ \text{an array that is at most }C_\varepsilon L^{-(\frac13-3\varepsilon)t}\text{ at the level zero}.          \tag{8}
$$
The first term collects the readings of dimension three at all levels, which are one field. The two bilinears of
charge two and the covariance under $\varpi$ make it a multiple of $\mathsf M$. The number does not depend on the
profile: the subtracted reading of dimension three is the value at the constant profile. The readings at $\ell_\mu$
have dimension four and are not subtracted, by Lemma 1 (a) of Coinciding. The readings of dimension four of the start
cost $L^{(\frac1{10}+\varepsilon)t}L^{-(1-\varepsilon)t}$ at the level zero, which is less.

*Sets with both bilinears.* They have the cover bound. It pays all powers of $L^s$ for $L^{19s/20}\ge e^{C\tau}$, and
the other levels cost $e^{C\tau}$. Insert (8) in the recursion of these sets. The first term gives the arrays of
$c_t^{(N)}\mathsf M(f_r)\mathsf M(g_r)$ for $i=1$ and for $i=2$, so a multiple of $\omega_N(\mathsf M\mathsf M;F_r)$.
The rest is at most $C_\varepsilon e^{C\tau}L^{-(\frac13-3\varepsilon)t}$ at the level zero, and this bounds the value
by Trace §1. The numbers from single labels drop out, since only connected values in the label $0$ occur. $\square$

**Proposition 1.** *With $\varkappa=\frac{\pi^2}3\beta_\infty'$ of (31) of Trace*
$$
                                       X_t=-\varkappa+O(t\,L^{-c\,t})\qquad(t\to\infty),\qquad c>0 .                                  \tag{9}
$$

*Proof.* *The null part.* Lemma 5 of Trace treats $O_N(\hat y_N;1)$ as well: this field is $\mathsf Y_N(1)$ divided by
a number and an array of the third kind there. By (8) of Trace the first one gives a number times
$\omega_N(\mathsf M\mathsf M)$. So
$$
    \omega_N\big(T(O_N(\hat y_N)\mathsf M\mathsf M)(1\otimes F_r)\big)=\hat c_N\,\omega_N(\mathsf M\mathsf M;F_r)+O(e^{C\tau}L^{-N/4}) .                  \tag{10}
$$

*The limit.* Let $N\to\infty$ in (6) at fixed $t$ and $r$. All numbers are bounded, in this order: $\hat c_N$ by (10),
since the product $T$ is bounded; $X_t^{(N)},Y_t^{(N)}$ by (5); the left side of (6) by (25) of Trace; then
$c_t^{(N)}$, since $\omega_N(\mathsf M\mathsf M;F_r)$ has a limit that is not zero at one small $r$. With (26) of
Trace for the term with $\theta$, on a further subsequence,
$$
   \widehat G'=-X_t\,\partial_\tau\widehat G+C_t\,\widehat G+O\big(C_\varepsilon L^{\varepsilon t}e^{-27\tau/10}+e^{C\tau}L^{-t/4}\big)            \tag{11}
$$
with a number $C_t$. By (31) of Trace $\widehat G'=\varkappa\,\partial_\tau\widehat G+O(e^{-27\tau/10})$. Subtract,
and divide by $\widehat G\ge c\tau^{-2}$:
$$
    (X_t+\varkappa)\,\partial_\tau\log\widehat G=C_t+O(L^{-2ct})\qquad(T\le\tau\le4T),\qquad T=\kappa t .                                   \tag{12}
$$
The order of the choices is as follows. The $\varepsilon$ in (6) is fixed first, and with it $C$ in $e^{C\tau}$. Then
$\kappa>0$ is so small that $4C\kappa\le\frac18\log L$. Then the $\varepsilon$ of $L^{\varepsilon t}$ in (11), which
comes from (5), is small compared with $\kappa$.

*Two scales.* By (16) of Trace $\tau^2\widehat G$ has a positive limit. So $\log\widehat G$ changes by $-2\log2+o(1)$
between $T$ and $2T$, and by the same number between $2T$ and $4T$. The second interval is twice as long. Integrate
(12) over both. Twice the first equation minus the second is
$$
             (X_t+\varkappa)\,\big(-2\log2+o(1)\big)=O(t\,L^{-2ct}) .                                                         \tag{13}
$$
$\square$

So modulo null fields $D_t$ is $X_t\theta$ with $X_t\to-\varkappa$, up to an array that decreases like $L^{-(t-s)/3}$.
The action density $S_t$ differs from $-D_t/\beta'_t$ by the array of $E_t',K_t'$ in Lemma 1, of relative size
$p_tx_t^{-1}(1+\log x_t)^{30}$. At $t=N$ compare (11) of Trace.

*Remark.* The step from (11) to (9) uses that $\widehat G$ is not a power of $r$. In a theory without the logarithm
the two unknown numbers $X_t$ and $C_t$ could not be separated in this way.

## 4. The two-point function of the trace

For $f,g\in C_c^\infty(|x|<1)$ with disjoint supports put
$$
         \mathcal G(f,g)=\frac9{\pi^4}\int\!\!\int\frac{f(x)\,g(y)}{|x-y|^8}\,\mathrm dx\,\mathrm dy .                                \tag{14}
$$

**Theorem 1.** *In the box, for $f^{(q)},g^{(q)}$ as in Short §1 with any centers,*
$$
         \lim_{q\to\infty}\beta_q^2\,\omega\big(\theta(f^{(q)})\,\theta(g^{(q)})\big)=\frac9{\pi^4}\,\mathcal G(f,g) .                              \tag{15}
$$

*Proof.* Let $0<u<1$, $K=\lceil(\log x_q)^u\rceil$ and $t=q+2K$. $\hat y$ is a null vector. So for the limit
$N\to\infty$ at fixed $q$
$$
    X_t^2\;\omega\big(\theta(f^{(q)})\theta(g^{(q)})\big)=\omega\big(O(v_t;f^{(q)})\,O(v_t;g^{(q)})\big)
                =\lim_{N\to\infty}\omega_N\big(O_N(v_t^{(N)};f^{(q)})\,O_N(v_t^{(N)};g^{(q)})\big),                               \tag{16}
$$
with centered fields. By (9) and (5) it remains to compute the right side times $\beta_q^2$.

*Reduction to scalars.* Multiply both labels by $\beta_q$. By Lemma 1 $\beta_q\|D_t\|\le p_q$. The norm in Short is
fixed at the level $q$, and here it is fixed at $t$. By (12) of Step the change costs at most
$C_\varepsilon L^{2\varepsilon K}$ for each label. Fix $\varepsilon=\frac1{24}$. So the labels are as in Short §2,
with norms at most $p_qL^{2\varepsilon K}$. In Lemma 1 (b) there $K_0$ is now chosen with $E_s\ge C\log p_q+CK+C(s-q)$
for $s\ge q+K_0$. Still $K_0\le C(1+\log\log x_q)$, since $K\le1+(\log x_q)^u$, and $2K\ge4K_0$ for large $q$. By (4)
of Trace the value on the right of (16) is the total scalar $w_{12}$ of the pair, up to
$p_qL^{4\varepsilon K-29q/10}$.

*Start at $t$.* Compare with the family that starts at the level $t$ with $\beta_qD_t(f^{(q)})$, $\beta_qD_t(g^{(q)})$
and without an array for the pair. For $s\le t$ the one-label arrays differ by (4), so by at most
$p_qL^{2\varepsilon K-(t-s)/3}$. For $s\le q+K_0$ this is at most $p_qL^{2\varepsilon K-2K/3}$, because
$L^{K_0}\le p_q$ up to a change of $p_q$. The pair of the renormalized fields has at the levels $s\ge q+K_0$ arrays
and scalars of size at most $e^{-E_s}$, by (b) there. So the proof of Lemma 2 of Short applies, with the rate
$\frac13$ of (4) in the place of the rate $\frac1{20}$ there. In each product one factor is a difference and the other
is at most $p_qL^{2\varepsilon K}$. Hence
$$
                 |w_{12}-\widetilde w_{12}|\le p_q\,L^{-(\frac23-4\varepsilon)K}=p_q\,L^{-K/2} .                                                                 \tag{17}
$$

*The form at $t$.* By Stationary §§3–4 the quadratic part of $S_t$ in the logarithms of the links is
$\frac12t_t^2\langle\mathrm du,H_t\,\mathrm du\rangle$, in the inner product $-\frac12\operatorname{Tr}$. The metric
$H_t$ has rows that decay exponentially, uniformly in $t$ and $N$, and $H_t(0)=1$. The other terms on good links are
at most $p_tt_t^3$. The terms with a flag have the factor $e^{-cS_t^2}$. So with the notation (12a)–(12c) of Short
$$
   \beta_qD_t(f^{(q)})=\mathcal CP_t+R_t,\qquad P_t^o=-\beta_q\beta_t'\,f^{(q)}(a_to)\,\tfrac12t_t^2\,\langle\mathrm du,H_t\,\mathrm du\rangle^o ,        \tag{18}
$$
with $|P_t|_\kappa\le p_q$ and $|R_t|\le p_q\{t_q+\beta_qw(x_t)/r_t\}\le p_q\,(1+\log x_q)^{30}\,x_q^{-1/2}$. The last
bound holds since $w(x_t)/r_t\le p_qx_q^{-2}(1+\log x_t)^{30}$. The sums over the roots cost $L^{8K}$.

*The window.* Now §6 of Short applies to the forms (18) in the place of the stencils. Lemma 3 there is for all model
forms. It keeps the error of the $3K$ steps from $t$ to $q-K$ below $p_q^{CK}x_q^{-1/2}(1+\log x_q)^{30}$, which tends
to zero since $u<1$. The scalars of the lower steps are at most $p_qL^{4\varepsilon K-29K/10}$. By Lemma 4 there
$$
        \widetilde w_{12}=\big\langle P_t(f^{(q)})\,;P_t(g^{(q)})\big\rangle_t^{\rm c}+o(1) .                                   \tag{19}
$$

*The free value.* In $\langle\ \rangle_t$ the field $t_t\mathrm du$ is Gaussian with the covariance (15) of Short. Its
symbol is $\beta_q^{-1}$ times the Maxwell symbol, up to a remainder of relative order $|k|$. Put
$\varepsilon=a_t/a_q=L^{-2K}$. The two forms have a lattice distance of at least $\delta_1/\varepsilon$. The rows of
$H_t$ are summable with their first moments, and $H_t(0)=1$. So $\langle\mathrm du,H_t\mathrm du\rangle^o$ may be
replaced by the square at one point, with a relative error $O(\varepsilon)$. For three orthonormal colors and the
propagator $\delta_{\mu\nu}/(4\pi^2|x|^2)$ the six curvatures have
$$
  \langle F_p(x)F_{p'}(0)\rangle=\frac{c_{pp'}(x)}{4\pi^2},\qquad\sum_{p,p'}c_{pp'}(x)^2=\frac{96}{|x|^8},\qquad
   \Big\langle\tfrac12\sum F^2(x)\,;\tfrac12\sum F^2(0)\Big\rangle=\tfrac14\cdot2\cdot3\cdot\frac{96}{16\pi^4|x|^8}=\frac9{\pi^4|x|^8} .        \tag{20}
$$
The sums over the roots give $\varepsilon^{-8}$, and the two propagators give $\varepsilon^8$. So (19) tends to
$(\beta'_\infty)^2\,\mathcal G(f,g)$. Divide by $X_t^2\to\varkappa^2=(\frac{\pi^2}3)^2(\beta'_\infty)^2$. $\square$

The numbers $\beta_t'$ cancel, as they must. The result does not depend on the scheme of the gauge integration.

**Corollary 1 (the lattice action density).** *With (34) of Trace, for each box,*
$$
          \lim_{q\to\infty}\beta_q^2\lim_{N\to\infty}\omega_N^{\rm c}\big(\mathsf P_N(f^{(q)});\mathsf P_N(g^{(q)})\big)=\mathcal G(f,g) .                         \tag{21}
$$

This is formula (5) in §4 of the candidate note of PR 1010.

## 5. The constant

**Theorem 2.** *(a) In each box of §1 the numbers of the multiplet obey $r_d\bar r_d\,\mathfrak b_d=\frac3{16\pi^4}$.*

*(b) In four-space (1) holds, for the functional with the fixed ratio and for the common functional.*

*Proof.* (a) By (17) of Running $\beta_q=\frac3{\pi^2}\log\frac1{a_q}\,(1+o(1))$. So (15) gives
$$
      \Big(\log\frac1{a_q}\Big)^2\,\omega\big(\theta(f^{(q)})\theta(g^{(q)})\big)\to\frac{\pi^4}9\cdot\frac9{\pi^4}\,\mathcal G(f,g)=\mathcal G(f,g) .                    \tag{22}
$$
By (18) of Algebra $\theta=\frac12(\mathsf X+\bar{\mathsf X})$. By Corollary 2 there the two mixed products give
$96\,r\bar r\,\mathfrak b$ each, and the other two give zero. Corollary 2 states the order $\mathsf X\bar{\mathsf X}$.
The other order follows, since both fields are even. This holds in the box: the proofs of (40) and (41) there use
Translations, Theorems 1 and 2, (23), (27) and the witness note. Each of these has a row in the table of Trace §1, or
(4) of Trace takes the place of the filled torus. So the limit in (22) is also
$\frac{2\cdot96}4\,r_d\bar r_d\,\mathfrak b_d\int\!\!\int fg\,|x-y|^{-8}$. Hence
$48\,r_d\bar r_d\,\mathfrak b_d=\frac9{\pi^4}$.

(b) *One coupling for all periods.* By Target §2, with §3 of the hierarchy note, there is one displacement $\delta^0$
in the interval of Trace §1 such that $D(\delta^0)>0$ at every fixed period, and one sequence of periods on which the
bounds are uniform. $\omega_\infty$ is the limit $d\to\infty$ of the functionals $\omega_d$ on this sequence.

*$\mathfrak b_d\to\mathfrak b$.* By (22) of Running $\mathfrak b_d=\frac{a_0^6\beta_0^2}{3h^4}K_{\infty,d}^{-2}$. The
logarithms of $K_{q,d}$ converge for $q\to\infty$ uniformly in the period, and for each $q$ they converge along the
periods.

*$r_d\bar r_d\to r\bar r$.* Let $J^{(d)},\bar J^{(d)}$ be the conserved currents in the box, with the unit vectors
$u_d$ of Supercurrent, Theorem 3. $\varphi,\bar\varphi$ are fixed labels, up to the matrices $\mathsf G_\infty$ of
(15) of Running, which also converge. By Theorem 4 of Supercurrent $u_d\to u_\infty$ on the sequence, and $u_\infty$
gives the current $J$ in four-space. If $J$ and $\bar J$ are multiplied by numbers, $r\bar r$ does not change. By
Theorem 2 of Algebra, for disjoint supports of $f,g$,
$$
     \omega_d\big(J^{(d)}_{[\beta|\dot\beta|\alpha]}(f)\;\bar J^{(d)}_{\gamma[\dot\gamma\dot\delta]}(g)\big)
         =r_d\bar r_d\;\epsilon_{\alpha\beta}\,\epsilon_{\dot\delta\dot\gamma}\;\omega_d\big(\bar\Lambda^{(d)}_{\dot\beta}(f)\,\Lambda^{(d)}_\gamma(g)\big) .                                    \tag{23}
$$
The left side is a value of two currents at a positive distance. On the right $\Lambda,\bar\Lambda$ are fluxes of the
currents around $\varphi,\bar\varphi$. With one cutoff for each flux the right side is a value of four fields at
positive distances. So both sides converge for $d\to\infty$. The value on the right is not zero in $\omega_\infty$ for
some $f,g$: by (40) and (14) of Algebra it is at short distance a derivative of the two-point function of
$\varphi,\bar\varphi$, and $\mathfrak b>0$. So $r_d\bar r_d\to r\bar r$.

With (a) this gives $r\bar r\,\mathfrak b=\frac3{16\pi^4}$. The second part of (1) is Corollary 2 of Algebra with this
number. By Older fields all these fields and their products at separated points are the same in the common functional.
$\square$

The rates in §§3–4 depend on the box. The proof uses no uniformity of them. It uses that the constant is the same
number in each box.

**Corollary 2 (the index density).** *For the function $\mathcal Q(\rho)$ of Corollary 1 of Density, that is for one
quarter of the lattice index density,*
$$
     \Big(\log\frac1\rho\Big)^2\,\mathcal Q(\rho)\longrightarrow-\frac1{4\pi^4}\int\!\!\int\frac{F_0(x,y)}{|x-y|^8}\,\mathrm dx\,\mathrm dy .                       \tag{24}
$$

*Proof.* $-\frac43\cdot\frac3{16\pi^4}$ in (8) of Density. $\square$

(24) is a statement on the lattice measure, on a function of the links alone. Its right side is the leading order of
perturbation theory for the topological density $\frac{g^2}{32\pi^2}F\widetilde F$ with the running coupling, see
"Meaning" in §5 of Density. No perturbative expansion of a correlation function is used. The one-loop coefficient
$\frac3{\pi^2}$ comes from the determinants in the running packets.

**A check of the multiplet.** The same number follows from two free computations. At equal coupling the free two-point
function of the topological density is $-\frac1{36}$ times that of $\frac3{\pi^2}$ times the action density. By
Algebra the ratio of the laws of $\frac14\partial\!\cdot\!R$ and of $\theta$ is $-\frac43:48=-\frac1{36}$. So the
chiral anomaly and the trace anomaly have the ratio that supersymmetry demands. This was not used in the proof. The
checker verifies it.

## 6. What this gives and what it does not

* **E13.2, E15.2.** The anomaly in the multiplet now has a known size: only the product $r\bar r$ in the normalization
  of $\varphi,\bar\varphi$ by $\mathfrak b$ is defined without a convention, and this product is computed. It replaces
  the inequality $r\bar r\,\mathfrak b>0$ of Algebra.
* It gives the leading law at short distance only. There is no rate, no coefficient of relative order $g^2$, and no
  statement beyond the logarithms.
* It gives nothing at coinciding points, so no susceptibility and no vacuum energy.
* It does not treat measured links or elementary gluino rows. No acceptance item of E13.2 or E15.2 is met by this
  alone. **No grade is proposed here.**
* The identification of the label $D_t(f)$ with a multiple of $\theta(f)$ holds beside separated fields. No statement
  is made on its products at coinciding points.

## 7. Finite check

    python3 -I -B -W error check_overlap_trace_constant_dec27.py

It makes 1252 comparisons. Two blocks use floating point, the others exact rational numbers.

* (20) at six rational points by exact differentiation, also for the dual density and in the color basis of Short.
* The price $\frac18t^2|\mathrm du|^2$ of a plaquette with four noncommuting links.
* The numbers $48,-\frac{64}3,-\frac43,\frac3{16\pi^4},-\frac1{4\pi^4}$ and the ratio $-\frac1{36}$, from both sides.
* The identity (3) on six sites, for all $64$ sets of flags and random entries.
* (3) and (7) with marked packing coefficients on five sites, for all sets of flags. The family without
  $[\mathcal J_t]$ fails there.
* The rule for three labels: the derivative of a normalized value against the sum over the partitions.
* A flow with two couplings, where the response is the same number at each level although the tangent changes.
* The elimination in (12), (13), and that a pure power does not determine $X_t$ (floating point).
* A free lattice Maxwell field on $28^4$ sites: the constant in (20) for the plaquette action, and that a change of
  the metric with $H(0)=1$ does not change it (floating point).

No interacting functional is tested.

## 8. Review

An independent Claude agent tried to refute the first version. It is of the same model family as the author. It
confirmed the value and the numbers in §5, and it found the following points, which are repaired.

* The family (7) was wrong. It did not contain the terms $[\mathcal J_t]_I$, in which a row of the action joins a
  marked exceptional entry. An exact model showed it. The new terms have the same bound, so (6), (8), (9) and (15) do
  not change.
* Theorem 1 mixed two levels of the norm, and the rate $L^{-K/20}$ in (17) did not follow. Now the cost is kept, and
  the rate of (4) is used.
* The supports of the rows did not contain the tests of the selectors.
* The statement on the action density after Proposition 1 left out the array of $E_t',K_t'$.
* The profile independence of $c_t^{(N)}$, the order of the bounds in Proposition 1, the cover exponents and one use
  of the table in Trace had no sufficient reason.
* Some comparisons of the checker could not fail. They are removed.

The author of this note checked each point. The repaired text was not read again. The proofs inside the packets, the
marked estimates at complex couplings behind (31) of Trace and Lemma 3 of Short were not checked again by the agent. A
reading by another model family is asked for, first of Lemma 2 and of (17).

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
