# Wilson propagation below inverse square-root mass and a narrower necessary interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. The two ranges of bare mass

Use [the earlier endpoint (1)–(4)](wilson_root_endpoint_dec15.md)
**5c3af35a63a3b685d4bedcfcbbd8d995a705f301**,
[the sparse shift (2)–(8)](wilson_curvature_penalty_dec16.md)
**0149a5a228fe3bacfc55431c344ca658182f1994**
and [the surface estimate (1)–(5)](wilson_surface_rank_dec16.md)
**c1ac4411e67c6926a6c7e2b9f428e47261451198**
at **a706dc1a9f913c3dfb75e46af2b881d56ff0883d**.
Keep the full original Wilson–Majorana integral
$I^\eta$ with negative exponent, charge divisor,
periodic fundamental links and any of the sixteen
real spin signs $\eta$. Take any large integer side
$N$, $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval. Write $Z_\eta=I^\eta[1]$,
$Z_4$ for antiperiodicity on all axes and $Z_1$
for antiperiodicity in time only. Take
$0<\xi<1/2$, $\epsilon>0$, $\sigma=\xi/16$ and
$A\ge\max(10^8,1000/\sigma)$. Use the same degree
and transport length as in the earlier endpoint,

$$
 \begin{aligned}
 &\ell=1+\log\beta,\qquad u=|m|,\qquad E_*=|\log(1+m)|,\\
 &b=u/512,\quad M=16,\quad n=\lceil16 A M b^{-1}\log\beta\rceil,
          \quad R=2n+8,\quad L=8\lceil R\ell^7/8\rceil .
 \end{aligned}
$$

For sufficiently large fixed $K$ and throughout

$$
                 K\beta^{-5/9}\sqrt{\ell}\le u\le1/2592              \tag{1}
$$

we have

$$
 \boxed{\begin{aligned}
   0&\le1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N},\\
 \frac1{Z_\eta}\left|I^\eta\left[
      P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
   &\le C_{h,\xi}u^{-h}e^{\epsilon k+C(p+\Lambda/L)-(1-\xi)E_*D}
                             \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                     \tag{2}
$$

Here use the surface estimate's $k$ ordinary factors
with fixed stencil link radii and degrees through
$R$, and $p$ transport entries of total length
$\Lambda$ with fixed endpoints in $P$. For fixed
$h$ take ordered deterministic Majorana rows $r_i$
on arbitrary supports, allowing the same polynomial
multipliers of modulus at most one and fixed-power
degree on fixed cubes at the sites of their coefficients.
Use the full Euclidean norm and support of each
deterministic list. The site distance is the maximum
of the four shortest cyclic distances, and the
support distance its minimum over the supports.
Use $D$ for the least total distance over all
pairings of the rows, zero for no rows. For site
rows and arbitrary $h$ replace
$C_{h,\xi} u^{-h}e^{-(1-\xi)E_*D}$ by
$2(Cu^{-5})^h e^{-E_*D/200000}$. In this last
case and for the seam estimate the constants
including $K$ are independent of $h$.
Odd degrees vanish.

## 2. Choosing the scales

First take $K_*$ of the earlier endpoint for the
fixed data. Its (1) gives (2) when
$u\ge K_*/\sqrt\beta$. For smaller $u$ set
$C_*=K_*^2$ in the surface estimate, with
$H=2^{\lfloor(\log_2\beta)/9\rfloor}$ and
$L_a=2^{\lceil(\log_2\beta)/3\rceil}$. Fix
$K_0,K_1$ as in [transfer §§2,5](wilson_curvature_transfer_dec16.md)
**0c2f0a95bdbad4add0bd7bc2590b94cad53e838c**
with selected overlap as justified in §3 below.
Take $K\ge1$ with $K^2\ge2K_0$. Use the least
power $s$ of two with $s^4\ge K_1\ell/(\beta u^2)$.
Then uniformly on this smaller interval

$$
 \begin{aligned}
  \beta u^2 H&\ge K^2\ell/2,\\
  K_1\ell/(\beta u^2)&\le s^4<16K_1\ell/(\beta u^2)
                  \le (16K_1/K^2)\beta^{1/9}.
 \end{aligned}
$$

In particular $s\to\infty$, $s\le\beta^{1/32}$
eventually and $32s\mid H$. For the signed
calculation take
$L'=L_a\lceil R s^3\ell^7/L_a\rceil$.
Here $L'\ge L$ and $L'\le 2R s^3\ell^7$ eventually
since $R\ge c\ell\sqrt\beta/K_*$. For
$\rho=u\beta^{-1-1/2000}$, $R\le C\ell/u$, this gives

$$
 \boxed{\displaystyle
  \frac{\rho (L')^4}{\beta}
      \le C\ell^{32}\beta^{-2-1/2000}u^{-3}s^{12}
      \le C'\ell^{35}\beta^{-5-1/2000}u^{-9}
      \le C''\ell^{61/2}\beta^{-1/2000}\to0 .}                      \tag{3}
$$

The equality $9(5/9)=5$ leaves precisely the
power $1/2000$ from the centered pressure.
This verifies the surface estimate (1) with $L'$.
Its transport price is at most the one with $L$
in (2). With $s^4$ in place of $s^3$ in the length,
(3) would acquire another factor $s^4$ and would
fail at the new lower endpoint.

## 3. Unshifted coefficients

We check the inputs for
[restoration §§2–4](wilson_root_scale_dec15.md)
**d96aab5bf4458125b79e466254d1495469ef5fe0**
and [the ordered path identities (3), (4), (6)](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**.
For $t\ge0$ here an integration variable, the
shifted matrix is $B^\eta(t)=C D_W^\eta(m)+
\mathrm i J(q+t1)$ with original charge $C$,
$J=C\,\mathrm{chir}$ and site multiplication $q$
of the sparse shift. It is skew, the site function
is the same in all seams and its gap (5) there
permits the shifted inverse even at an unshifted
kernel. For the shifted Pfaffian ratio integrate
the difference of the inverse traces against
$-\mathrm i J/2$ as in restoration §2, using
the common leading coefficient at infinity.

Use the Neumann expansion with the sparse shift's
residual and truncated inverse at distance
$S=\lceil A\log\beta/E_*\rceil$. Its hopping signs
are those of the original short lifts since the
new test is diagonal, seam independent, and
$R+1<N/2$. In the difference of vacua mark the
cycles carrying the difference of seam signs,
restoring the unmarked cycles at the reference
seam. Each term surviving subtraction contains
a winding trace or a winding marked cycle. In
an external coefficient keep the open paths and
restore the cycles. Exactly the retained pairs
are still shifted. For each such pair in the
charge basis use the original negative insertion
$1-\mathrm i q_x\lambda_1\lambda_2$ to express
its shifted integral in the unmodified one.
Together with the pair edge this costs at most
two listed potentials per pair, twelve per site.
This use of the identities precedes bounding any
signed integral in modulus.

For a selected winding or open path use the first
passages of the levels spaced by $S+1$, with two
possible extra residuals and the last inverse,
as in restoration §3. The starting positions of
the level steps project to the preceding intervals
in a lift of length at most $N$. Thus the number
of selected radius-$4R$ cubes through any one site
is at most $C(1+R/(S+1))$ per path, including the
extra choices and cyclic identification. Since
$u/2\le E_*\le2u$ this bound is independent of the
mass threshold. Use one selected winding or at
most $h$ selected open paths, and no selected open
paths in the arbitrary-degree estimate. This fixes
the overlap before §2. Apply the surface estimate
(2) to each complete term before dropping any
exclusions in the numerical sums.

With $w=\lceil1/u\rceil$ and $\tau=1-8\sigma=1-\xi/2$,

$$
 \begin{aligned}
 C(w^4+(S+1)^4)&\le C'\beta^{20/9}\ell^4\le\beta^3,\\
 C\beta^3(\beta^{-5\sigma A}+\beta^{-3A/200000})
                  &\le\beta^{-100}.
 \end{aligned}
$$

The second line is the weighted residual sum
for $t\le\beta^2$ using $\tau E_*$ per assigned
unit of length on selected paths and $E_*/200000$
per actual unit on ordinary ones. It sums over
both choices for a residual, so the selection may
depend on the walk. At fixed ends a final inverse
costs $C_\sigma/u$. Summing a nonfinal inverse
over ends costs at most $C u^{-1}\beta^{3+A}
\le\beta^{2A}$ even at full assigned length.
Each pair and possible reinsertion cost at most
$2\beta^{-30A}(1+2\beta^{-30A}C^2\beta)
\le4\beta^{-30A}$. Thus a residual or an internal
pair pays the endpoint expansion loss $Cw^4\le\beta^3$
on normalized boxes. This replaces the earlier
$C\beta^2$ bound. For the term without either
cost keep the whole endpoint matrix element.
At $t>\beta^2$ the trace difference needs at least
one residual, giving the integrable bound $C/t^2$
per start. The ordinary row sums justify the
fixed-cutoff expansions before integration.

Summing traces over at most $12V$ starts,
using the factorial for the trace exponential
and counting each collection of disjoint marked
cycles in all orders with the reciprocal factorial,
gives as in restoration §4

$$
 \left|Z_\eta/Z_4-1\right|\le
 C V\beta^{3A}e^{-\tau E_* N}
           \exp(C V\beta^{3A}e^{-E_*N/200000}).
$$

Since $E_*N/\log N\to\infty$ uniformly, reality
and $|Z_\eta|\le Z_4$ by empty reflection give the
first line of (2). For rows restricted to boxes
of radius $w$ the weighted bound per pair is
$C_\sigma/u$. Partition the four circles into
intervals of $w$ or $w+1$ sites since $w^2<N$.
After extracting the rate $(1-\xi)E_*$ at the
original support distance the remaining kernel
on boxes at maximum cyclic index distance $j$
is bounded by $e^{-\xi E_* w\max(j-1,0)/2}$.
There are at most $C(1+j)^3$ boxes in that shell
and $E_*w\ge1/2$. Thus the row and column sums
are bounded. Use Cauchy–Schwarz on endpoint lists,
sum the fixed number of matchings and use
$Z_4/Z_\eta\le2$ to obtain (2).
For site rows expand in coordinates, discard
repeated coordinates and sum each ordinary final
end over the distinct unused coordinates before
proceeding to the next pair. The price per pair
is bounded by

$$
   C u^{-1}
     \sum_{\substack{j\ge0\\{\rm site\ shells}}}
        (1+j)^3e^{-(1/40000-1/200000)E_*j}
                                      \le C'u^{-5}.
$$

This gives the stated arbitrary-degree estimate.

## 4. Physical parity and the two Ward products

For the original thermal partition $Z_N=Z_1$ let
$p_+,p_-$ be even and odd probabilities. With
$x=e^{-(1-\xi)E_*N}$ use (2) and
[balanced derivatives §§1–2](wilson_balanced_derivatives_dec14.md)
**f41a57a5a74ffc8eea959369157cdefe5a646198**,

$$
  0<2p_-=1-Z_{\rm periodic}/Z_1\le x/(1-x),\qquad
                  p_-/p_+\le x/(2-3x)\le x .
$$

For $R$ now a unit combination of the eight centered
clover–gluino outputs divided by $g$, with both
placements and spatial normalization $N^{-3/2}$,
use $\mu_{\pm,R}$ of the earlier endpoint §2.
Its weight at $E=\log(\lambda_i/\lambda_j)$ is
$|R_{ji}|^2\lambda_i^N/(p_\pm Z_N)$ for a transfer
transition from state $i$ of the indicated parity
to state $j$ of opposite parity, with eigenvalues
$\lambda_i,\lambda_j$. Reversing the transition
gives for any real cut $y$,

$$
 \mu_{+,R}((-\infty,y])
   =\frac{p_-}{p_+}\int_{E\le y} e^{NE}\,
                                  d\mu_{-,R^\dagger}(-E)
   \le C e^{-N((1-\xi)E_*-y)} .                                    \tag{4}
$$

Here the reflected measure is the pushforward
by energy reversal. The total masses are bounded
by balanced derivatives §2. For $0\le y\le(1-\xi)E_*$
the same bound applies to the sum of the two cuts
weighted by their thermal probabilities. This is
a finite-cutoff upper bound on spectral weight.

Now set $3\mid N$, $\beta=4/g^2=4\log N$, $t=N/3$.
Use both independent integrations, the point
probe, spatial sink, full and electric readings
$c_i,e_i$ and centered unit difference $\partial_0^c$
of [spectral rate §§5–6](wilson_spectral_rate_dec15.md)
**c5f9acd7ae0dde98a537873ceb39a8d85fe0964b**,

$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                  -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$

Since $N^{-1}\log(p_+/p_-)\ge(1-\xi)E_*$, the
earlier endpoint (4) now holds on (1),

$$
 \frac{1}{Z_N^2g^4}
  \left(\frac{|\widehat\delta_t|}{E_*+1/t}
      +\frac{|P_t|}{(E_*+1/t)^2}\right)
 \le C e^{-2(1-\xi)E_* t}
       \left(t^{-4}+
         \left(\frac{\ell}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4}
       \right)^2.                                                    \tag{5}
$$

Indeed balanced derivatives (6) and spectral rate
(1) apply at orders zero and one. Both
$(v+1/t)^j e^{-vt}$ for $j=0,1$ are nonincreasing
on $v\ge0$, so the lower bound on the log ratio
suffices. Each product uses two readings with one
or two differences respectively.

Let $\alpha_*=2G_0+4I_W$ be the positive
[one-loop magnitude §1](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
For every fixed $\kappa>0$, on the **entire**
cap $|m|\le1/2592$ the following implication holds
eventually for fixed $K,C_\kappa$,

$$
 \boxed{\begin{gathered}
    \max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
              \frac{N^{10}|P_t|}{Z_N^2g^4}\right)\ge\kappa\\
    \Longrightarrow\qquad
      -K\beta^{-5/9}\sqrt{1+\log\beta}<m
                    \le-\alpha_*g^2+C_\kappa g^{2+1/100}.
 \end{gathered}}                                                     \tag{6}
$$

Use (5) with $\xi=1/4$. Even after the powers of
$N$ the upper bounds tend uniformly to zero on
(1) since $E_* t\ge K N\beta^{-5/9}\sqrt\ell/6$.
The right endpoint is [moving exclusion (2)](wilson_moving_exclusion_dec15.md)
**1404a44f59046f1b6c84db17166b9c9de54104bd**.
Thus either floor, even on alternating subsequences,
implies $m<0$ and

$$
         \sqrt\beta\,|m|<K\beta^{-1/18}\sqrt\ell\to0.
$$

In particular this rules out any nonzero fixed
coefficient of the bare $g$ term under the stated
floor. The upper bound on $|m|$ still exceeds
the scale $g^2=4/\beta$ by an unbounded factor.

## 5. Separated odd tests and short zeros

For fixed $h,k,p$ let the rows split into two
odd groups at distance at least $cN$ for fixed
$c>0$. Each matching has a crossing, so $D\ge cN$.
With $\Lambda=O(N)$, $1/(uL)\to0$ and
$\log N/(uN)\to0$, the second line of (2)
tends to zero even in sums with total absolute
coefficient times row norms bounded by a fixed
power of $N$. A nonzero lower limit in modulus
on the cap requires $|m|<K\beta^{-5/9}\sqrt\ell$
eventually. Under the dense graded span, reflected
norm and common-domain supercharge assumptions of
the ordered path identities §5 with a nonzero
translation generator this implies

$$
             \sup_{N\ {\rm sufficiently\ large}}
                      \frac{\beta^{5/9}|m|}{\sqrt\ell}<\infty .
$$

Indeed on a subsequence with this ratio diverging
all fixed odd tests would have zero reflected norm,
even with constants depending on the test.
Density and bounded parity projection remove
the odd sector. The odd charges then vanish on
the common domain. The mixed algebra forces the
translations to vanish there and hence everywhere
by closedness. The hypotheses on this span and
algebra are additional.

For a distinct integer separation $t_N\to\infty$
consider any sequence of bare zeros on the cap
with $t_N^4 |m|\to21/2$. This includes **all**
zeros on the interval of [signed zeros (1)](wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90**
with diverging separation, and all such zeros
for $t_N=o(\beta^{1/350})$ by spectral rate (7).
The following readings are at the **same mass**
at the physical $t=N/3$, still with $\beta=4\log N$.
Write

$$
              F_N=\max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
                            \frac{N^{10}|P_t|}{Z_N^2g^4}\right).
$$

If $t_N=o(\beta^{5/36}\ell^{-1/8})$, then

$$
  \boxed{\displaystyle
    \limsup_{N\to\infty}\frac{t_N^4}{N}\log F_N\le-7,\qquad
    \limsup_{N\to\infty}\frac{t_N^4}{N}\log p_-\le-21/2 .}           \tag{7}
$$

Count zero weight as log minus infinity. Indeed
$u\beta^{5/9}/\sqrt\ell\to\infty$ so every fixed
$\xi$ is allowed eventually. We have $E_*/u\to1$
and $t_N^4\log N/N\to0$. The exponent in (5)
times $t_N^4/N$ tends to
$-2(1-\xi)(21/2)/3$, and that of the odd bound
to $-(1-\xi)21/2$. Send $\xi$ to zero.
No uniform extension of the short zero asymptotics
is assumed here.

Conversely, if a sequence with $t_N^4|m|\to21/2$
has $F_N\ge\kappa$ eventually, then (6) implies

$$
 \liminf_{N\to\infty}\frac{t_N\ell^{1/8}}{\beta^{5/36}}
       \ge\left(\frac{21}{2K}\right)^{1/4},
 \qquad
 \limsup_{N\to\infty}\frac{t_N}{\beta^{1/4}}
       \le\left(\frac{21}{8\alpha_*}\right)^{1/4}.
$$

For the second bound use $\beta|m|\ge4\alpha_*-o(1)$.
These inequalities neither produce a physical floor
nor give the retained sign or existence of a
common trajectory.

[Exact checks](check_wilson_curvature_endpoint_dec16.py)
test the dyadic choices, volume margin, path prices,
parity weights and the two distinct separations.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
