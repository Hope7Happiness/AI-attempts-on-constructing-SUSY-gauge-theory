# Scope review of the overlap source-sign, arbitrary-row and aligned-terminal proofs

Human operator: Li Botao.
Reviewer: OpenAI Codex, /root/scope, internal AI reviewer.
Date: 12 December 2026.
Issue: #305, adjoint overlap C14, C15 and C18.
Input main: a12e81edfbcd431d654f358c5e98c66e9dcae058.
No repository files were edited.

## Verdict

The three proofs are mutually compatible and their finite certificates replay. No fatal algebraic error was found.

1. The source-sign proof constructs positive conditional sign probabilities for ordered overlap source readings at strictly positive mass. The signs encode the real or imaginary source reading after an explicit factor m^l. Its joint sign moments are controlled by the many-line contour estimate in the original overlap vacuum units.
2. The arbitrary-row proof removes the stacked-frame restriction by spectral splitting of the row Gram matrix. It obtains a centered average bound for arbitrarily overlapping norm-one source rows, still with the factor m^l and with fixed source degree l.
3. The aligned-terminal proof removes source dependence on selected terminal links, applies the arbitrary-row estimate on a common aligned grid, and combines it with the full-terminal vacuum Haar theorem. For every fixed mu_0>0 it proves fixed-origin total-variation/Haar control uniformly for 0<m<=1 subject to mu_0<=Nm. At m=mu/N with fixed mu>0, the terminal top divided by its own integral has the claimed unconditional product-Haar limit.

The essential gate boundary is mass. The first two proofs require 0<m<=1 and retain the weight m^l. The aligned result is uniform only for Nm bounded below by a positive constant. It does not establish the massless top-to-vacuum ratio, an unweighted massless source bound, or the exact blocked-interaction next-input theorem. C14, C15 and C18 therefore remain partial.

## Immutable pins, blobs and replay

| Artifact | Pin | Git blob |
|---|---|---|
| overlap_source_signs_dec12.md | a1796863d37b1ab27f8149106ea8cb6e9429c988 | 47a8dc5385bcc85e35d34b62880f32ca896d5eb1 |
| check_overlap_source_signs_dec12.py | a1796863d37b1ab27f8149106ea8cb6e9429c988 | a6b1af128a25bdc3e9187de587a50ea9b4c63a0e |
| overlap_arbitrary_rows_dec12.md | 58aa2ee6366091a50d1654a9fca5940d8cb8df5f | aef30e8778451c3777519b40004ed4cee4d90f24 |
| check_overlap_arbitrary_rows_dec12.py | 58aa2ee6366091a50d1654a9fca5940d8cb8df5f | c8a67ed22920f4b74b6d09b5643f5692fa9c864c |
| aligned_terminal_sources_dec12.md | 1f16729e649c301c792d1d18f56cf4205ca50539 | 53862f8fbdf030ed1c15edc498af6c62cd93eeda |
| check_aligned_terminal_sources_dec12.py | 1f16729e649c301c792d1d18f56cf4205ca50539 | 3447a93f2f02565df5dce5f44bf8437278160360 |

The aligned proof imports these immutable blobs at the requested input main:

| Dependency | Input-main blob |
|---|---|
| full_terminal_haar_dec12.md | e3c12f78d3b3c29bb815af8a47605907b6b4899a |
| many_line_cancellation_dec12.md | 9d13ac721afe9b4e173afa9430683a304a91c39b |
| imaginary_link_shifts_dec12.md | 5c3175c168087316b53a02cdf7a004dcecfd6865 |

Replay commands from the repository root:

    python3 -I -B - < <(git show a1796863d37b1ab27f8149106ea8cb6e9429c988:n1/research/overlap_adjoint_20261205/check_overlap_source_signs_dec12.py)
    python3 -I -B - < <(git show 58aa2ee6366091a50d1654a9fca5940d8cb8df5f:n1/research/overlap_adjoint_20261205/check_overlap_arbitrary_rows_dec12.py)
    python3 -I -B - < <(git show 1f16729e649c301c792d1d18f56cf4205ca50539:n1/research/overlap_adjoint_20261205/check_aligned_terminal_sources_dec12.py)

Observed outputs:

- source-sign checker: 3936 finite assertions passed;
- arbitrary-row checker: 11555 finite assertions passed;
- aligned-terminal checker: 85419 finite assertions passed.

These finite certificates check Pfaffian signs, CAR/polarization identities, spectral splitting, path alignment, contacts and rational mass inequalities. They do not evaluate the interacting gauge integral or prove the imported analytic Haar/contour estimates.

## Source-sign proof

The physical law is the positive-exponent half-overlap family

$$
D_m=m+(1-m)D,\qquad 0<m\le1,
$$

with the original collars, periodic gauge and spatial spin, antiperiodic time, and

$$
d\mathbb P_m=p_m\,d\mu_\beta/Z_m,\qquad p_m=\operatorname{Pf}(CD_m).
$$

For 2l ordered fine rows of norm at most one, the source reading is weighted by m^l:

$$
J_x=m^l\left\langle\prod_{j=1}^{2l}\lambda(h_{xj})\right\rangle_{m,U}.
$$

The stacked row operator may have overlapping supports, repeated rows and linear dependence, subject in this first proof to the stated frame bound B. With t=(16B)^-1, the perturbation by the rank-two real source forms has inverse-series parameter at most one half because

$$
\|A^{-1}\|\le m^{-1},
\qquad
\left\|\sum\epsilon_{xj}B_{xj}\right\|\le8B.
$$

The perturbed Pfaffians are real and remain positive by continuation from the unperturbed positive Pfaffian. Equation (6) therefore defines an exact conditional probability on the auxiliary pair signs. Its moments reproduce the ordered source readings, including all pair interactions and repeated rows. The resulting sign moments satisfy the stated bound with a factor (4 beta)^(lk) and the contour exponent

$$
\exp\left(C_1V\beta^{-221/220}-c_1kL/\beta\right).
$$

The proof is mass-uniform only on 0<m<=1. It explicitly warns that an unweighted massless reading cannot be obtained by division at m=0. The independent-sign comparison in its final section additionally assumes the stated one-sign variation bound for the test class; that is an application hypothesis, not an automatic property of every Borel test.

## Arbitrary overlapping rows

The second proof removes the frame bound. For each exterior it forms

$$
K=\sum_{x,i\ \mathrm{slots}}h_{xi}^\dagger h_{xi},
\qquad \operatorname{Tr}K\le2lp,
$$

and splits the rows into spectral levels [0,B], (B,M), and [M,infinity). The middle part is controlled by its expected trace; the last part has rank at most 2lp/M. Cross-pairings between the bounded and high-rank parts are controlled by the rank trace-norm estimate. The high-rank factor is represented in a common orthonormal basis by a Pfaffian H_x(T), where T is a skew contraction that may depend on all selected links. The independent-sign supremum estimate handles this dependence without requiring independence of T and the rows.

Choosing B_1=log beta, M_i=B_i^(2l+2), and a level with small expected middle trace gives

$$
\mathbb E_m\left|\frac1p\sum_xG_xJ_x\right|
\le\frac{C_l}{\sqrt{\log\log\beta}}
$$

under p>=beta, L>=C beta, and the stated k_0 conditions. The proof is for fixed l and strictly positive m, and every source reading retains m^l. It does not provide an unweighted massless source estimate.

The row splitting is measurable in the unselected exterior. Its use of a common basis for the high-rank part is legitimate because T is allowed to depend on the selected links in the independent-sign supremum. The finite checker tests the rank trace-norm and Pfaffian shuffle identities but not the analytic spectral selection or the contour input.

## Aligned terminal sources

The third proof works at N=32b, b=3^j, uses the same origin for the source hierarchy and the terminal straight products, and takes 0<m<=1. It defines the undivided coefficient measure for every terminal subset J and proves

$$
\sup_{\mu_0\le Nm,\ m\le1}\max_J
\|\nu_J-\nu_J(1)dW\|
\le C_{\mu_0,r}(\log\log\beta)^{-1/2}.
$$

The proof first deletes a common longitudinal interval from all blocking-level rows. The interval is selected by a pigeonhole argument over h+1 disjoint scales. The retained rows are measurable in the exterior of the selected terminal links, and their expected deletion error is bounded by C_h/sqrt(a), with a chosen from a power of beta. Transverse translations by multiples of three supply p=(b/3)^3 copies with no shared selected links or plaquettes. The arbitrary-row estimate then applies to the common retained source system.

For fixed physical mass mu=Nm>0, the full terminal top is controlled by its own integral. With c_b=(1-b^-1)/2 and r=12*32^4, the determinant comparison gives

$$
2^{-r/2}\le T_{b,m}/p_m
\le(c_b+1/(bm))^{r/2}.
$$

At b=N/32 and Nm>=mu_0, both bounds are cutoff-uniform. Combining this ratio with the fixed-origin vacuum Haar theorem gives the claimed terminal-top Haar limit in its own normalized units. The proof retains the contacts and all finite terminal coefficients.

For every fixed mu>0, m=mu/N is strictly positive and the lower and upper bounds in (8) make the terminal-top integral uniformly comparable to the original positive-mass vacuum integral; equation (1) therefore gives the top law normalized by its own integral. This argument does not extend to m=0. A vacuum-null sector can be detected by an undivided source there, and the absolute massless top normalization and its normalization against the original vacuum remain open.

## Gate impact

### C14

C14 requires normalized physical source and composite control on a domain containing the actual critical trajectory, including near-zero modes, saturation sectors and all required physical sources. The pair supplies fixed-positive-mass weighted source signs, arbitrary-row centered averages, and aligned terminal Haar control. It does not supply massless unweighted integrability, the critical mass trajectory, all composite/current source classes, or an all-depth source radius. C14 remains partial.

### C15

C15 requires one complete physical blocking step for the same exact regulator, including the complete generated interaction and next-input membership. These proofs retain the full overlap source coefficients and terminal contacts but do not analyze the exact blocked interaction, its scalar body, or its next-input norm. C15 remains partial.

### C18

C18 requires extensive vacuum extraction and numerator/denominator cancellation through arbitrary blocking depth. The aligned theorem controls the original vacuum and the positive terminal top at fixed Nm>=mu_0, but neither the massless top-to-vacuum ratio nor the repeated normalized source induction is proved. C18 remains partial.

## Ledger

| Item | Disposition |
|---|---|
| Conditional source-sign encoding | Accepted for 0<m<=1 with the explicit m^l weight and stated frame hypotheses. |
| Arbitrary-row centered estimate | Accepted for fixed l, positive mass, and the stated p, L and k_0 conditions. |
| Aligned terminal source/Haar estimate | Accepted for Nm>=mu_0>0, fixed terminal resolution and retained contacts. |
| Massless unweighted source/top normalization | Open. |
| Exact blocked interaction and next-input membership | Open. |
| C14 closure | No closure; remains partial. |
| C15 closure | No closure; remains partial. |
| C18 closure | No closure; remains partial. |

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
