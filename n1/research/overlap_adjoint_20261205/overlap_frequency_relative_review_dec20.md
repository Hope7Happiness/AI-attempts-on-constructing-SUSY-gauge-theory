# Independent technical review of the relative determinant estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Original commit: `2f3df8df4c7f0b3a50b2b5a7c68aebb6269e2818`
Original proof blob: `2f326a58d4b7701916ed74b456a3a0d5f316584d`
Checker blob: `481cacd7d8b63aa915559d31773161bf1a5c5a9c`
Date: 20 December 2026 UTC

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_relative_dec20.py
```

Output:

```text
{'self unitary': 54, 'multiplier': 54, 'subtraction': 54,
 'relative ratio': 54, 'center factorization': 54,
 'determinant': 54, 'mixed zero': 54, 'zeta loss': 64,
 'largest shell': 64, 'discarded tail': 64,
 'number of classes': 64, 'weighted perturbation': 64,
 'geometric sum': 64, 'class probability': 89}
PASS 851
```

## Original finding

The finite checker verifies

$$
B_{XY}-B_{XX}=Z^{-1}(\Delta_Y-\Delta_X)+Z^{-1}D\Delta_X,
\qquad D=2(P_X-P_Y)(2P_X-1),
$$

the relative ratio, the ordered center factorization, determinant multiplicativity, and mixed zero retention. The shell product is

$$
\sqrt{jA}\,\tau^{9/2}\sqrt A\,j^{-1/16}
=A\tau^{9/2}j^{7/16},
\qquad
A\tau^{9/2}(\tau^{-8})^{7/16}=A\tau.
$$

For (p=16+\lceil10\log_2(1/\tau)\rceil),

$$
2^{-p}\tau^{-8}\le2^{-16}\tau^{10}\tau^{-8}\le\tau^2.
$$

The original proof was therefore algebraically consistent. Its frequency-minors theorem was stated with a constant depending on p, while the application chose p depending on tau. I recorded that parameter-uniformity as an analytic proof obligation. The following addendum audits the later repair.

## Addendum: revised pin

Revised proof commit: `863fe8dd13ce8d257256831629117c6d366dba15`
Revised proof blob: `643459247fc9753885a8665948a957c0b303d00c`
Checker blob: `481cacd7d8b63aa915559d31773161bf1a5c5a9c`

The revised proof replayed with the same command and produced the same `PASS 851` output above.

The new tail argument is valid under the frequency-gauge weight hypothesis:

$$
\|P_{\rm tail}\Delta_X\|_1
\le\|P_{\rm tail}\Lambda^{-1}\|\,\|\Lambda\Delta_X\|_1
\le2LA\tau,
$$

when (P_{\rm tail}) is supported on (|v|\ge\tau^{-8}) and the stated weight gives (\|P_{\rm tail}\Lambda^{-1}\|\le2\tau). Multiplication by (\|D\|\le2) gives the claimed (O(A\tau)) tail cost.

The new parameter accounting makes the (p)-dependence explicit. The discarded-diagonal constants and retained tuple count are independent of (p). The subset estimate gives

$$
R\le1+q\exp\left[C_4H+2p(C_2H+q)+2qB\right]
\le\exp\left[C_5(1+p)H\right],
$$

because (B=\operatorname{Tr}(\Lambda')^{-p}\le H), (q=2), and (H\ge1). The diagonal evaluation, independent-draw, and square-root steps therefore lose at most (\exp[-C_L(1+p)H]), with (C_L) independent of (p). For each fixed lattice, (p) is finite; Fourier projections can be taken to the identity at that same (p), and the halved-diagonal restriction is handled by the stated probability limit.

This explicitly resolves the parameter-uniformity objection, conditional on the frequency-minors theorem's remaining analytic hypotheses: common weighted projections, the holomorphic inverse bound, trace-norm convergence, measurability, and the diagonal determinant bound. The finite checker still proves only finite algebra and combinatorics.

## Finding

`PASS 851`. The original finding is preserved. After the revised pin, the proof explicitly supplies the previously missing (p)-uniform rank accounting and the weighted tail estimate. No concrete defect remains in the audited relative-operator argument, conditional on the stated infinite-dimensional frequency-minors hypotheses. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
