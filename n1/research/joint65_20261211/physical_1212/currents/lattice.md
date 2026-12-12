# The original breaking with arbitrary local jet spectators

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/currents. 12 December
2026 UTC. E07-wilson (#16), november-majorana-source-pressure-20261201
(#270), overlap-adjoint-20261205 (#305). Main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
Scope is this directory. This supplies E07 and E08 **on the very weak
sequence** and connects its limit to E09–E16. The free scaling limit
and the specified local polynomial algebra are essential restrictions.

## 1. Claim and additional finite requirements

Use [the product theorem](../products.md) with its $a=1/n$, $N=nL$,
$1\le L\le J(n)\le n$, $g_n<e^{-n}$, actual thermal mass at the Wilson
reference root and mass zero for overlap. Make the following permitted
additional finite requirements on that **one** choice of $g_n$ before
selecting the root. They shrink the allowed punctured intervals. They
do not assert anything for every choice allowed by the earlier paper.

For any fixed ordered word $O$ in the local dictionary there, including
arbitrary many supercurrents, use one more marked vertex at $x$,
the scaled breaking $n^{9/2}B(x)/g_n$ of
[Wilson (8)–(10), (19)–(21)](../../../stage30_20261124/wilson/ward/current_and_ward.md)
or [overlap (5)–(6), (15)–(19)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md).
Keep every coefficient and sign in those formulas. Square brackets
below mean the actual local lattice subtractions of products §§2–5
with the extra slots specified here. The same brackets with no marked
vertex give the earlier observable. For any compact smooth joint test
of all positions, use $a^4$ per site. On either route each constituent
listed in §2 **separately** obeys
\[
 \left|\left\langle
        [\,n^{9/2}B_{\rm constituent}(x)O/g_n\,]\right\rangle(f)\right|
 \le C_f\left[a^{1/2}
     +n^M(1+\log n)^b(e^{-N^2}+g_n)\right] .                    \tag{1}
\]
Here $C_f$ is a constant times the product theorem's seminorm using
the total degree with the marked slot, allowing one additional derivative
in the product part. Integers $M,b$ depend on the fixed slot list.
The claim is uniform in the joint window on fixed coordinate charts.
Compact time supports in growing boxes avoid the seam, and all shifts
on a torus use the signed lift. The Ward interpretation in §4 takes
$L\to\infty$ in the window. No estimate on an absolute propagator
moment is used.

To verify the added requirements, include in
[joint §2](../../seventy_1212/joint.md) all rooted component words
of length at most $N$ with the following options.

* Allow positively oriented elementary plaquette curvatures
  $(U_p-U_p^{-1})/(2g)$, including every base point, as well as
  the clover. In the [central calculation](../../graded_1212/ward/central_holonomies.md)
  the single plaquette before its clover average is the linear periodic
  curl plus the same constant two-form. In particular the
  constant is the commutator of the uniform potentials, independent
  of base point. The domination for these insertions uses
  $\|(U_p-U_p^{-1})/2\|\le\|U_p-1\|$, with
  $\|U_p-1\|^2=2-\mathrm{Tr}\,U_p$. Any fixed power of this norm
  divided by $g$ is absorbed by reducing the coefficient of the
  Wilson action as in that proof.
* Permit bounded smooth coefficient insertions consisting of entries
  of $D$, its one-link derivatives, the Wilson hopping derivatives
  and derivatives of the oriented curvature loops or adjoint stems,
  with all explicit $g$ factors outside. Include each path occurrence
  and all endpoint, site, spin and Lie indices in root frames, or
  contract covariantly before comparison. Take the sum of path
  lengths at most $N^3$. The same central convergence applies. The
  adjoint matrices at central signs are the identity, a loop derivative
  at the central connection has its identity coefficient and the
  overlap kernel is the free thermal kernel in these frames. Derivatives
  insert the indicated generator in that frame. The overlap gap on
  the admitted closure and the integrable formula (16) in its Ward
  paper give a bound independent of volume on the operator norm of
  each single-link derivative. Indeed the derivative of the kernel
  inside the polar sign has bounded norm since only the two shifted
  link terms are differentiated. Each resolvent costs
  $(2/5+t^2)^{-1}$ and its derivative at most
  $2\|H\|\|XH\|(2/5+t^2)^{-2}$. Continuity holds on an open
  neighborhood of the support. Wilson uses a polynomial at fixed
  volume, uniformly over the full mass interval in joint §2.
* Require comparison error at most $e^{-N^2}$ per such component.
  Also include a single differentiated collar factor on overlap.
  On a smaller fixed neighborhood of the identity $X\log w$ is
  smooth and bounded. Use a smooth cutoff inside it equal to one
  near the identity. This part has limit zero since $w$ is central
  and $Xw(1)=0$. On the rest differentiate $w$ directly in the full
  density. After removing the constant peak the absolute numerator
  there is at most $C_N g^{-k} e^{-c/g^2}$ for $k$ scaled plaquettes
  and some $c>0$, since at least this plaquette is away from the
  identity, each raw minor is bounded for fixed $N$, and $Xw$ is
  smooth globally. For fixed $N$ the overlap denominator after peak
  removal is bounded below by $c_N g^{12N^4}$ for sufficiently small
  $g$. Indeed restrict all $4N^4$ links to balls of radius $g$,
  use $w(1)>0$, continuity of the nonzero free thermal Pfaffian,
  the bounded action there in units of $g^2$, and nonnegativity
  elsewhere. Impose the same $e^{-N^2}$ bound on the resulting
  normalized remainder. No logarithm of a zero collar is integrated.

These lists are finite for each $n$ and its finite set of boxes. Use the
same countable exclusions as joint §1. The comparisons use undivided
minors on every kernel stratum. Their error estimates are after the
entire original gauge integration. No individual sector normalization
has been introduced.

## 2. All marked slots and their limits

In this section a curvature or spinor in physical units means
$n^2 F/g_n$ or $n^{3/2}\lambda$. Differences in physical units multiply
a site difference by $n$. Pairings in the central comparison use exactly
the same infinite-lattice singular part as products §2, including its
Wilson mass. For an additional linear slot act on that part with its
central lattice multiplier. Subtract with products (4)–(5), using
the corresponding continuum slot in [the extension](extension.md).
A slot whose continuum multiplier is zero gives zero target graph
whenever paired. The prescription is linear in its slot tensors of the
same engineering order. One can perform the linear combination before
choosing its moments, using the same invariant cutoff and nodes for that
order. At the original fields the covariant slots themselves are kept.
A nonlocal overlap application to $\lambda$ is the original gapped-kernel
application in a covariant slot at $x$, with no truncation.

* **Product and mass.** Write the product term as $a/2$ times the
  two signed products of first physical differences of curvature and
  spinor, with their gamma matrices as in the cited formulas. Indeed
  each unscaled increment supplies $a$ after the engineering powers
  have been restored, and the current divergence supplies $1/a$.
  The ordinary product bound gives $C_f a$. The scalar insertion
  has coefficient $nm$ on Wilson with $n|m|\le M_0/n^3$ by the joint
  root theorem, and $2nm=0$ on overlap. Use the product bound at
  degree $7/2$.
* **Bianchi.** Keep the antisymmetrized physical derivative of the
  original clover as one order-three slot. The central difference of
  the constant part is zero. For the curl part the linear continuum
  multiplier vanishes by commuting differences in the exterior
  derivative. The extra shell gain below applies.
* **Wilson gauge force on both routes.** For the outgoing link in
  direction $\nu$ the negative action derivative is the sum over
  $\mu\ne\nu$ of the plaquette at $x$ in orientation $\mu,\nu$
  minus the plaquette at $x-\mu$ transported to $x$, in the raw
  curvature normalization $(U_p-U_p^{-1})/2$. Indeed at the inverse
  edge $-2\,\mathrm{tr}(-U_pT_a)$ gives the negative of that component
  in the action derivative, while the positive occurrence gives the
  opposite sign in its transported frame. The factor follows from
  $\mathrm{tr}(T_a T_b)=-\delta_{ab}/2$ and
  $U_p=(\mathrm{Tr}\,U_p)1/2+(U_p-U_p^{-1})/2$.
  Apply the exact endpoint average also at $x-\nu$. Hence the
  central law of the scaled force $n^3 E_\nu/g_n$ without collar
  is the backward divergence of the raw physical plaquette followed
  by the endpoint average. Its constant part is zero. The subtraction
  from the centered clover divergence has the same leading derivative
  and zero continuum difference. Use this difference as an order-three
  slot with the gain below. There is no reconstructed bundle on either
  route. The original frame is fixed and all endpoint transports are
  included.
* **Kinetic part.** On a physical spinor use the order-$5/2$ slot
  $n W\lambda_{\rm phys}$ on Wilson and
  $n(2D-K)\lambda_{\rm phys}$ on massless overlap, with $W,K,D$
  in site units as in the original identities. The Wilson multiplier
  $\sum_\mu(1-\cos k_\mu)$ has a double zero. In the free central
  basis the overlap multiplier for $2D-K$ is
  \[
    1+\frac{b}{\sqrt{b^2+\sum_\mu\sin^2 k_\mu}}
       +i\sum_\mu\gamma_\mu\sin k_\mu
         \left(\frac{1}{\sqrt{b^2+\sum_\mu\sin^2 k_\mu}}-1\right),
       \qquad b=-1+\sum_\mu(1-\cos k_\mu).
  \]
  The denominator is smooth and positive in the whole periodic zone
  since the sines can vanish simultaneously only at corners, where
  $b$ is odd. At zero $b=-1$ and all first derivatives of the square
  root vanish. This gives the same double zero. The single physical
  Dirac equation slots $n D_W\lambda_{\rm phys}$ and
  $n D\lambda_{\rm phys}$ used without a mismatch give the continuum
  contacts (2) of [the Ward proof](ward.md), with the half factor
  on overlap. For Wilson the extra constant $nm$ may be handled
  separately as above.
* **Collar and fermion response.** For these two terms only use the
  brackets on $O$ itself. There is no collar for Wilson. The remaining
  overlap force carries $g_n n^3/2$ times a fixed sum of transported
  derivatives of the gauge collar in the physical force slot. The
  original cubic terms in physical units are $\pm g_n/4$ times the
  three physical spinors with the exact forward and backward link
  derivatives of the respective kernel, positive sign on Wilson.
  The two internal site sums in the differentiated matrix cost at
  most $N^8$. There are no inverse eigenvalue factors from background
  division. The preceding comparison applies with the corresponding
  derivatives, including the coupling of the fermion measure to the
  force. For an unscaled spin pair the free thermal norm is at most
  $C N$ by the symbol bound in joint §4. Unscaled plaquette and clover
  second moments are uniformly bounded by the periodic curl projection,
  and all fixed constant-mode moments are bounded. A fixed ordered
  word therefore costs at most a fixed power of $N$ by Wick expansion.
  The same estimate handles path derivatives with one explicit $g_n$
  in the source variation. Thus the full cost of these terms is
  bounded by the second term of (1), even at coincident positions.

For example for one marked vertex and $v$ external vertices one may
take $M=100(1+v+\lceil P\rceil)^2$ in (1), where $P$ includes the
marked degree and one extra derivative. Each ordinary slot, including
its differences, costs its own power of $n$ with fixed stencil
coefficients. Each deleted pair costs the same total power times
a power of $1+\log n$ by products (6). For each remaining spin pair
allow $C n^2$ in addition. Use at most $L^{4(v+1)}$ for all site
quadratures, $N^8$ for matrix entries summed at a mark, and $N^3$
for each fixed path differentiated once. These costs fit the stated
exponent since $N\le n^2$. For the logarithmic exponent take
$(2+\lceil P\rceil)4^{2+\lceil P\rceil}$ by summing the bounds in
products (6) over all deleted components.

## 3. The extra half power through every collision

For any of the three vanishing linear slots in §2, the singular pair
estimate of products (2) gains the factor $a/(a+|z|)$, and its smooth
box correction in products (3) gains $a/L$. To see this in the
curvature cases compare the free raw plaquette curl to the clover
average, an average of four shifts of that curl. The central, backward
and forward differences have symbols $i p_\mu$ plus errors bounded
by $C a R^2$ on a shell $|p|$ of scale $R$. Each averaging shift is
one plus an error bounded by $C aR$. The raw curl differs from its
forward exterior-difference form only by the choice of edge origin.
In an initial-site convention it is exactly the forward exterior
difference and its forward exterior derivative is zero. Thus in
the force difference one loses $C aR^2$ in the derivative multiplier
on a bounded curvature symbol. In Bianchi one replaces the centered
derivative of the clover by the forward derivative of the raw curl
with that same error. In the spin cases the double zeros give
$n C(R/n)^2=C a R^2$ in place of $C R$. The bounds hold after every
fixed number of derivatives in the rescaled shell variable by Taylor's
integral formula, with smooth periodic symbols at the outer scale.
This gives an extra factor $aR$ in the shell proof of products §2.
It sums to the two gains just stated. The unaveraged curl has the
same bounded symbol and symbol derivative estimates as the clover,
by removing the bounded averaging phases.

Consider a graph with one such slot on a singular edge. At test scale
$r$ between $a$ and $1$ the second bound of products (6) improves to
\[
 C_G (a/r)^{1/2}r^{D-s}(1+|\log r|)^{b_G}.                     \tag{2}
\]
Here $D=4(v_G-1)$ in relative coordinates and $s$ is the sum of its
edge powers. For a single edge integrate its symbol against the
sampled transform with one extra decay power, gaining $a/r$.
For a separated annulus of radius $u$ the marked edge is either
a cross edge, gaining $a/u$, or interior to exactly one group, gaining
$(a/u)^{1/2}$ by induction. At the inner stencil $u$ comparable to
$a$ use the original estimate. For $s<D$ the integer $D-s$ is at
least one, so summation of $u^{D-s-1/2}$ gives the asserted bound.
For $w=s-D\ge0$ every target moment of the marked graph is **zero**.
Indeed its assigned continuum slot is zero including the equation
difference, or it vanishes by the exact antisymmetrization on a curl
before taking constant terms. Thus subtracting the interpolated test
polynomial times the fixed cutoff costs no target term. On inner
annuli the sum of the Taylor remainders is bounded by
\[
 C a^{1/2}r^{-w-1}
   \sum_{a\le u\le r}u^{1/2}(1+|\log u|)^{b}
 \le C' a^{1/2}r^{-w-1/2}(1+|\log r|)^{b}.
\]
The sum is dyadic. On outer annuli use
$C a^{1/2}r^{-w}\sum_{r\le u\le1}u^{-1/2}(1+|\log u|)^b$,
with the same resulting bound. The stencil density still needs only
the original first estimate of products (6). This proves (2).
A marked edge that is a smooth correction, even an internal residual
pair, gains $a/L$ with all needed derivatives. A marked constant
component vanishes exactly. Applying the disjoint graph expansion
of products §5 gives (1) in the comparison law and the extra finite
requirements transfer it to the full two original laws. This argument
does not estimate an unweighted fraction of rough cells as a substitute
for source control.

## 4. Actual variations and local subtractions

To avoid confusing a Wick variation with the variation of a Wick
subtraction, insert **the subtracted** $[O]$ in the original exact
identity. Set $\xi_x=n^{1/2}\xi(x/n)$ in the finite variation and
divide the original equation by $g_n$. Write the following equality
with $a^4$ understood on the $x$ sum and all exterior position sums,
$S^{\rm phys}=n^{7/2} S/g_n$, $B^{\rm phys}=n^{9/2}B/g_n$ and
$\nabla^c=n\partial^c$ on tests:
\[
 \begin{aligned}
 &-\sum_x(\nabla^c_\mu\xi)^T C
           \langle [S^{\rm phys}_\mu(x)O]\rangle
 +\sum_x\xi^T C\langle [B^{\rm phys}(x)O]\rangle\\
 &=\langle Q_{\xi_{\rm cell}}[O]\rangle\\
 &\quad-\sum_x(\nabla^c_\mu\xi)^TC
       \langle [S^{\rm phys}_\mu(x)O]-S^{\rm phys}_\mu(x)[O]\rangle\\
 &\quad+\sum_x\xi^TC
       \langle[B^{\rm phys}(x)O]-B^{\rm phys}(x)[O]\rangle .
 \end{aligned}                                                 \tag{3}
\]
This follows by adding the two differences to the finite identity.
The two differences are explicit local source counterterms fixed by
products (4)–(5). There is no internal contraction between $F$ and
$\lambda$ in either mark. For the cubic and collar the last difference
is zero by prescription. Otherwise the terms in either difference
must have a connected deletion touching $x$ and a spectator, since
all other terms cancel. Hence their positional stencils have radius
$C a$ at that cluster. Other deletions are the usual spectator
subtractions. Undeleted slots, including $D\lambda$ on overlap, retain
their actual support. The latter has exponential localization on the
admitted support by the gap, for instance by the convergent power series
for $(H^2)^{-1/2}$ in $1-H^2/169$ with ratio at most $1-2/(5\cdot169)$
and degree-two hopping range per power.

The source term on the right differentiates the whole field polynomial,
all transported stencils and all endpoint averages. Its coefficients
from contractions are fixed numbers for the chosen bare parameters.
For a spin hit its physical variation is already (1) of the Ward proof.
For the raw clover hit the link tangent $g_n/2$ cancels $1/g_n$.
In the central frame differentiation of the four loops supplies
$2/8$ per leaf and the arithmetic endpoint average on each edge,
hence the four-shift average of the forward curl of
$\lambda_{\rm phys}^T C\gamma_\mu\xi$ with that endpoint average.
This is the stencil displayed in
[Wilson joint Ward §3](../../seventy_1212/wilson/joint_ward.md).
The overlap link variation (11) is the same. The difference from the
central coefficient has the extra finite comparison accuracy of §1
when paired with the remaining slots. Each independent path or
difference transport hit has an explicit $g_n$ and vanishes at
polynomial cost by §2. In particular the Ward parameter in the
surviving local variation is supported at the actual shifted vertex
or a neighboring endpoint. For local singlets every such shift,
including counterterm transport, is within a fixed multiple of $a$.
If external long stems are used the path hits on them have the same
vanishing bound.

Finally pass on the **left** of (3) using the products theorem,
scaled-difference convergence of the test and (1). The result is
precisely the right side of the continuum Ward identity in
[ward §2](ward.md), including (5). This proves convergence of the
entire renormalized variation on the right of (3). Individual
unsubtracted contacts there need not converge. The proof uses the
independently bounded marked breaking, the independently normalized
current and the original change of variables. It does not define
a vanishing breaking by subtracting its expectation. All current
markings are in the same source family. The power estimates at every
fixed order allow one to mark another ordinary current before
differentiation. They do not assert a bound on arbitrary products
of bare logarithmic collar derivatives.

The physical running coupling, the interacting local transformation
on that trajectory, uniform control of nonlocal probes beyond this
dictionary, flux backgrounds and the replacement of the overlap
mixed coefficient by its target value remain open. In particular
vanishing of these insertions in a free limit does not establish
interacting SUSY restoration.

## 5. Independent bound at logarithmic coupling on Wilson

There is also a Wilson result with no shrinking fixed-box thresholds.
Use precisely [the running statement §1](../running.md), including
$b\log N\le\beta\le B\log N$, $-c/\beta\le m\le1/2592$ with the
same small $c$, $m\to0$, $T=\min(\beta,1/|m|)$ and
$R=\lfloor\exp\sqrt{\log T}\rfloor$. In this section $R$ is the
observation length in lattice steps. Take the massless
infinite-lattice Wilson covariance at spacing $1/R$ for the local
subtractions, keeping $m$ unchanged in the original law. Use compact
tests in observation units and paths of length bounded by a fixed
multiple of $R$. Each Wilson term in (1) then obeys
\[
 \left|\left\langle
     [\,R^{9/2}B_{\rm constituent}(x) O/g\,]\right\rangle(f)\right|
 \le C_f R^{-1/2}.                                               \tag{4}
\]
Here the brackets and $R^{-4}$ quadratures are in observation units.
The proof treats the unmodified fields of the signed integral and
all fixed degrees, with the same caveat about composite subtractions.

The extra comparison needed for the force concerns the individual
oriented plaquette, before averaging. In the normalization $T_a=-i\sigma_a/2$,
write $U_p=\cos\theta-i\,\widehat n\cdot\sigma\sin\theta$ and
$u_p=1-\cos\theta$. Its scaled antisymmetric color vector has squared
length $4\sin^2\theta/g^2=\beta(2u_p-u_p^2)\le2\beta u_p$.
Consequently its exponential moment with coefficient $1/8$ has the
same bound (16) from [the signed comparison (13)–(18)](../../../november_majorana_transfer_20261201/wilson_uncapped_current_products_dec12.md)
by (14) with $\theta$ there equal to $1/4$. The same Hölder and
tail estimates hold for arbitrary mixtures with the clover. On the
free side each component of a plaquette curl has variance $1/2$,
since the integrand of [the local gauge law (10)](../../seventy_1212/wilson/README.md)
is the sum of the two directional sine squares divided by the sum
of all four and the four integrals agree by symmetry. Its exponential
tail therefore has the required bound as well. The bounded comparison
(11) applies directly to the rooted loop, with its antisymmetric part
a fixed linear projection. The two stems cancel in the linearized
curl. Replacing the projected gauge polynomial by its uncapped value,
the exceptional cost from (19), the source comparison by
Cauchy–Schwarz with (17), and the derivative and path extensions in
§4 of the signed comparison are unchanged. Thus its bound (3) holds
also for these raw plaquettes, with the fixed extra shifts in the
path allowance.

In particular all linear marks of §2 reduce to finite shifts and
bounded transports in that estimate. Each Wilson kernel derivative
in the cubic term has only the two oriented hopping contributions
at its differentiated edge, so no growing volume sum is needed
there. At observation length $R$ every term of the expansion has
only polynomial and logarithmic losses as in [running (1)](../running.md).
For any fixed $k$ these losses times the comparison errors are
bounded by $C_k R^{-k}$ for large $T$. This follows by taking the
free tail exponent large enough and using
$R^{p}(1+\log R)^q T^{-1/128}\to0$ for each fixed $p,q$.
The actual split cubic with no mark subtractions other than those
on $O$ has a factor $g=2/\sqrt\beta\le2/\sqrt T$ times at most
these same polynomial and logarithmic losses. The scaled mass
has $R|m|\le R/T$. The surviving terms use the estimate (2)
at $a=1/R$, now without any smooth box or constant-field terms,
and the product difference costs $C_f/R$. These bounds prove (4).
The identity (3) applies verbatim with observation powers and compact
supports. The result therefore also transfers the entire renormalized
Wilson variation, with the derivative contacts in (5) of the Ward
proof, to this second regime.

This is a short-distance statement since $R/N\to0$. The signed
mass band does not contain a demonstrated interacting calibration.
On running overlap the histories in [running §2](../running.md)
use selected or filtered rows and capped probes. No corresponding
unrestricted marked bound on that trajectory is inferred.
