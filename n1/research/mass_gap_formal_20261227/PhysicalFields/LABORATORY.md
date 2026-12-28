# Short-distance data on physical rays

[Statement](README.md) · [Currents](CURRENTS.md) · [Measurement conventions](MEASUREMENT.md) · [Reproduction](REPLAY.md)

[`gap_from_laboratory`](LocalBounds/LaboratoryGap.lean#L25) gives the same spectral conclusion as [`gap_from_sampled_currents`](LocalBounds/SampledGap.lean#L23). The two proofs use different short-distance inputs. The laboratory route lets the angular space and finite part depend on the spatial direction. It needs only a vanishing error at each fixed low-energy cut for the scalar product. It still needs a restored radial word at **every** positive cut.

## What must be fixed together

In [`laboratoryLines`](LocalBounds/LaboratoryLines.lean#L35), fix a unit spatial direction $w$. Choose one angular expansion, dotted decomposition, separating tests, unit gradient $K$, finite part and restoration power for $N$. Keep those choices for all allowed spinors $z$ over $w$. The [high components](LocalBounds/SlotHigh.lean#L91) come from covariant dotted tensor images of the nonzero components of $K.v$. The [statistics condition](LocalBounds/CenterGrade.lean#L32) concerns the compact test action. [A sufficient condition](LocalBounds/CenterGrade.lean#L74) identifies the central spin action with grading on the common domain.

For each orthogonal frame, [`laboratoryExpansion`](LocalBounds/LaboratoryExpansion.lean#L53) uses the same measured labels and time-line sites. It asks for a collision descent, angular motion, a compatible rotation shell, field and axis identifications, angular symmetry and a Wilson word for $M$. The collision unit is the sampled unit and the scalar is $v^2$. A different radial restoration power for $M$ is allowed. These witnesses are fixed before the energy cut and logarithmic distance vary.

## How to check a proposed expansion

The sites are at $\pm \exp(-t)w/2$. The scalar used in a full product includes the vacuum term $v\,1$. The three tests below have different quantifiers.

| Term | Cuts | Required comparison | Use in the proof |
| --- | --- | --- | --- |
| $U$ | Each fixed $0<e\le 1$ | The operator norm of the difference between the inward product and the readout of its local expansion tends to zero as $t\to\infty$. | [The finite part](LocalBounds/RayLimit.lean#L21) identifies the initial value at that cut. The convergence rate can depend on $e$. |
| $N$ | $0<e\le 1$ | At each $t\ge 0$, match the time-window limits on two basis spinors to the restored gradient field. | [Linearity before taking limits](LocalBounds/OffsetBasis.lean#L69) and [uniqueness of the limit](LocalBounds/OffsetLimit.lean) give the value for each requested spinor. The two basis spinors need not be orthogonal to $w$. |
| $M$ | All $e>0$ | At each $t\ge 0$, the restored Wilson field equals the actual inward product. | [Localization](LocalBounds/SplitLocal.lean#L43) uses all positive cuts to approximate the integrated even term. Matching only low cuts would leave this step open. |

[Restoration](LocalBounds/RestoreBand.lean#L53) multiplies on both sides by $(1+H)^m P_e$ and costs at most $(1+e)^{2m}$. The order comes from the corresponding word. [The collision calculation](LocalBounds/SplitCollision.lean) combines the point, angular and radial terms after applying the respective maps. [The physical segment identity](LocalBounds/SplitStart.lean) then fixes the starting value. The even output is the measured sum of the point and angular primitives plus the restored radial integral. The odd output reads the higher part of the dotted decomposition.

[The choice lemma](LocalBounds/LaboratoryLines.lean#L62) fixes one gradient per $w$ and one pair of outputs per $(z,w)$. [The estimates](LocalBounds/LaboratoryBounds.lean#L49) and [the two probe lists](LocalBounds/LaboratoryFinish.lean) use those same functions, including at repeated frames. [The stress argument](LocalBounds/LaboratoryMetric.lean#L37) uses the measured tensor with its metric correction. [The more general entry](LocalBounds/CurrentLaboratory.lean#L25) permits extra generators with explicit compact variation and rotation laws.

## Relation to the spin-multiplet argument

[PR 1153](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1153) motivates the fixed-cut error condition, the two basis directions and independent restoration powers. The proof here uses the archived imports in [the replay](REPLAY.md). Applying it to that construction still requires identifying the compact tests, common domain, labels, coordinate and sign conventions, ordered products, and restored Wilson fields. The fixed-cut error condition alone gives no exact common-space identity for $U$.

The implication retains the continuum field hypotheses, the spin and charge laws, ordinary Ward normalization, a nonzero vacuum value and the microscopic expansion data. Neither realization in a specific model nor a change to the completion status follows from the kernel check.
