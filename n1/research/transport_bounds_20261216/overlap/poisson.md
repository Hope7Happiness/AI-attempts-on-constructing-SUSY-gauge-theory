# Sharp overlap marks down to the lower edge of the spectral estimate

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, adjoint overlap C14 and C18 at B08. Human operator
Li Botao (李博滔). OpenAI Codex GPT-6 `/root/scope`, 16 December 2026.
Input `26b129885a391399e506eb9781f6badb5f4d6e26`.
The sharp-band question was also proposed by `/root/response_review`,
who proved the [sharp trace estimate](hard_trace.md).

Keep the [quadratic comparison and hypotheses](README.md), including
all quartets of the thermal half overlap. Here each mark belongs to a
**sharp** band according to its actual $\sqrt v$. We keep the exact
joint marginal of the field and the low marks. This choice allows
decorrelation down to $u_0=\sqrt{\log\beta/\beta}$, even at fixed
positive strength. The estimate does not replace the original
massless vacuum by a product measure.

## Counts and positions

Sample the field $U$ and the marked subset $S$ with probability
$$
 \frac{d\mu_\beta(U)}{Z_0\mathcal Q(\sqrt y)}
   \prod_{i\in S}y b_{v_i}\prod_{i\notin S}v_i,
 \qquad b_v=\frac{d^4(1-v)^2}{v+d^2(1-v)},\qquad d=N^{-1}.
$$
Use a measurable ordering including repetitions, and $0\le y\le R$
for fixed $R>0$. Keep $U$ and every mark with $\sqrt v\le u_0$.
In particular at $y>0$ every exact zero remains marked.
Define the hard trace main term as in [hard trace (1)](hard_trace.md),
$$
 L(h)=\frac6{\pi^2}\log(1/h)+3B(0)-\frac3{\pi^2}(\gamma-1).
$$
Choose $h_1=\beta^{-1/4}$ and $h_2=\beta^{-1/8}$ as two
spectral thresholds. The counts in
$(u_0,h_1]$, $(h_1,h_2]$, $(h_2,1]$ can be coupled to independent Poisson
counts, independent also of the retained marginal, with respective means
$$
 y[L(u_0)-L(h_1)],\qquad y[L(h_1)-L(h_2)],\qquad y L(h_2).                      \tag{1}
$$
All are nonnegative for sufficiently large $N$. The middle count comes
from a homogeneous Poisson process in $\log(\sqrt v/h_1)$ on
$(0,\log(h_2/h_1)]$ with intensity $6y/\pi^2$ per unit length.
Except with probability at most
$$
 C_R\left[\min\{y,\sqrt{y/\log\beta}\}
          +y\beta^{-1/4}\log\beta+e^{-V\sigma/2}\right],              \tag{2}
$$
the three counts match exactly and every ordered middle position
matches its partner to within $C\beta^{-1/4}\log\beta$.
Here $\sigma=1/[\beta(\log\beta)^2]$.
This controls positions by displacement, since the actual positions
are discrete conditional on the field.

In particular, one may further partition the middle interval at up to
$\lfloor\beta^{1/8}\rfloor$ deterministic boundaries and obtain vanishing
total variation error for the **joint** counts. The additional error is at
most $C y\beta^{-1/8}\log\beta$, by bounding the expected Poisson count
within the stated displacement of those boundaries. This holds with
arbitrary bounded tests of the retained marginal. For $y=c/\log\beta$
at fixed $c\ge0$, the three means tend respectively to
$3c/(2\pi^2),3c/(4\pi^2),3c/(4\pi^2)$.

## Proof

At zero strength the marks are empty with probability one. Otherwise
condition on the actual field and low subset. All remaining indicators
are independent, with odds $r_v=y b_v/v$ because $\sqrt v>u_0$.
The [common event](README.md) fails with probability at most
$e^{-V\sigma/2}$ in this field marginal. On the common event,
replace each remaining bit by a Poisson variable of mean
$r_v$. The exact one-site total variation cost is
$$
 1-e^{-r_v}-r_v e^{-r_v}
 =1-(1+r_v)e^{-r_v}\le r_v^2/2 .
$$
Indeed at both zero and one the Bernoulli probabilities
$1/(1+r_v),r_v/(1+r_v)$ dominate the Poisson probabilities by
$e^{r_v}\ge 1+r_v$, and $\int_0^{r_v} t e^{-t}\,dt\le r_v^2/2$.
By [hard trace (1)](hard_trace.md) the sum of costs is at most
$C y^2(d/u_0)^4$. These couplings may be taken independently on all
labels. A Poisson variable of mean $r_v$ assigns that intensity to
the single location $\sqrt v$, including every repeated label.

For the first count its Poisson mean now differs from the first
mean in (1) by at most $Cy$. The latter is at least
$c_1 y\log\beta$ for a fixed $c_1>0$ eventually. For two Poisson
laws with means $s,t$ the sum of the square roots of corresponding
probability products equals
$$
 e^{-(s+t)/2}\sum_{n\ge0}\frac{(st)^{n/2}}{n!}
 =e^{-(\sqrt s-\sqrt t)^2/2}.
$$
Factor the difference of probabilities as a product of the sum
and difference of their square roots and use Cauchy–Schwarz.
Total variation is at most
$\sqrt{1-e^{-(\sqrt s-\sqrt t)^2}}\le|s-t|/\sqrt t$ for $t>0$.
It is also at most $|s-t|$ by adding the excess as an independent
Poisson count. Coupling the common probability mass identically gives
the first term of (2). Thus an absolute mean error bounded uniformly
in $N$ still gives a vanishing distribution error here. For the last
count the mean error itself is at most $C y\beta^{-1/4}\log\beta$.

To compare middle positions write
$$
 F(x)=\sum_{h_1<\sqrt v\le h_1 e^x}r_v,\qquad
 0\le x\le\log(h_2/h_1).
$$
For $h_1\le h\le h_2$, $u_0/h\le\beta^{-1/4}\sqrt{\log\beta}$
and $h^2\log(2/h)\le C\beta^{-1/4}\log\beta$. Subtract the two
estimates of the hard tail at $h_1$ and $h_1 e^x$. Uniformly in $x$,
$$
 |F(x)-(6y/\pi^2)x|\le C y\beta^{-1/4}\log\beta .
$$
Take a common unit-rate Poisson process on the positive real axis.
Keep its arrivals through the respective terminal values of the
two cumulative intensities and assign them their inverse positions
using the first $x$ at which each level is attained or exceeded.
Disjoint intervals then have independent Poisson counts with the
prescribed means, including at jumps. The mismatch probability at the
terminal level is at most $C y\beta^{-1/4}\log\beta$. For each common
arrival, its level lies between the left and right limits of $F$
at its assigned position. Both limits are within the displayed error of
the linear intensity. Division by $6y/\pi^2$ gives the displacement bound.

Use independent randomness across the three bands conditional on the
retained variables. The reference laws are deterministic in that
conditioning, so averaging gives the asserted independence and (2).

## Removing just the high marks before integration

For $u_0\le h\le h_0$ use the same law with marks restricted to $\sqrt v\le h$.
Its polynomial and integrated value in the original vacuum units are
$$
 P_{\le h}(y)=\prod_{\sqrt v\le h}(v+y b_v)\prod_{\sqrt v>h}v,
 \qquad
 \mathcal Q_{\le h}(\sqrt y)=Z_0^{-1}\int P_{\le h}(y)\,d\mu_\beta .
$$
Both products include multiplicities. For nonnegative $y\le R$ one has
$$
 \left|\log\frac{\mathcal Q(\sqrt y)}{\mathcal Q_{\le h}(\sqrt y)}
           -y L(h)\right|
 \le C_R y\left[u_0/h+h^2\log(2/h)\right].                       \tag{3}
$$
The total variation distance of the joint field and low subset
marginal to the normalized law from $P_{\le h}$ is bounded by
the same right side with a possibly larger constant. In this paragraph
the low subset includes all marks up to $h$.

Indeed the fieldwise identity
$$
 P(y)=P_{\le h}(y)\exp A,
 \qquad A=\sum_{\sqrt v>h}\log(1+y b_v/v)
$$
holds also after fixing the low subset in both measures.
On the common event, $0\le r-\log(1+r)\le r^2/2$ and hard trace (1)
bound $|A-yL(h)|$ by the right side of (3), since
$(d/h)^4\le u_0/h$. On every field $0\le A\le 3y/h^4$, so
$$
 |e^{yL(h)-A}-1|\le y e^{yL(h)}[L(h)+3/h^4] .
$$
Here $h_0$ is small enough for $L(h)>0$.
The contribution of the exceptional set to the expectation of
this absolute difference under the full law is at most
$y e^{-V\sigma/3}$ eventually, since $h\ge u_0$.
The mean of $e^{yL(h)-A}$ is
$e^{yL(h)}\mathcal Q_{\le h}(\sqrt y)/\mathcal Q(\sqrt y)$.
It lies between $e^{-D}-y e^{-V\sigma/3}$ and
$e^D+y e^{-V\sigma/3}$ for $D=C_R y[u_0/h+h^2\log(2/h)]$.
As $D$ is bounded, these bounds are uniformly away from zero for
large $N$ and taking logs proves (3). Dividing the same density by
its mean gives the variation claim by the triangle inequality.

At $h=u_0$ and $y=c/\log\beta$ for fixed $c\ge0$, (3) gives
$$
 \left|\log\frac{\mathcal Q(\sqrt y)}{\mathcal Q_{\le u_0}(\sqrt y)}
      -\frac{3c}{\pi^2}
         \left(1-\frac{\log\log\beta}{\log\beta}\right)\right|
 \le C_c/\log\beta .
$$
The ratio tends to $\exp(3c/\pi^2)$. In (1)–(2) one can now use
the sharp truncated field and low marks instead of the exact marginal
at an additional variation cost at most $C_c/\log\beta$.
The absolute size of $\mathcal Q_{\le u_0}$ is still unknown.
In particular the argument leaves the physical $1/N$ window inside
the uncontrolled low marginal.

[Finite checks](check_poisson.py) test the conditional factors with
zero modes, the Poisson coupling and inverse position bounds.

## Technical review of the hard trace calculation

I checked [hard trace (1)](hard_trace.md) against [spectral windows
(2)](../../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md)
and the [smooth formula (4)](README.md). I suggested the correction
$6\log 2/\pi^2$ and exclude that suggestion from my independent
scope review. The remaining estimates use the quartet count, one
quarter of the complex rank. The atom at zero is included by starting
at $0^-$ and an atom at $h$ is on the low side. The jump error is
bounded by $C[(u_0/h)^4+u_0/h+h^2]$. Integrating the stated derivative
bounds gives the same estimate apart from the additional high-band
term $C h^2\int_h^1 dt/t$. Replacing $1-t^2$ by one only in the
combined difference above $h$ preserves the factor $h^2$. I accept
those bounds at their common-event scope. The small-mass trace and
the spectral counting theorem are used as inputs.
