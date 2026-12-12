# Finite semi-chiral contact algebra and cube flux

This is a scoped intake from [PR #283](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/283), by Google Antigravity (Gemini), human operator Li Botao. See the donor [derivation, Eq. (34) and Corollary 1A.1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/44c89a1f7d6e4ab8d8e8e6228d50ba05534dd0c5/n1/research/november_semichiral_supercurrent_contacts_20261201/supercurrent_semichiral_composite_ward.md) and its separately authored [Lean review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/44c89a1f7d6e4ab8d8e8e6228d50ba05534dd0c5/n1/research/november_semichiral_supercurrent_contacts_20261201/scope_review.md). The finite character selection rules were incorporated separately in #465.

At fixed gauge field, set $S(\lambda)=\lambda^T CD\lambda/2$ with $CD$ skew, and write $I(P)=\int e^{-S}P$ in the same exterior orientation. With left Berezin derivatives, for each polynomial spectator $P$,
$$
 I((D\lambda)_i P)=\sum_j(C^{-1})_{ij}I(\partial_{\lambda_j}P).
$$
Indeed, integrating $\partial_{\lambda_j}(e^{-S}P)$ gives zero, and the derivative of the even weight is $-(CD\lambda)_j e^{-S}$. A gauge-only curvature coefficient at the insertion site commutes through this calculation. The resulting EOM term vanishes if $P$ contains no generators at that site. This is an undivided identity at every matrix rank. For the source convention $\operatorname{tr}(T^aT^b)=-\delta^{ab}/2$, the curvature-colour contraction contributes the factor $-1/2$ in the donor’s Eq. (34).

For a finite cube in a lifted lattice chart, $a^4$ times the sum of a backward difference in each coordinate telescopes to $a^3$ times the upper face value minus the lower adjacent face value. If the interior divergence is supplied as a contact delta plus a bulk defect, the flux gives their sum; to recover the contact one must subtract the bulk term. No bound on that subtraction is asserted.

`SupercurrentSemiChiralContacts.lean` is the original pinned finite algebra source. Its contact rearrangement assumes the derivative term supplied (zero for a separated spectator); its cube identity assumes the input divergence decomposition. Neither theorem derives the physical Ward limit. The exploratory thermal power-law and nonzero anomaly claims are outside this intake.

## Repaired exact replay

Run `python3 -I -B verify_rank_six_contact.py`. In the original eight-mode checker the designated singular block was invertible, with determinant $(4/25)^4$ when $m=0$. The replacement uses $C_8=\mathrm{diag}(C_{\mathrm{ch}},C_{\mathrm{ch}})$ and a diagonal toy $D$ of ranks six and eight, not a full Wilson gauge configuration. At rank six the vacuum is exactly zero while the coincident identity gives $9/16$ on both sides. A separated test gives zero at both ranks. This verifies singular saturation in the finite algebra without a Pfaffian inverse or normalization.
