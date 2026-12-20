# Independent technical audit of long Wilson thermal paths

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `2bcde819154a86d15390a706eab59620652c1d04`
Proof blob: `cd073306d9c0c65d87e03decc7053c9dac9c0b3f`
Checker blob: `33738fe8aca90cd5d2d5919eaed6ee1addfbec45`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_thermal_path_dec20.py
```

Output:

```text
PASS 39415
```

## Prefix action and continued kernels

The prefix rule $V_j(t)=P_{j-1}^{-1}e^{tX}P_{j-1}V_j$ gives $P_j(t)=e^{jtX}P_j$ and preserves product Haar through triangular invariance. The checker verifies prefix composition, inverse recovery, gauge covariance, and both neighboring-kernel orientations. The trace-order tests correctly retain noncommuting Fock and kinetic factors rather than commuting them.

The circle generator has integer Fourier frequencies, including winding paths. The construction of $Q$, with $h=\lfloor N/2\rfloor$ and $b=N-2h$, gives the correct eigenvalue powers. Jensen on each positive input eigenvector yields the $\lambda_i^N(\langle\widehat T\rangle/\lambda_i)^h$ term, and the output weights are precisely the spectral law of $\rho_s=(GG^\dagger)^N/Z_1$.

## Positive insertion and frequency separation

The lower bound in (4) follows from the spatial representation’s quadratic weight estimate and the fixed Fock factor at $Y$. It does not commute a Fock density through a translation. The scalar damping pays the $e^{-C_J\beta u^2L}$ comparison cost. The checker verifies the corresponding positive forms, trace identities, and noncommuting order.

The upper bound after transverse transfer uses modulus only after the signed trace and Schatten/Hölder control, then the cited parity comparison to obtain $Z_4$. This preserves the distinction between a signed trace and an absolute Pfaffian estimate. The path packing count $d=N^2\lfloor N/L\rfloor$ and $hd\ge N^4/(6L)$ are verified for the tested finite sizes.

For $u=\kappa/\beta$ and $z=e^{-\kappa kL/(4\beta)}$, the log lower bound on $|D_X|\ge kL/2$ and the upper bound on $Q$ give

$$
\operatorname{Tr}\rho_s\mathbf1_{\{|D_X|\ge kL/2\}}
\le C\left(\frac{\beta^{31/32}}{kN}
 +\frac{\beta}{kL}e^{-\kappa kL/(4\beta)}\right).
$$

The first exponent follows from $\log(Z_4/Z_1)\le CN^3\beta^{-1/32}$ divided by the $hdL/\beta\asymp N^4/\beta$ denominator. The checker verifies the frequency gaps, damping inequalities, and packing expansions.

The multiplication difference along the path has zero circle mean and hence connects only nonzero multiples of $L$. Therefore $P_0HP_0=0$ and Cauchy--Schwarz gives the square-root tail. This yields the stated total-variation estimate without a character expansion or spin-dimension factor. The extension to measurable coefficients in $U_{\rm out}$ is conditional on the uniform row norm from the spatial representation.

## Scope and unresolved inputs

The result applies to straight spatial paths, including one winding path, and to the stated row insertions. The multi-path extension requires the specified dependence on remaining links. It does not control temporal edge products, many time slices without separation, growing physical composite-source sums, or the absolute Pfaffian relative to $Z_1$. The proof also imports the spatial positive representation, the signed-pressure/parity comparison, the thermal transfer, and the exact parity rule; the finite checker cannot establish those analytic inputs or their continuum uniformity.

## Finding

`PASS 39415`. The exterior signs, prefix transport, positive insertion, noncommuting trace order, Haar/spectral frequency separation, path packing, and endpoint exponents are consistent. No concrete finite sign or power defect was found. The result is a conditional spatial-path total-variation estimate, not a complete physical source or continuum theorem. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
