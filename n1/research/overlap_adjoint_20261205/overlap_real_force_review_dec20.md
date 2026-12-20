# Independent adverse technical review of overlap real force

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `4ea339061d6ffe7433eb716a144ed2f36d299e36`
Proof blob: `c260c1693c958dbd0f3871ee177f882275480cb4`
Checker blob: `6c805fa5f820247de079f2fb0dcfbef63693ed74`
Relative checker dependency: `check_overlap_collar_dec19.py`, blob `6c9a16778ef0f499c11234f994f749e9f54d5767`
Date: 20 December 2026 UTC

## Exact replay

The checker and its relative collar dependency were extracted from commit `4ea339061d6ffe7433eb716a144ed2f36d299e36` and executed with Python 3 in isolated mode.

```text
python3 -I -B [pinned check_overlap_real_force_dec20.py with pinned check_overlap_collar_dec19.py relative dependency]
```

Output:

```text
PASS 6736 {'selected': 1, 'integrate': 1, 'Holder': 1,
 'logs': 1, 'threshold': 1, 'threshold logs': 1,
 'union': 1, 'trace exponent': 59, 'surface power': 59,
 'Young': 960, 'two force bounds': 960,
 'fourth moment tail': 960, 'trace price': 16,
 'shift': 36, 'excess primitive': 36,
 'second moment': 36, 'bounded gain': 36,
 'selected split': 1380, 'coefficient': 1380,
 'boundary': 486, 'face incidence': 1,
 'site incidence': 1, 'adjoint': 19,
 'physical pair': 304}
```

## Force powers and measure conversion

The selected-link estimate has the correct powers. On the collar, $A_e^2$ is bounded by the minimum of the inverse-margin fourth power and the one-link descent term $J_e^3\Delta_f$; Hölder with exponents $4/3$ and $4$ combines the truncated $J_e^2$ estimate with the truncated $\Delta_f^2$ estimate and gives

$$
H^{5/8}T_H^{7/4}\bigl(T_H^3+aH/V\bigr)^{1/4}.
$$

At $H=B^{8/5}T_0^{-5}$ the powers reduce to $T_0^{-5/8}$, as stated. The $B^{-1/6}$ term in (1)--(2) follows from $g^2\le8/B$ times the collar probability $B^{-7/6}T_0^{7/3}$ and the $B^2$ central collar bound. The endpoint tail integration in (6) has the displayed $T^3$ shift and yields the selected-link rate after $U\sim(1+\log N)^3$.

The four-dimensional incidence counts are correct: each link lies on six plaquettes and each link has two endpoint incidences in the site-direction sum. The transported-adjoint norm is preserved, and the checker verifies the two physical force terms and their $g^2/2$ coefficient.

## Spectral events and saturation

The proof retains the required distinction between positive-mass vacuum probability, the massless terminal probability, and the terminal density $T_b$. Its use of $|I|\le C_r p_0^{[r]}$ transfers the real-mask exceptional estimate to the weighted source integral only on the cited terminal criterion. The stated error $C_r e^{-N}Z_0$ is then valid if that pointwise domination and the real-mask exceptional estimate are available on the same measure.

The proof does not establish this transfer from the finite checker. In particular, on an arbitrary restriction $\mathcal A$, the bound retains

$$
Z_0^{-1}\int_{\mathcal A}|I|\,d\mu_\beta
$$

and gives no bound on the mass of the complement. The neutral or charged two-plane replacement is conditional on all of the local-action spectral and coupling hypotheses; it is not an unconditional removal of the action cutoff.

The saturated exact-zero discussion is consistent with the stated tail argument, but it depends on the cited saturation comparison. No independent singular-value or endpoint absolute-continuity theorem is supplied here.

## Uniformity and remaining terms

The estimates are uniform over the displayed $H\le N^2$, $m\ge N^{-A}$, and logarithmic $\beta$ interval only after importing the collar-force, unrestricted-collar, real-mask, trace-filling, terminal, saturation, and local-action estimates. The finite checker tests arithmetic instances of these powers and incidence identities; it does not prove the all-volume uniform constants.

The proof explicitly leaves the extreme unselected links, unrestricted terminal normalization, growing physical support sums, and other Ward terms open. Therefore the force bounds cannot be promoted to a complete physical force or supersymmetry result. The $m=0$ terminal law is also not converted here into the original vacuum normalization without the retained terminal comparison.

## Concrete disposition

No concrete finite exponent, measure-factor, rank, or transport-sign error was found. The necessary corrections are scope corrections: state the terminal-density domination and common-measure hypotheses whenever (6) is used; do not suppress the restriction mass or action cutoff on arbitrary $\mathcal A$; and do not infer control of unselected links or other Ward terms from (1)--(6). With those qualifications, the displayed force powers and endpoint exponents are consistent.

## Finding

`PASS 6736`. The selected-link, threshold, Hölder, endpoint-tail, incidence, and transported-adjoint calculations pass. The result is a conditional force estimate in original vacuum units, with the exact restrictions and unresolved terms stated above. It does not by itself close C14, C18, E07, B08.5, D01, or D02. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
