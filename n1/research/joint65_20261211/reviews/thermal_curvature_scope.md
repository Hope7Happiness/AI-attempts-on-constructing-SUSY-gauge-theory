# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. This is an independent internal AI review from a model family different from the GPT-6 authors. Operator: Li Botao.

The named input main is `b9704aa5c4f0916506e6bb999584323ffc5ae4c4`. The thermal pressure and response commit is `03f8830384eb6d0e47555ed9737eca7ab4a9c1fe`, whose parent is the named input main. The averaged curvature and low-mode count commit is `c7b8750ec0cad6f0d9870264be29ee328474884b`, whose parent is the thermal commit. No repository file, ledger, or score is changed by this review.

## Exact evidence pins

At commit `03f8830384eb6d0e47555ed9737eca7ab4a9c1fe`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `n1/research/joint65_20261211/check_thermal_mass_response_dec12.py` | `ad342112592fed786a071c9de99d36b4fa8a0c87` |

At commit `c7b8750ec0cad6f0d9870264be29ee328474884b`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `n1/research/joint65_20261211/check_averaged_curvature_count_dec12.py` | `af0bf26515f0a0f380e64bef0bed8ba01ba85d03` |

Read-only replay on the child checkout gives:

```text
python3 -I -B n1/research/joint65_20261211/check_thermal_mass_response_dec12.py
97803 finite identities passed
python3 -I -B n1/research/joint65_20261211/check_averaged_curvature_count_dec12.py
19235 finite identities passed
```

The checkers verify finite algebra, determinant, path, form-bound, and counting identities. They do not evaluate the full interacting thermal integrals or supply a multiscale induction.

## Thermal pressure and mass response

The proof retains the original signed Wilson integral and the original positive overlap integral. With

$$
N=32\cdot3^j,\qquad V=N^4,\qquad \frac{\beta}{\log N}\ \text{in a fixed positive compact interval},
$$

and the same mass in the interacting and identity-link free matrices, it proves

$$
\frac1V\left|\log\frac{Z_m}{Z_{\rm g}\,p(D_m(1))}\right|
\le
\begin{cases}
C_J\beta^{-1/10}&\text{Wilson},\\
C(1+\log\beta)/\sqrt\beta&\text{overlap}.
\end{cases}
$$

The Wilson bound holds uniformly for every compact $J\Subset(-1,\infty)$, including a fixed negative-mass interval. The overlap bound holds for $0\le m\le1$. The proof keeps the oriented Majorana coefficient and does not replace the signed Wilson denominator by an absolute value.

The small-torus argument transfers the comparison to the original large torus. The link framing and winding estimates control all retained links. The Wilson determinant comparison gives a real free sign on the nonexceptional set for masses away from a shrinking neighborhood of zero. The signed mass inequality then covers the remaining mass interval. This removes a sign restriction from the stated pressure comparison, but it does not produce a positive Wilson probability law or a Wilson critical mass.

The proof also gives the connected Wilson mass response. With $\tau=\log(1+m)$ and the original signed expectation,

$$
\left|
-\frac{1+m}{V}\langle\Sigma\rangle_m
-\frac{6(1+m)}{V}\sum_{\substack{k\ \mathrm{thermal\ momenta}}}
\frac{m+\sum_{i\ \mathrm{axes}}(1-\cos k_i)}{q_m(k)^2}
\right|\le C_J\beta^{-1/20}.
$$

It further bounds the integrated trace-distance response of the kinetic-centered state $\rho_m$ between two masses in $J$:

$$
\frac1V\int_{\tau_1}^{\tau_2}\|\partial_\tau\rho_m\|_1^2\,d\tau
\le\frac1V\int_{\tau_1}^{\tau_2}
\left[(1+m)^2\langle\Sigma;\Sigma\rangle_m-(1+m)\langle\Sigma\rangle_m\right]d\tau
=\left[\frac1V\partial_\tau\log p(D_m(1))\right]_{\tau_1}^{\tau_2}+\mathrm{error},
\qquad |\mathrm{error}|\le C_J\beta^{-1/20}.
$$

This is a state-response estimate with the scalar contact present. The proof explicitly does not bound curvature at a specified mass. Its original pressure error still permits a divergent total logarithmic loss. Physical source ratios, the Wilson critical trajectory, and the complete complex normalization budget remain open.

## Averaged curvature and low-mode count

The second proof averages the signed path remainder before applying min--max. Outside a clipped event $\mathcal B$, simultaneously for all $t\ge0$ it proves

$$
\frac{K_t(D_W(m))}{V}
\le C_{A,J}\left[(t^2-m^2)_+^2+N^{-4}+\frac{\eta}{\beta}\right],
\qquad m\in J\Subset(-1,\infty),
$$

and

$$
\frac{K_t(D)}{V}
\le C_A\left[t^4+N^{-4}+\frac{\eta}{\beta}\right]
\qquad\text{for overlap}.
$$

Here $K_t$ counts all singular values at most $t$, with multiplicity and including the kernel. The event is also chosen so that, for $0<u'\le\eta^{1/4}$,

$$
\frac1{Z_m}\int_{\mathcal B}C(u')\,d\mu_\beta\le e^{-AV\eta}.
$$

The construction retains exact zeros, topological sectors, all cross contacts, and the mixed source words supplied by the preceding proof. The signed Wilson statement on negative mass is an absolute estimate on the exceptional event in signed units. It is not a proof that the original Wilson fieldwise law is positive.

The analytic chain is substantial. The covariant pair remainder $\mathcal K$ is retained with its sign. Open-box translated partitions control its compressed constant mode and boundary strips. A form bound gives, for fixed $\epsilon>0$, a nonnegative site potential $B_\epsilon$ satisfying

$$
|\langle\psi,\mathcal K\psi\rangle|+\|\mathcal K\psi\|^2
\le\epsilon\langle\psi,L\psi\rangle
+\sum_{x\ \mathrm{sites}}B_\epsilon(x)|\psi(x)|^2,
\qquad
\sum_{x\ \mathrm{sites}}B_\epsilon(x)^2\le C_{B,\epsilon}\frac{V\eta}{\beta}.
$$

Min--max and the heat estimate then give the simultaneous singular-value bounds. This improves the operator-level low-mode information and reaches the threshold contribution $\eta/\beta$. It does not by itself bound the source coefficient attached to each singular sector after the full gauge and fermion integrations.

For overlap, the proof additionally obtains, for $m_N\downarrow0$ with $\beta m_N^2/\eta\to\infty$,

$$
\lim_{j\to\infty}\left.\frac1{3V}\partial_{m^2}\log Z_m\right|_{m=m_N}
=\int_{[-\pi,\pi]^4}\frac{1-\sigma(k)^2}{\sigma(k)^2}\frac{d^4k}{(2\pi)^4}.
$$

For fixed $0<M_1<M_2$ it also gives

$$
0\le\frac1{3V}\log\frac{Z_{M_2/N}}{Z_{M_1/N}}
\le\frac{C(M_2^2-M_1^2)}{N^2}
+C\frac\eta\beta\log\frac{M_2^2}{M_1^2}.
$$

The remaining count error has absolute dimension bounded by a term containing $V\eta/\beta$. Integrating the derivative estimate down to zero therefore incurs a divergent logarithm. The physical overlap terminal source ratio and uniform normalization of every retained word remain open. The Wilson critical mass remains open.

## Comparison with map 1.7.0

### C14

Map 1.7.0 requires:

1. The physical-resolution infrared and source-integrability estimate for the selected observables and blocking norm.
2. Retention and control of near-zero quartets and topological saturation with weighted source coefficients or a valid low-moment or resolvent criterion.
3. For the chiral-pair route, uniform control of the near-zero expectation ratio and separated profile factor, or another proved normalization mechanism.

The new low-mode count is a genuine operator-level and exceptional-set supplier. It retains kernels and sectors and gives a uniform bound on the number of small singular values. The source integral still has a clipping event and a good-event remainder. The mass response does not close the source coefficient normalization. The overlap derivative still loses a logarithm when continued to the physical endpoint. The Wilson estimate still has no critical mass trajectory. These facts do not establish the full physical-resolution source integrability required by C14.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

### C18

Map 1.7.0 requires:

1. Extraction of the extensive vacuum contribution and a bound on the remaining normalization in the same scale induction.
2. Uniform bounds for normalized retained source functionals after all gauge and fermion integrations.
3. Exclusion of an uncontrolled exponential-in-volume numerator or denominator loss in physical observables.

The same-mass pressure comparison normalizes against the identity-link free matrix only per unit volume. Its total logarithmic error is not bounded uniformly along the physical refinement. The connected state-response estimate retains the scalar contact and does not bound a fixed-mass curvature or the complete source scalar. The curvature count suppresses the exceptional event and controls operator low-mode multiplicity, but it does not normalize every retained source functional on the good event. The overlap endpoint integration explicitly retains a divergent logarithmic obstruction. C18 therefore remains open beyond its existing partial supplier evidence.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$.

### C16 and nondefault grades

These commits do not solve the relevant and marginal recursion with a fixed physical renormalization condition. They do not prove a uniform interacting remainder through arbitrary ultraviolet depth or relate tuned bare parameters to fixed physical data. No C16 credit is supplied by this work, and its existing route grades remain unchanged. No nondefault grade is justified for C14 or C18.

## Route-by-route decision

| Gate | Wilson--Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C18, weight 1 | partial, $1/2$ | partial, $1/2$ | No change |
| C16, not supplied here | existing grade unchanged | existing grade unchanged | No credit from these commits |

The pressure, mass-response, averaged-curvature, and low-mode-count results are accepted as substantial partial suppliers within their stated scopes. They do not close C14 or C18 and do not justify a nondefault grade. The existing ledger grades remain unchanged on both routes.

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer. Operator: Li Botao.
