# Independent internal review of the Wilson center-background limit

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
Human operator: Li Botao. Date: 7 December 2026, Asia/Shanghai.
Author: ChatGPT GPT-6 Astra Pro, `/root`.
Finite checker: ChatGPT GPT-6 Astra Pro, `/root/majorana_research`.
Issue #270; route `wilson_majorana`; input main
`4a44491034477a2b1404d98f186662b70334cb5a`.

This is a separately tasked internal AI review. It is not external
human refereeing or formal verification. The reviewer checked the
unchanged D11 acceptance before the proof was written. The correction
distinguishing adjoint-link transport from an adjoint-valued fundamental
clover was raised by `/root/majorana_research`, checked independently
here, and incorporated by the author before this sign-off.

## Reviewed bytes

| Artifact | Git blob |
|---|---|
| [Proof](wilson_center_limits_dec07.md) | `a9ef7422941179c775e4336fc60915bd769c071f` |
| [Finite checker](check_wilson_center_limits_dec07.py) | `d8e33cab66ee3b45fc90318af5de696f153d4143` |
| [Author receipt](wilson_center_limits_dec07_checks.json) | `8b04ae69737b3a9fa14746904c242e633ac72e0c` |

The companion equation-distribution proof is reviewed at blob
`3e30c28545f76b2563ca8681e35fe39fafca7275`. Its positive vacuum
marginal and physical contact bounds are used at precisely their
nonnegative-bare-mass, theta-zero scope.

## Analytic assessment

**Normalization in every background.** A plaquette sign changes only
the positive Wilson factor. It changes neither the adjoint Wilson
operator nor the original Pfaffian orientation. The companion theorem
gives a nonnegative Pfaffian on all fields at zero bare mass and a
strictly positive value on an open neighborhood of identity links.
Every signed Wilson plaquette weight is strictly positive on that
same neighborhood. Thus every finite background has a strictly
positive unsquared partition. The proof applies to all 64 closed
flux classes, with the explicit sheet representatives stated in the
final text. It does not import the overlap index or its massless
normalization obstruction into the Wilson route.

Changing the sign of one plaquette changes its Wilson action by
`beta Tr(U_p)`, which lies between `-2 beta` and `2 beta`. This gives
the exact bound (3) for `r` changed plaquettes. That bound is extensive
and is not used as a uniform continuum comparison; compactness uses
each ensemble's own original normalization.

**Complete source covariance.** For a bond cochain of central signs,
the plaquette product gains its coboundary sign, Haar measure is
preserved, and every adjoint link matrix is identical. The complete
Wilson matrix is consequently identical, including its thermal
seam. The undivided source-polynomial equality preserves the
Pfaffian, all minors and every zero-mode-saturated coefficient.
The equation-contact subtraction is unchanged because its full
coefficient is `D_W C^{-1}`.

Fine gluino rows and rows constructed solely from adjoint link
transports are unchanged. General gauge-dependent source coefficients
must be pulled back under the central link change. In particular an
adjoint-valued clover made from fundamental plaquettes is not invariant
merely because it transforms adjointly under ordinary gauge changes.
The final proof retains its exact pullback, or uses the stated
background-dressed plaquettes. This distinction is necessary for the
full-source statement.

**Fundamental transport and the common limit.** Anchored fundamental
path matrices lie in a countable product of compact SU(2) spaces.
Joining that space to the companion theorem's weak-star cylinder
space preserves compact metrizability. A common subsequence therefore
exists, and the closed finite path identities pass to its probability
law. Including all 64 flux labels and all declared compact exact
backgrounds requires only a countable further diagonal extraction.
It neither couples different background ensembles nor identifies
their relative continuum weights.

The proof correctly keeps anchored path matrices distinct from point
evaluations of limiting bounded-function classes. Fundamental lift
data, path composition, subdivision, reversal and finite-endpoint
gauge covariance are actual finite identities on compact coordinates,
not inferred from an unproved evaluation map.

For a compact spanning three-chain, a closed polygon disjoint from
its boundary has a stable mod-two intersection sign. Changing the
spanning chain adds a compact three-cycle in four-space, which bounds;
its intersection with a closed loop is zero modulo two. For translated
polygons the exceptional base points form a finite union of sets of
dimension at most three and hence have four-dimensional measure zero.
Bounded convergence gives the required local integrable convergence
of the signs. Multiplication by those signs therefore passes through
the smeared cylinder limit. The independent gauge positions retain
Lebesgue measure after the equation pairings, so the same argument
applies on every controlled pairing diagonal. No arbitrary singular
coincident product is introduced.

## Actual exact replay

The reviewer inspected and executed:

```sh
python -I -B n1/research/november_majorana_transfer_20261201/check_wilson_center_limits_dec07.py
```

It passed. The finite four-torus check realizes all 64 flux classes
and checks their closure and flux preservation after all 64 elementary
bond changes, giving 4096 such cases. A complete 192-dimensional
thermal Wilson operator and its unsquared Majorana matrix are
unchanged under a nontrivial central bond change at noncommuting
rational SU(2) links. The replay also checks 96 plaquette matrix
identities, all 64 complete background-action equalities and twelve
fundamental-loop identities. Matrix equality implies equality of
every Pfaffian minor; the checker does not substitute a determinant
root for the Majorana measure.

These computations check the finite topology and source invariances.
No interacting gauge integral, continuum flux ratio or limiting
disorder free energy was numerically evaluated. The limit and its
normalization are the analytic argument in the proof.

**Verdict:** accept the stated Wilson center-background preservation
theorem at the reviewed bytes, with the source pullback and limit
scope above. The accompanying scope assessment recommends only the
default partial D11 grade.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
