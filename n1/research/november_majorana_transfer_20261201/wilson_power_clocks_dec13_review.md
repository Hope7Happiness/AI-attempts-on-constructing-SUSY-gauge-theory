# Technical review of the power interval for Wilson Ward signs and zeros

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6) and the endpoint tail substitution. No blocking, major or minor error found.** Regularity means $\widehat\delta_t>0$ at a zero of $P_t$. Neither simplicity nor uniqueness follows. The physical sign at $t=N/3$ remains open.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `35acdbb7e3b8adbaa034f16573adc366e185650c` | `9a2423dbf1956b29d46cfd502b2df813042593a7` |
| Direct parent | `ec3d03240da26bb997ce8441153797a1c6e396e8` | `1ee921feb6b8c3b629ee88080ba400509adb85f6` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5a9160d8bb0ae75328e47f619b7cbc032f35d226) | `5a9160d8bb0ae75328e47f619b7cbc032f35d226` | `28b05a121973fc78ac3af22cbdf2b739cbd7f43d` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_power_clocks_dec13.md` | `1bfdf9718860d7a855370e2c22abe80be90548b1` |
| `wilson_power_propagation_dec13.md` | `0a4574d3e67749cd1001a4acce7f64757e2f7bab` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |
| `wilson_moving_clocks_dec13.md` | `d8839aafac0c89d7cc28ad2a99c71d3a32375bea` |
| `wilson_thermal_discrepancy_dec13.md` | `94bf1cf37b86a1dd1815054983c4fd7a0edc0ebe` |
| `wilson_endpoint_reversal_dec13.md` | `a863c2667f8f8a18aac9e63a5c8532ca2d284e87` |
| `wilson_signed_clock_roots_dec13.md` | `4b2d1a8a98464eb35baac35a75947aeca4881e90` |
| `wilson_shrinking_mass_dec13.md` | `7d138650ae1835598e391ad8628442637ecbe4b9` |
| `wilson_power_strip_dec13.md` | `31a1533b13d04425c55d7c2e171b6d21721efd7a` |
| `wilson_ward_secants_dec13.md` | `4d4076ae3516b42ea1f5d877a5e11deb2d3a573e` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_local_spectral_filter_dec13.md` | `25e55c61e8d90a18dfc293a1231bfcf28c83585e` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `check_wilson_power_clocks_dec13.py` | `9ec9aa5a2483658b61ad17def18184b7f9ed88e1` |
| `check_wilson_power_propagation_dec13.py` | `b97ae5248128b0a8d69af2333a363c7983f936d5` |
| `check_wilson_signed_clock_window_dec13.py` | `fdd2d69217bc5aab12c41a08b91b6d25d04490a8` |
| `check_wilson_moving_clocks_dec13.py` | `569f22fe83e440ad481cfd0e06cdf057c403a5a2` |
| `check_wilson_thermal_discrepancy_dec13.py` | `82c242adf51af8d88c946c9b4054ed16b9375f74` |
| `check_wilson_endpoint_reversal_dec13.py` | `065c2da5d03c8cbc31cd990fb647c2cb8ca78f55` |
| `check_wilson_signed_clock_roots_dec13.py` | `d8c48d9b1620336ea0a1e84ee04e949aca81af88` |
| `check_wilson_shrinking_mass_dec13.py` | `038a6f1724e40116a1a2dfcbb412c2d11d4523a1` |
| `check_wilson_power_strip_dec13.py` | `5b6ce8ae94554fb7668130c1c0a2ec26e9370eb8` |
| `check_wilson_ward_secants_dec13.py` | `a135b9c4789cde4801d05ac8fe65d5874218fa31` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` |
| `check_wilson_exterior_edge_dec13.py` | `d61f68ea35c88deeff1c9156551cf0768d7cc511` |

All six cited proof blobs in the reviewed text and all six in the propagation supplier match this tree. I checked the use of the earlier transfer, reflection, exterior and local inverse estimates at their stated hypotheses. This review takes those theorems as inputs.

## Incident edges in propagation section 3

At fixed links take $A_\eta=CD_W^\eta(m)$ with spin signs $\eta$, charge matrix $C$, onsite skew shift $K=Jq$ and $J=C\,\mathrm{chir}$. The negative exponent has ordered covariance $G_\eta(0)=(A_\eta+\mathrm iK)^{-1}$. Indeed the skew form in the exponent is $-A_\eta-\mathrm iK$, whose inverse with reversed indices is $G_\eta(0)$. The shifted vacuum $F_\eta(0)$ includes division by $\operatorname{Pf}(C)$.

For a coordinate set $S$ multiply the shifted exponential by $1+\mathrm iK_{ij}\lambda_i\lambda_j$ for every pair $i<j$ avoiding $S$. These even factors commute. The surviving choices are precisely matchings $M$ outside $S$. With $[M]$ the list of consecutive ordered pairs, one obtains

$$
 F_\eta(0)
 \sum_{\substack{v(M)\cap S=\varnothing\\\mathrm{matchings}}}
   \left(\prod_{(i,j)\in M}\mathrm iK_{ij}\right)
       \operatorname{Pf}\big((G_\eta(0))_{[M],[M]}\big)
 =P_\eta(S)=\frac{\operatorname{Pf}(-A_\eta-\mathrm iK[S])}{\operatorname{Pf}(C)} .
$$

Here $v(M)$ is the vertex set and $K[S]$ retains every edge incident to $S$. The return to the original exponent therefore inserts $1-\mathrm iK_{ij}\lambda_i\lambda_j$ on all those edges, including one endpoint in $S$ and one outside. Neither expansion divides by the original Pfaffian.

Moving two-slot blocks across each other is even. After specifying the open paths, move the untouched blocks after the path blocks, keeping the ordered external slots first. Disconnected Wick pairings on those untouched slots sum to $P_\eta(S)$ with $S$ **all** open vertices, including the endpoints of paths of one Wick edge. The same factorization on selected cycles leaves $P_\xi(S)$ for the unchanged spin choice $\xi$. Expanding the seam sign as one plus its change keeps all unselected windings in that coefficient. The external matching sign remains that of the original ordered list.

With $\beta=4\log N$, $X=\beta^{1/64}$ and $b=\log X$, the reflection parameters $R,L,H$ of propagation section 2 give

$$
 \frac{RL}{H}\le C X^{-1}b^{34},\qquad
 \beta^{-221/220}(H+R)^4\le C X^{-64/220},\qquad
 \frac{\beta X^{-22}}{R^4}\ge c X^{30} b^{-36}.
$$

The first two losses vanish. The last dominates $\log\beta$ for every surviving distinguished sublist. Each of the primary and incident matchings uses each coordinate at most once, hence at most 24 distinguished centers per site in total. The signed bound applies before relaxing disjointness. Enlarging each weighted entry supremum by $Ue^{-R}$ for the corresponding row bound $U$ adds at most $CR^4e^{-R}U$ to that row and costs at most $R$ in its normalized log coefficient bound. The residual ratio with the scalar factor two is at most $2(1+o(1))/8$ through shift parameter $t=\beta^2$. Thus the inverse row costs at most $\beta$ there. The onsite shift row costs at most $CX^2b^2\beta^{-60}\le\beta^{-59}$. Anchoring incident edges at distinct vertices of $S$ costs at most $(1+C\beta^{-58})^{|S|}\le2^{|S|}$ including both additional rows.

For two signs differing in time, logarithmic differentiation gives
$\partial_t\log F_\eta(t)=\operatorname{Tr}(G_\eta(t)\mathrm iJ)/2$.
The common leading term at infinity makes the logarithm of the ratio at zero the **negative** integral of the difference. The large-$t$ onsite terms cancel, leaving row cost $CX^2b^2/t^2$. Every surviving trace winds in time. For $2/X\le|m|\le1/2592$, set $E_*=|\log(1+m)|$ and $a=E_*-1/X$. The integrated cost is bounded by $CN^4\beta^3e^{-aN}$. A selected cycle and an open path with $j$ shift edges cost respectively at most

$$
 24N^4e^{-aN}(4\beta^{-58})^j\quad(j\ge1),\qquad
 4\beta(4\beta^{-58})^j\quad(j\ge0)
$$

before the path distance gain. Starting at the first unused external slot permits summing over the final coordinate by a single row bound, as the external coordinates are distinct. Repeated coordinates give zero. The two profiles $N^{-3/2}$, the field divisions $g^{-2}=\beta/4$ and three spatial sums then give $\|M(t)\|\le C\beta^2 X^3 e^{-ta}\le C\beta^3e^{-ta}$ for the positive eight-output matrix $M(t)$ at separation $4\le t\le\lfloor N/2\rfloor$.

## The cut and the unit difference

Take $3\mid N$, the physical spin signs and $T=\lfloor N/2\rfloor$. For signed energy $E$, the actual and reference two-weight measures $\mu,\nu$ of a unit adjoint list use $f_t(E)=e^{-tE}/(1+e^{-NE})$. The discrepancy $\epsilon_N$ is $N^{-4}$ plus the supremum of the absolute cumulative difference over cuts, unit lists and the full cap. Exactly

$$
 -\partial_0^c f_t(E)=\frac{f_{t-1}(E)-f_{t+1}(E)}2=\sinh E\,f_t(E),
 \qquad f_t(E)/f_T(E)=e^{(T-t)E}.
$$

For $4\le t\le N/3$, $f_t$ is log concave. The logarithmic second derivative of $|\sinh E|f_t(E)$ on either open half-line is
$-1/\sinh^2 E-N^2e^{NE}/(1+e^{NE})^2$.
Thus the full variations are bounded by $C,C/t$ using $|\sinh E|f_t(E)\le|E|e^{-(t-1)|E|}$. When $a_0=\max(0,E_*-4/X)>0$, restriction to $[a_0,\infty)$ including the jump costs at most $Ce^{-ta_0}, C(a_0+1/t)e^{-ta_0}$ by putting $E=a_0+y$ and maximizing $ye^{-(t-1)y}$. Integration by parts uses the cumulative **left** limit at $a_0$. This includes a possible atom there.

The case $a_0=0$ uses the full variations, including at $m=0$. Otherwise $E_*\le2|m|$ implies $|m|>2/X$. For $E<0$ the derivative and value together cost at most $2e^{(T-t-1)E} f_T(E)\le2f_T(E)$. Below $a_0$ on the positive side they cost at most $Ce^{(T-t)a_0}f_T(E)$. Hence the actual discarded integral is bounded by

$$
 C\beta^3 e^{(T-t)a_0-T(E_*-1/X)}
 =C\beta^3 e^{-ta_0-3T/X}
 \le C D\epsilon_N e^{-ta_0},\qquad D=|m|+1/t .
$$

Here $D\epsilon_N\ge N^{-5}$ and $T/(X\log N)\to\infty$. For the reference, $(N-t)E_*-ta_0\ge NE_*/3>4N/(3X)$ on the negative branch. Its positive branch starts above $a_0$. This proves (4).

For $v=|k|$ the reference energy is at least $E_*+cv$, its density at most $Cv$ and its derivative multiplier at most $C(|m|+v)$. Both thermal replacement errors are bounded by $e^{-(N-t)E}$ on positive energy after reflection. For $j=3,4$ use
$\int_0^\infty v^j e^{-c(N-t)v}\,dv=j!/[c(N-t)]^{j+1}$.
This gives (5) since $N-t\ge t$ and $N^{-1}\le D$.

## Product orientation and all zeros

The readouts $c_i,e_i$ use the full and electric sinks against the full probe. The original $\tau_1=\partial_0^c e_2,\tau_2=\partial_0^c e_1$ give

$$
 \frac{\widehat\delta_t}{Z_N^2}=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\qquad
 \frac{P_t}{Z_N^2}=(\partial_0^c c_1)(\partial_0^c e_2)-(\partial_0^c c_2)(\partial_0^c e_1).
$$

The two integrations stay independent. For forward values $C_i,L_i$ in $g^2$ units and negative differences $U_i,V_i$, the products in $Z_N^2g^4$ units are $C_2V_2-C_1V_1$ and $U_1V_2-U_2V_1$ in this order. With $A=t^{-4}e^{-tE_*}$ the signed comparison gives $C_2\ge cA$, $U_2\ge cAD$, $2V_2=U_2+O(AD/t^2)$, $C_1=O(A/t^2)$ and $|V_1|\le CAD$. Thus the forward determinant is at least $cA^2D$ for large fixed $t_0$.

By (4)–(5) and finite polarization the entry errors are at most $CAq,CADq$ with $q=t^4\epsilon_Ne^{t\min(E_*,4/X)}$. For $t\le T_N$,

$$
 T_N\le\sqrt N,\qquad
 q\le\epsilon_N^{1-4/8-4/32}=\epsilon_N^{3/8},\qquad
 t^7\epsilon_N\le\epsilon_N^{1/8}.
$$

The two product errors are bounded by $CA^2D(q+q^2)$ and $CA^2D^2(q+q^2)$. The first preserves half the lower bound. Subtracting the two quotients costs $CDq$, since the forward quotient is bounded by $CD$. Signed comparison (9) supplies the remaining $C(|m|/t+t^{-4})$ error in (2). For $|m|\ge1/t$ the new cost is at most $C|m|\epsilon_N^{3/8}$. For $|m|<1/t$ it is at most $Ct^3\epsilon_N\le Ct^{-4}\epsilon_N^{1/8}$. Since

$$
 \frac{d}{dm}\sinh(\log(1+m))=\frac{1+(1+m)^{-2}}2>\frac12 ,
$$

choose $t_0,K$ sufficiently large, then increase $t_0$ to put $K t_0^{-4}<1/2592$. This gives opposite signs with the stated margin from $K t^{-4}$ to both endpoints. Continuity gives existence. Every zero has $|t^4m|\le K$.

For $\mu=t^4m$ bounded and $t\to\infty$, moving clocks (4) applies at unit time ratio with $B=2$, $b_t=1/t$ because $t^4(1-1/t)^{-2t}\epsilon_N\to0$ and (6) holds. The angular mean of the quartic term is $r^4(1+3/5)/8=r^4/5$ at radius $r=|tk|$. The leading terms of $\pi^2(t^4C_2,t^5U_2,t^5V_2,t^8U_1,t^8V_1)$ are

$$
 \left(\frac92,18,9,0,-6\left[\mu\frac{3!}{2^4}+\frac{7!}{5\cdot2^8}\right]\right).
$$

The scaled quotient has leading term $18(9\mu/4+189/8)/(81/2)=\mu+21/2$. Its uniform error is $O_K(t^{-2}+t^7\epsilon_N)$, giving (3) at every zero. The weaker hypothesis $t^7\epsilon_N\to0$ suffices for this error. No mass derivative is used.

## Size of the interval and the lower endpoint

For fixed $0<d<1/320$ take $d<c<c'<1/320$ in exterior (7) at $m=0$. The actual mass in $(-dg^2,dg^2]$ is exponentially small in $Ng^2$ since $\log(1+cg^2)/g^2\to c$. The full vector reference in $g^8$ units has limit
$24\pi^{-2}\int_0^{d/2}u^3\,du=3d^4/(8\pi^2)$.
Two cuts and four diagonal rows of squared norm two cost $16\epsilon_N$. Taking the limit inferior before $d\uparrow1/320$ gives

$$
 \liminf\beta^4\epsilon_N\ge\frac{4^4\cdot3}{128\pi^2\,320^4}
 >2^{-40},\qquad X\ge 2^{-40/256}\epsilon_N^{-1/256}
 \ge\tfrac12\epsilon_N^{-1/256}
$$

eventually for the last two inequalities. Also $\epsilon_N^{-1/8}/[\epsilon_N^{-1/256}\log(1/\epsilon_N)]\to\infty$. Both terms defining $T_N$ imply (1) after flooring. The upper bound $T_N\le32\sqrt\beta$ excludes $N/3$ eventually.

At $t=N/3$ and $m=-1/2592$ take $a=-\log(1+m)$ as in endpoint reversal. Its $\epsilon$ measures four diagonal cumulative errors and satisfies $\epsilon\le2\epsilon_N$. Keep its $h=\max\{(256\pi^2\epsilon/3)^{1/4},(1+\log N)^2/N\}$ and $\theta=e^{-th/2}$. With $l=12(h+4/X)$ we have $a-l>a/2$ eventually. For each diagonal measure the two spin positions together cost at most $4\|M(T)\|$ on $E<0$, using the negative-sheet estimate above. On $0\le E\le a-l$ the cost is at most $Ce^{(T-t)(a-l)}\|M(T)\|$. Propagation (3) and $t/3\le T-t\le t/2$ give

$$
 (T-t)l-4T/X\ge4th+10t/X,\qquad
 e^{(T-t)(a-l)}\|M(T)\|\le e^{-ta-4th}.
$$

Thus the lower discarded tail in reversal (5) still works. Current threshold (3)–(4) with $\rho=1/8$ and $j=1$ gives $-\partial_0^c M(t)\ge(\sinh a)M(t)/2>0$. This gives $R_+,R_->0$ for the full spin sums. Reversal (8) remains conditional on both unproved cumulative comparisons. There is no unconditional physical sign or physical regular root here.

## Executed checks

```sh
set -eo pipefail
base=35acdbb7e3b8adbaa034f16573adc366e185650c
rev=5a9160d8bb0ae75328e47f619b7cbc032f35d226
sub=n1/research/november_majorana_transfer_20261201
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{power_clocks,power_propagation,signed_clock_window,moving_clocks,thermal_discrepancy,endpoint_reversal,signed_clock_roots,shrinking_mass,power_strip,ward_secants}_dec13.py "$sub/check_wilson_current_threshold_dec12.py"; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
git show "$rev:$sub/check_wilson_exterior_edge_dec13.py" | python3 -I -B -
```

Both whitespace checks passed. Only the proof and checker were added over the direct parent. The twelve programs passed **20,481**, **43,776**, **77,272**, **107,024**, **25,403**, **28,169**, **2,810**, **178,961**, **6,867**, **19,172**, **6,551** and **122,262** exact assertions in command order.

Independent runs used `python3 -I -B -`.

* Seed $2701312$ gave twelve skew matrix pairs in dimensions $4,6,8$, with dense shifts on blocks of at most four or shifts pairing opposite coordinates. Six original matrices had two zero rows and columns. All shifted inverses were computed over Gaussian rationals. For every one of **1,344** coordinate sets both restoration sums agreed with the directly computed incident Pfaffian. Keeping only internal edges changed **1,080** answers. For **392** ordered two-row and **688** ordered four-row insertions I enumerated Wick pairings and retained only systems with every vertex reachable from the external rows. The sum with incident coefficients agreed with the signed complementary minor of the original matrix in every case.
* Seed $2701314$ gave **11,170** rational checks. Periods $36,39,48,63,93$ and nine transfer ratios from $1/7$ to $7$ tested both sheets, centered differences, the full line and cutoff atoms at ratios $2591/2592,64/65,4/5$. Omitting the cutoff atom changed all **1,200** restricted sums. I checked both original product orientations and their errors on **1,000** perturbed tables, the leading quotient on **101** scaled masses and both endpoint exponents for every multiple of three from $36$ through $3000$.

These finite checks test the algebra. The asymptotic statements use the analytic estimates above. They give no finite onset cutoff.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
