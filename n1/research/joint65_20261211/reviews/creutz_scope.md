# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. This is an independent internal AI review from a model family different from the GPT-6 authors. Operator: Li Botao.

The reviewed proof head is `940d35d6940f4b633e14038a24a0a79726f1aec8`, whose parent and named input main are `bd90f3b276f005664e51824c187ce37bf34cb9d9`. The separate mixed-stop addition is `075794e03b78257236a7b296254582252ad772bb`, with parent `940d35d6940f4b633e14038a24a0a79726f1aec8`. No repository file, ledger, or score is changed by this review.

## Exact evidence pins

At commit `940d35d6940f4b633e14038a24a0a79726f1aec8`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `n1/research/joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `n1/research/joint65_20261211/check_creutz_response_dec12.py` | `96ef0def873ca39109b4cc8e881b793f31b87e4e` |

At commit `075794e03b78257236a7b296254582252ad772bb`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |
| `n1/research/joint65_20261211/check_mixed_stop_exclusion_dec12.py` | `83f67a0fe07c23d4660013717bf7fe1473076404` |

Read-only replay on the child checkout gives:

```text
python3 -I -B n1/research/joint65_20261211/check_creutz_response_dec12.py
194046 finite identities passed
python3 -I -B n1/research/joint65_20261211/check_mixed_stop_exclusion_dec12.py
40395 finite identities passed
```

These are finite algebra and arithmetic checks. They do not evaluate the full interacting thermal integrals.

## What the proof establishes

The Creutz result is an actual-integral statement for both routes. With

$$
N=32\cdot 3^j,\qquad V=N^4,\qquad u=\frac{\beta}{\log N},\qquad R=\left\lfloor(\log N)^{1/144}\right\rfloor,
$$

and $u$ in a fixed compact subinterval of the positive real axis, it proves

$$
H_N(u)=-R^2\log N\log\frac{\langle W_{R+1,R+1}\rangle\langle W_{R,R}\rangle}{\langle W_{R+1,R}\rangle\langle W_{R,R+1}\rangle},
$$

$$
\left|H_N(u)-\frac{3(2+\pi)}{4\pi^2u}\right|\le \frac{C_M}{R}.
$$

The Wilson calculation retains the signed mass integral with $|m|\le M/\beta$. The overlap calculation retains the complete index sectors and its massless half-overlap normalization. Open-box Gaussian control, pure-gauge pressure estimates, a marked source integral, the free Green-function mixed difference, and a common measured target $y_N$ are all present.

The mixed-stop addition extends the exceptional-set estimate. With

$$
\eta=\frac{1+\log\beta}{\lfloor\beta^{1/12}\rfloor},\qquad d_N=\left\lfloor\frac{V\eta}{\log N}\right\rfloor,
$$

it includes all retained coordinates at widths from $b_*$ through $N/32$, together with at most $d_N$ earlier microscopic coordinates. For the event $\mathcal B$ where one of the rectangle inequalities fails in any coordinate plane, it proves, for fixed $q\ge0$ and $A>0$,

$$
\frac1Z\int_{\mathcal B}
\sum_{\substack{J\ \mathrm{all\ subsets}\\\mathrm{widths}\ \ge b_*}}
\sum_{\substack{F\ \mathrm{earlier\ subsets}\ |F|\le d_N}}
N^{q|F|}|I_{J,F}(U)|\,d\mu_\beta(U)
\le e^{-AV\eta}.
$$

This is a genuine supplier for exceptional-set suppression, including products across later stops and growing microscopic words. It is not a bound on the complementary good event. It gives no lower bound for a Ward determinant and no zero-occupation bound in the overlap terminal test.

The signed Wilson surface result gives finite-volume pressure control for every compact mass interval contained in $(-1,\infty)$, two-sided transfer bounds, spectral endpoint removal of volume terms, and a logarithmic-family pressure estimate on $|m|\le M/\beta$ with error bounded by

$$
C_M\frac{1+\log\beta}{\beta^{1/12}}.
$$

Its explicit limitation is decisive for C18. At fixed physical side it still permits an absolute logarithmic remainder of order $N^3$ before source insertions. The vacuum comparison alone therefore does not bound the physical source ratios.

## Comparison with map 1.7.0

### C14

Map 1.7.0 requires all three of the following:

1. A physical-resolution infrared and source-integrability estimate for the selected observables and blocking norm.
2. Retention and control of near-zero quartets and topological saturation using weighted source coefficients or a valid low-moment or resolvent criterion.
3. For the chiral-pair route, uniform control of the near-zero expectation ratio and separated profile factor, or another proved normalization mechanism.

The Creutz estimate is a restricted gauge observable at a logarithmic weak-coupling scale. The exceptional estimate controls the bad event in vacuum units. The proof does not control all source words on the good event. Wilson still has no critical mass trajectory or Wilson critical Ward zero. The overlap Ward fit with $\delta_N(0)\ne0$ and $\mathfrak m_N(0)=0$ is not a uniform near-zero expectation-ratio theorem under the original law. The complete sectors and saturation data are retained, but the required uniform source normalization is not proved.

Decision: Wilson–Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

### C16

Map 1.7.0 requires all three of the following:

1. The relevant and marginal recursion must be solved with an explicit renormalization condition at a fixed physical scale.
2. The nonperturbative remainder must be uniformly bounded and the coupling must remain in the domain required by the one-step theorem.
3. Every tuned bare parameter must be related to fixed physical data. An arbitrarily chosen logarithmic coupling path is insufficient.

The common $y_N$ is a common measured target with separate bare couplings. It is not a common renormalization condition at a fixed positive physical length. At fixed physical box side, the measured length tends to zero. The mesoscopic widths and free Green-function calculation do not provide an arbitrary-depth interacting recursion, generated-interaction bounds, or a one-step domain invariant under that recursion. The Wilson result also does not select a critical mass trajectory.

Decision: Wilson–Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

### C18

Map 1.7.0 requires all three of the following:

1. The extensive vacuum contribution must be extracted and the remaining normalization bounded in the same scale induction.
2. Normalized retained source functionals must inherit uniform bounds after all gauge and fermion integrations.
3. An uncontrolled exponential-in-volume numerator or denominator loss must be excluded from physical observables.

The pressure theorem supplies a fixed-parameter vacuum comparison and the mixed-stop result suppresses a specified exceptional contribution. Neither result extracts the complete source scalar through the same induction. Neither result controls the retained source functionals on the good event after all integrations. The explicit $N^3$ vacuum remainder and the absence of a full source-ratio estimate leave the normalization gate open. The Creutz calibration also does not establish a fixed positive physical scale.

Decision: Wilson–Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

## Route-by-route grade ledger decision

| Gate | Wilson–Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C16, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C18, weight 1 | partial, $1/2$ | partial, $1/2$ | No change |

The new mixed-stop proof is accepted as a bounded exceptional-set supplier within its stated scope. It does not justify a nondefault grade for C14 or C18, and it does not supply C16 evidence. No grade change is justified on either route.

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer. Operator: Li Botao.
