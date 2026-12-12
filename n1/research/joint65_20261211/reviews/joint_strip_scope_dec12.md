# Independent scope review of the joint strip-pressure packet

Human operator: Li Botao.
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer. This is an independent scope review, not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issues: #270 and #305; Wilson--Majorana and adjoint-overlap routes.
Input main: `9cc248044e78044d4f25d7c2b365d0b67b80a875`.
Requested packet tip: `a68a5da0b93de2b262fb5eb0dbe3b623c63b4065`.
Corrected degree-law pin: `c2b816fc45a5525e8c9d244eb85c8acbcc54eab2`.
Current signed quartic extension: `05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4`.
Latest pressure-integral extension: `99c41189b1e7eebba252fb58771706ad2bfec58e`.
Final pressure quantifier pin: `d60c961bd7e1dedecddad16c665f0a551599f147`.
Current assessed tip: `d60c961bd7e1dedecddad16c665f0a551599f147` (nine proof/checker results including the corrected degree source).

No repository or ledger file was edited by this review. The branch adds seven initial proof/checker pairs, then the degree-law correction, the signed quartic Wilson pair, and the pressure-integral pair. The ledger blob is unchanged from main:

`247ea74b8bf2b5a803ebe017fe132760790d4cd4`.

## Decision

The finite checkers replay with the totals recorded below. The analytic results are valid at their stated pure-gauge, mass, degree, and cutoff scopes. They are substantive suppliers for C14 and C18 on both routes, and for the Wilson B08 interface, but they do not close any of those gates.

The central obstruction is physical scaling. With the packet's regime

$$
V=N^4,qquad q=\beta^{-1/3},qquad \frac{\beta}{\log N}\in[c_-,c_+],
$$

the physical inverse side $t=N^{-1}$ gives

$$
\frac qt=N\beta^{-1/3}\longrightarrow\infty,
$$

whereas the spectral and pressure laws require $q/t\to0$. Therefore the packet does not establish its degree law or source control at physical resolution. The packet itself states that it does not bound $R(1/N)$ and does not identify $W_k$ with a fixed physical source.

## Immutable source and checker pins

The seven initial proof files and their checkers are pinned as follows. The degree-law source uses the corrected blob at `c2b816f...`; its checker is unchanged from the requested tip.

| Result | Source commit | Source blob | Checker blob |
|---|---|---|---|
| `joint_strip_law_dec12.md` | `6e5b6762b4bffa3de8b90c625bcbe481766b7842` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` | `126003f84ab87e293a55948ddae942f8c3517889` |
| `joint_projected_residual_dec12.md` | `4c2e1fa2ab6ae98d240138b217c1178c38273a70` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` | `4ce26f080f3316691f9ba479ad897eccd88891ca` |
| `joint_spectral_kernel_dec12.md` | `ed070fb85cd0b5b54efc67d6a7165c95d2939790` | `3b871b3ca03f9f4b87c7788cb96c6f3da4a1df68` | `fd2a9a1e8442453446c641e4dc7e69be0471cf9d` |
| `joint_two_sided_trace_dec12.md` | `d5050662939f9eae94e5ea8c3ac930bc74ee2f63` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` | `0ed7ca44132de3fc0fcfbf4dccfbe063d6145210` |
| `wilson_clipped_rows_dec12.md` | `a3692eb1715cd1563bf41fe4c18118a5ec70b7e3` | `f734425ee6883558e5ac8af931435d0f700ccf2d` | `a6b21b74a7db3eed872fd097f47e1cad4f91a786` |
| `wilson_signed_comparison_dec12.md` | `cc081c029e029bc863b06ce40eb4480b15935abf` | `1b60d1049d5084f067b900aaf554094ca3f539dd` | `0e243d2f634436d497109c09ed1dac7ef0ac8c3c` |
| corrected `joint_degree_law_dec12.md` | `c2b816fc45a5525e8c9d244eb85c8acbcc54eab2` | `cc39d36f6873dd31a78242c4be8d948e5f96ad95` | `859936878db7011aab05717688bfa3c2348b54e4` |

The correction explicitly identifies the volume-normalized commutator contributions in the moving-cutoff projection error. It changes two lines of the degree-law source and does not change its checker.

The signed quartic extension is:

| Result | Commit | Source blob | Checker blob |
|---|---|---|---|
| `wilson_quartic_dec12.md` | `05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4` | `db2ced49704d3ae138cdd3ca7130e460e9a13f06` | `bbc5cf243e6c5ab3201036061a902647c9896871` |

The final pressure-integral extension is:

| Result | Commit | Source blob | Checker blob |
|---|---|---|---|
| `joint_pressure_integral_dec12.md` | `d60c961bd7e1dedecddad16c665f0a551599f147` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `f88a44bdf296480fe656a80fccf2b5f16eb6b58b` |

## Reproducible checker replay

From the repository root, replay the immutable bytes at the current tip. The degree-law source is corrected in the current tip; the other seven initial sources are inherited unchanged.

```sh
for f in \
  check_joint_degree_law_dec12.py \
  check_joint_projected_residual_dec12.py \
  check_joint_spectral_kernel_dec12.py \
  check_joint_strip_law_dec12.py \
  check_joint_two_sided_trace_dec12.py \
  check_wilson_clipped_rows_dec12.py \
  check_wilson_signed_comparison_dec12.py \
  check_wilson_quartic_dec12.py \
  check_joint_pressure_integral_dec12.py
do
  python3 -I -B - < <(git show d60c961bd7e1dedecddad16c665f0a551599f147:n1/research/joint65_20261211/$f)
done
```

The replay totals are:

| Checker | Total |
|---|---:|
| `check_joint_degree_law_dec12.py` | 26,855 |
| `check_joint_projected_residual_dec12.py` | 27,015 |
| `check_joint_spectral_kernel_dec12.py` | 6,544 |
| `check_joint_strip_law_dec12.py` | 54,248 |
| `check_joint_two_sided_trace_dec12.py` | 6,282 |
| `check_wilson_clipped_rows_dec12.py` | 13,986 |
| `check_wilson_signed_comparison_dec12.py` | 10,164 |
| `check_wilson_quartic_dec12.py` | 8,264 |
| `check_joint_pressure_integral_dec12.py` | 25,925 |

These finite checks test the displayed finite algebra, block filling, Gaussian products, projected identities, shell sums, interpolation and determinant inequalities. They do not evaluate the interacting Haar integral or prove any continuum, physical-resolution, or normalized source limit.

## Result-by-result scope

### 1. Joint strip law

The pure gauge probabilities separately satisfy the simultaneous temporal-increment bound

$$
\mathbb E_{\rm g}\exp\left(\sum_{j,e}t_{je}\cdot\Delta_{je}\right)
\le \exp\left[\frac1{2\beta}\sum_{j,e}|t_{je}|^2+C V_s(1+\log\beta)\right].
$$

The translated-strip consequence, uniformly over axis orders and lengths $1\le r<N$, is

$$
\sum_y|1-U_{1\times r}(y)|^2
\le C_BV\left(\frac r\beta+r^2\beta^{-5/3}\right),
$$

outside a pure-gauge exceptional set of probability at most $e^{-BV\beta^{-2/3}}$; the high-threshold part has the stated $C_BVr^2\beta^{-5/3}$ bound for $r\le2\beta^{1/3}$. The denominator here is the pure gauge partition $Z_{\rm g}$, separately for Wilson and overlap. No fermionic Pfaffian density occurs in this result. It supplies a gauge-history input, not C14/C18 normalization.

### 2. Projected residual and low-slot count

For Wilson and overlap, on the same pure-gauge event and simultaneously in the indicated mass intervals,

$$
\#\{\sigma_i(D_m)\le t\}\le C_BV(t^4+q^4),\qquad q=\beta^{-1/3}.
$$

The proof handles arbitrary field-dependent orthogonal compressions and exact kernels without using an inverse at zero. This is a strong low-spectrum supplier. Its exceptional probability is pure gauge, and the proof explicitly says that a physical-normalization conversion and matching asymptotic coefficient require further estimates.

### 3. Sharp displaced spectral kernel

For $t\to0$, $q/t\to0$, and $m/t\to\alpha$, the transported projection converges in the original color frames on the pure-gauge event. Its normalized trace is

$$
\frac{\operatorname{Tr}\Pi_t}{Vt^4}\to
(1-\alpha^2)_+^2
\begin{cases}
3/(8\pi^2)&\text{Wilson},\\
6/\pi^2&\text{adjoint overlap}.
\end{cases}
$$

The limit is not integrated against a signed fermion density. It is therefore not a physical vacuum source-integrability theorem.

### 4. Two-sided trace and local Wilson mass derivative

For $d=\max(s,m,0)>0$ the transported inverse estimates give

$$
V^{-1}|\operatorname{Tr}J_0(G_s-G_{{\rm f},s})|
\le C_B\left[\beta^{-1}(1+\log\beta)+\frac{q^4}{d}\right],
$$

and the sign-difference bound with $\beta^{-1}+q^4/d$. The integrated form retains the term $q^4\log(t/u)$; it cannot be removed by sending the lower endpoint to zero. The Wilson-only local derivative estimate is

$$
\frac1V\left|\partial_m\log P_m-\partial_m\log p_{m,\mathrm f}\right|
\le C_B\left(q^2+\frac1{Vm}\right),
$$

for positive $m$, with no positive-mass bound at $m=0$ on an individual field. These are resolvent and derivative suppliers, not a complete source normalization.

### 5. Degree law and low spectral pressure

For the original oriented coefficient $p_m$ and $Z_m=\int p_m\,d\mu_\beta$, the packet defines

$$
W_k=\prod_{i>k\ \mathrm{skew\ pairs}}\sigma_i,qquad
C_m(s)=\max_{0\le k\le6V}s^kW_k,qquad
R(s)=Z_m^{-1}\int C_m(s)\,d\mu_\beta.
$$

At $m/t\to\alpha$, $q/t\to0$, the clipped pressure law is

$$
\frac1{Vt^4}\log\frac{R(yt)}{R(q)}\to
H_\alpha(y),
$$

where

$$
H_\alpha(y)=\frac c2\int_0^y(x^2-\alpha^2)_+^2\frac{dx}{x},
$$

with $c=3/(8\pi^2)$ for Wilson and $c=6/\pi^2$ for overlap. For $k/(Vt^4)\to d>0$, the maximizing scale is

$$
y_d=\sqrt{\alpha^2+\sqrt{2d/c}},
$$

and the pressure has the stated $H_\alpha(y_d)-d\log y_d$ limit. The degree $k$ counts skew pairs, while the low-slot count counts complex slots.

The original divisor is retained formally, but its replacement by one is proved only in the listed restricted regimes. In particular, on overlap it requires

$$
\beta^{-1-1/220}=o(t^4),
$$

and the proof explicitly does not bound $R(1/N)$ or identify $W_k$ with a fixed physical source. The final pressure-integral result sharpens the sufficient exponent to $1+1/220$. At $t=N^{-1}$ this condition still fails under $\beta/\log N\in[c_-,c_+]$ because $N^4/\beta^{1+1/220}$ tends to infinity. The required $q/t\to0$ condition also fails, as shown at the beginning of this review.

### 6. Wilson clipped rows

For every field and every source degree $0\le k\le6V$, the exact skew-block filling gives

$$
|I_m(H)|\le C(u)\Pr(M\le k)(5+b/u)^k
\prod_{i=1}^{2k}\|H_iB_1^{-1/2}\|_2,
$$

with the stated $L^{4/3}$ and $u^{-1/2}L^2$ row bounds, including exact kernels and saturated coefficients. Local link variation and source derivatives retain the same clipped factor.

The integrated price remains

$$
\frac1{Z_m}\int C(u)\,d\mu_\beta,
$$

and the proof states that no sign condition on $P_m$ is obtained. Thus this does not close Wilson C14 or C18.

### 7. Wilson signed comparison

For $N^{-2}\le a\le M_0q^2$, $|m|\le a$, and bounded complex site mass perturbations, the positive anchor at mass $a$ gives a moment bound for the full source polynomial. It implies

$$
1\le\frac{\int|P_m|\,d\mu_\beta}{Z_m}
\le\exp(C_{M_0}Va\beta^{-2/3}).
$$

At $a=M/\beta$ this exponent is $C_MV\beta^{-5/3}$, which diverges along $V=N^4$, $\beta/\log N\in[c_-,c_+]$. The positive-anchor exceptional event is not the original signed law. The source consequence therefore retains the explicit open condition: a cutoff-independent physical-resolution bound and an actual Ward-mass choice.

## Signed quartic Wilson extension

The later commit `05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4` extends the signed comparison through negative masses of order $q$ using a fourth-order Taylor polynomial and two exceptional scales. For $q\le a\to0$, $|m|\le a$, it proves

$$
\left|\log(Z_m/Z_a)-f(m)+f(a)\right|\le CVa^4(1+\log(1/a))^2,
$$

and

$$
0\le\log\frac{\int C_m(a)\,d\mu_\beta}{Z_m}
\le CVa^4(1+\log(1/a))^2.
$$

It also proves the derivative bound $|\partial_m\log Z_m-f'(m)|\le CVa^2(1+\log(1/a))$. At $a=q$, the denominator comparison is valid through negative cube-root mass, but its cost is

$$
Va^4(1+\log(1/a))^2
=V\beta^{-4/3}(1+\tfrac13\log\beta)^2,
$$

which is not bounded along the joint thermodynamic regime. The extension improves the signed Wilson supplier and removes a divisibility restriction; it does not provide a uniform physical source ratio or identify the B08 critical trajectory.

## Signed pressure integral and sharper overlap comparison

The final pressure result, with its explicit sufficiently-large-$N$ quantifier, is pinned at `d60c961bd7e1dedecddad16c665f0a551599f147`. It defines the route-specific convergent momentum integral $a(m)$ from the Wilson or overlap second link derivative and proves

$$
\left|\frac{\beta}{V}\log\frac{Z_m}{Z_{\rm g}p_{m,\mathrm f}}-a(m)\right|
\le C\beta^{-1/220}
$$

on the stated Wilson shrinking negative-mass interval and the full overlap interval. It also proves

$$
0\le\frac1V\log\mathbb E_{\rm g}
\left(\frac{Z_{\rm g}C_m(\beta^{-1})}{Z_m}\right)^p
\le C_p\beta^{-1-1/220}.
$$

For Wilson, the quartic comparison supplies the signed lower bound. For overlap, the uncapping event has probability at least $\exp[-CV\beta^{-51/50}]$ and intersects the pressure good event. The checker total is 25,925.

This is a genuine pressure-density improvement and sharpens the sufficient overlap replacement condition in the degree law to $\beta^{-1-1/220}=o(t^4)$. It remains an extensive per-volume estimate, not a cutoff-independent bound on the full ratio. At $t=N^{-1}$, the exponent $V\beta^{-1-1/220}$ diverges, and the proof explicitly leaves the bounded physical terminal ratio unresolved. The momentum pressure integral does not supply normalized retained source functionals or the B08 tuning/source identification.

## Ledger comparison

The actual ledger is byte-identical at main and the current tip. Its route records are:

| Gate | Wilson--Majorana | Adjoint overlap | Independent consequence |
|---|---|---|---|
| C14 | Partial, default $1/2$ | Partial, default $1/2$ | The packet supplies low-slot counts, clipped source minors and conditional pressure laws, but no cutoff-uniform physical-resolution source integrability or complete denominator ratio. |
| C18 | Partial, default $1/2$ | Partial, default $1/2$ | The packet supplies pure-gauge pressure/strip estimates and selected low-degree vacuum laws, but no complete extensive vacuum extraction and normalized retained-source control along the induction. |
| B08 (refined parent; not an atomic gate) | Parent conjunction remains open on Wilson; parent conjunction remains partial on overlap | The ledger credits refined leaves only: Wilson B08.1--B08.2 are closed while B08.3--B08.5 remain incomplete; overlap B08.1--B08.4 are closed while B08.5 is partial. | The new packet supplies no parent completion. Wilson tuning/trajectory/source identification remain open. Overlap B08.5 still lacks locality, higher physical-source uniformity and local soft-mass identification. |

No score, acceptance criterion, route status, or ledger field changes. The packet is a conditional supplier only; it does not establish a Wilson or overlap interacting continuum construction, a full physical Ward limit, or supersymmetry closure.

Signed scope assessment: **OpenAI GPT-5.6 Luna**, distinct internal GPT reviewer.
