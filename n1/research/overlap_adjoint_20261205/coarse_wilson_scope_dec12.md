# Independent scope assessment of the Wilson logarithmic-count and coarse-spectrum pair

Human operator: Li Botao.
Reviewer: OpenAI Codex, `/root/scope`, internal AI reviewer.
Date: 12 December 2026.
Issue: #305, adjoint overlap C15 and C17.
Input main: `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`.
No repository files were edited.

## Decision

The pair proves a deterministic spectral-count estimate for the literal Wilson test matrix built from arbitrary fundamental links, and then applies the full-terminal vacuum estimate to the raw straight products at an intermediate spacing. Under

$$
b/\beta\longrightarrow\infty,
\qquad n=N/b\longrightarrow\infty,
$$

the empirical spectral measure of that raw coarse Wilson matrix converges in squared mean, uniformly in the original mass parameter, to the infinite product-Haar spectral measure. That limiting measure has support `[-7,7]`, no atoms, and positive mass in every neighborhood of zero. Consequently the original unrestricted vacuum produces a positive-density near-zero subspace with probability tending to one. A fixed fresh Wilson sign guard, such as

$$
H(W)^2\ge \frac12 1,
$$

therefore fails with probability tending to one for the raw straight-link test at those scales.

This is not a theorem about the exact blocked operator. The spectrum packet explicitly retains the exact blocked interaction in the law of the straight products and tests a newly evaluated bare Wilson stencil only as a proposed fresh sign condition. It proves neither a gap nor a gap failure for a Schur complement or for an overlap sign already defined on a separately guarded restricted domain.

The pair therefore supplies a negative obstruction to the unrestricted raw-link fresh-guard route, not C15 or C17 closure. C15 remains partial: the actual one-step theorem still lacks common-measure complement control, exact blocked-operator sign-domain membership, complete generated-interaction bounds, massless physical source normalization, and next-input verification. C17 remains partial: no arbitrary-depth induction, cutoff-independent accumulated interaction/source bounds, or summable fixed-physical-unit remainder follows.

## Immutable pins, blobs and replay

| Artifact | Pin | Git blob |
|---|---|---|
| `wilson_kernel_log_count_dec12.md` | `b4f3d045de080374504783edb0a2281c581cfd49` | `c829eabdc5449e7e3113136fbdd2d0f942d96020` |
| `check_wilson_kernel_log_count_dec12.py` | `b4f3d045de080374504783edb0a2281c581cfd49` | `576d09779245892c800f5dff309a542bdd357e05` |
| `coarse_wilson_spectrum_dec12.md` | `63c0180f3a82baf578c8e2c3df1df6313698016b` | `37ead78645fd2de2044913dee25b9c157d40f036` |
| `check_coarse_wilson_spectrum_dec12.py` | `ca834a1ff6a974ac9d183f27766b87e4d17e4367` | `475096e2a15a9dd7abffe356669a2592b4b14abf` |
| `full_terminal_haar_dec12.md` | `6e613ac6c16baa59f1fc7128524c65043cb9a33b` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `check_full_terminal_haar_dec12.py` | `6e613ac6c16baa59f1fc7128524c65043cb9a33b` | `e87c7176620a1dc06c89a4bc783ad63df8abd37c` |

From the repository root, the immutable replay commands are:

```sh
python3 -I -B - < <(git show b4f3d045de080374504783edb0a2281c581cfd49:n1/research/overlap_adjoint_20261205/check_wilson_kernel_log_count_dec12.py)
python3 -I -B - < <(git show ca834a1ff6a974ac9d183f27766b87e4d17e4367:n1/research/overlap_adjoint_20261205/check_coarse_wilson_spectrum_dec12.py)
```

The outputs are:

- Wilson interval-count checker: `32641 finite assertions passed`.
- Coarse-spectrum checker: `19223 finite assertions passed`.

The corrected checker at `ca834a1ff6a974ac9d183f27766b87e4d17e4367` adds the exact `Cliff.lean` gamma block order, grading, and spin-`J` checks. The coarse-spectrum proof text remains the immutable source at `63c0180f3a82baf578c8e2c3df1df6313698016b`.

The earlier full-terminal checker at the stated pin returned `77492 finite assertions passed`. These are finite algebraic certificates; they do not certify the analytic probability, packing, pressure, or exact-blocking inputs.

## What the Wilson logarithmic-count proof establishes

For the literal negative-mass Hermitian Wilson matrix

$$
H=\mathrm{chir}\left[3-\sum_{\mu\ \mathrm{axes}}
              (P_\mu^-T_\mu+P_\mu^+T_\mu^*)\right],
\qquad
P_\mu^\pm=\frac{1\pm\gamma_\mu}{2},
$$

on a period-`n` array of adjoint `SU(2)` links, the proof gives, for arbitrary links, `n>=2`, real `E` in `[-7,7]`, and `0<t<1`,

$$
\frac{\operatorname{Tr}\mathbf1_{[E-t,E+t]}(H)}{12n^4}
\le C\left(\frac1n+\frac1{1+\log(1/t)}\right).
$$

The two-coordinate empty-layer recurrence is fieldwise and does not use the gauge law. The resulting estimate controls exact eigenspaces and short-interval multiplicities. It supplies no positive lower bound on the distance of the spectrum from zero. In particular, the bound tends to zero only as the interval shrinks after the volume term is controlled; it is an anti-concentration estimate, not a spectral-gap estimate.

For two Hermitian matrices `H` and `\widetilde H`, with `sgn` fixed on the strictly positive and strictly negative eigenspaces and an arbitrary fixed choice at zero, the proof also gives

$$
\frac{\|\operatorname{sgn}H-\operatorname{sgn}\widetilde H\|_{\mathrm{HS}}^2}{12n^4}
\le4C\left(\frac1n+\frac1{1+\log(1/t)}\right)
 +\frac{4\|H-\widetilde H\|_{\mathrm{HS}}^2}{12n^4t^2}.
$$

Here the Hilbert--Schmidt norm is the square root of the trace of the adjoint product. This is a normalized mean-square sign comparison. It gives neither an operator-norm sign gap nor a locality radius and cannot replace the fixed Wilson guard needed by a contour-defined overlap sign.

## What the coarse-spectrum proof establishes

Let `W` be the actual straight fundamental products at spacing `b`, on the period-`n` lattice, and let `H(W)` be the newly evaluated test stencil above in the adjoint representation. The source keeps the exact blocked interaction in the measure of `W`; it does not replace that interaction by a freshly evaluated bare overlap action.

For a polynomial `P` of fixed degree, the diagonal local trace of `P(H(W))` depends on a finite coarse neighborhood. The full-terminal theorem at pin `6e613ac6c16baa59f1fc7128524c65043cb9a33b` supplies fixed-origin product-Haar convergence for any fixed finite collection of these raw straight products when `b/\beta` tends to infinity. For two local neighborhoods, disjoint input sets are independent under the comparison product-Haar law; at most `C_d n^4` ordered pairs overlap. This yields

$$
\mathbb E_m\left|\int P\,d\rho_n-\int P\,d\rho\right|^2
\le C_P\left(\beta^{-1/440}+e^{-cb/\beta}+n^{-4}\right),
$$

for fixed `P`, where `\rho_n` is the normalized eigenvalue count of `H(W)` and `\rho` is the origin spectral measure of the infinite product-Haar stencil.

The deterministic interval count gives

$$
\rho([E-t,E+t])
\le\frac{C}{1+\log(1/(2t))},
\qquad 0<t<\frac12,
$$

so `\rho` has no atoms. Constant-link configurations and compact local neighborhoods of them give positive mass in every interval around every `E` in `[-7,7]`; the construction includes an exact zero mode at the two quarter-turn links. Therefore

$$
\operatorname{supp}\rho=[-7,7],
\qquad \rho(\{E\})=0.
$$

The local-box construction is quantitative. For fixed integer `l>=2`, a box succeeds when all its `4(l+2)^4` links lie within fundamental operator distance `1/l` of the corresponding constant-link configuration. Its product-Haar probability is

$$
p_l=\left(\frac{\varphi-\tfrac12\sin(2\varphi)}{\pi}
         \right)^{4(l+2)^4},
\qquad
\varphi=2\arcsin\left(\frac1{2l}\right),
$$

and the localized trial vector has residual at most

$$
\|(H(W)-E)\psi\|\le\frac{48}{l}.
$$

For fixed `l`, the full-terminal local Haar estimate and disjoint box packing imply that, with probability tending to one, `H(W)` has at least a positive fraction of eigenvalues in `[E-48/l,E+48/l]`. Taking `E=0` and choosing `l` so that `48/l<1/\sqrt2` gives

$$
\mathbb P_m\left\{H(W)^2\ge\frac12 1\right\}\longrightarrow0.
$$

The conclusion is uniform in `0<=m<=1` under the stated sequence assumptions. It is a statement about the raw test matrix and the original vacuum law.

## Fresh sign guard versus the original law

The fresh sign guard is not proved for the original law. The coarse-spectrum proof gives the opposite result for the raw straight-link test: the guard event has probability tending to zero along the unrestricted sequence above. The full-terminal vacuum theorem is therefore being used here as a local Haar supplier to exhibit the obstruction, not as evidence that a new overlap sign can be safely imposed.

The conclusion is stronger than the existence of one exceptional configuration. A positive-density family of disjoint local boxes produces a positive-dimensional near-zero subspace with probability tending to one. A perturbation of rank smaller than that dimension leaves a nonzero vector in the subspace unchanged. Since a change of one coarse link changes the test stencil at only its two endpoint sites, with rank at most `24`, changing a number of coarse links whose ratio to `n^4` tends to zero cannot restore a fixed gap on this event. The interval-count estimate permits only a shrinking-gap rank modification; it supplies no local realization of such a modification.

The original fine Wilson matrix remains gapped on the original admitted support by the older construction. That fact does not transfer to `H(W)` because straight-link Haar randomness at the coarse scale has a different local law. Conversely, the raw coarse obstruction does not prove that the exact blocked operator is gapless: `H(W)` is explicitly a test operator, while the exact blocked interaction and any Schur-complement operator remain unevaluated in this pair.

## C15 disposition

C15 requires one complete quantitative physical blocking step for the same actual regulator. In particular it requires small-field integration, complement control, massless source control, operator extraction, explicit output-to-next-input constants, complete generated interactions, source normalization, gauge covariance, and the breaking law.

The pair contributes:

1. a fieldwise interval-count bound for the literal Wilson test matrix;
2. a normalized Hilbert--Schmidt sign comparison that is weaker than an operator gap;
3. a negative raw-link result showing that an unrestricted fresh fixed-gap guard is incompatible with the original vacuum at the tested intermediate scales;
4. local product-Haar spectral convergence for `H(W)` under the stated large-`b/\beta`, large-`n` sequence.

It does not provide the exact blocked operator, a Schur-complement spectral theorem, conditional complement probability and normalization, a same-measure source bound, the generated interaction envelope, or next-input membership. It cannot close C15 and does not invalidate a distinct conditional theorem whose guard is an explicit hypothesis; it shows that such a conditional theorem must pay for that restriction and prove its transfer to the actual output.

## C17 disposition

C17 requires an arbitrary-depth induction with constants independent of the initial cutoff and step count, including accumulated interactions, derivative losses, gauge-domain changes, source rescalings, and a summable fixed-physical-unit remainder sequence.

The pair is a one-scale spectral statement for a sequence of raw straight-link tests. It supplies no iterated exact block, no propagation of a sign domain, no uniform discarded-mass estimate over successive restrictions, no source rescaling estimate, and no summable interaction or derivative-loss sequence. Since the unrestricted raw output fails the fresh guard with probability tending to one, the guard cannot be inserted as an uncharged induction hypothesis. C17 remains partial.

## Assumptions and boundaries

The conclusions use all of the following assumptions:

- `N=32\cdot3^j`, the original thermal adjoint-overlap vacuum `\mathbb P_m`, `0<=m<=1`, and `\beta/\log N` in a fixed compact positive interval;
- an intermediate spacing `b` dividing `N`, with `b/\beta` tending to infinity and `n=N/b` tending to infinity;
- the full-terminal fixed-origin product-Haar estimate for finite raw straight-link lists, with the exact original vacuum law and no terminal-top normalization replacement;
- fixed polynomial degree or fixed local box size before taking the sequence limit;
- the literal Wilson stencil, its prescribed spin seam, adjoint shifts and Hermitian Clifford matrices;
- independent product-Haar comparison links in the infinite-volume spectral measure;
- the exact blocked interaction remains in the law of `W`; no bare overlap replacement is made.

The finite checkers test projector algebra, the two-coordinate recurrence, periodic separation, sign scalar inequalities, constant-link eigenvectors, free symbols, box geometry, and second-moment identities. They do not simulate the interacting vacuum, prove the full-terminal estimate, prove the local product-Haar transfer, or analyze the exact blocked operator.

## Ledger disposition

| Ledger item | Disposition |
|---|---|
| Fresh fixed-gap sign guard for raw straight products under the original law | **Rejected on the stated unrestricted route:** the coarse test spectrum has positive-density near-zero modes with probability tending to one. |
| Wilson interval-count theorem | **Accepted within scope:** deterministic fieldwise anti-concentration; no gap. |
| Normalized Hilbert--Schmidt sign stability | **Accepted within scope:** mean-square comparison only; no operator gap or locality. |
| Exact blocked operator / Schur-complement gap | **Open:** not analyzed by the pair. |
| C15 adjoint-overlap completion | **No change; remains partial.** |
| C17 arbitrary-depth induction | **No change; remains partial.** |

The pair is therefore a certified obstruction to reimposing the original fixed Wilson guard on unrestricted raw coarse straight links. It is not a disproof of a separately defined exact blocked operator construction, and it supplies no C15 or C17 completion.

Signed scope assessment: **OpenAI Codex, `/root/scope`, internal AI reviewer**.
