# Gauge variation of the thermal overlap pressure with a localized link field

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**fcf3f2d092f3446d3b4547941baa4109aa82f4bf**.

Take the pure probability and thermal operators in
[corner frames §1](overlap_corner_frames_dec19.md), with
[vertical trace (1)–(5)](overlap_vertical_trace_dec19.md).
Keep $H,t,q,\phi,\chi,X,B,T^\phi,L^\phi$ and the local
reading $W_\phi$ of [local quadratic (1)–(6)](overlap_local_quadratic_dec19.md).
In particular $\ell=1+\log\beta$, $V=N^4$,
$q=\ell^4/\sqrt\beta$, $t=\ell^2/H$ and
$\beta^{1/4}/(3\ell^{10})<H\le\beta^{1/4}/\ell^{10}$.
The mass $0\le m\le1$ is the original real sea mass.
No restriction to the vacuum index component is used.

## 1. Centered log moment

Let $W=F_m(t)-F_{m,\mathrm f}(t)$, the whole free-subtracted
logarithm at height $t$. Use $a(m)$, the absolutely convergent
[momentum integral (5)](../joint65_20261211/overlap_pressure_integral_dec12.md).
For fixed $P>0$ and all $|p|\le P$ put
$$
 \Lambda(p)=\log\mathbb E_{\rm g}e^{p W},
 \qquad s=\ell^{33}/\beta^{3/2}.
$$
Then for all sufficiently large $N$,
$$
 \boxed{\displaystyle
   |\Lambda'(p)-V a(m)/\beta|\le C_P V s,\qquad
   |\Lambda(p)-p V a(m)/\beta|\le C_P |p| V s .}                     \tag{1}
$$
The logarithm includes the original factor $1/4$ in
$F_m(t)=\operatorname{Tr}\log(A^2+t^2)/4$. The tilt is used
only in the estimate.

## 2. A link variation in one cube

Tile the lattice by disjoint cubes of $H$ sites per side.
Use only internal links for the local field. On a cube $Q$ set
$$
 h_Q=\max_{I\ {\rm internal\ rectangles}}
             \frac{\sqrt\beta\,|1-U_I|}{\ell\sqrt{a_I}},
 \qquad \theta_Q=\min(1,(2-h_Q)_+).
$$
The maximum is over nondegenerate axis rectangles, with $a_I$
the number of unit faces. Along any one link in any unit Lie
direction the weak derivative of this cutoff is bounded by
$\sqrt\beta/\ell$: each constituent uses the link at most once,
and the Lipschitz bound survives the maximum. The derivative
vanishes off $\{1\le h_Q\le2\}$ almost everywhere.

For $h_Q<3$ use the clamped frame $g$ of
[corner frames §2](overlap_corner_frames_dec19.md) on the
$(H-1)$-bond cube, with threshold multiplier three. Set
$X_e=\log(g_x^{-1}U_e g_y)$ for each internal link $e=(x,y)$
and zero elsewhere. Thus $\|X\|_\infty\le Cq$, and each frame
derivative with respect to any one link costs at most $C\ell$.
Take $Z=\chi L^\phi X$ in this frame. The velocity on the
original links is specified by
$$
               \dot U_e=\theta_Q\,g_x Z_e g_x^{-1}U_e              \tag{2}
$$
on internal links, and zero elsewhere. Extend it by zero where
$h_Q\ge2$. We identify the three real components of $Z_e$
with their imaginary quaternion. This is a Lipschitz field on
the compact product at fixed cutoff, by the open extension of
the frame past the cutoff. Write $\mathcal V_Q$ for the
directional derivative with these velocities and $\mathcal V$
for the sum over the tiling. The velocities vanish near every
wall. Their maximum is at most $C q\ell^2$ by local quadratic (6).

Write $E_{\rm tot}$ for the sum of all fundamental face
deficits and $w$ for the original convolution-square collar.
On the support of the velocities every incident face lies in
the interior of the same cube and is near identity. We get
$$
 \begin{aligned}
 |\mathcal V_Q E_{\rm tot}-\theta_Q W_\phi|
       &\le C H^4(q^3\ell^2+q^2\ell^2/H^2+\beta^{-4}),\\
 \left|\mathcal V_Q\log\prod_{f\ {\rm faces}}w(U_f)\right|
       &\le C H^4 q\ell^2 .
 \end{aligned}                                                       \tag{3}
$$
In fact in taking the directional derivative of the action
at this point we may keep $g$ fixed. Then the logarithm changes
by $\theta_Q(Z_e+O(q|Z_e|))$ by the derivative of
$\log(\exp(\epsilon Z_e)\exp X_e)$ at zero. The plaquette
deficit has Hessian the squared linear curl form at identity,
since the chord squared is twice the deficit. On each face,
the derivative of the difference from
$|(BX)_f|^2/2$ costs at most $C q^2$ times the maximum change
of its four log coordinates. The number of faces is bounded
by $6 H^4$. Thus the derivative differs from
$\theta_Q\langle B X,B Z\rangle$ by at most $C H^4 q^3\ell^2$.
Use local quadratic (6) and (2) there for the first line.
The collar has bounded log derivative near one. This proves
the second line on nonzero gauge weight, which suffices.

## 3. Divergence with the frame moving

In the product Haar volume the divergence satisfies, with
$S_\phi=\sum_{y\ {\rm sites}}\phi(y)$ and
$J_Q=\mathbf1_{\{h_Q\ge1\}}$,
$$
 \left|\operatorname{div}\mathcal V_Q-a_N(m,t)S_\phi\right|
         \le C H^4(q\ell^3+\ell^5 J_Q+\beta^{-4}).                   \tag{4}
$$
Here $a_N(m,t)$ is the exact free grid coefficient of local
quadratic (6). In this calculation one must differentiate the
frame, unlike the directional derivative in (3).

For a fixed link $e$ in the support of $\chi$ differentiate
(2) along left multiplication by the three unit Lie generators
$-{\rm i}\sigma_j$ on that link. These three invariant fields
have zero divergence individually. At the point of evaluation
one can take the trace of the derivative in axes conjugated by
$g_x$, keeping the three testing axes constant when taking the
derivative. Write $v$ for such a unit generator in the frame,
and $Y_z=g_z^{-1}\dot g_z$ at each vertex $z$ of the cube for
this derivative. Extend $Y$ by zero outside the cube. Then
$\|Y\|_\infty\le C\ell$. For any internal link $f=(z,z')$,
the derivative of its framed link $M_f=g_z^{-1}U_f g_{z'}$
is
$$
       \dot M_f=-Y_z M_f+\mathbf1_{\{f=e\}}v M_f+M_f Y_{z'}.
$$
Differentiating the log near one gives
$$
        \dot X_f=\mathbf1_{\{f=e\}}v+(dY)_f+\mathcal R_f,\qquad
                    \|\mathcal R\|_{\infty,{\rm internal}}\le C q\ell .
$$
Outside the cube $\dot X_f=0$. Applying $L^\phi$ annihilates
the entire periodic gradient by local quadratic §2. The adjustment
for links crossing the cube boundary costs at most $C_L\beta^{-L}$
on each tested component: there are at most $C H^3$ of them,
each costs $C\ell$ and the corresponding columns of $L^\phi$
have arbitrary decay in $\beta$ by local quadratic §3.
The remaining error through $L^\phi$ is at most $C q\ell^3$
by its absolute row bound on the internal links. Thus the
derivative of $Z_e$ contributes the diagonal of $\chi L^\phi$
up to $C(q\ell^3+\beta^{-4})$ per coordinate. Differentiating
the outer conjugation by $g_x$ costs at most
$2\|Y\|_\infty\|Z\|_\infty\le Cq\ell^3$. Differentiating
$\theta_Q$ costs at most $C(\sqrt\beta/\ell)q\ell^2 J_Q
=C\ell^5 J_Q$ per coordinate. Taking the trace and using
local quadratic (6), $0\le1-\theta_Q\le J_Q$ and boundedness
of $a_N(m,t)$ proves (4).

## 4. Costs of rejected cubes under the tilt

Let $\nu_p$ have density $\exp(p W-\Lambda(p))$ relative to
$\mathbb P_{\rm g}$. Its relative entropy, the mean log of
this density under $\nu_p$, is
$$
                   \mathcal H_p=p\Lambda'(p)-\Lambda(p).
$$
At fixed cutoff the temperature shift $t>0$ makes the log
bounded on the gauge support. For every bounded real $Y$,
Jensen applied under $\nu_p$ gives
$$
              \mathbb E_{\nu_p}Y
               \le \mathcal H_p+\log\mathbb E_{\rm g}e^Y .           \tag{5}
$$

For any prescribed $j$ cubes in this tiling, on joint failure
choose a violating rectangle in each of them. Their face sets
are disjoint. We use the following joint statement of
[rectangles (1), §§1–3](../november_majorana_transfer_20261201/wilson_plane_rectangles_dec19.md)
at **fcf3f2d092f3446d3b4547941baa4109aa82f4bf**. For any
deterministic list $\mathcal L$ of face-disjoint axis rectangles
of lengths at most $H$ anywhere on the torus, the full pure
expectation satisfies
$$
 \mathbb E_{\rm g}
  \exp\left(c\sum_{I\in\mathcal L\ {\rm rectangles}}
                 \beta |1-U_I|^2/a_I\right)\le e^{C|\mathcal L|}.
$$
To specify the grid application, use $D=9H$ **bonds** for that
theorem. This auxiliary grid is independent of the tiling of
$H$ **sites** used for the velocities. In each axis the two
plane sets at offsets zero and $\lfloor D/2\rfloor$ are
separated by more than $H$ bonds. Assign each rectangle to
one of the sixteen choices on which its closed support is
strictly internal. Split by these choices with Hölder, reducing
$c$ by sixteen. For one choice put all exponentials assigned
to a cell in its one kernel multiplier of
[corner frames §1](overlap_corner_frames_dec19.md). The four
trace inequalities give powers $D^4/V$ of alternating
repetitions. There is no face on a reflection wall in the
repeated list, and shared links between tests in the same copy
are allowed. For a cell with $j_0\ge1$ tests, the open-list
moment following (2) of the rectangle theorem on this full
repetition costs $C N^3\ell+C j_0 V/D^4$ in log. The omitted
gap is next to a wall. The fixed grouping by orientation is
as in its §3. The root costs $C D^4\ell/N+C j_0\le C' j_0$,
and an empty multiplier costs exactly one. Thus the quoted
joint estimate applies also to every selected list of unit
faces, including faces on a wall of the original tiling.
There is no reflection of a tilted fermionic law.

Now for each fixed witness list take the exponential Markov
bound at threshold $\ell^2$ per rectangle, then sum over the
possible witnesses. The joint probability is bounded by
$$
               (C H^8)^j e^{Cj-c\ell^2 j}\le e^{-c'\ell^2 j}.
$$
Here $9H$ divides $N/2$ eventually and every rectangle has
sides at most $H$ as required. For the internal energy $E_Q$,
the same estimate on all individual faces of these cubes gives
$\log\mathbb E_{\rm g}\exp(c\beta\sum_{Q\ {\rm listed}}E_Q)
\le CjH^4$ since the squared chord is twice the deficit.
Choose large fixed $A_0$ and small fixed $c_0>0$. Put
$B_Q=(\beta E_Q-A_0 H^4)_+$. Then
$$
 \begin{aligned}
 \log\mathbb E_{\rm g}\exp\Big(c_0\ell^2
              \sum_{Q\ {\rm cubes}}J_Q\Big)
    &\le C (V/H^4)e^{-c_1\ell^2},\\
 \log\mathbb E_{\rm g}\exp\Big(c_0
              \sum_{Q\ {\rm cubes}}B_Q\Big)
    &\le C (V/H^4)e^{-c_1 H^4}.
 \end{aligned}                                                       \tag{6}
$$
For the first expand the product with factors
$1+(e^{c_0\ell^2}-1)J_Q$. For the second use the upper
factors $1+\exp(c_0\beta E_Q-c_0 A_0 H^4)$ and expand.
The binomial sums give (6) with no independence assumption.

For these disjoint cubes, since $\beta J_Q E_Q\le A_0 H^4 J_Q+B_Q$,
(5)–(6) imply
$$
 \begin{aligned}
 \mathbb E_{\nu_p}\sum_{Q\ {\rm cubes}}
     \left(\ell^2 J_Q E_Q+\frac{H^4\ell^5}{\beta}J_Q\right)
  &\le C\left(\frac{H^4\ell^3}{\beta}
               +\frac{\ell^2}{\beta}\right)\mathcal H_p
           +C_L V\beta^{-L}\\
  &\le C\left(\ell^{-37}+\ell^2/\beta\right)\mathcal H_p
           +C_L V\beta^{-L}.
 \end{aligned}                                                       \tag{7}
$$
Here and below $L>0$ can be arbitrarily large and fixed.
This price includes the whole rejected energy in (1) of
local quadratic. In particular no conditional small-field
probability at a prescribed exterior has been used.

## 5. Integrating the original Haar derivatives

The full gauge weight is smooth, with all derivatives zero
at the collar boundary. The admitted support lies inside an
open Wilson gap neighborhood. The shifted logarithm is smooth
there. We may use a smooth extension cut off inside that
neighborhood. The product-rule identity for the Lipschitz
velocity follows by integration in each one-link group,
or by weak differentiation in charts. On the positive
gauge locus it gives
$$
 \beta\mathbb E_{\nu_p}\mathcal V E_{\rm tot}=
  \mathbb E_{\nu_p}\left[
   \operatorname{div}\mathcal V+
   \mathcal V\log\prod_{f\ {\rm faces}} w(U_f)+p\mathcal V W\right].
                                                                    \tag{8}
$$
Only the collar on faces incident to nonzero velocities is
differentiated, so the log notation here uses the bound (3).

The last term involves the full operator. Variation in the
original links gives $\|\mathcal V A\|\le C q\ell^2$ by
the eight-hop row and column bounds and the Riesz formula
on the uniform Wilson gap. Thus, by cyclicity,
$$
 |\mathcal V W|
  =\tfrac12|\operatorname{Re}\operatorname{Tr}G_t\mathcal V A|
                \le C q\ell^2\operatorname{Tr}|G_t|.
$$
Use the event of vertical trace §1 with $B=1$. The count
$C V(h^4+q^4)$ through each height $h$, summed over the
band through $t$ and successive dyadic bands above it, gives
$\operatorname{Tr}|G_t|\le C V(1+q^4/t)\le C'V$ there.
Else use $12V/t$. For this exceptional event $\mathcal E$ of
pure probability at most $e^{-V q_0^2}$, $q_0=\ell^2/\sqrt\beta$,
apply (5) to $Y=Vq_0^2\mathbf1_{\mathcal E}$. It follows that
$$
 \frac1\beta\mathbb E_{\nu_p}|\mathcal V W|
 \le C V q\ell^2/\beta+
              C\frac{q\ell^2}{\beta t q_0^2}(\mathcal H_p+\log2).
                                                                    \tag{9}
$$
The entropy coefficient satisfies
$q\ell^2/(\beta t q_0^2)=H/\sqrt\beta\to0$.

Combine (3), (4), (7), (8), (9), including the omitted
$(1-\theta_Q)W_\phi$ by local quadratic (1).
Each of
$$
 q^3\ell^2,\qquad q^2\ell^2/H^2,\qquad q\ell^3/\beta
$$
is at most $C\ell^{30}/\beta^{3/2}\le C s$.
Let $\phi_Q$ denote the translate of the bump in cube $Q$.
Every tiling therefore satisfies, uniformly in its translation,
$$
 \left|\mathbb E_{\nu_p}\sum_{Q\ {\rm cubes}} W_{\phi_Q}
       -\frac{V S_\phi}{H^4\beta} a_N(m,t)\right|
       \le C_P V s+
 C_P(\ell^{-37}+\ell^2/\beta+H/\sqrt\beta)\mathcal H_p .
$$
Here $Vs\to\infty$ absorbs the last constant in (9).
Average over all $H^4$ translations modulo the cube grid.
Each site then has mean weight $S_\phi/H^4$, bounded below
by a fixed positive number. Hence for a deterministic
$\epsilon_\beta\to0$,
$$
 |\Lambda'(p)-Va_N(m,t)/\beta|
             \le C_P V s+\epsilon_\beta\mathcal H_p.                \tag{10}
$$
Convexity at zero gives
$0\le\mathcal H_p\le p(\Lambda'(p)-\Lambda'(0))$ for either
sign of $p$. Since $\mathcal H_0=0$, (10) at $p$ and zero
bounds the right hand side by
$P(2 C_P V s+\epsilon_\beta\mathcal H_p)$.
For large $\beta$ absorb the last term. Thus (10) holds with
just $C'_P V s$ on the right. The entropy used for the
discarded cubes is now controlled in the same calculation.

## 6. Identifying the center at zero height

Use the exact grids and the two Riesz vertices in
[overlap pressure (1)–(6)](../joint65_20261211/overlap_pressure_integral_dec12.md).
In the notation of that calculation only, $p$ is a thermal
momentum, $q$ a nonzero periodic momentum, and $p'=p+q$.
The coefficient $a_N(m,t)$ is even in height since the
underlying log is even. Its second height derivative is
bounded uniformly through zero. Indeed, differentiating an
inverse $j$ times gives cost $C_j|p|^{-1-j}$ for $0\le j\le2$.
The vertices are bounded by the fixed contour. Thus the
absolute majorant for the differentiated summand is
$$
 C |q|^{-2}\left(|p|^{-3}
     +|p|^{-3}|p'|^{-1}+|p|^{-1}|p'|^{-3}\right),
$$
using $2|p|^{-2}|p'|^{-2}\le |p|^{-3}|p'|^{-1}+|p|^{-1}|p'|^{-3}$.
For fixed $p$ the normalized sum of $|q|^{-2}|p+q|^{-1}$
is bounded by Hölder at $3/2,3$ and the two third inverse
moments of the periodic grid without zero and the full
thermal grid. Sum the remaining $|p|^{-3}$, or first
change variables to $p'$ for the reversed term. The third
inverse moments are uniformly finite by the four-dimensional
counts, including at the lowest nonzero frequency.

Here are the finite-grid details including the grid error at
zero height. The free thermal distance to zero is at least
$\pi/N$. On the nonzero periodic grid it is at least $2\pi/N$.
In a ball of radius $r$ at zero the number of samples is
bounded by $(1+Nr/\pi)^4$ and is zero below the corresponding
minimum. Thus the normalized mass of that ball is at most
$Cr^4$ in both cases. In particular its inverse third moment
is at most $C r$ by summing shells of radii $2^{-j}r$.
The bounds also hold for the corresponding integrals. The
first vertex and both parts of the second vertex in
[overlap pressure (3)](../joint65_20261211/overlap_pressure_integral_dec12.md)
are uniformly bounded with their first momentum derivatives
because every Wilson contour factor is uniformly separated
from its spectrum and the hopping derivatives are bounded.
For the Riemann comparison at zero the absolute integrand
is bounded by
$C|q|^{-2}(|p|^{-1}+|p|^{-1}|p'|^{-1})$.
Cut out the three regions where one distance is below
$2\delta$, $\delta=N^{-1/20}$. The $q$ region costs
$C\delta^2$ by its second inverse moment on the ball and
Cauchy–Schwarz in $p$. For fixed $q$ the $p$ region costs,
before $|q|^{-2}$, at most $C\delta$ by Cauchy–Schwarz,
since the truncated second inverse moment is at most
$C\delta^2$. The $p'$ region has the same bound by translation.
These estimates apply to both sums and integrals, as the
thermal grid is permuted by the periodic shift. Use linear
ramps between $\delta$ and $2\delta$. The cut integrand
has Lipschitz constant at most $C\delta^{-5}$ by one inverse
derivative or one ramp derivative. Take zero as the periodic
zero-cell sample of this cut function. The thermal shift stays
in the cell comparison. Integrating the pointwise error
over each product cell and summing gives $C N^{-1}\delta^{-5}$.
Consequently
$$
 |a_N(m,t)-a(m)|\le C(t^2+N^{-1/20})
$$
by Taylor at zero and the cited zero-height Riemann estimate.
Dividing by $\beta$ gives at most $C s$. This proves the first
bound in (1), and integration from zero gives the second.

[Exact checks](check_overlap_pressure_variation_dec19.py) test
the frame derivative, gauge weight sign, entropy bound and
scale comparisons. They do not numerically integrate the
interacting pressure.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
