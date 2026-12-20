# Separation of the surviving static charges on the Wilson lattice

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. A site of doubled spin $p$

Use the original Wilson–Majorana law, scale $h=1/\beta$,
kinetic and spatial cuts, bounded static input, local
maximality and fixed-site limits in
[the flow comparison](wilson_static_flow_dec20.md)
at **df41fc32326753ed29a1da7827531c3240568a5a**.
As there, $p=1$ allows arbitrary changes and $p=2$ fixes
the parity of every site. On any subsequence with stable
local labels write $l_x$ also for the limiting doubled spin
at the fixed site $x$ in $\mathbb Z^3$. We prove
$$
       \boxed{\displaystyle
       l_x=p\quad\Longrightarrow\quad l_y=0
                    \text{ for every fixed }y\ne x .}               \tag{1}
$$
In particular for $p=2$ a nearby odd label is excluded too.
The proof does not exclude two nearby odd labels when their
parities are prescribed.

Use the potentials $Q_x$ of flow (6), passing to the indicated
further subsequence. Fix $l_x=p$. Then $Q_x$ is nonnegative,
is zero at $x$ and its six neighbors, and is discrete harmonic
at the empty sites. By flow (1) any other occupied site $y$
has $l_y=t$ with $1\le t\le p$.

## 2. The highest channel at a zero of $Q_x$

Suppose $y$ is such a site and $Q_x(y)=0$.
Transport the full factor from $x$ to $y$.
The output lists $l^{(s)}$ empty $x$ and replace $t$ at $y$
by $s=p-t,p-t+2,\ldots,p+t$, leaving all other sites unchanged.
The tensor product at $y$ contains each of these spins once.
By [static maxima (1)](wilson_static_maxima_dec20.md),
$\tau_{l^{(s)}}/\tau_l\le e^{\eta_N h}$ for each,
where $\tau_l=(Z_l^{\rm stat})^{1/N}$ and $\eta_N\to0$.
There exists $\gamma>0$ such that eventually
$$
              \tau_{l^{(p+t)}}/\tau_l\le e^{-\gamma h}.             \tag{2}
$$
Otherwise pass to a subsequence on which the ratio is positive
and its logarithm divided by $h$ tends to zero.
Write $\rho_N=h^{-1}\log(\tau_{l^{(p+t)}}/\tau_l)$
on this subsequence. Every competitor $l'$ for the modified
list inside the same growing ball is also a competitor for
the input once the ball contains $x,y$. For $p=2$ the
parity at each site is unchanged. Thus simultaneously
$$
  \frac{\tau_{l'}}{\tau_{l^{(p+t)}}}
   =\frac{\tau_{l'}}{\tau_l}e^{-\rho_N h}
   \le e^{(\eta_N+|\rho_N|)h},
    \qquad \eta_N+|\rho_N|\longrightarrow0.
$$
This is local maximality for the modified bounded list.
The gain in (2) is needed only on the given subsequence
and at the fixed partner.
Flow (1) at $y$ gives $p+t\le p$, a contradiction.

For a fixed finite path combination $B_1$ from flow §3 let
$A_s$ be the projection of its output to channel $s$.
Write $A_{ij}$ for the spatial entries of $A_s$,
$w_j$ for the input thermal probabilities and $r$ for the
output to input transfer eigenvalue ratio. With
$u_s=\|A_s\|_{l,\mathrm{spatial}}^2$ denoting the input spatial
square and $\|A_s\|$ the bounded multiplication norm,
[transport (1)](wilson_static_transport_dec19.md) gives
$$
 \begin{aligned}
  \sum_{i,j\ {\rm states}} w_j r |A_{ij}|^2
  &\le \frac{\tau_{l^{(s)}}}{\tau_l}\,
         u_s^{1-1/N}(\|A_s\|^2)^{1/N}\\
  &\le \frac{\tau_{l^{(s)}}}{\tau_l}
       \left[(1-1/N)u_s+N^{-1}\|A_s\|^2\right].
 \end{aligned}
$$
This uses Hölder on the two indices and the weighted arithmetic
mean. A zero output space contributes zero. Sum the differences
from $u_s$ and divide by $h$. As $Nh\to\infty$,
(2) and the other ratio bounds imply
$$
      \liminf\mathcal D(B_1,B_1)
                    \ge\gamma\liminf u_{p+t} .                     \tag{3}
$$
Here $\mathcal D$ is [current (1)](wilson_static_current_dec20.md).
Each fixed combination has finite multiplication norm. No
uniform bound in the number of paths is used.

The limit of $u_s$ equals that of the kinetic expectation
of $A_s^\dagger A_s$. Indeed for this endomorphism $f$ the
spatial expectation equals the kinetic expectation of $W(f)$
by the diagonal entry identity in transport §1, and
$W(f)-f$ tends to zero in column norm by static maxima (4).
On a pure gauge the path combination is a single transport
because the weights sum to one. Thus the limiting kinetic
expectation is the same for **every** fixed combination by
[local flatness (4)](wilson_cube_flatness_dec20.md). In particular
it equals the limiting expectation of the orthogonal spin
projection for a single path. Let the bond flows approach
the infimum in flow (5) after taking the cutoff limits.
Equation (3) and flow (4) bound $\gamma\lim u_{p+t}$
above by $Q_x(y)=0$. Hence the highest projection has
limiting expectation zero.

## 3. Simultaneous constraints at one site

For any finite set of such $y$ use a tree to transport their
static factors to $x$, keeping the factor at $x$ fixed.
Take the kinetic expectation of the conjugated static matrices.
This is a positive normalized functional on the finite tensor
product, because the change of frames is pointwise unitary.
Its limit is given by a positive density matrix of trace one.
Using the tree paths in §2 in reverse gives exactly the
same spin projections in this frame by equivariance.
Each highest projection with zero expectation therefore
annihilates the support of this one density matrix. Indeed
the squared Hilbert–Schmidt norm of the projection times
the square root of the density is zero.

For $C_j=j(j+2)/4$ as in flow §1, on a remaining channel
the eigenvalue of $J_x\cdot J_y$ is
$(C_s-C_p-C_t)/2$ in the aligned frame. Here
$s\le p+t-2\le p$. In particular
$$
       \lim\operatorname{Re}\left\langle
          (\operatorname{Ad}(U_{y\leftarrow x}) J_x)
                             \cdot J_y\right\rangle_k
             \le -C_t/2<0 .                                        \tag{4}
$$
The subscript $k$ denotes the kinetic cut. The dot uses the
adjoint metric, with the transport of flow (2).

There are at most $p$ distinct occupied partners $y\ne x$
with $Q_x(y)=0$. To see this, write the tensor product in
the homogeneous polynomial realization of the symmetric
powers of $\mathbb C^2$, with two spinor variables per site
and degrees equal to the doubled spins.
For a nonzero support vector the polynomial vanishes whenever
the spinors at $x$ and $y$ are equal. Indeed this substitution
is multiplication in the symmetric algebra, equivariant onto
the degree $p+t$ space and zero on all the other channels.
By separate homogeneity it vanishes for proportional spinors.
Writing the two pairs as $(u_1,u_2),(v_1,v_2)$, the polynomial
is therefore divisible by $u_1 v_2-u_2 v_1$. Over the field
of fractions of the other variables including $u_1,u_2,v_1$,
substitute $v_2=u_2 v_1/u_1$ and use division by the linear
factor. It is primitive in $v_2$ since $u_1$ and $u_2 v_1$
are coprime. This proves divisibility in the polynomial ring
and irreducibility of this factor. Distinct partners give
nonassociate irreducibles, so their product divides the
same polynomial. Its degree at $x$ cannot exceed $p$.
Applying this to any $p+1$ proposed partners proves the bound.

## 4. Propagation and the sign at contact

Delete the occupied sites $y\ne x$ with $Q_x(y)=0$.
There are at most two. Their complement is connected.
Indeed from any remaining vertex at least four of the six
axis rays avoid the deleted vertices. For two given vertices
take a cube containing them and all deletions in its interior.
Follow clear rays to its boundary and join the endpoints on
the connected boundary.

Take a simple path from $x$ to any vertex in this complement.
The first step has zero value. Every later vertex on the path
already known to have zero value is empty and hence harmonic,
so all its neighbors have zero value by nonnegativity.
Induction gives $Q_x=0$ on the complement and therefore
everywhere. If another occupied site $y$ exists it now obeys (4).
But flow (2),(5),(6) at $y\ne x$ give
$$
 0=\sum_{e:\,y\to w\ {\rm bonds}}[Q_x(w)-Q_x(y)]
   =-4\lim\operatorname{Re}\left\langle
          (\operatorname{Ad}(U_{y\leftarrow x}) J_x)
                                     \cdot J_y\right\rangle_k
   \ge 2 C_t>0 .
$$
This proves (1).

The [exact checks](check_wilson_static_separation_dec20.py)
test the channel eigenvalues, simultaneous projection kernels,
spinor divisibility, the thermal arithmetic bound and the
finite graph step. The uniform finite-cutoff consequence is
[static exclusion](wilson_static_exclusion_dec20.md).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
