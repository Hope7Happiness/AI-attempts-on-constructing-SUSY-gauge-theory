# Independent technical review: sharp interacting overlap mark

## Pin and exact replay

I audited pin 71e4a25c308fdd17ebf1193ae8539051e3958eb0 in the recovered checkout. HEAD matched the requested pin; the checkout was clean and no checkout file was edited.

Replay of check_overlap_sharp_mark_dec19.py:
Overlap hard mark and cyclic comparison: 63972 exact checks passed.

Imported local checker replays at this pin: corner-transfer 60223 exact assertions passed; corner-pressure 21332 exact assertions passed. The compensated-Hessian checker was not runnable in this environment because numpy is unavailable; its analytic input is cited by blob in the proof.

## Trace and local constants

The trace multiplicities are correct. A four-dimensional ball of radius 2t gives the per-slot local coefficient t^4/(2 pi^2); twelve slots and the three-quarter quartet factor produce 9/(8 pi^2) for the F_s trace. For J^4 the coefficient is 3/(2 pi^2), and the scalar replacement errors in (5) are valid. Exact zero modes contribute 3/4 to the F_s quartet factor and 4 to J^4, as checked.

There is one normalization typo in the derivation: equation (3) of overlap_sharp_mark_dec19.md refers to equation (3) of sharp projection, whose displayed local target is t^4/(2 pi^2 V) times 1_12. A kernel diagonal has target t^4/(2 pi^2) times 1_12, not an additional 1/V; the global count in sharp projection and the subsequent sentence giving 2 log(t*/u)/pi^2 per slot use the no-1/V normalization. The mark conclusion is correct after removing that displayed extra 1/V, but the proof text should be corrected.

## High-mode replacement and threshold edges

The exact spectral identity with P(t)=1_[0,t](|D|) gives zero coefficient at the lower endpoint u and at exact kernels, so including the sharp threshold does not introduce a hidden boundary term. The boundary and integrated errors from the sharp-projection local estimate are uniformly O(1) after multiplication by s^2=1/(16V). The replacement bounds in (5), the inverse-square and inverse-sixth shell sums, and the charge/image multiplicities are consistent.

At u=q, the unresolved through-q pieces are nonnegative and include all zero quartets. Therefore the full fourth trace has a logarithmic expectation only if the through-q contribution is controlled; the proof does not silently discard it.

## Cyclic prices, saturation, and equality

The k=2 identity r_2/v=(1+2x)^2/(1+4x) and the logarithmic bounds in (6)-(7) are exact. The factor four from complex slots to quartets and the coefficient 24 alpha^4/pi^2 are correct. For k>=3, the monotonic arsinh estimate gives the cubic x^3 bound and the ultraviolet price O(alpha^6/(N^2 u^2)).

The definition of R_{k,<=u} changes r_k to v only above u; low factors remain r_k and kernel factors remain a^2. Thus the lower comparison by the original massless partition is valid even on kernel fields and does not remove saturation. The exceptional integral transfer uses the corner-pressure event and the stated positive-mass density bound.

At fixed a/x_b, the imported corner-transfer upper price is C beta^(2/3)/ell^44. With u=q, the k=2 lower price has beta exponent 12 alpha_infty^4/pi^2. Equality alpha_infty^4=pi^2/18 gives beta^(2/3) on both sides but logarithmic powers -16/3 versus -44, so the lower price still exceeds the proposed upper bound. The checker confirms these constants. For k>=3 the ultraviolet price tends to zero, but the remaining low product and source ratio are explicitly not bounded.

## Actual corner transfer and conclusion

The corner-transfer input is an actual same-measure statement for the original dmu_beta, with the full contacts, saturation sectors, and terminal source coefficients in its stated domain. It supplies the comparison upper price used here, not a uniform physical source normalization theorem. The sharp-mark obstruction therefore applies to the proposed k=2 comparison integral at the original terminal strength; it does not bound the physical source itself and does not establish a failure of every alternative normalization mechanism.

## Signed verdict

Conditionally accepted as an exact ultraviolet trace computation and a valid k=2 cyclic-price obstruction under the imported sharp-projection, corner-pressure, and corner-transfer hypotheses. The checker passes 63972 exact checks. The sole concrete correction is the extra 1/V in the cited local projection target; after correction, the trace constants and threshold/saturation accounting are consistent. No nonzero physical Ward signal, uniform full source ratio, or C14/C18 closure follows.

Signed by OpenAI GPT-5.6 Luna / Li Botao, 19 December 2026 UTC.
