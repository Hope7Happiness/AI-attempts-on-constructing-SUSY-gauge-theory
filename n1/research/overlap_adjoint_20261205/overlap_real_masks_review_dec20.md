# Independent technical review of overlap real masks

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `f455878e0463a95a56d82e0f359368668b8316cd`
Proof blob: `ac2e69ab6917868918fe4575606afc91f536d4a8`
Checker blob: `8918719e2f1dcfcdb76b1b9c896c71e014b0e817`
Date: 20 December 2026 UTC

## Exact replay

```text
git show f455878e0463a95a56d82e0f359368668b8316cd:n1/research/overlap_adjoint_20261205/check_overlap_real_masks_dec20.py | /opt/homebrew/bin/python3 -I -B
```

Output:

```text
PASS 5812 {'rank costs': 2052, 'cap': 1540,
 'mask costs': 512, 'reciprocal': 512,
 'large mask': 30, 'endpoint': 30, 'rank absorbed': 30,
 'tail split': 352, 'tail stop': 352,
 'disjoint': 8, 'minimum': 81, 'simultaneous': 8,
 'strict': 1, 'square integral': 153,
 'sum at threshold': 142, 'scaled integral': 9}
```

## Mass comparison and rank costs

The comparison in (1) separates the mask size $k$, deleted singular rank $r$, and inverse-mass parameter $t$. The choice $v=\max(m,e^{-t})$ keeps $D_v$ invertible, and the costs $rt/2$ and $kL_k t$ have the expected sources: missing inverse square roots and the rank-localized frozen comparison. The reciprocal optimization in the proof gives the displayed square-root terms, while the endpoint $u=1$ case retains the linear $kL_k$ term. The checker verifies the corresponding rank, mask, reciprocal, and cap identities, including the explicit large-mask and endpoint tests.

The statement that the omitted $j=0$ terms vanish and that exact zero singular slots are allowed is consistent with the exterior-product formulation. At $m=0$, the proof correctly does not claim a constant second moment from (8); the endpoint estimate remains truncated as stated in (6).

## Large masks and action-decrease sums

The discard of fields with $L_M^*>C_2V(1+\log(2+\beta))$ is a separate full-mask union bound. After dividing each incident gauge factor by its maximum, the reciprocal vacuum estimate and the $2^{4V}$ mask count can be absorbed by choosing $C_2$ sufficiently large. This is a valid subextensive bookkeeping step conditional on the cited thermal-mask lower bound and the uniform real-filling comparison.

For local face lists, coloring the conflict graph of the $M_f$ gives a bounded number of classes of pairwise disjoint link masks. Simultaneous fillings within one class therefore change no link twice, and the sum of individual action decreases is bounded by the union decrease. The tail count in (4) follows from the two alternatives obtained from (3): either $nu$ is paid by $Y$, or $n<V/u^2$ after using $L_n\le2T_u$. Integrating that tail yields the $p$-moment and truncated-square estimates in (5). The checker verifies disjointness, simultaneous filling, threshold identities, and the layer-integral arithmetic.

The finite tests use a periodic two-plane model and a small list of synthetic values; they do not prove the bounded conflict degree for every four-dimensional overlap face geometry, the all-mask union bound, or the uniform analytic comparison for every $k\le4V$.

## Endpoint moments and exponents

At the top endpoint, the transfer density bounds and the fixed-rank estimate $\sqrt{Vr\ell_r}\le C_ra$ lead to (6). The power relation $a^{4/3}/V\le C$ on $1\le\beta\le N$ is correct. For $m>0$, taking $t=1+\log(1/m)$ makes $v=m$; the local inverse-margin expectation and the exponential comparison give the split

$$
\mathbb P_m(\Delta_f>u)
\le e^{-u/2}+C_R'e^{-u/(4C_Rt)}.
$$

Choosing $U=C_R''tT_t$ with a sufficiently large constant makes the integrated tail bounded, and the resulting estimate

$$
\sup_f\mathbb E_m\Delta_f^2
\le C_R\bigl[T_t^3+(a/V)tT_t\bigr]
$$

has the stated logarithmic cost for $m\ge N^{-A}$ and $\beta/\log N$ in a compact positive interval. The checker verifies the tail split, stopping inequality, and endpoint powers. At $m=0$, only the truncated second-moment statement in (6) is established; no untruncated vacuum-unit bound follows.

## Uniformity and scope

The result is a fixed-spacing real-Haar mask comparison with all singular ranks retained and an explicit dependence on $a$, $\beta$, $m$, inverse margins, and deleted rank. It relies on the cited local-fillings, thermal-mask, frequency-endpoint/mass, collar-force, junction, and local-action estimates. Passing the finite checker does not establish these all-volume hypotheses, nor does it convert the real comparison integral to the original massless overlap vacuum. No interacting continuum normalization or C14/C18/D01/D02 completion follows from this proof alone.

## Finding

`PASS 5812`. The mass comparison, large-mask union bookkeeping, singular-sector treatment, action-decrease coloring, rank costs, tail split, and endpoint exponents are internally consistent. The proof’s uniformity is conditional on the cited analytic comparison and transfer inputs; the checker supplies only finite combinatorial and arithmetic certificates. The $m=0$ second-moment result remains correctly truncated, and no concrete finite algebraic or exponent defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
