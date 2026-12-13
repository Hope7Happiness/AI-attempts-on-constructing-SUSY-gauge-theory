# Independent technical review of the integrated adjoint overlap count

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18 at D01. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7) on the quoted physical inputs.** No blocking, major or minor defect found in the submission. The analytic proposal has one wording qualification about finite-cutoff inverse moments, specified in §2. The geometric transport supplier credits this reviewer path. The independent review covers the new proof and its use of that supplier. It gives no separate independent certification of the supplier.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `2e304602a1040db9a389b5f5fcf8d2ed04d8318c` | `21b97b40bb5724703dc405642d5b6e9baef0725e` |
| Input main and sole parent | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Logarithmic cost | `ae521e31b49097fa641d552fc550bc4e16b916af` | `82f39b5d555bbff1df38373f1b73c27ce1973ff0` |

The submission adds only the first two files. The five local citations and all other listed suppliers have identical bytes at all three revisions. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| Submission, direct inputs and diagnostics | Git blob | SHA-256 |
|---|---|---|
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `check_overlap_logarithmic_cost_dec13.py` | `e59dc75cffbe50e1b57721f65eed7f0918961023` | `740a0eca6098576c9bddbe90816c5094b5d3bae2080fb8d23371df980f8a4276` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `check_overlap_coefficient_laws_dec13.py` | `e8940130eb5904e2a52df430dcd64de81ea8a48d` | `5029f0502ef77cfb3f9c8d21984aa300e75b72110f108933bf7482ede36160da` |
| `overlap_mark_erasure_dec13.md` | `7cd28252c95d233481f6ab1f811c5da79653c96b` | `4268744c5e2b850164c477f5f3f7feecbcaf717e64021ffec1fc61a9774baad6` |
| `check_overlap_mark_erasure_dec13.py` | `7059aca9196166077e164c701ce8769e01b8dc86` | `4c8c718be8840876bbf8397047093164358a93eb35ed36c226569bd74331c878` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../november_majorana_transfer_20261201/check_wilson_geometric_transport_dec13.py` | `4608921ab24220745e109042aeb70b206f4283d5` | `3bb65d2cbd27bb54b9b4d5092e31013205cb8c747b4a5beed13a9d5af5119104` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

| Additional checked inputs | Git blob | SHA-256 |
|---|---|---|
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` | `172289962c9c71d2c8b553cf2cff28af0216afba5e5c85dd82c5ee63bcdd7f5c` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `../joint65_20261211/overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` | `21b7a43d47e3e8c642b0c35f5fd56cb3e018b7c77b4daa292a3bd852564b8962` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |

Li Botao and ChatGPT GPT-6.2 supplied the [analytic proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7677606743) at the proposal input and the separate [joint diagnostics](https://api.github.com/repos/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/comments/7677614472). The following digests are for the text copies with a terminal newline.

* Comment 7677606743, 54 lines, 6,644 bytes. Git blob digest `57e0d6c0b164ec2cc11f25884616544188bbd7bb`, SHA-256 `8dc5f60a8d12cd075aa4e16339545e764e9406332acdb72d57e9129fb301b34b`.
* Comment 7677614472, 76 lines, 3,638 bytes. Git blob digest `550f4122a5805ce7fba9076c2574aef384d76969`, SHA-256 `831e2ab74a34d2a55a8711e9300db39d542211e86c09a435c04a754e4ebddb68`.

[November donor, YM/CF/Lattice/Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, Git blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, SHA-256 `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2`, 65 lines, 3,574 bytes. I checked the cited bytes and the source statements at lines 14–20 and 52–63. No Lean build was run.

## 1. Operator, orientation and probability laws

Keep $N=32\cdot3^i$, volume $V=N^4$, $\beta/\log N$ in the stated compact positive interval and $s=\beta^{-221/220}$. The untwisted smooth collar has adjoint plaquette chord at most $1/60$. The original Wilson kernel $H$ has $H^2\ge1/2$. The periodic gauge and spatial spin directions and the antiperiodic temporal spin direction preserve that bound. The donor's `Safe.polar_square`, `Safe.polar_star` and `WilsonFrame.overlap` give the full half overlap $D$ with $2D-1=\mathrm{chir}\,\mathrm{polarity}(H)$ unitary. Therefore

$$
\begin{aligned}
 (2D-1)^\dagger(2D-1)&=(2D-1)(2D-1)^\dagger=1,\\
 D+D^\dagger&=2D^\dagger D=2DD^\dagger,\\
 D_m^\dagger D_m
 &=m^2+m(1-m)(D+D^\dagger)+(1-m)^2D^\dagger D\\
 &=D^\dagger D+m^2(1-D^\dagger D),
 \qquad D_m=m+(1-m)D .
\end{aligned}
$$

For an eigenvalue $z$ of $D$, $\operatorname{Re}z=|z|^2$. With the donor spin matrix $\mathrm{spinJ}$, the antiunitary map $v\mapsto\mathrm{chir}\,\mathrm{spinJ}\,\bar v$ squares to $-1$ and preserves each eigenspace. Chirality exchanges $z$ and $\bar z$. Each nonreal pair thus contributes multiples of four to the singular multiplicity. The two chiral zero spaces each have even dimension and their difference is the untwisted index $\nu\in4\mathbb Z$ by `nonabelian_center_index.md` at zero twist. Thus $4\mid\dim\ker D$. The multiplicity at one is divisible by four by subtraction from $12V$.

The charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ gives $D_m^T C=CD_m$. In the original site, spin, color order, the spin–color transposition has sign $(-1)^{6\cdot3}=1$ and $\operatorname{Pf}(C)=(-1)^{3V}=1$. With the positive Berezin exponent, reality and continuation from $m=1$ at positive mass fix the polynomial sign. Each quartet has one squared singular value $v_i\in[0,1]$. The $3V$ factors include zeros and units.

$$
\begin{aligned}
 [m+(1-m)z][m+(1-m)\bar z]&=m^2+(1-m^2)|z|^2,\\
 p(m1)=\operatorname{Pf}(CD_m)
 &=\prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)],\\
 Z_m&=\int p(m1)\,d\mu_\beta,\qquad P_{2j}=[m^{2j}]Z_m .
\end{aligned}
$$

Here $d\mu_\beta$ is the entire original gauge weight. In the sea law at $m>0$, the independent marks conditional on the links have probabilities $r_m(v)=m^2(1-v)/(v+m^2(1-v))$. For a mark set $S$ the joint weight is

$$
 \frac{m^{2|S|}}{Z_m}
 \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i\,d\mu_\beta .
$$

Conditioning on $|S|=j$ gives exactly $\pi_j$, with count probability $m^{2j}P_{2j}/Z_m$. For $m=0$ only $S=\varnothing$ occurs and $P_0=Z_0$. An unmarked zero or a marked unit has zero initial weight. At $m=1$ the link marginal is the pure law. Matching the mean $j_{\rm f}(m)=\sum_{i\ {\rm free\ quartets}}r_m(v_{i,\rm f})$ of the free thermal marks to $j$ allows different link marginals.

For the free squared singular values $v_{i,\rm f}$ the thermal grid bound and the positive fraction of intermediate values give

$$
\begin{aligned}
 \frac{d}{dm}r_m(v)&=\frac{2mv(1-v)}{[v+m^2(1-v)]^2},\\
 \sum_{i\ {\rm free\ quartets}} v_{i,\rm f}^{-1}&\le CV,\qquad
 cVm^2\le j_{\rm f}(m)\le CVm^2 .
\end{aligned}
$$

The solution is unique and belongs to $[0,1/2]$ for integers $0\le j\le j_{\rm f}(1/2)$. Coefficient laws (1) gives $m^{2j}P_{2j}/Z_m\ge e^{-CVs}$ there, equal to one at $j=m=0$ with $0^0=1$. Its (3) supplies the uniform pressure remainder, Lipschitz correction $a(m)$ and sea density second moment for $0\le m\le1$. I used the overlap pressure estimates and thermal grid with this same mass interval and seam.

## 2. Saturation and both changes of law

For $0<h\le1$, let $R_h$ be the proposed product of $1+h^2(1-v_i)/v_i$ on the unmarked labels. Write $\log^+x=\max(0,\log x)$ and let $L_h$ sum $\log^+(h/\sqrt{v_i})$ there. Expand each unmarked factor before division. At final count $l$ there are $\binom lj$ initial sets. A marked unit kills both weights. The exact surplus is

$$
\begin{aligned}
 &\sum_{\substack{j\le l\le3V\\{\rm final\ counts}}}
       \binom lj h^{2(l-j)}P_{2l}-P_{2j}\mathbb E_{\pi_j}R_h\\
 &\qquad=\int\sum_{\substack{|S|=j,\ \exists i\notin S:\ v_i=0\\{\rm initial\ mark\ sets}}}
   \prod_{i\in S}(1-v_i)\prod_{i\notin S}[v_i+h^2(1-v_i)]\,d\mu_\beta
 \ge0 .
\end{aligned}
$$

For a single zero factor and $j=0$ the initial weight vanishes and the enlarged factor is $h^2>0$. Strictness after integration depends on the weight of the corresponding fields. This proves (2). Multiplying by $m^{2j}$ selects a nonnegative term in each binomial expansion of $(m^2+h^2)^l$. With the matching mass and $0<h\le1/2$,

$$
\begin{aligned}
 \mathbb E_{\pi_j} e^{2L_h}
 &\le \mathbb E_{\pi_j} R_h
 \le \frac{Z_{\sqrt{m^2+h^2}}}{m^{2j}P_{2j}},\\
 \log\frac{p_{\sqrt{m^2+h^2},\rm f}}{p_{m,\rm f}}
 &\le h^2\sum_{i\ {\rm free\ quartets}}
 \frac{1-v_{i,\rm f}}{v_{i,\rm f}+m^2(1-v_{i,\rm f})}\le CVh^2,\\
 \frac V\beta |a(\sqrt{m^2+h^2})-a(m)|&\le CVh/\beta .
\end{aligned}
$$

The free Pfaffian is $p_{m,\rm f}$. The factor bound $v+h^2(1-v)\ge\max(v,h^2)$ gives the first inequality. Both pressure errors and the exact count cost total at most $CVs$ after enlarging $C$. This proves (3). At $h=\beta^{-1}$, Markov and Jensen give the proposed tail $e^{-2y}$ above $CVs/2+y$ and mean at most $CVs/2$. Every counted unmarked quartet below $\delta<h$ contributes at least $\log(h/\delta)$. Adding $4j$ gives both count estimates in proposal (5).

**Qualification confined to comment 7677606743.** At a fixed cutoff, $0<h\le1/2$ and a specified label $i$,

$$
 h^2\mathbb E_{\pi_j}\!\left[\frac{\mathbf1_{\{i\notin S\}}}{v_i}\right]
 \le\mathbb E_{\pi_j}e^{2L_h}\le e^{CV(h^2+h/\beta+s)} .
$$

The integrand is defined to vanish on a mark. This gives finite inverse-square moments of unmarked singular values at fixed cutoff. The bound grows with volume and gives no uniform first-mark inverse estimate. The submitted limitation is accurate.

For (4) set $u=\beta^{-1}$ and use $L_h^{\rm all}=L_h+\sum_{i\in S\ {\rm marked\ quartets}}\log^+(h/\max(m,\sqrt{v_i}))$ at $h=u$. For $m>0$ the weight inequalities on initial support are

$$
\begin{aligned}
 v\max(1,u^2/v)&\le v+u^2(1-v),\\
 m^2(1-v)\max(1,u^2/\max(m^2,v))&\le(m^2+u^2)(1-v).
\end{aligned}
$$

At fixed count first multiply both numerator and denominator by $m^{2j}$. For either law sum the enlarged numerator over all initial sets, retaining the surplus. For $m=0$ enlarge the empty set and then add the remaining nonnegative weights. The resulting product is

$$
 \prod_{i\ {\rm quartets}}\!
 [v_i+u^2(1-v_i)+(m^2+u^2)(1-v_i)]
 =p(\sqrt{m^2+2u^2}\,1).
$$

For $m\le1/2$ the new mass $m'=\sqrt{m^2+2u^2}$ belongs to $[0,1]$ eventually. Its log pressure increment is at most $CV(u^2+u/\beta+s)\le C'Vs$. For the remaining sea masses $1/2<m\le1$ take $m'=m$. Pointwise,

$$
 \frac{v+(m^2+2u^2)(1-v)}{v+m^2(1-v)}
 \le1+2u^2/m^2\le1+8u^2,\qquad
 (1+8u^2)^{3V}\le e^{24Vu^2}.
$$

Even at $m=1$ the pressure estimate stays within its original interval. Writing $\mathbb E_{m'}$ for expectation under the original sea link marginal, multiplication by any nonnegative link function $f$, with monotone truncation if needed, yields $\mathbb E[f e^{2L_u^{\rm all}}]\le e^{CVs}\mathbb E_{m'}f$ with the entire exponent two.

## 3. Uniform probes and the exceptional event

Let $d(t)$ count all complex singular coordinates of $D$ at most $t$, including zeros. Integrating the threshold indicator for each logarithm gives the factor $2/4$ in (5), since every marked threshold is at least $\sqrt{v_i}$. For $h>u$,

$$
 2(L_h^{\rm all}-L_u^{\rm all})\le\frac12\int_u^h d(t)\,\frac{dt}{t}.
$$

For $h\le u$ the increment is nonpositive. In geometric transport (1) take the massless adjoint overlap and $q=(\log\beta)/\sqrt\beta$. The spectral step there uses $A=\mathrm{chir}\,D$, the column matrix $K$, residual $L=AK-1$ and an orthonormal list of $Vv^4=d(t)$ eigenvectors of $A$ with absolute eigenvalues at most $t$. If $v\ge q$, taking adjoints in $AK=1+L$ and applying the partial squared norm bounds (8) gives

$$
 \sqrt V\,v^2\le Ct\sqrt V\,v+C_B\sqrt V\,qv .
$$

For $v<q$ the count is already bounded by $Vq^4$. This supplier uses the original thermal collar, with a single exceptional link event $\mathcal B$ of pure probability at most $e^{-BVq^2}$ for each fixed $B>0$. On its complement, simultaneously in $t$ and $u<h\le1$,

$$
\begin{aligned}
 d(t)&\le C_B V(t^4+q^4),\\
 \frac12\int_u^h d(t)\,\frac{dt}t
 &\le C_B V\left(\frac{h^4-u^4}{8}+\frac{q^4}{2}\log(h/u)\right),\\
 \frac{q^4\log\beta}{s}&=\frac{(\log\beta)^5}{\beta^{219/220}}\longrightarrow0 .
\end{aligned}
$$

On all fields use $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ for the original fundamental deficit and $E=\sum_{f\ {\rm faces}}E_f$. For face eigenangle $\theta_f$ the squared adjoint chord is $4\sin^2\theta_f\le8 E_f$. In the curvature count, $W(x)$ is thirty times the largest adjoint chord within distance four of site $x$. Each face enters at most $4\cdot9^4$ neighborhoods. With $VN^{-4}=1$,

$$
\begin{aligned}
 d(t)&\le3072\sum_{x\ {\rm sites}}(14t^2+N^{-2}+W(x))^2\\
 &\le9216\left(196Vt^4+1+900\cdot4\cdot9^4\cdot8 E\right),\\
 \frac12\int_u^h d(t)\,\frac{dt}t&\le CVh^4+C(1+E)\log\beta .
\end{aligned}
$$

This $C$ is independent of $B$. For the pure law cancel $e^{6V\beta}$ in the ratio of integrals, retaining the smooth plaquette factors $w$. Their convolution formula gives $0\le w(U)\le w(1)$ by Cauchy–Schwarz and $w(1)>0$. Normalized Haar measure of a link chord ball of radius $\beta^{-1/2}$ at identity is at least $c\beta^{-3/2}$ by the smooth three-dimensional volume density. Restrict each of the $4V$ links to that ball to bound the denominator. Every face chord is then at most $4/\sqrt\beta$, so $E_f\le8/\beta$, $E\le48V/\beta$ and eventually $w(U_f)\ge w(1)/2$. With $\mathbb E_{\rm g}$ the pure expectation,

$$
 \mathbb E_{\rm g}e^{\beta E/2}\le
 \frac{w(1)^{6V}}
 {(c\beta^{-3/2})^{4V}e^{-48V}[w(1)/2]^{6V}}
 \le e^{CV\log\beta}.
$$

For each fixed $D_*>0$ the power $2D_*\log\beta/\beta$ lies in $[0,1]$ eventually. Concavity of that power gives (6),

$$
 \log\mathbb E_{\rm g} e^{D_* E\log\beta}
 \le\frac{2D_*\log\beta}{\beta}\,CV\log\beta=C_{D_*}Vq^2.
$$

Write $Z_{\rm g}$ for the pure gauge integral. Apply Hölder with $2,4,4$ and take $D_*=4C$ from the all-field bound.

$$
\begin{aligned}
 \mathbb E_{m'}[e^{C(1+E)\log\beta}\mathbf1_{\mathcal B}]
 &\le \beta^C
 \left(\mathbb E_{\rm g}\left[\left(\frac{Z_{\rm g}p(m'1)}{Z_{m'}}\right)^2\right]\right)^{1/2}
 \left(\mathbb E_{\rm g}e^{4C E\log\beta}\right)^{1/4}
 \mathbb P_{\rm g}(\mathcal B)^{1/4}\\
 &\le\exp[C'Vs+(C''-B/4)Vq^2]\le1 .
\end{aligned}
$$

Indeed $\log\beta/(Vs)\to0$ and $s/q^2=\beta^{-1/220}/(\log\beta)^2\to0$. Choose $B$ after $C''$, then $C_0$ above both fourth-power constants. Both majorants below depend only on the links. Equation (4) gives

$$
\begin{aligned}
 \mathbb E\exp\left(\sup_{0<h\le1}\{2L_h^{\rm all}-C_0Vh^4\}\right)
 &\le \mathbb E\!\left[e^{2L_u^{\rm all}}
 \left(e^{C_BVs}\mathbf1_{\mathcal B^c}
 +e^{C(1+E)\log\beta}\mathbf1_{\mathcal B}\right)\right]\\
 &\le e^{CVs}(e^{C_BVs}+1)\le e^{C_1Vs}.
\end{aligned}
$$

Continuity makes the supremum over rational probes sufficient. This establishes (1), including measurability and the order of the constants.

## 4. Simultaneous count

Since $v+m^2(1-v)\ge\max(v,m^2)$, each quartet of $D_m$ at most $\delta<h$ contributes at least $\log(h/\delta)$ to $L_h^{\rm all}$. The same holds for every unmarked massless quartet at most $\delta$. With probability at least $1-e^{-2y}$, $y\ge0$, Markov applied once to (1) gives simultaneously for $0<\delta<h\le1$,

$$
\begin{aligned}
 2L_h^{\rm all}&\le C_0Vh^4+C_1Vs+2y,\\
 \#\{i:\sigma_i(D_m)\le\delta\}
 &\le\frac{4 L_h^{\rm all}}{\log(h/\delta)}
 \le\frac{2C_0Vh^4+2C_1Vs+4y}{\log(h/\delta)},\\
 d(\delta)&\le4|S|+\frac{4 L_h^{\rm all}}{\log(h/\delta)} .
\end{aligned}
$$

Here $\sigma_i$ lists complex singular coordinates with multiplicity. This proves (7) with $4|S|=4j$ in the fixed law. At $h=s^{1/4}$ and $\delta=N^{-c}$ for fixed $c>0$,

$$
\begin{aligned}
 \log(h/\delta)&=c\log N-\tfrac{221}{880}\log\beta\ge\tfrac c2\log N,\\
 \frac4V\mathbb E\!\left[\#\{i\notin S:\sqrt{v_i}\le\delta\}\right]
 &\le\frac{4\mathbb E L_h^{\rm all}}{V\log(h/\delta)}
 \le\frac{2(C_0+C_1)s}{\log(h/\delta)}
 \le C_c\beta^{-441/220}
\end{aligned}
$$

eventually by Jensen and the assumed interval for $\beta/\log N$. At $m=j=0$ all massless coordinates are counted.

## 5. Exact replay from the repository root in Bash

The submitted checker ran 180,094 checks. The three coefficient, erasure and exterior helpers ran 50,423, 21,514 and 41,034 checks. Only the shared transport path and width functions were run in the geometry helper, for 19,772 checks.

```sh
rev=ae521e31b49097fa641d552fc550bc4e16b916af
base=999fd6460215c329e1c815440620d8f3c0f4580d
sub=n1/research/overlap_adjoint_20261205
proposal=2e304602a1040db9a389b5f5fcf8d2ed04d8318c
set -eo pipefail
git merge-base --is-ancestor "$proposal" "$base"
test "$(git show -s --format=%P "$rev")" = "$base"
git diff --check "$base" "$rev"
git diff --name-status "$base" "$rev"
for f in "$sub"/check_overlap_{logarithmic_cost,coefficient_laws,mark_erasure,exterior_marks}_dec13.py; do
 git show "$rev:$f" | python3 -I -B -
done
python3 -I -B - "$rev" <<'PY'
import subprocess,sys
name = 'n1/research/november_majorana_transfer_20261201/check_wilson_geometric_transport_dec13.py'
ns = {'__name__':'geometry'}
exec(compile(subprocess.check_output(['git','show',sys.argv[1]+':'+name]),name,'exec'),ns)
ns['check_paths']()
ns['check_widths']()
print('Shared geometry',dict(ns['checks']),'total',sum(ns['checks'].values()))
PY
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_logarithmic_cost_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_logarithmic_cost_dec13.md
Overlap logarithmic cost: 180094 exact checks
50423 exact assertions
Mark erasure: 21,514 exact checks passed
41034 exact assertions
Shared geometry {'paths': 218, 'tent': 180, 'inactive': 36, 'widths': 19338} total 19772
```

For comment 7677614472 this is the overlap portion alone. I kept the common helpers through `const C` and the section starting at `const pop`, then returned the second counter. This is the proponents' calculation.

```sh
node - <<'JS'
function checks(){
 let n=[0,0]; const ck=(b,i)=>{if(!b)throw Error("assertion "+n);n[i]++};
 const C=(n,k)=>{if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a};
 const pop=k=>{let a=0;for(;k;k>>=1)a+=k&1;return a};
 // v_i = a_i / d, h² = h/H, m² = M/H.
 // At each fixed field compare all enlarged undivided weights,
 // including exact-zero strata and the strict surplus over initial support.
 const d=6n,H=12n;
 for(let seed=0;seed<32;seed++)for(let size=1;size<=7;size++){
  let v=Array.from({length:size},(_,i)=>BigInt((i*i+3*i+seed*(i+1))%7));
  let w=Array.from({length:1<<size},(_,S)=>v.reduce((p,a,i)=>p*((S>>i)&1?d-a:a),1n));
  let P=Array(size+1).fill(0n);
  w.forEach((x,S)=>P[pop(S)]+=x);
  for(let h of [1n,3n,6n])for(let j=0;j<=size;j++){
   let total=0n,valid=0n,surplus=0n;
   for(let S=0;S<w.length;S++)if(pop(S)===j){
    let z=v.reduce((p,a,i)=>p*((S>>i)&1?d-a:H*a+h*(d-a)),1n);
    total+=z;if(w[S]>0n)valid+=z;else surplus+=z;
   }
   let rhs=0n;for(let l=j;l<=size;l++)rhs+=C(l,j)*h**BigInt(l-j)*H**BigInt(size-l)*P[l];
   ck(total===rhs&&valid+surplus===total&&valid<=total,1);
   if(j===0&&v.includes(0n))ck(valid===0n&&surplus===total&&total>0n,1);
   for(let M of [1n,3n,6n]){
    let z=P.reduce((s,p,l)=>s+p*(M+h)**BigInt(l)*H**BigInt(size-l),0n);
    ck(M**BigInt(j)*total<=z,1);
   }
   // Each factor dominates both v and h². Bound a tiny unmarked
   // count with the full product (no floating logs).
   for(let a of v){
    ck(H*a+h*(d-a)>=H*a&&H*a+h*(d-a)>=h*d,1);
   }
  }
 }
 return n[1];
}
const n=checks();
if(n!==29805)throw Error('count');
console.log(n, 'overlap checks in the joint diagnostic');
JS
```

```text
29805 overlap checks in the joint diagnostic
```

## 6. Independent finite tests

The three further runs contain 23,073 checks. The first uses rational self-adjoint involutions in the donor spin basis, both real spectral endpoints, the skew charge, the four-coordinate Pfaffian and the full ordering sign.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
n=0
def ck(b):
    global n
    assert b,n
    n+=1
def mat(f):return tuple(tuple(f(i,j) for j in range(4)) for i in range(4))
def T(A):return mat(lambda i,j:A[j][i])
def mul(A,B):return mat(lambda i,j:sum(A[i][k]*B[k][j] for k in range(4)))
def add(a,A,b,B):return mat(lambda i,j:a*A[i][j]+b*B[i][j])
def pf(A):return A[0][1]*A[2][3]-A[0][2]*A[1][3]+A[0][3]*A[1][2]
I=mat(lambda i,j:F(i==j))
G=mat(lambda i,j:I[i][j]*(-1)**(i//2))
J=mat(lambda i,j:I[i^1][j]*(-1)**i)
C=mul(T(J),G)
ck(pf(C)==-1)
perm=[3*i+j for j in range(3) for i in range(4)]
ck(sum(x>y for k,x in enumerate(perm) for y in perm[k+1:])==18)
ck(all(pf(C)**(3*(32*3**i)**4)==1 for i in range(4)))
for a,b in product(range(-6,7),range(7)):
    if not (a or b):continue
    c,d=F(b*b-a*a,b*b+a*a),F(2*a*b,b*b+a*a)
    U=mat(lambda i,j:c*I[i][j]+(-1)**(i//2)*d*I[i^2][j])
    H=mul(G,U)
    ck(H==T(H) and mul(H,H)==I)
    D=add(F(1,2),I,F(1,2),mul(G,H))
    v=(1+c)/2
    ck(mul(T(D),D)==add(v,I,0,I))
    ck(add(1,D,1,T(D))==add(2,mul(T(D),D),0,I))
    for m in (F(0),F(1,17),F(1,2),F(2,3),F(1)):
        A=add(m,I,1-m,D)
        M=mul(C,A)
        z=v+m*m*(1-v)
        ck(T(M)==add(-1,M,0,I))
        ck(mul(T(A),A)==add(z,I,0,I))
        ck(pf(M)==pf(C)*z)
print(n,'rational spin-block and orientation checks')
PY
```

```text
1623 rational spin-block and orientation checks
```

The second uses four fields with unequal weights and all subsets of four labels. A synthetic free list of four entries $1/13$ gives $j_{\rm f}(m)=48m^2/(1+12m^2)$ for testing exact matching. Here `x` and `t` stand for squared mass and squared probe. The checks include the normalized mixture, unequal marginals at matching mass, strict surplus, nonconstant nonnegative link tests and the upper sea endpoint.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from math import prod,comb
n=0
def ck(b):
    global n
    assert b,n
    n+=1
mu=(2,3,5,7)
v=[tuple(F(a,36) for a in row) for row in
   ((0,0,1,36),(0,18,18,1),(2,3,6,12),(36,36,36,36))]
masks=list(product((0,1),repeat=4))
W={(k,S):mu[k]*prod(1-a if b else a for a,b in zip(row,S))
   for k,row in enumerate(v) for S in masks}
P=[sum(w for (k,S),w in W.items() if sum(S)==j) for j in range(5)]
ck(min(P)>0 and sum(P)==sum(mu))
def p(k,x):return mu[k]*prod(a+x*(1-a) for a in v[k])
def Z(x):return sum(p(k,x) for k in range(4))
for j in range(4):
    x=F(j,12*(4-j))
    ck(4*12*x/(1+12*x)==j and x<=F(1,4))
    if j:ck(any(sum(W[k,S] for S in masks if sum(S)==j)/P[j]!=p(k,x)/Z(x)
                for k in range(4)))
for t in (F(1,121),F(1,16),F(1,4)):
    for j in range(5):
        total=active=surplus=F(0)
        for (k,S),w in W.items():
            if sum(S)!=j:continue
            grown=mu[k]*prod(1-a if b else a+t*(1-a) for a,b in zip(v[k],S))
            total+=grown
            if w:
                active+=w*prod(1+t*(1-a)/a for a,b in zip(v[k],S) if not b)
            elif any(a==b==0 for a,b in zip(v[k],S)):surplus+=grown
        ck(total==sum(comb(l,j)*t**(l-j)*P[l] for l in range(j,5)))
        ck(total==active+surplus)
        if j<=2:ck(surplus>0)
    for x in map(F,('0','1/36','1/12','1/4','4/9','1')):
        sea={(k,S):x**sum(S)*w for (k,S),w in W.items()}
        ck(sum(sea.values())==Z(x)==sum(x**j*P[j] for j in range(5)))
        for k,row in enumerate(v):
            ck(sum(sea[k,S] for S in masks)==p(k,x))
            if x==1:ck(p(k,x)==mu[k])
            for S in masks:
                j=sum(S)
                ck(sea[k,S]/Z(x)==x**j*P[j]/Z(x)*(W[k,S]/P[j]))
                if not sea[k,S]:continue
                ck(all((a or b) and (a!=1 or not b) for a,b in zip(row,S)))
                if not x:ck(j==0)
                ck(sea[k,S]==p(k,x)*prod((x*(1-a) if b else a)/(a+x*(1-a))
                                         for a,b in zip(row,S)))
        def cost(k,S):
            return prod(max(1,t/(max(a,x) if b else a)) for a,b in zip(v[k],S))
        for f in ((1,1,1,1),(1,0,0,0),(0,3,1,4),(0,0,0,0)):
            lhs=[sum(f[k]*w*cost(k,S) for (k,S),w in sea.items() if w and sum(S)==j)
                 for j in range(5)]
            rhs=sum(f[k]*p(k,x+2*t) for k in range(4))
            ck(sum(lhs)<=rhs)
            if x<=F(1,4):
                ck(x+2*t<=1)
                for j in range(4):
                    if x==F(j,12*(4-j)):
                        ck(lhs[j]/(x**j*P[j])<=Z(x+2*t)/(x**j*P[j])*(rhs/Z(x+2*t)))
            else:
                ck(all(p(k,x+2*t)<=(1+8*t)**4*p(k,x) for k in range(4)))
                ck(sum(lhs)/Z(x)<=(1+8*t)**4*sum(f[k]*p(k,x) for k in range(4))/Z(x))
print(n,'exact weighted-law checks')
PY
```

```text
2345 exact weighted-law checks
```

The third partitions the squared interval at its actual massless thresholds. With squared endpoints `T` and `H` the exponential of the right side of (5) multiplies the consecutive squared endpoint ratios to the power $d(\sqrt{t})/4$ at each left squared endpoint $t$. The last rows check powers at $\beta=2^{220i}$ using $1/2\le\log 2\le1$, including an example fixed tilt $D_*=2^{36}$.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from math import prod
n=0
def ck(b):
    global n
    assert b,n
    n+=1
grid=tuple(map(F,('1/200','1/43','1/13','2/9','1/2','1')))
for row in ((0,1,1,9,36),(1,2,8,8,17),(0,0,0,0,0),(36,36,36,36,36)):
    v=tuple(F(i,36) for i in row)
    for M in map(F,('0','1/43','1/4','4/7','1')):
        mass=tuple(a+M*(1-a) for a in v)
        for S in product((0,1),repeat=len(v)):
            if not prod(M*(1-a) if b else a for a,b in zip(v,S)):continue
            tags=tuple(max(M,a) if b else a for a,b in zip(v,S))
            ck(all(0<r<=z for r,z in zip(tags,mass)))
            def exp2L(H):return prod(max(1,H/r) for r in tags)
            for T,H in product(grid,repeat=2):
                if H<=T:
                    ck(exp2L(H)<=exp2L(T))
                    continue
                z=sorted({T,H}|{a for a in v if T<a<H})
                pairs=list(zip(z,z[1:]))
                def count(t):return 4*sum(a<=t for a in v)
                integral=prod((b/a)**(count(a)//4) for a,b in pairs)
                ck(1<=exp2L(H)/exp2L(T)<=integral)
                ck(sum((b*b-a*a)/8 for a,b in pairs)==(H*H-T*T)/8)
                ck(prod(b/a for a,b in pairs)==H/T)
                ck(exp2L(H)>=(H/T)**sum(a<=T for a in mass))
                ck(exp2L(H)>=(H/T)**max(0,count(T)//4-sum(S)))
                ck(exp2L(H)>=(H/T)**sum(a<=T and not b for a,b in zip(v,S)))
for i in range(1,17):
    beta=2**(220*i)
    s=F(1,2**(221*i))
    ck(F(220*i)**5/beta**2<=s)
    ck(F(2,beta**2)<=s<=F((110*i)**2,beta))
    ck(F(221,880)*220*i<F(beta,2))
    ck(2*(2**36)*(220*i)<=beta)
ck(F(1,2)+2*F(1,4)==1 and F(221,220)+1==F(441,220))
print(n,'exact threshold, interval and power checks')
PY
```

```text
19105 exact threshold, interval and power checks
```

These finite models test algebra and endpoint conventions. They perform no physical Haar integration, continuum extrapolation or formal verification. The analytic conclusion assumes the pinned upstream theorems. It leaves open uniform control of the first marked inverse scale, $P_2/(VP_0)$, absolute terminal normalization and the critical physical source inverse. No completion or score change for C14, C18 or D01 is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
