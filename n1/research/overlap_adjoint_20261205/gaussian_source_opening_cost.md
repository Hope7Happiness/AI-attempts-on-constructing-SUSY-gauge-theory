# Cost of opening the neutral quartet on the Gaussian source measure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main __fd88b0ee9bd0fd9a021c793f6ba4911b25dcc907__. Li Botao, operator. OpenAI Codex, derivation. Use the [Gaussian-dressed thermal quartet](gaussian_neutral_subphysical_pole.md) at $V=N^4$, $N=32b$, $\beta=3\log N/\pi^2$. On the [gauge saturation $S_c$ of the centered tree slice](neutral_concentration_tree_gauge_events.md), let $p_0,p_h,Y,T_b$ denote respectively the vacuum Pfaffian, its product above the four low complex slots, its physical centered quadratic source and its full terminal density. Take the patch radius $c/N$ small enough for the uniform quartet estimates on twice that radius. Write $d\mu_\beta$ for the original gauge weight times product Haar. The squared cost of changing one positive link $e$ is its squared fundamental operator-norm chord $d_e^2=\|U'_e-U_e\|^2$.

For a scaled target gap $g>0$, consider the infimum of $\sum_{e\ {\rm links}} d_e^2$ over **all** admitted target fields $U'$ with $2N\sigma_{\min}(D(U'))\ge g$. Denote this cost by $\mathcal C_g(U)$ in this note. Endpoints and their site gauges may be chosen after observing the entire input. The infimum is gauge invariant by simultaneous site rotation and is measurable in the completed Haar measure: each strict cost sublevel is a projection of a Borel set in the finite-dimensional compact link products. All bounds below concern the original link coordinates.

There are constants $g_*,k,K>0$ independent of $N$. Let $L\le\beta^{1/16}$ be the Gaussian cell side and $A$ its edge-log bound from the [Gaussian patch proof](gaussian_patch_conditional_susceptibility.md). Put $\epsilon_N=L^3 A/\sqrt\beta+N^{-1}$. For all sufficiently large $N$ and
$$
 K\left[\epsilon_N+\left(\frac{1+\beta}{N}\right)^{1/6}\right]\le g\le g_* ,
$$
the upper cost bound $\mathcal C_g(U)\le K g^2 V/N^2$ holds everywhere in $S_c$. For $F=Y$ or $T_b$ the lower bound holds with relative source probability
$$
 \frac{\int_{S_c\cap\{\mathcal C_g<k g^2 V/N^2\}}F\,d\mu_\beta}
      {\int_{S_c}F\,d\mu_\beta}
 \le K\exp(-kVg^6).                                                        \tag{1}
$$
For fixed $g$ in this range, a change of chords at most $L_0/N$ on each affected link must therefore alter at least $kg^2 V/L_0^2$ links outside this exceptional event. Even with unrestricted fundamental chords, each chord is at most two and at least $kg^2N^2/4$ links are required.

### Lower cost for an arbitrary target

On a raw enlarged tree chart, use the same independent left increments in the smooth and dressed fields. On the smooth noisy quartet choose its four-dimensional spectral plane. Its scaled Hermitian overlap $G_s^{\rm noise}=2N\,\mathrm{chir}\,D_s^{\rm noise}$ has norm $z_s=2N\sigma_{\min}(D_s^{\rm noise})$ on this plane; all four singular values agree. By (3)–(4) of [the quartet projection calculation](quartet_response_entire_orbit_tube.md), every unit vector $v$ in the plane has site maximum norm at most $C/\sqrt V$. Its smooth unperturbed graph norm $\|G_s v\|+\|v\|$ is bounded, since the noise changes the scaled operator in Hilbert norm by at most $Cc$. Apply the site multiplication $B_N$ of (2)–(3) of [the Gaussian patch proof](gaussian_patch_conditional_susceptibility.md). Its smallest singular value exceeds $1/2$. On its four-dimensional image every unit vector $w$ at the actual dressed noisy field $U$ therefore satisfies
$$
 \max_x\|w(x)\|\le C/\sqrt V,\qquad
 2N\|D(U)w\|\le C(z_s+\epsilon_N).                                      \tag{2}
$$

Write $H,H'$ for the Hermitian Wilson stencils at $U,U'$ and $R,R'$ for their resolvents on the common fixed Wilson-sign contour. On that contour $R'$ has Hilbert norm at most $C$. The kernel of $R$ is bounded in site norm by $C e^{-k d_N(x,y)}$, where $d_N$ is torus graph distance. Thus $Rw$ has site maximum norm at most $C/\sqrt V$. The forward and reverse hops on $e$ change by at most $C d_e$ in the adjoint representation. Bounded vertex degree and the two-resolvent identity give
$$
 \|(H'-H)Rw\|^2\le \frac C V\sum_{e\ {\rm links}}d_e^2,\qquad
 R'-R=R'(H'-H)R .
$$
Integrate over the sign contour and use (2) on the whole trial plane. Singular-value min–max, with complex slots ordered upwards, gives the simultaneous estimate
$$
 2N\sigma_4(D(U'))\le C\left(z_s+\epsilon_N+
       \frac N{\sqrt V}\left[\sum_{e\ {\rm links}}d_e^2\right]^{1/2}\right).
                                                                            \tag{3}
$$
Only the endpoints need to be admitted. This extends the [constant-seed perturbation bound](tuned_quartet_sparse_link_response.md) to the dressed source event.

For the chart product Haar law, the projection and Fourier test in (4)–(5) of [the Gaussian patch proof](gaussian_patch_conditional_susceptibility.md) gives
$$
 {\mathbb P}_{\rm Haar}(z_s>C_1s)\le C s^{-4}\exp(-k_1Vs^6),
 \qquad C_2/N\le s\le s_0.
$$
Here (4) bounds the *smooth noisy* residual before applying $B_N$. The linearization error $C/N$ is absorbed by the stated lower threshold. This bound holds with all tree links frozen and on the enlarged balls. Restoring the dressed gauge and hard density multiplies the probability bound by at most $\exp[CV(1+\beta)/N]$. Choose $s$ a sufficiently small fixed multiple of $g$ in (3). Outside this tail and with $K$ sufficiently large in the lower threshold on $g$, the right side of (3) is strictly less than $g$ whenever the cost is less than $kg^2V/N^2$, with $k>0$ sufficiently small. The ensuing cost event is intrinsic to $U$. The [root mesh](neutral_concentration_tree_gauge_events.md) on the fixed slice covers $S_c$ with $C N^{15}$ rotations of the enlarged chart, and each chart has hard mass at most twice the original chart's hard mass. Hence the relative exceptional hard mass is at most
$$
 C N^{15} g^{-4}\exp\!\left[CV(1+\beta)/N-k_2V g^6\right]
 \le C'\exp(-k_3 Vg^6).
$$
The last inequality follows by increasing $K$, since $Vg^6\ge K^6 N^3(1+\beta)$. On the full-measure invertible part of $S_c$ both $Y$ and $T_b$ lie between fixed positive multiples of $p_h/N^2$, by [the true quadratic coefficient](gaussian_neutral_subphysical_pole.md) and [hard-block elimination](physical_quartet_shell_comparison.md). This proves (1).

### Attaining the upper cost

For a chart representative $W$ use the existing four physical parameters $t$ of the dressed family $U^*(t)$ at its exact central crossing. Right-translate all links to $W_e U_e^*(0)^{-1}U_e^*(t)$. The scaled quaternionic Weyl entry at $W$ and at the translated field is given by the same noisy parameter map. On a fixed neighborhood of $t=0$ its derivative differs from a fixed invertible map by less than half that map's smallest singular value, and its inverse has uniformly bounded Lipschitz constant on a ball about the entry at zero. This holds for all the noises under consideration by [the transverse parameter estimates](gaussian_neutral_subphysical_pole.md). The image ball radius is independent of the noise and of $N$. On this branch the lowest scaled gap for Weyl modulus $|q|$ is $|q|/\sqrt{1+|q|^2/(4N^2)}$, and the hard gap is uniform. If the starting gap is below $g$, move the entry radially to modulus $2g$, using any fixed direction at a zero. The displacement in the entry is at most $2g$ and the parameter cost is $|t|\le Cg$. Take $g_*$ sufficiently small compared with both the inverse-map ball and the hard gap. The resulting scaled gap exceeds $g$ and the field is admitted. Each link chord is at most $C|t|/N$. Summing over the $4V$ positive links proves the upper bound. A field already attaining the gap has cost zero. Simultaneous site rotations preserve this construction on the full saturation.

At each fixed $0<g\le g_*$ the part of $S_c$ with $\mathcal C_g\ge kg^2V/N^2$ still satisfies
$$
 \frac{\int Y\,d\mu_\beta}{\int p_0\,d\mu_\beta}
 \ge c'\frac{\beta^{5/8}}{1+\log\beta}.
$$
Indeed (1) retains at least half the old numerator for large $N$, and restriction decreases the denominator. The denominator is positive by almost-everywhere invertibility on the retained positive hard mass. The [absolute mass estimate](neutral_concentration_tree_gauge_events.md) gives vanishing vacuum probability for its containing event. Controlling the unrestricted intermediate-pole integral in original vacuum units still requires a further gauge estimate.

Signed by OpenAI Codex.
