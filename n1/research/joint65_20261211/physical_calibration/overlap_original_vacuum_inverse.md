# Original-vacuum plaquette inversion at fixed positive spacing

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, agent
`/root`. Date: 11 December 2026 (Asia/Shanghai). Route:
`adjoint_overlap`; Issue 305. Input main:
`caf5d4954de9e26069f46a8622224f4e525a65bb`.

This note uses the original complete gauge integral at fixed positive
physical lattice spacing. Its observable is the original elementary
plaquette. All gauge links and the full Majorana polynomial are integrated.
It is a finite-spacing gauge-coupling inversion result. The observable is
not identified with the retained plaquette of a finer generated history.
The distinction matters when applying C16.

## 1. Existing inputs and the new conclusion

The notation \(Z_m,\beta,N,V=N^4,U_p,D_m,C\) is that of the
[original measure][measure] and [massless pressure theorem][pressure].
There are \(6V\) unoriented elementary plaquettes, counted with the
positive orientation for their trace. We retain the existing Wilson
energy from [the running pressure note][running]:

\[
 E=\sum_p\left(1-\frac12\operatorname{Tr}U_p\right)
   =\frac{S_W}{4},\qquad 0\le E\le12V .
\]

Expectation and variance below are under the original normalized
gauge law with weight
\(\prod_pW_\beta(U_p)\operatorname{Pf}(CD_m(U))\).
Here \(m\in[0,1]\), \(N\ge4\) is even, space is periodic and the Majorana
time boundary is antiperiodic. The scalar is nonnegative on every admitted
component and \(Z_0>0\). The original source polynomial and all its
saturated coefficients remain unchanged.

The previous running-pressure theorem already proves the energy scale
and exponential energy tails under the original vacuum and terminal
top-word laws. Those results are inputs, not a new claim here.
The present additions are:

1. A fully explicit pressure envelope and inverse interval.
2. Strict finite-volume uniqueness after every original integration.
3. A common volume-subsequence construction for the inverse and the
   bounded physical gauge algebra; outside a countable exceptional set
   the inverse converges on one pressure subsequence.

The pressure argument below applies uniformly to \(m\in[0,1]\).
The common-volume construction in Section 5 fixes \(m=0\).

## 2. Exact pressure constants

Equation (1) of [the massless pressure theorem][pressure], together with
\(\operatorname{Pf}(CD_0)\le\operatorname{Pf}(CD_m)\le1\) from
[the complete mass polynomial][mass], gives

\[
\begin{aligned}
e^{-6\beta V}Z_m(\beta)
&\ge
2^{-180V}
\left(\frac{\rho^3}{192}\right)^{3V+1}
\left(\frac{e^{-8/3}}{24\cdot960^3}\right)^{6V}
e^{-48\beta V\rho^2},\\
e^{-6\beta V}Z_m(\beta)
&\le
\left(\frac{12}{(1+\beta)^{3/2}}\right)^{3(V-N^3)} .
\end{aligned}                                                     \tag{1}
\]

Take exactly
\[
 \rho=\frac{2^{-22}}{\sqrt{1+\beta}}.
\]
The elementary bounds used in (1) are
\[
\begin{gathered}
192<2^8,\qquad 24<2^5,\qquad960<2^{10},\\
e^{8/3}<e^3<3^3<2^5,\qquad
\frac{e^{-8/3}}{24\cdot960^3}>2^{-40},\\
48\beta\rho^2<1,\qquad e^{-48\beta V\rho^2}>e^{-V}>2^{-2V},\\
180V+74(3V+1)+240V+2V=644V+74\le645V .
\end{gathered}
\]
The last inequality uses \(V=N^4\ge256\). Consequently
\[
e^{-6\beta V}Z_m(\beta)
\ge2^{-645V}(1+\beta)^{-9V/2-3/2}.                    \tag{2}
\]

For
\[
0\le\beta\le2^N-1
\]
one has
\[
(1+\beta)^{3/2}\le2^{3N/2}\le2^V,\qquad
(1+\beta)^{9N^3/2}\le2^{9V/2},
\]
and \(12^{3(V-N^3)}\le2^{12V}\). Thus the entire physical integral obeys
\[
\boxed{
2^{-646V}(1+\beta)^{-9V/2}
\le e^{-6\beta V}Z_m(\beta)
\le2^{17V}(1+\beta)^{-9V/2}.
}                                                               \tag{3}
\]
No inverse eigenvalue or absolute-to-signed comparison enters (3).
The new constants are deliberately conservative.

## 3. The exact physical response and its strict sign

Only the Wilson exponential depends on \(\beta\). Boundedness of \(E\)
justifies differentiation of the finite original integral at every order:
\[
\begin{aligned}
\frac{d}{d\beta}\log\!\left(e^{-6\beta V}Z_m(\beta)\right)
  &=-\langle E\rangle_{\beta,m},\\
\frac{d^2}{d\beta^2}
 \log\!\left(e^{-6\beta V}Z_m(\beta)\right)
  &=\langle E^2\rangle_{\beta,m}-\langle E\rangle_{\beta,m}^2,\\
\frac{d}{d\beta}\frac{\langle E\rangle_{\beta,m}}{6V}
  &=-\frac{\operatorname{Var}_{\beta,m}(E)}{6V}.
\end{aligned}                                                     \tag{4}
\]

The variance is strictly positive. At the identity gauge field the
thermal free operator is invertible, the original oriented Pfaffian is
positive, and the smooth plaquette factor is positive. These remain
positive on an open neighborhood. Inside that neighborhood, changing
one original link continuously changes the six plaquettes incident on
it and hence changes \(E\). Two disjoint smaller neighborhoods therefore
have positive original probability and disjoint energy ranges.
This proves
\[
\operatorname{Var}_{\beta,m}(E)>0
\quad\text{for every finite }\beta\ge0,\quad0\le m\le1.              \tag{5}
\]
The argument retains the full thermal Pfaffian, rather than assigning a
Gaussian covariance to the already-integrated gauge law.

The negative logarithm of the shifted partition, divided by \(V\), is
concave. Use its forward secant between
\[
\beta
\quad\text{and}\quad
2^{150}(1+\beta)-1 .
\]
Equation (3) gives
\[
\begin{aligned}
&-\log\!\left(e^{-6[2^{150}(1+\beta)-1]V}
             Z_m(2^{150}(1+\beta)-1)\right)\\
&\hspace{18mm}
+\log\!\left(e^{-6\beta V}Z_m(\beta)\right)\\
&\qquad\ge
V\left(\frac92\,150-646-17\right)\log2
=12V\log2.
\end{aligned}
\]
For a differentiable concave function, its derivative at the left
endpoint is at least its forward secant. It follows that
\[
\langle E\rangle_{\beta,m}
\ge\frac{12V\log2}{(2^{150}-1)(1+\beta)}.              \tag{6}
\]

For the backward secant between \((\beta-1)/2\) and \(\beta\),
the same two bounds give
\[
\begin{aligned}
&-\log\!\left(e^{-6\beta V}Z_m(\beta)\right)
+\log\!\left(e^{-3(\beta-1)V}Z_m((\beta-1)/2)\right)\\
&\qquad\le
V\left(\frac92+646+17\right)\log2
=\frac{1335}{2}V\log2 .
\end{aligned}
\]
The derivative at the right endpoint is at most the backward secant,
whose interval length is \((1+\beta)/2\). Therefore
\[
\langle E\rangle_{\beta,m}
\le\frac{1335V\log2}{1+\beta}.                       \tag{7}
\]

Both secants are in the domain of (3) when
\[
N\ge152\text{ is even},\qquad
1\le\beta\le2^{N-150}-1 .
\]
Combining (6) and (7) proves the exact full-measure bounds
\[
\boxed{
\frac{2\log2}{(2^{150}-1)(1+\beta)}
\le\frac{\langle E\rangle_{\beta,m}}{6V}
\le\frac{445\log2}{2(1+\beta)}.
}                                                               \tag{8}
\]

For example, the original running value \(\beta_N=4\log N\) belongs to
this interval for every even \(N\ge160\). Indeed
\(\log N\le N/2\) for \(N\ge2\), and
\[
1+4\log N\le1+2N\le2^{N-150}\quad(N\ge160).
\]
The last inequality holds at \(N=160\), where \(321<1024\), and is
preserved when \(N\) increases by one. If \(3\mid N\) is also imposed,
\(N\ge162\) suffices. This is a uniform response bound, not a construction
of a finer interacting trajectory from the finite-spacing inverse.

## 4. A unique original-plaquette inverse with explicit bounds

At fixed finite \(N,m\), the physical plaquette deficit
\(\langle E\rangle_{\beta,m}/(6V)\) is continuous and strictly decreasing.
It tends to zero as \(\beta\) tends to infinity.

For completeness, fix any positive number smaller than \(12V\).
There is a neighborhood of the identity on which the energy is less
than half that number and the original massless density without its
Wilson exponential has strictly positive integral. The integral on
the set with energy at least that number has an extra decaying
factor \(e^{-\beta\,(\text{that number})/2}\) relative to this lower
bound. Splitting the energy integral into those two sets gives the
claimed zero limit. This uses only the compact original integral.

Thus every prescribed plaquette deficit strictly between zero and its
value at \(\beta=0\) has exactly one inverse. More explicitly, prescribe
a fixed positive value satisfying
\[
0<\text{prescribed plaquette deficit}
<\frac{\log2}{2^{150}-1}.                              \tag{9}
\]
For every sufficiently large even \(N\) such that
\[
\frac{445\log2}{2^{N-149}}
<\text{prescribed plaquette deficit},                 \tag{10}
\]
the value at \(\beta=1\) is strictly above the target and the value at
\(\beta=2^{N-150}-1\) is strictly below it. The unique inverse lies
strictly between those two endpoints and satisfies
\[
\boxed{
\frac{2\log2}
 {(2^{150}-1)(\text{prescribed plaquette deficit})}-1
\le\beta\le
\frac{445\log2}
 {2(\text{prescribed plaquette deficit})}-1 .
}                                                               \tag{11}
\]
This interval is independent of volume and of \(m\in[0,1]\).
It lies in the positive real coupling domain.

As an exact nonempty example, choose the target \(\log2/2^{151}\).
Condition (10) holds for every even \(N\ge310\), because
\[
445<2^{N-300}.
\]
Equation (11) then reads
\[
\frac{2^{152}}{2^{150}-1}-1
\le\beta\le445\,2^{150}-1 .                           \tag{12}
\]
The theorem does not optimize these constants.

The physical side length of this elementary plaquette is held fixed.
Holding its deficit at a fixed nonzero value while sending its physical
side length to zero is a different prescription and is not licensed by
this result. In particular, (9) is not substituted for the prescribed
running bare family or for a retained observable after many blocks.

## 5. One pressure subsequence and its physical gauge functionals

Fix \(m=0\) and the physical lattice spacing. On every compact
nonnegative coupling interval the functions
\[
 -\frac1{N^4}\log\!\left(e^{-6\beta N^4}Z_0(\beta)\right)
                                                                    \tag{13}
\]
are uniformly bounded for sufficiently large even \(N\), by (3), and
are uniformly \(12\)-Lipschitz, by (4) and \(0\le E\le12V\).
Choose a uniformly convergent subsequence on each interval with
integer endpoints and take the diagonal subsequence. The same sequence
then has a continuous concave limiting pressure on all finite
nonnegative coupling intervals. This sequence is selected before a
target in (9) is chosen.

For a fixed target satisfying (9), the finite inverse is the unique
maximizer, over positive \(\beta\), of (13) minus
\(6\beta(\text{prescribed plaquette deficit})\).
By (11) all these maximizers lie in one compact interval. Uniform
convergence implies that every accumulation point maximizes the
limiting expression on that interval.

There are at most countably many targets for which the limiting
expression has more than one maximizer. If there are two, concavity
makes the pressure affine on their intervening interval, with slope
equal to six times that target. Maximal nonempty open affine intervals
of distinct slopes are disjoint, and each contains a distinct rational
number. They form a countable set. For every other target the inverse
therefore converges on the common pressure subsequence. At an exceptional
target the inverse still has convergent subsequences inside (11); a
unique limiting inverse has not been proved there.

On any resulting sequence of calibrated finite boxes, the original
gauge marginal is a probability measure on compact SU(2) link variables.
For every finite set of links, the finite-box laws have a convergent
subsequence. A diagonal choice over the countable collection of link
sets gives compatible limits for all bounded continuous gauge-cylinder
observables. This further subsequence preserves the already obtained
coupling limit.

Gauge invariance and lattice translations pass to the same limit.
Finite translation invariance follows by translating the full hopping
operator and transporting its antiperiodic seam by the corresponding
field-independent sign change; its determinant is one on the twelve
Majorana coordinates per translated site. This is an exact change of all
integration variables. Moving the seam does not set its holonomy to one.

In particular, translation invariance converts \(V^{-1}\langle E\rangle\)
to the expectation of the six plaquettes based at the origin. Their
bounded continuous local function survives the cylinder limit. The
limit consequently obeys exactly
\[
\frac16
\left\langle
\sum_{\mu<\nu}
\left(1-\frac12\operatorname{Tr}U_{\mu\nu}(0)\right)
\right\rangle
=\text{prescribed plaquette deficit}.                            \tag{14}
\]
Its support is not confined to configurations with every plaquette equal
to identity, because the right side is positive. This is a finite-spacing
gauge statement. It does not identify an interacting continuum source
hierarchy.

## 6. Acceptance boundary

Equations (4)–(14) concern the original vacuum and all original gauge
integrations. They do not replace the full source polynomial by its
scalar body in any source theorem.

Still missing for C16 are a prescribed coarse observable on the finer
history, simultaneous remaining mass and wavefunction conditions,
all generated interaction estimates, next-step admission, and a common
arbitrarily deep ultraviolet history. The pressure subsequence above
does not establish a full-volume unique inverse at every target.
For C14 and C18, a bounded gauge-cylinder functional gives no bound for
the ratio of a saturated Majorana numerator to the massless vacuum.
No unrestricted fermionic, reflection-positive, or continuum hierarchy
is inferred from this positive gauge marginal.

The existing C14–C18 statuses remain partial. The calculations in this
note therefore carry no new default scoring credit.

[pressure]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/caf5d4954de9e26069f46a8622224f4e525a65bb/n1/research/overlap_adjoint_20261205/massless_vacuum_pressure.md
[running]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/caf5d4954de9e26069f46a8622224f4e525a65bb/n1/research/overlap_adjoint_20261205/running_massless_pressure.md
[measure]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/caf5d4954de9e26069f46a8622224f4e525a65bb/n1/research/overlap_adjoint_20261205/measure_and_chiral.md
[mass]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/caf5d4954de9e26069f46a8622224f4e525a65bb/n1/research/overlap_adjoint_20261205/spectral_mass.md
