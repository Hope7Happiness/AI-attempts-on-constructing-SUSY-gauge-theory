# Exact angular integral and the cost of a real overlap word rotation

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **8021e23f148bcda161c884ba27c7fa203cfabd69**.

## 1. The boundary of the original convolution

Use the exact $f,w,W_\beta$ of [gauge weight §1](gauge_weight.md).
Write $\theta_*=2\arcsin(1/480)$ for the angular support
radius of $f$ and $\theta$ for the fundamental eigenangle
of $U$. For $\theta_*<\theta<2\theta_*$ put
$\delta=2\theta_*-\theta$. Then with
$A=1/(2\cdot240^2\sin\theta_*)$,
$$
 \boxed{\displaystyle
     \log w(U)=-\frac{4A}\delta+\frac72\log\delta+F(\delta),
 \qquad |(\delta\partial_\delta)^k F(\delta)|\le C_k
                \quad(k=0,1,\ldots).}                               \tag{1}
$$
Here $\delta$ is sufficiently small and positive. In particular
the second angular derivative has leading term $-8A/\delta^3$,
with remainder bounded in modulus by $C/\delta^2$.

Indeed, for Haar $V$ the angle $t$ has density
$2\sin^2 t/\pi$ on $[0,\pi]$. Its axis has uniform cosine
with the axis of $U$, of density $1/2$ on $[-1,1]$.
For the angle $u$ of $U^{-1}V$ and axis cosine $v$ one has
$$
 \cos u=\cos\theta\cos t+v\sin\theta\sin t,\qquad
 \left|\frac{dv}{du}\right|=\frac{\sin u}{\sin\theta\sin t}.
$$
On the support $t,u<\theta_*$ the lower triangle condition
is $t+u\ge\theta$ and the others are automatic in this
angular range. Thus with $f(t)$ evaluated at angle $t$,
$$
 w(U)=\frac1{\pi\sin\theta}
      \int_{\substack{0<t,u<\theta_*\\t+u\ge\theta}}
             \sin t\sin u\, f(t)f(u)\,dt\,du .
$$
The reciprocal in the bump exponent is
$$
  [1-2\cdot240^2(1-\cos(\theta_*-v))]^{-1}= A/v+g(v)
$$
for $v>0$ small with $g$ analytic at zero. The denominator
has zero constant term and derivative $1/A$. Set
$b(v)=\sin(\theta_*-v)e^{-g(v)}$. On a fixed small closed
interval it is positive with bounded derivatives of all
fixed orders. Substitute $t=\theta_*-\delta x$,
$u=\theta_*-\delta y$. On the triangle
$\Delta=\{x,y>0,\ x+y\le1\}$ put $\phi=1/x+1/y-4$. Then
$$
 \begin{aligned}
 w(U)&=\frac{\delta^2 e^{-4A/\delta}}{\pi\sin\theta}
                                  I(\delta),\\
 I(\delta)&=\int_\Delta
       e^{-A\phi/\delta}\,b(\delta x)b(\delta y)\,dx\,dy .
 \end{aligned}                                                       \tag{2}
$$
Set $c=1-x-y$ and $v=x-y$. The Jacobian is $1/2$ in
absolute value for $(x,y)$ against $(c,v)$ and
$$
     \phi=\frac{4c}{1-c}
       +\frac{4v^2}{(1-c)((1-c)^2-v^2)}\ge4(c+v^2).
$$
Integrating over $c\ge0$, $v$ real gives
$I(\delta)\le C\delta^{3/2}$ and the same bound if $A$
in the integral is replaced by $A/2$. On
$0\le c\le\delta$, $|v|\le\sqrt\delta$ for $\delta\le1/16$,
the rectangle is inside the triangle in these coordinates,
with $\phi\le C\delta$. This gives $I(\delta)\ge c_1\delta^{3/2}$.
Each $\delta\partial_\delta$ derivative of the integrand
is a sum of products of bounded differentiated factors
and a polynomial in $A\phi/\delta$ times $e^{-A\phi/\delta}$.
Dominate by $C_k e^{-A\phi/(2\delta)}$ also for differentiation
on compact positive $\delta$ intervals. Therefore
$$
       |(\delta\partial_\delta)^k I|\le C_k\delta^{3/2}.
$$
The bounds for $\log(I/\delta^{3/2})$ follow by division
and the product rule. Adding $-\log(\pi\sin\theta)$ proves
(1). In particular for $k\ge1$,
$$
 \left|\partial_\delta^k\left(\log w+4A/\delta\right)\right|
                                  \le C_k\delta^{-k},
$$
since $\delta^k\partial_\delta^k$ is the product of
$\delta\partial_\delta-j$ for $0\le j<k$.

## 2. All word lengths and orders

Retain the raw left-angle conventions of
[real rotations (1)–(9)](overlap_collective_metric_dec19.md)
and [contact §2](overlap_collective_contact_dec19.md).
For each incident face use $s_f=\operatorname{Tr}(U_f)/2-
\cos(2\theta_*)$ on the original positive gauge support.
In both calculations one may replace the link weight by
$$
 \boxed{\displaystyle
    d_e=D_e+\beta+
             \sum_{\substack{f\ni e\\\mathrm{incident\ faces}}}s_f^{-3}.} \tag{3}
$$
Here $D_e=1+N^2\|B_e J\|_{\rm HS}^2$ with the original
endpoint multipliers $B_e$ and $J=(1+G^2)^{-1/2}$,
$G=2N\,\mathrm{chir}\,D$. On the invertible trace event
of contact §2 use $D_e=1+N^2\|B_e G^{-1}\|_{\rm HS}^2$.
All derivatives and changes of variables below are in the
open gauge support, with zero weight on its complement.

For a left geodesic on the links with raw velocities $z_e$
of squared norm $\sum_{e\ {\rm links}}d_e|z_e|^2\le1$ set
$a_f=\sum_{e\in\partial f\ {\rm bonds}} |z_e|$, the sum over
the four boundary bonds. Then $a_f\le4s_f^{3/2}$.
The face trace derivative of each order $j\ge1$ costs
$C_j a_f^j$ by the ordered four-link product rule, also
on reversed links. Near $2\theta_*$ the angle is smooth
in the trace with bounded derivatives, and
$\delta\sin\theta_*\le s_f\le\delta$ there.
On the remaining compact set use smoothness and positivity
of the original convolution in matrix coordinates. Thus
(1) and the composition rule show
$$
 \begin{aligned}
   |(\log w(U_f))^{(k)}|&\le C_k a_f^k s_f^{-1-k}
                                                 &&(k\ge1),\\
   |(s_f^{-3})^{(k)}|&\le C_k s_f^{-3}
                                           &&(k\ge1),\\
   |(\log W_\beta(U_f))^{(k)}|
        &\le C_k(\beta+s_f^{-3})a_f^2 &&(k\ge2).
 \end{aligned}                                                       \tag{4}
$$
For the second inequality each extra inverse margin is
paired with at least one $a_f$. For the last use
$a_f^k s_f^{-1-k}=a_f^2 s_f^{-3}(a_f/s_f)^{k-2}$.
Summing the last bound costs $C_k$ by $a_f^2\le
4\sum_{e\in\partial f\ {\rm bonds}}|z_e|^2$, (3) and
bounded incidence. No first derivative bound on the
whole log density is asserted.

For clarity the remaining estimates of real rotations
require precisely the following comparisons.

* The last Wilson stencil in each sign derivative uses
  $\sum_{e\ {\rm links}}D_e |z_e|^2\le1$, and the single
  log-determinant insertion costs $C_k\|z\|_2
  \|\sqrt D z\|_2$ using the diagonal link weights $D_e$.
  The same is true with $G^{-1}$ on the invertible set by
  contact §2. Neither uses a collar power. Together with
  (4) these give $|d_e^{(k)}|\le C_k d_e$ and the uniform
  log derivative costs at $k\ge2$.
* Along short motions the continuation argument of real
  rotations §3 uses this relative first derivative and
  divergence of $d_e$ at a face boundary. Thus the same
  factor-two comparability and spectral and spatial
  relaxations hold. For a word let
  $\omega=\sum_{e\ {\rm word}}d_e^{-1}$ and
  $v_e=d_e^{-1}/\sqrt{1+\omega}$ as there. The squared
  norm of $v$ is $\omega/(1+\omega)$. In the angular
  slots of that word the dual squared norm of the derivative
  of each $\log v_e$ is bounded by a constant, by the
  relative derivatives just proved. Multiplying by $d_e v_e^2$
  and adding gives the same Hilbert–Schmidt estimate (6)
  there. The orbit is unchanged. This recovers injectivity,
  coverage and the Jacobian bound with its linear term
  retained, by real rotations §§4–6.
* Every fixed derivative of a sum of $d_e^{-1}$ is bounded
  by a constant times the sum. The threshold masks of
  [weighted words §§2–3](overlap_collective_words_dec19.md)
  and the cutoff on a sum of $d_e^p$ for any fixed $p>0$
  in [origin §4](overlap_collective_origins_dec19.md)
  therefore have the same derivative bounds on their
  transition ranges. In particular weighted words (3),(5)
  and origin (3) apply with exactly (3) above. The orbit
  integration uses the true Haar Jacobian and the unsquared
  hard product. It does not rotate the spectator in a
  pointwise absolute-value bound.

[Exact checks](check_overlap_collar_rotations_dec20.py)
test the angular substitution, cap inequalities, derivative
polynomials and incidence powers. The uniform estimates use
the integral proof and named operator inputs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
