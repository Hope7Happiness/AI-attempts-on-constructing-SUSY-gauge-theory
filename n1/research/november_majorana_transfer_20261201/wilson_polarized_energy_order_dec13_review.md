# Independent review of the integrated Wilson electric and magnetic energy difference

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and submitted diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(8). No blocking, major or minor error found.** At the prescribed separation the two lower bounds in (3) are necessary conditions for sign failure. The unconditional signs in (5) cover a shorter interval.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `35acdbb7e3b8adbaa034f16573adc366e185650c` | `9a2423dbf1956b29d46cfd502b2df813042593a7` |
| Direct parent | `5a9160d8bb0ae75328e47f619b7cbc032f35d226` | `28b05a121973fc78ac3af22cbdf2b739cbd7f43d` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/26a6c790b7e952bcc7b90f3b8778d09381e4dbc5) | `26a6c790b7e952bcc7b90f3b8778d09381e4dbc5` | `226620f8353419346917807385d9b05011ff047f` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_polarized_energy_order_dec13.md` | `eaca3e91bcdb394c9e9b0bf098184c691442c1f7` |
| `check_wilson_polarized_energy_order_dec13.py` | `bd63cd816521efbb63c3be195fd305b930344824` |
| `wilson_endpoint_reversal_dec13.md` | `a863c2667f8f8a18aac9e63a5c8532ca2d284e87` |
| `check_wilson_endpoint_reversal_dec13.py` | `065c2da5d03c8cbc31cd990fb647c2cb8ca78f55` |
| `wilson_power_clocks_dec13.md` | `1bfdf9718860d7a855370e2c22abe80be90548b1` |
| `check_wilson_power_clocks_dec13.py` | `9ec9aa5a2483658b61ad17def18184b7f9ed88e1` |
| `wilson_ward_secants_dec13.md` | `4d4076ae3516b42ea1f5d877a5e11deb2d3a573e` |
| `check_wilson_ward_secants_dec13.py` | `a135b9c4789cde4801d05ac8fe65d5874218fa31` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |
| `wilson_power_propagation_dec13.md` | `0a4574d3e67749cd1001a4acce7f64757e2f7bab` |
| `check_wilson_power_propagation_dec13.py` | `b97ae5248128b0a8d69af2333a363c7983f936d5` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |
| `check_wilson_signed_clock_window_dec13.py` | `fdd2d69217bc5aab12c41a08b91b6d25d04490a8` |
| `wilson_thermal_discrepancy_dec13.md` | `94bf1cf37b86a1dd1815054983c4fd7a0edc0ebe` |
| `check_wilson_thermal_discrepancy_dec13.py` | `82c242adf51af8d88c946c9b4054ed16b9375f74` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `../joint65_20261211/check_wilson_sheet_limit_dec12.py` | `936bf104ec3d89d374bf21edb5757d01fbf80e2f` |

I resolved all six cited proofs against the reviewed tree. I used their analytic results at the stated hypotheses and checked the thermal multipliers, spin assignments and errors needed in this application.

## Signed thermal forms and strictness

Keep $3\mid N$, $\beta=4/g^2=4\log N$, $t=N/3$, $T=\lfloor N/2\rfloor$, $X=\beta^{1/64}$, $m=-1/2592$, $d=1+m$, $a=-\log d$ and $s_a=\sinh a$. The physical adjoint two-weight measures use periodic space, antiperiodic spin time and the full clovers. The two profiles $N^{-3/2}$ restore the summed sink and point probe by spatial translation. For signed transfer energy $E$,

$$
 f_v(E)=\frac{e^{-vE}}{1+e^{-NE}},\qquad
 -\partial_0^c f_v(E)=\sinh E\, f_v(E),\qquad
 f_v(E)/f_T(E)=e^{(T-v)E}.
$$

The neighboring placements at $v=4$ are separated because the original two-step marks require center distance at least three. For every unit list the current threshold (6) supplies fixed positive adjoint mass in $(0,17a/16)$. The mass below $a/2$ within that interval is at most $C\beta^3 e^{-T(a/2-1/X)}$ by propagation (2). The hypothesis $|m|\ge2/X$ holds eventually at this fixed endpoint. On $[a/2,17a/16]$ the derivative weight is at least $\tfrac12\sinh(a/2)e^{-17av/16}$. On $E<0$ its absolute value is at most $\tfrac12e^{(T-v-1)E}f_T(E)$. Since $T\ge11t/8$ for $N\ge36$,

$$
 T(a-1/X)-17av/16\ge 5at/16-T/X,\qquad 4\le v\le t.
$$

Consequently the negative contribution is uniformly negligible relative to the positive one. The original derivative matrix $-\partial_0^c M(v)$ is positive definite. In each spin half $s$ apply this to real pairs of electric and magnetic outputs and sum over both positions. The derivative entries ordered as in the proof are $L_s,S_s$ on the diagonal and $J_s$ off diagonal. Then $J_s^2<L_sS_s$, $R_s=L_s+S_s+2J_s>0$ and the full undifferentiated form $F_s$ is positive.

The full mean $d_s(v)=R_s(v)/F_s(v)$ decreases weakly. Its increment is the covariance of $\sinh E$ and $e^{-E}$ in the full $f_v$-tilted measure divided by the mean of $e^{-E}$. The two-copy covariance integrand has sign at most zero. Both time gaps ensure integrability. Current threshold (4) with derivative order one and $\rho=1/8$ gives $d_s(t)=s_a+o(1)$.

## Short-time coefficients

The discrepancy $\epsilon_N$ of signed comparison (5) includes $N^{-4}$ and tends to zero. Its lower bound from thermal discrepancy (9) gives $\epsilon_N\ge2^{-40}\beta^{-4}$ eventually. Hence

$$
 k=T_N=\left\lfloor\min\{\epsilon_N^{-1/8},(X/32)\log(1/\epsilon_N)\}\right\rfloor
 \longrightarrow\infty,\qquad k\le32\sqrt\beta,\qquad
 k^7\epsilon_N e^{4k/X}\le\epsilon_N^{1-7/8-4/32}=1 .
$$

Power clocks (4)–(5) apply at $k$ and $k+1$ since both are below $N/3$ eventually. At $k+1$ use the preceding bound at $k$ and the bounded extra factor $e^{4/X}$. This avoids extending the range of power clocks (6). The absolute error per entry, also for the derivative and real polarization, is at most $Ce^{-ka}k^{-7}$. It costs relative orders $k^{-3},k^{-1},k^{-2}$ in $L_s,S_s,J_s$ respectively.

In the adjoint spin assignment the first measure $\lambda_s$ is electric for $+$ and magnetic for $-$. The second $\eta_s$ reverses those choices. At spatial momentum of length $u$, the gauge and fermion energies satisfy $E_g=u+O(u^3)$, $E_f=a+O(u^2)$. For the scalar Wilson numerator $A_f$ in signed comparison (6), $s_f=\sinh E_f$ obeys $s_f-A_f=2s_a+O(u^2)$ and $s_f+A_f=u^2/(2s_a)+O(u^4)$. The two clover sums each start at $2u^2$. The direct trace mixed numerator $\mathrm B\sinh E_g$ has the same sign in both halves and loses its gauge denominator. Thus the three forward densities in $d^3p/(2\pi)^3$ are

$$
 \frac{6u}{d}+O(u^3),\qquad
 \frac{3u^3}{2d s_a^2}+O(u^5),\qquad
 \frac{3u^2}{d s_a}+O(u^4).
$$

Only one cross order enters $J_s$. Both enter $R_s$. Use $E=E_g+E_f$, $E-a\ge cu$ and $|e^{-k(E-a)}-e^{-ku}|\le Cku^2 e^{-c'ku}$ near zero. Each leading radial integral has relative error $O(k^{-1})$ by $\int_0^\infty u^j e^{-ku}\,du=j!k^{-j-1}$. After removing $s_a e^{-ka}/(2\pi^2 d)$ the derivative coefficients are $36k^{-4},180k^{-6}/s_a^2,72k^{-5}/s_a$, proving (1) and the limiting correlation $2/\sqrt5$.

For $R_s-s_aF_s$ the additional factor is $u\cosh a+O(u^2)$. Its first moment divided by the zeroth gives $4\cosh a/k+O(k^{-2})$. For the first diagonal restricted to $E>0$, denoted $L_s^+$, the difference $L_s^+(k)-e^a L_s^+(k+1)$ inserts $1-e^{-(E-a)}=u+O(u^2)$ in the forward comparison. The omitted negative part is exponentially small. Therefore

$$
 d_s(k)=s_a+4\cosh a/k+O(k^{-2}),\qquad
 e^a L_s^+(k+1)/L_s^+(k)=1-4/k+O(k^{-2}).
$$

Taking the logarithm gives (6). The bounds on the two endpoint means and monotonicity give $d_s(v)=s_a+o(1)$ uniformly on $[k,t]$.

## Independent products and sign thresholds

The electric derivatives are $W_+=L_++J_+$ and $W_-=S_-+J_-$. With $p_s=W_s/R_s$ the original numerator $P_v$ and determinant $\widehat\delta_v$ divided by $2 Z_N^2g^4$ are respectively

$$
 R_+ W_- - R_- W_+=R_+R_-(p_- - p_+),\qquad
 F_+ W_- + F_- W_+=F_+F_-(d_-p_-+d_+p_+).
$$

Here $Z_N$ is the thermal partition. Both products retain independent signed integrations. The secant paper takes $v=t$ but this multiplication uses only the separated readouts, valid at all the indicated $v$ by signed comparison (1). At $k$, the first correction to $L_s$ cancels on division, giving $p_+=1-2/(s_a k)+O(k^{-2})$, $p_-=2/(s_a k)+O(k^{-2})$. Thus

$$
 \frac{P_k}{\widehat\delta_k}
 =(s_a+4\cosh a/k)(-1+4/(s_a k))+O(k^{-2})
 =-s_a-\frac{1}{3357936\,k}+O(k^{-2}).
$$

Indeed $4(1-\cosh a)=-2/(2591\cdot2592)$.

Put $\rho_s=\sqrt{S_s/L_s}$ and $q_s=J_s/\sqrt{L_sS_s}$. For each fixed $\rho<1$ the derivative in $q$ of $(1+q\rho)/(1+2q\rho+\rho^2)$ equals $\rho(\rho^2-1)/(1+2q\rho+\rho^2)^2$. The other fraction is its complement. Hence when both $\rho_s\le r<1$,

$$
 p_- -p_+\le\frac{r-1}{1+r}<0,\qquad
 d_-p_-+d_+p_+\ge\frac{d_+}{1+r}-\frac{d_-r}{1-r}
 =s_a\frac{1-2r-r^2}{1-r^2}+o(1).
$$

The determinant is positive for every fixed $r<\sqrt2-1$ eventually. Equality of the numerator is possible at both ratios one and both correlations zero. At equal $d_s$ taking $q_+\uparrow1$, $q_-\downarrow-1$ approaches the determinant bound. These are tests of real Gram matrices only.

The sum $\Delta_s(v)$ of the two log energy differences telescopes exactly to $\log[L_s(k)S_s(v)/(S_s(k)L_s(v))]$. Thus

$$
 \Delta_s(v)-2\log k=\log(\rho_s(v)^2)+\log(s_a^2/5)+O(k^{-1}).
$$

Numerator failure forces $\max_s\rho_s\ge1$. Along any sequence with either failure every smaller fixed $r<\sqrt2-1$ is excluded eventually. Squaring the resulting lower limit gives $3-2\sqrt2$. This proves (3) and (8).

## Positive energy restriction and the small response

For $j=v-k\ge0$ normalize $\mathbf1_{E>0}\sinh E\,f_k(E)\,d\lambda_s(E)$ by $L_s^+(k)$. The ratio at $v$ is the expectation of $(e^{-E})^j$. Jensen for integer $j\ge1$ and the identity for $j=0$ give

$$
 \frac{L_s^+(v)}{L_s^+(k)}
 \ge\left(\frac{L_s^+(k+1)}{L_s^+(k)}\right)^j
 \ge e^{-j(a+4/k+C/k^2)} .
$$

The strictness estimates above restore $L_s(v)/L_s(k)$ with multiplicative error $1+o(1)$ uniformly, applied once to the ratio. Applying Jensen directly to the signed derivative can fail. For unit atoms at $E=\pm\log 2$, the derivative response $L(v)=3(2^{-v}-2^{v-N})/[4(1+2^{-N})]$ satisfies

$$
 L(k+2)L(k)-L(k+1)^2=-\frac{81\,2^{-N}}{64(1+2^{-N})^2}<0
$$

even when all three values are positive.

For $S_s$ the necessary input is **propagation (2), first line**, at $T$ with its exponent $E_*-1/X=a-1/X$. Each of the two diagonal entries costs at most $\|M(T)\|\le C\beta^3e^{-T(a-1/X)}$. The full-cap version (3) with $4/X$ would give a growing factor at this cut. Take $u_0=a-1/X-1/X^2>0$ eventually. On $0<E<u_0$, $\sinh E$ is bounded and $f_v/f_T\le e^{(T-v)u_0}$. Hence

$$
 \int_{0<E<u_0}\sinh E\, f_v\,d\eta_s
 \le C\beta^3 e^{(T-v)u_0-T(a-1/X)}
 = C\beta^3 e^{-T/X^2-vu_0}.
$$

The atom at $u_0$ belongs to the upper piece, bounded by $e^{-ju_0}S_s^+(k)$ using $f_v/f_k=e^{-jE}$. The atom at zero contributes zero. Dropping the negative piece is allowed for an upper bound. Dividing the low piece by $e^{-ju_0}S_s(k)$ costs at most

$$
 C\beta^3 k^6\exp\{-T/X^2+k(1/X+1/X^2)\}=o(1).
$$

Here $T/X^2$ grows as $\lfloor N/2\rfloor/\beta^{1/32}$ and $k\le32\sqrt\beta$. Also $S_s^+(k)/S_s(k)=1+o(1)$. Taking logs and subtracting proves (4) with a uniform additive $o(1)$. On (5),

$$
 \frac{C/k^2+1/X^2}{4/k+1/X}\le\max\{C/(4k),1/X\}\longrightarrow0 .
$$

Thus $\max_s\Delta_s(v)\le(2-\gamma+o(1))\log k$ and $\max_s\rho_s(v)^2\le k^{-\gamma+o(1)}$ for fixed $0<\gamma<2$. The normalized negative numerator and positive determinant in (7) tend uniformly to $1,s_a$. The length in (5) is at most $k\log k/2=o(N)$. At $t=N/3$ the upper bound in (4) exceeds the logarithmic thresholds. The physical signs, finite prefix, admissible mass and compatible trajectory remain open.

## Executed checks

```sh
set -eo pipefail
base=35acdbb7e3b8adbaa034f16573adc366e185650c
rev=26a6c790b7e952bcc7b90f3b8778d09381e4dbc5
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{polarized_energy_order_dec13,endpoint_reversal_dec13,power_clocks_dec13,ward_secants_dec13,current_threshold_dec12,power_propagation_dec13,signed_clock_window_dec13,thermal_discrepancy_dec13}.py "$joint/check_wilson_sheet_limit_dec12.py"; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
```

Ancestry and both whitespace checks passed. Only the proof and checker were added over the direct parent. The target passed **25,250** exact assertions. The eight supplier replays passed **28,169**, **20,481**, **19,172**, **6,551**, **43,776**, **77,272**, **25,403** and **2,665** checks in command order.

Independent rational runs used `python3 -I -B -`.

* **23,878 checks** included reflected two-sheet Gram measures at $N=207,210,213,216,219$ and $k=4,7,10$. Positive transfer ratios $e^{-E}$ were $2/3,3/4,4/5,7/8$, with reciprocal ratios on the negative sheet and an atom at one. The cut included the atom at $4/5$ on the high-energy side. I tested both spin assignments at **1,950** time placements, including the centered derivatives, positive restriction, negative remainder, low and high parts, telescoping and mean tilt. The two-atom example above failed direct signed Jensen in all fifteen cases as expected. Smaller synthetic periods also showed that positive spectral masses alone do not guarantee a positive derivative matrix. For sharpness I took 64 successive fractions generated from $(p,q)=(0,1)$ by $(p,q)\mapsto(q,2q+p)$. With both ratios $p/q$ and correlations $\pm(1-q^{-5})$, at equal means the determinant alternated sign with $q^2-2pq-p^2=\pm1$ while the numerator stayed negative.
* **11,944 checks** tested the first two radial orders including $E-a=u+(d+2-d^{-1})u^2/(4d s_a)+O(u^3)$ at five rational $d$ including $2591/2592$. I multiplied the original readouts before forming the quotient. The remaining tests used three rational inverse scales and all multiples of three from $36$ through $3009$ for the lower cut, relative exponent and integer midpoint arithmetic. These finite tests concern the algebra. They do not establish a finite onset for the asymptotic signs.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
