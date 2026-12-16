# An explicit rate for the signed Wilson current spectra and the range of Ward zeros

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact checks.
15 December 2026, Los Angeles. Input main
**587d1052ba508fb9ea28f99c89eb09eb8854f7e2**.

## 1. Both parities and the original two weights

Use the [current multiplier (1)–(4)](wilson_current_multiplier_dec14.md)
**3eff0b72bae4ec24e3242326304589734913f632** at
**53153348d2530cadc4f46fbb622a9bcdc44baf15**.
Retain the original signed Wilson–Majorana integral
with negative exponent, charge divisor and partition
$Z_N$, periodic gauge links and spatial spin,
antiperiodic temporal spin, $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval
and $|m|\le1/2592$. Keep the eight clover–gluino outputs
divided by $g$ with both temporal placements, all spatial
sites with coefficient $N^{-3/2}$ and any unit polarization.
The adjoint is again a unit polarization by
[physical threshold §2](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.

For a centered physical row $R$ and input parity $\sigma$
let $\mu_{\sigma,R}$ be the probability-normalized
transition measure of [balanced derivatives §§1–2](wilson_balanced_derivatives_dec14.md)
**f41a57a5a74ffc8eea959369157cdefe5a646198**.
Each transition from $i$ to $j$ has energy
$E=\log(\lambda_i/\lambda_j)$ for transfer eigenvalues
$\lambda_i,\lambda_j$ and mass
$|R_{ji}|^2\lambda_i^N/(p_\sigma Z_N)$ with $p_\sigma$
the input parity probability. The total mass need not
equal one. Write $\eta_N(m)$ for the uniform cumulative
error against the positive free branch there, over both
parities, unit rows and signed energy cuts. Let
$\epsilon_N(m)$ be the error with both thermal weights
for the adjoint row at fixed mass as in
[determinant comparison §1](wilson_determinant_comparison_dec14.md)
**d2419ee46dbbe882013e5046e1f87381a25ed111**,
including the $N^{-4}$ padding of
[signed window (5)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**.

With $u$ the fourth root of the pressure error parameter
in [slice covariance §2, (5)–(6)](wilson_slice_covariance_dec14.md)
**25d5dcbd3ef3dcc45028428460e7c6e2d30a2498**, we prove

$$
 \boxed{\displaystyle
  u=\left(\frac{1+\log\beta}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4},
  \qquad
   \sup_m(\epsilon_N(m)+\eta_N(m))\le C u\le C'\beta^{-1/50}.}       \tag{1}
$$

Indeed (6) of slice covariance bounds the normalized
cross traces by $C u$ before rounding the exponent.
Its (4) costs $C\beta^{-1/8}$, and the remaining block
recovery uses bounded operators only. In (4) of current
multiplier the sole use of the rounded $\beta^{-1/50}$
is the trace pairing (9). Hence one may keep $C u$ there.

## 2. Smooth functions of the actual transition variable

Use $s=r/(1+r)$ of current multiplier, where $r=e^E$
on the direct action and $r=e^{-E}$ on the adjoint
action at its own transition energy. For the two actions
on a parity column denote the combined positive measure
in $s$ by $\mu_\sigma$, with free measure $\nu$.
Their masses equal the squared pair norms of the actual
and free physical rows. They are uniformly bounded by
current multiplier (2)–(3).

Let $M(k)$ be the matrix of current multiplier (1)
and $S(k)=M(k)(1+M(k))^{-1}$. Both are smooth in spatial
momentum, with every fixed derivative uniformly bounded
over the cap. To check invertibility and the control of
functions of $S$, use a nonzero singular value $\sqrt a$
of the bond curl. The corresponding boson matrix is

$$
  \begin{pmatrix}
       1+a/2&-2\sqrt a\\
       -(1+a/4)\sqrt a/2&1+a/2
  \end{pmatrix}.
$$

Conjugating by the diagonal with entries
$\sqrt{4+a}/4,1$ (diagonal factor on the left)
makes this symmetric. Its determinant is one and
$0\le a\le12$. On the two null spaces the maps are
identity. The fermion matrix $S_0(-k)^{-1}$ is positive
Hermitian with spectrum uniformly bounded above and
away from zero by [Fock (4)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**.
Thus $M$ is similar with uniformly bounded condition
number to a positive Hermitian matrix with compact
spectral range in $(0,\infty)$. The same similarity
puts the spectrum of $S$ in a fixed closed subinterval
of $(0,1)$. Differentiate the original smooth matrices
and inverses, never the singular frames. For real $t$,

$$
 \sup_k\|e^{itS(k)}\|\le C,\qquad
 \|e^{itS}\|_{C^j}\le C_j(1+|t|)^j .
$$

The second bound follows by differentiating the evolution
equation, integrating with the first bound and inducting
on the number of momentum derivatives. Here $C^j$ takes
the supremum of all derivatives through order $j$,
including order zero.

For a smooth row $q$ and the Fourier coefficient sums
$L_j$ in current multiplier, $L_j(q)\le C_j\|q\|_{C^{j+2}}$
by Parseval and Cauchy–Schwarz with the square-summable
weight $(1+|z|_1)^{-2}$ in three dimensions. The convolution
bound for $L_6$ and (3) of that proof applied to
$q(1+M)^{-1}$ give

$$
 \begin{aligned}
 \|s J(q)-J(qS)\|&\le C\beta^{-1/4} L_6(q),\\
 \|e^{its}J(q_{\rm phys})-J(q_{\rm phys}e^{itS})\|
               &\le C\beta^{-1/4}(1+|t|)^9 .                       \tag{2}
 \end{aligned}
$$

For the first equality of expressions before estimating,
$(1+M)^{-1}+S=1$. For the second inequality differentiate
$e^{i(t-v)s}J(q_{\rm phys}e^{ivS})$ from $v=0$ to $t$.
The integrand norm is bounded by
$C\beta^{-1/4}(1+|v|)^8$. The derivatives pass through
$J$ by its $L_3$ bound. The corresponding free identities
are exact by (2) of current multiplier.

For a smooth scalar function $b$ supported in $[-2,3]$
use the Fourier convention
$b(s)=\int_{\mathbb R}\widehat b(t)e^{its}\,dt$.
Cauchy–Schwarz with $(1+|t|)^{-1}$ and Plancherel imply

$$
  \int_{\mathbb R}|\widehat b(t)|(1+|t|)^j\,dt
                                \le C_j\|b\|_{C^{j+1}} .
$$

The spectral similarity gives $\sup_k\|b(S(k))\|\le
C\|b\|_\infty$. Integrating the differentiated exponentials
gives $L_0(q_{\rm phys}b(S))\le C\|b\|_{C^3}$ and
$L_6(q_{\rm phys}b(S))\le C\|b\|_{C^9}$. In the physical
scalar product first replace the two physical vectors
by $J(q_{\rm phys})$ at total cost
$C\beta^{-1/2}\|b\|_\infty$ by current multiplier (3).
Integrate (2) on the second vector. Then use the
scalar product bound (4) of current multiplier on
$q_{\rm phys}b(S)$ and the exact free identity. This gives

$$
 \boxed{\displaystyle
 \left|\int b\,d(\mu_\sigma-\nu)\right|
 \le C\left[u\|b\|_\infty+
            \beta^{-3/32}\|b\|_{C^3}
           +\beta^{-1/4}\|b\|_{C^{10}}\right].}                      \tag{3}
$$

## 3. Spectral cuts through the free critical values

We give a uniform density estimate for both free branches.
For $k$ in the principal cube set $w_i=1-\cos k_i$,
$H=1+m+\sum_{i\ {\rm spatial\ axes}}w_i$, and
$H_{\ne i}=H-w_i$. The positive energy is
$\omega(k)+E_m(-k)$, with $\cosh\omega=1+
\sum_{i\ {\rm spatial\ axes}} w_i$ and

$$
 \begin{aligned}
  2\cosh E_m
    &=\frac{H^2+1+\sum_{j\ {\rm spatial\ axes}}\sin^2 k_j}{H},\\
 H^2\partial_{w_i}(2\cosh E_m)
    &=H_{\ne i}^2+2H_{\ne i}-1
              -\sum_{\substack{j\ne i\\{\rm spatial\ axes}}}\sin^2 k_j\\
    &\ge 2+4m+m^2>1 .
 \end{aligned}                                                       \tag{4}
$$

The last step uses $\sin^2 k_j=2w_j-w_j^2\le2w_j$.
Let $\delta$ be the maximum over the three coordinates
of their distances from $\pi\mathbb Z$. Partition
$0<\delta\le\pi/2$ into dyadic ranges $d/2<\delta\le d$,
and choose a maximizing coordinate $i$. The two
other coordinates are confined to total area at most
$C d^2$. On each monotone half of the $i$th circle,
the two energies increase together in $w_i$ by (4).
The magnitude of the derivative of their sum in $k_i$
is at least $c d$ on the indicated range, since
$|\sin k_i|\ge c d$ and $\sinh\omega$ is bounded above.
For fixed other coordinates the available set has a
bounded number of intervals. Thus a band of energy length
$h$ costs at most $C h d$ in volume. Sum in $d$ and
ignore the finitely many corners of measure zero.
The weights are bounded and changing sign or passing to
$s=e^E/(1+e^E)$ on the fixed compact energy range costs
only a bounded factor. Hence every interval of length
$h$ has $\nu$ mass at most $C h$.

On $[0,1]$ bracket any half-line indicator by smooth
functions differing only within distance $u$ of the cut.
Use a fixed outer cutoff supported in $[-2,3]$ and
smooth transitions with $C^j$ norm at most $C_j u^{-j}$.
The bracket error against $\nu$ is at most $C u$.
In (3) the two terms with derivatives are bounded by
$C u$ since

$$
       3/32>4/48,\qquad 1/4>11/48,\qquad u\ge\beta^{-1/48}.
$$

This proves the uniform cumulative bound $C u$ on the
combined measure for each parity, including left limits.
Averaging with probabilities $p_\sigma$ gives both
weights. Indeed a direct entry of $R$ with input $i$
has weight $\lambda_i^N/Z_N$ and the reversed adjoint
entry contributes $\lambda_j^N/Z_N$ at the same signed
energy. Interchanging input and output in the adjoint
two-weight formula of signed window (5) gives precisely
this measure with its convention $E=-\log r$ for the
adjoint. The same holds in the reference by the two
vacuum amplitudes. Since $N^{-4}\le u$ eventually this
proves the $\epsilon_N(m)$ assertion in (1).

## 4. Resolving the two orders even for a rare parity

Return the combined measures to the signed energy line.
They add $\mu_{\sigma,R}(E)$ and the reflected
$\mu_{\sigma,R^\dagger}(-E)$, with free positive branch
$\nu_R^+$ and reflected positive branch for the adjoint.
The preceding cumulative bound applies on this line
by monotonicity, hence on every interval with either
choice of endpoints at cost $2C u$.

Choose $\sigma$ with $p_\sigma\ge p_{-\sigma}$ and
put $a=N^{-1}\log(p_\sigma/p_{-\sigma})$. Both
probabilities are strictly positive by balanced
derivatives §1. For either row the exact identity
there gives

$$
 d\mu_{-\sigma,R^\dagger}(-E)
                   =e^{-N(E-a)}d\mu_{\sigma,R}(E).
$$

In particular $\mu_{\sigma,R}((-\infty,a-u])\le
C e^{-Nu}$ and likewise for the adjoint. In
$[-u,u]$ the combined mass is at most $C u$ by §3.
Thus both separate transition measures of the more
probable parity have mass at most $C u$ on $E\le0$.
On every interval $(0,y]$ the reflected contribution
is then at most $C u$. The direct measure has cumulative
error at most $C u$ against $\nu_R^+$ for every cut.

Write $E_*=|\log(1+m)|$. By balanced derivatives (3)
the reference is supported above $E_*$ with
$c h^4\le\sup_R\nu_R^+([E_*,E_*+h])\le C h^4$ for
$0<h\le h_0$ with fixed small $h_0>0$. Apply the
lower bound through $a-u$, since the cumulative there
is at most $C u$ for every row. First exclude
$a-u\ge E_*+h_0$ for small $u$, then use
$h=(a-u-E_*)_+$ when positive. This proves

$$
                           a\le E_*+C u^{1/4}.                       \tag{5}
$$

For the other parity change $a$ to $-a$ in the
exact reflection identity. The direct mass below
$-a-u$ is at most $C e^{-Nu}$. On $[-a-u,0]$ use
the combined cumulative estimate and the upper bound
at the free edge. Its mass is at most
$C[(a+u-E_*)_+^4+u]\le C' u$ by (5). This also holds
with the adjoint as input. Subtraction on $(0,y]$ as
above proves (1) for $\eta_N(m)$. No division of an
absolute error by the smaller probability occurs.

## 5. Regular zeros on an explicit time interval

Now set $3\mid N$, $\beta=4\log N$. At integer separation
$t$ keep the original spatial sink and the point probe
by the exact translation average in balanced derivatives §1.
The [November QCD calibration, Apollo, backs and destiny,
lines 19–62](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L19-L62)
**4249771c8b2369ed69cfdbdb041cf0beffdb3243**
uses positive distinct masses in its divisions.
For the one adjoint retain both independent integrations
in the original full and electric readings $c_i,e_i$
and the centered unit time difference $\partial_0^c$,

$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
              -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$

Put $A=t^{-4}e^{-t E_*}$, $D=|m|+1/t$ as in determinant
comparison. For each fixed $B>0$ choose $t_0$ sufficiently
large and $c_0>0$ sufficiently small. Uniformly on the
**entire** mass cap for every integer

$$
             t_0\le t\le c_0 u^{-1/4},
$$

the following bounds hold for all sufficiently large $N$.

$$
 \boxed{\begin{aligned}
  c A^2D &\le \frac{\widehat\delta_t}{Z_N^2g^4}\le C A^2D,\\
  \left|\frac{P_t}{\widehat\delta_t}
                      -\sinh(\log(1+m))\right|
         &\le C\left[|m|/t+t^{-4}+D t^4 u\right],\\
  \operatorname{sgn}(m)\frac{P_t}{\widehat\delta_t}
         &\ge |m|/4\qquad (B/t\le |m|\le1/2592).
 \end{aligned}}                                                      \tag{6}
$$

Use [power clocks (4)–(5) and §3](wilson_power_clocks_dec13.md)
**1bfdf9718860d7a855370e2c22abe80be90548b1**.
The two multiplier bounds there hold through $N/3$
independently of the shorter conclusion there. In our
time interval $t\beta^{-1/64}\le c_0\beta^{1/192-1/64}$
tends to zero and $t<N/3$. Thus the perturbation parameter
$t^4\epsilon_N e^{t\min(E_*,4\beta^{-1/64})}$
is at most $C t^4u\le C c_0^4$. The forward product
bounds change in units of $Z_N^2 g^4$ by at most
$C A^2D t^4u$ in the determinant and $C A^2D^2 t^4u$
in the numerator. Use the forward lower bound before
dividing. This proves the first two lines. On
$|m|\ge B/t$ use $D\le(1+1/B)|m|$,
$t^{-4}\le |m|/(Bt^3)$ and
$|\sinh(\log(1+m))|\ge |m|/2$ to obtain the third.

In particular $B/t_0<1/2592$ can be imposed.
Continuity gives opposite signs at the two endpoints
$\pm B/t$ and at least one zero between them. Every
zero on the cap has positive determinant, the meaning
of regularity here. Absorbing the terms in $|m|$ in
(6), each such zero satisfies

$$
  |m|\le C(t^{-4}+t^3u),\qquad
  t^4m=-21/2+O(t^{-2}+t^7u)
                 \quad\text{if } t\to\infty,\ t^7u\to0 .            \tag{7}
$$

Indeed the first bound gives bounded $t^4m$ in the
second regime. Use [moving clocks (4)](wilson_moving_clocks_dec13.md)
**d8839aafac0c89d7cc28ad2a99c71d3a32375bea**
at unit time ratio with bare mass interval of radius
$1/t$ and ratio bound two. Its hypotheses follow from
$t^7\epsilon_N\le C t^7u\to0$ and bounded
$(1-1/t)^{-2t}$. In particular (6) covers
$t\le c_1\beta^{1/200}$ above $t_0$, and (7) yields
$t^4m\to-21/2$ for $t\to\infty$, $t=o(\beta^{1/350})$.

## 6. Necessary conditions at the prescribed separation

Take $t=N/3$, $p=\min(p_+,p_-)$, $X=\log((1-p)/p)$.
Use $j=1$ for the floor $|\widehat\delta_t|/(Z_N^2g^4)
\ge\kappa N^{-9}$ and $j=2$ for $|P_t|/(Z_N^2g^4)
\ge\kappa N^{-10}$ with fixed $\kappa>0$.
By balanced derivatives (7)–(8) and (1), the respective
floor implies

$$
 \boxed{\begin{aligned}
 p &\ge c_\kappa N^{-12}u^{-3}(1+X)^{-3j/2},\\
 X &\le 12\log N+
   (3j/2-1/16)\log\log N
       +\tfrac34\log\log\log N+C_\kappa .
 \end{aligned}}                                                      \tag{8}
$$

Indeed first use $X=O_\kappa(\log N)$ from that proof.
Then $p\le e^{-X}$ and
$3\log u=-(\log\beta)/16+(3/4)\log(1+\log\beta)+O(1)$
give the stated logarithms. With the additional two
diagonal upper bounds at $\lfloor N/6\rfloor$ in
balanced derivatives (9) one gets
$p\ge c_{\kappa,C_0} N^{-4}u^{-1}$ under either floor.
These conclusions concern the original thermal parity
probabilities. The upper time in (6) remains below
$N/3$ and (8) supplies no floor there.

[Exact diagnostics](check_wilson_spectral_rate_dec15.py)
cover the similarity, projection and dispersion algebra,
smoothing powers, parity separation, time interval,
the two products and the floor exponents.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
