# Independent technical review: six-face overlap collar force

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact commit
`63b3b045b3248a53ca1dfe60646dd2ca7062c6cd`, whose parent is
`b15f5ac0f49251a24e19824042bd3b2dc19fc424`.

Programmatically recovered blob hashes:

```text
overlap_collar_force_dec20.md        0bd8f5d1825b9f324296e14836fac49b9a0a38b9
check_overlap_collar_force_dec20.py  9abcbdd741ccf67958474b631af3903b9741f5d0
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_collar_force_dec20.py
```

Result:

```text
PASS collar force 9302 {'chart': 1200, 'margin': 1200, 'Taylor': 1200,
 'fraction': 1, 'first': 1, 'threshold': 1, 'margin power': 1,
 'strict': 1, 'Holder': 1452, 'moderate': 1452, 'log': 1452,
 'shortening': 1096, 'surface': 80, 'transport': 15, 'generator': 45,
 'inverse': 45, 'site pair': 60}
```

## Technical findings

The six-face trial is internally consistent. Since every incident margin is
at least $J_e^{-1}$, the negative-gradient displacement remains inside the
chart and leaves every incident face with margin at least half its original
margin. The bound $F_e\le C(J_e^2+\beta)$ makes the selected displacement
shorter than the chart radius. The Taylor remainder with denominator
$J_e^3+\beta J_e$ gives the displayed decrease, including the explicit
$F_e=0$ branch. No support-boundary division is introduced.

The moment algebra is correct. Hölder uses exponents $2p/q$ and
$1/(1-q/(2p))$, with the stated admissibility. The relation

```text
l = (3/2-rho) q / (1-q/(2p))
```

produces exactly the exponent used in the collar tail. The checker confirms
the $p=53/40$ values $-2/795$ and $-7/265$, the strict threshold ranges, the
logarithmic bound, and the shortening inequalities. The six incident terms
are summed before taking the magnitude, so the incidence factor is not lost.

The removable-face estimate is also consistent: the trial action cost gives
$s_f^{-1}\le C(B+\Delta_f)$, while the type-2/type-3 shortening gives the
$B^{2/3}$ improvement with the stated $B^{-1/3}$ displacement. The selected
face realizes $J_e$, so this estimate is applied at the required link rather
than to an unrelated face.

Terminal normalization is handled in the correct direction. The upper bound
$T_b\le C_r p_0^{[r]}$ controls the exceptional numerator, while the pointwise
lower bound $T_b\ge2^{-r/2}p_0$ supplies the denominator. Thus the argument does
not require, and does not claim, an upper comparison of the full top integral
with $Z_0$.

The physical force factors are preserved. The checker verifies orthogonal
adjoint transport, $T_i=-\mathrm i\sigma_i/2$, inverse-link variation, and the
two-link site-pair inequality. Multiplication by $g^2/2=2/\beta$ gives the
displayed $B^{-3/5-2/795}$ fractional estimate and
$B^{-1-7/265}$ weighted absolute pairing for $\beta\ge1$.

## Scope and analytic boundary

No concrete mathematical error was found in the reviewed proof. The checker
is an exact rational-arithmetic test of the listed finite inequalities; it
does not prove the imported unrestricted-collar tail, local-action moment,
thermal-mask, junction, or terminal-normalization lemmas. Those remain
dependencies of the result.

The note correctly does not infer a first absolute moment from the unweighted
fractional moment, does not control growing physical-support sums or arbitrary
current insertions, and restricts the absolute pairing by the explicit
$J_e^{-4/5}$ row factor. No status, score, grade, or repository change is
justified by this review.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
