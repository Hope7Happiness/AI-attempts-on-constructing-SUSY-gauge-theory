# Technical review of the two Wilson sign tests on shrinking intervals

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. [Proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7672261956) and [correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7672275792) by Li Botao and ChatGPT GPT-6.2. Strengthened proof and repository checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the corrected proposal and (1)–(6) as necessary implications at the prescribed lower endpoint. No blocking, major or minor error found.** The strictly negative contribution from an entire segment of upper cuts proves the stronger threshold even at equality of the weighted comparison.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `9f54d94d48165dce1e401854e8ceed08beee650b` | `60c30c7f0dddc789e87081ede3ea2ce5d945e952` |
| Input main and sole parent | `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` | `1657ca141448994c46040807f3aa255dc951718a` |
| [Reviewed proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/95ecf16ec187cb6a3f2cc6c10295759bad30ff33) | `95ecf16ec187cb6a3f2cc6c10295759bad30ff33` | `781722f57f422f7272d192cabeb26058682f9dda` |

The proposal and correction text copies have SHA-256 `e7f9a6c79325cb2a67d2da94513b7cf9639518e837c291aac450b7ae6aace194` and `bff09ed48942903b5d47b48c5d6fd35aef7fc8f0e1d8116051a20b27ac1c9cfc` respectively. The diff adds only the proof and checker. All four cited suppliers, their checkers and the signed comparison used by endpoint reversal are unchanged across these three trees.

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_common_reversal_dec13.md` | `6b396a8b9af198700e439e1a458199b41573fc2f` |
| `check_wilson_common_reversal_dec13.py` | `0324214670bb8d0723806c1e72398e25c729035f` |
| `wilson_endpoint_reversal_dec13.md` | `a863c2667f8f8a18aac9e63a5c8532ca2d284e87` |
| `check_wilson_endpoint_reversal_dec13.py` | `065c2da5d03c8cbc31cd990fb647c2cb8ca78f55` |
| `wilson_ward_secants_dec13.md` | `4d4076ae3516b42ea1f5d877a5e11deb2d3a573e` |
| `check_wilson_ward_secants_dec13.py` | `a135b9c4789cde4801d05ac8fe65d5874218fa31` |
| `wilson_polarized_energy_order_dec13.md` | `eaca3e91bcdb394c9e9b0bf098184c691442c1f7` |
| `check_wilson_polarized_energy_order_dec13.py` | `bd63cd816521efbb63c3be195fd305b930344824` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |

## Physical products and strictness in (1)–(2)

Use side $N\ge36$, $3\mid N$, $t=N/3$, $\beta=4/g^2=4\log N$, mass $m=-1/2592$ and $a=-\log(1+m)>0$. Keep periodic gauge links, periodic spatial and antiperiodic temporal spin, the full signed law and both independent integrations. The spatial sink sum and point probe give the two profiles $N^{-3/2}/g$ by translation. Retain all clover leaves, colors and both spin positions in each output half $\gamma_0=s$.

In current threshold (2), (8) the probe adjoint $-C\gamma_0$ cancels the fermion interchange sign and exchanges the direct halves for each plane type. The adjoint diagonal pair $(\lambda_s,\eta_s)$ is electric then magnetic for $+$, magnetic then electric for $-$. Write $\nu_s$ for the real off-diagonal measure. On each Borel set $I$, positivity of the two-weight Gram matrix and summation over partitions give

$$
 |\nu_s(I)|^2\le\lambda_s(I)\eta_s(I),\qquad
 2\,d|\nu_s|\le d\lambda_s+d\eta_s .
$$

For signed energy $E$, the negative centered unit difference acts by

$$
 f_t(E)=\frac{e^{-tE}}{1+e^{-NE}},\qquad
 -\partial_0^c f_t(E)=\frac{f_{t-1}(E)-f_{t+1}(E)}2
 =\sinh E\, f_t(E)=w(E).
$$

Write $A(\nu)=\int_{\mathbb R}w\,d\nu$ and $(L_s,S_s,J_s)=(A(\lambda_s),A(\eta_s),A(\nu_s))$. The full positive form $F_s$ integrates $f_t$ against $\lambda_s+2\nu_s+\eta_s$. Its negative difference $R_s$ and the full–electric negative differences $W_s$ obey Ward secants (2) and polarized energy order (7),

$$
 R_s=L_s+2J_s+S_s,\qquad
 W_+=L_++J_+,\qquad W_-=S_-+J_-.
$$

The weight $w$ changes sign. For the eight-output matrix $M(t)$ the current threshold (3)–(4) with time fraction $1/8$ gives, uniformly over unit lists $z$,

$$
 \frac{z^*(-\partial_0^c M(t))z}{z^*M(t)z}\longrightarrow\sinh a>0 .
$$

The real two-row restriction in either spin position is therefore positive definite eventually. Summation preserves strictness, giving $L_s,S_s>0$, $J_s^2<L_sS_s$. Positive weighted averaging on the full rows gives $d_s=R_s/F_s\to\sinh a$. For the original readouts $c_i,\tau_i$, thermal partition $Z_N$, numerator $P$ and determinant $\widehat\delta$, direct expansion gives

$$
 \begin{aligned}
 (c_1,c_2)/g^2&=(F_+-F_-,F_++F_-),\\
 (\tau_1,\tau_2)/g^2&=(-W_+-W_-,-W_++W_-),\\
 P/Z_N^2&=(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2
       =2g^4(R_+W_--R_-W_+),\\
 \widehat\delta/Z_N^2&=c_1\tau_2-c_2\tau_1
       =2g^4(F_+W_-+F_-W_+).
 \end{aligned}
$$

Thus for $p_s=W_s/R_s$, $\rho_s=\sqrt{S_s/L_s}$ and $q_s=J_s/\sqrt{L_sS_s}\in(-1,1)$,

$$
 \begin{aligned}
 p_+&=\frac{1+q_+\rho_+}{1+2q_+\rho_++\rho_+^2},&
 p_-&=\frac{\rho_-^2+q_-\rho_-}{1+2q_-\rho_-+\rho_-^2},\\
 \frac{P}{2Z_N^2g^4 R_+R_-}&=p_--p_+,&
 \frac{\widehat\delta}{2Z_N^2g^4 F_+F_-}&=d_+p_++d_-p_- .
 \end{aligned}
$$

## Sharp threshold and the proposed fixed bound

The derivatives in $q_s$ have respective numerators $\rho_+(\rho_+^2-1)$ and $\rho_-(1-\rho_-^2)$ over squared denominators. The two sides of $d_+(1-r)=d_-r(1+r)$ cross once on $(0,1)$, with $r\to\sqrt2-1$. For $\max_s\rho_s\le r$, strict Gram positivity gives

$$
 p_+>\frac1{1+r},\qquad
 -\frac r{1-r}<p_-<\frac r{1+r},\qquad
 d_+p_++d_-p_->\frac{d_+}{1+r}-\frac{d_-r}{1-r}=0 .
$$

For equal ratios $\rho_+=\rho_->r$ below one, the determinant expression tends to $d_+/(1+\rho_+)-d_-\rho_-/(1-\rho_-)<0$ as $q_+\uparrow1$, $q_-\downarrow-1$. This establishes sharpness within the real Gram constraints at fixed slopes. It asserts no physical realizability of these extreme data.

Eventually $d_+/d_->99/100$. Since $99\cdot59-41\cdot141=60$ and $6\cdot41^2>100^2$, one has $r>41/100>1/\sqrt6$. Under $S_s\le L_s/6$ for both halves,

$$
 \frac{-P}{2Z_N^2g^4R_+R_-}>\frac{59}{141},\qquad
 \frac{\widehat\delta}{2Z_N^2g^4F_+F_-}
   >d_-\left(\frac{99}{141}-\frac{41}{59}\right)
   =\frac{60d_-}{8319}.
$$

Either failure therefore requires some $S_s>r^2L_s>L_s/6$. Also $2p_+-1=(L_+-S_+)/R_+$ and $2p_--1=(S_--L_-)/R_-$. Hence $P\ge0$ requires some $S_s\ge L_s$, including the equality case.

## Interval estimates in (3)

Let $\epsilon$ be the maximal cumulative discrepancy of the four diagonals from their continuous momentum references, superscript $\mathrm f$. Signed comparison (5) gives $\epsilon\to0$ by the atomless limit and summation over two output positions. For $T=\lfloor N/2\rfloor$, the supremum over unit lists in current threshold (3) yields $T^{-1}\log\|M(T)\|\to-a$. The widths of endpoint reversal (1) therefore satisfy

$$
 \begin{aligned}
 h&=\max\left\{(256\pi^2\epsilon/3)^{1/4},(1+\log N)^2/N\right\}\longrightarrow0,\\
 l&=12\left(h+\max\{0,a+T^{-1}\log\|M(T)\|\}\right)\longrightarrow0,\\
 \frac{th}{\log N}&\ge\frac{(1+\log N)^2}{3\log N}\longrightarrow\infty,\qquad
 h^{-1}\le N,\qquad 2\epsilon\le c_0h^4/32,\qquad c_0=\frac3{4\pi^2}.
 \end{aligned}
$$

At momentum radius $v$ the positive energy is $a+v+O(v^2)$, with no positive reference spectrum below $a$. The direct Gram table of signed comparison, after adjoint exchange and the three colors, gives the densities of endpoint reversal (3). With radial measure $v^2dv/(2\pi^2)$ and upper radius $u+O(u^2)$ uniformly in direction,

$$
 \begin{aligned}
 \lambda_s^{\mathrm f}([0,a+u])
 &=\int_0^u\frac{6v}{1+m}\frac{v^2\,dv}{2\pi^2}+O(u^5)
   =\frac{c_0}{1+m}u^4+O(u^5),\\
 \eta_s^{\mathrm f}([0,a+u])
 &=\int_0^u\frac{3v^3}{2(1+m)\sinh^2 a}\frac{v^2\,dv}{2\pi^2}+O(u^7)
   =\frac{u^6}{8\pi^2(1+m)\sinh^2a}+O(u^7).
 \end{aligned}
$$

Set $J=[a-l,a+2h]$ and $I_z=[a-l,z]$ for $z\in J$. A closed interval costs at most $2\epsilon$ by taking the left limit at its lower end. Each strong remainder at $u=h,4h/5$ and the entire weak reference mass at $u=2h$ is at most $c_0h^4/1024$ in magnitude eventually. Thus

$$
 \begin{aligned}
 \frac{\lambda_s(I_{a+h})}{c_0h^4}&\ge 1-\frac{33}{1024}>\frac{61}{64},&
 \frac{\eta_s(J)}{c_0h^4}&\le\frac{33}{1024}<\frac3{64},\\
 \frac{\lambda_s(I_{a+4h/5})}{c_0h^4}
 &\ge(4/5)^4-\frac{33}{1024}>\frac{386}{1024},&
 \frac{\eta_s(I_z)}{\lambda_s(I_z)}&\le\frac{33}{386}<\frac9{100}
 \quad(z\ge a+4h/5).
 \end{aligned}
$$

## Full tails and earlier cuts in (4)–(5)

For each diagonal $\nu$, $\int f_T\,d\nu\le2\|M(T)\|$. On $E<0$, $(1+|\sinh E|)f_t/f_T\le2e^{(T-t-1)E}\le2$. On $0\le E<a-l$ the ratio with the same prefactor is at most $Ce^{(T-t)(a-l)}$. With fixed positive constants $c,C$ independent of $N$, this gives

$$
 \begin{aligned}
 \int_{E<a-l}(f_t+|w|)\,d\nu
 &\le C e^{(T-t)(a-l)}\|M(T)\|\\
 &\le C e^{-ta-(T-t-T/12)l-Th}
 \le C e^{-ta-4th}.
 \end{aligned}
$$

Indeed $T-t\ge t/3$, $T\le3t/2$, $l\ge12h$ imply $(T-t-T/12)l+Th\ge12(T-t)h$. Above $a+2h$, bounded total mass and $f_t+|w|\le2e^{-(t-1)E}$ give $Ce^{-t(a+2h)}$. By (1), every uniformly bounded real linear combination $\sigma$ of the six measures satisfies

$$
 \frac{\int_{\mathbb R\setminus J}|w|\,d|\sigma|}
 {h^4e^{-t(a+4h/5)}}
 \le C N^4(e^{-16th/5}+e^{-6th/5})\longrightarrow0 .
$$

On $J$, $a-l\ge a/2$ eventually, so $ce^{-tE}\le w(E)\le Ce^{-tE}$ and $(\log w)'=\coth E-t+N/(1+e^{NE})<0$. Fubini for the finite signed measure gives

$$
 \int_J w\,d\sigma=w(a+2h)\sigma(J)
    +\int_{a-l}^{a+2h}[-w'(z)]\sigma(I_z)\,dz .
$$

If $\sigma(I_z)\le-ch^4$ for $a+4h/5\le z\le a+2h$, the boundary term and the integral over those cuts sum to at most $-ch^4w(a+4h/5)$. For $A(\sigma)\ge0$ the preceding tail bound then yields

$$
 w(a-l)\max\left\{0,\sup_{a-l\le z<a+4h/5}\sigma(I_z)\right\}
 \ge\frac c2 h^4w(a+4h/5).
$$

Taking half the resulting positive lower bound for the supremum gives $\sigma(I_z)\ge c'h^4e^{-t(l+4h/5)}$ at a strictly earlier cut for fixed $c'>0$. This includes an atom at either endpoint and requires no attainment of the supremum. The logarithm of the bound divided by $N$ tends to zero since $|\log h|\le\log N$ eventually.

For either failure use $\sigma=\eta_s-r^2\lambda_s$ with $S_s>r^2L_s$. For $P\ge0$ use $\sigma=\eta_s-\lambda_s$ with $S_s\ge L_s$. In both cases the upper segment has a fixed negative margin of at least $(1/6-9/100)(386/1024)c_0h^4$. This proves (5), including unit coefficient when $P\ge0$. The submitted $1/8$ coefficient and exponent $-t(l+h)$ follow by positivity and $4h/5<h$.

The original proof also works directly. Write $A_J$ for the restricted integral. Then $A_J(\lambda_s)\ge ch^4e^{-t(a+h)}$ and both discarded diagonal tails are $o(A_J(\lambda_s))$. Thus

$$
 A_J(\eta_s)-\tfrac18 A_J(\lambda_s)
 \ge\left(\tfrac16-\tfrac18-o(1)\right)A_J(\lambda_s)
 \ge\tfrac1{48} A_J(\lambda_s).
$$

For $z\ge a+h$ the original ratio bound $3/61<1/16$ excludes any positive excess at coefficient $1/8$. For the numerator alone, the correction's fixed fraction in $(1/16,1)$ suffices by the same argument. For an arbitrarily small positive fraction that ratio estimate alone may require enlarging the discrepancy coefficient in $h$. Equation (5) first locates the excess at coefficient one, so every smaller positive fraction follows at that very cut with the original widths.

## Mixed test in (6)

If both signs fail, $p_+\le p_-$ and $d_+p_++d_-p_-\le0$ imply $p_+\le0$. Then $1+q_+\rho_+\le0$ gives $\rho_+>1$. If only the determinant sign fails, $p_-<p_+$ forces $p_-<0$, whence $J_-<-S_-$ and $S_-^2<J_-^2<L_-S_-$.

Suppose $\widehat\delta\le0$ and $\rho_+<1$. Then $p_+>1/(1+\rho_+)$ and $p_-<-K$ for $K=d_+/[d_-(1+\rho_+)]\in[49/100,2]$ eventually. Consequently

$$
 \begin{aligned}
 \sigma&=-K\lambda_--(1+K)\eta_--(1+2K)\nu_-,\\
 A(\sigma)&=-KR_--W_->0 .
 \end{aligned}
$$

On the upper segment $x=\sqrt{\eta_-(I_z)/\lambda_-(I_z)}\le3/10$. Then

$$
 \frac{\sigma(I_z)}{\lambda_-(I_z)}
 \le-K-(1+K)x^2+(1+2K)x
 =-(1-x)[K-(1+K)x]
 \le-\frac7{10}\frac{43}{1000}.
$$

By (4) there is an earlier cut with strictly positive excess. Either zero diagonal there would force zero cross mass by (1), contradicting positivity of the excess. The same factorization now gives $K/(1+K)<x<1$ at that cut and

$$
 -\frac{\nu_-(I_z)}{\sqrt{\lambda_-(I_z)\eta_-(I_z)}}
 >\frac{K/x+(1+K)x}{1+2K}
 \ge\frac{2\sqrt{K(1+K)}}{1+2K}
 =\sqrt{1-(1+2K)^{-2}} .
$$

Since $K\ge d_+/(2d_-)\to1/2$, the correlation on these cuts has lower limit at least $\sqrt3/2$ after negation. If $\rho_+\ge1$, (4) instead applies to $\eta_+-\lambda_+$. The three masses in (6) share a cut. The different tests need not pick identical cuts.

## Exact replay

I ran the five pinned blobs from the repository root.

```sh
rev=95ecf16ec187cb6a3f2cc6c10295759bad30ff33
base=0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727
sub=n1/research/november_majorana_transfer_20261201
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = "$base"
git diff --check "$base" "$rev"
git diff --name-status "$base" "$rev"
for f in "$sub"/check_wilson_{common_reversal_dec13,endpoint_reversal_dec13,ward_secants_dec13,polarized_energy_order_dec13,current_threshold_dec12}.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_common_reversal_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_common_reversal_dec13.md
Wilson common diagonal and mixed reversal: 29462 exact checks
Wilson endpoint reversal: 28169 exact assertions
Wilson Ward secants: 19172 exact assertions
Wilson polarized energy order: 25250 exact assertions
{'adjoint map': 1, 'real map': 1, 'charge': 1, 'real action': 4, 'adjoint planes': 6, 'electric row': 1, 'magnetic row': 1, 'two directions': 2, 'pole product': 1, 'massless endpoint': 1, 'pole': 49, 'annihilation': 49, 'coherent': 49, 'independent': 49, 'full probe': 300, 'spin projection': 300, 'signed products': 600, 'mixing': 600, 'thermal weights': 540, 'odd bound': 216, 'tilt': 1080, 'central difference': 2700}
Total 6551
```

All five passed, totaling 108,604 finite checks. Counting calls in the reviewed script gives 6 constant checks, 13,141 slope and Gram checks, 2,536 mixed polynomial checks and 13,779 weighted atom checks, totaling 29,462. The [authors' joint diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7672267075) is separate and excluded from these counts.

## Scope

This review uses the pinned physical threshold and spectral convergence results. The rational fixtures do not establish these analytic inputs. The result concerns sufficiently large required cutoffs at $m=-1/2592$, $t=N/3$. Physical exclusion of the diagonal or mixed reversals, unconditional strict signs, the finite prefix, regular admissible mass tuning and a compatible interacting trajectory remain open. C14 and C18 remain open at this interface.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
