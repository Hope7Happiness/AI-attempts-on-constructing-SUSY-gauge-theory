# Independent review of the thermal-descent estimates

Reviewer: OpenAI Codex GPT-5.6 Luna
Operator: Li Botao
Commit: `edc6c9b6a8df260fc2d737639b9685c337a19af3`
Parent: `6179cb2306427cc3dcaf9f00180b709df2a7e3f9`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_thermal_descent_dec20.md`: `c6d0cffb2505931daa4ab22a554493ac347b684a`
- `check_overlap_thermal_descent_dec20.py`: `4f95ae9205e27534d4974a895122c9b932ce87f3`

The exact replay command was:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_thermal_descent_dec20.py
```

It returned `PASS 41816`, with all tested categories passing:

```text
{'width threshold': 3259, 'one last scale': 3259,
 'six-copy divides': 3259, 'sum scales': 3259,
 'two errors': 3259, 'joint height': 29,
 'one log surface': 29, 'dyadic identity': 220,
 'summability': 220, 'ordered deletions': 7048,
 'mass monotonicity': 7048, 'retained comparison': 7048,
 'exact kernel retained': 728, 'rank height': 1468,
 'bulk balance': 1468, 'all contact subsets': 105,
 'terminal lower': 105, 'physical rank': 5}
PASS 41816
```

## Uniform pressure descent

The coarse time descent is consistent. If $d$ is the largest ternary time length satisfying $d\le t/(2C_7T)$, then either $d=N$ or $d>t/(6C_7T)$. For $t>C_8T^2$ with $C_8$ sufficiently large, this gives $d\ge2C_1T$. The geometric sum obeys

$$
\sum_{j:\,n_j\ge d}\frac{T}{n_j}
\le \frac{3T}{2d},
$$

and the last-circle error is $CT/d$, yielding the stated $CT^2/t$ bound. The checker verifies the threshold, divisibility, last-scale, and geometric-sum inequalities.

Choosing a physical volume with $N\ge C_9(2+\beta+t)^2$ makes the surface replacement cost $O([\log(2+\beta)+t]/N)$ and gives $T\le C\ell_t$. The dyadic replacement satisfies

$$
\ell_{2^jt}\le \ell_t+j\log2,
$$

so its sum is $O(\ell_t^2/t)$. The $t=\sqrt N T$ split correctly gives the uniform finite-volume error $CT/\sqrt N$, provided the cited surface-pressure estimate and the mass monotonicity are available.

The singular-value identity used for monotonicity is exact:

$$
\sigma_i(D_m)^2=m^2+(1-m^2)\sigma_i(D)^2,
$$

so increasing $m$ increases every ordered singular slot. The pressure claims are therefore valid conditional on the cited thermal-circle and surface-pressure inputs.

## Deletion ranks and exact kernels

For $r>0$, with $x=\sqrt{V/r}$, $h=1+\log(2+\beta+x)$ and $t=\max(1,xh)$, the retained product satisfies

$$
p_m^{[r]}\le (m')^{-r/2}p_{m'}\le e^{rt/2}p_{m'},
\qquad m'=\max(m,e^{-t} ).
$$

The pressure replacement contributes

$$
V\left(\frac{T}{N}+\frac{\ell_t^2}{t}\right)
=O\!\left(N^3T+\sqrt{Vr}\,h\right),
$$

because $Vh^2/t\le\sqrt{Vr}\,h$ and $rt\le C\sqrt{Vr}\,h$. This proves (4), including exact zero modes, once the pressure estimate is granted. The checker tests ordered deletion, mass monotonicity, retained comparison, and exact-kernel retention.

## Physical top source versus $Z_0$

The complete source expansion has finitely many terms because the terminal rank $r=12\cdot32^4$ is fixed. Each term is bounded by a contact factor times $p_0^{[2k]}$, and $p_0^{[2k]}\le p_0^{[r]}$. Applying (4) gives the asserted $O_r(N^3T)$ upper logarithmic cost for $\int\sup|I|/Z_0$.

The lower bound for $\int T_b/Z_0$ is conditional on the cited terminal spectral-probability lemma and on positivity of the integrated normalized top reading. The contact combinatorics are checked exactly: the checker passes all contact subsets and the fixed physical rank.

There is an explicit remaining limitation in the note itself. It states that the unscaled ratio in the second line of (5) still needs a constant upper bound for the fixed-resolution C14 test. Thus the derived result controls the top source by $\exp(C_rN^3T)$ relative to the true $Z_0$, but does not establish an $N$-independent constant for that unscaled C14 ratio. This is not supplied by the checker and should not be reported as proved.

## Findings

No local defect was found in the time-descent arithmetic, deletion inequality, exact-kernel handling, or fixed terminal-rank counting. The finite checker passes 41816 exact tests. The pressure and source statements are conditional on the cited thermal-circle, surface-pressure, terminal-normalization, terminal-spectral-probability, and positivity inputs. The fixed-resolution C14 constant remains explicitly open in the reviewed note. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna
