# Leading magnetic commutator on the actual Wilson current columns

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. The limiting slope and the maximizing time

Keep precisely the **balanced potential** columns $X$
of [magnetic generator §§1–4](wilson_magnetic_generator_dec13.md)
**7f7f715d36921086cab865a35b4e9a3a9ba06564**.
These include the two full thermal arcs of the original
electric and magnetic signal, in either order, at $t=N/3$
and its fixed shifts on $3\mid N$. Keep periodic links and
spatial spin, antiperiodic time spin, full signed Wilson
normalization, $V_s=N^3$, $|m|\le1/2592$, $\beta=4/g^2$
with $\beta/\log N$ in a compact positive interval.
Use $Q$, $H_K=-\log Q$ and the four outputs of
$A=\widehat\chi_f/g$ there, with no mass derivatives.
Use any real deterministic plane profiles $f_{ij}$ of
combined squared sum one. Other norms follow by homogeneity.

Write $\int_k$ for integration on $[-\pi,\pi]^3$
with measure $d^3k/(2\pi)^3$. For each direction $i$ set
$a_i(k)=2-2\cos k_i$, $a(k)=\sum_{i\ {\rm axes}}a_i(k)$,
$h(k)=\sqrt{a(k)(a(k)+4)}$. Let
$\widehat f_{ij}(p)=N^{-3/2}\sum_{y\ {\rm sites}}e^{ip\cdot y}f_{ij}(y)$
on the spatial momentum grid. Define the two quantities
appearing in the limit by

$$
 \begin{aligned}
 \tau &=\frac34\int_k h(k),\\
 S_m(f)&=\frac32
   \sum_{\substack{i<j\\{\rm spatial\ planes}}}
   \sum_{p\ {\rm grid\ momenta}}|\widehat f_{ij}(p)|^2
     \int_k
       \frac{h(k)(a_i(k)+a_j(k))
                   \cos^2(k_i/2)\cos^2(k_j/2)}
            {1+m+a(p-k)/2} .
 \end{aligned}                                                       \tag{1}
$$

Then $9/32\le S_m(f)\le21$, $\tau>0$. Uniformly over
these profiles, masses and measured columns,

$$
 \boxed{\begin{aligned}
 \frac{\|[H_K,A]X\|_2^2}{\|X\|_2^2}&=S_m(f)+o(1),\\
 \sup_{u\ge0}\left|
 V_s\frac{\|[Q^{u/V_s},A]X\|_2}{\|X\|_2}
            -u e^{-\tau u}\sqrt{S_m(f)}
                      \right|&\longrightarrow0 .
 \end{aligned}}                                                       \tag{2}
$$

Here $o(1)$ tends to zero as $N$ tends to infinity.
Consequently the supremum over fractional time $s$
of the norm ratio is
$(\sqrt{S_m(f)}/(e\tau)+o(1))/V_s$. Any choice attaining
that supremum up to additive $o(1/V_s)$ satisfies
$sV_s\to1/\tau$, since the limiting shape has its
strict unique maximum there and the coefficient is
bounded below. The physical common profile $V_s^{-1/2}$
on all three planes uses (1) **without** dividing its
right side by three. It has squared profile norm three.

## 2. Kinetic energy in the potential column

Use the angular derivatives $d=D/\sqrt\beta$ with
$D$ the left derivative for one generator $-i\sigma_j/2$,
and the ordered contraction of [charged slice (1)–(4)](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**.
Let $C$ denote the oriented spatial curl on the infinite
unit lattice, $H=[(C^\dagger C)(C^\dagger C+4)]^{1/2}$
on bonds. We first transfer that contraction to ordinary
$d$ in the balanced norm. Write $X=L^\dagger\sqrt v\,Y$
as in magnetic generator §2. In
$(L^\dagger\sqrt v)^{-1}d(L^\dagger\sqrt v)$ as a
differential operator the scalar part gives exactly
$p=d+(d\log v)/2$. More directly,

$$
 dX=L^\dagger\sqrt v\,pY
              +[(dL^\dagger)L^{-\dagger}]X .
$$

Every fixed ordered derivative of the bracket has norm
at most $C/\sqrt\beta$ by magnetic generator §2.
Apply this identity successively, with the same left
factor for the next $pY$. The error of replacing any
fixed word in $d$ on $X$ by the corresponding $p$ word
on $Y$ with that factor is at most
$C\beta^{-1/2}\|X\|_2$ by the mixed moments there.
Bounded gauge polynomials may be interleaved, since
each scaled derivative hitting an unscaled transport
also costs $C/\sqrt\beta$ for fixed length.
For comparisons in one patch transport all color labels
to its root **before** setting transports to identity.
The local tree estimate of [thermal slice §2](../joint65_20261211/wilson_slice_limit_dec12.md)
**f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5**
applies to the transported coefficients by charged slice
§4. Thus the ordered derivative pair costs $-H/16$ per
equal color. Products at patches separating to infinity
use the separate contractions of charged slice §1.

Put $H_{\rm C}=-2\sum_{e,j\ {\rm link,\ generator}}d_{e,j}^2$,
with eigenvalue $\sum_{e\ {\rm links}}l_e(l_e+2)/(2\beta)$
for doubled spins $l_e$. By the one-link adjacent bounds
of [kinetic cut §3](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad**
and $0\le y-\operatorname{arsinh}y\le y^3/6$ for $y\ge0$,

$$
 \left|u_{l+1}-u_l-\frac{l+3/2}{\beta}\right|
         \le \frac1{2\beta}+\frac{(l+2)^3}{6\beta^3}.                \tag{3}
$$

Summing up to $l$ and using all fixed local spin moments
from magnetic generator (3) gives
$\|(H_K-H_{\rm C})X\|_2\le C V_s\beta^{-1/2}\|X\|_2$.
Each summand of $H_{\rm C}$ is local. The normalized
expectation per site on $X$ converges to
$2\cdot3\int_k\operatorname{tr}H(k)/16=\tau$.
Indeed the spatial curl square has eigenvalues $0,a,a$
and hence $\operatorname{tr}H(k)=2h(k)$.
In the second moment the terms at distances through $L_0$
contribute at most $C(2L_0+1)^3/V_s$ after division by
$V_s^2$, by the local moments. The other centered products
tend to zero uniformly as first $N$ and then $L_0$ increase.
Otherwise a sequence of distances tending to infinity
would contradict the two-patch contraction just proved.
We obtain

$$
              \|(H_K/V_s-\tau)X\|_2=o(1)\|X\|_2 .                  \tag{4}
$$

The constant $9/4$ of kinetic cut belongs to the other
centering, on $\Xi$. Equation (4) uses the balanced
potential column throughout.

## 3. The differentiated magnetic clover

For the difference between $[H_K,A]$ and $[H_{\rm C},A]$
use (3) across the at most $2n+4$ steps of each label
change on a walk of length $n$. The bound on one
difference is $C(1+n)^4\beta^{-1}(1+l_e/\sqrt\beta)^3$
for $\beta\ge1$. The fixed-shift and odd support proof in
magnetic generator §3 now gives

$$
        \|[H_K-H_{\rm C},A]X\|_2\le C\beta^{-1/2}\|X\|_2
$$

including $g^{-1}$. On smooth columns Leibniz gives

$$
 [H_{\rm C},A]=
  -\beta^{-1/2}\sum_{e,j\ {\rm link,\ generator}}
                        (D_{e,j}^2\widehat\chi_f)
  -2\sum_{e,j\ {\rm link,\ generator}}
                        (D_{e,j}\widehat\chi_f)d_{e,j}.             \tag{5}
$$

Each derivative inside parentheses acts on the coefficient
of the canonical row. Uniformly in the profiles, truncating
the walks in (5) above length $n$ costs $C e^{-c n}\|X\|_2$.
In fact at a fixed walk the number of hits and the norms
of differentiated coefficients grow only polynomially.
Put derivatives on the right, also in each adjoint. Their
norms on $X$ are bounded by §2 and the terms still
anticommute at disjoint supports. Apply the displacement
sum in magnetic generator §3. The same proof on the
first term of (5) alone gives $C\beta^{-1/2}\|X\|_2$.

Here is the local calculation for the second term.
Work at a fixed walk cutoff. The adjoint of the
annihilator half of $A$ gives its creator half by the
constant unitary spin pairing of [the original CAR
square (6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md)
**c7583abcece761d8ac4a7362f31b2bc2f6291110**.
The coefficients are real, including the profile and
truncated mass frame. The commutator with $H_{\rm C}$
preserves this pairing up to a minus sign. Thus the
sum of squared action norms over four outputs is
exactly one half the sum for both adjoint orders.
Expand that anticommutator in the two base sites.
Only bounded displacements survive at fixed truncation.
Consequently all errors tending to zero for a fixed
pair are summable uniformly by Cauchy on the profiles.

In those terms commute the derivatives in (5) to
the right. Each derivative on another coefficient
costs $C_n/\sqrt\beta$. The commutator between two
scaled derivatives costs at most $C/\sqrt\beta$ times
a scaled derivative. Hence in the leading anticommutator
the two derivative slots commute and its Fock factor
is exactly a scalar by the canonical anticommutation
relations. In particular one needs no free-state
approximation for a single unpaired balanced creator.
For a real commuting list of coefficients on the three
planes the summed square in either order is twice the
sum of squared coefficient norms by the cited (6).
Polarize this identity with real commuting derivative
variables, contracting the symmetric pairs after
putting the adjoint derivative's minus sign outside.

Use §2 on the remaining gauge coefficients and derivatives.
At identity links the clover itself vanishes. Terms
differentiating a transport or the mass frame instead
of the clover therefore have zero flat coefficient.
The [four original leaves in magnetic increments §2](wilson_magnetic_increments_dec13.md)
**14c7ed6b8ddf66afadb2d476a6e7b4217265e180**
give $F_{ij}$ equal to half the sum of their imaginary
quaternions. Each oriented derivative of an imaginary
quaternion at identity contributes its signed curl
entry divided by two. Thus the derivative of $F_{ij}$
at identity is the average of the four oriented curl
rows based on these faces. Denote it by $\bar C_{ij}$.
The ordered product of the two scaled derivatives
with one adjointed has covariance $H/16$ per color.

## 4. Spatial sum and time limit

Remove the walk cutoff using the uniform tails proved
above. The product of the two free mass frames has symbol
$(1+m+a/2)^{-1}$. The clover factor has symbol

$$
  (\bar C_{ij} H\bar C_{ij}^\dagger)(k)
       = h(k)(a_i(k)+a_j(k))\cos^2(k_i/2)\cos^2(k_j/2).
$$

Indeed the plane row of the curl lies in the transverse
bond space and has squared length $a_i+a_j$. The four
translations give the two squared cosines. At a fixed
displacement multiply the mass-frame and clover kernels
entrywise and sum the profile products. Equivalently,
Fourier transform the product, giving the convolution
in (1). This step first holds for the finite-range
mass-frame product and the infinite-lattice clover
covariance sampled at each retained displacement.
The finite spatial profile is periodic, so its displacement
sum evaluates that Fourier series on the spatial grid.
The mass-frame series converges absolutely and uniformly
in the cap. The coefficient is $4\cdot2\cdot3/16=3/2$
from (5), the full canonical square, color and the
derivative contraction. This proves the first line of (2).

For one coordinate, the three integrals of
$a_i^r\cos^2(k_i/2)$ at orders zero, one and two are
$1/2,1/2,1$, by averaging the Laurent polynomial.
Thus the integrals of $a_i+a_j$ and $(a_i+a_j)^2$
against the two cosines squared are $1/2$ and $3/2$.
Use $a_i+a_j\le h\le14$, the denominator in $(1/2,8)$,
and Parseval. This gives both constants in §1.

For bounded $u\ge0$ the vector
$Z=(Q^{u/V_s}-e^{-u\tau})X$ has norm $o(1)\|X\|_2$
uniformly by (4) and the Lipschitz bound on the exponential.
The same holds after any fixed local spin power
$(1+l_e/\sqrt\beta)^r$, by interpolation with twice that
order and magnetic generator (3). Applying its §3 with
$p=1$ on $Z$ gives $\|[H_K,A]Z\|_2=o(1)\|X\|_2$
by the summable walk costs. Now use (4) of that proof
at Taylor order two. After multiplication by $V_s$
its remainder is at most $C u^2/(V_s\sqrt\beta)$ in the
same norm units. For $L_0\le u\le V_s$, (2) there
bounds the scaled norm by $C u e^{-cu}$. Above $V_s$
it gives $C V_s e^{-cV_s}$. Let $L_0$ increase to infinity.
This proves the second line of (2).

[Exact checks](check_wilson_magnetic_speed_dec13.py)
test the generator factors, the clover symbol, canonical
square and both angular constants. The commutator uses
the full gauge kernel acting on the measured columns.
The complete interacting transfer still contains the
spatial density factors. No sign of the physical Ward
numerator follows from (2).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
