# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. This is an independent internal AI review from a model family different from the GPT-6 authors. Operator: Li Botao.

The base input is `e2c0e78b887cf0c8b8591b9bfafae6c57f13b829`. The ordered block proof is commit `e659ddde22728557566a1fc67766fb99e02210ac`, whose parent is the base. The terminal-spectrum proof is commit `5d270c0db51042c63edb565d7ece876a98309219`, whose parent is the ordered block proof. No checkout file, registry, ledger, or score is changed by this review.

## Exact evidence pins and replays

At commit `e659ddde22728557566a1fc67766fb99e02210ac`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/blocked_curl_dec12.md` | `8aea35b6e19e3a7a1830892d7bf315a8b90d18fb` |
| `n1/research/joint65_20261211/check_blocked_curl_dec12.py` | `511f1f354cba0fb3a02c6dd1d6ba6ad74f6b9a80` |

At commit `5d270c0db51042c63edb565d7ece876a98309219`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/hierarchical_spectrum_dec12.md` | `b9089272c93ba33fa443b36bde824d34426362b8` |
| `n1/research/joint65_20261211/check_hierarchical_spectrum_dec12.py` | `762f00c1ce65d0d0f03f39e58b0bff04b635567a` |

Read-only replay gives:

```text
python3 -I -B n1/research/joint65_20261211/check_blocked_curl_dec12.py
blocked curl ... total 60858
python3 -I -B n1/research/joint65_20261211/check_hierarchical_spectrum_dec12.py
hierarchical spectrum ... total 22369
```

The finite checkers cover the alias sum, projected face covariance, closed currents, moment inequality, endpoint geometry, spin projections, noncommuting path terms, polar identities, and width powers. They do not evaluate the full interacting gauge integral or prove the multiscale analytic induction.

## Ordered block result

For $N=32\cdot3^j$, $V=N^4$, $\ell=\lfloor\beta^{1/12}\rfloor$, $\eta=(1+\log\beta)/\ell$, and a ternary width $1\le R\le\eta^{-1/4}$, the ordered coarse links produce a coarse loop law. Use the signed Wilson mass interval $m\in J\Subset(-1,\infty)$ and the overlap interval $0\le m\le1$. For Wilson the asserted expectation is for any fixed spatial loop in one Wilson slice. For overlap it is for any fixed contractible spacetime loop. In either route, let $J_\gamma$ be the boundary current of the allowed loop.

$$
\frac{\beta}{R}\langle E_{\gamma,x}\rangle_m
=\frac32G_3(0)\|J_\gamma\|^2+\varepsilon_{\gamma,J}(R,\beta),
\qquad
|\varepsilon_{\gamma,J}(R,\beta)|
\le C_{\gamma,J}\left(R^2\sqrt\eta+\frac{\log(2R)}R\right).
$$

It proves the projected covariance estimate on the full coarse grid

$$
\left\|\frac1RAPA^*-G_3(0)B_RB_R^*\right\|
\le C\frac{\log(2R)}R.
$$

The filling estimate controls arbitrary fixed coarse words with bounded filling inside these route-specific loop classes. For the clipped product range $0<u'\le\eta^{1/4}$ and real $|z|\le c_\gamma$, it gives a centered exponential bound for deterministic coarse weights:

$$
\frac1{Z_m}\int C(u')e^{zS_R}\,d\mu_\beta
\le \exp\left\{C_{J,\gamma}V_R\left(R^4\eta+z^2\right)\right\}.
$$

The same comparison yields bounded joint short-distance tests in the same route-specific loop classes and a Gaussian loop law with covariance $G_3(0)$ times the integer-current Gram matrix. The proof also obtains the relative reading for the $1$ by $1$ square and the $1$ by $2$ rectangle in one common coarse spatial plane:

$$
\frac{\langle E_{1,2}\rangle_m}{\langle E_{1,1}\rangle_m}\longrightarrow\frac32
$$

under $R\to\infty$ with $R^4\eta\to0$. A fresh original regulator on the coarse lattice has a ratio bounded below by $8/5$ on the same logarithmic families. This is a useful obstruction to reproducing the ordered output by one scalar plaquette coefficient and one allowed mass in a fresh regulator.

The proof explicitly leaves generated interactions, their parameter changes, tuning at fixed physical separation, and physical normalization of all retained sources unresolved. Its estimate is a controlled loop observable and a covariance comparison. It is not a complete gauge-fermion blocking theorem.

## Hierarchical terminal-spectrum result

For the composed ternary transport $Q_b$ to terminal resolution $N/b=32$, with terminal row dimension $r=12\cdot32^4$, the proof gives, outside one clipped exceptional event and simultaneously for every terminal vector $u$,

$$
c\frac{\log\beta}{\beta}\|u\|^2
\le\|D_mQ_b^*u\|^2,
\qquad
\|D_0Q_b^*u\|^2
\le C\left(\frac\eta\beta\right)^{1/5}\|u\|^2.
$$

The event is controlled in clipped original vacuum units:

$$
\frac1{Z_m}\int_{\mathcal B}C(u')\,d\mu_\beta\le e^{-AV\eta},
\qquad 0<u'\le\eta^{1/4}.
$$

The proof retains the mixed-stop source words and their cross contacts. In the translation-invariant overlap vacuum it further proves

$$
\mathbb E_m\|DQ_b^*\|_{\mathrm{op}}^2
\le C_r\left(\frac\eta\beta\right)^{1/4}.
$$

The multilevel argument uses two transverse ordered paths at every selected level. Their Gram lower bound gives the $\log\beta/\beta$ endpoint derivative estimate. The endpoint restriction and polar-factor control then transfer it to Wilson and overlap terminal rows. The gauge-energy recursion gives

$$
\mathcal E_b\le C\left[R^5/\beta+1/b+R^{-4/5}\beta^{-1/5}\right]
\le C\left(\frac\eta\beta\right)^{1/5},
$$

with a translation-invariant overlap vacuum improvement bounded by $C(\eta/\beta)^{1/4}$.

The direct terminal compression has an inverse estimate in the stated range. For Wilson this is the range $m\in J$ with $m\ge-M/\beta$. For overlap it is $0\le m\le1$:

$$
\left\|(Q_bD_mQ_b^*)^{-1}\right\|\le C\frac\beta{\log\beta}.
$$

This is not the inverse required by the integrated physical source criterion. The proof states that the integrated top-word criterion uses a Schur operator containing the complement. No uniform lower gap for that Schur operator is proved. Consequently physical source normalization and the critical Wilson trajectory remain open.

## Comparison with map 1.7.0

### C14

The unchanged C14 acceptance requires:

1. Physical-resolution infrared and source integrability for the selected observables and blocking norm.
2. Retention and control of near-zero quartets and topological saturation with weighted source coefficients or a valid low-moment or resolvent criterion.
3. For the chiral-pair route, uniform control of the near-zero expectation ratio and separated profile factor, or another proved normalization mechanism.

The ordered block proof supplies a fixed-word loop covariance and an exceptional estimate. The hierarchical proof supplies all terminal transported rows, a direct-compression lower bound, an operator-level upper bound, and multilevel energy estimates. These are substantial partial suppliers. They do not prove a uniform Schur-complement gap after the complement is integrated, do not establish normalized arbitrary source coefficients, and do not establish the overlap terminal source ratio. Wilson remains signed and lacks a critical mass trajectory.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No nondefault grade is defensible.

### C15

The unchanged C15 acceptance requires:

1. One theorem combining small-field integration, its complement, massless source control, and operator extraction for the same regulator.
2. Every output parameter and interaction must satisfy the next-step input hypotheses with explicit constants.
3. Source normalization, gauge covariance, and the axial or breaking law must be preserved under the same step.

The blocked-curl result controls the gauge loop covariance and compares one ordered output with a fresh regulator. The ratio mismatch is evidence for generated operators, not a proof that those operators are extracted and placed in the next-step input domain. The hierarchical row estimates do not provide the complete output interaction, source normalization, or next-step parameter envelope. No C15 clause is closed.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status increase is justified.

### C16

The unchanged C16 acceptance requires:

1. Solving the relevant and marginal recursion with an explicit renormalization condition at fixed physical scale.
2. Uniform nonperturbative remainder bounds and preservation of the one-step domain.
3. Relating every tuned bare parameter to fixed physical data.

The fresh-regulator ratio obstruction shows that a single scalar and mass cannot reproduce the ordered loop output. It does not solve the generated-operator recursion or provide a fixed positive physical renormalization condition. Neither proof gives tuned bare parameters or an arbitrary-depth interacting parameter trajectory.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status increase is justified.

### C17

The unchanged C17 acceptance requires:

1. Iteration of the complete quantitative one-step theorem with constants independent of cutoff and step count.
2. Control of accumulated interactions, derivative losses, gauge-domain changes, and source rescalings.
3. An explicit summable remainder bound in fixed physical units.

The hierarchical proof spans many selected levels and gives a uniform terminal transport estimate. Its gauge-energy recursion is not the complete effective-action induction. The proof does not control all generated interactions, coarse-link derivatives, source rescalings, or the complement Schur normalization at every step. No C17 clause is closed.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status increase is justified.

### C18

The unchanged C18 acceptance requires:

1. Extraction of the extensive vacuum contribution and a bound on the remaining normalization in the same induction.
2. Uniform normalized retained source functionals after all gauge and fermion integrations.
3. Exclusion of an uncontrolled exponential-in-volume numerator or denominator loss in physical observables.

The ordered block estimate is normalized by the original vacuum but only for the displayed loop marks. The hierarchical proof controls the direct terminal compression, while the relevant Schur operator still contains the integrated complement. It therefore does not extract the complete vacuum scalar or bound all normalized retained source functionals. The exceptional-set estimate does not replace the missing good-event normalization and Schur gap.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status increase is justified.

## Remaining barriers and independent route decision

The common barriers are the generated effective interactions, a fixed-physical-scale renormalization condition, the full source hierarchy after complement integration, and uniform vacuum normalization through arbitrary depth. The Wilson route additionally lacks a critical mass trajectory and must retain signed normalization. The overlap route additionally lacks a uniform lower bound for the Schur operator entering the terminal source ratio. Direct compression and finite checks cannot substitute for that complement control.

No material algebraic contradiction was found in the replayed finite checks. The statements are correctly scoped as partial suppliers. Under the unchanged map, no gate closes, no status increases, and no nondefault grade is defensible.

| Gate | Wilson--Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C15, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C16, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C17, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C18, weight 1 | partial, $1/2$ | partial, $1/2$ | No change |

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer. Operator: Li Botao.
