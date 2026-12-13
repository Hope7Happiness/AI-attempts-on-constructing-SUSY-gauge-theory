# Matching spatial and kinetic action on the two Wilson current cuts

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

## 1. Charged columns in both centerings

Use the [interacting charged-column theorem (1)–(6)](wilson_charged_curvature_dec13.md)
**d5e40b9498fc15633fd38715fa6cfcecc1bba5a8**
on its mass cap and logarithmic family with $V=N^4$,
$V_s=N^3$, $\beta=4/g^2$ and $\eta=(1+\log\beta)/
\lfloor\beta^{1/12}\rfloor$. Keep all physical sheets and
polarizations, signed interval conventions, parity choices,
periodic links, spatially periodic and temporally antiperiodic
spin, and the signed normalization $Z_N$. In each case take
the stated $\|\Psi\|_2^2\ge e^{-C_0N}$. The subscript $2$
uses the full Hilbert–Schmidt norm.

Let $v$ be the original spatial Wilson multiplication,
$B=v F_m^{\rm can}$ with the complete Fock density and
$K$ the temporal convolution. Use [the polar unitary in
§2 of the sheet rosters](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**,

$$
 G=B^{1/2}K^{1/2}=U T^{1/2},\qquad T=G^\dagger G,\quad
 T'=GG^\dagger,\qquad \Xi=U^\dagger\Psi .
$$

Here $\Psi$ is in the potential centering before any
additional balanced-frame change. Use the doubled spin
$l_e$ on link $e$ of the kinetic cut. With $I_\nu$ the
modified Bessel function and $\lambda_l(x)=2e^{-x}I_{l+1}(x)/x$,
define $u_l=\log[\lambda_0(\beta)/\lambda_l(\beta)]$.
Write $Q=K/\lambda_0(\beta)^{3V_s}$, so
$H_K=-\log Q=\sum_{e\ {\rm spatial\ links}}u_{l_e}$.
The generator of the scalar spatial action is
$H_v=-\log v$. We prove

$$
 \boxed{\begin{aligned}
 \frac{\|(H_K/V_s-9/4)\Xi\|_2+\|(H_v/V_s-9/4)\Psi\|_2}
      {\|\Psi\|_2}&\le C\sqrt\eta ,\\
 \frac{\|(Q^s U^\dagger-U^\dagger v^s)\Psi\|_2}{\|\Psi\|_2}
 &\le C\sqrt\eta\,(sV_s)e^{-c sV_s}
              +C\min(sV_s,1)e^{-cV_s}\qquad(s\ge0).
 \end{aligned}}                                                       \tag{1}
$$

Both first-line estimates have exponential concentration
and analogues in every fixed positive moment. In the second
line $Q^s\Xi$ and $U^\dagger v^s\Psi$ each obey the same
error bound relative to the input norm when compared with
$e^{-9sV_s/4}\Xi$. No large-label sector is discarded.

## 2. An exponential estimate for the entire kinetic cut

Use the probability of the commuting spin labels on
$\Xi$, with expectation $\mathbb E_\Xi$ given by the squared
norm of each joint projection divided by $\|\Xi\|_2^2$.
For a real function $W$ of these labels, the charged
factorization (2) transported by $U^\dagger$ gives

$$
 \log\mathbb E_\Xi e^W
  \le C N+\frac1N\log
     \frac{\operatorname{Tr}(e^{W/2}T e^{W/2})^N}{Z_N}.             \tag{2}
$$

Indeed $\Xi=(T^N/Z_N)^{1/(2N)}U^\dagger Y$ with
$\|Y\|_{2N/(N-1)}\le C e^{CN}$. Apply Schatten Hölder
after left multiplication by $e^{W/2}$ and square.
For unbounded weights below one can first cap $e^W$.
The trace also equals
$\operatorname{Tr}(B^{1/2}K e^W B^{1/2})^N$ by equality
of the nonzero spectra of the two positive squares.
Convergence of the kinetic multipliers in trace norm
at each fixed cutoff suffices after bounded congruence
and taking the $N$th power. The cap on the left is
removed by monotone convergence.

Fix one spatial direction, writing $e$ in the sums
below for its $V_s$ bonds. For sufficiently small real
$h$ take
$W=\sum_{e\ {\rm bonds}}\log[\lambda_{l_e}(\beta e^h)/
\lambda_{l_e}(\beta)]$. The trace changes exactly one
temporal plaquette coefficient from $\beta$ to $\beta e^h$.
Each one-link sequence is summable with multiplicities
$(l+1)^2$ by its character expansion at identity.
The signed upper estimate [all periods (10)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**
at $1-e^h$ therefore gives, with $\mu=3(V-1)/(4V)$,

$$
   \log\mathbb E_\Xi e^W\le
    CN+V_s[(1-e^h)\mu+C(\eta+h^2)] .                                 \tag{3}
$$

## 3. Paying for high representations

Set $d(l)=l\log(1+l/\beta)$ and $j=\lceil\sqrt\beta\log\beta\rceil$.
For a fixed small $a>0$ we claim

$$
 \boxed{\displaystyle
 \log\mathbb E_\Xi \exp\left(
    a\sum_{\substack{e\ {\rm bonds}\\l_e\ge j}}d(l_e)\right)
    \le C N^2 + C V_s e^{-c(\log\beta)^2}.}                          \tag{4}
$$

For the one-link estimates put
$b_c(x)=\exp[-\operatorname{arsinh}(c/x)]$.
The [adjacent ratio calculation (11)](../joint65_20261211/electric_thermal_law_dec12.md)
**8c04257a1db4009561a18ff25846855a63fec957**
gives $I_{\nu+1}/I_\nu<b_{\nu+1/2}$ at $x>0$.
By the Bessel recurrence the reciprocal of this ratio
is $2(\nu+1)/x+I_{\nu+2}/I_{\nu+1}<1/b_{\nu+1}$
since $b_{\nu+3/2}<b_{\nu+1}$. Thus

$$
 \sum_{\substack{1\le\nu\le l\\\rm Bessel\ orders}}
        \operatorname{arsinh}((\nu+1/2)/\beta)
 \le u_l\le
 \sum_{\substack{1\le\nu\le l\\\rm Bessel\ orders}}
        \operatorname{arsinh}((\nu+1)/\beta).
$$

The last half of the first sum gives $u_l\ge d(l)/4$,
using $\operatorname{arsinh} x\ge\log(1+x)$ for $x\ge0$
and concavity of the logarithm. The upper sum gives
$u_l\le4d(l)$ by $\operatorname{arsinh} x\le\log(1+2x)$.
For $a_0=1/16$ let
$M_l=(e^{a_0 d(l)}-1)\mathbf1_{\{l\ge j\}}$. Consequently

$$
 p=\sum_{\substack{l\ge0\\\mathrm{doubled\ spins}}}
       (l+1)^2\lambda_l(\beta)M_l\le C e^{-c(\log\beta)^2}.
$$

Indeed $\lambda_0\le1$, $d(j)\ge(\log\beta)^2/2$ eventually
by $\log(1+x)\ge x/(1+x)$ and $j\le\beta$.
After extracting $e^{-d(j)/16}$, the remaining sum
is at most polynomial in $\beta$ by splitting at $\beta$
and using $d(l)\ge l\log2$ above it.

Apply the [unequal-slab proof of (3)–(5)](../joint65_20261211/wilson_all_periods_dec12.md).
With $n=2\lfloor N/8\rfloor$, in each spatial direction
use its $n$ slabs of lengths four and five and choose
the bond origins at offset one in all three directions.
For the $n^3$ selected bonds use $e^W=\prod_{e\ {\rm selected}}
(1+M_{l_e})$ in (2). We detail the only change in that
proof. On each time step the extra kernel is

$$
 \sum_{\substack{l\ge0\\\mathrm{doubled\ spins}}}
       (l+1)\lambda_l(\beta)M_l\,\chi_{l/2},
$$

where $\chi_{l/2}$ is the spin character. The series is
absolutely uniform, real, central, inversion invariant
and bounded by $p$. Thus all crossing positions in the
subset expansion have the same reflection rule. The
marks still occur at every time and the fermion and Gauss
factors are unchanged. The replicated nonempty cell
with $k$ marked positions has $k n^4$ marks in a
common orientation, $1\le k\le5$. Its upper bound
relative to the corresponding four-antiperiodic integral
is $p^{kn^4}e^{C 5^4 n^4}$, since the transverse missing-face
comparison retaining at least $1/11$ of the action uses
only the kernel supremum. Empty cells retain the full
four-antiperiodic factor. Taking the $1/n^4$ powers and
using the same surface comparison, the trace ratio on
the right of (2) is at most
$e^{CN^3}(1+C p)^{Nn^3}$. This argument uses the
partition bound before differentiating, so it does not
require $M_l$ to be a projection.

Translate the spatial selection uniformly. Each origin
appears with fraction $n^3/V_s\ge1/125$ for $N\ge36$.
Apply scalar Jensen to the exponential of the average
of the translated $W$ in the **same** column. The estimate
in (2) holds at every translation. This proves (4) with
$a=a_0/125$.

## 4. Identification of the kinetic constant

For $l<j$, uniformly at $x=\beta e^y$ for small fixed
$|y|$, use (11) of the adjacent ratio calculation with
$\nu=l+1$, $c_l=l+3/2$. It gives

$$
 x\partial_x\log\lambda_l(x)
     =\sqrt{x^2+c_l^2}-x-\tfrac32
          +O(x e^{-x/2}+c_l/x).
$$

The two sums in §3 and $|\operatorname{arsinh} z-z|
\le z^3/6$ for $z\ge0$ give
$u_l=l(l+2)/(2\beta)+O(j/\beta+j^4/\beta^3)$.
Expanding the square root, its difference from $x$ is
$e^{-y}u_l+O(j/\beta+j^4/\beta^3)$.
The total error per bond is $O(\beta^{-1/2}(\log\beta)^4)$.
For $l\ge j$ the derivative is bounded in modulus by
$C d(l)$ by the same formula and rationalizing the
square root for $l\le\beta$. For both signs of $h$,

$$
 \left|W-(1-e^{-h})\sum_{e\ {\rm bonds}}u_{l_e}
                    +\tfrac32 h V_s\right|
  \le C |h|\left[V_s\beta^{-1/2}(\log\beta)^4
          +\sum_{\substack{e\ {\rm bonds}\\l_e\ge j}}d(l_e)\right].
$$

Put $b=(1-e^{-h})/2$. Take Cauchy on the exponential
of half this decomposition, using (3) for $W$ and (4)
for $C|h|$ within its radius. Since
$\mu=3/4+O(V^{-1})$, the linear terms after centering
cancel, and

$$
 \log\mathbb E_\Xi
 \exp\left[b\left(\sum_{e\ {\rm bonds}}u_{l_e}-\tfrac34 V_s\right)\right]
                 \le C V_s(\eta+b^2) .                             \tag{5}
$$

Here $N^2/V_s=1/N\le\eta$ eventually. The map from $h$
covers a fixed two-sided neighborhood of zero.
The exponential Markov bound for $|b|=c\min(y,1)$ in
the appropriate direction gives for $y\ge C\sqrt\eta$

$$
 \Pr_\Xi(|H_K/V_s-9/4|\ge y)
                  \le 6 e^{-c V_s\min(y^2,y)}                       \tag{6}
$$

by a union bound over the three directions.
The same bound with a possible change in constants for
$H_v/V_s$ on $\Psi$ follows from charged curvature (1)
and the three spatial orientations. Integration gives
the asserted moments, in particular the first line of (1).

For $x\ge1$, $t=sV_s$ the difference between $e^{-tx}$
and $e^{-9t/4}$ is at most $t e^{-t}|x-9/4|$.
For $0\le x<1$ use $C\min(1,t)$ and the exponentially
small probability in (6) or its spatial counterpart.
Apply first on $\Xi$ and then on $\Psi$, and take
the triangle inequality after the polar change.
This proves (1), including times of order $1/V_s$.

[Exact checks](check_wilson_kinetic_cut_dec13.py)
test the sparse replica count, both signed tilt parameters,
the Bessel comparisons and the polar matching. The scalar
comparison acts on the two columns at their own cuts.
It does not interchange the original electric and magnetic
marks, or estimate the Ward numerator divided by its
physical signal. The full signed tuning problem remains open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
