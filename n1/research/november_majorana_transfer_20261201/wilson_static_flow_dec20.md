# A Coulomb comparison for the original static Wilson traces

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. The low spin threshold

Use the signed Wilson–Majorana law, kinetic and spatial cuts,
irreducible lists $l$, bounded local cap and local maximality
(1) of [static maxima](wilson_static_maxima_dec20.md). Take
$p=1$ for arbitrary local list changes, $p=2$ if fixing all
site parities. Use [the current (1)–(6)](wilson_static_current_dec20.md)
at **2882bcdc9d0aed4f002d7fda1f50978c22df8f9c**. The following
necessary condition holds at **every fixed displacement**
from the centers of local maximality:
$$
               \boxed{\displaystyle l_x\le p
                       \quad\text{eventually}.}                     \tag{1}
$$
For example a single adjoint at the center cannot maximize
the unrestricted trace to order $1/\beta$. The comparison
in that case can change the parity pattern.

Take a subsequence with stable local labels and limits of
the bounded polynomial currents in current §4, as well as
all local polynomial readings with bounded static matrices.
This is possible by extracting on coordinate words and
matrix units on finite supports. We view the limiting spatial
lattice as $\mathbb Z^3$. All paths below are fixed before
passing to the limit, hence lift without winding. Define
$C_k=k(k+2)/4$, the Casimir at doubled spin $k$.

## 2. The current of a path

Fix $x$ with static doubled spin $k\ge p$ and generator $J_x$.
For a directed bond $e$ starting at $v$ write $J_e$ for its
three electric generators in the adjoint metric. In the
kinetic state define
$$
 I_x(e)=\lim\operatorname{Re}
  \left\langle
         (\operatorname{Ad}(U_{v\leftarrow x})J_x)\cdot J_e
                                                 \right\rangle_k ,
$$
where the subscript on the brackets denotes the kinetic cut,
and $U_{v\leftarrow x}$ is any transport from $x$ to $v$
(the inverse of the link on a forward step). The real parts
use the order of current §1. This limit is independent of
the path by current (6), since on a pure gauge all choices
agree. It is antisymmetric on reversal. Indeed differentiating
the inverse link gives $J_{\bar e}=-\operatorname{Ad}(U_e^{-1})J_e$
for the reverse orientation, with the coefficient on the left.
Choose the extended path at the other end. Thus also reverse
edges can be written with the original positive-bond derivatives.

For a loop starting at $x$ the sum of $I_x$ on its directed
steps is zero. To prove this let $M$ be its transport in
spin $k/2$, acting on the static factor at $x$. On a pure gauge
$M=1$. The derivative of $(M-M^\dagger)/(2\mathrm i)$
at the link of one occurrence equals the transported generator
from the prefix, with the orientation just computed.
In fact a forward step $P_e$ obeys
$D_{e,i}P_e=\mathrm i P_e J_x^i$ in this representation.
In $M^\dagger D_{e,i} M$ the later steps cancel, leaving the
generator conjugated by the prefix. Repeated edges contribute
all occurrences. Apply the zero current of an exact derivative
in current §4 to the Hermitian matrix
$(M-M^\dagger)/(2\mathrm i)$, expanded in constant Hermitian
matrices. It obeys the center condition even for $p=2$.
Current (6) then gives the asserted zero sum.
Attaching a path and its reverse gives the same fact for
loops at any base vertex. Thus for any site $z$ the sum
of $I_x$ along a path from $x$ to $z$ has a common value
$V_x(z)$, with $V_x(x)=0$.

Use the original Gauss law at $v$. On singlets the six
outgoing generators sum to $-J_v-J_{\rm F}(v)$, with $J_v=0$
if the site is empty. By [local charge (2)](wilson_cube_charge_dec20.md)
the Fock term with its bounded link and static coefficients
tends to zero. Thus
$$
 \boxed{\displaystyle
 \sum_{e:\,v\to w\ {\rm bonds}} I_x(e)
     =-\lim\operatorname{Re}\langle
                 (\operatorname{Ad}(U_{v\leftarrow x})J_x)
                         \cdot J_v\rangle_k .}                       \tag{2}
$$
In particular the right side at $v=x$ is $-C_k$.

## 3. Splitting the spin and minimizing the gradient cost

Split $p$ of the $k$ symmetric tensor slots at $x$ by the
isometry $A$ of [static sectors (2)](wilson_static_sectors_dec20.md).
The moving spin has generators $S_{\rm mov}$ with
$A^\dagger S_{\rm mov}A=(p/k)J_x$. For any finite real
linear combination of paths $\gamma$ from $x$ to $z$ with
coefficients $c_\gamma$ summing to one, use the multiplication
$$
     B_1=\sum_{\gamma\ {\rm paths}} c_\gamma P_\gamma A ,
              \qquad
     a_e=\sum_{\gamma\ {\rm paths}}c_\gamma n_e(\gamma).
$$
Here $P_\gamma$ transports only the moving spin along the
path, and $n_e$ counts forward minus backward occurrences of
the positive bond $e$. The entry $B_1$ maps exactly to
singlets with residual doubled spin $k-p$ and the additional
tensor factor $p$ at $z$. The output need not be irreducible.
For $p=2$ the entries satisfy the center restriction.
The bound on the multiplication is fixed for each combination.

On any pure gauge the path matrices are equal. In the three
derivatives at $e$ each occurrence gives the same transported
generator with its orientation sign, by the prefix calculation.
Taking the squared gradient there, the terminal path matrix is
unitary and the sum of squares of the moving generators is
$C_p$. Hence
$$
 \begin{aligned}
 \sum_{i\ {\rm bond\ directions}}
     (D_i B_1)^\dagger D_i B_1
       &=C_p\sum_{e\ {\rm positive\ bonds}} a_e^2\,1,\\
 \frac{B_1^\dagger D_e B_1-(D_e B_1)^\dagger B_1}{2\mathrm i}
       &=a_e\frac pk\,\operatorname{Ad}(U_{v\leftarrow x})J_x
                    \qquad(e:v\to w).
 \end{aligned}                                                       \tag{3}
$$
The derivative in the second line collects the three directions.
Both formulas are identities **on pure gauges**. In the first
line the kinetic expectations converge to that same answer by
[local flatness (4)](wilson_cube_flatness_dec20.md).
For the second line use current (6) on the matrix difference.
This latter step involves an unscaled electric generator,
so convergence in probability of links alone would not suffice.

Use the lower bound on the form (1) of current §2, applied
componentwise in the sense of its upper-ratio tail estimate.
The finite changes of representations here obey
[static maxima (1)–(2)](wilson_static_maxima_dec20.md), including
each direct summand, hence $\mathcal D(B_1,B_1)\ge-o(1)$.
Use (2) of that current proof and drop the nonpositive
kinetic square. This gives
$$
 0\le\liminf\mathcal D(B_1,B_1)
   \le\limsup\mathcal D(B_1,B_1)
   \le 2 C_p\sum_{e\ {\rm positive\ bonds}}a_e^2
                                   +4(p/k)V_x(z).                    \tag{4}
$$

We compute the infimum of this gradient cost. A real finite
bond list $a$ is allowed whenever its outgoing divergence
equals the unit source at $x$ minus the unit sink at $z$.
Indeed subtract one path. The difference with zero divergence
is a sum of loop flows: follow its positive oriented weights
until closing a cycle and subtract the least weight on that
cycle, eliminating at least one edge each time. Add a path
from $x$ to each loop and back, then the original path to
$z$, and subtract the original path with the same coefficient.
This realizes the linear combination without a positivity
restriction on the $c_\gamma$.

In the Fourier transform on $\mathbb Z^3$ let
$d_i=e^{\mathrm i q_i}-1$ on the three spatial axes and
$|d|^2=\sum_{i\ {\rm spatial\ axes}}|d_i|^2$.
The divergence fixes the longitudinal projection, up to
the conventional sign, so by Parseval the squared norm
is at least
$$
        R(x,z)=\int_{[-\pi,\pi]^3}
         \frac{2-2\cos(q\cdot(z-x))}{|d|^2}
                                      \frac{d^3q}{(2\pi)^3}.        \tag{5}
$$
To attain the infimum in the limit start from a single path
and apply $(1-\operatorname{curl}^*\operatorname{curl}/12)^j$
to the scalar bond coefficients. Each list has finite support
and unchanged divergence. The transverse multiplier
$(1-|d|^2/12)^j$ tends to zero almost everywhere and has
modulus at most one. Dominated convergence proves (5) is
the infimum. This limit in $j$ follows the fixed-test
limits in (4).

## 4. The six directions

Consequently for every fixed $z$,
$$
             Q_x(z)=2C_p R(x,z)+4(p/k)V_x(z)\ \ge0 .                \tag{6}
$$
It vanishes at $x$. From (5) and Fourier orthogonality,
$$
 \sum_{e:\,v\to w\ {\rm bonds}}[R(x,w)-R(x,v)]
                          =2\,\mathbf1_{\{x=v\}} .
$$
Indeed the difference sum has numerator
$2|d|^2\cos(q\cdot(v-x))$. In particular the individual
nearest-neighbor resistances from $x$ are $1/3$ by symmetry.
Now (2) gives
$$
     0\le\sum_{e:\,x\to w\ {\rm bonds}}Q_x(w)
         =4 C_p-4(p/k) C_k=p(p-k).
$$
This proves (1). When $k=p$, each of the six nonnegative
terms is zero. At any empty site $v$, $Q_x$ is discrete
harmonic by (2). Thus its zeros propagate from $x$ through
empty sites and to their neighbors. The
[next calculation](wilson_static_separation_dec20.md)
uses the spin content at such a contact.

The [exact checks](check_wilson_static_flow_dec20.py)
test the path derivative, reversed orientation, symmetric
spin cost, longitudinal sum and divergence-preserving
polynomial flows. The result is a necessary condition for
local maximality with the specified allowed changes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
