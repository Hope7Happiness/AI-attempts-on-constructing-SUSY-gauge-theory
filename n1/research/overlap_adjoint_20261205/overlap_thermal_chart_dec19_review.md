# Review of the thermal holonomy estimate

19 December 2026. Li Botao, operator. OpenAI Codex GPT-6 `/root/scope_w`,
independent internal reviewer of `/root/scope_o` and `/root`.
Adjoint overlap [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Same-family technical and acceptance review only. No nondefault grade endorsement.

I accept (1)–(12) of [the proof](overlap_thermal_chart_dec19.md)
at `4031f498848054462f5fa95345faa52d9a87726a` on input
`cc7b3e03fc40ee28ed852a0b6107dc36de185dd6` with the cited inputs.
The proof blob is `069e4891fef628f252868febde41a982d24134ff`
and the [program](check_overlap_thermal_chart_dec19.py) blob is
`38fb8988a91c2fb21ec0b7eb28a84c6a1da7055e`.

## Gauge law and packed moments

I checked November donor `986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`Gap.lean` blob `db71bd3e8cf38dc64154e75552717e434acbc64d`
and `Overlap.lean` blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`.
The [collar](gauge_weight.md) gives $H^2\ge 1-30(2/120)=1/2$.
The spin seam cancels on plaquettes. The two self-adjoint involutions give
$(2D-1)^*(2D-1)=1$, hence $\operatorname{Re}D=D^*D$.
The $B=0$ case of [the index theorem](nonabelian_center_index.md)
and even chiral nullities supply $4\mid\dim\ker D$ for the
[terminal polynomial](terminal_quadratic_response.md).
An incompletely detected kernel gives zero density. A completely detected
kernel contributes the power $x^{\dim\ker D/2}$ times nonnegative factors.
Thus the integral at $x=rx_b$ dominates $Z_0$ for the complete transported
rows at every fixed source origin, including $r=0$.

On continuation the return map is the algebraic transpose. Each selected
pair of rows costs at most $e^{16bu}/u$ by the [clipped minor estimate](imaginary_link_shifts_dec12.md).
The logarithm of the sum over all $2l$ pair choices is at most
$2l(16bu+\log(1/u))$ for $0<u=\beta^{-1}\le1$.
Its ratio to $Vs$ tends to zero with $s=\beta^{-53/50}$.
The [reflected comparison](../transport_bounds_20261216/low.md) at
$m'^2=A u^2/(1+A u^2)$ therefore supplies hypothesis (2) of
[many-line cancellation](many_line_cancellation_dec12.md).
This hypothesis bounds the whole shifted insertion in its own units.
It imposes no cap $q\le Vs$ on the number of words.

When a direction is telescoped twice, each single-word difference is
divided by two and has modulus at most one. Disjoint packed lists leave
all other arguments exterior. For $k$ even, the recurrence has symmetric
roots of modulus at most $2\sqrt{kp}$, by the tridiagonal row sums.
Outside $|X|\le4\sqrt{kp}$ each linear factor has modulus at least $|X|/2$.
Inside, pairing opposite roots gives $|H_k(X)|\le(4\sqrt{kp})^k$ and
$4^k+8^k\le10^k$. This checks the signed polynomial inequality before
taking expectations. The $7(2b-1)32^4$ exclusion count gives $p\ge cN^3$.
For $k\ge C_0N^3\eta$ one has $Vs/k\le N/(C_0\beta)$, absorbed by
$cb/\beta$ with $b=N/32$. Taking the lower endpoint gives the
$\beta^{-3/100}$ bound. Taking a small fixed fraction of $N^3$ gives
the fixed-deviation exponential. Equation (5) permits a fresh independent
origin and gives additive error even for a kernel indicator. It gives no
relative bound on rare events or Haar conclusion at the source pin for $r>0$.

## Chart and flat exclusion

The fundamental margin is $2\arcsin|I_0|$. The six individual and mixed
spatial readings together with the temporal adjoint reading have zero Haar
means by independence of distinct loops at their common base.
The adjoint inequalities give $c_0c_i-c_{0i}\ge9/64+3/8=33/64$ and
$\Delta(\bar\theta_0)\ge\arccos(5/8)>\pi/4$.
The sign reconstruction is used only on commuting flats.
At the chosen representative the factor $-4\sin(2\theta_\mu)/3$
from the trace cancels $-3/(4\sin(2\theta_\mu))$ from inversion.
Every link is counted $N$ times. Equal flat marks cancel the derivatives
of the weights in [the origin quotient](overlap_mark_origin_average_dec17.md).
This verifies the local differential and preserves the actual mean $d_0$.
The [flat margin](overlap_reduced_mark_flat_margin_dec16.md) gives
$l(64a/a_h)^2=1/16$ at $h=\pi/4$. The seven tails outside $1/24$
then give $\bar b\le Cl e^{-cN^3}$ without excluding singular sectors.

For rectangles, an intersection with an opposite long side already
forces a shared face between selected links. Thus $p\ge V/(14L)$.
Taking $k$ even just below $\gamma p$ gives
$Vs/k\le C\eta L/(\gamma\beta)$, absorbed at fixed small $\gamma$.
Markov at $1/2$ after choosing $L=\lceil D\beta\rceil$ gives (11).
The squared adjoint chord divided by six equals one minus the normalized
adjoint trace. Telescoping before averaging gives (12) simultaneously
over flat comparators and site frames. It excludes a uniform $1/N$
link error and leaves the compressed source response undetermined.

## Acceptance at the assessed commit

| Clause | Finding |
|---|---|
| C14.1 | The discarded mark has a uniform tail. Physical source integrability still requires control on the retained set. |
| C14.2 | The complete polynomial keeps near-zero quartets and exact saturation. The resulting normalized coefficient bounds remain open. |
| C14.3 | The alternative one-strength mechanism still needs, for example, $\limsup(\bar v+\bar q)<(15/16)^2$. Neither the chiral-pair ratio and profile nor this sufficient bound follows. |
| C18.1 | The fixed-resolution contour comparison uses reflected pressure. It does not extract the vacuum contribution throughout the induction. |
| C18.2 | Integration controls the bounded readings and the discarded mark. The full normalized retained source family remains uncontrolled. |
| C18.3 | The packed moments absorb the pressure loss for these deviations only. Uniform cancellation for physical source ratios remains open. |

Both entries remain partial at the default $1/2$ in map 1.7.0.

I ran the pinned diagnostic with Python 3.14.3. All 196,228 checks passed.

```sh
git show 4031f498848054462f5fa95345faa52d9a87726a:n1/research/overlap_adjoint_20261205/check_overlap_thermal_chart_dec19.py | python3 -I -B -
```

Separately I enumerated 24,154 relative rectangle translations on tori
of periods 4 through 7 for every positive long length below the period.
The 18 exact counts were $7\min(2L-1,N)$. I also checked 42 even moments
by exact convolution of independent signs with means $(2i+1-p)/p$ for
$0\le i<p$, $2\le p\le13$. These finite checks do not evaluate the
interacting gauge integral.
