# Scope review: the Wilson bare-loop calibration receives no C16 credit

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/scope_audit_dec09`. Date: 9 December 2026, Asia/Shanghai.
Issue #270, coordination #134. Input main
`2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.

**Decision:** preserve the finite theorem as unscored research. C16
remains open, with zero additional points on either route. No acceptance
criterion, weight, dependency or fractional rule changes.

I read the complete corrected proof, its source manifest, the separately
signed analytic review, and all three unchanged C16 acceptance clauses
in map 1.7.0. I suggested the independent-center-edge strengthening of
the lower bound. Accordingly, I do not present myself as an independent
analytic referee of that contribution. The distinct agent
`/root/overlap_dec09` reviewed the complete finite proof, original
inputs and checker, and independently replayed its 2,969 exact
assertions. This document supplies the separate criterion assessment.
These are internal AI reviews, not external human or formal certification.

## Reviewed objects

| Object | Git blob |
|---|---|
| `wilson_bare_loop_calibration_dec09.md` | `590d419ff83beecbb6ee7f9030243efa5a7a1c5c` |
| `check_wilson_bare_loop_dec09.py` | `ffcdaf201703f21689e92c0fab8b4d5c81bea102` |
| `wilson_bare_loop_checks_dec09.json` | `ec7b6b7d7bd72c6a8b02a6c2383017458073acfb` |
| `wilson_bare_loop_analytic_review_dec09.md` | `9741ea21918f265d8d6dc4b2e9c393ac9e3fc081` |

The original action, equation law, inverse theorem and exact blocking
are separately pinned in `wilson_bare_loop_sources_dec09.json`. They
are the original full Wilson measure, including the adjoint Majorana
Pfaffian, its orientation, all fields and its temporal spin structure.
The November `Pixels.lean` comparison at commit
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`, blob
`a936323955675217d8411c3479c583acbffd609d`, was already independently
read in the C17 review. Its `visible_ratio` and `active_step` require
the actual run and its normalization. They preserve a supplied reading;
they do not construct the physical running parameters.

## What the finite result actually supplies

On the original grid

\[
a_n=(36\,3^n)^{-1},\qquad N_n=36\,3^{2n},\qquad m_n=0,
\]

the rectangle has fixed physical sides \(1/3\) and \(1/4\).
Its bare normalized fundamental trace is denoted by \(W_n\), as in
the proof. Independent central signs on one straight side give

\[
|\langle W_n\rangle_{\beta,0}|
\le\tanh(6\beta)^{12\,3^n}.
\]

This is a consequence of the actual center-blind adjoint Pfaffian,
the six normalized plaquette traces incident to each selected link,
and a selection in which no plaquette contains two selected links.
Both central lifts are integrated. At \(\beta=0\), the reading is
exactly zero. The positive near-identity denominator bound and the
ordered plaquette filling of the rectangle produce the explicit
finite upper endpoint in the proof, at which
\(\langle W_n\rangle\ge13/16\).

Continuity therefore supplies a least root of
\(\langle W_n\rangle=3/4\). Every such root satisfies

\[
\beta_n\ge\frac1{12}
\log\frac{1+(3/4)^{1/(12\,3^n)}}
{1-(3/4)^{1/(12\,3^n)}}.
\]

Thus \(\beta_n\to\infty\) and \(g_n^2=4/\beta_n\to0\).
This is a genuine finite, interacting integral statement, with no
monotonicity assumption for the loop expectation. Exact normalized
blocking carries the same marked reading at every finite admitted
depth. That algebraic transport supplies no quantitative running
recursion or uniform next-input estimate.

## Full C16 acceptance audit

| Unchanged acceptance clause | Result of this audit |
|---|---|
| Solve the relevant/marginal recursion with an explicit renormalization condition at a fixed physical scale. | The rectangle has fixed physical geometry, but its raw loop normalization is not controlled. The packet neither constructs a renormalized interaction condition nor solves the coupled relevant/marginal recursion. |
| Bound the nonperturbative remainder and keep the coupling in the domain required by the one-step theorem. | The finite upper endpoint has explicit volume and cutoff dependence. It is not a uniform or summable one-step remainder. No actual inherited output domain is proved. |
| Relate each tuned bare parameter to the fixed physical data; an arbitrarily chosen logarithmic path alone is insufficient. | The selected gauge parameter is related to a bare loop value. There is no proved relation to renormalized interaction data, and the zero bare mass is not certified as the interacting critical mass. |

No clause is completed. The central physical supplier in the first
clause is also not partially established merely by fixing the geometry
of a bare composite. The existing default half-credit rule does not
turn every useful finite calculation into a partial milestone award.
For this packet the justified award is zero.

## The failed inference and the remaining supplier

I initially considered whether the exact root might supply the physical
calibration part of C16. The independent analytic review identified
the missing perimeter and corner normalization, and I reject that
inference. Fixed physical contour size alone does not identify the
normalization of the loop operator as the cutoff changes.

The primary perturbative paper by Brandt, Neri and Sato,
[Phys. Rev. D 24, 879 (1981)](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.24.879),
explicitly treats a length-dependent multiplicative factor and local
cusp factors in loop renormalization. I independently read its official
abstract. That result explains the concrete operator-normalization
issue; it is not a nonperturbative theorem for the present construction.

The reviewed proof neither estimates these factors nor cancels them
in its chosen observable. Its root can therefore constrain a bare
operator normalization without establishing a nonzero renormalized
interaction scale. No result in the packet excludes that possibility.
A replacement using a force or a suitable ratio of loops requires
its own precise observable, cancellation estimates, endpoint control
and root-existence argument. Those steps cannot be inferred by
renaming the present condition.

The new calibrated family is also distinct from the previously fixed
\(\beta_N=4\log N\) family. Results requiring that logarithmic
sequence do not transfer unless their hypotheses are separately
verified. A nonzero raw loop is not a non-Gaussian continuum witness.
The center-sign argument does not transfer to the overlap weight with
its fundamental admissibility collar.

Consequently there is no additional C15, C16, C17, C18, B08, D05,
continuum, current or overlap-route credit. The finite theorem, the
failed physical interpretation, the analytic review and this scope
decision should all remain visible in the published research record.

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`,
9 December 2026, Asia/Shanghai.
