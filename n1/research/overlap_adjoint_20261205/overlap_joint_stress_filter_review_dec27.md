# Scientific review of the complex profiles and growing moment systems

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2, E12.2 and E13.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct
same-family internal AI reviewer. I previously reviewed
Surface, Strip, Freedom, Measured and Transport.

**ACCEPT [Filter §§1–3, (1)–(5)](overlap_joint_stress_filter_dec27.md)**
at **aa3664da5e10754451ca3e77d5b57a7651e5b7f6**.
All four inputs agree on disk and at
**ba41bd26b6ee11c93d2eab9a9ee590c0eeb52575**.
Norm charges and Operators agree also with input
main **6de947949c5d315ea0881985a37ab59bda31f45f**.

I retain the assumptions of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120 including Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the adjoint
inputs for the completed products.
[Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
fixes the almost-everywhere coupling choice with
$e=0$. Keep the massless adjoint Majorana overlap,
periodic fundamental $SU(2)$ links, four antiperiodic
spin axes, zero angle, trivial imposed center, all
saturations and the original vacuum denominator.
The cutoff limit at fixed period precedes the
selected period limit.

## 1. Exponential type and derivatives

I checked [Norm charges (4)–(8), Lemma 2 and §4](overlap_norm_charges_dec26.md)
**1e98715c10fbfb5ad50f63ccba0405e9e37b9994**
with the new widths and argument $z=RE$ of Filter (1).
For fixed $p\ge1$, $1<\sigma\le9/8$ and
$8/9\le\alpha=1/\sigma<1$. The sinc product
converges normally on compact sets since the tail
differences from one are summable there. The first
$\lfloor c|z|^\alpha\rfloor$ factors each give
$e^{-1}$ beyond their exponential type bounds.
For the remaining entire multiplier,
$$
 \frac{|\cos\sqrt{Mz-b^2}|}{\cosh b}
 \le 2\exp\big(\sqrt{M|z|+b^2}-b\big)
 \le 2\exp\sqrt{M|z|}.
$$
The maximum of $\sqrt{Mu}-cu^\alpha/2$
occurs at $u=(\sqrt M/(c\alpha))^{1/(\alpha-1/2)}$
and equals $c(\alpha-1/2)u^\alpha$ there.
Its power in $M$ is $\alpha/(2\alpha-1)=1/(2-\sigma)$.
The remaining decay $e^{-c|z|^\alpha/2}$ gives
every polynomial order in Paley–Wiener–Schwartz
for each $R$, with type $\theta R$ in $E$.
The value at zero is exactly one.

The inverse transform of the $j$th derivative
costs $R^{-j-1}$ times the integral with $|z|^j$.
One half of the remaining decay gives
$(4j/(c\alpha e))^{j/\alpha}\le C^j(j!)^\sigma$
for $j\ge1$, with bound one for $j=0$.
The other half is integrable independently of
$j,R$. Multiplication by $2\theta R$ proves (2).

## 2. Vacuum estimate for all derivative orders

[Surface (1), (3)](overlap_joint_stress_surface_dec27.md)
**017fbb06adc8c1a9036107fe507a005e3f1ee0c5**
allows complex tests and all rows. The spectral
weight is $E^{3-2\gamma}$ with $\gamma=0$ for
the even fields and $1/2$ for the odd fields.
Each time derivative contributes $-\mathrm iE$.
At $0\le E\le E_0/R=R^{-(p+2)}$ the multiplier
is bounded by one. The volume of the momentum
ball gives three powers of its radius. Relative
to the claimed squared power $-2p-2l-2j$ the
excess exponent is
$$
   6+2p-(p+2)(6-2\gamma)-2(p+1)j
      \le -4-3p-2(p+1)j .
$$
This uses only finite mass measure near zero.
Above this threshold $1/\cosh b\le 2R^{-p-2}$.
The transform of the spatial profile has squared
integral bounded by $C R^{3-2l}$. Use the preceding
factorial estimate on $(RE)^j$ and the remaining
decay for the shell power, $(1+E)^{2k}$ and the
polynomial mass growth, since $RE\ge E\ge m$.
The excess exponent here is $-4+2\gamma\le-3$.
Both bounds are uniform in $j$ after the displayed
factorial and exponential in $j$ in (3) are extracted.

Both chiralities use the **same** profile.
[Operators (4)–(5) and Theorem 2](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
gives the conjugate profile for the Hilbert adjoint,
whose positive-energy transform samples the original
negative axis. The estimate in (3) gives no decay
assertion there.

## 3. Growth and moments

For $n=\lceil R^{2(p+1)}\rceil$ the ratio
$M^{1/(2-\sigma)}/n$ tends to zero because the
positive power difference is
$$
  2(p+1)-\frac{p+1}{2-\sigma}
     =\frac{(p+1)(3-2\sigma)}{2-\sigma}>0.
$$
With $r$ fixed, $(n+j)!/n!\le(n+r)^r$ for
$0\le j\le r$, and $(n!)^{\sigma-1}\le
(2R^{1/2})^n$. Hence the logarithm of the first
left side of Filter (4) divided by $n\log R$
has upper limit at most $-1/2$. This proves the
stated $-1/4$ bound. The ratio of two successive
Taylor majorants is at most $2C/\sqrt R$.
The initial term is one.

For each of the two coordinates of
[Ends (3)–(7)](overlap_joint_stress_ends_dec27.md)
**70b2c09524ae103d6f4f09968730a8ff6917d5c0**,
the positive lower bound on the smaller interval
lets one choose samples bounded by $C\sqrt n$
times the weighted polynomial norm. Samples $i,j$
are separated by at least $c_1|i-j|/n$.
Thus the inverse Lagrange denominator is bounded by
$$
  \left(\frac n{c_1}\right)^{n-1}
      \frac{\binom{n-1}{i-1}}{(n-1)!}
        \le C^n .
$$
A fixed derivative of order $k$ of the numerator
costs at most $n^k$ times a fixed exponential
on the larger compact interval. The interpolation
sum and sampling factor are absorbed by enlarging
$C_k$. The representing polynomial for evaluation
at zero has norm equal to that functional's norm,
at most $C^n$. Multiplying by the fixed smooth
bump gives (5) in each coordinate, with the
same strict time margins for every $n$.

I checked 8,200 spectral and growth cases and
5,050 Lagrange denominator bounds in exact
arithmetic. On two intervals I solved the moment
systems through size 16 with polynomial weights
$u^B(1-u)^B$ in the affine coordinate $0\le u\le1$
for $B=2,6$. All 544 moment values agreed exactly.
These finite examples test the polynomial algebra.
The smoothness assertion uses the smooth bump
in the proof. The 928 [Norm charges checks](check_overlap_norm_charges_dec26.py)
**1a22e4103af95a8e83bdfac8ef62021fa3849283**
also passed.

The estimates allow fixed graph order and fixed $p$.
They do not turn constants for a fixed time profile
in Ends into uniform constants for the growing
moment systems. I assign no grade or formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
