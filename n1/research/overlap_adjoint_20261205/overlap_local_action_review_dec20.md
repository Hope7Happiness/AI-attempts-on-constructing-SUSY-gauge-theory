# Independent technical review: best local action decrease

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact
commit `dc5a3704e3cc8401ca61d5be59405aa42814af00`.

Programmatically recovered blob hashes.

```text
overlap_local_action_dec20.md        8d2d975f77919e747b6e9a9a26532f3634d2b47b
check_overlap_local_action_dec20.py 7dec18f98b25a7f38902b179b7f8c6ee1d454019
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_local_action_dec20.py
```

Result:

```text
PASS local action 40095
```

The checker passes periodic packing, nested masks, incidence counts, dyadic
threshold powers, pressure balances, integrability ranges, and all deletion
rank arithmetic.

## Technical findings

The simultaneous count is coherent. The local action decrease is monotone
under mask enlargement, and the disjoint incident-face packing permits the
selected local trials to be inserted simultaneously. The dyadic moving
threshold correctly separates the unrestricted collar tail from the trial
margin $d=c_R/(1+\beta+u^2)$. The resulting count is

$$
 C_R V u^{-3/2}T_u^{7/2}
 +C_R\frac{Y}{u}\mathbf 1_{\{u\le C_RY\}} .
$$

The indicator is essential for the $Y/u$ term at large $u$. With it, the
integrated tail has the stated range $1<p<3/2$ and gives
$V T_0^{7p/3}+Y^p$; the checker verifies the seventh-power, pressure, layer,
and endpoint balances.

The all-rank normalization is retained. The local-fillings comparison is
applied to $p_m^{[r]}$ in the original vacuum units, so exact zero modes do
not require an inverse. At a moving threshold $u$, the trial parameter is
chosen as

$$
t=\min\{D_*L^{2/3},(V/r)^{1/2}T^{3/2}\},
\qquad D_* = \max\{1,(V/k)^{1/3}\},
$$

with the second term omitted at $r=0$. This balances the pressure term,
with $L=T_{u+D_*}$, the terms $k t^2L$ and $rt$, producing the moving-
threshold loss $(V/D_*)L^{7/3}$ together with the fixed
$\sqrt{Vr}T^{3/2}$ term. The fixed-margin version and the positive-mass
specialization are dimensionally consistent.

The terminal comparison uses the two-sided top-density relation
(2^{-r/2}p_0\le T_b\le C_r p_0^{[r]}). The exceptional integral is therefore
paid in (Z_0) units without assuming an upper bound on the top normalization.
The note correctly claims only a mean estimate in the top law. The separated
spectral test in (6) is kept as a separate input and does not silently enter
the global zero-mass comparison.

## Analytic boundary

No finite error was found in bounds (1)--(6), moving masks, all deletion
ranks, normalization, or complement handling. The checker does not prove the
cited junction, local-filling, surface-pressure, contact, or spectral-event
lemmas, nor does it establish normalized continuum source control. The result
is a conditional local-action supplier only. No status, grade, score, or
repository change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
