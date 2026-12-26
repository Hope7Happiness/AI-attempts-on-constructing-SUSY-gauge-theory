# Changing the reflection direction after projection to the current multiplet

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E09, E11, E12.2,
E14.2, F01, F03, F04, F06, F09 and F10. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC. Input main
**262baa0898d80e85ebe41daffcd4daa0c3c03bd5** and
[the enlarged energy domain §§1–4](overlap_higher_energy_dec26.md)
**f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128**.
Use the same massless fit, cutoff then volume, and its cited
integration and November inputs. In this note take $e=0$ as
in [boundary §1](overlap_sector_boundary_dec26.md)
**fea349f485004d70d0bd539fff6a6cd4a0f460bd**.

* [Cone (5), (6), Theorems 3–4](overlap_forward_cone_dec26.md)
  **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
  [rotations (1)–(4), (14)–(26)](overlap_rotations_dec26.md)
  **85f13a2f3805d247d5966581607b14f31523f1a6** and
  [rotation review](overlap_rotations_scope_review_dec26.md)
  **c2c8421d53bbfa01af671c2982d9b471f964d28e**.
* [Current limits §§1–3](overlap_charge_limits_dec26.md)
  **1674ccac109997ba31e4f3eac881633488875086** and
  [their review](overlap_charge_limits_scope_review_dec26.md)
  **9dbb6f2ac4baa47b874a22ae33ea6ecc3de14be3**.
* [Both deletion equations, (6)–(7)](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**,
  [current phase §§4–5](overlap_current_phase_dec25.md)
  **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**,
  [physical charges §§2–3](overlap_physical_charges_dec25.md)
  **3748d6370edb846beba2f360eb611057151418b2** and
  [generation §6](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.

Let $W$ be a separated product of compactly smeared higher or
lower fields in the enlarged energy note. The result below
controls a current far from **all** of $W$. It uses the forward
cone and continuous rotations only for the old current multiplet
$\mathfrak M$. The other fields need only their translations,
graded sign rule and reflected forms on the coordinate axes.
No rotation of those fields through a variable angle occurs.

## 1. Two directions

For an oriented unit coordinate vector $a$ write
$\mathcal H^a$ for the enlarged reflection Hilbert space,
$[Y]_a$ for a positive-side word, $\Theta_a$ for reflection
at $x\cdot a=0$ and $H_a,\mathbf P_a$ for the translation
generators. Take the four-space functional or an enlarged
component of Proposition 4 of the energy note with the stated
old properties. Write $P_a$ for the orthogonal projection
onto the closed span $\mathcal H^a_{\mathfrak M}$ of
multiplet words in the half-space. This subspace reduces
the translations, since it is invariant under the self-adjoint
heat semigroup and both signs of the spatial shifts.
The restriction has $H_a\ge|\mathbf P_a|$. For the components
use the intersection for the finitely many orientations.
The restriction has the old rotation covariance in every
orientation by the sector law there. The multiplet space is
also the old space through dimension four by generation (20).

For $X$ in $x\cdot a<0$ and $Y$ in $x\cdot a>0$ put
$$
        \langle P_a[\Theta_aX]_a,P_a[Y]_a\rangle .                    \tag{1}
$$
The scalar product is conjugate linear in its first variable.
Expression (1) is bilinear in the words. For a parallel
separating plane translate both words to take the plane to zero.
The result is independent of this choice by moving the
intervening heat operator through $P_a$, and is independent
of a simultaneous tangential translation.

**Lemma 1.** If two oriented coordinate directions separate
$X$ on the negative side from $Y$ on the positive side,
(1) has the same value in both directions.

**Proof.** The projection fixes the vacuum. With either word
empty, (1) is the ordinary expectation in both directions.
By bilinearity remove scalar terms. For nonempty supports
distinct such directions $a,b$ are perpendicular.
Translate the intersecting planes to the origin. Put
$D=\{x:x\cdot a>0,\ x\cdot b>0\}$. On the two coordinates
$(x\cdot a,x\cdot b)$ write
$$
   R_\theta(t,s)=(t\cos\theta+s\sin\theta,\,-t\sin\theta+s\cos\theta).
$$
Use its continuous spin lift from the identity on the old
multiplet only. The map $V:\mathcal H^b_{\mathfrak M}\to
\mathcal H^a_{\mathfrak M}$ induced by $R_{\pi/2}$ is unitary,
by rotations (4), its reflection intertwining and its inverse.
Choose the sign of the self-adjoint boost generator $K$ of
rotations (26) for this orientation. On old words $Y$ in $D$,
$$
    B[Y]_a=V[Y]_b,\qquad B=e^{-\pi K/2}.                              \tag{2}
$$
Indeed $R_\theta Y$ stays strictly on the positive $a$ side
through the closed interval $[0,\pi/2]$ and slightly beyond
both ends. The local identities (26) compose by subdivision
and spectral calculus. The statement for smeared words follows
either directly from that local construction or by closedness,
integrating the pairs of vectors in the graph.

The span of these $[Y]_a$ is a **core** for $B$. First it is
dense. For any old positive-$a$ word a sufficiently large
translation along $b$ puts it in $D$. Pairing this translate
with any vector gives a function analytic in a strip of the
translation parameter, by a positive $a$ margin and the old
cone. Vanishing for all large translations gives vanishing
at zero. To prove the core assertion take a vector $\psi$ in
the graph domain orthogonal in graph norm to this span.
For $y=[Y]_a$ in the span, $e^{-\theta K}y$ remains in the
span for all sufficiently small real $\theta$. The function
$$
   \langle\psi,e^{-zK}y\rangle+
                  \langle B\psi,e^{-zK}By\rangle
$$
is holomorphic for $|\operatorname{Re}z|$ sufficiently small
by the two margins in (2). It vanishes there by the real
interval. On the imaginary axis this says the finite spectral
measure between $(1+B^2)^{1/2}\psi$ and $(1+B^2)^{1/2}y$
for $K$ is zero. Pairing on each bounded spectral interval
and dividing the measure by $1+e^{-\pi k}$, for spectral
variable $k$, gives $\langle\psi,y\rangle=0$. Density proves
the core assertion.

For an arbitrary $X$ in $-D$ and $Y$ in $D$ write
$$
 x_a=P_a[\Theta_a X]_a,\quad x_b=VP_b[\Theta_b X]_b,\qquad
 y_a=P_a[Y]_a,\quad y_b=VP_b[Y]_b .
$$
If $Y$ is old, its projection does nothing. Thus
$\langle x_b,By_a\rangle=\omega(XY)=\langle x_a,y_a\rangle$.
By the core assertion and self-adjointness, $Bx_b=x_a$.
This holds for arbitrary $X$. If $X$ is old, its projections
do nothing and the $x_b$ run through the same core, since
$R_{\pi/2}\Theta_b$ maps $-D$ onto $D$ with invertible spin
action and reversal. Hence for arbitrary $Y$,
$\langle Bx_b,y_a\rangle=\omega(XY)=\langle x_b,y_b\rangle$
on this core. It follows that $By_a=y_b$. Finally for both
words arbitrary
$$
       \langle x_b,y_b\rangle=\langle x_b,By_a\rangle
                     =\langle Bx_b,y_a\rangle=\langle x_a,y_a\rangle .
                                                                         \tag{3}
$$
The reasoning uses the two separate tests with **one** old
word. No approximation of a higher word by old words in the
enlarged norm has been assumed. $\square$

## 2. Rates seen by the multiplet

Take $X,Y$ supported in $|x|<c$. For $x\cdot a>2c$ denote
(1) for $X,T_xY$ by $G(X,Y;x)$. For $2c<t<x\cdot a$ it equals
$$
 \left\langle P_a[T_{ta/2}\Theta_a X]_a,\,
 e^{-(x\cdot a-t)H_a-\mathrm i x_{\perp a}\cdot\mathbf P_a}
                                    P_a[T_{ta/2}Y]_a\right\rangle .   \tag{4}
$$
Here $x_{\perp a}=x-(x\cdot a)a$. By the old spectral cone
this continues to
$\delta_a(z)=\operatorname{Re}(z\cdot a)-|\operatorname{Im}z_{\perp a}|>2c$,
with a uniform bound on $\delta_a(z)\ge2c+1$. Vary $t$ in (4)
to cover this tube. On intersecting tubes the continuations
agree by Lemma 1, since the intersections are convex and contain
open real sets. If either word is old, (4) is the actual
correlation. In general it is a projected one.

**Proposition 2.** For every direction $a$, all sufficiently large
$r$, and $\mathsf E_0$ the invariant projection on the **old**
space in that direction,
$$
 \begin{aligned}
 \|P_a[T_{ra}W]_a\|&\le C_W r^{-3/2}\sqrt{\log r}
                                           &&(W\ \mathrm{odd}),\\
 \|(1-\mathsf E_0)P_a[T_{ra}W]_a\|&\le C_W r^{-1}
                                           &&(W\ \mathrm{even}).
 \end{aligned}                                                        \tag{5}
$$

**Proof.** On a circle of radius $r$ in a coordinate two-plane,
the largest $\delta_a$ at complex angle $\theta$ is at least
$r e^{-|\operatorname{Im}\theta|}/\sqrt2$ by rotations (3).
For $c'>\sqrt2(2c+1)$ the Fourier coefficients of (4) therefore
satisfy $|g_n(r)|\le C(c'/r)^{|n|}$ by contour shift. This
periodicity concerns the argument $x$ of a single-valued
function, with the two words fixed.

For odd $W$ use $G(x)=G(\Theta_a W,W;x)$. On the two rays
$$
 G(ra)=\|P_a[T_{ra/2}W]_a\|^2,\qquad
 G(-ra)=-\|P_{-a}[T_{-ra/2}W]_{-a}\|^2 .                             \tag{6}
$$
The second sign follows from $\Theta_{-a}\Theta_a W=-W$.
The Laplacian on either expression has its indicated sign,
since the spectral multiplier is $E^2-|\mathbf p|^2\ge0$
on the projected space. For
$m(r)=(G(ra)-G(-ra))/2\ge0$, only odd Fourier orders enter.
Thus $m(r)\le C/r$ and, on each of the three circles through
$a$, the half difference of the angular second derivatives
equals $-m(r)$ with error bounded by $C r^{-3}$. In polar
coordinates this gives
$$
   m''+3m'/r-3m/r^2\ge-Cr^{-5}.
$$
The differential operator on the left takes $r^{-3}$ to zero
and $r^{-3}\log r$ to $-4r^{-5}$. Compare with
$(A+(C/4)\log r)r^{-3}$, first at a fixed large radius by
choosing $A$, then on the whole exterior interval by excluding
a positive interior maximum of the difference. Both functions
tend to zero. This gives the first inequality by (6).

For even $W$ decompose it under the commuting products of two
coordinate reflections as in rotations §3. This is an algebraic
decomposition on the words and uses no invariance of a sector
under a signed permutation. In each character
$\Theta_{e_\mu}W=\chi_\mu\Theta_{e_4}W$, $\chi_\mu=\pm1$,
$\chi_4=1$. Put $G(x)=G(\Theta_{e_4}W,W;x)$ and
$m_\mu=(G(re_\mu)+G(-re_\mu))/2$. Then $\chi_\mu m_\mu$ is
the mean of the two squared projected norms. Its limit is the
mean of the corresponding squared invariant parts by spectral
calculus on the old cone. The Fourier bound gives
$|m_\mu-m_\nu|\le C r^{-2}$, so all $m_\mu$ have one limit
$\ell$. If a sign is negative, opposite signs imply
$|m_\mu|\le Cr^{-2}$ for all $\mu$. If all signs are positive,
the two antipodal angular second derivatives averaged on the
$\mu,\nu$ circle equal $-2(m_\mu-m_\nu)$ up to $C r^{-4}$
by retaining orders $0,\pm2$. These leading terms cancel
in the sum over axes. The nonnegative Laplacians imply for
$S=\sum_{\mu=1}^4 m_\mu$ (sum over axes)
$$
 (r^3S')'\ge-Cr^{-3},\qquad r^3S'\ge-C',\qquad
       0\le S-4\ell\le C'/(2r^2).
$$
Each $m_\mu-\ell$ is then nonnegative. Subtract the invariant
parts and take square roots. This proves (5). $\square$

## 3. No outer current flux

Use $J,\bar J$ with both original spinor indices and the
normalization of physical charges §2. Equivalently retain its
fixed $a>0$ and keep that factor in the charge algebra. The
line and phase are the ones selected on the original fit.
For high spectators conservation is already [both deletions
(7)](overlap_composite_contacts_dec25.md). The unit vectors of
that proof are those of the original current construction,
independent of the spectator. Their limiting line is fixed by
the old nonzero test of current phase §4. Multiplication by the
same finite normalization, including the cutoff normalization
converging in physical charges §2, preserves the identity by
collisions (13),(16). In the components use sectors (e) from
the enlarged energy note with the exterior of $\operatorname{supp}f$
for the insertion $J_\mu(\partial_\mu f)$. Centering (1)
there only expands the spectators into subwords.

**Theorem 3.** If $W$ is a separated word of the enlarged family,
$|x|$ sufficiently large and $W=E_1E_2$, then
$$
 \begin{aligned}
 |\omega(E_1J_{\mu\alpha}(x)E_2)|
       &\le C_W |x|^{-4}\sqrt{\log|x|},\\
 \omega\big(J_{\mu\alpha}(\partial_\mu f)\,W\big)&=0
        \quad(f\in C_c^\infty,\ f=1\text{ near all of } W).
 \end{aligned}                                                       \tag{7}
$$
Both statements hold with $\bar J$. The first also holds with
$|\mathbf x|$ in place of $|x|$ for the continuation in $x_4$
to $|\operatorname{Im}x_4|\le|\mathbf x|/8$ at large spatial
distance.

**Proof.** If $W$ is even both quantities vanish by parity.
Otherwise move the odd current to the end with the sign of $E_2$.
Choose $x\cdot a=s\ge |x|/2$. Place the reflecting plane at
$s/2$. The current on the vacuum belongs to the old space, so
in (4) with $t=s$ on real points by strong continuity of
the heat semigroup the other vector can be projected. A point-current vector on that side is legitimate
by norm convergence of its mollifiers in the old space.
By current limits Lemma 2 its norm is at most $C s^{-5/2}$.
The other vector costs $C_Ws^{-3/2}\sqrt{\log s}$ by (5) on
$\Theta_aW$. For the continuation take a spatial $a$ with
$s\ge|\mathbf x|/\sqrt3$. Keep a heat factor of length $s/4$
on the current and use the cone on that factor only.
The old current estimate holds in the stated components by
the sector proof of current limits Theorem 3. This proves the
first bound and the continuation, without analyticity of $W$.

For the second statement take $f_R(x)=\eta(x/R)$ with $\eta$
one on the unit ball and zero outside the ball of radius two.
The integrated bound is $C_W R^4 R^{-1} R^{-4}\sqrt{\log R}$.
Conservation on the difference $f-f_R$ applies because the
difference vanishes on a neighborhood of all supports. The
left side is independent of sufficiently large $R$. Sending
$R$ to infinity gives zero. $\square$

## 4. The four charges on the enlarged word domain

Write $\mathcal D_0$ for the span of the enlarged word classes
above the plane $x_4=0$. For such a word $E$ choose a smooth
compactly supported $f$ in $x_4>0$ equal to one near its
supports. Write $\mathsf q_\alpha E=J_{\mu\alpha}(\partial_\mu f)E$
and $\bar{\mathsf q}_{\dot\alpha}E=\bar J_{\mu\dot\alpha}
(\partial_\mu f)E$ in separated pairings with the other
supports outside $f$. Use $f$ real. The derivative supports
are separated from every mark. The current is a finite
combination of the original marks. Here the convention for
a repeated spacetime component in the divergence is the
Euclidean metric sum of current limits §3.

**Theorem 4.** On $\mathcal D_0\subset\mathcal H^{e_4}$ the
assignments
$$
 \begin{aligned}
       Q_\alpha[E]&=[\mathsf q_\alpha E],\qquad
       \overline Q_{\dot\alpha}[E]=[\bar{\mathsf q}_{\dot\alpha}E],\\
       Q_\alpha^\dagger
           &=-\sum_{\substack{\dot\beta=1,2\\\mathrm{Weyl\ components}}}
                    \mathsf S_{\alpha\dot\beta}\,\overline Q_{\dot\beta}
               \ \subset Q_\alpha^*,\qquad \mathsf S=\mathsf C\gamma_4
 \end{aligned}                                                       \tag{8}
$$
give densely defined closable operators preserving this domain,
annihilating the vacuum and commuting there with the heat and
spatial shifts. The reverse adjoint inclusion with the opposite
chirality also holds in the corresponding reflected coordinates.
All ordered finite charge products are defined on this domain.
On the old subspace the closures restrict to the old closed
charges. For the localized operators of current limits (2),
$\Psi',\Psi\in\mathcal D_0$, and $R\ge R_0(1+\tau+|s|)$,
$$
 \left|\left\langle\Psi',
    \big(e^{\mathrm iHs} Q_\alpha(R,\tau)e^{-\mathrm iHs}
                             -Q_\alpha\big)\Psi\right\rangle\right|
     \le C_{\Psi',\Psi} R^{-1}\sqrt{\log R} .                         \tag{9}
$$
The fixed spatial profile equals one on a ball about zero, and
the fixed smooth compact time profile has integral one. The
same estimate holds for the opposite chirality and the
restricted adjoint rows.

**Proof.** Independence of $f$ tested by any reflected word
follows by conservation. For products with disjoint supports
take disjoint cutoffs around the factors. By moving each odd
current to its factor the sum is the graded derivation of
cone (2), represented by separated words with one extra mark.
For $E,F$ above the plane use (7) with $W=(\Theta E)F$ and
the sum of a lower and an upper cutoff. By the reversal of
the order and current reflection (21) of the energy note,
the lower term is given by cone (6), which uses no identity
for the transformation of $E$ under a continuous rotation.
For homogeneous $E$ this gives
$$
 0=(-1)^{|E|}\left(
  \left\langle\left[
   \sum_{\substack{\dot\beta=1,2\\\mathrm{Weyl\ components}}}
          \mathsf S_{\alpha\dot\beta}\bar{\mathsf q}_{\dot\beta}E
                        \right],[F]\right\rangle
        +\langle[E],[\mathsf q_\alpha F]\rangle\right).
$$
If $[F]=0$, the second term vanishes for all $E$. Choose
$E=\mathsf q_\alpha F$ using a fixed cutoff. This proves
descent through the null space, including linear combinations.
Repeat for the conjugate row. This is (8) and proves closability.
The empty word admits zero cutoff, and shifting the chosen
cutoffs gives commutation with the stated shifts. The closed
graphs are invariant under applying either shift to both entries.

The old positive-half words through four form a graph core for
the old charges by cone Theorem 3 and generation Theorem 4.
On them (8) is exactly generation (24), with output in the
old subspace. The same holds for the old restricted adjoints.
For any enlarged domain vector $v$, testing (8) on that old
adjoint core proves
$$
   P_{e_4}v\in D(Q_\alpha^{\rm old}),\qquad
        Q_\alpha^{\rm old}P_{e_4}v=P_{e_4}Q_\alpha v .                 \tag{10}
$$
Here the old adjoint of a component is the reflected combination
on the old core with its closure, as in cone Theorem 3.
Pass (10) to graph limits. Conversely the old graph closure
is contained in the enlarged one by graph approximation on
the old core. This proves the stated restriction and reduction.

For (9), write $\Psi'=[E']$, $\Psi=[E]$ with a common positive
time margin $2\kappa$. The higher energy estimates (11) apply
to the current between these words. In particular the function
$q_R(\sigma)=\langle\Psi',J_{4\alpha}(\sigma,\chi_R)\Psi\rangle$
of current limits (1),(10) is holomorphic in
$|\operatorname{Re}\sigma|<2\kappa$, with
$\chi_R(\mathbf x)=\chi(\mathbf x/R)$. Conservation between
the two words at real $\sigma$, then analytic continuation,
gives its derivative as the spatial current paired with the
gradient of $\chi_R$. By (7) on that shell
$$
 |\partial_\sigma q_R(\sigma)|
     \le C R^{-2}\sqrt{\log R}\qquad
 (|\operatorname{Re}\sigma|\le\kappa,\,
                 |\operatorname{Im}\sigma|\le c_\chi R).
$$
Use $f(x)=f_1(x_4)\chi_R(\mathbf x)$ in the pairing of (8),
with $f_1$ rising from zero to one in $(0,\kappa)$ and falling
from one to zero in $(R,2R)$ at derivative cost $C/R$.
The rise gives $q_R(0)$ with error $C R^{-2}\sqrt{\log R}$.
The other terms cost $C R^{-1}\sqrt{\log R}$ by (7) over
a region of volume at most $C R^4$. Finally move to
$\sigma=-\mathrm i(t+s)$ and integrate the normalized time
profile, taking $R_0$ large enough for its support. The
derivative bound proves (9). $\square$

The equality in (9) is a matrix element limit. The statement
about the restricted adjoints in (8) is an inclusion on the
enlarged domain, not mutual maximal adjointness. No
anticommutator on the orthogonal complement of the multiplet
has been used or determined by (10).

## 5. The stress tensor at infinity

For the old symmetric tensor $\Theta_{\mu\nu}$ the same
argument gives for any enlarged $W$ and each Euclidean
translation or rotation Killing field $\xi$, with $f_R$
a radial cutoff as in (7),
$$
 \lim_{R\to\infty}
    \int \partial_\mu f_R(x)\,\xi_\nu(x)\,
                   \omega(\Theta_{\mu\nu}(x)W)\,d^4x=0 .             \tag{11}
$$
Coordinate component sums here use the Euclidean metric.
For odd $W$ the expectation is zero. For even $W$ use rotations
Lemma 3 on the old space. Its current vector is orthogonal to
the invariant subspace. The positive-mass part has norm
$\epsilon(t)t^{-3}$ with $\epsilon(t)\to0$. The zero-mass
part is two derivatives of a vector of norm at most $C/t$.
On $x\cdot a>|x|/4$ project $\Theta_a W$ as in (4). By (5)
the mixed expectation is the sum of a term bounded by
$\epsilon'(R) R^{-4}$ on $R\le|x|\le 2R$ and the Hessian of a
function $P^a$ with $|\partial^j P^a|\le C_j R^{-2-j}$.
Use a fixed plane locally to differentiate, as in rotations
(22). For a translation this already gives $C/R$. For a
rotation use rotations (23)–(24). On overlaps the two Hessians
differ only by the small terms, because the unprojected current
is old and the mixed expectation is the same. Integration to
infinity along rays bounds the difference of the gradients
by $C\sup_{s\ge R}\epsilon'(s)R^{-3}$ and the difference of
potentials by $C\sup_{s\ge R}\epsilon'(s)R^{-2}$. For radial
$f_R$ the Hessian flux is the divergence in rotations (24).
A homogeneous partition on these cones has derivatives bounded
by $C/R$ on the shell, summing to zero. Subtract one potential
at each point after integration by parts. The remaining bound
is $C\sup_{s\ge R}\epsilon'(s)$, proving (11). This argument
is for the full four-space functional, and in a component uses
the same old stress estimates there.

Equation (11) concerns only the outer surface. Identifying a
surface around **one** higher insertion as its translation or
rotation requires a local identity. Neither (11) nor (8) supplies
the forward cone on the complement, or a mass gap. This note
changes no grade.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
