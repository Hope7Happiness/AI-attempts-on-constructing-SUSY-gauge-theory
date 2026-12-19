# Review: `overlap_cut_marks_dec19.md`

Reviewed source at immutable commit
`6c27e4ebb0e6d191a68250d6378b237fef545adb` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_marks_dec19.md`.
Concurrent main recorded by the note:
`73bc7bf50b21594b9e4f64d5e72087545ee82960`.

## Verdict

The compulsory quadratic mark, compensated fourth-trace comparison,
threshold hierarchy, root-average construction, and physical-action
scope are algebraically consistent under the cited untwisted-quartet,
collar, and action-tail hypotheses. The note correctly identifies that
the original polylogarithmic mean proposed in #657 cannot hold. The
corrected mark supplies only a logarithmic lower obstruction; the needed
upper estimate at `u=O(1/N)` remains open.

## Coefficients and signs

Writing `A=H_0=V_pol S`, `||S||<=7`, the four directional Wilson shifts
give `||A-A^dagger||_HS^2=96V`. Since
`A-A^dagger=(V_pol-1)S-S(V_pol^dagger-1)`, the bound
`||A-A^dagger||_HS^2 <= 28^2 ||1-D||_HS^2` is valid. The overlap circle
gives

\[
\|1-D\|_{\mathrm{HS}}^2
=4\sum_{i\ \mathrm{quartets}}(1-v_i),
\]

with all complex multiplicities, so
`sum(1-v_i)>=3V/98`. Since the denominator of `r_i(m)` is at most one,
`L(m)>=3Vm^2/98`, and at `m_N=1/(2N)` this is `3N^2/392`.

For `j_i=(1+4N^2v_i)^{-1}` the exact difference is

\[
j_i-r_i=\frac{4N^2v_i^2}
 {(1+4N^2v_i)(1-v_i+4N^2v_i)}\le\frac1{4N^2}.
\]

The identity `r_i(2m)=4r_i/(1+3r_i)` yields
`L(m)-L(2m)/4=sum 3r_i^2/(1+3r_i)`. Together with
`Tr J^4=4 sum j_i^2`, the additive `sqrt(3)/2` in (3) correctly absorbs
the `3V` coordinatewise errors.

## Spectral count and thresholds

The action event `sum_f E_f<=UV/beta` has complement exponentially small
by the cited action-tail estimate. The root/path frame bound and the
covariant Dirichlet trial columns give quadratic form
`C(l^{-2}+Ul^2/beta)`. Taking `l=ceil(C_1/u)` is valid throughout
`C_0 beta^{-1/4}<=u<=1` after choosing `C_0` sufficiently larger than
`C_1`, so `l^4<=beta`; the cubes fit for large `N`. Min--max then gives
`cVu^4` slots below `C_1/l`, while the cited localized count gives the
upper `CVu^4` bound. The thresholds are mesoscopic and do not reach the
needed `u=O(1/N)` upper estimate.

The path estimate counts each swept face with the stated `O(l)`
interchanges, averages over roots without changing Haar measure, and
handles reversed sweeps through the same unoriented faces. The quartet
and untwisted hypotheses are explicitly retained.

## Integrated mark and physical scope

With `t=2Nu`, the fourth-trace integral of the lower count has integrand
`t^5/(1+t^2)^3`; on the stated range it gives
`c(1/4 log beta-log C_0)`. The upper count is only `O(1+log beta)` on
that range. The vacuum event probability is at least `1-e^{-2V}` by the
action tail, and the fixed-rank terminal law loses at most
`C_r e^{-2V}` using the terminal upper/lower comparison. No saturated
source sector is discarded. The conclusion is a lower obstruction for
the corrected mark, not the required source upper bound or a continuum
claim.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
