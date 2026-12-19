# Quantitative shortening and the last relation on a closed sheet

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **287c3079a6ded46bd4c71e432f8da23c6c810fdc**.

Use the angular distances, cosine margins, and tree elimination of
[the constrained sheet calculation](overlap_collar_sheets_dec19.md)
at **03d3e9684cedbfe61f83be66fcc34a174a61ae71**. Throughout,
$\alpha=4\arcsin(1/480)$ and all original face angles are
at most $\alpha$. We first allow equality. A constant in
this note can depend on the fixed bound 377.

## 1. A uniform quadratic gain for 377 steps

For a chain of $m=377$ steps with both endpoints fixed, each
interior vertex can be moved by at most $\epsilon$ so that
all step lengths are at most $\alpha-c\epsilon^2$,
for fixed $c>0$ and $0<\epsilon\le\epsilon_0$.

We verify uniformity on the compact space of such chains.
At a chain with some unsaturated step one can shorten every
saturated step to first order. Indeed each maximal run of
saturated steps has at least one movable end. Starting from
its other end with zero velocity, choose the next velocity
along the step at its arrival vertex to make the length
derivative $-1$. Continue along the run, reversing order if
needed. A slack step separates the vertex lists of successive
runs. These choices therefore do not conflict. Extend the
velocities locally by tangent projection and use vertex
geodesics. On a neighborhood, the indicated derivatives
remain below $-1/2$ and the other lengths have fixed slack.
This gives a linear gain for all sufficiently small budgets,
also when there are no saturated steps.

When all lengths equal $\alpha$ and there is a corner, the
first variation in the sheet calculation §2 decreases the
total length to first order. At a continued great circle,
use its negative second variation (2). Extend the velocities
locally by tangent projection, keeping the endpoints fixed.
For the second variation use either sign of the velocities
so the first derivative of total length is nonpositive.
The second derivative at zero is the same for both signs
and remains strictly negative on a neighborhood. Derivatives
through order three are bounded there since all distances
stay in a compact subinterval of $(0,\pi)$. Thus at time
$u>0$ small the saving $a$ in total length obeys
$$
                          c u^2\le a\le C u .
$$
If the original lengths are $l_j$, redistribute along the
perturbed broken geodesic at spacings $l_j-a/m$. These are
positive and sum to the new length. Each old vertex moves
at most $C_m u$, because the change of each partial sum
of the lengths is bounded by $C_m u$ and the perturbed
vertices already moved at most $C_m u$. The resulting
distances are at most $\alpha-c u^2/m$. Take $u$ a small
fixed multiple of $\epsilon$ and use a finite cover.
By the word bounds of sheet §3 this gives cosine margin
at least $c'\epsilon^2$ on each selected face with angular
link changes at most $\epsilon$.

## 2. A word with two appearances of each variable

Let $Q$ be an ordered word in independent $SU(2)$ variables,
each occurring exactly twice with either exponent $\pm1$,
and no nonidentity constant factors. At a stationary point
of $\operatorname{Tr}Q$ in all its variables,
$$
                           Q\in\{1,-1\}.                             \tag{1}
$$
Here and below a product of no factors is identity. Suppose
instead $Q=\cos t+X\sin t$ for a unit imaginary quaternion
$X$ and $0<t<\pi$. Write $P_j$ for the product through
position $j$, including $P_0=1$, and set $X_j=P_j^{-1}XP_j$.
The last and first axes are equal. Each letter $g$ transports
the next axis back to the preceding one by conjugation,
using $g^{-1}$ for a negative letter.

For the left variation $g\mapsto\exp(uY)g$, a positive
occurrence at position $j$ contributes
$-2\sin t\, X_{j-1}\cdot Y$ to the trace derivative.
A negative occurrence contributes $2\sin t\,X_j\cdot Y$.
These are the two possibilities by cyclicity and the scalar
part of the product of two imaginary quaternions. Hence,
for each variable, at the **start of its positive orientation**
the axes of its two occurrences agree up to sign. At the
terminal endpoints they agree up to the same sign since the
transport is by that same variable.

Identify the two starts and the two ends of each letter on
the word polygon, using the stored orientation on both.
At each resulting vertex the axis line is well defined,
even when some axes have opposite signs. Use a single
frame rotation there taking that line to the span of a
fixed unit imaginary quaternion, which we still denote by
$X$. Change variables by the fixed endpoint frames.
This conjugates the product at its basepoint and is a
diffeomorphism on the whole variable list, so stationarity
persists. Every variable now conjugates $X$ to $X$ or $-X$.
The first type is $\exp(t_g X)$ and the second is
$\exp(t_g X)J$ for a fixed perpendicular unit imaginary
quaternion $J$, since $J X J^{-1}=-X$ and the centralizer
of $X$ is its circle. The full product centralizes $X$,
so the number of $J$ factors counting inverse occurrences
is even. On this family the product is therefore
$$
         Q=\pm\exp\!\left(
                 X\sum_{\substack{g\\\mathrm{word\ variables}}}
                                  n_g t_g\right)
$$
in the chosen frame, with fixed integer coefficients $n_g$.
This follows by moving every $J$ past the exponentials and
using $J^2=-1$. Noncentrality and stationarity under each
$t_g$ force every $n_g=0$, which makes $Q$ central.
This contradiction proves (1). The construction does not
require an orientable polygon gluing.

## 3. At most 376 faces

Consider a connected family of $m\le376$ distinct elementary
faces, joined by common links, with no link belonging to more
than two members. Allow all links on these faces to change.
For a sufficiently small fixed range of budgets $\epsilon>0$
one can gain cosine margin at least $c\epsilon$ on every
member with link changes at most $\epsilon$.

Use a tree joining the faces, as in sheet §3. The other
links are now variables. After solving for the tree pivots,
the terminal matrix $Q$ there is a word in precisely the
remaining link occurrences with signs. In fact delete all
face outputs in the final relation by setting them to
identity. Only the nonpivot links are left, each once per
original appearance. Moving factors to the other side or
inverting whole words preserves these counts. The chain
coordinates are its $m-1$ interior prefixes, with endpoints
$1,Q$, together with the nonpivot link variables. The
forward and inverse changes are smooth products and
inversions on compact groups, with bounded derivatives
for each of the finitely many patterns.

If a link has one appearance, $Q$ has a free endpoint
variation in every direction by changing that link.
If all have two appearances, (1) gives a nonzero derivative
of the distance from $1$ to $Q$ whenever that distance is
in $(0,\pi)$. This follows by differentiating
$\operatorname{Tr}Q=2\cos d(1,Q)$.

Use the saturated-run and corner arguments of §1 whenever
applicable, with endpoint $Q$ held fixed. The only remaining
case is a fully saturated great-circle chain without a corner.
Now $0<m\alpha<\pi$ by sheet (3). Its endpoint has distance
$m\alpha$ from identity. Vary the nonpivot variables to
decrease that distance to first order. The first derivative
of the total chain length with its interior vertices fixed
is the same, since its last velocity is the arrival direction
of the unique minimizing geodesic. Use this variation also
on a neighborhood, redistributing the perturbed length
as in §1. For $m=1$ the same endpoint argument applies
directly. All gains here are linear in the budget. Compactness
of the nonstrict domain, a finite cover and the bounded
derivatives of the inverse coordinate changes prove the
claim. For the cosine margin use $\sin\alpha>0$ at the cap.

Thus arbitrarily long connected families with at most two
incidences per link admit a local quadratic improvement
at each chosen face. In a larger family take a connected
tree of 377 faces containing it and vary only its pivots.
No other face of that family uses a pivot. In a smaller
one use all its links. The price on faces outside the
family still has to be included in the gauge integral.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
