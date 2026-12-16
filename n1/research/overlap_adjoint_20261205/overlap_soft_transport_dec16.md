# Running soft mass and a bounded occupation test on the actual overlap law

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14, C16 and C17. Human operator Li Botao.
OpenAI Codex GPT-6 /root, 16 December 2026, Los Angeles. Input main
**125b45d224da4b2048b0c9db72365ae645ed1376**.
The missing comparison is between a renormalized physical mass and the
finite-law response below. We separate three different statements.

## 1. Continuum comparison to two loops

For continuum pure supersymmetric gluodynamics use the
[Hisano–Shifman invariant, (1)–(2)](https://arxiv.org/pdf/hep-ph/9705417#page=2)
at linear order in the dimensionful soft gaugino mass $m$.
With $\alpha=g^2/(4\pi)$, the variable
$B=4\pi^2/g^2=\pi/\alpha$ and evolution time $t=\log(\mu/\mu_0)$,
the adjoint Casimir is two. In the Novikov–Shifman–Vainshtein–Zakharov
scheme the reference equations are

$$
 \frac{d\alpha}{dt}=-\frac{3\alpha^2}{\pi(1-\alpha/\pi)},\qquad
 \frac{\alpha m}{d\alpha/dt}=-\frac{m(B-1)}3=\text{constant}.
$$

Thus for $B>1$ the two integrated coordinates and the logarithmic
mass derivative at nonzero mass are

$$
 \begin{aligned}
 B'&=\frac{3B}{B-1}=3+\frac3B+\frac3{B(B-1)},\\
 (B-\log B)'&=3,\qquad (m(B-1))'=0,\\
 \frac{d\log|m|}{dt}
 &=-\frac{3B}{(B-1)^2}
  =-\frac3B-\frac6{B^2}-\frac{3(3B-2)}{B^2(B-1)^2}.
 \end{aligned}                                                       \tag{1}
$$

Here prime means $d/dt$. In these conventions the local scaling exponent
of the dimensionless mass $m/\mu$ toward the infrared is
$1+3B/(B-1)^2$. The conjugate mass insertion has running dimension
$3-3B/(B-1)^2$ in the linearized single-source convention. This is
a running exponent, with no assumption of an interacting fixed point.
In a step from $3\mu$ down to $\mu$ the amplification of $m/\mu$
is exactly $3(B(3\mu)-1)/(B(\mu)-1)>3$. Chiral protection of the origin
and infrared attraction of mass perturbations are different conditions.

For comparison with a **discrete** calculation, put $h=3\log 3$.
For $B=B(\mu)\ge2$ and $D=B(3\mu)-B$ one has
$D=h+\log(1+D/B)$ and $h\le D\le2h$. In particular

$$
 \left|D-h-\frac hB\right|\le\frac{2h+2h^2}{B^2},\qquad
 \log\frac{B(3\mu)-1}{B-1}
    =\frac hB+\frac{2h-h^2/2}{B^2}+E(B),\qquad
 |E(B)|\le\frac{8h+19h^2+64h^3/3}{B^3}.                              \tag{2}
$$

Indeed $0\le D-h\le2h/B$ and $0\le y-\log(1+y)\le y^2/2$ for
$y\ge0$. These give the first bound. Put $z=D/(B-1)$.
Then $z\le4h/B$, $0\le z-h/B\le6h/B^2$ and
$|z-h/B-2h/B^2|\le(8h+4h^2)/B^3$, by division of the first estimate.
The quadratic loss $|z^2-h^2/B^2|/2$ is at most $15h^2/B^3$
by these inequalities. The logarithmic remainder is at most $z^3/3$.

The scheme and the soft response both require matching. In particular
the Wilson plaquette variable or overlap action coefficient $\beta$
cannot simply be identified with $B/\pi^2$. Even if that identification
held up to a bounded shift, the sequence $\beta=4\log N$ would give
$(B-\log B)/\log N\to4\pi^2$, whereas (1) at a fixed physical endpoint
requires limit three. The [earlier higher-loop calculation](three_loop_step_and_collar_remainder.md)
records the gauge scheme dependence. We use no supersymmetric beta
function as a theorem about the interacting lattice measure.

## 2. An observable step test with no inverses on a kernel

Use the original massless adjoint overlap measure and all the
conventions of [physical window (1)](overlap_physical_window_dec16.md).
Fix $l$ and $\delta>0$ for the entire sequence. At refinement level
$n$ use $N_n=32\cdot3^n$, $b=3^n$, with $x_b=2/(b+1)$ as there.
Use $B_q(x_b,\delta)$ of that note, distinct from the continuum
variable $B$. Introduce a positive dimensionless probe $a$ multiplying
only the marked amplitude. Use the positive weights

$$
 W_{n,q}(a)=a^{2q} B_q(x_b,\delta),\quad 0\le q\le l,\qquad
 L_n(a)=\frac{\sum_{q=0}^l q W_{n,q}(a)}{\sum_{q=0}^l W_{n,q}(a)} .
$$

Equivalently $W_{n,q}(a)=B_q(a x_b,a^2\delta)$, so the spectral window
is fixed when varying $a$. The count is bounded by $l$, has derivative
$2\operatorname{Var}(q)$ with respect to $\log a$, and has no singular
division even on a field where the vacuum vanishes. For the last
statement sample the joint law of field and subset with the undivided
weights defining $W$ before dividing by their total integral.

For every fixed window $B_1(x_b,\delta)>0$ at finite volume in this
model. To see this, take spatial links equal to the identity and all
time links diagonal with eigenvalues $\exp(\pm i\theta/(2N_n))$.
Plaquettes are one. On either charged adjoint direction the temporal
momenta become $((2k+1)\pi\pm\theta)/N_n$. As $\theta$ tends to $\pi$
from below one charged momentum tends to zero. At zero spatial momentum
the negative-mass-one Wilson symbol has scalar $-\cos p$ and vector
$i\gamma_0\sin p$, hence the half-overlap squared singular value is
$(1-\cos p)/2$. For $0<\theta<\pi$ no momentum in any color has
temporal sine zero on the even grid. Thus the original determinant
factor is strictly positive and a strictly interior window hit persists
on an open neighborhood of positive Haar weight. This argument proves
positivity only, without a volume-independent probability estimate.

It follows that there is a unique $a_n>0$ at which $L_n(a_n)=1/2$.
The exact calibration and its two-sided consequence are

$$
 \sum_{q=1}^l(2q-1)W_{n,q}(a_n)=1,\qquad
 \min_{1\le q\le l}\frac{(a/a_n)^{2q}}{2q-1}
 \le\sum_{q=1}^l W_{n,q}(a)
 \le\max_{1\le q\le l}\frac{(a/a_n)^{2q}}{2q-1}.                       \tag{3}
$$

The sum is a convex average with the indicated calibration weights.
This calibration keeps a fixed number of marks in a physical window.
It differs from the [homogeneous sea calibration](overlap_calibrated_sea_dec13.md),
which counts all quartets and uses no spectral window.

In particular the physical terminal excess at the **original** $x_b$
has the uniform upper estimate

$$
 \boxed{\displaystyle
 \Delta_n\le(1+\delta)^l-1+
 C_{l,\delta}\,\beta_n^{-1/220}\big(1+a_n^{-2l}\big).}                \tag{4}
$$

Apply physical window (1) and (3), since $1/\binom{K+1}j\le\eta$
at large $N_n$. A sufficient single bounded observable test is
$L_n(\beta_n^{-1/(440l)})\le1/2$ eventually, or the same with
any fixed positive multiplier inside the argument. This is a
one-sided test on the entire interacting law. Its verification is open.

## 3. How much cumulative error can the source test tolerate?

Take any candidate matched $B_n\ge2$ at scales $3^n\mu_0$ with a
fixed initial condition $B_0$. Write

$$
 e_n=B_{n+1}-\log B_{n+1}-B_n+\log B_n-h,\quad
 d_n=\log\frac{a_{n+1}(B_{n+1}-1)}{a_n(B_n-1)} .
$$

Use any fixed starting level $n_0\ge1$. The exact telescoping identities are

$$
 \begin{aligned}
 B_n-\log B_n&=B_{n_0}-\log B_{n_0}+(n-n_0)h+\sum_{i=n_0}^{n-1}e_i,\\
 a_n&=a_{n_0} r_n \exp\left(\sum_{i=n_0}^{n-1}d_i\right),
 \qquad r_n=\frac{B_{n_0}-1}{B_n-1}.
 \end{aligned}                                                       \tag{5}
$$

If $|e_i|\le h/2$ and $|e_i|\le A/B_i^2$, then
$B_{i+1}\ge B_i+h/2$ by monotonicity and derivative at most one
of $B-\log B$. Its derivative is at least $1/2$, giving also
$B_{i+1}\le B_i+3h$. The difference between $B_n$ and the reference
solution with the same start is bounded by
$2A(B_{n_0}^{-2}+2/(hB_{n_0}))$ by summing the decreasing reciprocal
squares. Analogously $|d_i|\le A'/B_i^3$ costs at most
$A'(B_n^{-3}+1/(hB_n^2))$ in the log tail starting at $n$.
Only cumulative, even signed, bounds are needed in (5).

For example, assume the above growth bounds for $B$ and the weaker
one-sided condition $\sum_{i=n_0}^{n-1}d_i\ge-c-\sigma\log\beta_n$
with fixed $c$ and $0\le\sigma<1/(440l)$. Then
$r_n$ is bounded above and below by positive constants times
$1/\beta_n$ by the logarithmic lattice calendar. For the **probe**
at $r_n x_b$ the estimate becomes

$$
 \sum_{j=1}^l T_j(r_n x_b)\le
 C_{l,\delta,c,a_{n_0}}\left[\beta_n^{-2}+
                          \beta_n^{-1/220+2l\sigma}\right].           \tag{6}
$$

Indeed multiply physical window (1) by $r_n^{2j}$ and use
$r_n^{2j}B_q(x_b,\delta)\le r_n^{2(j-q)}(r_n/a_n)^{2q}$ for $q\le j$
from (3). Fixed calendar and growth constants are understood.
This survives errors with a logarithmically diverging negative sum.

There is a genuine distinction for the original terminal field.
If the sum of $d_i$ is bounded in both directions, then $a_n$ is
bounded above and below by constants times $1/\beta_n$.
Even the most favorable term in the lower bound of (3) at $a=1$
then grows at least as $c_l\beta_n^2$. In that case the sufficient
bounded-count test after (4) **fails**, although (6) applies.
This does not imply divergence of the original terminal words.
It shows precisely why using the anomalous dimension of the soft
bilinear as a substitute for the elementary field normalization
does not prove C14. The proposed reference comparison needs actual
lattice matching and the unrescaled words still need their own bounds.
The exact discrete axial symmetry at zero mass removes odd homogeneous
powers. It gives no value for $d_n$.

[Checks](check_overlap_soft_transport_dec16.py) verify the two-loop
identities, calibration, and discrete error budgets. No sign or size
hypothesis on the interacting step defects has been inserted as evidence.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
