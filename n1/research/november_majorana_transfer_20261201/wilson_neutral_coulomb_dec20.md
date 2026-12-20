# Singlet insertion with arbitrary Wilson spectators and the original thermal rectangle

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4008e2068201d30fe33081231cfbe5103265a7d8**.

Use [the two cuts (1)](wilson_neutral_square_dec20.md) at
**474e747481d72fb61e94fbebda372eb0befbf868**. Thus $N^4$, $h=1/\beta$,
$\beta/\log N$ in a compact positive interval, $m\in J\Subset(-1,\infty)$,
periodic gauge and spatial spin, antiperiodic time spin, the negative
Majorana exponent, original charge divisor, and static tensor $S$ of
bounded total doubled spin per site. Write $1$ for the empty static
tensor and $\tau_S^N=Z_S$ for the original singlet trace.

## 1. A comparison in the presence of spectators

Append a fixed finite list of spins at fixed displacements from a root
$o$, obtaining $R$. Require a simultaneous singlet on the **new** slots
and allow coincidences. In the sums below each slot is counted, with
$x$ its position and $J_x$ its three Hermitian generators in the adjoint
metric. Use [the Coulomb operator (1)](wilson_static_intertwiner_dec20.md)
at **203e70e6f8feab9a260949ca9041c503cd78657f**,
$$
 \begin{aligned}
 G(x,y)&=\int_{[-\pi,\pi]^3}
       \frac{\cos(q\cdot(x-y))}
       {\sum_{i\ {\rm spatial\ axes}}|e^{{\rm i}q_i}-1|^2}
                                               \frac{d^3q}{(2\pi)^3},\\
 H&=2\sum_{x,y\ {\rm new\ slots}}G(x,y)J_x\cdot J_y .
 \end{aligned}
$$
Both orders and the diagonal occur. Let $\lambda_0$ be the least
eigenvalue on the simultaneous singlets. Uniformly for all such
nonzero $S$,
$$
       \boxed{\displaystyle
       \liminf_{N\to\infty}\beta\log\frac{\tau_R}{\tau_S}
                          \ \ge\ -\lambda_0 .}                     \tag{1}
$$
Equivalently the trace ratio is at least
$\exp[-(N/\beta)(\lambda_0+o(1))]$ including all multiplicities.

The invariant antiunitary on a fundamental doublet is
$\mathrm i\sigma_2$ followed by complex conjugation. On symmetric
power $s$ its square is $(-1)^s$. The total doubled spin on
the new slots is even by the action of the common center on a
singlet. The tensor antiunitary therefore squares to one and
gives a real orthonormal frame by orthonormalizing fixed vectors
over the reals. It commutes with the separate group actions,
reverses every $J_x$ and commutes with $H$.
A least singlet eigenvector can be chosen real.

For a real unit singlet $v$ let $P$ append $v$ transported out
from $o$ to the slots along fixed spatial paths. Thus $P^\dagger P=1$
on every configuration, and $R$ is nonzero. For a trial $A$ use
a finite real linear combination of paths on each leg with sum of
coefficients one. Let $a_x$ be the corresponding signed bond flow
from $x$ to $o$, using the adjoint of this transport on the outgoing
leg as in intertwiner (3). This construction is equivariant.
At flat links in the fixed box all paths give the same $P$. At identity links
$$
       D_{e,i}A=-{\rm i}\sum_{x\ {\rm new\ slots}}a_x(e)J_x^i v .
$$
Here $i$ selects a direction in the orthonormal generator frame on bond
$e$. For another pure gauge rotate the output slots and the generator
frame at the start of $e$ orthogonally. Thus the squared gradient summed
over the three directions has the same value. By
[local flatness (4)](wilson_cube_flatness_dec20.md) on both cuts,
$u_N=\|A\|_{S,s}^2\to1$ on the spatial cut and
$$
 2\sum_{\nu\ {\rm bond\ directions}}\|D_\nu A\|_{S,k}^2
    \longrightarrow
 2\sum_{x,y\ {\rm new\ slots}}
      \langle a_x,a_y\rangle\langle v,J_x\cdot J_y v\rangle
$$
on the kinetic cut. The first inner product on the right counts positive
spatial bonds. In particular the old static density matrix drops out.

Use [flow §3](wilson_static_flow_dec20.md) at
**df41fc32326753ed29a1da7827531c3240568a5a**.
Finite path combinations approximate the longitudinal flows in the
bond norm. Their limiting mutual inner products are
$G(x,y)-G(x,o)-G(o,y)+G(o,o)$. The last three terms cancel since
$\sum_{x\ {\rm new\ slots}}J_x v=0$ componentwise. For every
$\epsilon>0$ fix trials with limiting cost at most
$\langle v,Hv\rangle+\epsilon$. The real multiplication estimate (1)
therefore gives
$$
  \sum_{i,j\ {\rm states}}w_j r|A_{ij}|^2
       \ge u_N-h(\langle v,Hv\rangle+\epsilon+o(1)).                \tag{2}
$$
By [transport (1)](wilson_static_transport_dec19.md) the left side is at
most $(\tau_R/\tau_S)u_N^{1-1/N}\|A\|^{2/N}$. At fixed trial the latter
two factors have product at most $(1-1/N)u_N+\|A\|^2/N$.
Now $1/N=o(h)$. Take $v$ of least energy, take the log and lower
limit and then send $\epsilon$ to zero. This proves (1).
The same argument telescopes over any number of such additions
from finitely many shapes with a common final local cap, charging
a uniform $o(1)$ per addition in (1).

## 2. A scalar comparison of powers

For $x\ge0$, integer $d\ge2$ and any two complex numbers $P,A$,
$$
 \boxed{\displaystyle
     (x^d-1)|P|^2
        \ge d(x-1)|A|^2-Cd((x-1)_++1/d)|P-A|^2 .}                \tag{3}
$$
Here $y_+=\max(y,0)$. Indeed write $a=x^d-1$, $b=d(x-1)$.
For $x\ne1$ one has $a-b>0$ and
$$
 a|P|^2-b|A|^2
   =(a-b)\left|P+\frac b{a-b}(P-A)\right|^2
                 -\frac{ab}{a-b}|P-A|^2 .
$$
The coefficient $ab/(d(a-b))$ equals
$$
 \frac{\sum_{\substack{0\le j<d\\\rm geometric\ series}}x^j}
      {\sum_{\substack{0\le j<d\\\rm geometric\ series}}(d-1-j)x^j}.
$$
For $x\le1$ the two decreasing sequences in the denominator give
a weighted mean at least $(d-1)/2$ by pairing opposite indices.
For $x>1$ and $d(x-1)\le4$ the numerator is at most $d e^4$ and
the denominator at least $d(d-1)/2$. Otherwise the numerator
is at least $d[1+(d-1)(x-1)/2]\ge2d$ and the quotient is at most
$2(x-1)$ by the geometric sum. The case $x=1$ is immediate.

## 3. Power on the original path

Take $S=1$. The following trace uses the actual path $P$ on both
ends, at any integer duration $0\le d\le N$,
$$
 W_P(d)=Z_1^{-1}\operatorname{Tr}
        ((T'_1)^{N-d}P^\dagger(T'_R)^d P)
       =\sum_{i,j\ {\rm states}}w_j r^d|P_{ij}|^2 .
$$
It is positive with $W_P(0)=1$. For every sequence $d\to\infty$,
including a fixed positive fraction of the period and the full period,
$$
       \boxed{\displaystyle
       \liminf\frac{\beta}{d}\log W_P(d)
                             \ge -\langle v,Hv\rangle .}             \tag{4}
$$

First, for every fixed trial of §1,
$\|P-A\|_{1,s}^2\le C_A h$ by
[all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md).
Indeed each difference compares paths by a fixed finite product of
conjugated elementary squares in a contractible box. In each fixed
spin the norm of the difference from identity is bounded by a constant
times the fundamental chord, whose square is twice the face deficit.
Telescope the products including all other legs.

Second, the upper estimate needed here is only
$$
          \log(\tau_R/\tau_1)\le C h^{1/24000}.                    \tag{5}
$$
Embed each new spin into its fundamental tensor power. Pair the
fundamentals arbitrarily. For distinct sites apply
[distance (3),(6)](wilson_static_distance_dec20.md) at
**74aef13fac0e5561bfcacad70484a7b9f594fea2**, with bounded-length
paths. The upper bound there uses only the upper sign of
[adjoint insertion (1)](wilson_gauss_power_dec20.md) at
**73535339f71197e5da5ee4216a4068d8e5f5002e**.
At coincident sites use the scalar plus adjoint decomposition.
Keep the full tensor at each step and then restrict to the given
subrepresentation. The local cap throughout is fixed. This proves (5).
In particular choose $C_0>2(C+1)$ and $t_N=\exp(C_0 h^{1/24000})$.
For any bounded equivariant spatial multiplication $L$ into $R$
and $0\le j'\le N/2$,
$$
 \sum_{\substack{i,j\ {\rm states}\\ r>t_N}}
     w_j r^{j'} |L_{ij}|^2
    \le \|L\|^2 t_N^{j'-N}(\tau_R/\tau_1)^N .                      \tag{6}
$$
Here $w_jr^N=\lambda_i^N/Z_1$, so sum the adjoint square first.
The bound is exponentially small in $Nh^{1/24000}$ even with
any polynomial loss in $\beta$.

Write $q=\exp(-h\langle v,Hv\rangle)$. Use (3) entrywise at
$x=r/q$. By (6) with $L=P-A$ and the spatial square above, the
integrated error in (3) divided by $d$ is at most
$$
 C_A h(h^{1/24000}+1/d)+O_A(e^{-Nh^{1/24000}})=o_A(h).
$$
Equation (2) and $u_N\to1$ now give
$$
 q^{-d}W_P(d)-1\ge -dh(\epsilon+o_A(1)).
$$
For $d\le\beta$ take $\epsilon<1/4$, use
$\log(1-z)\ge-2z$ for $0\le z\le1/2$, then let $\epsilon$
decrease after the lower limit. For $d>\beta$ the normalized log
is at least its value at $\lfloor\beta\rfloor$ by monotonicity of
power means on the probability $w_j|P_{ij}|^2$. This proves (4).

The result also holds for complex unit singlets. For integer $d$
the sesquilinear trace defining $W_P(d)$ has real entries on
real singlets. In the original link integral the two transports
and the intervening static rotations are real in the fixed frame,
and the normalized Pfaffian is real. Indeed its square is the real
Wilson determinant by $\gamma_5$-Hermiticity, and the polynomial
with real leading term is real near positive infinity and hence
everywhere on the real axis. Hermiticity of the trace form follows
by the paired expansion. Thus the real and imaginary parts contribute
their separate squares. Normalize each nonzero part and apply
concavity of the logarithm with their squared weights. The energy
splits with the same weights.

## 4. Two endpoints

For two copies of doubled spin $s$, the unit singlet identifies one
factor with the dual of the other. The two transports give a path
matrix divided by $\sqrt{s+1}$ in that identification. Thus $W_P(d)$
is the normalized Wilson rectangle of
[rectangles §1](wilson_forest_loops_dec19.md) at
**e096352f15505d32de17851bc10abc836ecc84ee**.
With $C_s=s(s+2)/4$ the Casimir and $R(x,y)=2[G(o,o)-G(x,y)]$
the resistance,
$$
    \langle v,Hv\rangle=2 C_s R(x,y),
 \qquad
    2 C_s R(x,x+e_i)=\frac{s(s+2)}6 .
$$
The cross product of the two generators on the singlet is $-C_s$
and each nearest-neighbor resistance is $1/3$ by flow §4.
In particular the fundamental lower coefficient is $-1/2$
and the adjoint one is $-4/3$. The fixed-displacement lower
bound gives no upper comparison at $d=N$ or for an isolated
adjoint lacking a simultaneous singlet.

[Exact checks](check_wilson_neutral_coulomb_dec20.py) cover the
power inequality, spectator accounting, real spin structures,
coincident slots and singlet energy calculation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
