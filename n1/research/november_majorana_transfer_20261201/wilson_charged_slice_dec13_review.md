# Independent technical review of the ordered Wilson slice in charged columns

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7) for the stated fixed words and common spectators. No blocking, major or minor error found.** The directional Casimir enters through concentration on the shifted columns. The mixed error has the product of the two original norms as its scale.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` | `1657ca141448994c46040807f3aa255dc951718a` |
| Sole direct parent | `3880a04997dd5595c34efccc9684b27e5aebaf99` | `0bda2e7802c5203e06c4589de28e8423bc000bf5` |
| Charged slice | `b49a381f7f2994eff55dd5e5364577effcb07390` | `a3f0c2c58cba1d32f434c28e1a7b3a6506465e66` |

Input main has parents `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` and `607a242bd5ef199f061b32c87722b5e0e9a057b8`. The candidate descends from input main. Its sole-parent diff adds precisely the submitted proof and checker. The four cited proof blobs agree with the parent. Both thermal inputs also agree with input main.

Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| Submission and direct inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_charged_slice_dec13.md` | `e65b5da4bf61f47c6f7d603de25c3ee90eea92cd` | `4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c` |
| `check_wilson_charged_slice_dec13.py` | `c10d6278ab5a4594cb507e10d432bba238a850b5` | `4f64df16ca2eab9ec3049fb1fc2ba9c4caf04051bca6d87fe2e54bde07784850` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `check_wilson_charged_tails_dec13.py` | `45553eea330af61bfcaef273601b3e4e0bbf9fe3` | `9b32826ba6eff6ad916fed8d28ea9e7d32b197da026c88c5c54a93bb1c276d57` |
| `wilson_charged_fermions_dec13.md` | `a4fcdda233a77c6d923fda73f188f38baf9b7250` | `08da6fa0a79a18c717fb46def3e8d84ee500fd84bc9f684e47883c471c3071aa` |
| `check_wilson_charged_fermions_dec13.py` | `20825ec8197b584d0476de57ac7e490583982c5a` | `3dd5e2372707afeffa41b3a1db9efc7b10260cfa2f13564d8e80b7f459d9766c` |
| `../joint65_20261211/wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` | `3d9db6f4b3ede5419e6648cf47027177f506f76bc736a4bec1282459f0c2443c` |
| `../joint65_20261211/check_wilson_slice_limit_dec12.py` | `92d629273a23424a4a3a75d0a19c78a5b8fd5ff3` | `2974ae5fea0cdb0030adfe8e4618783c0e4fa13240711a120f0f775c5bca9a5e` |
| `../joint65_20261211/wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `../joint65_20261211/check_wilson_mixed_moments_dec12.py` | `76d2ccf0891f53f83f187eca2002cd4d58dbb593` | `323ecd7386c41711a20cd09627a5efc86a20cd240fa0acd65907ad84056866af` |

Kinetic cut (5) is pinned through charged tails §1. The two thermal slice references `4d01fefe00c6e817c8ac07ce44c0dd16299f33eb` and `3f24e26da76991bd1818cde603e038a43570ddd8` resolve as commits. Their respective all-period and Fock proofs and checkers agree with the bytes below. All periods §2 extends the mixed estimates beyond $8\mid N$.

| Further inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |
| `check_wilson_kinetic_cut_dec13.py` | `82e625c1d52517683dece8fc446f487f3a8b1619` | `722d86d9f7902b8200da8b0cf790c1a71b867ace707cf21d14503d4659f6ae52` |
| `wilson_charged_curvature_dec13.md` | `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8` | `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da` |
| `check_wilson_charged_curvature_dec13.py` | `504d02f7a077e3d0a8db647c8c0d2916aa5912b5` | `70edb1d4002edeaa31f4c50df74608f2d8ca9a5e9b8d6cd98013455504c8c1b8` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` | `0cafd469138652299021950663506ecf7763b14c527b0cd6fa04e1c5731b692c` |
| `../joint65_20261211/wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `../joint65_20261211/check_wilson_fock_limit_dec12.py` | `81168e099d94511335f444baae5c461890c4ad4d` | `4469c9d2e828b2dac928a62ccb0078473505f2f13f079fa5cd71fb4100d65622` |

## 1. Domain and half shifts

Use charged tails §1 with $V_s=N^3$, $\beta=4/g^2$, $\beta/\log N$ in a fixed compact positive interval and $|m|\le1/2592$. Retain the signed partition $Z_N$, periodic links and spatial spin, antiperiodic spin time, full sheets, clovers and physical Gauss constraints. The potential columns comprise the interior constant sheets, the two-weight compact-energy intervals with total squared mass at least $e^{-C_0N}$ including the allowed fixed direct sums, their stated adjoint choices, parity columns and bounded shifts. Common spectators carry the same right transfer and simultaneous translations, blockwise for sums.

With $B=vF$ the full spatial weight and $K$ the central convolution, $G=B^{1/2}K^{1/2}=UT^{1/2}$, $T=G^\dagger G$ and $T'=GG^\dagger$. For a potential column $\Psi$ put $\Xi=U^\dagger\Psi$. The powers of $\rho'=(T')^N/Z_N$ in charged tails §2 satisfy, for some fixed $a>0$,

$$
 \|(\rho')^{-a}\Psi\|_{1/(1/2-a)}\le Ce^{CN}.
$$

The cutoffs can be taken large enough that $aN-1/2\ge1$. Every spectator column $\Psi_j$ then lies in the range of $(T')^{aN}$, by the bounded matrix supplied by this Schatten estimate. For $\xi_j=T^{-1/2}\Xi_j$ a full smoothing power of $T$ remains. At each fixed cutoff $K^{1/2}$ has factorially decaying multipliers and $B^{\pm1/2}$ are smooth. Thus all fixed derivatives below act on smooth vectors. No bound on an inverse transfer on the entire Hilbert space is needed.

In the spectator eigenbasis of $T'$ with eigenvalue $\lambda_j>0$, $\Xi^{[r]}_j=\lambda_j^{-r}T^r\Xi_j$ gives

$$
 \lambda_j^{-1/2}\Xi^{[-1/2]}_j=\xi_j,\qquad
 \lambda_j^{1/2}\Xi^{[1/2]}_j=T\xi_j,\qquad
 B^{1/2}K^{1/2}\xi_j=U\Xi_j=\Psi_j.
$$

Thus $Y_j=B^{-1/2}\Psi_j=K^{1/2}\xi_j$ as in (3). The external vectors are physical. All differential products use the full gauge and Fock space. For a real bounded combination $d$ of scaled left or right skew derivatives, Haar integration gives $d^\dagger=-d$ and centrality gives $[K^{1/2},d]=0$. On each spectator,

$$
 \begin{aligned}
 \frac{(-1)^n}{2}\langle\xi_j,(d^{2n}T+Td^{2n})\xi_j\rangle
 &=\operatorname{Re}\langle d^n\xi_j,d^nT\xi_j\rangle\\
 &=\operatorname{Re}\langle d^n\Xi^{[-1/2]}_j,d^n\Xi^{[1/2]}_j\rangle .
 \end{aligned}
$$

In the joint spin decomposition the norm of $d$ is bounded by $C\sum_{e\ \mathrm{marked\ links}}(l_e+1)/\sqrt\beta$ with $l_e$ twice the spin. Charged tails (1) and bounded shift comparability give

$$
 \sum_{j\ \mathrm{spectators}}
 |\langle d^n\Xi^{[-1/2]}_j,d^n\Xi^{[1/2]}_j\rangle|
 \le\|d^n\Xi^{[-1/2]}\|_2\|d^n\Xi^{[1/2]}\|_2
 \le C_n\|\Psi\|_2^2.
$$

This proves absolute convergence of (4) even without summability of $\|\xi_j\|^2$.

## 2. Mixed moments and adjoints

For the submitted $\Phi_\Psi$ and $W^\sharp=B^{-1}W^\dagger B$, integration by parts on these vectors gives

$$
 \mathcal I_\Psi(W)=\Phi_\Psi(W^\sharp W)
 =\frac{\sum_{j\ \mathrm{spectators}}\|B^{1/2}WY_j\|^2}{\|\Psi\|_2^2},
 \qquad
 (B^{1/2}WB^{-1/2})^\dagger=B^{1/2}W^\sharp B^{-1/2}
$$

as a pairing on smooth vectors. First restrict the nonnegative sums to a finite set of spectators, retaining the full denominator. For the face list including all incident faces, $E_f=1-q_{0,f}$ and $M^2=1+\beta\sum_{f\ \mathrm{listed\ faces}} E_f$. The unrestricted commutator from mixed moments §4 gives

$$
 \operatorname{ad}_d^kT=K^{1/2}(d^kB)K^{1/2},\qquad
 \operatorname{ad}_d T=dT-Td.
$$

In the polynomial identity of mixed moments (6) take left and right multiplication by $d$. Its leading term on each spectator is

$$
 (-1)^n\langle\xi_j,d^nTd^n\xi_j\rangle=\|B^{1/2}d^nY_j\|^2.
$$

Each commutator term of index $i<n$ has absolute value before its numerical coefficient

$$
 |\langle d^iY_j,(d^{2(n-i)}B)d^iY_j\rangle|
 \le C_n\|B^{1/2}M^{n-i}d^iY_j\|^2
$$

by mixed moments (3). For $I_i=\mathcal I_\Psi(M^{n-i}d^i)$, $I_0\le C_n$ by charged tails. The relative derivative of $M^{2(n-i)}B$ costs $C_n M^{2(n-i)+1}$. Moving one derivative by parts therefore yields

$$
 \begin{aligned}
 I_i&\le\sqrt{I_{i-1}I_{i+1}}+C_n\sqrt{I_{i-1}I_i}
       \le \tfrac12 I_i+\tfrac{\delta}{2}I_{i+1}+C_{n,\delta} I_{i-1},\\
 I_i&\le\epsilon I_n+C_{n,\epsilon}I_0,\qquad 0<i<n,\\
 I_n&\le C_n+C_n\sum_{\substack{0\le i<n\\\mathrm{derivative\ orders}}}I_i
 \le C'_n+\tfrac12 I_n .
 \end{aligned}
$$

The second line follows by substituting an arbitrarily small multiple of $I_i$ plus a multiple of $I_0$ for $I_{i-1}$ inductively, absorbing and iterating forward. The bounds are independent of the finite spectator set, so monotone convergence controls all squared norms. Cauchy controls the polarized pairings.

Taking $n$ equal to the total weight and derivative degree, polarization gives the sum over permutations of a derivative string. Each interchange contributes zero or a shorter string times $\pm\beta^{-1/2}$. Induction and division by the factorial give each ordered string. Finally,

$$
 B^{-1}dB=d+d\log v+F^{-1}(dF)
$$

with the last two additions multiplication coefficients. The canonical half similarities are bounded on each fixed row. The inverse spatial Wilson matrix in mixed moments (9) has row coefficient sum at length $h$ bounded by $(m+4)^{-1}[3/(m+4)]^h$. A fixed number of derivative hits multiplies this by a fixed polynomial in $1+h$. Since $3/(4-1/2592)<1$, the series and all required differentiated series converge. This proves the word estimates for $W,W^\sharp$ with intermediate colors retained.

## 3. Directional Casimir

For one direction let $J=\sum_{e\ \mathrm{bonds\ in\ direction}}l_e(l_e+2)/(4\beta V_s)$. Kinetic cut (5), with $u_l=\log[\lambda_0(\beta)/\lambda_l(\beta)]$ the one-link log multiplier ratio, gives

$$
 \left\|\left(\frac1{V_s}\sum_{e\ \mathrm{bonds\ in\ direction}}u_{l_e}
       -\frac34\right)\Xi^{[\pm1/2]}\right\|_2
 \le C\sqrt\eta\,\|\Psi\|_2,\qquad
 \eta=\frac{1+\log\beta}{\lfloor\beta^{1/12}\rfloor}.
$$

Indeed the two-sided exponential estimate bounds the probability beyond $y\ge C\sqrt\eta$ by $2e^{-cV_s\min(y^2,y)}$. Integrating against $2y\,dy$ costs $O(\eta+1/V_s)$ in the second moment. For either normalized shifted spin law, charged tails §§1,4 imply

$$
 \mathbb E\left|u_{l_e}-\frac{l_e(l_e+2)}{2\beta}\right|^2
 \le C\left(\frac{\mathbb E(l_e+1)^2}{\beta^2}
       +\frac{\mathbb E(l_e+1)^8}{\beta^6}\right)
 \le C(\beta^{-1}+\beta^{-2}).
$$

Triangle over the direction proves (5) with error $C(\sqrt\eta+\beta^{-1/2})$. In paired transfer bases the two real shift multipliers are reciprocal, so

$$
 \begin{aligned}
 \langle\Xi^{[-1/2]},\Xi^{[1/2]}\rangle_2&=\|\Psi\|_2^2,\\
 \left|\langle\Xi^{[-1/2]},J\Xi^{[1/2]}\rangle_2-\tfrac38\|\Psi\|_2^2\right|
 &\le\|\Xi^{[-1/2]}\|_2\|(J-3/8)\Xi^{[1/2]}\|_2
 =o(1)\|\Psi\|_2^2 .
 \end{aligned}
$$

Both shifts intertwine the same translations. Hence the sum of (4) at $n=1$ over colors and spectators at any fixed bond equals its direction average. The generators $-i\sigma_j/2$ give $\sum_{j\ \mathrm{colors}} d_{e,j}^\dagger d_{e,j}=l_e(l_e+2)/(4\beta)$. This gives (6) without a commutator assumption on $J,T$.

## 4. Equality and ordered contractions

For $\alpha=d\log v$ on an unrotated bond, $p=d+\alpha/2$. The degree-one polynomial identity reads $dTd=(d^2T+Td^2-\operatorname{ad}_d^2T)/2$. Consequently

$$
 \begin{aligned}
 \mathcal I_\Psi(d)
 &=\frac{\operatorname{Re}\langle d\Xi^{[-1/2]},d\Xi^{[1/2]}\rangle_2}{\|\Psi\|_2^2}
       +\tfrac12\Phi_\Psi(B^{-1}(d^2B)),\\
 \mathcal I_\Psi(p)-\mathcal I_\Psi(d)
 &=-\tfrac12\Phi_\Psi((d\alpha)+\alpha B^{-1}(dB))
       +\tfrac14\Phi_\Psi(\alpha^2),\\
 B^{-1}(d^2B)&=(d\alpha)+\alpha^2+2\alpha F^{-1}(dF)+F^{-1}(d^2F).
 \end{aligned}
$$

The surviving correction to the kinetic part is

$$
 \tfrac14\Phi_\Psi(\alpha^2)
 +\tfrac12\Phi_\Psi\big(\alpha F^{-1}(dF)+F^{-1}(d^2F)\big)
 =\tfrac14\Phi_\Psi(\alpha^2)+O(\beta^{-1/2})
$$

by the relative derivative estimates and bounded $\Phi_\Psi(\alpha^2)$. Before transport $p^\sharp+p=-F^{-1}(dF)$. Putting the real orthogonal rotation on the left preserves the color sum of squares and adds to the adjoint defect derivatives of rotation coefficients of size $O(\beta^{-1/2})$. Thus $\mathcal I_\Psi(p^\sharp+p)=O(\beta^{-1})$.

For the transported face $x_f=\sqrt\beta\,\boldsymbol q_f$, the lifted patch tree bounds each fixed loop error by $CM/\sqrt\beta$. Scaled derivatives of unscaled links cost $O(\beta^{-1/2})$. Comparing frames after differentiation gives the thermal slice (3) errors inside fixed words by §2 above. For spatial curl $C$ in the supplied Euclidean metrics this yields $[p,x]\to C^\dagger/2$ for matching colors and $\alpha=-C^\dagger x/2+o(1)$ after rotation. The unrotated corrected derivative equals $v^{-1/2}d v^{1/2}$. Its commutator with another such derivative is zero or a scaled Lie bracket. Commutators with canonical rows after transport come from derivatives of the paths. All these contributions vanish.

Charged tails §4 gives $3w^TPw+O(\sqrt\eta)$ for the squared norm of a real patch test with weights $w$, where $P$ projects onto spacetime curls. Rotation at the base splits the trace equally among three colors and real polarization recovers each face pair. At spatial momentum $k$, $z_j=e^{ik_j}-1$, $a=|z|^2$, the bond symbol is $X=C^\dagger C=a\,1-zz^\dagger$. With $H=[X(X+4)]^{1/2}$,

$$
 \int_{-\pi}^{\pi}\frac{dt}{2\pi(a+2-2\cos t)}
 =\int_{-\infty}^{\infty}\frac{du}{\pi(a+(a+4)u^2)}
 =\frac1{\sqrt{a(a+4)}}\qquad
 (a>0,\ u=\tan(t/2)).
$$

The spatial block after integration is $CH^{-1}C^\dagger$, bounded by one, with zero on the kernel. The original spacetime symbol is bounded and continuous off zero, sufficient for the periodic Riemann sums. For the trace per spatial site over bond directions, four-axis symmetry gives

$$
 \operatorname{tr}_s(XH^{-1})
 =2\int\frac{a}{a+2-2\cos t}\frac{d^3k\,dt}{(2\pi)^4}
 =2\cdot\frac34=\frac32.
$$

For a real polynomial $q$ set $Z_q=q(X)C^\dagger x$ and $A_q=p+Z_q/4$ in one common frame. The sums over one site's outgoing bonds and colors satisfy

$$
 \begin{aligned}
 \lim\sum_{e,j\ \mathrm{bonds,\ colors}}\mathcal I_\Psi(p_{e,j})
 &=\frac98+\frac3{16}\operatorname{tr}_s(X^2H^{-1})
   =\frac3{16}\operatorname{tr}_s H,\\
 \lim\sum_{e,j\ \mathrm{bonds,\ colors}}
 \tfrac14\Phi_\Psi(p_{e,j}^\sharp(Z_q)_{e,j}+(Z_q)_{e,j}p_{e,j})
 &=-\frac38\operatorname{tr}_s(q(X)X),\\
 \lim\sum_{e,j\ \mathrm{bonds,\ colors}}
 \tfrac1{16}\mathcal I_\Psi((Z_q)_{e,j})
 &=\frac3{16}\operatorname{tr}_s(q(X)^2X^2H^{-1}).
 \end{aligned}
$$

The first equality uses (6) in all three directions and $H^2=X^2+4X$. The cross term uses $-[p,Z_q]/4$ with the indicated order. Their sum is exactly (7).

In the spectral variable $u\in[0,12]$, take $q_n$ within $1/n$ of $\sqrt{u(u+4)}/(u+1/n)$. Then $|u q_n(u)|\le\sqrt{u(u+4)}+u$ and $u q_n(u)\to\sqrt{u(u+4)}$. Since $u\le \sqrt{u(u+4)}$, the integrand of (7) is bounded by $9\sqrt{u(u+4)}$, with value zero at $u=0$. Take $N\to\infty$ first. Dominated convergence and positivity imply vanishing of each of the nine squared norms as $n\to\infty$.

For a fixed remaining word $W$, Cauchy bounds $|\Phi_\Psi(WA_q)|$ by $\mathcal I_\Psi(W^\sharp)^{1/2}\mathcal I_\Psi(A_q)^{1/2}$. On the left $-p+Z_q/4=A_q^\sharp-(p^\sharp+p)$, so the analogous bound uses the same small norm and the adjoint defect. Thus in the iterated limit

$$
 2\Phi_\Psi(pW)-\Phi_\Psi([A_{q_n},W])\to0,\qquad
 \tfrac12\Phi_\Psi(Z_{q_n}W)-\Phi_\Psi([A_{q_n},W])\to0.
$$

At fixed polynomial the surviving commutators with $x,p$ are $C^\dagger/2,-q_n(X)X/8$. To recover the first face use the thermal slice (11) polynomials $r_b$ within $1/b$ of $1/(\sqrt{u(u+4)}+1/b)$. For $x-Cr_b(X)Z_{q_n}$ the squared error has the face covariance multiplied on its range by $(1-r_b(u)q_n(u)u)^2$. After $N\to\infty$, then $n\to\infty$, this multiplier is uniformly bounded for $b\ge1$ and tends to zero for $u>0$ as $b\to\infty$. The covariance vanishes at zero. Thus the ordered entries are

$$
 \begin{aligned}
 px&:\ \tfrac12 C^\dagger/2=C^\dagger/4,&
 pp&:\ -\tfrac12 H/8=-H/16,\\
 xx&:\ 2CH^{-1}C^\dagger/2=CH^{-1}C^\dagger,&
 xp&:\ -2CH^{-1}H/8=-C/4 .
 \end{aligned}
$$

Here $C$ kills the kernel of $H$. Product differentiation deletes each contracted pair without changing the other factors' order. At fixed polynomial degree separated patches have disjoint supports eventually. No moment estimate uniform in increasing polynomial degree enters.

## 5. Fermion rows and mixed columns

For a pure canonical word, averaging the common-site colors leaves the charged reading unchanged by Gauss invariance. This permits the translated tree frame of charged fermions §1. Each fixed path can be set to identity at cost $O(\beta^{-1/4})$ by the mean bond chord and bounded half similarities. Charged fermions (1) at $s=1/2$ evaluates the remaining factors in the flat trace with error $O(\beta^{-3/32})$. For $F_0=F(1)$ and the untransported product of rows $A$,

$$
 \frac{\operatorname{Tr}(F_0^N F_0^{1/2} A F_0^{-1/2})}{\operatorname{Tr}F_0^N}
 =\frac{\operatorname{Tr}(F_0^N A)}{\operatorname{Tr}F_0^N}.
$$

For a ball of radius $\delta$ at zero momentum the bounded covariance costs $C(\delta+1/N)^3$ per site entry by the thermal Fock count (5). Off that ball the dispersion has a uniform positive gap and the limiting projections are jointly continuous in mass and momentum. Uniform trigonometric approximation with a continuous cutoff gives zero for each fixed polynomial's discrete coefficient once the periodic separation exceeds its range. Taking $N\to\infty$, then the approximation error and $\delta$ to zero, removes the cross-patch free contractions. Independent color averages preserve the remaining invariant pairings. Wick permutation signs and all coincidences are retained. This completes the diagonal result with the submitted $W_{\rm f}$ uniformly bounded.

For each fourth root of unity $z$ use the normalized inputs and their phase sum

$$
 \widehat\Psi_i=\Psi_i/\|\Psi_i\|_2,\qquad
 \Psi=\widehat\Psi_1+z\widehat\Psi_2.
$$

For $r=0,\pm1/2$, bounded shift comparability, charged tails (3) and triangle give

$$
 \|\Psi^{[r]}\|_2\le C,\qquad
 \|(\rho')^{-1/(2N)}\Psi^{[r]}\|_{2N/(N-1)}\le C.
$$

Along a subsequence with $\|\Psi\|_2\ge c>0$, the reciprocal identity implies $\|\Psi^{[\pm1/2]}\|_2\ge c^2/C$. Thus all three estimates are relative to each corresponding shifted norm. The fixed-power domain holds by linearity, and the common right action preserves simultaneous translations and gauge invariance. The local tails, spatial patch and kinetic exponential estimates follow again from the same partition bounds. In particular the permitted positive tilt $F^{-1}$ on the potential cut gives

$$
 \omega_\Psi(F^{-1})
 \le C_c\left(\frac{2^{6V_s}Z_{\rm g}}{Z_N}\right)^{1/N}
$$

with $Z_{\rm g}$ the pure gauge partition, by cancellation of $F^{1/2}$ on each side and the remaining Gauss average. This supplies charged fermions (2)–(4) on the sum itself. The diagonal argument thus holds without assigning the sum a single polarization or interval.

If instead $\|\Psi\|_2\to0$, then

$$
 \begin{aligned}
 &|\langle\Psi,B^{1/2}WB^{-1/2}\Psi\rangle_2
             -W_{\rm f}\|\Psi\|_2^2|\\
 &\quad\le\|\Psi\|_2
 \left(\mathcal I_{\widehat\Psi_1}(W)^{1/2}
       +\mathcal I_{\widehat\Psi_2}(W)^{1/2}\right)
       +|W_{\rm f}|\|\Psi\|_2^2\to0 .
 \end{aligned}
$$

Every subsequence has a further subsequence of one of these two types. This proves uniform vanishing of the unnormalized error by the subsequence criterion, even for parameters and columns varying with $N$. With the inner product conjugate-linear on the left,

$$
 \begin{aligned}
 &\langle\widehat\Psi_1,(B^{1/2}WB^{-1/2}-W_{\rm f})\widehat\Psi_2\rangle_2\\
 &=\frac14\sum_{\substack{z\in\{1,i,-1,-i\}\\\mathrm{relative\ phases}}}\overline z
  \langle\widehat\Psi_1+z\widehat\Psi_2,
   (B^{1/2}WB^{-1/2}-W_{\rm f})(\widehat\Psi_1+z\widehat\Psi_2)\rangle_2=o(1).
 \end{aligned}
$$

This algebra also holds for non-Hermitian words. Restoring the two separate norms proves (2).

## 6. Replay

Executed from the repository root with Git blob streams and isolated Python. The output shows the changed paths and the final line of each successful checker in order.

```sh
rev=b49a381f7f2994eff55dd5e5364577effcb07390
base=0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = 3880a04997dd5595c34efccc9684b27e5aebaf99
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_charged_{slice,tails,fermions}_dec13.py "$joint"/check_wilson_{slice_limit,mixed_moments}_dec12.py "$sub"/check_wilson_{kinetic_cut,charged_curvature}_dec13.py "$joint"/check_wilson_{all_periods,fock_limit}_dec12.py; do
 git show "$rev:$f" | python3 -I -B - | tail -1
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_charged_slice_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_charged_slice_dec13.md
Wilson charged slice: 746 exact checks
Wilson charged local tails: 6151 exact checks
Wilson charged fermions: 12636 exact checks
Total 7502
Exact finite checks passed: 822
Wilson kinetic cut: 22568 exact checks
Wilson charged curvature: 7303 exact checks
Total 26503
Total 7062
```

The submitted checker counts $7(1+49)=350$ polynomial tests, $8(4+14+1+2)=168$ matrix tests and $19(1+8+3)=228$ symbol tests, totaling 746. The submission and four direct inputs total 27,857. All nine repository checkers total 91,293 counted checks.

The submitted real matrix example puts $J$ diagonal in the transfer basis. I additionally tested complex skew derivatives, non-Hermitian polarization, and a positive $J$ with $[J,T]\ne0$ using exact arithmetic in SymPy 1.14.0. The crossed value in these six examples differs from the unshifted diagonal, while the centered Cauchy bound and real-part identity still hold.

```sh
python3 -I -B - <<'PY'
import sympy as s
I=s.I
h,g=s.diag(2,3,5),s.diag(3,4)
T=h*h
d=s.Matrix([[I,1+I,2],[-1+I,2*I,3-I],[-2,-3-I,-I]])
L=s.Matrix([[1,0,0],[1,I,1],[2,0,I]])
J=L.H*L+s.eye(3)*s.Rational(3,8)
W=L*d
def ip(x,y):return s.expand(s.trace(x.H*y))
def D(x):return ip(x,W*x)
assert d.H == -d and J*T != T*J and W.H != W
count=0
for t in range(1,7):
    X=s.Matrix([[1+I*t,1],[I,t],[t-I,2*I]])
    Y=s.Matrix([[I,2*t-I],[t+I,3*I],[2-t,1+I]])
    m,p=h.inv()*X*g,h*X*g.inv()
    u=h.inv()*X
    assert ip(m,p)==ip(X,X)
    assert s.re(ip(m,J*p))!=ip(X,J*X)
    r=L.H*L*p
    assert (s.re(ip(m,J*p))-3*ip(X,X)/8)**2<=ip(m,m)*ip(r,r)
    assert s.expand(sum(s.conjugate(z)*D(X+z*Y) for z in [1,I,-1,-I])-4*ip(X,W*Y))==0
    count+=4
    for n in range(1,6):
        left=(-1)**n*ip(u,(d**(2*n)*T+T*d**(2*n))*u)/2
        assert left==s.re(ip(d**n*m,d**n*p))
        count+=1
print(count,"extra checks passed")
PY
```

```text
54 extra checks passed
```

These 54 additional checks exclude the setup assertion. Together the scripts passed 91,347 counted checks. The finite tests verify the displayed algebra on their fixtures. The operator limits above use the cited analytic inputs.

## Scope

The result concerns a fixed number of ordered lattice fields with fixed patch paths and the common spectator structure of charged tails. It gives no error relative to a possibly vanishing mixed entry, no assertion for arbitrary independent spectator identifications, and no conclusion for the continuum-renormalized hierarchy, the relative Ward sheet intensities or the tuning problem.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
