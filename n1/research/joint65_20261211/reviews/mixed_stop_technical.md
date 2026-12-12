# Mixed retained fields on the rectangle exception

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14 and C18.

Operator Li Botao. Independent internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external refereeing or formal verification.

Reviewed commit `075794e03b78257236a7b296254582252ad772bb`, parent `940d35d6940f4b633e14038a24a0a79726f1aec8`, main input `bd90f3b276f005664e51824c187ce37bf34cb9d9`. I matched the tree entries to local file hashes in `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |
| `check_mixed_stop_exclusion_dec12.py` | `83f67a0fe07c23d4660013717bf7fe1473076404` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |

**Verdict.** I accept (1) on both routes for $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, Wilson $|m|\le M/\beta$ for fixed $M$ and overlap at zero mass. Each route keeps its own thermal vacuum denominator.

## Ordered contacts

I checked `wilson/inputs/04_exact_blocking.md` and `../overlap_adjoint_20261205/uv20_exact_blocking.md`. For a skew pair of the charge matrix $C$, the centered kernel exponent is $\mp3 C_{12}\xi^1\xi^2$, Wilson first. The triangular shifts have unit Berezin Jacobian. The ordered pair integral divided by the scalar integral is

$$
 \frac{1}{\mp3 C_{12}}=\pm\frac{(C^{-1})^{12}}3,
 \qquad (C^{-1})^{12}=-\frac1{C_{12}}.
$$

This fixes the field sign before any microscopic contact subtraction. The left odd source exponent has the opposite sign. At levels $i\le j$ only increments through $i$ contract. Charge compatibility and $Q_{3^i}Q_{3^i}^T=1$ give the noise block

$$
 \pm c_{3^i}3^{-(j-i)/2} C^{-1}Q_{3^i}Q_{3^j}^T,\qquad
 c_1=0,\quad c_{3b}=(1+c_b)/3,\quad c_{3^i}=(1-3^{-i})/2 .
$$

The maximum row and column sums of block norms are bounded by

$$
 \frac12+\sum_{\substack{h\ge1\\\mathrm{level\ gaps}}}3^{-h/2}
 =\frac12+\frac1{\sqrt3-1}=1+\frac{\sqrt3}{2}<2.
$$

The scalar Schur bound gives the same operator bound. A principal contact on $s$ rows has determinant modulus at most $2^s$, hence Pfaffian modulus at most $2^{s/2}$. Odd contacts vanish.

## Clipping and multiplicities

With $L=\lfloor\beta^{1/12}\rfloor$, $\eta=(1+\log\beta)/L$ and $b_*$ the first power of three at least $\eta^{-1/4}$, the clipping height $u'=1/b_*$ satisfies

$$
 (u')^4+(u')^2\beta^{-1/4}
 \le \eta+\sqrt\eta\,\beta^{-1/4}\le2\eta .
$$

This extends Creutz (7) since the shell complement still uses $C(u')\le10^{6V}$ for the clipped product. At $R=\lfloor(\log N)^{1/144}\rfloor$, the tilt magnitude $a=\sqrt{\eta/R^5}$ gives $aR^{5/2}\sqrt\eta=\eta$, $a^2 R^5=\eta$ and $aR^4/(L\eta)\to0$. Both signs applied to the positive clipped integrand give the union bound $48\exp[(C-K)V\eta]$ for four sizes in six planes, including temporal planes. Increasing the threshold $K$ gives (3) for every fixed $B>0$.

For late and early subsets $J,F$, let $f$ of the $2k$ surviving fine rows have early labels. The fine minor bound $W_k$ and row norms give

$$
 (u')^{k-f/2}W_k\le b_*^{|F|/2} C(u'),\qquad
 C(u')=\max_k (u')^k W_k .
$$

Dependent rows vanish, including any count above the fine dimension. Summing noise choices costs $(1+\sqrt2)^{|J|+|F|}$. Late dimension is bounded by $12Vb_*^{-4}/(1-1/81)\le(243/20)V\eta$. Early dimension is at most $(243/20)V<13V$. For fixed weight exponent $q\ge0$, $d_N=\lfloor V\eta/\log N\rfloor$ and $b_*\le N$,

$$
 \frac{\log\!\left((1+d_N)[13V(1+\sqrt2)N^q b_*^{1/2}]^{d_N}\right)}{V\eta}
 \le q+\frac92+o(1).
$$

Taking $B>A+(243/20)\log(2+\sqrt2)+q+9/2$ absorbs both subset sums, empty subsets included.

I ran `python3 -I -B check_mixed_stop_exclusion_dec12.py`. All 40,395 checks passed. Signed permutations test transport composition. Both sides carry the same orientation sign, and `row_sum` tests only $3/4<1$ and $1/2+1/2=1$. The sign and geometric sum are derived above.

C14 and C18 remain partial. The bound covers the event where at least one rectangle condition fails. Control on its complement, uniform normalization of physical observables, a Ward determinant margin and an overlap zero-occupation lower bound remain open.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
