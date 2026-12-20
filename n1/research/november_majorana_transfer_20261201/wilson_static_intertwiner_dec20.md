# Comparing a finite cluster of Wilson charges in every total spin

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use the signed thermal law, real mass range, bounded input cap,
growing comparison balls, $S$ and subsequence of
[matrix current (1)–(4)](wilson_static_matrix_dec20.md)
at **2d15a2580d507bade6acc1e0fcce5127766985c2**.
Thus $h=1/\beta$, $Nh\to\infty$. The input $l$ can have
charges at distances tending to infinity. Leave them unchanged.
Only a fixed finite set of sites containing $S$ is used below.

## 1. A finite spin matrix

Let $J_x$ act on the input spin $l_x/2$ at $x$, zero on an
empty site. Use the same counting metric as in
[the unit flow (5)](wilson_static_flow_dec20.md).
Its Green function and the resulting operator on the tensor
product of the local spins are
$$
 \begin{aligned}
 G(x,y)&=\int_{[-\pi,\pi]^3}
  \frac{\cos(q\cdot(x-y))}
   {\sum_{j\ {\rm spatial\ axes}}|e^{\mathrm i q_j}-1|^2}
                                             \frac{d^3 q}{(2\pi)^3},\\
 H&=2\sum_{x,y\ {\rm sites}}G(x,y)J_x\cdot J_y .
 \end{aligned}                                                       \tag{1}
$$
Both orders and the diagonal occur. In particular
$R(x,y)=2[G(o,o)-G(x,y)]$. The generators use the adjoint
metric. $H$ commutes with the simultaneous site rotation since
the three generators transform by one orthogonal matrix.
Use primes for a fixed new list of spins on the same sites.
The exterior is identical. No parity condition on this change
is imposed beyond the existence of the map below.

Rotate the input slots to $o$ along a fixed tree, take their
kinetic density matrix after tracing out all other slots, and
take the subsequential limit $\rho$. This is positive with
unit trace. It commutes with the common rotation by the Gauss
projection. Changing the tree affects no limiting entries by
[local flatness (4)](wilson_cube_flatness_dec20.md). Matrix
units in this frame are center invariant since all signs
cancel in conjugation. Their spatial limits agree by the
diagonal transfer identity of [separation §2](wilson_static_separation_dec20.md).

Let $L$ be any linear map from the input tensor product to the
output intertwining simultaneous $SU(2)$, so
$\sum_{x\ {\rm sites}}(LJ_x-J'_xL)=0$ componentwise. Use
$u=\operatorname{tr}(\rho L^\dagger L)>0$. With the **original**
static multiplicity traces,
$$
 \boxed{\displaystyle
 \liminf\frac1h\log\frac{\tau_{l'}}{\tau_l}
 \ge
 \frac{\operatorname{Re}\operatorname{tr}(\rho L^\dagger L H)
                -\operatorname{tr}(\rho L^\dagger H'L)}{u}.}          \tag{2}
$$
For an output presented as an unprojected tensor product, $\tau_{l'}^N$
means the sum of its singlet multiplicity traces. The formula in
particular applies to one fixed irreducible list.

## 2. Independent path combinations for the slots

At each $x$ choose finite real combinations of paths to $o$
with coefficient sum one, allowing the empty path. Use the same
paths and coefficients for the corresponding input and output
slot. Write $a_x(e)$ for the signed edge weights of flow §3.
Let $P,P'$ be the tensor products of the resulting slot transports.
Insert the multiplication
$$
                          A=(P')^\dagger L P.
$$
It maps exactly between the two singlet sectors by the common
intertwining law. It acts trivially on the Fock space. At every
pure gauge all combinations give the corresponding unitaries.
Consequently $\langle A^\dagger A\rangle_s\to u$, where
$s$ denotes the spatial cut. At identity links, for edge $e$
and one of its three generator directions $i$,
$$
 \begin{aligned}
 M_x^i&=LJ_x^i-(J'_x)^i L,\\
 D_{e,i}A&=\mathrm i\sum_{x\ {\rm sites}}a_x(e)M_x^i,\\
 O_x^i&=\tfrac12\{L^\dagger L,J_x^i\}-L^\dagger (J'_x)^i L .
 \end{aligned}                                                       \tag{3}
$$
Here the braces denote the anticommutator. Indeed the input
transports differentiate with sign $+\mathrm i$ in flow (3)
and the output adjoints with the opposite sign. The
Hermitian coefficient $(A^\dagger D_{e,i} A-
(D_{e,i}A)^\dagger A)/(2\mathrm i)$ is therefore the sum of
$a_x(e)O_x^i$. At other pure gauges conjugate the static slots
by the tree transports and rotate the vector index from $o$
to the start of $e$. This follows by transforming the derivative
direction at that start. In particular the sums of $M_x$ and $O_x$ over sites vanish. The full Hermitian coefficient
is invariant under the centers even for a parity change.

Write $\mathcal J$ for the kinetic current of
[current (2)](wilson_static_current_dec20.md). By current (6)
and [the bounded deficit extension §2](wilson_static_potential_dec20.md)
we may use the preceding pure-gauge formula in its limit. For
each $x$ use the matrix $O_x$ in the root frame as the probe
of matrix current (2). The coefficient on a path from $x$
to $o$ integrates to $-V_{O_x}(x)$ by the chosen orientation.
Thus with $a$ the full Hermitian coefficient in current (2),
$$
 \begin{aligned}
 \lim\mathcal J(a)
    &=-\sum_{x,y\ {\rm sites}}[G(x,y)-G(o,y)]
                       \operatorname{Re}\operatorname{tr}(\rho O_x\cdot J_y)\\
    &=-\sum_{x,y\ {\rm sites}}G(x,y)
                       \operatorname{Re}\operatorname{tr}(\rho O_x\cdot J_y).
 \end{aligned}                                                       \tag{4}
$$
In the first line the argument of $V$ is the **starting** vertex.
The second follows from the zero sum of $O_x$. The traces in
(4) keep the input density on the left, including when
$O_x$ and $J_y$ have common support.

## 3. The cancellation and the thermal denominator

First take $N\to\infty$ for each fixed set of paths. In
current (2) discard only the nonpositive kinetic square and
use local flatness in the gradient square. Next, for all
slots simultaneously, take finite path combinations approaching
the minimizing flows in flow §3. Their existence follows there
by removing the transverse Fourier component of a fixed path.
For the bond counting inner product one has
$$
 \langle a_x,a_y\rangle\longrightarrow
               G(x,y)-G(x,o)-G(o,y)+G(o,o) .
$$
Indeed the longitudinal Fourier numerators are the two
source differences at $x,o$ and $y,o$. Their product gives
the four terms after integration. Because $\sum_{x\ {\rm sites}} M_x=0$, the limiting upper bound on $\mathcal D(A,A)$
from the gradient and (4) is
$$
 \begin{aligned}
 &2\sum_{x,y\ {\rm sites}}G(x,y)
     \operatorname{Re}\operatorname{tr}\rho
         [M_x^\dagger\cdot M_y-2O_x\cdot J_y]\\
 &=\operatorname{tr}(\rho L^\dagger H'L)
                 -\operatorname{Re}\operatorname{tr}(\rho L^\dagger L H).
                                                                    \tag{5}
 \end{aligned}
$$
To check the order, the product $J_x\cdot L^\dagger L J_y$
from the squared gradient cancels the same ordered product
from $-2O_x\cdot J_y$. The two mixed products from the
gradient contribute twice the negative real trace of
$L^\dagger J'_x L\cdot J_y$ after interchanging $x,y$ in
one and taking adjoints. They cancel the positive mixed
term from the current. No commutation with $\rho$ is used.

Finally put $u_N=\langle A^\dagger A\rangle_s$.
The exact input-output Hölder comparison
[potential (4)](wilson_static_potential_dec20.md) gives
$$
 \frac{\tau_{l'}}{\tau_l}
    \ge\frac{u_N-h\mathcal D(A,A)}
                 {(1-1/N)u_N+\|A\|^2/N}.
$$
For each fixed trial its norm is bounded independently
of $N$, $u_N\to u>0$ and $1/N=o(h)$. Replace the form
by its fixed-trial upper bound plus a positive tolerance
and take the log. Only then pass to the minimizing flows
in (5) and remove the tolerance. This proves (2).
In this step no inverse of a gauge-history Pfaffian occurs.

## 4. Individual total spins

For any doubled total spin $k$, suppose one copy of that
representation in the input is an eigenspace of $H$ at
energy $\lambda$ and has positive $\rho$ weight. Let the
output contain a copy at energy $\lambda'$. An isometric
intertwiner between the two copies extended by zero on
the input complement gives
$$
        \liminf h^{-1}\log(\tau_{l'}/\tau_l)
                                      \ge\lambda-\lambda'.          \tag{6}
$$
The projection onto the chosen input copy commutes with
$H$ since $H$ is Hermitian. At fixed input and output list
the finite simultaneous rotation decomposes the spin
space into irreducible copies. On each multiplicity space
diagonalize the commuting Hermitian energy matrix. Applying
(6) to $l'=l$ proves that in every total spin the limit
$\rho$ is supported on the **least** energy there. A
zero-weight orthogonal projection annihilates the support
by positivity. This conclusion does not determine the
probabilities of different total spins.

[Exact checks](check_wilson_static_intertwiner_dec20.py) test
the ordered identity (5), the two endpoint signs and the
spin multiplicities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
