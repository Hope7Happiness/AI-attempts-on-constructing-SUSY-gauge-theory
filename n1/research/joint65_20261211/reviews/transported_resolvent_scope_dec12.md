# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. This is an independent internal AI review from a model family different from the GPT-6 authors. Operator: Li Botao.

The base input is `8d61c01d1bac23727a7857fc99d3d63d059ebe52`. The transported-resolvent proof is commit `1d4d1518e31079a6ccea5000a506700caa95be12`, whose parent is the base. The long-strip proof is commit `6eef8b8ca5c8fbaba7139f46ba2103ef40cda8be`, whose parent is the transported-resolvent commit. No repository file, registry, ledger, or score is changed by this review.

## Exact evidence pins and replay

At commit `1d4d1518e31079a6ccea5000a506700caa95be12`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `n1/research/joint65_20261211/check_transported_resolvent_dec12.py` | `857146c730a0ab905a7ba29589469d9e7a42b09d` |

At commit `6eef8b8ca5c8fbaba7139f46ba2103ef40cda8be`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `n1/research/joint65_20261211/check_long_strip_dec12.py` | `7c982718c091f5513d6fe91243c644a609d28b1b` |

Read-only replay gives:

```text
python3 -I -B n1/research/joint65_20261211/check_transported_resolvent_dec12.py
transported resolvent ... total 124318
python3 -I -B n1/research/joint65_20261211/check_long_strip_dec12.py
long strip ... total 6626
```

The checkers cover finite path, trace, resolvent, clipping, Schatten, skew-adjoint, gauge-projection, subtraction, and scale identities. They do not evaluate the full interacting gauge integral or prove an all-source multiscale induction.

## Transported resolvent result

For the original Wilson and overlap thermal laws, with $N=32\cdot3^j$, $V=N^4$, Wilson mass in a fixed compact interval $J\subset(-1,\infty)$, and overlap mass $0\le m\le1$, define

$$
F(s)=\frac14\operatorname{Tr}\log(D_m^*D_m+s^2).
$$

The fieldwise transported-resolvent estimate is

$$
|F(s)-F_{\mathrm f}(s)|
\le C_J(1+E)[1+\log(1/s)]^2,
\qquad 0<s\le1,
$$

where $E$ is the total fundamental half-trace deficit. For the clipped Majorana product $C(u)$ it gives

$$
\left|\log\frac{C(u)}{p(D_m(1))}\right|
\le C_J\left\{(1+E)[1+\log(1/u)]^2+Vu^4\right\},
\qquad 0<u\le1.
$$

The proof transports the free resolvent column by column in gauge frames, controls the residual, and obtains a sharp low-singular-value count on the energy shell. Under $\beta E\le A_0V$, if $u\to0$, $\beta u^4/(1+\log\beta)\to\infty$, and $m/u\to0$, it obtains

$$
\lim\frac{K_u(D_m)}{Vu^4}
=\begin{cases}
3/(8\pi^2)&\text{Wilson},\\
6/\pi^2&\text{overlap}.
\end{cases}
$$

The original normalization comparison is

$$
\left|\log\frac{Z_m}{p(D_m(1))Z_{\rm g}}\right|
\le C V\frac{(1+\log\beta)^2}{\beta},
$$

for Wilson $-M/\beta\le m\le m_1$ and overlap $\beta^{-a}\le m\le1$, with fixed positive $M$, $m_1$, and $a$. The clipping ratio obeys

$$
0\le\log R(u)
\le C V\left[\frac{(1+\log\beta)^2}{\beta}+u^4\right].
$$

At overlap zero mass the fieldwise estimates remain available, but the proof explicitly states that passage from the positive lower-mass denominator to the actual massless denominator still requires control of the bottom singular values. Uniform physical source ratios and Wilson tuning remain open.

## Long-strip result

The pure-gauge long-strip estimate gives, for an even periodic four-torus of side $n\ge4$ and $1\le\ell<n$, a $1$ by $\ell$ fundamental rectangle,

$$
\mathbb P_{\rm g}\left\{\|1-U_{1\times\ell}\|_{\rm op}\ge h\right\}
\le C\beta^{18\ell/n}\exp\left[-c\frac{\beta h^2}{\ell}\right].
$$

On the physical overlap torus $N=32\cdot3^j$ at zero mass, with $\beta/\log N$ in a fixed positive compact interval, it improves the original denominator and clipping estimates to

$$
\left|\log\frac{Z_0}{p(D(1))Z_{\rm g}}\right|
\le C V(1+\log\beta)^2\beta^{-2/3},
$$

and

$$
0\le\log R(u)
\le C V\left[(1+\log\beta)^2\beta^{-2/3}+u^4\right],
\qquad 0<u\le1.
$$

At fixed terminal resolution $b=N/32$, the proof also improves the bounded-rank overlap top density through a complementary exterior estimate. It concludes that at zero mass, with $u\to0$ and $\beta^{2/3}u^4/(1+\log\beta)^2\to\infty$,

$$
\lim\frac{\log R(u)}{Vu^4}=\frac3{4\pi^2}.
$$

The proof explicitly retains the remaining barrier: a bound on the entire normalized terminal source independent of fine volume under the same gauge law is not established. The pure transfer argument also does not establish reflection positivity after coupling the overlap fermion.

## Comparison with map 1.7.0

### C14

The unchanged C14 acceptance requires:

1. Physical-resolution infrared and source integrability for the selected observables and blocking norm.
2. Retention and control of near-zero quartets and topological saturation with weighted source coefficients or a valid low-moment or resolvent criterion.
3. For the chiral-pair route, uniform control of the near-zero expectation ratio and separated profile factor, or another proved normalization mechanism.

The transported resolvent controls the determinant and singular-value count fieldwise on an energy shell. The long-strip result supplies an improved overlap zero-mass denominator at the level of a vacuum scalar and fixed-rank terminal top density. These are genuine partial suppliers. They do not control the full physical source hierarchy after all gauge and fermion integrations. In particular, the total normalization errors retain factors proportional to $V(1+\log\beta)^2/\beta$ or $V(1+\log\beta)^2\beta^{-2/3}$, and the bottom-singular-value source ratio remains unresolved at overlap zero mass. The Wilson critical mass trajectory remains open.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No fractional increment is justified.

### C15

The unchanged C15 acceptance requires one complete quantitative blocking theorem containing small-field integration, its complement, massless source control, operator extraction, all next-step input constants, and preservation of source normalization and gauge covariance.

The resolvent and long-strip estimates provide determinant and pure-gauge or fixed-rank source bounds. They do not extract the complete generated interaction, verify every output parameter against the next-step domain, or preserve the full source normalization in one actual gauge-fermion blocking step. No C15 change is justified.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

### C16

The unchanged C16 acceptance requires a relevant and marginal recursion with a fixed physical renormalization condition, uniform nonperturbative remainders inside the one-step domain, and tuned bare parameters related to fixed physical data.

Neither proof constructs that recursion. The determinant comparison uses selected logarithmic mass windows and a free identity-link anchor. The long-strip massless denominator improvement does not provide a fixed positive physical renormalization condition or tuned trajectory.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No credit or status increase is supplied.

### C17

The unchanged C17 acceptance requires an arbitrary-depth quantitative induction with cutoff-independent constants, control of accumulated interactions, derivative losses, gauge domains, source rescalings, and summable fixed-physical-unit remainders.

The resolvent expansion is fieldwise and the long-strip estimate is a denominator comparison. Neither proves the complete interacting induction or uniform source tails through all scales. No C17 change is justified.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

### C18

The unchanged C18 acceptance requires:

1. Extraction of the extensive vacuum contribution and a bound on the remaining normalization in the same scale induction.
2. Uniform normalized retained source functionals after all gauge and fermion integrations.
3. Exclusion of an uncontrolled exponential-in-volume numerator or denominator loss in physical observables.

The new determinant estimates are normalized to identity-link free factors with total logarithmic errors that grow with $V$. The long-strip proof improves the overlap zero-mass lower anchor and the fixed-rank top density, but it explicitly leaves the full normalized terminal source independent of volume unresolved. No all-source numerator or denominator cancellation is proved. The pure transfer estimate is not a coupled overlap fermion reflection-positivity theorem.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No fractional increment is justified.

## Independent route decision

The common remaining barriers are complete physical source normalization, the bottom-singular-value or Schur-complement contribution, vacuum cancellation through the same multiscale induction, and a fixed physical renormalization trajectory. Wilson additionally lacks critical mass tuning. Overlap additionally lacks the complete massless terminal source ratio and coupled reflection-positivity result.

No material contradiction was found in the replayed finite identities. The proofs are correctly scoped as partial suppliers. Under the unchanged ledger, no gate closes, no status increases, and no nondefault grade is defensible.

| Gate | Wilson--Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C15, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C16, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C17, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C18, weight 1 | partial, $1/2$ | partial, $1/2$ | No change |

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer. Operator: Li Botao.
