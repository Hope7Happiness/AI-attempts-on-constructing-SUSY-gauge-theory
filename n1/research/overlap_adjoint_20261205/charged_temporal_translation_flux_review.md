# Independent review of the spatial link flux

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). I checked [the translation flux](charged_temporal_translation_flux.md), Git blob `db4c05158483f1f4e9c9788910d6592637c2053d`, with the forward time shift and the generator metric of the original mixed-ghost test.

**Endpoint and sign.** The coefficient of $W_{i4}(z)$ in $A_f-A_f\circ\tau^{-1}$ is $3[f(z)+f(z+\hat i)-f(z+\hat4)-f(z+\hat i+\hat4)]/4$. The antiperiodic shift permutes twelve-dimensional site blocks and multiplies a seam block by $-\mathbf1_{12}$, both of determinant one. The two static mass sums are invariant. At the endpoint, applying the site frame $x\mapsto U_4(x)$ to the forward-shifted field restores each original temporal link. On gauge-invariant $L$ the left side of (2) therefore integrates $uA_f[L(R_0U)-L(R_1U)]$. The derivative of $L(R_sU)$ pairs the actual left multiplier $\ell_e$ with the derivative of $L$, giving the stated minus sign. The joint current transforms equivariantly, so site Haar averaging extends (2) to every smooth $L$. This argument needs no Haar Jacobian for the endpoint map.

**Charged estimates.** In the stated metric the positive eigenangle is half the norm of the logarithm. The inequality $2\theta^2\le\pi^2(1-\cos\theta)$ gives
$$
 \Big(\sum_{e\ {\rm spatial\ links}}|\ell_e|\Big)^2
 \le (3V)\,2\pi^2 E .
$$
The absolute smearing costs at most $3\|f\|_\infty E/2$. Their product divided by $V^2$ is at most $(3\pi\sqrt6/2)\|f\|_\infty(E/V)^{3/2}$. Exponential Markov on the cited half-coupling bound and integration of the tail give the first claimed power. Subtracting the static time average gives zero total coefficient in each orientation. Under the positive four-row law the indicated concentration tail yields a root second moment of $A_{f-\bar f}/V$ bounded by $C_{g,h}\|f-\bar f\|_\infty\beta^{-81/80}$. Cauchy–Schwarz with the displayed length estimate and $\mathbb E_{g,h} E/V\le C_{g,h}/\beta$ gives $81/80+1/2=121/80$.

**Conditional identity.** A test depending only on the temporal links has zero spatial derivative. Equation (2) then implies
$$
 \int P_f(U)u(U)\prod_{e\ {\rm spatial\ links}}dU_e=0
$$
at each fixed set of temporal links. Indeed the left side is a continuous function of those links, and it pairs to zero with every smooth test of them. The argument uses the extension to all smooth tests established above.

The equation solved is the divergence on gauge space after pairing with the three masses. The bound is relative to their four-row normalization. A smooth local solution of the full global-ghost quantum master equation on the original measure requires additional identities.

Signed by OpenAI Codex, independent reviewer `source_review`.
