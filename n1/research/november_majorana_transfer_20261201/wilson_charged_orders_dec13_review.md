# Independent technical review of the two current orders on physical Wilson columns

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6), the lower spectral exclusion and the separate constant-profile lower bounds, using the pinned second-current theorem (3). No blocking, major or minor error found.** The direct action receives $r>1$ and the adjoint receives $r<1$, including at zero mass.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` | `1657ca141448994c46040807f3aa255dc951718a` |
| Sole direct parent | `b71563ebc29b5bde3e07622bd13605d0b773787c` | `9c7c37caacc21f5f8b7f3c1115b464ed0911b4f7` |
| Charged orders | `fe0ef114d5359e45b9b821ceb6b90088bba2805c` | `d41eaaa8788c601036afbe1b47e0c238ebc6d0dd` |

Input main has parents `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` and `607a242bd5ef199f061b32c87722b5e0e9a057b8`. The reviewed revision descends from input main. Its sole-parent diff adds only the submitted proof and checker. All nine cited proof blobs match the parent. The listed 12 December inputs also match input main.

Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| Submission and direct inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_charged_orders_dec13.md` | `c767084bce627318464c6d635c9e4ca95cdbe3b5` | `4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521` |
| `check_wilson_charged_orders_dec13.py` | `2644c42a12fc10e1170a3cd70358315161326da7` | `3dbc4efa39b770021b13c8190e382a41d5060c262c15363a205e95348819c78a` |
| `wilson_charged_spectrum_dec13.md` | `2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9` | `c335918faa9dd1d3cf8f0628526a0755d6c50bc833e7afa362be8b299620cb6f` |
| `check_wilson_charged_spectrum_dec13.py` | `29316eadeefe94ee0bc0861090c359561abcd965` | `12a3d8cb4dd21fa515175203a498bbf88df7a13bbe5a0e1dfac1a850bad39481` |
| `wilson_common_reversal_dec13.md` | `6b396a8b9af198700e439e1a458199b41573fc2f` | `d87e33ebabafd4c28d1c53821bc3e7c874dc6afb093ce0c3b4c4965f764dfa7f` |
| `check_wilson_common_reversal_dec13.py` | `0324214670bb8d0723806c1e72398e25c729035f` | `e86678ec327a25c1ac9b0f1136c4225739ee6e19e53248771fb5d4bfcdf05e2d` |
| `wilson_charged_curvature_dec13.md` | `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8` | `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da` |
| `check_wilson_charged_curvature_dec13.py` | `504d02f7a077e3d0a8db647c8c0d2916aa5912b5` | `70edb1d4002edeaa31f4c50df74608f2d8ca9a5e9b8d6cd98013455504c8c1b8` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `../joint65_20261211/check_wilson_sheet_limit_dec12.py` | `936bf104ec3d89d374bf21edb5757d01fbf80e2f` | `130353b62d4c3bc4b9ec84df367d9ab1ff8886fff46c81bf23249b005b6e9dee` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/check_wilson_sheet_rosters_dec12.py` | `1407033673e5a7d50054a32c88b2593b7888f91d` | `71f565c3a3fd59fdb20e4df44c582ccd83871fbdd9e4c73de201fac092182edb` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` | `cbf0c38fe30cd76992379b48b78b6184f609a34e619b64411173796644d6ab72` |
| `wilson_charged_contacts_dec13.md` | `bee2ba1c24735add79de90f99d7d72edadd5c864` | `8279c289bd99c4948e83032161e702c4fead88a0ba4b5cd05e52e6d518967e92` |
| `check_wilson_charged_contacts_dec13.py` | `278b4b042fbf2f3cd05bd3ce4f9a7ad6a8828e45` | `c551b166c56ef73fb4d5a9f128c3cb432fbe3f72c3b7d8259b0e12f25b58916a` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `check_wilson_charged_tails_dec13.py` | `45553eea330af61bfcaef273601b3e4e0bbf9fe3` | `9b32826ba6eff6ad916fed8d28ea9e7d32b197da026c88c5c54a93bb1c276d57` |
| `../joint65_20261211/wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `../joint65_20261211/check_wilson_fock_limit_dec12.py` | `81168e099d94511335f444baae5c461890c4ad4d` | `4469c9d2e828b2dac928a62ccb0078473505f2f13f079fa5cd71fb4100d65622` |

I also compared the Fock, odd spectrum and mixed moment files and their checkers with the cited commits `3f24e26da76991bd1818cde603e038a43570ddd8`, `575924588ca4bdb50b07ffcb71ad9f89ebf5903d` and `3e8d2073ff18278934a85d0e9449c417afd1ec9a` respectively.

| Further inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_charged_slice_dec13.md` | `e65b5da4bf61f47c6f7d603de25c3ee90eea92cd` | `4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c` |
| `check_wilson_charged_slice_dec13.py` | `c10d6278ab5a4594cb507e10d432bba238a850b5` | `4f64df16ca2eab9ec3049fb1fc2ba9c4caf04051bca6d87fe2e54bde07784850` |
| `../joint65_20261211/wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` | `a89eacdc163e8125dc9c05ccc87998dfebe307ba19fc9e0f128609ad042c4b44` |
| `../joint65_20261211/check_wilson_odd_spectrum_dec12.py` | `1aa337e9ddd1774d2beb34c58992cbe773d230de` | `bb45393be2d80d467c497d2a7753e173705f2a4cac5fc553698e8df1d13836dc` |
| `../joint65_20261211/wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `../joint65_20261211/check_wilson_mixed_moments_dec12.py` | `76d2ccf0891f53f83f187eca2002cd4d58dbb593` | `323ecd7386c41711a20cd09627a5efc86a20cd240fa0acd65907ad84056866af` |

## 1. Incoming and outgoing energy conventions

Use the original physical Gauss space with periodic gauge and spatial spin, antiperiodic spin time, $\beta=4/g^2$, $\beta/\log N$ in a compact positive interval and $|m|\le1/2592$. The threshold is $E_*=|\log(1+m)|$. For positive eigenvalues $\lambda_i$ of the potential transfer $T'$ put $w_i=\lambda_i^N/Z_N$, the eigenvalues of $\rho'=(T')^N/Z_N$ with the signed partition $Z_N$. The intermediate state is $k$, the fixed spectator is $j$, and the output is $i$. Thus

$$
 E_{ij}=-\log(\lambda_i/\lambda_j),\qquad
 E_{ij}=E_{ik}+E_{kj},\qquad w_k/w_j=e^{-N E_{kj}} .
$$

The incoming band concerns $E_{kj}$ after any adjoint. For the initial sheet $S$, including its actual $N^{-3/2}/g$ and full clover, put $\alpha=v/(2N)$ on $\delta N\le v\le(1/2-\delta)N$. Before any bounded shift the direct and adjoint entries are

$$
 \begin{aligned}
 w_k^\alpha S_{kj}w_j^{1/2-\alpha}
   &=\sqrt{w_j}\,e^{-\alpha N E_{kj}} S_{kj},\\
 w_k^{1/2-\alpha}(S^\dagger)_{kj} w_j^\alpha
   &=\sqrt{w_j}\,e^{-(1/2-\alpha)N E_{kj}}(S^\dagger)_{kj}.
 \end{aligned}
$$

Their centers $c$ are respectively $E_*,-E_*$. Exchanging the indices of a two-weight band reverses its signed energy. On either orientation $\sqrt{w_k+w_j}=\sqrt{w_j}\sqrt{1+e^{-NE_{kj}}}$. A shift by bounded $d$ multiplies the entry by $e^{-dE_{kj}}$.

For the additional row $R(f)$ of squared profile norm at most one, charged spectrum (2) sums the intermediate amplitudes before squaring. Its two variables satisfy

$$
 \begin{aligned}
 R\Psi&:\qquad r=e^{E_{ij}-c}=e^{-c}\lambda_j/\lambda_i,\\
 R^\dagger\Psi&:\qquad r=e^{-(E_{ij}-c)}=e^c\lambda_i/\lambda_j .
 \end{aligned}
$$

These agree with the two bounded multipliers in charged spectrum (5)–(6) after taking $t=r/(1+r)$. At $n=0$ I use that theorem's combined weak convergence on $[0,1]$. Its compact-energy column hypothesis allows the narrower intervals used here, since $\log\|\Psi\|_2^2=o(N)$ implies the required exponential lower bound.

## 2. The reversed Schatten placements

Let $A$ be $R$ or $R^\dagger$. In this section $S$ denotes the initial row in the chosen orientation. With $b=2/N$, $a_0=1/4-b$, both powers are at least $2/N$ for $N\ge36$, and $a_0+b=1/4$. Sheet rosters (6) applies to the two different marks, with opposite placements,

$$
 \|(\rho')^{a_0}A(\rho')^b\|_4\le C,\qquad
 \|(\rho')^b S(\rho')^{a_0}\|_4\le C.
$$

Adjunction interchanges the two powers and preserves the Schatten norm. Write the retained column as $X_{kj}=\sqrt{w_j}F(E_{kj})S_{kj}$ with the interval indicator and shift included in $F$. Multiplying the entries of the second matrix by $e^{4E_{kj}}F(E_{kj})$ gives

$$
 \begin{aligned}
 Y_{kj}
 &=w_k^b w_j^{a_0}(w_j/w_k)^{2b} F(E_{kj})S_{kj}\\
 &=w_k^{-b}w_j^{a_0+2b}F(E_{kj})S_{kj}
  =w_k^{-b}X_{kj}w_j^{-a_0},\\
 ((\rho')^{a_0}A(\rho')^bY)_{ij}
 &=(w_i/w_j)^{a_0}\sum_{k\ \mathrm{intermediate\ states}} A_{ik}X_{kj}
 =e^{-a_0 N E_{ij}}(AX)_{ij}.
 \end{aligned}
$$

Here $2bN=4$ and $a_0+2b=1/2-a_0$. The inverse powers are an entrywise identity. At fixed outer indices the row of $A$ is square summable by smoothness of the transfer eigenvectors and the action of $A^\dagger$ on them. The column of $X$ is square summable as well. This justifies the contraction by Cauchy, including coherent interference.

On the retained compact band each unshifted scalar is positive monotone. Multiplication by $e^{(4-d)E}$ costs bounded supremum and variation. Including endpoint jumps gives total variation at most $C\sup |F|$, since $e^{-dE}$ stays uniformly positive there. A half-line mask in $E_{kj}$ has nested supports. For ordered supports in a finite compression, if $D$ is the masked input $V$, then the upper triangles of $D^\dagger D,D^\dagger V$ agree. Thus

$$
 \|D\|_4^4\le 2\|D^\dagger V\|_2^2
 \le 2\|D\|_4^2\|V\|_4^2.
$$

The mask contracts the Hilbert–Schmidt norm. Interpolation gives a uniform bound for Schatten exponents between two and four. Successive jumps and finite-compression convergence as in charged curvature §2 give $\|Y\|_4\le C\sup|F|$, including arbitrarily narrow intervals and degeneracy. Hölder then gives exactly (5),

$$
 \left(\sum_{i,j\ \mathrm{states}}e^{-2a_0NE_{ij}}
                 |(AX)_{ij}|^2\right)^{1/2}\le C\sup|F|.
$$

## 3. Rates and parity

For both physical arcs the squared norm at the unshifted integer clock is the full threshold form. Current threshold (3) and §4 imply $\log\|\Psi\|_2=-\alpha NE_*+o(N)$ with the same rate on the adjoint. The real clock and bounded shifts cost only a bounded factor by exponential concentration as in charged tails §2. On $|E-c|\le h$ with $h\to0$, the shift contributes $O(1)$ to the logarithm. Consequently

$$
 \begin{array}{c|c|c}
 \mathrm{column}&\log\sup |F|\ \mathrm{upper\ bound}
        &\log(\sup|F|/\|\Psi\|_2)\ \mathrm{upper\ bound}\\ \hline
 c= E_*\ \mathrm{arc}&-\alpha NE_*+o(N)&o(N)\\
 c=-E_*\ \mathrm{arc}&(1/2-\alpha)NE_*+o(N)&NE_*/2+o(N)\\
 c=\pm E_*\ \mathrm{interval}&N\max(-c,0)/2+o(N)&N(E_*-c)/4+o(N).
 \end{array}
$$

The interval row uses the total denominator of a fixed direct sum. The cost of finitely many summands is constant. For the common reversal (5) witness, the summed weak diagonal has lower bound $c' h^4 e^{-(N/3)(l+4h/5)}$ with $h,l\to0$ and $h^{-1}\le N$. Its log divided by $N$ has lower limit at least zero. The uniform upper bound follows from the full two-weight mass by odd spectrum (6) or sheet limit (4). This establishes the two-sided $o(N)$ condition on the log even if one spin summand vanishes.

For $X=\Psi=P(\rho')^{1/2}$ with parity projection $P$ and $p=\operatorname{Tr}P\rho'$ one has $c=0$. Since $P$ commutes with the transfer,

$$
 Y=P(\rho')^{1/2-a_0-b}=P(\rho')^{1/4},\qquad
 \frac{\|Y\|_4}{\|\Psi\|_2}=\frac{p^{1/4}}{p^{1/2}}=p^{-1/4}.
$$

The odd probability obeys $\log p=-NE_*+o(N)$ by current threshold (1). For the even probability, the positive magnetic mass from threshold (6) in $0<-\log r<E_*+\epsilon'$ and one even end per transition give

$$
 c_{\epsilon'}\le 2C\beta(1+e^{N(E_*+\epsilon')})p,\qquad
 \liminf_{N\to\infty}\left(\frac{\log p}{N}+E_*\right)\ge-\epsilon'.
$$

The first inequality uses the magnetic squared operator bound $C\beta$ from charged curvature §4. Taking $\epsilon'\downarrow0$ suffices. Thus both parity choices also cost at most $NE_*/4+o(N)$ in the log ratio.

For $E_{ij}<c-E_*-\epsilon$ the common relative norm exponent is bounded by

$$
 \begin{aligned}
 a_0N(c-E_*-\epsilon)+\tfrac N4(E_*-c)+o(N)
 &=-\tfrac{N\epsilon}4+2(E_*+\epsilon-c)+o(N).
 \end{aligned}
$$

This proves exponential suppression for the retained $AX$ in units of $\|\Psi\|_2$.

## 4. Removing the arc mask after the current

At each fixed distance from its center the incoming arc has vanishing relative squared tail by current threshold §4. A diagonal choice of widths $h\to0$ therefore gives the retained $X$ with $\|X-\Psi\|_2=o(\|\Psi\|_2)$. This estimate alone controls the input. The following additional step controls the unbounded row.

Choose the fixed inverse power $0<a<\delta/4$ with $a\le1/8$. For each further bounded shift the two exponents of the direct arc after left subtraction of $a$ are $\alpha-a+O(1/N)$ and $1/2-\alpha+O(1/N)$. For the adjoint they are $1/2-\alpha-a+O(1/N)$ and $\alpha+O(1/N)$. The shifts sum to zero. Both exponents exceed $2/N$ eventually and their sum is $1/2-a$. The mask commutes with these entrywise powers. Sheet rosters (6) followed by the band mask in §2 above therefore gives

$$
 \|(\rho')^{-a}X\|_{1/(1/2-a)}\le C .
$$

The same bound holds after any of the bounded shifts. All shifted norms are comparable by compact band support and $\|X\|_2\ge e^{-CN}$ for large $N$. At $\theta=1/(2Na)$ the interpolation of charged tails §2 gives

$$
 \|(\rho')^{-1/(2N)}X\|_{2N/(N-1)}
 \le \|X\|_2^{1-\theta} C^\theta\le C'\|X\|_2 .
$$

The indicator is constant on transfer eigenvalue pairs, so simultaneous translation and Gauss invariance persist. The shifted bounds supply the spin and face tails and smooth spectator domains used in charged slice §2. The product estimate and disjoint odd cancellation of charged contacts §2 apply anew to $X$. Thus with $D=X-\Psi$,

$$
 \begin{aligned}
 \|AD\|_2^2+\|A^\dagger D\|_2^2
 &=\langle D,\{A,A^\dagger\}D\rangle_2\\
 &\le\|D\|_2\big(\|\{A,A^\dagger\}X\|_2+
                       \|\{A,A^\dagger\}\Psi\|_2\big)\\
 &\le C\|D\|_2(\|X\|_2+\|\Psi\|_2)=o(\|\Psi\|_2^2).
 \end{aligned}
$$

The output spectral restriction is contractive in the Hilbert–Schmidt norm. This proves (2) for the full arcs with a vanishing relative error. An exponential rate after mask removal is unnecessary.

## 5. Support, the zero block and the two orders

In Fock limit (4) put $D=1+m$, $w_i'=1-\cos l_i$, $w=\sum_{i\ \mathrm{spatial\ axes}} w_i'$ and $H=D+w$ at fermion momentum $l$. As $2\cosh E_*=D+D^{-1}$,

$$
 \begin{aligned}
 2H(\cosh E_m(l)-\cosh E_*)
 &=H^2+1+\sum_{i\ \mathrm{spatial\ axes}}(2w_i'-(w_i')^2)-H(D+D^{-1})\\
 &=(2+D-D^{-1})w+2\sum_{i<j\ \mathrm{spatial\ pairs}} w_i'w_j'\ge0 .
 \end{aligned}
$$

The coefficient is positive throughout the mass cap. Thus $E_m(l)\ge E_*$. In sheet limit (3) the two absolute log energies are $\omega(k)+E_m(\pm p-k)$ at external momentum $p$ and scalar momentum $k$. Since $\omega(k)\ge c_1|k|$, the region $|\log r|\le E_*+u$ lies in $|k|\le u/c_1$. Both squared vacuum rows are bounded by $C|k|$. The weights $|\widehat f(p)|^2$ sum to at most one. With the free measure $\nu_f$,

$$
 \nu_f(|\log r|\le E_*+u)
 \le C\int_0^{u/c_1} s^3\,ds
 =\frac{C}{4c_1^4}u^4,\qquad 0<u\le1 .
$$

This is uniform in the external momentum and at $m=0$. The possible free zero mode has vanishing grid fraction. The bounded conjugation rows give a bounded integrand even at vanishing fermion energy. The small-ball estimate avoids a gap assumption at that point.

Take a subsequence on which $E_*\to e$ and the positive direct, adjoint and free laws converge weakly in $t=r/(1+r)$. The total converges to the free limit by charged spectrum (3). The free energies are uniformly bounded, excluding endpoint mass at $t=0,1$. For fixed $u>0$ small the open interval $|\log r|<e+u/2$ is eventually contained in $|\log r|\le E_*+u$. The open-set weak limit bound and then $u\downarrow0$ give zero mass to $|\log r|\le e$, including $e=0$. Positivity transfers this exclusion to both limiting summands.

Equation (2) excludes $\log r<-e$ for the direct limit and $\log r>e$ for the adjoint limit. Hence the direct part equals the free limit on $\log r>e$ and vanishes elsewhere. The adjoint part equals the free limit on $\log r<-e$ and vanishes elsewhere. The restrictions at $r=1$ are continuity sets of the limit, proving (1) by subsequences. In both actions this implies vanishing relative squared mass on $E_{ij}<c+E_*-\epsilon$ for each fixed $\epsilon>0$. Specifically the lower edges from this exclusion are $2E_*$ on the direct incoming arc, $0$ on its adjoint, and $E_*$ for parity.

The test $a=1$ reads the masses separately. In sheet limit (3), $r>1$ uses the vacuum row of $R^\dagger$ and $r<1$ that of $R$. The current threshold §2 nonvanishing calculation for a unit list of the eight constant-profile outputs holds in both orientations, since adjunction acts antiunitarily on that list. Each limiting mass therefore has a uniform positive lower bound for this choice. The statement does not require a nonzero mass for every spatial profile, nor does weak convergence assert weight arbitrarily close to the edge for every profile.

## 6. Replay

From the repository root, with Git blob streams and isolated Python, I obtained the following changed paths and final checker lines.

```sh
rev=fe0ef114d5359e45b9b821ceb6b90088bba2805c
base=0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = b71563ebc29b5bde3e07622bd13605d0b773787c
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{charged_orders,charged_spectrum,common_reversal,charged_curvature}_dec13.py "$joint"/check_wilson_sheet_{limit,rosters}_dec12.py "$sub/check_wilson_current_threshold_dec12.py" "$sub"/check_wilson_charged_{contacts,tails}_dec13.py "$joint/check_wilson_fock_limit_dec12.py" "$sub/check_wilson_charged_slice_dec13.py" "$joint"/check_wilson_{odd_spectrum,mixed_moments}_dec12.py; do
 git show "$rev:$f" | python3 -I -B - | tail -1
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_charged_orders_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_charged_orders_dec13.md
Wilson charged orders: 19614 exact checks
Wilson charged spectrum: 7341 exact checks
Wilson common diagonal and mixed reversal: 29462 exact checks
Wilson charged curvature: 7303 exact checks
Total 2665
Total 34740
Total 6551
Wilson charged contacts: 7790 exact checks
Wilson charged local tails: 6151 exact checks
Total 7062
Wilson charged slice: 746 exact checks
Total 7938
Exact finite checks passed: 822
```

The candidate records 17,005 power, parity and exponential checks, 753 dispersion checks and 1,856 branch checks, totaling 19,614. The submission and nine direct inputs total 128,679. All thirteen repository scripts total 138,185.

I also tested the two distinct initial exponents, both two-weight orientations, bounded shifts, dense complex intermediate contraction, the adjoint, the difference identity and parity projections with SymPy 1.14.0. The code uses $T$ for a diagonal test transfer. Common powers of $Z_N$ cancel from the homogeneous identities and are factored out. The test clock is $v=12$.

```sh
python3 -I -B - <<'PY'
import sympy as s
from itertools import product
I=s.I
T=s.diag(1,2,3)
R=s.Matrix([[1,I,1-I],[2-I,3,0],[I,1+I,2]])
S=s.Matrix([[2,1-I,3*I],[3+I,0,1],[-1,2*I,1+I]])
def reduce(M):return M.applyfunc(s.expand)
def norm2(M):return s.expand(s.trace(M.H*M))
count=0
for N in (36,52):
    a,b=N//4-2,2
    for A,mode,d in product((R,R.H),range(4),(-1,0,1)):
        P=S if mode in (0,2) else S.H
        def entry(k,j):
            q=T[k,k]/T[j,j]
            if mode==0:return q**(6+d)
            if mode==1:return q**(N//2-6+d)
            return q**d*s.sqrt(1+q**N)
        F=s.Matrix(3,3,entry)
        X0=P.multiply_elementwise(F)*T**(N//2)
        mask=s.Matrix(3,3,lambda k,j:1 if (k<=j if mode%2==0 else k>=j) else 0)
        X=mask.multiply_elementwise(X0)
        Y=(T**b*P*T**a).multiply_elementwise(T**(-4)*F*T**4)
        Y=mask.multiply_elementwise(Y)
        assert reduce(Y-T**(-b)*X*T**(-a))==s.zeros(3)
        assert reduce(T**a*A*T**b*Y-T**a*(A*X)*T**(-a))==s.zeros(3)
        D=X-X0
        C=(A.H*A+A*A.H)*D
        assert norm2(A*D)+norm2(A.H*D)==s.expand(s.trace(D.H*C))
        count+=3
    for P in (s.diag(0,1,0),s.diag(1,0,1)):
        assert T**(-b)*P*T**(N//2)*T**(-a)==P*T**(N//4)
        assert s.trace((P*T**(N//4))**4)==norm2(P*T**(N//2))
        count+=2
print(count,"extra checks passed")
PY
```

```text
152 extra checks passed
```

These 152 additional checks bring the counted total to 138,337. The finite examples check algebra. The limiting argument uses the pinned combined spectral law and the cited analytic estimates.

## Scope

The two-weight assumption concerns a common shrinking band around $c=\pm E_*$ after orientation and a total log squared norm $o(N)$. The combined theorem permits more general initial bands than this separation result. Errors in squared mass use each incoming column's own squared norm. The calculation supplies no ratio between distinct incoming signals or sign for the original mixed Ward numerator.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
