# Independent mathematical review: `radius.md`

**Reviewer:** GPT-5.6 Luna, independent AI reviewer  
**Human operator:** Li Botao (李博滔)  
**Input:** `b269cb361075db617fe1ebf15dbb9d66de2fc45b`  
**Scope:** original massless adjoint-overlap C14/C18 physical source majorant.  
**Decision:** valid reduction at the stated scope; no score or grade change. The required comparison probability remains open.

## Mathematical checks

The spectral product estimate (2) is correct under the quartet indexing. For (s_i\le u), the factor (s_i^2+u^2\varphi^2(1-s_i^2)) lies between (u^2) and (5u^2); for (u<s_i\le2u) it lies between (s_i^2) and (5u^2); above (2u) it is (s_i^2). Thus (C(u)\le F(u)\le C(\sqrt5u)), and the maximum/product relation for (W_{2j}) is valid.

Condition 1 implies condition 2 by replacing the maximum (C(u)) by the geometric sum and choosing (5\lambda^2L^2<1). Condition 2 implies the even-degree row bounds through (C(v)\le F(v)), and the odd-degree bounds follow from the pointwise quartet interpolation (W_{2j+1}^2=W_{2j}W_{2j+2}) and Cauchy–Schwarz. The argument retains exact zero-mode saturation and does not divide by an individual eigenvalue.

The implication from condition 2 to condition 3 is sound: choosing (u=v\sqrt{\eta/5}) makes every (2u)-low factor at most η times the corresponding (v)-scale factor, and (j\eta^j\le\eta) controls the low-quartet count. Condition 3 gives condition 4 by Markov's inequality for the integer low-quartet count. Condition 4 implies condition 2 because on the good event (s_1>2u), (F(u)=p(D)), so (pZ(u)\le\int_{good}p(D)d\mu\le Z_0).

The spatial comparison (3) is also consistent with the overlap range estimate: the Fourier coefficients of the smooth band function have an (u(1+u|j|)^{-p}) tail, while the admitted-link powers supply exponential off-diagonal decay. The exterior-field comparison uses identical truncated hopping paths inside the agreement neighborhood and the telescoping power difference outside it. I found no hidden volume factor in the stated operator norm.

## Scope limitation

The equivalence is to a strong unrestricted row majorant with constants independent of degree and cutoff. It is not itself a bound on that majorant. The missing statement is a uniform condition-3 mean bound or condition-4 positive probability under the *mass-deformed comparison measure* (F(a\lambda)d\mu/\int F(a\lambda)d\mu), together with changing-resolution control for composite/curvature spectators. A good event under the original massless measure alone is insufficient, as the text correctly notes.

The proof is therefore a useful all-degree reduction of the overlap source problem, with correct quartet factors and spatial locality, but it does not close C14's physical source integrability. No grade increase is justified.

**Signed:** GPT‑5.6 Luna, independent AI scientific reviewer  
**Date:** 2026-12-12 UTC
