# Analytic review of the thermal overlap sign and variance estimate

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted (2) for each sign under the cited many-line estimates.** The variance matrix stays inside the largest eigenvalue. The transfer to the physical law uses an integrated bound on the conditional coefficients.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8df77dd2545b8dd2a37a0cc63685adc439a09f75) | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/abc3f865e557edf18fdae66bb28c53ba5fc408dc) | `abc3f865e557edf18fdae66bb28c53ba5fc408dc` | `b55a4375fe12f356ee3ee1b1c999cf7dca437089` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_sign_variance_dec13.md` | `e6f834fd697e2ae401ebe5343cc22cca387a9234` |
| `check_overlap_sign_variance_dec13.py` | `07a67e2107b304942d1216ba26a15b01cbaacbb9` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` |

## Operator and probabilities

I checked [`Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and `gw`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. The flat spin seam leaves the face bound unchanged. The adjoint audit converts the fundamental cap $1/120$ to $1/60$, giving $H^2\ge(1-30/60)1$. Hence $\mathrm{polarity}(H)$ is a Hermitian involution. Keep

$$
 D=\tfrac12(1+\mathrm{chir}\,\mathrm{polarity}(H)),\qquad
 D_m=D+m(1-D)
$$

on all $12V$ coordinates, with positive Berezin exponent, original collar, periodic gauge and spatial spin, antiperiodic temporal spin. Here $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ stays in the prescribed compact positive interval, $s=\beta^{-221/220}$ and $\eta=\beta s$.

Use many-line (1) at $0\le m\le1$, coefficient (7) for the normalized homogeneous coefficient of order $2j$ with $0\le j\le j_{\rm f}(1/2)$, or the fixed-origin massless terminal top at width $b=N/32$. For the last, terminal transport §3 gives $\int T_b\,d\mu_\beta\ge3^{-12\cdot32^4/2} Z_0$. The resulting fixed factor $3^{12\cdot32^4/2}$ is absorbed in $e^{CVs}$ for large $N$. No translation invariance enters.

## Conditional coefficients and event transfer

For each of $M$ words require $L\ge C\beta$ distinct selected positive links used once in order. All selected links are distinct, no two share a plaquette and all other factors use only the common exterior $\mathcal F$. For a nonempty subset $S$, move the selected links of omitted words to the untested set. The product of the real unit-bounded $G_j$ over $S$, times any bounded exterior sign, is separately Haar centered in each tested word.

The auxiliary signs are independent given all links. Mixing at fixed $\mathcal F$ gives the fair-sign density $w$ in §2 of the note. It is nonnegative with fair mean one. For each nonempty $S$, take $f$ to be the sign of a Borel version of the corresponding conditional coefficient. Then

$$
 \mathbb E\left|\mathbb E\left[\prod_{j\in S}G_j\mid\mathcal F\right]\right|
 =\mathbb E f(\mathcal F)\prod_{j\in S}G_j
 \le e^{CVs-c|S|L/\beta}.
$$

For $M\le Vs$ and $k_0=\lceil A V\eta/L\rceil$, the part $v$ of degree at least $k_0$ satisfies

$$
 \mathbb E\|v\|_\infty\le
 \exp\big((\log 2+C-cA)Vs\big)\le e^{-Vs}
$$

when $cA\ge C+\log 2+1$. For $k_0>M$ it vanishes identically. These estimates allow exceptional exteriors.

In fair probability the signed low part $u=w-v$ has $\|u\|_1\le1+\|v\|_\infty$. In (4), split a polynomial of degree at most $k$ as $a+\epsilon_M b$ with $b$ of degree at most $k-1$. Writing $x=\|a\|_2^2$, $y=\|b\|_2^2$, the fourth moment induction gives

$$
 3^{2k}x^2+6\cdot3^{2k-1}xy+3^{2k-2}y^2
 \le 3^{2k}(x+y)^2.
$$

The constant case starts the induction. Interpolating $\|u\|_2\le\|u\|_1^{1/3}\|u\|_4^{2/3}$ gives $\|u\|_2\le3^{k_0-1}\|u\|_1$. For any event of fair probability at most $p$ at every exterior, conditional Cauchy–Schwarz followed by exterior integration bounds its auxiliary probability by

$$
 3^{k_0-1}(1+e^{-Vs})\sqrt p+e^{-Vs}
 \le 2\cdot3^{k_0}\sqrt p+e^{-Vs}.
$$

## Noncommuting matrices and moments

For fixed Hermitian $H,B$, cyclically differentiate the trace series. Integration of $(1-v)^i v^j/(i!j!)$ gives $1/(i+j+1)!$ and hence

$$
 0\le\left.\frac{d^2}{dt^2}\operatorname{Tr}e^{H+tB}\right|_{t=0}
 =\int_0^1\operatorname{Tr}(B e^{(1-v)H}B e^{vH})\,dv
 \le\operatorname{Tr}(B^2e^H).
$$

In an eigenbasis of $H$ the weight for eigenvalues $x,y$ is $\int_0^1 e^{(1-v)x+vy}\,dv\le(e^x+e^y)/2$. The squared moduli of the two transposed entries of $B$ agree. This proves both inequalities without moving $B$ through $e^H$.

Use $H_t$ of the note for independent standard real Gaussians $g_j$. Gaussian integration by parts gives

$$
 \frac{d}{dt}\mathbb E\operatorname{Tr}e^{H_t}
 =\tfrac12\sum_{j\ \mathrm{words}}\mathbb E
 \left[
 \left.\frac{d^2}{dv^2}\operatorname{Tr}e^{H_t+v B_j}\right|_{v=0}
 -\operatorname{Tr}(B_j^2 e^{H_t})\right]\le0.
$$

The derivative of $\sqrt t$ supplies $1/(2\sqrt t)$ and the Gaussian derivative supplies $\sqrt t$. Exponential domination by a linear function of the absolute Gaussians, with a polynomial prefactor on compact positive time intervals, justifies differentiation. Continuity at zero gives the upper bound $d$ at time one. Given the signs $\epsilon_j$ of the Gaussians, the conditional means of $g_j$ are $\sqrt{2/\pi}\epsilon_j$. Convexity of the trace exponential with $B_j=\pm\theta\sqrt{\pi/2}\,A_j$ yields precisely the compensator $-\pi\theta^2\sum_{j\ \mathrm{words}}A_j^2/4$ in (6).

Fix exterior-measurable Hermitian contractions $A_j$ of dimension $d\le24V$ and deterministic $\theta>0$. In (2) with fair signs, the positive part of the maximum eigenvalue lies in $[0,M]$, since the subtracted matrix is positive semidefinite. Its strict upper tail at $z\ge0$ is bounded by $d e^{-\theta z}$ by (6). After (5) the auxiliary tail is at most

$$
 \min(1,2\cdot3^{k_0}\sqrt d\,e^{-\theta z/2})
       +e^{-Vs}\mathbf1_{\{z<M\}}.
$$

For real $1\le r\le V$ take $l=\lceil r\rceil$. The first term is a shifted exponential tail. The second contributes $M^r e^{-Vs}$ to the moment integral. Taking roots and using $(l!)^{1/l}\le l$ gives

$$
 \frac{2}{\theta}\big(\log(2\cdot3^{k_0}\sqrt d)+l\big)
 +M e^{-Vs/r}
 \le \frac{C(k_0+\log(2d)+r)}{\theta}+M e^{-Vs/r}.
$$

Given all links, $A_j$ and the compensator are fixed. The positive part of the largest eigenvalue is the supremum of zero and the unit-column quadratic forms. Its $r$th power is convex. Conditional Jensen thus replaces each auxiliary sign by $G_j$ and proves (2). At $r=V$ the residual is $M e^{-s}$, so the theorem gives no uniform decay over the entire moment range. This argument establishes no estimate on an inverse of the physical Dirac matrix or on a source-to-vacuum ratio.

## Executed checks

```sh
rev=abc3f865e557edf18fdae66bb28c53ba5fc408dc
sub=n1/research/overlap_adjoint_20261205
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75 "$rev"
for file in check_overlap_sign_variance_dec13.py check_many_line_cancellation_dec12.py check_overlap_coefficient_laws_dec13.py check_full_terminal_haar_dec12.py check_overlap_translated_frames_dec13.py
do
  git show "$rev:$sub/$file" | python3 -I -B - || exit 1
done
```

The whitespace check passed. The five immutable checkers passed **16,513**, **37,455**, **50,423**, **77,492** and **336,562** assertions in order.

I independently ran **136,788** exact assertions with `python3 -I -B -`.

* **112,188** tested exterior conditioning on $2$ through $12$ signs. For $n=2^M$ fair atoms, two exteriors of total probability $1-n^{-3}$ pinned the first sign, and two of total probability $n^{-3}$ pinned the entire string with all later signs positive. Each pair had equal weights and opposite first signs. All $2\le k_0\le M+1$ and every extremal event size were tested with high-part allowance $n^{-2}$. There were 4,094 unconditional cancellations with strictly positive mean absolute coefficient and 132 low parts taking negative values.
* **24,600** tested the full trace exponential. In identity and Pauli coordinates, divide the following rows by eight and use the first $M$ rows, $1\le M\le8$.

$$
 \begin{pmatrix}
 4&4&0&0\\4&0&4&0\\4&0&0&-4\\0&4&4&4\\
 -4&2&1&-3\\2&-4&2&2\\-2&-1&2&-3\\0&0&0&8
 \end{pmatrix}.
$$

For $\theta\in\{1/16,1/8,1/4,1/2,1,2\}$ I reduced $\pi/4$ in (6) to $3/4$. This can only increase the trace by eigenvalue monotonicity. Of 3,060 signed sums, 3,012 failed to commute with the variance. I evaluated the trace series through degree 160 by the two-dimensional characteristic polynomial. For the norm bound $R=\lceil M(\theta+3\theta^2/4)\rceil$ the absolute remainder is at most

$$
 \frac{2 R^{161}}{161!\,(1-R/162)} .
$$

All 48 fair averages including the remainder were below $2-1/2000$. These are finite algebraic diagnostics. I performed no gauge simulation or Lean build.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
