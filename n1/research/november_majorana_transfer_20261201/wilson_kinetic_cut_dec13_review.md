# Independent review of the Wilson kinetic and spatial action comparison

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6) for the stated charged columns and logarithmic family. No blocking, major or minor error found.** The weighted high-spin estimate uses the partition bound before any differentiation. Its surface error is paid once. Both operators in (1) act on the correct side of the polar transformation.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` | `1657ca141448994c46040807f3aa255dc951718a` |
| Sole direct parent | `7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f` | `2625c93fc0d038cd9577fe46f1a87297d48f5fbe` |
| Kinetic cut | `b8fb13e1e56472c19d58ba6c4f02584ade98f4e9` | `5b1cd62daade84815e9c4efdcba6567e12ad16af` |

Input main has parents `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` and `607a242bd5ef199f061b32c87722b5e0e9a057b8`. The reviewed commit descends from input main. The immediate diff adds only the proof and its checker. The four cited suppliers and their checkers agree with the parent. The charged supplier includes the interval clarification at that parent. The other three suppliers match input main.

| Proof, direct suppliers and checkers relative to `n1/research/november_majorana_transfer_20261201` | Git blob | SHA-256 |
|---|---|---|
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |
| `check_wilson_kinetic_cut_dec13.py` | `82e625c1d52517683dece8fc446f487f3a8b1619` | `722d86d9f7902b8200da8b0cf790c1a71b867ace707cf21d14503d4659f6ae52` |
| `wilson_charged_curvature_dec13.md` | `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8` | `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da` |
| `check_wilson_charged_curvature_dec13.py` | `504d02f7a077e3d0a8db647c8c0d2916aa5912b5` | `70edb1d4002edeaa31f4c50df74608f2d8ca9a5e9b8d6cd98013455504c8c1b8` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/check_wilson_sheet_rosters_dec12.py` | `1407033673e5a7d50054a32c88b2593b7888f91d` | `71f565c3a3fd59fdb20e4df44c582ccd83871fbdd9e4c73de201fac092182edb` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` | `0cafd469138652299021950663506ecf7763b14c527b0cd6fa04e1c5731b692c` |
| `../joint65_20261211/electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` | `8e6ec789d17c67d5eb7ca37ac74b2628d54c3fe3085484c85a077cf7b3b888a7` |
| `../joint65_20261211/check_electric_thermal_law_dec12.py` | `c0f2b2c97b8f139e80b2913cf393e674ec30a8bb` | `102a6b11f8d559595022288e9faa926ec7fe979a820cc64a334948bfe60479a9` |

| Additional replica, surface and one-link inputs relative to the same directory | Git blob | SHA-256 |
|---|---|---|
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `../joint65_20261211/check_wilson_thermal_tails_dec12.py` | `538ba144399e2a722c55150ca784759d778cd328` | `05aae850a9e5050b5d8945511de8bdbfd10c379fce85128c17bbe082b2d65806` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `check_wilson_signed_pressure_dec12.py` | `c34a77f95de7d8d250dd6759cf92d1d46292ec1f` | `b18d2054fbe6963d3f4ed29182be19f1aa5a9b9376fb7f278b0761e1af7aa569` |
| `wilson_signed_pressure_sources_dec12.json` | `b6e9457d6fe00806ce42fe8fd20ce63cb983b136` | `52fcdf1ffeb69e05bae7b16a28151274489a86e1d4440165b4b14d0467b7313c` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `../wilson_signed_electric_flux/verify_flux.py` | `fe609698ce8e23c6ed3a1813ced34fed33d6893c` | `2153a057d55c2618690e256fa76f1684caca821e868f67185900f3bf84a4eb6e` |

## Polar placement and trace bound (2)

Use $V=N^4$, $V_s=N^3$, $N\ge36$, $|m|\le1/2592$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, and $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$. The asymptotic estimates hold for sufficiently large $N$. Retain periodic links and spatial spin, antiperiodic spin time, Gauss invariance and the original signed thermal integral $Z_N$.

Take $\Psi$ in the potential centering of charged curvature, before any further balanced-frame rotation. This includes both orders of its thermal and bounded-energy interval columns, both parities and fixed finite direct sums with $\|\Psi\|_2^2\ge e^{-C_0N}$. The interval with entry energy $-\log(\lambda_i/\lambda_j)$ for transfer eigenvalues $\lambda_i,\lambda_j$ gives the threshold adjoint mass with the direct row, as specified in the parent. The subscript $2$ denotes Hilbert–Schmidt norm with all right spectators.

Write $v$ for spatial Wilson multiplication, $B=vF_m^{\rm can}$ for the full spatial density and $K$ for temporal convolution. In sheet rosters Section 2 the factors of $G=B^{1/2}K^{1/2}$ have zero kernel and dense range. The polar unitary $U$ thus gives

$$
 G=UT^{1/2},\qquad T=G^\dagger G,\qquad T'=GG^\dagger=UTU^\dagger.
$$

Charged curvature (2) factors $\Psi=((T')^N/Z_N)^{1/(2N)}Y$ with $\|Y\|_q\le C e^{CN}$ in Schatten norm $q=2N/(N-1)$. Consequently $\Xi=U^\dagger\Psi=(T^N/Z_N)^{1/(2N)}U^\dagger Y$, with $\|\Xi\|_2=\|\Psi\|_2$. Only the left index moves.

Each link projection onto doubled spin $l_e$ commutes with Gauss transformations at both endpoints. For a real joint multiplier $W$, $\mathbb E_\Xi$ denotes the probability defined by the squared joint projections on $\Xi$, divided by $\|\Xi\|_2^2$. For bounded $e^W$, Schatten Hölder with $1/(2N)+1/q=1/2$ gives

$$
 \begin{aligned}
 \mathbb E_\Xi e^W
 &=\frac{\|e^{W/2}\Xi\|_2^2}{\|\Psi\|_2^2}\\
 &\le\frac{\|Y\|_q^2}{\|\Psi\|_2^2}
 \left[\frac{\operatorname{Tr}[(e^{W/2}Te^{W/2})^N]}{Z_N}\right]^{1/N},\\
 \operatorname{Tr}[(e^{W/2}Te^{W/2})^N]
 &=\operatorname{Tr}[(B^{1/2}Ke^W B^{1/2})^N].
 \end{aligned}
$$

The last equality takes the two Gram operators of $B^{1/2}K^{1/2}e^{W/2}$. Only $K$ and $e^W$ need commute. For unbounded weights cap $e^W$ from above. The summability checks below give trace-norm convergence of $K\min(e^W,M)$ to $Ke^W$ as the cap $M$ tends to infinity, by positive diagonal domination including multiplicities. At fixed volume the full Fock factor is finite, the Gauss compression is contractive and $B$ is bounded. Telescoping the $N$th powers therefore gives trace convergence. The left side follows by monotone convergence. Taking logs proves (2).

## One temporal orientation in (3)

With $I_\nu(x)$ the modified Bessel function, the one-link convolution eigenvalue is $\lambda_l(x)=2e^{-x}I_{l+1}(x)/x$ with multiplicity $(l+1)^2$. Its sum with multiplicities is the kernel at identity, equal to one. For small real $h$ use the sum $W$ of $\log[\lambda_{l_e}(\beta e^h)/\lambda_{l_e}(\beta)]$ over the $V_s$ bonds of a single direction. The product $Ke^W$ replaces exactly these one-link eigenvalues at every time step, preserving summability. The entire temporal orientation has its gauge weight multiplied by

$$
 \exp\left[(1-e^h)\beta\sum_{f\ \mathrm{faces\ in\ the\ orientation}} E_f\right],
 \qquad E_f=1-\tfrac12\operatorname{tr}_{\mathbf2}U_f .
$$

All-period estimate (10) bounds the absolute numerator with the physical signed denominator. With $\mu=3(V-1)/(4V)$, $V/N=V_s$ and $|1-e^h|\le C|h|$, it gives

$$
 \log\mathbb E_\Xi e^W\le CN+V_s[(1-e^h)\mu+C(\eta+h^2)].
$$

The coefficient of the temporal action has the required sign for both tilts. The original density and temporal holonomy remain in the trace.

## High-spin spectral weights in (4)

For $x>0$ and Bessel order $\nu\ge1$, put $r=I_{\nu+1}(x)/I_\nu(x)$ and $b_c(x)=e^{-\operatorname{arsinh}(c/x)}$. The positive derivative of $r$ is the variance of the coordinate under the probability obtained by normalizing $e^{xt}(1-t^2)^{\nu-1/2}dt$ on $[-1,1]$, by the integral formula for $x^{-\nu}I_\nu(x)$. The Riccati equation $r'=1-(2\nu+1)r/x-r^2>0$ gives $r<b_{\nu+1/2}$. For the lower bound,

$$
 \frac1r=\frac{2(\nu+1)}x+\frac{I_{\nu+2}}{I_{\nu+1}}
 <\frac{2(\nu+1)}x+b_{\nu+3/2}
 <\frac{2(\nu+1)}x+b_{\nu+1}=\frac1{b_{\nu+1}} .
$$

The one-link kinetic cost $u_l=\log[\lambda_0(\beta)/\lambda_l(\beta)]$ therefore satisfies

$$
 \sum_{\substack{1\le\nu\le l\\\mathrm{Bessel\ orders}}}
  \operatorname{arsinh}\frac{\nu+1/2}{\beta}
 \le u_l\le
 \sum_{\substack{1\le\nu\le l\\\mathrm{Bessel\ orders}}}
  \operatorname{arsinh}\frac{\nu+1}{\beta}.
$$

Write $d(l)=l\log(1+l/\beta)$. For $l\ge1$, at least $l/2$ terms of the lower sum are bounded from below by $\log(1+l/(2\beta))$. Each term of the upper sum is bounded by $\log(1+4l/\beta)$. Concavity of $\log$ gives $d(l)/4\le u_l\le4d(l)$, with both sides zero at $l=0$.

For $j=\lceil\sqrt\beta\log\beta\rceil$, $a_0=1/16$, use $M_l=(e^{a_0d(l)}-1)\mathbf1_{\{l\ge j\}}$. Since $\lambda_0(\beta)\le1$ and $d$ is increasing,

$$
 \begin{aligned}
 p&=\sum_{\substack{l\ge0\\\mathrm{doubled\ spins}}}
          (l+1)^2\lambda_l(\beta)M_l\\
 &\le e^{-d(j)/16}
  \sum_{\substack{l\ge j\\\mathrm{doubled\ spins}}}(l+1)^2e^{-d(l)/8}
 \le C(1+\beta)^3e^{-(\log\beta)^2/32}
 \le C e^{-c(\log\beta)^2}.
 \end{aligned}
$$

Indeed $j\le\beta$ eventually, $d(j)\ge j^2/(\beta+j)$ and $d(l)\ge l\log2$ above $\beta$. The selected link multiplier $1+M_l$ therefore has kinetic trace $1+p$. Its additional kernel with spin characters $\chi_{l/2}$ is

$$
 \sum_{\substack{l\ge0\\\mathrm{doubled\ spins}}}
      (l+1)\lambda_l(\beta)M_l\chi_{l/2}.
$$

The series is absolutely uniform by $|\chi_{l/2}|\le l+1$. It is real, central, invariant under inversion, and bounded in modulus by $p$. This supplies the reflection hypotheses even though the spectral weight is unbounded.

## Replication and the surface error in (4)

Let $n=2\lfloor N/8\rfloor$. There are $N-4n$ slabs of width five and $5n-N$ of width four in each axis. Thus $n$ is even, $4n\le N\le5n$ and $n^3/V_s\ge1/125$. Select bond origins at offset one in all spatial slabs and set $e^W$ equal to the product of $1+M_{l_e}$ on these $n^3$ bonds. The trace in (2) has $N n^3$ possible marked positions. Expand this product over subsets of positions.

For each subset $A$, spatial transfer rotation puts a norm-one parity factor $\Pi$ at a periodic seam. For slab operators $A_j$ of all periods (4), Schatten Hölder yields

$$
 |\operatorname{Tr}\Pi A_1\cdots A_n|
 \le\prod_{j\ \mathrm{slabs}}
     [\operatorname{Tr}((A_j^\dagger A_j)^{n/2})]^{1/n}.
$$

The bounded real central kernel gives the reversed mark under adjunction. For the last rotation, original time has ordinary trace. Its factors $B^{1/2}K_iB^{1/2}$ use the marked convolution $K_i$ at the corresponding gap. Every gap lies in exactly one slab, including consecutive marked times. Half densities are unmarked. Four applications give each replicated cell $b$ power $1/n^4$. If its widths are $d_{b,i}$ and it has $k_b$ marks, then

$$
 V_b=n^4\prod_{i\ \mathrm{axes}}d_{b,i},\qquad
 n^{-4}\sum_{b\ \mathrm{cells}}V_b=N^4,\qquad
 0\le k_b\le5,\qquad
 \sum_{b\ \mathrm{cells}}k_b=|A|.
$$

There are $k_bn^4$ marks in that cell's replicated torus. In a transverse spatial direction reflected offsets alternate between $1$ and $d-1$ for width $d$, including the periodic seam. The marked levels have spacing at least two. Each missing face has a present opposite and four present lateral faces. The ordered cube identity and chord Cauchy bound the missing deficit by five times the sum of these five deficits. Each present face is charged at most twice. Thus the surviving action is at least $1/11$ of the full action.

For a nonempty cell the kernel supremum, the canonical upper and lower comparisons of signed pressure (3)–(5) and the pure comparison following electric flux (4) give a bound relative to its four-antiperiodic partition $Z_{4,b}$ of

$$
 p^{k_b n^4}e^{C V_b},\qquad V_b/n^4\le5^4 .
$$

The pure comparison costs $(11^{3/2})^{6V_b}=11^{9V_b}$ by changing each of the six orientations. An empty cell retains exactly $Z_{4,b}$. After the roots the additional factor is at most $(Cp)^{|A|}$ because the number of nonempty cells is at most $|A|$.

By signed surface (3), the log error relative to $V_b p_\infty(\beta,m)$, with $p_\infty$ the common infinite-volume pressure, is at most $C V_b/n+C\log(1+\beta)$ per cell. The original spatial seams cost at most $72N^3/(1+m)$ by signed pressure (1). The bulk terms cancel by the displayed volume identity, giving

$$
 n^{-4}\sum_{b\ \mathrm{cells}}\log Z_{4,b}-\log Z_N\le C N^3.
$$

Summing the subset bounds gives the trace ratio at most $e^{CN^3}(1+Cp)^{N n^3}$. Equation (2) divides its logarithm by $N$, giving $CN+CN^2+C n^3p$. This bound is uniform over translations of the spatial selection. The average of the translated exponents equals $a_0(n^3/V_s)$ times the whole high-spin sum. Jensen in the same column, followed by nonnegativity, proves

$$
 \log\mathbb E_\Xi
 \exp\left[\frac{a_0}{125}
  \sum_{\substack{e\ \mathrm{bonds\ in\ one\ direction}\\l_e\ge j}}d(l_e)\right]
 \le C N^2+C V_s e^{-c(\log\beta)^2}.
$$

This uses the full exponential inside the replicated trace. No tangent at zero, indicator identity for $M_l$, or probabilistic independence of charged spin labels enters the estimate.

## Derivative estimate and centering in (5)–(6)

Use $\nu=l+1$, $c_l=l+3/2$ and the same adjacent ratio $r$. Electric thermal law (11) follows by subtraction,

$$
 \begin{aligned}
 (b_{c_l}-r)'&=b_{c_l}'-(b_{c_l}+r+2c_l/x)(b_{c_l}-r),\\
 b_{c_l}'&=\frac{c_l b_{c_l}}{x\sqrt{x^2+c_l^2}}\le c_l/x^2,\qquad
 b_{c_l}+r+2c_l/x=1/b_{c_l}+r\ge1 .
 \end{aligned}
$$

Integration from $x/2$ gives $0\le x(b_{c_l}-r)\le xe^{-x/2}+4c_l/x$ and

$$
 x\partial_x\log\lambda_l(x)=l+x(r-1)
 =\sqrt{x^2+c_l^2}-x-\frac32-x(b_{c_l}-r).
$$

For $l<j$ the linear sums of the Bessel bounds are $l(l+2)/(2\beta)$ and $[l(l+2)+l]/(2\beta)$. The cubic remainder in $\operatorname{arsinh}$ is at most the cube of its argument divided by six. Hence

$$
 u_l=\frac{l(l+2)}{2\beta}+O(j/\beta+j^4/\beta^3).
$$

For $x=\beta e^y$ and small fixed $|y|$, the square-root remainder is bounded by $c_l^4/(8x^3)$ after subtracting $x+c_l^2/(2x)$. Since $c_l^2-l(l+2)=l+9/4$, the derivative is $e^{-y}u_l-3/2+O(\beta^{-1/2}(\log\beta)^4)$. For $j\le l\le\beta$, rationalization gives $\sqrt{x^2+c_l^2}-x\le C l^2/\beta\le C d(l)$. For $l>\beta$ use $c_l\le C l\le C d(l)$. Both absorb the remaining derivative terms, and $u_l\le4d(l)$ bounds the comparison term.

Integrating the individual log eigenvalues over $0\le y\le h$, reversing the limits when $h<0$, therefore gives

$$
 \left|W-(1-e^{-h})\sum_{e\ \mathrm{bonds}}u_{l_e}
                    +\tfrac32 h V_s\right|
 \le C|h|\left[V_s\beta^{-1/2}(\log\beta)^4
         +\sum_{\substack{e\ \mathrm{bonds}\\l_e\ge j}}d(l_e)\right].
$$

Here the bonds remain in one direction. Set $b=(1-e^{-h})/2$. Apply Cauchy–Schwarz to the two exponential factors with exponents $W/2$ and half the high-spin error. The squared factors are controlled by (3) and (4) when $C|h|\le a_0/125$. The deterministic contribution per bond after subtracting the center is

$$
 \frac{\mu}{2}(1-e^h)+\frac34 h-\frac34 b
 =\frac34(h-\sinh h)-\frac3{8V}(1-e^h).
$$

Its magnitude is bounded by $C(h^2+|h|/V)$. Also $1/N$, $\beta^{-1/2}(\log\beta)^4$ and $e^{-c(\log\beta)^2}$ are each $o(\eta)$. Since $h=-\log(1-2b)$, both signs of small $b$ are available and $|h|\le C|b|$. This proves

$$
 \log\mathbb E_\Xi
 \exp\left[b\left(\sum_{e\ \mathrm{bonds}}u_{l_e}-\tfrac34 V_s\right)\right]
 \le C V_s(\eta+b^2).
$$

With $Q=K/\lambda_0(\beta)^{3V_s}$ the full nonnegative kinetic generator is $H_K=-\log Q=\sum_{e\ \mathrm{spatial\ links}}u_{l_e}$. For each direction use both Markov signs at $|b|=c_1\min(y/3,1)$ with $c_1$ sufficiently small. The union bound at $y\ge C\sqrt\eta$ gives

$$
 \Pr_\Xi(|H_K/V_s-9/4|\ge y)\le6e^{-cV_s\min(y^2,y)} .
$$

The spatial generator $H_v=-\log v$ sums the three spatial action orientations. Charged curvature (1) gives the corresponding tail on $\Psi$, absorbing $|3\mu-9/4|=9/(4V)$ into the threshold. Integrating both tails against $py^{p-1}dy$ for fixed $p>0$ gives moments $O_p(\eta^{p/2})$. In particular $p=2$ proves the first line of (1), including the required operator domains.

## Exponentiation in (1)

For $t=sV_s\ge0$ and either normalized action eigenvalue $x\ge0$,

$$
 |e^{-tx}-e^{-9t/4}|\le
 \begin{cases}
 t e^{-t}|x-9/4|,&x\ge1,\\
 \min(1,9t/4),&0\le x<1 .
 \end{cases}
$$

The lower sector has probability at most $6e^{-cV_s}$ by the fixed deviation $5/4$. Its square root still decays exponentially. Apply spectral calculus first on $\Xi$ for $H_K$, then on $\Psi$ for $H_v$. Since $\Xi=U^\dagger\Psi$,

$$
 \begin{aligned}
 \|(Q^sU^\dagger-U^\dagger v^s)\Psi\|_2
 &\le\|(Q^s-e^{-9t/4})\Xi\|_2+\|(v^s-e^{-9t/4})\Psi\|_2\\
 &\le [C\sqrt\eta\,t e^{-ct}+C\min(1,t)e^{-cV_s}]\|\Psi\|_2 .
 \end{aligned}
$$

This includes $s=0$ and fixed $sV_s$. The generator bound precedes the functional calculus. No differentiation of a bound on an exponential moment is needed.

## Exact replay

I ran the following from the repository root.

```sh
rev=b8fb13e1e56472c19d58ba6c4f02584ade98f4e9
base=0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = 7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{kinetic_cut,charged_curvature}_dec13.py "$joint"/check_{wilson_sheet_rosters,wilson_all_periods,electric_thermal_law,wilson_thermal_tails}_dec12.py n1/research/wilson_signed_electric_flux/verify_flux.py; do
 git show "$rev:$f" | python3 -I -B -
done
f="$sub/check_wilson_signed_pressure_dec12.py"
test "$(git hash-object "$f")" = "$(git rev-parse "$rev:$f")"
git diff --quiet "$rev" -- "$sub/wilson_signed_pressure_sources_dec12.json" "$sub/signed_pressure_dec12_inputs"
python3 -I -B "$f" | python3 -I -B -c 'import json,sys; r=json.load(sys.stdin); print(r["result"],r["assertions"],r["source_blobs"])'
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_kinetic_cut_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_kinetic_cut_dec13.md
Wilson kinetic cut: 22568 exact checks
Wilson charged curvature: 7303 exact checks
{'HS weights': 64, 'mass factor': 64, 'placement shift': 832, 'two marks': 2112, 'chain exponents': 21, 'powers sum': 287, 'disk': 1435, 'split': 1435, 'terminal power': 4305, 'small norm': 1435, 'time difference': 396, 'Cauchy disk': 1320, 'cyclic counting': 19661, 'collisions': 9, 'radius bound': 1364}
Total 34740
{'positive lengths': 1165, 'slabs': 1165, 'replicated volumes': 1165, 'marks': 1165, 'surface': 1165, 'marks after reflection': 2208, 'other faces retained': 2208, 'overlap count': 2208, 'reflected operator': 192, 'time cut': 192, 'cyclic seam': 192, 'translation average': 32, 'sort length': 6480, 'internal': 6480, 'Casimir shift': 81, 'square root': 405}
Total 26503
electric thermal law {'bessel_barrier': 1, 'bessel_slope': 1, 'phi_slope': 1, 'rationalization': 1, 'multiplier': 1, 'quaternion': 1, 'real_majorant': 2, 'log_slope': 1, 'envelope': 24048, 'character': 96, 'character_second': 96, 'tail_threshold': 50, 'curl_rank': 1, 'projection': 1, 'horizontal': 4, 'whitening': 4, 'complement': 21384, 'packing': 602, 'density': 6} total 46301
Wilson thermal tails {'centering': 6, 'curvature': 576, 'tangent': 36, 'midpoint': 180, 'ordered slope': 180, 'parity Holder': 7380, 'four axes': 65536, 'subset sum': 17, 'density': 192, 'disjoint': 192, 'multiplicity': 192, 'five faces': 192, 'ordered edge': 4, 'ordered boundary': 1, 'weights': 400, 'log scaling': 2400, 'rationalization': 2400, 'linear': 2400, 'lower tangent': 310} total 82594
Exact cube face removal: five unmarked faces, maximal reuse two, periods 3..9
Exact reference-law even moments and Riccati lower barrier coefficients
Numerical SU(2) character transform, reference second moment and signed multiplier barriers
PASS 337 9
```

The submitted checker counts 8,897 slab and replica checks, 13,572 rational Bessel comparisons, 35 signed tilt checks and 64 polar and trace checks, totaling 22,568. Its four direct suppliers contribute 7,303, 34,740, 26,503 and 46,301 checks respectively. Together these give 137,415. The auxiliary thermal-tail and signed-pressure checkers add 82,594 and 337, giving 220,346 counted assertions. The separate flux verifier includes a numerical transform check and is excluded from this total. The replicas, Bessel estimates, trace limits and uniform charged bounds were checked analytically above.

## Scope

Equation (1) controls the two actions on the specified columns subject to their norm lower bound. It gives no operator-norm comparison over arbitrary states. The polar unitary stays between the two centerings. The full spatial Fock density, electric and magnetic marks, two-history determinant comparison, regular tuning and interacting trajectory remain separate problems. C14 and C18 remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
