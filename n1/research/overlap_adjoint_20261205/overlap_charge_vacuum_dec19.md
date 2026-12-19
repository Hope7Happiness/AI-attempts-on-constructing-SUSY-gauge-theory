# Comparing a charged thermal cluster directly with the neutral vacuum

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the [fixed cluster (1)](overlap_cluster_opening_dec19.md),
the [charge template](overlap_charge_template_dec19.md) at
**c4cd340f0ab828e829b77c364d64798d3c8e83ef** and
[the count of neutral images](overlap_charge_multiplicity_dec19.md)
at **05d517c9f235280c743d980f2d556214b299e2af**.
Keep the same unmodified vacuum $Z_0$, thermal seam, and one
power of the gauge measure. Take $\beta=3\log N/\pi^2$ as in
[the neutral-patch bound](overlap_neutral_patches_dec16.md).
No coupling matching is inferred from this choice.

## 1. Claim

In a sector of signed index $\nu$ with $|\nu|=2h=4k$, $k\ge1$,
keep $q,k$ fixed. There are $q$ low quaternionic lines in
the smaller chirality and $q+h$ in the larger. Use the event
$\mathcal E$ in (1) of the cluster opening with its fixed
spectral gap, deficit, trace and co-presence conditions.
Impose one further spatial test. For **each** quaternionic
two-plane in the larger low chirality, at least $\epsilon V$
sites $z$ have
$$
            \sigma_{\min}\big(\sqrt V\,P_z|_{\rm plane}\big)
                          \ge\epsilon .                               \tag{1}
$$
Here $P_z$ evaluates the spin-color coordinates at the site.
This asks for two independent values at common sites, a
stronger requirement than separate nonvanishing of each
column. Let $\mathcal C$ be this restricted event.
For some fixed $\delta>0$ and all sufficiently large $N$,
$$
 \boxed{\displaystyle
     \int_{\mathcal C}p_{\rm hard}
        \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
               (\sigma_j^2+V^{-2})\,d\mu_\beta
                \le C N^{(10-\delta)k} Z_0 .}                         \tag{2}
$$
This includes $q=0$, exact accidental zeros and arbitrarily
small internal spacings. In particular the denominator is now
the massless neutral integral, even on the sector where the
vacuum integrand is zero everywhere. We prove the bound also
on every fixed relaxation of these tests with separated
spectral margins and positive lower thresholds.

## 2. Many suitable joint placements

Choose a template with opposite index, action strictly below
$A_*<2\pi^2$, and the finite list of allowed color rotations
in §5 of the template proof. Work in orthonormal quaternionic
coordinates on the two incoming low spaces. Let $\mathcal L$
be any quaternionic $h$-plane of **exact** zeros in the
larger chirality, available by the index even when there are
extra pairs. We will place $k$ templates and, for $q>0$, an
additional fixed number $d$ of two-link marks.

For clarity, the local tests of §1 of the neutral-image count
can be imposed on a positive fraction of sites of each required
type. The average in (1) of that count is bounded by the trace
bound, $\operatorname{rank}P=4q+2h$ and summability of the
sixth power in four dimensions. Use a fixed high threshold to
discard fewer than $\epsilon V/4$ sites. The clean boxes of
[the real openings §3](overlap_quartet_masks_dec19.md) discard
another $o(V)$ sites. In local rooted frames the links at fixed
offsets tend to identity uniformly, since each fixed path in
the box reduces to finitely many faces whose chords are at
most $\beta^{-1/8}$. For every selected sequence of centers
one can pass to a subsequence on which the evaluations
$\sqrt V P_z|_P$ converge. At all fixed offsets the limits
are the same constant columns, by the weighted free-solution
argument of [the cluster opening §2](overlap_cluster_opening_dec19.md).
Use these frames also to formulate the following placement rule
at finite $N$.

At a center let $C_z$ denote this rescaled evaluation in the
local frame. Let $M_z$ take four orthonormal complex columns
of the infinite template kernel to their site sums in (2) of
the template proof, expressed in its chosen rotated frame.
The following block of rows acts in the larger low space:
$$
                            M_z^* C_z .
$$
Its quaternionic row count is two. The orthonormal template
coordinates can be fixed once in a paired basis. To place
the first charge, take any two-plane in $\mathcal L$. By
(1) and the preceding discards there are at least $cV$ centers
where $C_z$ on that plane has least singular value at least
$\epsilon$. By the color-rotation result a choice from the
finite list makes the block have a fixed lower bound on this
plane. Its rank on $\mathcal L$ is then two. At the next
placement take a two-plane in the common remaining kernel in
$\mathcal L$. Continue $k$ times. The stack of these blocks
on $\mathcal L$ is square with a uniform inverse bound. In
the successive chosen orthonormal pairs it is block triangular
with bounded entries and diagonal blocks uniformly invertible.
Equivalently, if $U$ has as columns the blocks $C_z^*M_z$
of the $k$ charge marks in the full low coordinates, then
$$
              U^*|_{\mathcal L}\ \text{is uniformly invertible}.       \tag{3}
$$
All columns of $U$ have larger chirality.

For the additional marks use the finite pair net of §§2–4
of the cluster opening. In each net direction at least $cV$
choices for its two-link mark have the uniform mixed
derivative bound there, after imposing the local conditions
above. Indeed the pointed-limit proof there uses precisely
the polynomial bound and clean boxes just imposed. All mark
counts are fixed. The number of ordered tuples before distance
and cross-inverse tests is at least $c' V^{k+d}$. The excluded
number is bounded by $C N^{-2} V^{k+d}$ as in (3)–(4) of the
cluster opening. In detail the sum over ordered center pairs
of squared weighted hard transition norms is at most $CV$,
and balls of radius $N^{1/2}$ contain at most $C N^2$ sites.
The union bound over the fixed list of pairs of marks proves
the assertion. Each remaining tuple can use its own admissible
rotations. Only the finite list of choices is summed below.

## 3. The determinant on the incoming low space and the marked sites

Apply the charge multiplications and the small real two-link
multiplications of raw coordinates $t$ at the additional
marks. Their cube may be **any sufficiently small fixed cube**
about zero. In this section the multiplications are in the
local frames above, also allowing frame errors tending to zero
on the finite supports. Write
$$
      D'=D+B H B^*,\qquad K=1+B^*D_h^{-1}B H
$$
as in (2)–(3) of the neutral-image count. On the incoming
low space put $D_P=PDP|_P$ and
$$
   R_N=(1+V^2D_P^*D_P)^{-1/2},\qquad
   T_N=V D_P R_N,\qquad L_N=\sqrt V\, B^*|_P .
$$
Form the complex matrix on that space and the marked copies
$$
             \mathcal M_N(t)=
              \begin{pmatrix}
                   T_N&-L_N^* H\\
                   L_N R_N& K
              \end{pmatrix} .
$$
It has the exact determinant identity
$$
    p_0(D')=p_{\rm hard}\, V^{-h}
       \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
            (\sigma_j^2+V^{-2})\,
                       |\det_{\mathbb C}\mathcal M_N(t)|^{1/2}.        \tag{4}
$$
Indeed start with the bordered matrix with rows
$(D,-BH)$ and $(B^*,1)$. Eliminating the identity gives $D'$.
Eliminating the incoming hard block instead gives rows
$(D_P,-P B H)$ and $(B^*|_P,K)$ on the remaining spaces.
Multiply on both low sides by $\sqrt V$ and on the right
low side by $R_N$. Thus
$$
 \det\mathcal M_N= V^{4q+2h}\det R_N\,
                          \det D'/\det(D|_{1-P}) .
$$
Each paired singular value occurs four times in $D_P$ and each
forced zero gives a unit factor in $R_N$. Taking square roots
of determinant moduli proves (4). No inverse of $D'$ or $K$
is used.

We show that the mean of $|\det\mathcal M_N|^{1/2}$ on this
real cube is bounded **below** by a fixed positive constant.
At $q=0$ there are no small marks and this is a pointwise
lower bound. Pass to a subsequence in all finite-dimensional
frames, placements in local coordinates, the spaces
$\mathcal L$ and the bounded matrices $R_N,T_N$. Denote their
two matrix limits by $R,T$. They satisfy
$$
  T^*=-T,\qquad T\gamma=-\gamma T,\qquad
  R\gamma=\gamma R,\qquad TR=RT,\qquad T^*T+R^2=1 .                   \tag{5}
$$
In fact $R_N$ is a function of the incoming normal squared
modulus, and the norm of the real part of $T_N$ is bounded by
$\max_j V\sigma_j^2/(1+V^2\sigma_j^2)^{1/2}\le s_0/(2N)$
when $q>0$. Use $D_P^*=\gamma D_P\gamma$ and the circle
identity. Also $T\mathcal L=0$, $R|_{\mathcal L}=1$ and (3)
holds in the limit.

By (1) of the neutral-image count $L_N$ converges on its fixed
number of columns to the direct sum of $B_z C_z$ in the
translated copies, where $C_z$ now means the limiting constant
column extended to all sites before weighting. Formula (3)
there gives convergence of the lower right block in trace
norm of differences from identity. It gives convergence of
the upper right row as well by convergence of $H$ and the
finite low rank. This holds pointwise for every real $t$ on
the same subsequence, by the local Wilson resolvent argument
with the prescribed $t$. Denote the limiting operator by
$\mathcal M(t)$. Its determinant is the Fredholm determinant
of identity plus trace class. We use continuity in trace norm
and nonvanishing exactly at invertibility. Equivalently
one may split off a sufficiently large finite block, use a
convergent logarithm on the small tail and the ordinary
determinant of the finite Schur complement. All determinant
moduli are bounded on the cube by the uniform trace norm
estimates.

## 4. The zero-energy equation of one limiting mark

We compute the elimination even when the mark is itself
singular. In this paragraph use $E=B H B$ for its
infinite-lattice change with a single weight $B$, and
$K=1+B G_f B H$. For a constant column $c$, solve
$$
            K x=Bc,\qquad f=c-G_f g,\qquad g=B H x .
$$
Then $x=Bf$, $g=E f$, and $(D_f+E)f=0$. Solvability is
automatic on a small mark. On a charge mark it is equivalent
to $c$ being orthogonal to the two quaternionic columns of
$M_z$. Indeed by §1 of the template proof, test $Bc$ against
$H^*Bv$ for $v$ in the kernel of $D_f+E$. Its pairing is
the pairing of $c$ against the site sum of $E^*v$. That sum
is the negative of the site sum of $Ev$ by chiral Hermiticity
and the opposite chirality of (2) there. The Fredholm range
is closed. The freedom in the site sum of $g$ is exactly
the range of $M_z$, also by (3) there.

On the allowable constants, define $S$ by taking the site sum
of $g$ and projecting onto this allowable space. It is
well defined, quaternionic linear, skew adjoint and chiral odd.
To prove the last two assertions take solutions for $c_1,c_2$.
Use the difference of the two circle relations,
$$
       E+E^*=2(D_f^*E+E^*D_f+E^*E),
$$
between $f_1,f_2$ and substitute $D_f f_i=-g_i$.
This gives
$$
    \langle f_1,g_2\rangle+\langle g_1,f_2\rangle
                                   =-2\langle g_1,g_2\rangle .
$$
Here and below a constant paired with a localized column
means its inner product with the column's site sum.
All bracketed expressions converge absolutely by exponential
localization and the cubic free kernel. Since
$G_f+G_f^*=2$ between localized columns, replacing $f_i$
by $c_i-G_fg_i$ gives $S+S^*=0$. The identity
$E^*\gamma=\gamma E$ gives
$\langle f_1,\gamma g_2\rangle=\langle g_1,\gamma f_2\rangle$.
The correction terms cancel by $G_f^*\gamma=\gamma G_f$.
The allowable space is chiral invariant. Thus
$S^*\gamma=\gamma S$, proving chiral oddness.

Write $\Pi$ for orthogonal projection onto $\ker U^*$ in the
limiting low space. Apply these single-mark operators to
$C_z$ on this subspace, then apply $C_z^*$ and project back
by $\Pi$. Their sum $\Phi(t)$ on $\ker U^*$ is skew adjoint,
chiral odd and real analytic in the small marks. Each small
mark contributes independently in this limit. Its unmapped
constant response is the site-summed
$$
                E-E G_f E+E G_f E G_f E-\cdots
$$
by the Neumann expansion. Thus its mixed two-link derivative
between $C_z u,C_z w$ is exactly the limiting mixed derivative
of the cluster opening. In detail the free double-sided
Wilson derivative and the two ordered terms use just the
unperturbed limiting columns and $G_f$, as in
[the separated insertion (2)–(4)](separated_link_quadratic_vertex.md).
These are precisely the limits of $V$ times the finite
Schur derivatives by the local bounds (1) of the neutral-image
count. The single-mark first three derivatives are bounded
uniformly on a fixed box independently of the number of
net elements. The net construction of §4 of the cluster
opening now gives a real point in that box with an open
neighborhood where for **each** choice of a smaller-chirality
unit $u$ and larger-chirality unit $w\in\ker U^*$, some
raw derivative has
$$
                         \|w^*(\partial\Phi)u\|_{\mathbb H}>c>0 .       \tag{6}
$$
Indeed the smaller plane lies in $\ker U^*$ and the outer
projections have no effect on these tested entries. First
take a fixed small displacement in the second axis, choosing
its sign separately for each assigned pair. The two possible
first derivatives differ in tested norm of their difference
by at least $2ac-Ca^2$ for displacement length $a$. Then
take the net mesh small compared with the resulting lower
bound divided by the single-mark first derivative bound.
The derivative uses only that mark. The point can lie beyond
the eventual real integration cube. All marks have a common
connected analytic product domain through zero and that point.

## 5. Invertibility of the bordered limit

The lower row of $\mathcal M(t)$ on an input with low
part $v$ is solvable in the marked variables precisely when
$U^*Rv=0$ by §4. Its particular solution is the negative
of those in §4 with constants $C_z Rv$. The freedom from its
homogeneous solutions in the first row is exactly $U y$,
with $y$ in the quaternionic $h$-space. The map of that
freedom is injective by (3). Thus the kernel equations reduce
exactly to
$$
              U^* Rv=0,\qquad
                     \Pi Tv+\Phi(t)Rv=0 .                             \tag{7}
$$
For $q=0$ the first condition already forces $v=0$ by (3)
and $R=1$.

For $q>0$ take the smaller-to-larger map
$$
                 A(t)=\Pi T|_{\rm smaller}
                           +\Phi(t) R|_{\rm smaller}.
$$
Its codomain is the larger part of $\ker U^*$, of the same
quaternionic dimension $q$ as its domain. If it were singular
throughout the open set in (6), take a point of maximum rank
there. At a locally constant rank point, for every right and
left unit kernel pair $v,w$ we have $w^*(\partial A)v=0$
by differentiating a local kernel section as in §4 of the
cluster opening. But $Rv\ne0$. Otherwise $Tv$ belongs to
the range of $U$ while it is orthogonal to $\mathcal L$
by (5). Equation (3) then implies $Tv=0$, contrary to (5).
Now (6) with $Rv/\|Rv\|$ contradicts the derivative identity.

At an invertible point for $A$, a larger-chirality solution
$v$ to (7) gives $Rv\in\ker U^*$ and
$$
         A^* Rv= -T Rv-R\Phi(t)Rv
                = -R\big(Tv+\Phi(t)Rv\big)=0 .
$$
Here the output of $T$ on that input has smaller chirality
and $\Pi$ there is identity. The equality uses commutation of
$R,T$, with no commutation of $R,\Pi$ assumed. Thus $Rv=0$,
then $Tv=0$, so $v=0$. The two chiral parts of (7) separate.
Consequently $\mathcal M(t)$ is injective and hence invertible
by Fredholm index zero. The real analytic determinant of $A$
in complex coordinates cannot vanish throughout any smaller
open cube about zero. This proves invertibility of the bordered
limit on a nonempty open subset of each such cube.

If the claimed mean in §3 had no uniform positive lower bound,
take a sequence on which it tends to zero. The subsequence
construction in §3 and Fatou's lemma contradict the positive
integral of the limiting determinant modulus to power one half.
This completes the lower bound in (4), uniformly through all
incoming paired zeros. The argument also applies when the
local finite frames differ by quantities tending to zero
uniformly on the supports.

## 6. Integrate in the original link coordinates

For each fixed tuple, sum over the finitely many rotations of
the templates, integrate $t$ uniformly on a fixed cube about
zero, and use independent Haar site frames at the finitely
many marked endpoints. At fixed frames and $t$ the change is
a product of prescribed left multiplications on links, hence
injective and preserving product Haar. More explicitly, if
one changes site frames to apply the multiplication and
changes back, the multiplier at an oriented edge is
conjugated by the site rotation at its initial endpoint.
For each incoming tuple require those site frames within
$\beta^{-1}$ of the rooted ones used above at these endpoints.
Their Haar probability is at least $c\beta^{-C}$ uniformly.
The one choice of frames on a shared vertex is the same on
all its incident marked links. The uniform estimate of §5
holds on these sets. No field-dependent gauge fixing is used
as a change of integration variables.

Choose the actual cube small enough that the total additional
Wilson action at the $d$ small marks and the errors at the
$k$ charge marks fit inside the strictly positive slack to
$k A_*$. This is possible by fixing the templates first,
since $k,d$ are fixed and the incoming plaquettes on the
finitely many supports converge to identity. The affected
collar ratios have fixed positive lower bounds. If $w$
denotes the original gauge density, this gives
$$
                       w(U')\ge c e^{-k\beta A_*} w(U_{\rm in})
$$
where $U'$ denotes the neutral gauge field and $U_{\rm in}$
the incoming charged field. In this display the gauge field
is distinguished from the column matrix $U$ in (3).

For each tuple, rotation list and site frames use the indicator
of the qualifying incoming choices, including the frame
tolerance. These choices can be taken measurable by the
finite-dimensional frame and axis tests and projection to
the completed Haar space. Equivalently one can choose
orthonormal coordinates by pivoted projection in a fixed
coordinate order, and use finite nets and the finite rotation
list in this order. The bound in §2 supplies at least
$c V^{k+d}$ tuples. After summing and integrating, (4)
and §5 therefore yield a lower bound on the total image
vacuum integral of
$$
 c\beta^{-C} V^{k+d-h} e^{-k\beta A_*}
       \int_{\mathcal C} p_{\rm hard}
          \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
               (\sigma_j^2+V^{-2})\,d\mu_\beta .
$$
For its upper bound, at each fixed list of $d$ small centers
one may choose the random frames on the **whole** lattice
with product probability, since only the prescribed endpoints
are used. With the same frames for all tuples and fixed $t$,
change variables separately for each list of charge centers.
By [the count of neutral images](overlap_charge_multiplicity_dec19.md)
the number of such lists contributing to any neutral field is
bounded. The rotation list has fixed finite size. Integrate
the frames and $t$, and sum over at most $V^d$ lists of small
centers. This gives $C V^d Z_0$ for the upper bound. Thus the
overall cost on the left of (2) in vacuum units is at most
$$
   C\beta^C V^{h-k}e^{k\beta A_*}
     =C\beta^C N^{(4+3 A_*/\pi^2)k}
     \le C' N^{(10-\delta)k},\qquad
            0<\delta<6-3A_*/\pi^2 .
$$
The same conclusion holds with a smaller fixed $\delta$ if
$\beta/\log N$ tends to $3/\pi^2$. This proves (2).
No bound for the integral on the complement of the spatial
or spectral conditions is used here.

Signed by OpenAI Codex GPT-6 /root.
