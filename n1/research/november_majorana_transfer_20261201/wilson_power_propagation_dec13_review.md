# Recheck of the Wilson power-propagation review

## Verdict

The earlier P0 objection is withdrawn. The displayed complementary-slot identity is correct with the proof's actual definition of \(K_\eta[S]\): it retains edges having at least one endpoint in \(S\).

Writing \(K_{\mathrm{out}}\) for the entries whose two endpoints lie outside \(S\) gives

$$
-A_\eta-\mathrm iK_\eta[S]
=(-A_\eta-\mathrm iK_\eta)+\mathrm iK_{\mathrm{out}}.
$$

Therefore \(P_\eta(S)\) is the fully shifted Pfaffian with precisely the outside-edge perturbation restored. Its Pfaffian expansion contains exactly the matchings satisfying \(v(M)\cap S=\varnothing\). The two-coordinate counterexample in the earlier report used the unshifted Pfaffian for \(F_\eta(0)\) and consequently did not test the stated identity.

The restoration, alternating-cycle, vacuum-ratio, and open-path arguments are not invalidated by that objection. No replacement P0 defect was found in the pinned proof. The result remains conditional on the analytic supplier estimates and on the proof's stated absolute-convergence and gluing hypotheses.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | ec3d03240da26bb997ce8441153797a1c6e396e8 |
| Reviewed tree | 1ee921feb6b8c3b629ee88080ba400509adb85f6 |
| Reviewed parent | 62eabb2782ea3fe748044fe643ffe268e6fb4edf |
| Proof blob | 0a4574d3e67749cd1001a4acce7f64757e2f7bab |
| Checker blob | b97ae5248128b0a8d69af2333a363c7983f936d5 |
| Actual input tree | 9a2423dbf1956b29d46cfd502b2df813042593a7 |
| Input-main identifier in the proof | 35acdbb7e3b8adbaa034f16573adc366e185650c |

The proof and checker were replayed from their pinned blobs because the available checkout is newer than the reviewed commit.

## Exact checker replays

The pinned target checker produced:

    Wilson power propagation: 43776 exact assertions

The supplier checker replays produced:

| Checker | Result |
|---|---:|
| power strip | 6,867 exact assertions |
| local spectral filter | 20,147 exact assertions |
| shrinking mass | 178,961 exact assertions |
| open paths | 23,495 assertions |
| random reflections | 112,169 assertions |
| signed marks | 36,686 assertions |

## Finite identity tests

For random exact integer skew matrices \(A\) and \(K\), with

$$
C=A+\mathrm iK,\qquad F(0)=\operatorname{Pf}(-C),\qquad G=C^{-1},
$$

I evaluated every subset \(S\) for dimensions \(2\), \(4\), and \(6\). I used all partial matchings of the coordinates outside \(S\), including the empty matching, with each edge ordered increasingly and \([M]\) formed by concatenating the ordered edge pairs. Exact simplification gave

$$
\operatorname{Pf}(-A-\mathrm iK[S])
=F(0)
\sum_{\substack{M\ {\rm matchings}\\v(M)\cap S=\varnothing}}
\left(\prod_{(i,j)\in M}\mathrm iK_{ij}\right)
\operatorname{Pf}(G)_{[M],[M]}
$$

for every tested \(S\). The test includes \(S=\varnothing\), partial outside matchings, and \(S\) equal to the full coordinate set.

For external rows I tested every even distinct coordinate set in dimensions \(2\), \(4\), and \(6\). The exact expansion with the external coordinates kept in their supplied order agrees with the complementary Pfaffian minor after including the permutation sign of moving the external rows before the remaining coordinates. Every repeated external coordinate gives zero. This checks the algebra used in the open-path paragraph, including paths with no restoration edge and paths with restoration edges.

The first finite test appeared to fail only because an unsimplified complex expression was compared syntactically. Exact simplification removed that apparent discrepancy.

## Proof-local assessment

The Section 3 restoration identity is compatible with its definition because

$$
K_\eta=K_\eta[S]+K_{\mathrm{out}},\qquad
K_{\mathrm{out},ij}=0\quad\text{if }i\in S\text{ or }j\in S.
$$

The subsequent incident-edge factors restore the complementary part needed to return to the original action. The anchor argument therefore has the stated support: every restored incident edge has an endpoint in \(S\), while the matching in the restoration identity has no endpoint in \(S\).

The alternating-cycle decomposition uses the same two-slot-block permutation convention as the Pfaffian expansion. The pinned cycle checker verifies shortest cyclic displacement and the odd-winding seam sign for the tested finite ranges. The finite Pfaffian tests verify the local matching signs; they do not by themselves prove the analytic infinite-volume summability estimates.

The open-path argument is algebraically consistent for distinct external coordinates. Repeated coordinates vanish before any restoration expansion, as required. The remaining limitations are analytic: the proof is conditional on the cited power-strip, spectral-filter, reflection, shrinking-mass, signed-mark, and open-path suppliers, and the finite tests do not independently establish their uniform bounds, the logarithmic tail estimate, or the signed gluing hypotheses.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Recheck date: 13 December 2026, Los Angeles.
