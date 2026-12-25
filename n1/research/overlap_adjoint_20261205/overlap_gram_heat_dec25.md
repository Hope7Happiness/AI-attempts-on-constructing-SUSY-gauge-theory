# The Wilson heat state on the entire plaquette support

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the paired integral (1)](overlap_gram_plane_dec25.md)
at **43c31746638dd264b8e22636923c83b7a0ac71fa** and
[November §125.1, pp. 1011–1013](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
Here the pairing is constant. In particular no subtraction
involving a choice of color frame occurs in the comparison.

## 1. Two terms in the exponent

At the original links let $\Pi$ be the positive projection of
$H$. For $u\ge0$ set $T_u=e^{-2u|H|}$. In the notation of
[rotation §1](overlap_occupied_rotation_dec24.md),
blob **9b74dea22bc3b6cf0aa8807c834afbf127780494**,
define the quadratic
$$
       D_u=B^\dagger((1-\Pi)T_u)+B(\Pi T_u).
$$
Here $B(\cdot)$ with an argument is the pair removal of
rotation. The signed mass in plane (1) has no argument.
Then on every rank
$$
 \boxed{\displaystyle
   \Gamma(e^{uH})\mathcal P
      =e^{u\operatorname{Tr}(H\Pi)}e^{D_u}\Psi_\Pi,\qquad
     \operatorname{Tr}(H\Pi)=\tfrac12\operatorname{Tr}|H|.}          \tag{1}
$$
Indeed $\operatorname{Tr}H=0$ from its diagonal blocks.
In an orthonormal paired eigenbasis a pair at eigenvalue
$\lambda$ contributes $|\emptyset\rangle+
e^{2u\lambda}|12\rangle$. For $\lambda<0$ this is
$(1+e^{-2u|\lambda|}a_1^\dagger a_2^\dagger)|\emptyset\rangle$.
For $\lambda>0$ it is
$e^{2u\lambda}(1+e^{-2u\lambda}a_2a_1)|12\rangle$.
The product gives (1) with coefficient one on the filled
line after scalar extraction. The two terms of $D_u$ are
composed only of excitation letters. In formal exterior
coordinates take the creation tensor $T_u J_{\rm spin}$
and its adjoint removal tensor, retaining the order
reversal in that adjoint, and apply $E_\Pi$ of rotation §4.
This projects both legs. For instance
$(1-\Pi)T_uJ_{\rm spin}(1-\bar\Pi)=(1-\Pi)T_u J_{\rm spin}$.
The projected removal gives $B(\Pi T_u)$ in the same way.
At free momentum zero $H=-\Gamma$ and these tensors
give $e^{-2u}$ times the ordered signed mass pair at that
momentum. The zero in this calculation is a lifted Taylor
argument. Each pair has charge two modulo four.

## 2. Coefficient bounds with unrestricted extensions

Work in the connected matrix sums of rotation §§2–3,
including all read regions. On the closed plaquette
support set $T=1-H^2/256$, so $\|T\|\le q=511/512$.
Fix $q<q_1<q_2<1$. The extension in rotation §2 can
be chosen so the replaced powers of $T$ have both
weighted endpoint sums at most $C q_1^n$ at power
$n$, through six real derivatives, on **arbitrary** links.
In fact choose $q<q_0<q_1$. Choose the grouping length
$k$ so
$$
        2\sqrt{12}(4k+1)^4q^k < q_0^k .
$$
A sufficiently small positive support rate preserves
this inequality for the entire bounded read balls.
Use the radial extension of those blocks and the
remaining fewer than $k$ ungrouped powers. At most six
blocks lose their bounds to derivatives, each at a
fixed cost. The factor $C_k(1+n)^6 q_0^n$ is at most
$C'_k q_1^n$. Decrease rates to retain path and
derivative-direction moments if needed.

For $|z|=q_2$ the positive square root has
$\operatorname{Re}\sqrt{1-z}\ge\sqrt{1-q_2}$.
The coefficient of $z^n$ in $16\sqrt{1-z}$ is bounded by
$16\sqrt{1+q_2}\,q_2^{-n}$, and in
$\exp(-32u\sqrt{1-z})$ by
$e^{-32u\sqrt{1-q_2}}q_2^{-n}$. Apply these series at
the replaced powers. Use the same construction for
the sign, taking the Hermitian and quaternionic parts
and grouping the lifted spin images as in
[lifts §§1–2](overlap_occupied_lifts_dec24.md),
blob **fe1f110e8e3131c4253062172201c54d73afc2d4**.
Thus $|H|$ and $\Pi$ have bounds $C$, and $T_u$
and both tensors of $D_u$ have bounds $C e^{-c u}$.
The estimates include the hit version, since a
support at distance $r$ from its first endpoint
uses at least $r$ in connected length. Spend a
fixed fraction of the length rate and sum through
that endpoint. Diagonal spin and color traces
have the same estimate. Away from the support
one may use the explicitly double-projected
version of the tensors with the extended matrices.
No sign or heat identity is used there.

The unitary site and spin symmetries preserve the
pairing. An orientation reversal interchanges the
bands and sends a particle pair to a hole pair
by the calculation in rotation §1. It takes
$|H|$ to its unitary conjugate. The real structure
fixes both terms of (1). The path convention of
lifts applies also to each radial truncation, since
the grouped ball has a common endpoint sign.
Choose periods large enough for these fixed balls.

## 3. The scalar on real and exceptional fields

Write $y=x_N$, $b=\lceil(\log y)^2\rceil$, $u=b$,
$S_y=e^{(\log\log y)^2}$, $t=y^{-1/2}S_y$.
Use [startup (1)–(3)](overlap_occupied_startup_dec24.md),
blob **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**,
including its original collar and flag tests.
From the additional scalar in (1) send
$u\operatorname{Tr}|H(1)|/2$ to the normalization
at entry. Subtract **each** trace summand at identity,
with its own signs. On the remaining regular exponent
the cost of this scalar change at any fixed cover
exponent $A$ is bounded by
$$
            C_A u\{(1+b)^C t^2+e^{-c b}\}.                          \tag{2}
$$
For summands of connected length at most $b$ include
an injective box of radius $C b$ containing a lifting
tree and plaquette strips. Use its good indicator.
In its tree gauge the read links have distance at most
$C(1+b)^C t$ from one by multiplying the plaquettes
in those strips. Every traced summand can be taken
separately gauge invariant. Its linear term vanishes
by simultaneous conjugation and simplicity of
$\mathfrak{su}(2)$. Taylor with the second derivatives
of §2 gives (2) on these supports. For the derivatives
hold the gauge change fixed at the evaluation point.
A first derivative has one small direction and one
remaining small argument. Two or more derivatives
have at least two small directions. Their weights
$t(1+d(o,e))^2$ about the chosen root $o$ lose
only fixed powers of $1+b$. For longer summands
use the true-length reserve of §2. Their ball
cover costs at most $C(1+\mathrm{length}/b)$
by the walk in [regions (4)](overlap_occupied_regions_dec24.md),
blob **12b8fbc35cb90ba60fa0fa61975948fdc33c61af**.

For a failed short indicator include the entire
summand minus its identity value **without** Taylor
expansion. A group of $m'$ flags in startup §3 can
see only $C(1+b)^4m'$ possible nearby trace roots.
Enlarge its halo and the overlap test by a fixed
multiple of $b$ to include every such box and its
flag decisions. Thus a failed short summand belongs
to just one joined group. Exponentiate their sum
there, at cost at most
$$
                    \exp\{C u(1+b)^4m'\}.                          \tag{3}
$$
A failed long indicator gives an attachment with
hit $C_A u e^{-c b}$ by the long bound. Expand
these attachments with their exponential divisors,
keeping the flag it sees in the recorded support
(or choosing a first one at a polynomial cost).
There is no factor $\exp(Cu)$ charged to each
site of the whole torus after extraction.

## 4. The excitation terms at repairs

At fixed repair tags let $P_*$ be the repaired projection.
Order the flag groups as in startup, giving the hybrid
fields with projections $P_0=P_*,\ldots,P_k=\Pi$ and
quadratics $D_0,\ldots,D_k$ from §1 at the same $u$.
Use $Q_j$ for the charge-projected comparison of
[regions (1)](overlap_occupied_regions_dec24.md)
between consecutive fields. On positive support
$$
 \begin{aligned}
 e^{D_k}\Psi_\Pi
   &=e^{D_0}
       (e^{-D_0}e^{D_1})\cdots(e^{-D_{k-1}}e^{D_k})
                            Q_k\cdots Q_1\Psi_{P_*}.                \tag{4}
 \end{aligned}
$$
All hybrids are admitted because every changed
plaquette comes from just one endpoint. Keep the
order in (4). For a region of changed sites $S$,
the new comparison factor has the bound
$\exp(C_h |S| e^{-c u})$ with the attached length
weights of rotation (3). Indeed differentiate
$e^{-rD_{j-1}}e^{rD_j}$ in $0\le r\le1$.
The left generator is the conjugate of
$D_j-D_{j-1}$ by $e^{-rD_{j-1}}$. Each surviving
difference sees a changed site. The quadratic
commutator on single letters is a bounded
matrix with the two sums of §2. Conjugate the
two letters in order and use the simplex
divisors exactly as in rotation §3. No inverse
on the physical occupied line occurs.

Reduce **all** factors between $e^{D_0}$ and the
last wedge in (4) together, using the canonical
comparison list of regions §2 with identity transfer.
Their parity is even. A repeated coordinate joins
the original regions before reduction. Other
contractions retain their two complete slot labels,
including every hybrid, change and absence read.
The number of occurrences at one site has the
same exponential bound as there, since the two
lists of comparison factors can be treated as
one ordered canonical word. The result is a formal
exterior polynomial evaluated at $P_*$. The left
$e^{D_0}$ then multiplies that polynomial in the
**same exterior algebra**, as all its letters are
excitations of $P_*$. Give its formal tensors in
§1 their own good indicators including the repair
read windows. On these supports use the original
links. On failure keep their values on the repaired
field as attachments with hit at most
$C_{A,h}(1+b)^C e^{-cu}$. They have the same
exponential divisors and flag tests as the long
scalar attachments in §3. In all terms the support
includes the repair decisions whether or not a
change actually occurred.

The base flag estimate in startup §4 pays (3),
(4) and the finite enlargement of the halos since
$u(1+b)^4/S_y^2$ tends to zero. Apply regions (5)
to the remaining attachments and joined groups,
retaining a gain $e^{-c S_y^2}$ per grouped
flag before summation. Use the same packing with
exact union of the recorded flag sets. Off positive
support an actual zero of the collar remains in
its group, and the bounded extensions suffice
to define every other coefficient. Thus the
startup identity holds for the ket in (1) with
the additional normalization of §3, with bounds
$$
 \begin{aligned}
 \|\widetilde E_N\|_A &\le y^{-1} S_y^{K_0},&
 \|(\widetilde E_N)_{\rm positive\ degree}\|_A
              &\le C_{A,h}(1+b)^C e^{-c b},\\
 \|\widetilde K_N\|_A&\le C_{A,h}e^{-c S_y^2} .                      \tag{5}
 \end{aligned}
$$
Here $K_0$ is fixed, using (2) and startup (2).
The norms are the regular root and exceptional
hit of [components §1](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
The expansion uses fixed tests on the same complex
coupling domain. All extra estimates are independent
of this coupling. The regular scalar need not have
zero affine Hessian. The regular pair need not vanish
at momentum zero. The raw exponential $e^{mB}$ of
plane (1) remains on the **left** of this startup,
to be inserted at the first integration.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
