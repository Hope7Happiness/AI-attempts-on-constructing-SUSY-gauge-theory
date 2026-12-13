# Transported overlap sources at arbitrary intermediate positions and shrinking mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14, C18 and D01–D02.
Li Botao, human operator. OpenAI Codex GPT-6 /root, derivation.
12 December 2026, Los Angeles. Input main **4d16821dcebe99b088e373f47f168b5dfcee938e**.
[Power estimate (1)](overlap_frame_powers_dec13.md)
**e8e1c4388e282359341b982100f14e6831e78eb2**.
[Original aligned law (2)–(5)](aligned_terminal_sources_dec12.md)
**53862f8fbdf030ed1c15edc498af6c62cd93eeda**.
[Exact kernel and paths](uv20_exact_blocking.md).

## 1. A list at one resolution

Keep the original positive-mass law and signs of the power
estimate at $N=32\cdot3^j$, $0<m\le1$. Allow **any** intermediate
width $b=3^i$, $i\le j$, with $b\ge\beta^{1+1/220}$.
The period $n=N/b$ can grow. Fix one origin including the
transport of the thermal spin seam. Observe a list $W$ of
$a$ distinct positive length-$b$ fundamental edges on that
coarse grid, at arbitrary positions, with

$$
                      1\le a\le\beta^{1/880}.
$$

Let $dW$ be their product Haar probability. Put
$d_a=(a\beta^{-3/880}\log\beta)^{1/2}$ and
$e_l(a)=\beta^{-1/1760}+a\,d_a^{\alpha_l}$, where $\alpha_l$
is from the power estimate. Take $2l$ ordered fine rows
$q_i=f_i Q_b$ with the original parallel-transported
coisometry $Q_b$, $\|f_i\|\le1$ and deterministic $f_i$.
They can overlap, have support on the whole grid and depend
on the cutoff. Use the fixed-field reading
$J=m^l\langle\prod_{i=1}^{2l}\lambda(q_i)\rangle_{m,U}$.
Then

$$
 \boxed{\displaystyle
  \sup_{|F|\le1}
  \left|\mathbb E_m[J F(W)]-\mathbb E_m[J]\int F\,dW\right|
                      \le C_l e_l(a) .}                              \tag{1}
$$

The supremum is over complex Borel tests. All constants are
independent of $n$, positions, rows and $m$. This includes
the case of the whole grid with $a=4n^4$ when in range.

## 2. Packing translates using only the tested locations

First use one direction $\mu$, allowing the test to depend
on all transverse fine links. The rows on the coarse grid
may also be Borel in these transverse links. We compare
with Haar in this one direction at fixed transverse arguments.

Take $L=\lceil b\beta^{-1/880}\rceil$. In every width-$b$
cell remove from each $q_i$ its entries in the last $L$
longitudinal positions. This is solely a comparison in
the estimate. Due to disjoint blocks and the coefficient
$b^{-2}$ times an orthogonal color rotation, each row
loses squared norm at most $L/b$. The surviving paths
use no positive $\mu$-links starting at any of the removed
positions by coordinatewise monotonicity of the hierarchy.
This holds also if a cell crosses the spin cut, keeping
the prescribed site signs. Since $-m(CD_m)^{-1}$ is a
contraction, telescoping the row replacement costs
$C_l\sqrt{L/b}$ in (1) before any edge telescoping.

Order the tested edges of direction $\mu$ and subtract
Haar one edge at a time. Each term has modulus at most
two and is centered in one designated word with initial
coarse site $Y$. Write $S$ for the set of initial coarse
sites of the entire tested list in this direction.
For this one term take a set of translations $T$ in the
period-$n$ coarse torus such that

$$
      |T|\ge\frac{n^4}{2a},\qquad
      Y+t\notin S+t'\quad (t,t'\in T,\ t\ne t').                    \tag{2}
$$

Indeed on the torus forbid distinct translations whose
difference is in $(S-Y)\cup(Y-S)$. Greedily choosing
a point and removing its neighbors eliminates at most
$2a-1$ points per choice.

To each $bt$, $t\in T$, add every fine shift with
longitudinal component zero and transverse components in
$\{0,3,\ldots,b-3\}$. This gives
$p=|T|(b/3)^3\ge V/(54ab)$ copies. Translate the entire
term and its rows, transporting the thermal seam with them.
The sign change translating it has determinant one on
each twelve-coordinate site. Thus each copy has the
original expectation, and every removed slab is still
in the same longitudinal positions modulo $b$.

In each designated word select the last $L$ links.
With distinct transverse shifts, at least one transverse
distance is at least three modulo $b$. With equal shifts,
(2) prevents a selected word from coinciding with any
other tested word from another copy. Distinct edges on
this translated grid in the same direction are either
on lines separated by at least $b$ or occupy disjoint
segments on the same line. Thus no two selected links
share a plaquette. No selected link occurs in any other
tested word. A nondesignated edge can occur in multiple
copies, all as an unselected argument.
The modified rows of **every** copy are measurable in
the common exterior by the slab construction.

Take $k_0=\lceil A p a\beta^{-3/880}\rceil$ with $A$
a sufficiently large constant for the fixed degree.
Uniformly $k_0/p\to0$ since $p\ge N^3/(54a)$ and
$a\le\beta^{1/880}$. The two relevant estimates are

$$
 \begin{aligned}
     k_0 L/\beta &\ge (A/54)V\beta^{-1-4/880},\\
   k_0 L/(\beta p)&\ge A a b\beta^{-1-4/880}\ge A.
 \end{aligned}                                                       \tag{3}
$$

Also $L/\beta\ge\beta^{3/880}$ eventually dominates
every fixed multiple of $\log(4\beta)$. These give all
of (7) in the sign representation, using $4/880=1/220$
and enlarging $A$ to pay the sum of the two costs.
The $d$ in the power estimate is at most $C_l d_a$.
Apply that estimate to the absolute average of the
translated terms after division by two. This bounds the
modulus of their common expectation. Sum over at most
$a$ designated edges and restore the original rows.

Telescope over the four directions for deterministic
$f_i$. All other direction lists are measurable in the
transverse links of the current comparison. This proves
(1), still with a single fine gauge integral. The larger
packing in (2) removes the factor $n^4$ from the required
budget for a fixed number of edges.

## 3. Shrinking physical mass and actual opposite-Weyl pairs

Return to the full blocked variable $\chi_b$ with mean
$b^{-1/2}Q_b\lambda$ and noise covariance $-c_b C^{-1}$,
$c_b=(1-b^{-1})/2$. For $2l$ coarse rows of norm at most
one let $\nu$ be the complex measure on the list $W$
from their full ordered reading divided by the original
$Z_m$. With variation mass $\|\xi\|=\sup_{|F|\le1}|\xi(F)|$,

$$
 \boxed{\displaystyle
       \|\nu-\nu(1)dW\|
            \le C_l (1+(bm)^{-1})^l e_l(a).}                        \tag{4}
$$

Indeed expand the original noise and mean assignments with
their shuffle signs. Noise entries on this common grid
are deterministic and bounded by $1/2$. For $2i$ mean
slots the remaining factor is exactly $(bm)^{-i}$
times the weighted word in (1). The exponents satisfy
$\alpha_i\ge\alpha_l$ for $0\le i\le l$, and $d_a<1$
eventually. There are finitely many terms at fixed degree.

For a pair on two distinct sites, $\nu(1)=0$ exactly.
The original gauge integral is invariant under independent
gauge changes at the two fine roots. Each transported mean
transforms by its root adjoint action, whose Haar mean is
zero. The noise has no off-site contraction. Thus even for
opposite Weyl rows, with arbitrary spin and color coefficients,

$$
 \boxed{\displaystyle
 \|\nu\|\le
  \frac{C}{bm}\,\beta^{-1/1760}
               \left(1+a^{7/6}(\log\beta)^{1/6}\right).}             \tag{5}
$$

Here a gauge contraction taking the form of a bounded
function of the listed edges is included by testing each
matrix entry. For instance a connecting Wilson path made
from this list has adjoint entries bounded by one, also
with repeated links and arbitrary ordering. A fixed color
and spin sum costs its actual finite coefficient sum.
There is no direct bound for a test inspecting all **fine**
directions in (5).

For a whole grid of fixed $n$, (5) implies convergence to
zero in variation for **every** $Nm$ satisfying

$$
             \frac{\beta^{-1/1760}(\log\beta)^{1/6}}{Nm}\to0,
             \qquad 0<m\le1 .                                      \tag{6}
$$

This includes $Nm=\beta^{-\theta}$ for each fixed
$0<\theta<1/1760$. On a growing full grid with $4n^4$
in range the sufficient condition from (5) is
$n^{17/3}\beta^{-1/1760}(\log\beta)^{1/6}/(Nm)\to0$.
At fixed $Nm>0$ any $n\le\beta^\theta$ in the hierarchy
with $\theta<3/(17\cdot1760)$ qualifies provided also
$4n^4\le\beta^{1/880}$. Boundedly many tested edges
instead cost only the factor $n$ in place of $n^{17/3}$.

For a finite even list with **one** coordinate at some
site and any multiplicities at the other sites the same
independent root rotation gives $\nu(1)=0$. Equation (4)
then controls that whole measure. Three coordinates at
one site need not be killed by the same rotation, since
the adjoint has an invariant alternating three-tensor.

These bounds hold at strictly positive fine mass with
its actual normalized vacuum. They do not pass by
continuity uniformly to the massless law. No renormalized
interacting limit, charge-four control or massless vacuum
comparison follows.

[Exact checks](check_overlap_sparse_observations_dec13.py)
cover the packing, path exclusion, parameter powers,
noise scaling and adjoint invariants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
