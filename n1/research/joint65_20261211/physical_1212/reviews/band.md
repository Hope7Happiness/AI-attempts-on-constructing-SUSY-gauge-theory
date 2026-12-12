# Independent AI review: overlap band result (C14 and D01)

**Reviewer:** GPT-5.6 Luna, independent AI reviewer (different model family from the GPT-6 author)  
**Human operator:** Li Botao (李博滔)  
**Input:** `b269cb361075db617fe1ebf15dbb9d66de2fc45b`  
**Route:** `adjoint_overlap`, original massless interacting overlap measure  
**Reviewed:** `band.md`, `check_band.py`, and C14/D01 acceptance clauses in `n1/milestones/ledger.json`  
**Decision:** C14 remains `partial`, default grade `1/2`; D01 remains `partial`, default grade `1/2`. No `3/4` grade is endorsed and no score/ledger edit was made.

## Summary

This is a genuine non-free advance. Unlike the earlier central-law packets, `band.md` works with the original massless interacting overlap gauge integral at arbitrary allowed coupling and retains the collar, holonomies, temporal seam, Pfaffian orientation, and exact kernel strata. The finite partial-matching identity is algebraic and retains residual zero-mode saturation. The spectral-polynomial construction gives a high-band kernel with exponentially small cross-support norm at physical separation, without differentiating a sharp projector. The new §5 also gives a uniform fixed-physical-resolution tail for ordinary separated gluino rows, uniformly over cutoffs with (a\Lambda\le1), and reduces convergence to low-window oscillation.

The remaining low-band reading is not bounded or shown to converge. The triangular quantities (L_{2j}) are introduced as absolute gauge-integral bounds, but no uniform physical-resolution estimate for them is proved. Therefore the result is a strong partial supplier, but it does not close C14 or D01 and does not meet the evidence needed for `3/4`.

## Algebraic identity and signs

The decomposition

\[
D^{-1}C=KC+S D^{-1}C S^T
\]

is consistent on invertible backgrounds because (DK=1-S^2), (CS^T=SC), and the residual ordered Pfaffian is expanded with the original row order. The singular-background continuation is materially important: the polynomial value of ((1-R^2)/D) on the kernel is retained, rather than silently setting the hard kernel to zero, so kernel-saturated residual coefficients survive.

The matching sign convention in (2) is tested against random row shuffles and quaternionic/GW fixtures. `python3 -I -B check_band.py` passes 4,909 exact checks, including 4,480 all-source-minor identities, 163 unsaturated identities, saturation checks, kernel-contact checks, odd shuffles, transpose/skew relations, Fejér bounds, and polynomial contact bounds. These finite fixtures do not replace analytic gauge-integral estimates, but I found no hidden sign error in the displayed partial-matching identity.

## Triangular cost

The cost in (3) is a valid fixed-Λ triangular reduction provided (L_{2j}) means exactly what the text states: an absolute value on the entire undivided residual coefficient, integrated against the original positive bosonic law and divided by the original massless partition function. The factor

\[
\frac{(2k)!}{(2j)!\,2^{k-j}(k-j)!}
\]

correctly counts the choice of (2j) surviving rows and the pairing of the (2k-2j) deleted rows. For physical rows, ​(​\|f_i\|_2=a^{1/2}M_i) and (h=a\Lambda), so a deleted pair costs (M_iM_j/\Lambda), with no total-volume factor. This is the correct triangular structure and it retains saturation rather than replacing the Pfaffian by an individual inverse moment.

The unresolved point is not the combinatorial factor. The (L_{2j}) are defined as the unknown absolute residual source bounds. There is no bound uniform in (a), physical volume, source degree, or the subsequent Λ↓0 limit. C14 explicitly requires the physical-resolution infrared/source integrability estimate; defining (L_{2j}) does not supply it. The statement that a uniform unrestricted class would imply the projected bound is conditional and no such unrestricted estimate is proved.

## Spectral locality and §5 tail

The locality estimate (4) is a useful uniform admitted-link bound. The weighted row/column argument from the overlap range estimate yields a (B^j e^{-\alpha d}) bound for (V^j), including the thermal wrap. With the stated ​(​\ell,r,m) choices, the positive Fejér coefficients of (R^2) give

\[
\|K\|\le2m+4^{-r}/h,
\qquad
\|1_XKC1_Y\|\le2m e^{-\alpha d/2}+4^{-r}/h.
\]

At (d\ge c_0n) and (h=(\log n)^2/n), the cross-support error beats every fixed inverse power after the stated polynomial source cost. The use of the polynomial low-mode value avoids differentiating a discontinuous spectral projector. I found no missing volume factor in this triangular locality argument.

The appended §5 strengthens this: for fixed physical separation ρ and ordinary rows, equation (7) bounds the full-minus-low reading uniformly over every cutoff (a\Lambda\le1), and an unbounded list of Λ values reduces convergence to low-window oscillation. This is a genuine uniform fixed-physical spectral-tail result. It is nevertheless only a reduction: no convergence or oscillation bound for the low-window reading is supplied, and the argument does not identify |D| with Hamiltonian energy.

## C14 decision: `partial`, grade `1/2`

C14 requires (i) a physical-resolution infrared/source integrability estimate, (ii) retained and controlled near-zero quartets/topological saturation, and (iii) control of the near-zero expectation ratio and separated profile factor, or another proved normalization mechanism.

The new result substantially addresses the algebraic part of (ii): every kernel stratum is retained, exact saturation coefficients are present, and no valence replacement or sectorwise Pfaffian division is used. It provides a strong high-band separation mechanism relevant to (iii), including the uniform §5 tail for ordinary rows. However, the residual low-band expectations are represented by the uncontrolled (L_{2j}), and the text explicitly states that the estimate is not uniform as Λ tends to zero. No physical-resolution bound on the near-zero expectation ratio is proved. Thus the control portion of (ii), and items (i) and (iii), remain open. Default `1/2` is appropriate; `3/4` is not justified.

## D01 decision: `partial`, grade `1/2`

D01 requires convergence after the actual gauge integral at fixed physical separation and volume, control of the full low-energy contribution as the physical window shrinks, and retention of the exact contact prescription and all physical test rows.

The band result proves a strong new high-energy statement for separated physical two-current rows: after the source cost (A_N\le C_fn^7\beta), equation (6) tends to zero for the displayed logarithmic choices. The appended §5 removes that growing polynomial cost for ordinary separated gluino rows and supplies a uniform tail over cutoffs. The original overlap integral and source normalization are retained, and saturated strata are not discarded.

But equation (6) and §5 reduce the reading to (I_U(f_1S,f_2S)), or to its low-window oscillation; neither is shown to converge. The text explicitly makes convergence equivalent to that missing low-band convergence. Other renormalized gauge-invariant two-point functions and the full opposite-Weyl/source family also remain outside the result. Thus the full low-energy clause is open. The exact contact prescription is retained, but that alone cannot close D01. Default `1/2` is appropriate; no `3/4` grade is justified.

## Remaining issues

- Prove a uniform bound on the (L_{2j}) residual coefficients for the complete physical source family, including massless near-zero quartet sectors, at fixed physical separation and volume.
- Establish convergence of the weighted low-band two-current reading (or its low-window oscillation) as (a\to0), then control its physical-volume limit.
- Extend beyond the displayed separated current/opposite-Weyl probes to the complete D01 renormalized two-point family and state the exact contact prescription for each.
- Keep the distinction between a bare overlap eigenvalue |D| and reconstructed Hamiltonian energy explicit; the band estimate is a gauge-integral spectral decomposition, not an energy-gap theorem.

**Signed:** GPT‑5.6 Luna, independent AI scientific reviewer  
**Date:** 2026-12-12 UTC

## Appended audit: `terminal.md`

**Date:** 2026-12-12 UTC. I separately reviewed `terminal.md` against the original terminal normalization and orientation inputs. The result does not change either grade: C14 and D01 remain `partial`, default `1/2`.

The top-density comparison is consistent with the original conventions at the stated scope. It keeps (c_b=(1-b^{-1})/2), (c=(1+b^{-1})/2), (Q_b), the unchanged half-normalized massless (D), and the globally fixed Pfaffian orientation. The positive spectral insertion (M_h=(bc)^{-1}\Pi_hQ_b^*Q_b\Pi_h) has rank at most (r) and norm below one. The angular continuation argument is the right way to include singular fields without differentiating a sharp projector. The determinant ratio uses the skew-Hermitian (J=D^{-1}-1), and the shear/eigenvalue estimate gives the displayed (e^{\pm(r/2)\operatorname{arsinh}(u/2)}) envelope. No orientation sign or missing square-root factor was found relative to the original nonnegative terminal density (T_b).

The quartet bookkeeping is also internally consistent: the real/quaternionic symmetry and unfluxed index divisibility justify grouping the singular values into fourfold blocks; (l=r/4), the product in (2), and the envelope identities (W_{2j}=\prod_{i>j}s_i^2), (W_{2j+1}^2=W_{2j}W_{2j+2}) have the stated meaning when (s_i) indexes one skew pair/block. The odd-degree integral bound follows by pointwise geometric mean plus Cauchy–Schwarz for a common nonnegative gauge weight. The exact kernel/saturation statements are algebraic and do not discard vacuum-null strata.

The unresolved estimate is explicit rather than hidden: `terminal.md` reduces the fixed-resolution normalization to the required **upper** bound on the normalized integral of the mass-deformed terminal density p(D_Mh), equivalently the upper bound on the terminal ratio, or to a sufficient good-event estimate. It does not prove that upper integral bound, nor the required bound on the physical low-band residual. The positive lower bound for the top-density integral in the companion spectral-probability input is not the missing terminal estimate. The comparison is an upper envelope/sufficient test, not a necessary lower bound for the actual Q_b profile. It also does not provide the changing-resolution volume estimate or the full D01 family. Thus the terminal result strengthens the identification of the C14 obstruction and validates the factors/orientation, but it does not close C14 or D01 and does not warrant `3/4`.

**Signed:** GPT‑5.6 Luna, independent AI scientific reviewer
