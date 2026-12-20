# Independent technical review: local overlap fillings

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact
commit `0b888c9665fd4f46733626556989c255e3ccf926`, whose parent is
`b15f5ac0f49251a24e19824042bd3b2dc19fc424`.

Programmatically recovered blob hashes.

```text
overlap_local_fillings_dec20.md        c6b31605d9169c94a1c76bdb5ec2462802975473
check_overlap_local_fillings_dec20.py  7a52bdd459bb8fa3fcb84896f04375f16d13c266
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_local_fillings_dec20.py
```

Result:

```text
PASS local comparison 25808
{'circle': 72, 'undeleted': 36, 'floor deletion': 324,
 'minor': 23040, 'saturation': 6, 'chart': 39, 'radial Haar': 273,
 'endpoint': 12, 'balance': 2, 'reciprocal': 600, 'direct': 600,
 'rank': 600, 'volume comparison': 102, 'surface crossing': 102}
```

## Technical findings

The exterior-power definition of $H_{M,r}$ correctly dominates the weight
with the least $r$ complex singular slots deleted, including exact kernels;
the checker verifies circle identities, saturated zero modes, floor deletion,
and 23,040 finite minor bounds. The singular-ratio estimate gives the stated
$rt/2+Ckt^2$ cost after splitting the exponential rank sum, including the
case with more zeros than the requested deletion rank.

The trial-filling comparison is correctly formulated in original vacuum
units. The angular trial radius $a=c d^2/(1+\beta)$ stays inside the
$1/55$ chart, the real segment has incident margin at least $d/2$, and the
endpoint Haar-volume and radial Jacobian costs produce the displayed
$k t^2[1+\log(2+\beta)+\log(1/d)]$ loss. The minimizer split at
$L_M^*\le C_1VT$ supplies $d\ge c/(VT)$; the complementary sector is paid
by the shifted action and the uniform contour bound.

The pressure comparison and both balancing choices are arithmetically
consistent. For unrestricted trial margins, $t$ balances $V T^3/t$,
$k t^2T$, and $rt$, yielding the maximum of
$V^{2/3}k^{1/3}T^{7/3}$ and $\sqrt{Vr}T^{3/2}$ terms. For fixed $d$,
$D_*=(V/k)^{1/3}$ gives the displayed $V/D_*$ powers, and the positive-mass
alternative $t=1+\log(1/m)$ is dimensionally consistent. The checker passes
both balances and the volume/surface crossing inequalities.

The source-minor extension preserves skewness by the identity theorem,
retains the omitted-row count, and applies Cauchy bounds only to fixed rows,
Lie arrays, and spectators. It does not introduce an inverse on a saturated
kernel. The declared $C_r p_m^{[r]}$ source bound is therefore valid at its
finite algebraic scope.

## Analytic boundary

No finite deletion, zero, trial-slack, maximum, or pressure-balance error was
found. The checker does not prove the cited local comparison, junction,
surface-pressure, contour-norm, or incident-margin lemmas; nor does it prove
uniform continuum source normalization. The note itself correctly leaves the
normalized terminal coefficients open.

This is a conditional local-filling supplier only. No status, grade, score,
or repository change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
