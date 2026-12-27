# W7: a body-and-soul admission budget for the signed terminal integral

**Attribution and scope.** Human operator `yinyix` (`yyx`); authoring AI: OpenAI Codex (GPT-6). Task W7, [Issue #121](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/121); Wilson–Majorana route; interfaces C14 and C18. Research input main `26f3084bacb71e7a377c69210fb1138c6135ee1e` (27 December 2026); output branch base `fd51be19139e4eccc88401304d7f292a406dc87c`; route pin `cfdabc5d342474f46eaf425c24367afaa7c2d2e3`; task catalog pin `82be13a88f2fc0b8f30fa39f2201da0fc538b63f`. This is a **conditional admission criterion**, not a construction of an admitted tuned history or a completion claim. Independent scope review is pending.

## 1. Exact input and missing supplier

At fixed physical period `p`, let `V=L_p^4`, `4 | L_p` on the October schedule, and retain all `12V` Majorana generators, the original temporal antiperiodic seam, periodic spatial directions, compact `SU(2)` links and the complete physical source algebra. Write the actual vacuum-extracted level-zero integral in the notation of [Cliff40-18, (2)–(4)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dcca26f87e9dd50114da3be53f0aa06591ec14cc/n1/research/cliff40_20261126/18/terminal_normalization.md):

\[
 Z_{N,p}^{\rm raw}(\eta)=e^{v_{N,p}}\operatorname{Pf}(C)\widehat Z_{N,p}(\eta),\quad
 \widehat Z_{N,p}(\eta)=\int dU\,\widehat\rho_{N,p}(U)
 \int d_C\chi\,e^{-\chi^TCD_{N,p}(U)\chi/2-W_{N,p}(U,\chi,\eta)}.
 \tag{1}
\]

The distinction between `Z_raw` and `Z_hat` matters: `v_{N,p}` is the *actual* source-independent scalar from blocking, not a freely chosen renormalization after seeing the signed integral. [Cliff40-19, Theorems 1–2A](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a0447cc4ee5981305d48a469c3b4713eed237f01/n1/research/cliff40_20261126/19/normalized_physical_source_integrability.md) already give scalar cancellation and conditional full-source bounds once a terminal denominator and transport envelope are supplied. The present missing supplier is an explicit condition on the *same actual terminal body and soul* that yields that denominator. No statement here replaces the multiscale source-radius transport of Cliff40-19 or the actual-history test of Cliff40-20.

The November donor [massive-QCD `Ray.Budget` in `proof/YM/Massive/Pressure/Runs.lean`, lines 87–94 and 122–135, at `53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean) assumes a positive relative pressure budget and selects a mass on a ray. The [project's donor audit, §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/26f3084bacb71e7a377c69210fb1138c6135ee1e/n1/research/november_majorana_transfer_20261201/donor_pressure_source_audit.md) explains why that selected mass cannot silently replace the prescribed gluino Ward root. The criterion below is instead tested at a *given* mass on one declared history. It does not import the donor's pressure hypotheses as conclusions.

## 2. Conditional theorem at the actual terminal body

Fix `0 <= epsilon < 1`, a mass `m_{N,p} in [-epsilon,epsilon]`, and `0 <= beta_{N,p} <= beta_bar_p < infinity`. The reference uses the **same** `m_{N,p}`, coupling, Wilson action and thermal seam as the actual terminal integral. Put

\[
 g_m(U)=e^{-\beta_{N,p}S_g(U)},\quad
 Z_g=\int dU\,g_m(U),\quad
 R=8+\epsilon,\quad a=1-\epsilon,\quad d=6V.
 \tag{2}
\]

Assume the following *separately checkable* terminal identities and bounds, uniformly in `N`:

1. `D_{N,p}(U)=D_W(m_{N,p};U)` on the full terminal field. A deviation in its quadratic part may be included in `W` **exactly**, as `chi^T C(D_{N,p}-D_W)chi/2`, before checking the bounds below. Thus this line is a reference choice, not permission to discard an induced bilinear.
2. The actual positive body has the form `rho_hat(U)=g_m(U) exp(H_{N,p}(U))` with real `H`; the equality must include every remaining gauge activity and normalization factor assigned to the body. A source-independent constant is assigned consistently either to `v` or to `H`, never to neither.
3. For the complete jointly even `W`, including induced bilinears, all higher Majorana interactions and every original source contact, define the global absolute coefficient norm

   \[
    \|F\|_{R,\boldsymbol r}=\sum_{I,K}|F_{I,K}|R^{-|I|/2}\prod_{j\in K}r_j,
    \tag{3}
   \]

   for any prescribed product source radii `r_j>0`. Commuting tags use their complete absolutely summable coefficient book. At zero sources let `delta_0=sup_U (|H(U)|+||W(U,chi,0)||_{R,0})`, and at all sources let `M=sup_U (|H(U)|+||W(U,chi,eta)||_{R,boldsymbol r})`. Both suprema are over the **whole** compact gauge domain; no pointwise Pfaffian is divided out.

If

\[
 e^{\delta_0}-1\le\frac12(a/R)^d,
 \tag{4}
\]

then the actual signed vacuum-extracted partition satisfies

\[
 \widehat Z_{N,p}(0)\ge\frac12 a^d Z_g
 \ge\frac12 a^d e^{-12\bar\beta_p V}=:c_p>0,
 \tag{5}
\]

independently of `N`. If also `M<infinity` uniformly in `N`, the *same signed measure* obeys the complete terminal source bound

\[
 \left\|\frac{Z_{N,p}^{\rm raw}(\eta)}{Z_{N,p}^{\rm raw}(0)}\right\|_{\rm src,\boldsymbol r}
 =\left\|\frac{\widehat Z_{N,p}(\eta)}{\widehat Z_{N,p}(0)}\right\|_{\rm src,\boldsymbol r}
 \le 2(R/a)^d e^M.
 \tag{6}
\]

For the **raw** absolute lower bound requested literally in W7, one additionally needs `inf_N e^{v_{N,p}} >= s_p>0`; only then does (1),(5) give `|Z_raw(0)| >= s_p c_p`. Equations (5)–(6) alone do not supply that scalar floor. The physical normalized ratio in (6) cancels it exactly.

**Proof.** The imported [physical thermal-transfer theorem, (7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8a3955f7e378c1e7779e4e9123f4a83a8ce63e84/n1/research/stage45_curved_20261124/mass/wilson_mass_normalization.md) proves for the full unfluxed Wilson–Majorana integral, including negative masses `m>-1`, that `Z_m >= (1+m)^d Z_g >= a^d Z_g`. It keeps the signed Pfaffian inside the compact gauge integral. Its [operator bound (10)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8a3955f7e378c1e7779e4e9123f4a83a8ce63e84/n1/research/stage45_curved_20261124/mass/wilson_mass_normalization.md) gives `||D_W(m;U)|| <= R` on the stated interval.

The absolute coefficient norm (3) is submultiplicative in the joint Grassmann/source algebra. Hence `||exp(H-W_0)-1||_{R,0} <= exp(|H|+||W_0||_{R,0})-1 <= exp(delta_0)-1`. The inverse-free complementary-Pfaffian bound [Cliff40-18, (15)–(18)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dcca26f87e9dd50114da3be53f0aa06591ec14cc/n1/research/cliff40_20261126/18/terminal_normalization.md), applied **before** the gauge integral, gives

\[
 |\widehat Z_{N,p}(0)-Z_m|
 \le R^d Z_g(e^{\delta_0}-1)\le\tfrac12 a^d Z_g.
 \tag{7}
\]

The transfer lower bound and (7) prove (5). At nonzero sources the same inverse-free estimate bounds the full coefficient norm of the numerator by `R^d Z_g exp(M)`. Division by (5) proves (6), with every zero-mode-saturating complementary minor intact. Since every Wilson plaquette term is at most two and there are `6V` plaquettes, `S_g<=12V`, giving the second inequality in (5). Equation (1) proves the scalar claims. No invertibility of `D_W(m;U)` or pointwise Pfaffian sign is assumed. QED.

## 3. Explicit W3/W5-to-W7 norm invoice

Here is a finite-terminal way to *check* (4) from rooted inputs, without identifying a local bound with a global one. The full-source W5 definition is [connected Majorana logarithm, (5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8014eea95b68db9e201be6f1b2e8929e86e68a15/n1/research/october_route_20261125/w5_soul_step/fermion/connected_majorana_log.md). Suppose every coefficient has a specified **nonempty** site support `X(I,K)` on the terminal torus, including source-only contacts, and its rooted norm at internal radius `h`, source radii `r_j` and nonnegative spatial weight is at most `epsilon_W` uniformly in `U,N`. If `h>=R^(-1/2)`, then

\[
 \sup_U\|W(U,\chi,\eta)\|_{R,\boldsymbol r}\le V\epsilon_W.
 \tag{8}
\]

Indeed, for each degree, sum every coefficient once by choosing any site of its nonempty support. The sum over all `V` possible roots is at most `V` times the W5 maximum; the spatial weight is at least one and `R^{-|I|/2}<=h^{|I|}`. This preserves *all* internal and external degrees. Similarly, if the actual body logarithm has an independently supplied rooted absolute coefficient norm `epsilon_H` with every term assigned nonempty support, then `sup_U |H(U)|<=V epsilon_H`. Thus a sufficient **history admission inequality** is

\[
 V(\epsilon_H+\epsilon_{W,0})
 \le \log\!\left(1+\tfrac12(a/R)^{6V}\right),
 \quad M\le V(\epsilon_H+\epsilon_{W,\rm src}).
 \tag{9}
\]

The W5 rooted theorem supplies a conditional connected expansion from an *input* interaction and covariance bound; it does **not** establish (9) for the actual terminal output. The body norm `epsilon_H` requires the actual W3/October `Rep` activities and scalar extraction. For fixed `p`, the factor `V` is finite and independent of UV depth, but the threshold in (9) is exponentially small in `V`; this criterion gives no physical-volume uniformity. The November donor's pressure and reflection program may replace this severe global budget only after its premises are proved for the same one-gluino law and Ward root.

## 4. Scope, evidence and handoff

- **Proved here:** the conditional body-and-soul perturbation inequality (4)–(7) and the finite-terminal rooted-to-global conversion (8)–(9), assuming the cited thermal-transfer and inverse-free-minor theorems at their stated scope.
- **Not proved:** the actual all-depth tuned histories supply `H`, `W`, `v`, the full source radii or (9); a fixed-period raw scalar floor; a volume-uniform source bound; C14/C18 completion. Flat holonomy can cancel the antiperiodic gap even with zero plaquette action [Cliff40-18, §3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dcca26f87e9dd50114da3be53f0aa06591ec14cc/n1/research/cliff40_20261126/18/terminal_normalization.md), so a free-field gap cannot replace these invoices.
- **Next estimate:** on one prescribed negative-mass Ward history, extract `v` and the complete terminal `H,W` from the actual conditional measure, then prove either (9) and `inf_N e^v>0`, or a weaker signed-pressure mechanism that directly bounds the same normalized full-source law. A distinct reviewer must check this note against the current C14/C18 acceptance before task acceptance or any scientific status change.
- **Executed checks:** fixed source and live-Issue inspection by GitHub API; no scientific verifier or Lean build was run. The proof is analytic and conditional. Git HTTPS fetch and tarball transport timed out, so the full current-main index/check suite was not run in this workspace.
