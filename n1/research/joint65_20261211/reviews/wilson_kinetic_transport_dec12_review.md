# Independent AI technical review of Wilson kinetic transport

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) for the stated truncated spatial products and sums. Fix the bounds on the number of factors and derivative orders and use one common polynomial order for the resulting linear class. The Schatten estimate uses a positive fraction of a neutral thermal period on the stated output side. The unweighted inverse expressions are initially defined on finite harmonics.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/52b6cc54d56bb343f603652e13f6625dd2a5f034) `52b6cc54d56bb343f603652e13f6625dd2a5f034` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e8d2073ff18278934a85d0e9449c417afd1ec9a) `3e8d2073ff18278934a85d0e9449c417afd1ec9a`. The first two files are the only additions to the parent. The third is the mixed-moment theorem at the parent. The rest agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b9c82d1090e4070ee938f74c128929838f6ef85e) `b9c82d1090e4070ee938f74c128929838f6ef85e`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. The original physical thermal tails and the canonical transfer are inputs. Only the integer Fourier integral is used from the temporal-product kernel calculation.

| File | Git blob |
|---|---|
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `check_wilson_kinetic_transport_dec12.py` | `e2fc71d47312ce76f6fbc2b03fe789979e1ba80d` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md` | `dcd0d43e7e1cd4db97a6b1d91143fac2a4424d17` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |

## Domain and spectral placement

The full $L=K^{1/2}$ has strictly positive harmonic multipliers. At fixed cutoff it is smoothing and the span of finite Peter–Weyl sums is dense. A word of bounded path length, scaled elementary faces and finitely many angular derivatives preserves finite harmonic support. At fixed volume and length bound even a convergent coefficient sum has a common finite harmonic range on each such input. The same applies to the polynomial replacement. The two inverse placements in (1) therefore exist on this domain, including a fixed finite number of extra components.

The kinetic multipliers on inactive links cancel. From input eigenvalue $\lambda$ to output eigenvalue $\lambda'$ for $K$, the two factors in $E$ are $\sqrt{\lambda/\lambda'}$ and $\sqrt{\lambda'/\lambda}\,p(t',t)$, respectively. In particular
$$
 T E L=L B X K-L B K\mathcal P(X),\qquad
 T L\mathcal P(X)=L B K\mathcal P(X).
$$
This proves (2) in the stated order. Projection to the neutral output commutes with its transfer. An orthogonal projection on the input costs at most one in the ideal norm. The adjoint has the thermal power on the right. The extension of $L\mathcal P(X)$ at fixed cutoff follows from boundedness of $\mathcal P(X)^\dagger L$ by smoothing. The same argument controls the other outside differential factors in (2) at fixed cutoff. The proof never needs a bounded inverse of $L$ on the entire Hilbert space.

## Bands and the replacement

With the Pauli generators divided by two and $d_{e,j}$ divided by $\sqrt\beta$, the left Casimir is $l_e(l_e+2)/(4\beta)$. Adding $1/\beta$ after multiplying by four gives $(l_e+1)^2/\beta$. Every derivative preserves its entire representation block. Multiplication by a fundamental matrix changes the doubled spin by at most one and an adjoint changes it by at most two. Inverses have the same bounds. The constant in a scaled face has shift zero. Repeated links contribute with their full multiplicities even when a derivative occurs between them. This gives (4) both for the final shift and for every intermediate label relative to the output.

For fixed polynomial order, the exponential in (7) uses at most $2r+1$ Casimir differences. The order-$r$ formal quotient uses a bounded total polynomial degree because $\deg P_j\le2j$. Expansion thus costs a fixed polynomial in the number of active links. That number is at most a constant times $1+h$ on each term. Its polynomial cost is absorbed by the original exponential length bound with a smaller positive rate. Casimirs act on the specified sides of $X$. An added unchanged variable cancels in the formal quotient and contributes zero to $\Delta$. Extending lists to the union therefore proves linearity, without using that union for the probability estimate.

## Relative Bessel estimate

For integer $y$ the Fourier contour can be moved down by $iy/\beta$ because the sides cancel. Writing $w=x-iy/\sqrt\beta$ and $t=y^2/\beta$ gives the combined leading exponent $-(x^2+t)/2$. On the entire contour the real part after adding $t/2$ is
$$
 \beta(\cosh(y/\beta)-1)-t/2
 -\beta\cosh(y/\beta)(1-\cos(x/\sqrt\beta))
 \le C(\log\beta)^4/\beta-2x^2/\pi^2 .
$$
The tail past $(\log\beta)^2$ is smaller than every inverse power relative to $e^{-t/2}$. On the remaining interval the cosine remainder after order $r$ costs $C_r\beta^{-r-1}(1+|w|)^{2r+4}$. The leading correction is bounded by $C(1+\log\beta)^8/\beta$. The exponential coefficient at order $j$ has even degree at most $4j$ in $w$, giving the polynomial in (6) upon Gaussian integration.

I also derived the coefficients from the modified Bessel equation. For the formal factor multiplying $e^{-t/2}$ in $\sqrt{2\pi\beta}\,e^{-\beta}I_y(\beta)$, let $P_{j,k}$ be the coefficient of $t^k$ at order $j$, zero outside its range. Then $P_{0,0}=1$ and
$$
 2(j+k)P_{j,k}=(j+k-\tfrac12)^2 P_{j-1,k}
     -(j+k-1)P_{j-1,k-1}+\tfrac14 P_{j-1,k-2}.
$$
This gives $P_1(t)=(t^2-6t+3)/24$ and confirms the sign in the first correction.

On the low output band (4) puts both labels in the range of (6), with $|\Delta|\le C_D(1+\log\beta)^2/\sqrt\beta$. Truncating the exponential after $2r+1$ therefore costs a factor $\beta^{-r-1}$ times a fixed power of $1+\log\beta$. The omitted one-factor errors sum over at most $C_D\log\beta$ links with bounded products. On the indicated small circle in the formal variable the product of quotients is bounded uniformly because each numerator and denominator differs from one by at most $1/[4(1+|S|)]$. Cauchy's estimate controls the tail after total order $r$. In particular the weighted error (5) has the same inverse power and the square-root multiplier stays bounded.

## Schur and Schatten estimates

Each row and column of whole harmonic blocks has at most $3^{\sum b_e}$ entries by (4), a fixed power of $\beta$. All representation multiplicities are internal to the block norms. The elementary path and derivative bounds on intermediate labels give the exponent $b$ for $X$ independently of $r$. Thus the low-band Schur estimate is bounded by
$$
 C_{r,D}\beta^{b+c_D-r-1}(1+\log\beta)^{C'_{r,D}} .
$$
Choose $r$ with $r+1>A+b+c_D$. Left multiplication by $\rho^s$ costs one in Schatten $1/s$ for $s=a/N$.

On a high shell the Bessel recurrence and monotonicity give $1\le I_y/I_{y+1}\le1+2(y+1)/\beta$. At most $C_D\log\beta$ adjacent changes occur, all with $y\le u+1+C_D\log\beta$. The remaining Casimir factors in (7) cost a fixed polynomial, giving (8). In the shell maximum the active set belongs to one term.

For $s\le1/2$, apply scalar convexity with exponent $1/(2s)$ on each eigenvector of $Q\rho^{2s}Q$ in the range of $Q$. The trace of its power is at most $\operatorname{Tr}\rho Q$. For $s>1/2$ factor $\rho^s Q=\rho^{s-1/2}\rho^{1/2}Q$ and use Hölder with exponents $1/(s-1/2)$ and two. This proves the first bound of (9) without commutativity of $Q$ and $\rho$. The output shell commutes with the Gauss projector. A union over its links and the physical electric tail give (9) uniformly for $s\ge\theta>0$.

For $u>\sqrt\beta\log\beta$, the factor $c'_D\log\beta$ multiplying $\log(1+u/\beta)$ in (8) is eventually below $c_\theta u/2$. Up to $u=\beta$ the residual exponent is bounded above by $-c_\theta u^2/(4\beta)$, and beyond it by $-c_\theta u\log2/2$. Summing with the fixed polynomial factors gives every requested inverse power. The large-label decay also handles bounded $\beta$ intervals. This proves absolute Schatten convergence termwise, then summability with the original scalar coefficients. It gives no uniform estimate as $\theta$ tends to zero.

## Finite attacks

The pinned checker passed **2,211** exact assertions. My independent fixtures passed **4,432** additional assertions.

* **1,774** used the differential-equation coefficients and rational continued-fraction enclosures at $\beta=64,256,1024,4096$. Backward iteration of $I_{y+1}/I_y=\beta/[2(y+1)+\beta I_{y+2}/I_{y+1}]$ started between zero and one. The tested adjacent intervals had width below $10^{-38}$. I checked one- and three-link ratios through order four, unchanged variables and the weighted error. The absolute quotient errors in these examples were below $1/12$.
* **120** used polynomial harmonics of unit quaternions through doubled spin seven. Applying the Casimir and the product of all allowed shifted Casimir factors tested the normalization and entire band, including repeated adjoint factors, a scaled face difference and derivatives between factors.
* **770** used noncommuting rank-two compressions and four-state densities, including null directions. Exact integer powers and outward rational root bounds tested the Schatten inequalities on both sides of $s=1/2$, including $s=1$.
* **1,768** used rectangular eight-by-twelve insertions, two active links and unequal block multiplicities. Left and right Casimir actions, linearity, the multiplier in (5), transfer placement, projected placement and adjoints agreed. Swapping the input and output ratio in the adjoint test failed as expected.

The finite checks certify these fixtures. Uniform control of the thermal norm uses the analytic estimates above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
