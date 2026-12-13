# A necessary reversal in a shrinking spectral interval at the Wilson lower endpoint

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. The lower endpoint and the observed diagonal measures

Use [the physical readouts (1)–(4)](wilson_ward_secants_dec13.md)
**4d4076ae3516b42ea1f5d877a5e11deb2d3a573e**
at $3\mid N$, $N\ge36$, $t=N/3$, $\beta=4\log N$, $g^2=4/\beta$
and the declared lower mass $m=-1/2592$. Put $d=1+m$,
$a=-\log d>0$. Keep the original signed law, periodic gauge
links and spatial spin, antiperiodic temporal spin, all
clovers, four outputs, point probe, full spatial sink,
centered unit difference and both independent integrations.
The results below hold for all sufficiently large required
cutoffs. They do not certify the finite prefix.

Use signed energy $E$ and the two-weight **adjoint** spectral
measures of the electric and magnetic sheets, in the original
units of that proof. In output half $\gamma_0=s$ sum both
spin positions and order the diagonal measures as follows,

| $s$ | $\lambda_s$ | $\eta_s$ |
|---|---|---|
| $+1$ | electric | magnetic |
| $-1$ | magnetic | electric |

Use $\lambda_s^{\rm f},\eta_s^{\rm f}$ for their continuous
momentum references. Let $\epsilon$ be the maximum absolute
error of the four cumulative masses on $(-\infty,z]$ over
real $z$. By [the signed comparison (5)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**
it tends to zero, by summing two unit-row bounds.

For $T=\lfloor N/2\rfloor$ use the full eight-output
matrix $M(T)$ of [the actual threshold (2)–(4)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Define the following widths from the original data,

$$
 \begin{aligned}
 h&=\max\left\{\left(\frac{256\pi^2\epsilon}{3}\right)^{1/4},
                                \frac{(1+\log N)^2}{N}\right\},\\
 l&=12\left(h+\max\{0,a+T^{-1}\log\|M(T)\|\}\right),\qquad
 \theta=e^{-th/2}.
 \end{aligned}                                                       \tag{1}
$$

Both $h,l$ tend to zero by the stated uniform threshold
rate. Also $th/\log N\to\infty$. No rate of weak convergence
is assumed.

Here is the sign obstruction for the actual signed numerator
$P$. There is a fixed $c>0$ such that

$$
 \boxed{\begin{aligned}
 P\ge0\quad\Longrightarrow\quad
 &\text{for some }s=\pm1,\quad a-l\le z<a+h,\\
 &\eta_s([a-l,z])-(1-\theta)\lambda_s([a-l,z])
             \ \ge\ c\theta h^4 e^{-t(l+h)} .
 \end{aligned}}                                                       \tag{2}
$$

The right side is positive with logarithm divided by $N$
tending to zero. In particular one of the two opposite
spin assignments must have almost as much or more diagonal
weight on a **common interval**. Its total weight up to
the upper edge, measured just on $[a-l,a+h]$, is at most
$C(\epsilon+h^6)$. The reference assignment has a ratio
bounded by $Ch^2$ on these same initial intervals in the
sense of measure domination. Only four positive diagonal
measures occur in the test. No conditional estimate on a
signed current has been used.

## 2. The fourth and sixth powers

For $u>0$ decreasing to zero one has for either sign

$$
 \boxed{\begin{aligned}
 \lambda_s^{\rm f}([0,a+u])
       &=\frac{3}{4\pi^2 d}\,u^4+O(u^5),\\
 \eta_s^{\rm f}([0,a+u])
       &=\frac{1}{8\pi^2 d\sinh^2 a}\,u^6+O(u^7).
 \end{aligned}}                                                       \tag{3}
$$

To check the assignments, take the [sheet spectral law (3)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**
and the direct Gram table in signed comparison §3. With
spatial momentum $k$ in the principal cube set $v=|k|$,
$h_i=2\sin(k_i/2)$, $r_i=\cos(k_i/2)$, $H=|h_{\rm spatial}|^2$
where $h_{\rm spatial}$ is the vector of the $h_i$, and
$b=d+H/2$. Use the spatial Euclidean metric. Then

$$
 \begin{aligned}
 \cosh E_g&=1+H/2,&
 2b\cosh E_f&=b^2+1+|\sin k|^2,& A_f&=b-\cosh E_f,\\
 \mathrm E&=(1+H/4)\sum_{i\ {\rm spatial\ axes}}r_i^2(H-h_i^2),\\
 \mathrm B&=\sum_{i<j\ {\rm spatial\ planes}}
                      r_i^2r_j^2(h_i^2+h_j^2).
 \end{aligned}
$$

Write $s_f=\sinh E_f$, $s_g=\sinh E_g$. On the positive
sheet $E=E_g+E_f$ the common factor is
$3\,d^3k/[(2\pi)^3\,2b s_g s_f]$. The factors multiplying it
are

$$
 \begin{array}{c|cc}
 s & \lambda_s^{\rm f}&\eta_s^{\rm f}\\ \hline
 +1&\mathrm E(s_f-A_f)&\mathrm B(s_f+A_f)\\
 -1&\mathrm B(s_f-A_f)&\mathrm E(s_f+A_f).
 \end{array}
$$

The adjoint $-C\gamma_0$ exchanges the two direct halves.
This exchange is necessary at the negative endpoint.

The dispersion bounds in signed comparison §4 give
$E_f\ge a$, $E_g\ge c v$. At small $v$ we have
$E_f=a+O(v^2)$ since $\sinh a>0$, $E_g=v+O(v^3)$
by $E_g=2\operatorname{arsinh}(\sqrt H/2)$, and
$\mathrm E,\mathrm B=2v^2+O(v^4)$ by counting two
occurrences of each squared component. Since
$A_f(0)=-\sinh a$,

$$
 s_f-A_f=2\sinh a+O(v^2),\qquad
 s_f+A_f=\frac{|\sin k|^2}{s_f-A_f}
             =\frac{v^2}{2\sinh a}+O(v^4).
$$

Thus the two densities in $d^3 k/(2\pi)^3$ are
$6v/d+O(v^3)$ and $3v^3/(2d\sinh^2 a)+O(v^5)$,
uniformly in direction. The integration region for
$E\le a+u$ lies between balls of radii $u-Cu^2$ and
$u+Cu^2$, because $E-a=v+O(v^2)$ and $v\le C u$ there.
Integrating in $v^2dv/(2\pi^2)$ gives (3). The density
bounds also prove the claimed domination on the positive
sheet up to $a+h$, including the empty part below $a$.

## 3. Retaining a signal and discarding only proven tails

For every interval, either diagonal mass differs from
its reference by at most $2\epsilon$, using one-sided
limits at the ends. Put $J=[a-l,a+2h]$. Equations
(1), (3) imply, for large enough $N$,

$$
 \begin{aligned}
 \lambda_s([a-l,a+h])&\ge c h^4,\\
 \eta_s(J)&\le C h^6+2\epsilon
                     \le\tfrac14\lambda_s([a-l,a+h]).
 \end{aligned}                                                       \tag{4}
$$

Indeed the leading coefficient in the first line of
(3) is at least $3/(4\pi^2)$ and
$2\epsilon/h^4\le3/(128\pi^2)$. These bounds use
the discrepancy only **before** applying any thermal
time multiplier.

For any of the four measures $\nu$ use
$w(E)=\sinh E\, f_t(E)$ and set
$A(\nu)=\int w\,d\nu$. The large positive tail
$E>a+2h$ contributes in absolute value at most
$C e^{-t(a+2h)}$ even with $|w|$ replaced by
$f_t+|w|$, by bounded total mass and
$(1+|\sinh E|)e^{-tE}\le2e^{-(t-1)E}$ there.
For the other tail the exact ratio
$f_t(E)/f_T(E)=e^{(T-t)E}$ gives

$$
 \begin{aligned}
 \int_{E<a-l}(f_t+|w|)\,d\nu
 &\le C e^{(T-t)(a-l)}\|M(T)\|\\
 &\le C e^{-ta-4th}.
 \end{aligned}                                                       \tag{5}
$$

In detail, each of the two diagonal terms at $T$ is
bounded by the operator norm. For $E<0$ the factor
$1+|\sinh E|$ costs at most $2e^{-E}$, absorbed by
$T-t\ge1$. For $0\le E\le a-l$ it is bounded. Finally
$T-t\ge t/3$, $T\le3t/2$, and
$\log\|M(T)\|\le T(-a+l/12-h)$ by (1).
Substitution gives the second line of (5). In particular
the reflected thermal contributions have been estimated
in the actual measure.

On $J$ the function $w$ is positive and decreasing
eventually. Its logarithmic derivative is
$\coth E-t+N/(1+e^{NE})<0$ there since $a-l\ge a/2$.
It lies between fixed positive multiples of $e^{-tE}$.
Write $A_J$ for the integral restricted to $J$. Hence

$$
 A_J(\lambda_s)\ge c h^4 e^{-t(a+h)},\qquad
 |A(\nu)-A_J(\nu)|\le C h^{-4}e^{-th} A_J(\lambda_s)
                         =o(\theta) A_J(\lambda_s).                 \tag{6}
$$

The last limit uses $h^{-1}\le N$ and (1). It is
uniform over all four diagonal measures.

## 4. The sign and the initial interval

Keep $R_s,W_s$ from (2) of the secant proof. At this
fixed nonzero mass, $-\partial_0^c M(t)$ is positive
definite for all sufficiently large $N$ by the uniform
threshold limit (4), since $\sinh a>0$. Thus $R_s>0$.
The polarization identity gives

$$
 \begin{aligned}
 2W_s&=R_s+s\,[A(\lambda_s)-A(\eta_s)],\\
 -\frac{P}{Z_N^2g^4 R_+ R_-}
 &=\frac{A(\lambda_+)-A(\eta_+)}{R_+}
       +\frac{A(\lambda_-)-A(\eta_-)}{R_-}.                          \tag{7}
 \end{aligned}
$$

Here the minus sign in the second spin assignment comes
from interchanging electric and magnetic. The centered
derivative has already been taken in $A$. In particular
$P\ge0$ forces some $A(\eta_s)\ge A(\lambda_s)$.

Fix such an $s$. By (6) the integral over $J$ of $w$
against the signed measure
$\eta_s-(1-\theta)\lambda_s$ is at least
$\theta A_J(\lambda_s)/2$. For any signed measure on
$J$, the integral of a positive decreasing function is
bounded above by its value at the left endpoint times
the supremum of the signed masses of initial intervals,
including the empty interval. In fact write
$w(E)=w(a+2h)+\int_E^{a+2h}(-w'(z))dz$ and integrate.
Here $w(a-l)\le C e^{-t(a-l)}$. Thus some closed initial
interval has signed mass at least
$c\theta h^4 e^{-t(l+h)}$, by taking half the resulting
positive lower bound on the supremum. For $z\ge a+h$
within $J$ the signed mass is negative by (4) and
$\theta<1/2$. This proves (2), including its strict upper
cut on $z$.

For example, a fixed $0<\gamma<1/2$ and the uniform
inequalities
$\eta_s([a-l,z])\le(1-\gamma)\lambda_s([a-l,z])$
for both halves throughout $a-l\le z<a+h$ would give

$$
                P\le -\frac{\gamma}{4}Z_N^2g^4 R_+R_-.              \tag{8}
$$

Indeed (4) extends the inequalities through $a+2h$.
Integrate them against the decreasing multiplier as above
and use (6). Eventually
$A(\eta_s)\le(1-\gamma/2)A(\lambda_s)$ in each half.
The derivative Gram bound gives
$R_s\le2[A(\lambda_s)+A(\eta_s)]\le4A(\lambda_s)$,
by the squared norm of a sum. Each term on the right of
(7) is at least $\gamma/8$. By the actual threshold
(3)–(4), $\log(R_+R_-)/t\to-2a$. The margin in (8)
would therefore dominate a volume-exponential tail.

The cumulative inequalities of this last paragraph are
not established on the physical links. Neither the lower
sign at every cutoff nor regularity of the fitted mass is
claimed. The unconditional result is (2) with (3)–(7).

[Exact checks](check_wilson_endpoint_reversal_dec13.py)
test the sheet assignment, fourth and sixth powers,
tail comparison, signed cumulative test and margin.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
