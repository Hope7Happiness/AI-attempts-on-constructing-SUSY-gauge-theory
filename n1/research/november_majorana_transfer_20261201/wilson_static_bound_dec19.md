# A uniform one-step cost for static color in the signed Wilson theory

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, derivation and checks,
19 December 2026 UTC. Earlier repository inputs are on main
**d67c9d61d225e4e3da6c3a14dd72f6ab0e855c2a**.

## 1. Result

Keep [transport §§1–3](wilson_static_transport_dec19.md),
including its notation. Thus on a spatial torus of side $N\ge8$
and thermal period $M\ge3$, use $\beta=4/g^2\ge4$, real
$m\in J\Subset(-1,\infty)$, the signed Wilson–Majorana integral
with negative exponent and original charge divisor, periodic links
and spatial spin, antiperiodic time spin and all Gauss constraints.
Let $\tau_S$ be the Schatten $M$-norm of the transfer with any
spectators $S$ of total doubled spin at most $D_0$ per site.
For $\tau_S>0$ and one more adjoint at any $y$ we prove
$$
 \boxed{\displaystyle
 C^{-1}\le{\tau_{S+y}\over\tau_S}\le C\beta^{1/M}.}                  \tag{1}
$$
The constant depends only on $D_0,J$. For $M=N$ and
$\beta\le B_0\log N$ the upper bound is a constant depending also
on $B_0$. Sending $M$ to infinity at each finite spatial cutoff
gives the operator-norm comparison. This replaces the
$\beta^\epsilon$ per-step estimate of
[static iteration (2)](../joint65_20261211/wilson_static_iteration_dec12.md)
for the upper bound on the physical sequence. It does not give
a constant for the ratio of the two partition functions.

The lower bound follows by tensoring the isometric Clifford map
of [Clifford static (3)](../joint65_20261211/wilson_clifford_static_dec12.md)
with the spectator identity. For the upper bound choose a
maximizing site $x$ as in transport §3 and put
$$
 R=S+x,\qquad Q=\tau_R/\tau_S,\qquad h=\beta^{-1}.
$$
It suffices to treat $Q\ge L\beta^{1/M}$ for a fixed sufficiently
large $L$ depending only on $D_0,J$.

## 2. The spin-preserving channel

Let $e$ be a directed edge at $y$, and $P$ the adjoint
transport along a shortest path from $x$ to $y$ of length $r_0$.
In the local orthonormal adjoint frame define the row
$$
 \mathcal D_e u=\sum_{i\ {\rm adjoint\ metric}}J_e^i u_i .
$$
It maps $S+y$ to $S$, since both the generator list and the
extra index transform by the real adjoint. It commutes with
the kinetic convolution before the restrictions. In the notation
of transport §3 the exact matrix identity is
$$
 J_e^2\,1=A_e^2+A_e+\mathcal D_e^\dagger\mathcal D_e
          =H_e^2/4-H_e/2+\mathcal D_e^\dagger\mathcal D_e .         \tag{2}
$$
Indeed $(A_e^2)_{ij}=\delta_{ij}J_e^2-J_e^j J_e^i$ and
$(\mathcal D_e^\dagger\mathcal D_e)_{ij}=J_e^i J_e^j$.
Their extra commutator is $-(A_e)_{ij}$ by the Lie bracket.
Thus omitting the row would lose the entire middle channel
of transport (7) when $l_e>0$.

The path uses $e$ in either orientation at most once. Therefore
its derivative on that bond has bounded pointwise norm,
independent of $r_0$. Applying the first line of transport (1)
to $h\mathcal D_e P$ gives
$$
 \|h\mathcal D_e W(P)\|_{R,k}^2
 \le {C\over Q}
       \left(h+\sum_{e'\in\mathcal N(e)\ {\rm bonds}}E_{e'}(R)
                                                \right)^{1-1/M}.    \tag{3}
$$
To check the input term, apply $B^{-1/2}h\mathcal D_e P B^{1/2}$
to the spatial eigenvector $\phi_j$ in $R$. The operator acting
on $Y_j/\sqrt{\lambda_j}$ is $B^{-1/2}h\mathcal D_e P B$.
In the product rule, hits on $P$ cost $Ch$ in norm, since $P$
commutes with $B$. The hits on $B$ cost the first bound of
transport (4) and its force moment (2). Hits on $Y_j$ use
the derivative term in (2) there. Sum the three color components
by Cauchy–Schwarz. On the $S$ side the adjoint operator is
$B^{1/2}P^\dagger h\mathcal D_e^\dagger B^{-1/2}$. It differentiates
just $Y_i$ after the right square roots cancel, so its thermal
square is at most $C$ by transport (2) and $E_{e'}(S)\le C$.
No power of the path length occurs in (3).

On $l_e\le A_0\beta$, $\|h\mathcal D_e\Pi_e\|\le C$. Hence
replacing $W(P)$ in (3) by $P$, after this label projection,
costs at most $C6^{r_0}h$ in squared error by transport (10).
On the complement we only need the ordinary $P$: it changes
$l_e$ by at most two, so the kinetic tail at the input in $R$
implies
$$
 \|h(J_e^2)^{1/2}(1-\Pi_e)P\|_{R,k}^2\le C e^{-c\beta}
$$
on doubling $A_0$ above the tail threshold. The square of
$H_e/2$ minus $H_e/2$ is bounded above by $C(H_e^2+1)$
as a scalar polynomial. Apply (2) with the low projection and
transport (10), use (3) for the row and sum the high piece.
Finally $hJ_e^i P-P hJ_e^i$ has norm at most $Ch$.
Since $P$ is unitary this gives
$$
 E_e(R)\le C6^{r_0}h+
 {C\over Q}\left(h+\sum_{e'\in\mathcal N(e)\ {\rm bonds}}E_{e'}(R)
                                               \right)^{1-1/M}.     \tag{4}
$$

Take the smaller distance to $x$ of the two endpoints for $r_0$,
using the corresponding orientation. For any $e'\in\mathcal N(e)$
its distance is at most $r_0+2$. Divide (4) by $6^{r_0}$ and
take the maximum $U$ of the left side over the finite torus.
The parenthesis is at least $h$ so the loss from reducing the
exponent is at most $\beta^{1/M}$. We obtain
$$
 U\le Ch+{C'\beta^{1/M}\over Q}(h+U),\qquad
                 E_e(R)\le C''6^{r_0}h                              \tag{5}
$$
by choosing $L\ge2C'$. This step uses a bounded number of
neighbors, without summing a volume or assuming a translation
invariant charged state.

## 3. A frame in the physical spatial probability

At $x$ take the three based plaquettes in planes $12,23,31$.
Use the row $f_i$ given by the transpose of the imaginary
quaternion vector of plaquette $i$, in the convention
$U=q_0 1-i\boldsymbol q\cdot\boldsymbol\sigma$.
Each row has norm at most one, sends $R$ to $S$ and commutes
with $B$. For all bonds of the three plaquettes and their
neighbors, (5) gives $E_e(R)\le Ch$. Thus transport (5)
bounds the integrated absolute value of each derivative of
the spatial probability density by $C/\sqrt h$ there.

Each plaquette has a private link absent from the other two.
At fixed remaining links project its vector on a measurable
unit normal to the other two. The resulting scalar $z$ is
a unit round coordinate on the private link, so
$|\nabla z|^2=1-z^2$, $\Delta z=-3z$.
The round derivatives are twice the link derivatives. With
$w$ the full spatial density in $R$ integrate the divergence
of $w\max(-t,\min(t,z))\nabla z$ in this variable. It gives,
after integration in the remaining links,
$$
 (1-t^2)\Pr_{R,s}(|z|<t)\le Ct(1+h^{-1/2}).
$$
This is [static frames (5)](../joint65_20261211/wilson_static_frames_dec12.md)
with the new variation bound. Choose $t=c_0\sqrt h$ with $c_0$
small enough that with probability at least $1/2$ every row
has distance at least $t$ from the span of the other two.
The inverse of the row matrix then has each column of length
at most $1/t$. Its least singular value before inversion is
at least $t/\sqrt3$. The pointwise matrix lower bound on
the triplet, tensored with every other factor, proves
$$
                    \sum_{\substack{1\le i\le3\\{\rm planes}}}
                      \|f_i\|_{R,s}^2\ge c h .                      \tag{6}
$$

Fix one such row $f$ and put
$u=\|f\|_{R,s}^2$, $a=\|V(f)\|_{R,k}^2$,
$b_*=\|W(f)\|_{R,k}^2$. By (3) of transport and (5) here,
$a\le2b_*+Ch$. The two directions of transport (1) give
$$
 u\le {C\over Q}a^{1-1/M},\qquad b_*\le {1\over Q}u^{1-1/M}.          \tag{7}
$$
Indeed $V(f)^\dagger=W(f^\dagger)$ has squared kinetic
reading at most $C$ in $S$ by transport (3) and its
one-edge tails. The adjoint spatial row has norm at most one.
For $t\ge0$, $t^{1-1/M}\le\beta^{1/M}(t+h)$. Equations
(7) therefore imply $u\le (C/L)(u+h)$, with constants
independent of $L$ above the threshold in (5). Enlarging
$L$ contradicts (6). This proves (1).

## 4. Consequences for the original sources

For one added fundamental and dual at the ends of a bond,
transport one factor along the bond onto the other. At the
same vertex the tensor product splits as the scalar and
the adjoint. Its transfer norm is
$(\tau_S^M+\tau_{S+y}^M)^{1/M}$.
The transport costs at most a constant in the norm ratio
in either direction. In detail if $U$ is this unitary
intertwiner, $U G_{\rm in}=G_{\rm out}V(U)$ on low input
labels. The single-bond ratio through $A_0\beta$ in
transport (3) gives $\|V(U)\Pi_e\|\le C$.
The high input costs at most $\|G_{\rm in}\|_{2M}/2$
by [static multiplicity (2)](wilson_static_multiplicity_dec14.md)
on increasing $A_0$. Apply the triangle inequality and square,
then repeat with $U^\dagger$. Thus for $p$ such pairs, with
arbitrary repetitions subject to at most $D_0$ ends per site
in the full list, we have
$$
 C^{-p}\le {\tau_{\rm full}\over\tau_S}
                  \le(C\beta^{1/M})^p .                              \tag{8}
$$
This telescopes through nonzero sectors. The temporary fusion
can increase the cap by at most two. The same estimate holds
for $p$ added adjoints by (1).

In particular for $M=N$, $\beta\le B_0\log N$, take the
physical current and probe of [static multiplicity §4](wilson_static_multiplicity_dec14.md),
with the complete clover, the factor $1/g$ and point centers.
In its notation for $a$ designated factors the bound (4)
there becomes
$$
                         (C\sqrt\beta)^a.                             \tag{9}
$$
Indeed more than twelve original gluino slots at the same
spacetime site vanish by alternation before expansion.
The temporal Haar rule then has at most $168$ ends per site
on each transition. There are at most $a$ pairs over all
of them. Apply (8) separately across each such transition
and retain the full joint coherent polynomial at each time.
Every joint relative row costs a constant per factor by
the same coherent bound and the clover expansion has bounded
size per factor. The two half-step norms on a transition
supply exactly its static ratio to the neutral transfer.
The only displayed power per factor in (9) is $1/g=\sqrt\beta/2$
with the numerical divisor absorbed in $C$. This estimate
applies to the half-step Hölder product itself. The
[additional gain for even current products](wilson_thermal_contacts_dec19.md)
uses cancellations beyond (9).

For one adjoint interval of $d$ steps, [Clifford static (4)](../joint65_20261211/wilson_clifford_static_dec12.md)
now gives $C^{-d}\le W(d)\le C^d$ on this same family.
For $d$ of order $N$ this upper bound can still grow exponentially.
Neither the full critical source hierarchy nor the sign and
regularity of the physical Ward quotient follows. The
[exact checks](check_wilson_static_transport_dec19.py) test the
two centerings, spin bands, Gauss cancellation, force identities
and absorbing inequalities at finite data.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
