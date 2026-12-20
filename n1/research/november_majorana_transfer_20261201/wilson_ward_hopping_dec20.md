# A pure analytic center for the Wilson hopping logarithm

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and D01. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
20 December 2026, UTC. Input main
**e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6**.

## 1. Two bounds on the same fields

Use [the hopping disk §§1–3](wilson_hopping_arc_dec13.md)
**d1dcefa1c7fd8e76c784ec2fb97879cf683d0250**.
Keep the periodic Wilson gauge field on $V=N^4$ sites,
$\beta=4/g^2=4\log N$, periodic spatial and antiperiodic
temporal spin. The adjoint Majorana Pfaffian $P_m$ uses the
negative exponent and the original charge divisor. Its free value
at identity links is $p_{\rm f}(m)$. With hopping $z=4/(4+m)$,
the holomorphic logarithm of $P_m/p_{\rm f}(m)$ on $|z|<1$
vanishes at zero by the hopping contraction. Use its pure gauge
expectation

$$
          h(z)=\mathbb E_{\rm g}\log(P_m/p_{\rm f}(m)).
$$

This center is holomorphic, by the uniform resolvent bound on
compact subsets, and $h(0)=0$. It does not replace any vacuum
factor in the measure.

Take
$s=\beta^{-501/2000}$, $\varepsilon=1/100000$,
$\ell=1+\log\beta$, $\rho=1-s/4$, and use the branch real
at zero in

$$
        \zeta(w)=w+\tfrac14((1-w)^{1+\varepsilon}-(1-w)).
$$

For fixed $B>0$ there is one field set $\Omega$ of pure failure
probability at most $e^{-B V\beta^{-4/5}}$, on which, simultaneously,

$$
 \boxed{\begin{aligned}
 &\int_{-\pi}^{\pi}
       \sup_{U\in\Omega}
       \left|\log(P_m(U)/p_{\rm f}(m))-h(z)\right|
                 \frac{d\theta}{2\pi}
       \le C_B V\beta^{-1-51/200}\ell^{10},
                  && z=\zeta(\rho e^{{\rm i}\theta}),\\
 &\sup_{U\in\Omega}
       |\log(P_s(U)/p_{\rm f}(s))-h(4/(4+s))|
                  \le C_B V\beta^{-11/10}.
 \end{aligned}}                                                       \tag{1}
$$

In the first line $z$ inside the integrand varies with $\theta$.
Both bounds hold for sufficiently large $N$ of either parity.
Take the intersection of [the rectangle event (1)](wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09** and
[the face covariance (1)](wilson_ward_covariance_dec20.md)
**84781d92df0e08f8aa0b8a592685a206994210b8** at
**9bbd7b021fd11385e7b0445d773c2ac226d9992f**, with allowance
$B+1$ and sufficiently large fixed run count. We bound the
difference of two logarithms on this intersection.

## 2. Free kernel on the rays

For $z$ on the ray segment from zero to the indicated boundary
point let $d=1-|z|$, $\phi=|\arg z|$. As in the hopping disk §4,

$$
 d\ge c(s+|\theta|^{1+\varepsilon}),\qquad
 \phi\le C|\theta|,\qquad 1+\phi/d\le C d^{-\varepsilon}.             \tag{2}
$$

Indeed the linear coefficient of $\zeta$ is $1-\varepsilon/4$
and the higher ones are positive of sum $\varepsilon/4$.
On the unit circle the deficit near one has positive leading
coefficient from $-\cos((1+\varepsilon)\pi/2)>0$ at power
$1+\varepsilon$. The other arcs have strict deficit by the first
two nonzero coefficients. The derivative is bounded, and the
deficit on the circle of radius $\rho$ is at least $s/4$.
The last inequality of (2) holds also along the positive real
segment to $4/(4+s)$, where $d\ge c s$.

Let $G=(1-zH/4)^{-1}$ with $D_W(m)=(4+m)1-H$,
and $G_{\rm f}$ its free counterpart. At distance
$r=1+|x-y|_1$ put $T=100\ell/d$. For $r\le 3T+10$,

$$
              \|G_{\rm f}(x,y)\|\le C d^{-5\varepsilon}r^{-3}.       \tag{3}
$$

The same holds for the adjoint. On the infinite lattice the
symbol norm is at most $C d^{-\varepsilon}/(d+|p|)$ for principal
momentum $p$. Use the real symbol estimate from the hopping disk
§2 outside $|p|\le C_0\phi$, with the perturbation absorbed there,
and $1/d$ inside, by (2). Its derivatives of order $k\le4$
are bounded by $C d^{-(k+1)\varepsilon}(d+|p|)^{-1-k}$ by the
inverse rule. On a smooth dyadic partition with smallest ball
of radius of order $d$, each piece at scale $u$ thus contributes
at most $C d^{-5\varepsilon} u^3(1+ru)^{-4}$ by four integrations
in a largest displacement coordinate. Use a fixed periodic outer
piece. Summing proves the power $r^{-3}$.
On the torus all powers of order below $N-|x-y|_1$ agree with the
infinite kernel at the shortest displacement, times the scalar
seam of that lift, since a distinct lift is out of range.
Their remaining Neumann tails cost at most $2|z|^{N-|x-y|_1}/d$.
For $r>T$ the crude bound $|z|^{r-1}/d$ suffices. Its row
and column sums beyond $T$, also with a bounded displacement
shift, are at most $C\beta^{-80}$ by $d\ge c s$ and the
$C r^3$ sites per distance. For all sufficiently large $N$,
$C_0 T\le\beta^{51/200}$ for any fixed $C_0$.

## 3. Linear color error on a strip

Use the same increasing-axis column transports as in the hopping
disk §3. Write $K$ for the transported free inverse,
$L=(1-zH/4)K-1$, with tildes for the adjoint problem.
Here $K,L$ are the fermion matrices. We have

$$
  G=K-\widetilde K^*L+\widetilde L^* K L+
                       \widetilde L^*(G-K)L,\qquad G-K=-GL.          \tag{4}
$$

A term of $L$ at displacement of size $r\le T$ in the column
frame has the original hop projection, seam, factor $-z/4$,
a neighboring free spin kernel and the color error $B_y$
of that hop at column $y$. This error is a rotation around a
closed word minus identity. It is obtained by commuting the
single step through at most four coordinate runs. Thus the
word is a product of a bounded number of conjugated unit-width
rectangles of lengths at most $C r$, including reversed
orientations. Each swap of the step past one link uses a
conjugated face. The conjugating word is the path prefix to
that face, with a bounded number of runs of lengths $O(r)$,
including the base adjustment for negative directions.
This follows by telescoping the ratios of the successive paths.
Every partial product still uses a bounded number of strips,
since the last run has only been partially commuted.

Use $\|\ \|_2$ here for the root mean square over $y$ of
a color matrix in Hilbert–Schmidt norm. On $\Omega$, decompose
$B$ by cutting each strip chord at $C\sqrt{r\ell/\beta}$,
writing $B_{\rm lo}$ for $B$ when all pass and zero otherwise.
By the strip tail, its complement $B_{\rm hi}$ satisfies

$$
 \|B\|_2\le C_B\sqrt{r/\beta},\qquad
 \max_y |B_{{\rm lo},y}|\le C\sqrt{r\ell/\beta},\qquad
 \|B_{\rm hi}\|_2\le C_B r\beta^{-9/10}.                            \tag{5}
$$

On a failure the sum of chords is at most a fixed multiple of
their largest, which exceeds the cut. This proves the last
bound without an independence assumption.

Write $B^{(1)}$ for the sum, over the swapped faces, of the
maps $v\mapsto 2F\times v$ in the column frame, using the
transported imaginary quaternion and its orientation sign.
For a unit quaternion $q$, $\operatorname{Ad}(q)-1$ differs
from $2\operatorname{Im}(q)\times$ by at most $C|1-q|^2$
by quaternion multiplication. Telescope the product of rotations
and drop preceding products in each difference term. The new
error is bounded by the sum of the products of face and prefix
chords, plus the sum of squared face chords.
By [flux (2)](wilson_ward_flux_dec20.md)
**faa2fb288cb46f32b9db7a1ec24f5c6a09950c7e** and (5) for each prefix,

$$
  \|B-B^{(1)}\|_2\le C_B\left(r^{3/2}\sqrt\ell/\beta+
                                      r\beta^{-9/10}\right),\qquad
  \|B^{(1)}\|_2\le C_B\sqrt{r/\beta}.                                \tag{6}
$$

The final inequality uses $r\le T$. All these arguments hold
for the adjoint residual with the same color frames.

## 4. The two traces through degree two

Let $U,U'$ lie in $\Omega$. We bound differences between their
traces in (4), divided by $V|z|$ for $z\ne0$. The trace of $K$
is free. In the next two traces truncate $K,\widetilde K,L,
\widetilde L$ at $T$ by (3) and its tail estimate. The omitted
terms cost at most $C\beta^{-60}$ by row and column sums, keeping
the factor $|z|$ of each residual. Fix the displacements, hops
and spin factors in each trace. The product of scalar seam
factors is one on the lifted contractible circuit, since the
sum of its lengths is $O(T)<N$. Thus the free spin coefficient
is independent of the translated base, including terms across
a seam.

In $\operatorname{Tr}\widetilde K^*L$ the color trace is
$\operatorname{tr}B=-\frac12\operatorname{tr}(B^*B)$ by real
orthogonality. In $\operatorname{Tr}\widetilde L^* K L$ it has
the form $\operatorname{tr}(B_1^* U_\triangle B_2)$, with
$U_\triangle$ the adjoint transport around the three free
column paths from the common base. For the first trace take
$U_\triangle=1$ and both errors the same, including the
factor $-1/2$. Write $r$ for the maximum of one plus the
three displacement lengths, or one plus the single length.
Commuting at most $C r^2$ individual faces and taking their
translated norms gives $\|U_\triangle-1\|_2\le C_B r^2/\sqrt\beta$.
Drop this rotation using (5) on the two low factors and
Cauchy–Schwarz on terms with at least one high factor, then
use (6) to linearize both errors. In the mean over translations
the total cost is at most

$$
              C_B\left(r^3\ell\beta^{-3/2}
                           +r^{3/2}\beta^{-7/5}\right).              \tag{7}
$$

Indeed the product of low suprema is at most $C r\ell/\beta$
and the high term costs $C_B r\beta^{-9/10}\sqrt{r/\beta}$.
Linearization costs at most a constant times the first bound
in (6) times $\sqrt{r/\beta}$.

The remaining trace pairs two cross product maps. For real
three-vectors $u,v$,
$\operatorname{tr}((2u\times)^*(2v\times))=8u\cdot v$.
Each of at most $C r^2$ pairs is a translated pair in the
covariance theorem, since concatenating the inverse of one
prefix with the other gives a word of bounded run count and
length at most $C r$. For both fields the same deterministic
projection contribution cancels. Thus in the difference of the
two means add only $C_B r^2\beta^{-1-51/200}$ to (7).

For a dyadic maximum distance in $[r,2r)$, the product of
the two free weights in (3) sums to at most
$C d^{-10\varepsilon}r^{-2}$ in the first trace. In the
second trace the corresponding bound is $C d^{-15\varepsilon}/r$.
In fact two of the three lengths are of order $r$, allowing
bounded shifts. One such displacement has $C r^4$ choices
and the shortest has total weight at most $C r$ after removing
the $d$ factors. The third displacement is fixed. Summing
the dyadic geometric series gives the bound

$$
 C_B d^{-15\varepsilon}
     \left(T\beta^{-1-51/200}+T^{1/2}\beta^{-7/5}
                                     +T^2\ell\beta^{-3/2}\right)     \tag{8}
$$

for the two trace differences in the stated units.

## 5. The remaining resolvent

Here $\|\ \|$ is operator norm, and $\|\ \|_{\rm HS}$ uses all
sites. Divide residuals by $|z|$ in the following three estimates.
Cut the terms of $L$ as in (5), putting the tail beyond $T$
in the high part. By (3) and (5),

$$
 \begin{aligned}
 \|L\|_{\rm HS}/(|z|\sqrt V)&\le C_B d^{-5\varepsilon}\beta^{-1/2},\\
 \|L_{\rm hi}\|_{\rm HS}/(|z|\sqrt V)
                  &\le C_B d^{-5\varepsilon}\ell^{1/2}\beta^{-9/10},\\
 \|L_{\rm lo}\|/|z|&\le C d^{-5\varepsilon}\ell^{1/2}
                                      T^{3/2}\beta^{-1/2}.
 \end{aligned}                                                       \tag{9}
$$

The dyadic squared sums in the first two bounds use
$r^4r^{-6}r=r^{-1}$ and $r^4r^{-6}r^2=1$ respectively.
The third uses $r^4r^{-3}\sqrt r=r^{3/2}$ for both row and
column sums. The same bounds hold with tildes.
Also $\|K\|\le C d^{-5\varepsilon}T$.

For the rightmost $L_{\rm hi}$ in the last trace of (4) use
$\|G-K\|\le d^{-1}+\|K\|$. For $L_{\rm lo}$ substitute
$G-K=-GL$ and use the Hilbert–Schmidt norm on $\widetilde L,L$
and operator norm on $G,L_{\rm lo}$. Thus on either field the
absolute trace in units $V|z|$ is at most

$$
 C_B d^{-15\varepsilon}\ell^{1/2}
       \left(T\beta^{-7/5}+d^{-1}T^{3/2}\beta^{-3/2}\right).         \tag{10}
$$

In particular no small operator norm of the high part is assumed.

## 6. Radial and angular integrations

The logarithmic derivative of the fixed-field ratio is
$-\operatorname{Tr}(G-G_{\rm f})/(2z)$. This follows by
differentiating its square and using $zHG/4=G-1$.
The factor $|z|$ in the trace bounds thus cancels, including
the removable endpoint. Substituting $T=100\ell/d$ in
(8)–(10), the absolute difference of two log derivatives
divided by $V$ is at most

$$
 C_B\ell^3 d^{-15\varepsilon}
   \left(\beta^{-1-51/200} d^{-1}+\beta^{-3/2}d^{-5/2}\right).        \tag{11}
$$

On the real segment the radial integrals cost at most
$C s^{-15\varepsilon}$ and $C s^{-3/2-15\varepsilon}$,
respectively. Since $3/2-(501/2000)(3/2+15\varepsilon)>11/10$,
this gives the second rate in (1) for two fields.

On the boundary rays the angular fraction reaching deficit
at most $d$ is at most $C d^{1/(1+\varepsilon)}$ by (2).
Integrating the same positive majorant first with this
fraction, over $s/4\le d\le1$, costs a constant and
$C s^{-1/2-16\varepsilon}$, respectively. Here
$3/2-(501/2000)(1/2+16\varepsilon)>1+51/200$.
This gives the first rate, uniformly in the two fields.

For arbitrary fields the contraction and the series at zero
bound the absolute log by $C V(1+\log(1/d))$. Integrating in
the second field now replaces its logarithm by $h(z)$ at an
additional cost at most $C V\ell e^{-B V\beta^{-4/5}}$.
The common bounds in (11) are pointwise before integration, so
the first supremum in (1) is allowed. It is measurable by
continuity, taking a countable dense subset of $\Omega$.
This proves (1).

[Finite checks](check_wilson_ward_hopping_dec20.py) test the
frame order, color linearization, two-sided trace remainder,
triangle weights and integration exponents.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
