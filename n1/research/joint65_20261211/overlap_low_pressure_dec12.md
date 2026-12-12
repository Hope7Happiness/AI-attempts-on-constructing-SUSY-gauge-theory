# Cancellation in the low spectral part of the overlap pressure

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
The [fieldwise two-log bound](transported_resolvent_dec12.md)
does not separate the volume term of order $1/\beta$ in pressure
per site. Here we remove the entire infrared contribution to
that difference at smaller cost. No lower bound on a singular
value is assumed.

## 1. Statement in pure probability

Use the [original gauge measure, mass range, orientation and
thermal grid](overlap_large_frames_dec12.md). At the given mass
write $A=\mathrm{chir}\,D_m$, and mark by a subscript $\mathrm f$
the same quantities at identity links. Use
$F(s)=\tfrac14\operatorname{Tr}\log(A^2+s^2)$ and the product
$C_m(u)$ clipped once per skew pair. Take

$$
 u=\beta^{-1},\qquad t=\beta^{-1/1000},\qquad
 R=\lfloor\beta^{1/20000}\rfloor,\qquad
 \ell=\lfloor\beta^{1/12}\rfloor,\qquad
 \eta=(1+\log\beta)/\ell .
$$

For any fixed $B>0$, outside a single event of pure probability
at most $\exp(-B V\eta)$, simultaneously for $0\le m\le1$,

$$
 \boxed{\left|\log\frac{C_m(u)}{p_{m,\mathrm f}}
             - F(t)+F_{\mathrm f}(t)\right|
          \le C_B V \beta^{-1-1/100000}.}                            \tag{1}
$$

The comparison here subtracts the free determinant at **the same
mass**. In particular we never discard the extensive free change
between the two imaginary shifts.

## 2. Quadratic tests with growing support

We give the pure gauge calculation also for the later use of
(1). Write $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$,
$E=\sum_{f\ \mathrm{faces}}E_f$. For a translated patch
around $y$ of radius at most $C l$, $1\le l\le \beta^{1/500}$,
include any subset of the positively oriented faces in that
patch, once per face. Base each face at $y$ by prescribed paths
of length at most $C l$ in the patch. Use the vectors
$\sqrt\beta\,\boldsymbol q_f$ of the imaginary parts
$-i\boldsymbol q_f\cdot\boldsymbol\sigma$ in the Pauli basis
after these transports. Write $x_y$ for the resulting real
array. Let $Q_y$ be real quadratic forms of operator norm at
most $a>0$, invariant under simultaneous color rotation at
their own base. As Gaussian reference take $\xi$ with three
independent color columns of covariance the periodic
one-color orthogonal curl projection $P$ on the same torus.
Write $\xi_y$ for restriction to the patch without the transports.
For

$$
 S=\sum_{y\ \mathrm{sites}}
     (Q_y(x_y)-\mathbb E Q_y(\xi_y)),\qquad M=a l^4 ,
$$

we have

$$
 \log\mathbb E_{\rm g}e^{z S}\le C V(\eta+z^2 M^2)
                     \qquad(|z|M\le c,\ z\ \mathrm{real}).          \tag{2}
$$

Constants may depend on the fixed geometric constant in
the patch bound. In particular $|S|\le C_B V M\sqrt\eta$
except at pure cost $e^{-B V\eta}$, by both signs of $z$
of size $\sqrt\eta/M$.

To prove this, translate the [open box partition (2)–(4)](creutz_response_dec12.md)
of sides in $[\ell,2\ell]$. Keep a patch if its full bounding
box is internal to a partition box. Divide that centered term by
its retained fraction $\rho_y\ge1-C l/\ell\ge1/2$. The average
over partition translations is $S$, so Jensen reduces the
exponential to one partition at a time. The sum of the
absolute Gaussian centerings on a box of $v$ sites costs at
most $C v M$. On every box, $|\boldsymbol q_f|^2\le 2E_f$
and a face occurs in at most $C l^4$ patches. The absolute
tilt without centering is at most $C|z|M\beta E_{\rm box}$.
On bad boxes this uses at most a quarter of the gauge
action and the cited (2) applies.

On a good box, in the open tree frame, the fundamental
link logarithms $X$ satisfy
$\max |X|\le D_0=C\ell^{5/2}/\sqrt\beta$ and
$\sqrt\beta D_0^2\le C/\ell$. With $B_{\rm curl}$ the
linear curl in that frame, put $w=\sqrt\beta B_{\rm curl}X$.
The quadratic forms allow the common frame rotation at $y$
to be removed. Then each face entry differs from $w_f$ by
at most $C(1+l)/\ell$. Indeed the four factors of the
face have quadratic error $C D_0^2$ before scaling and
rebasing conjugates the imaginary part of size $C D_0$
by a product of chord at most $C l D_0$.
By the quadratic difference bound and finite incidence
the error in the tilted exponent costs

$$
               C |z| M(l/\ell)(v+\|w\|^2).
$$

Here one uses Cauchy–Schwarz on all patch arrays together,
whose squared norms on $w$ sum to at most $C l^4\|w\|^2$.
Absorb this error and the original chart error by decreasing
the Gaussian precision by a relative
$\delta=C(1/\ell+|z|M l/\ell)$. Since $l^2\le\ell$,
$\delta\le C(1/\ell+z^2 M^2)$. The log cost is at most
$Cv\delta$, including the constant term.

The weighted sum of the quadratic matrices on the common
face array has norm at most $C M$ by the same incidence.
On the unrestricted enlarged Gaussian integral the linear
term in the log moment of the uncentered quadratic test
is its mean times $z$, and the remainder costs
$C v z^2 M^2$ by diagonalizing and summing
$-\tfrac12\log(1-2z\lambda)-z\lambda$ over eigenvalues.
The resulting centered Gaussian integral is at least its
reference mass times $e^{-Cv}$ by Jensen. The constants
for this lower bound are independent of the good-box
threshold once $\beta$ is large. Thus the arbitrarily
small bad-box weight relative to that same reference mass
can be absorbed at log cost $C v/\ell$ by taking the
threshold large enough. We used only an upper comparison
of the admitted part with the unrestricted Gaussian.

The open projection direct sum, extended by zero on
crossing faces, differs from $P$ in trace norm by
$C V/\ell$ at most, as in [the quadratic comparison, §2](signed_clover_contact_dec12.md).
Indeed deleting crossing rows and cutting the corresponding
edge variables changes the curl by rank at most $CV/\ell$,
and the two ranges then have an intersection of at most
that codimension in each. On all colors the linear term
therefore differs from the retained centering by at most
$C V|z| M(\delta+1/\ell)$. This comparison uses the same
retention multipliers on the two traces. Restore the
pure partition with log cost $C V\eta$ by (4) of the
open comparison. This proves (2).

## 3. Long strips and the rough faces

In this and the following sections a finite or polynomial
number of exceptions with exponent an arbitrarily large
multiple of $V\eta$ can be combined by first increasing
that multiple. We can require all of

$$
 \beta E\le C_B V,\qquad
 \sum_{f\ \mathrm{faces}:\ \beta E_f\ge\beta^{1/5000}}\!
         \beta E_f\le C_B V\eta,\qquad
 \frac{\#\{\sigma_i(D_m)\le s\}}{V}
              \le C_B(s^4+\eta/\beta)\quad(s\ge0).                  \tag{3}
$$

The energy and rough-face bounds use [the pure exponential
estimate (4)](overlap_physical_tails_dec12.md), at zero and
at the indicated threshold. For the count use [the pure
box estimate (7) and its deterministic consequences
(9)–(12)](averaged_curvature_count_dec12.md). Specifically
in its proof the pure exponential moment is bounded by
$\exp(C V\eta)$ before inserting the clipped product,
so the same Markov step gives the pure exceptional bound.
Use $N^{-4}\le\eta/\beta$ and the monotonicity of every
singular value under adding $m$. Multiplicities here
are all complex slots.

For each oriented strip of unit width and length
$1\le j\le R$ let $U_{1\times j}(y)$ be its holonomy
at translate $y$. On our common event,

$$
        \sum_{y\ \mathrm{sites}}|1-U_{1\times j}(y)|^2
                   \le C_B V R/\beta .                              \tag{4}
$$

Indeed write the strip as the ordered product of its $j$
faces rebased along one long side, with inversions as
necessary. This uses only $O(R)$ length for each path.
Apply (2) with $l=R$ to the squared norm of the signed
sum of these imaginary vectors. The quadratic norm is
at most $R$ and the Gaussian mean at most $3R$ per site
by $\|P\|\le1$. The error per site is at most
$C_B R^5\sqrt\eta\le C_B R$. For the actual product
minus identity the difference from the linear sum of
the unscaled imaginary parts has norm at most
$C(\sum_{f\ \mathrm{strip}}|1-U_f|)^2$. This follows by
telescoping with unitary factors and using $E_f$ for the
real-part error. The error is also bounded linearly by
twice the sum of chords. If $a_1,a_2$ denote the sums of
chords below and above or at the threshold in (3), these
two bounds give $C(a_1^2+a_2)$ by considering which
sum is larger. Now $a_1\le C R\beta^{-1/2+1/10000}$ and

$$
 \sum_{y\ \mathrm{sites}}a_2(y)^2\le C_B R^2 V\eta/\beta
$$

by Cauchy–Schwarz and translated incidence. This proves
(4) since $R^4\beta^{-2+1/2500}\le R/\beta$ and
$R\eta\le1$. All axis orders and orientations are allowed.

## 4. Separating the residual in two norms

Use [the transported resolvent (3)–(9)](transported_resolvent_dec12.md)
for $u\le s\le t$. Write $G=(A-is)^{-1}$ and
$G_{\mathrm f}=(A_{\mathrm f}-is)^{-1}$. For the centered
increasing-coordinate frame $g_y$ based at $y$ and the
cutoff $\chi$ there,

$$
  K(x,y)=g_y(x)^*\chi(x,y)G_{\mathrm f}(x,y),\qquad
  L=(A-is)K-1,\qquad r=1+d(x,y).
$$

Here $d$ is periodic graph distance and $r$ in the estimates
below counts distance shells. We retain
$g_s(r)=r^{-3}(1+sr)^{-k}$ for a fixed $k\ge8$.
Let $b_y(x)$ be the maximum over the eight incident hops
of the Hilbert–Schmidt distance of the represented link
from identity in this frame. For fixed $a=x-y$ with
$d(x,y)\le N/3$, each hop correction uses at most three
unit-width strips of length at most $r+1$. Break those
strips into pieces of length at most $R$ before taking
the chord. For $r\ge R$, (4) and Cauchy–Schwarz on at
most $C r/R$ pieces give

$$
 \sum_{y\ \mathrm{sites}} b_y(y+a)^2
       \le C_B (V/\beta)r^2/R .                                      \tag{5}
$$

The unitary transports and inversions of the pieces do
not change the chords. Use the original bound
$C_B(V/\beta)r^2$ for smaller $r$. For any fixed displacement
in the same range the sum of squares of the return-frame
error $\|g_x(y)^*g_y(x)^*-1\|_{\rm HS}$ remains bounded by
$C_B(V/\beta)r^4$.

We claim uniformly in $u\le s\le t$ that

$$
 \begin{aligned}
 L&=L_1+L_2,\\
 \|L_1\|&\le C_B R^2\beta^{-1/2+1/10000},\\
 \|L_2\|_{\rm HS}^2
     &\le C_B (V/\beta)R^{-1}(1+\log\beta),\\
 |\operatorname{Tr} KL|
     &\le C_B(V/\beta)\left(R+\frac{1}{s\sqrt R}\right).
 \end{aligned}                                                        \tag{6}
$$

For the first two bounds put the entire cutoff commutator
in $L_2$. Its squared cost is $C$ at most by (6) and the
annulus estimate in the transported resolvent proof.
The remaining blocks for $d(x,y)\le N/4$ satisfy

$$
 \|L_{\rm rem}(x,y)\|_{\rm HS}
   \le C g_s(r)\sum_{z\ \mathrm{sites}} e^{-c d(x,z)} b_y(z).
                                                                         \tag{7}
$$

This is the uniform gapped sign contour estimate there,
using one changed hop. Further blocks or terms with
$d(z,y)>N/3$ have exponentially small total cost.
For $r\ge 2R$ use (5) at $z$ if $1+d(z,y)\ge R$,
and the small-distance bound otherwise. In that second
case $d(x,z)\ge r/2$ so the exponential absorbs the
missing factor of $R$. Squaring by weighted Cauchy–Schwarz
and summing the displacements as in (8) of the cited proof
costs at most

$$
 C_B (V/\beta)R^{-1}
       \sum_{r\ge2R\ \mathrm{shells}} r^5g_s(r)^2
 \le C'_B(V/\beta)R^{-1}(1+\log\beta).
$$

Put these blocks in $L_2$. In the remaining blocks bound
$b_y(z)$ by the sum of the chords of the individual
swaps. The part from faces below the threshold in (3)
is at most $C(1+d(z,y))\beta^{-1/2+1/10000}$.
The part above or at that threshold has sum of squares
over $y$ at fixed $z-y$ at most
$C_B (V\eta/\beta)(1+d(z,y))^2$, by translated incidence.
Thus the first majorant in (7) costs at most
$C r g_s(r)\beta^{-1/2+1/10000}$ per block after exponential
summation, including a constant independent of $R$.
The second majorant has total squared cost at most
$C_B(V\eta/\beta)(1+\log R)$. Assign each block to $L_1$
and $L_2$ in the proportions of the two majorants, taking
zero when their sum is zero and putting any exponential
tails separately in $L_2$. The row and column sums of
the first block norms cost at most
$C\beta^{-1/2+1/10000}\sum_{r<2R\ \mathrm{shells}}r$
by the four-dimensional shell sizes. Schur's test and
$\eta\le C/R$ prove the two norm assertions.

For the trace use the [linear color trace and two-hop
expansion (7)–(8)](transported_resolvent_dec12.md).
At fixed displacement the linear trace is bounded by the
sum of $b_y(z)^2/2$ and the product of $b_y(z)$ with the
return-frame error, up to the common exponential and free
kernel factors. For $r\ge2R$ we therefore gain at least
$R^{-1/2}$ on the earlier summed bound
$C_B(V/\beta)r^3$, by Cauchy–Schwarz with (5).
The quadratic remainder has two hop errors and gains
$R^{-1}$ on $C_B(V/\beta)r^2$. As in (7), displacements
of the hops from $x$ incur polynomial factors absorbed
by the contour exponentials. A hop at distance less than
$R-1$ from $y$ in this range uses exponential decay
instead for the gain. More explicitly, for the two-hop
term the exponent is $-c[d(x,z)+d(z,w)]$ with starts
$z,w$, so it also absorbs any fixed power of $R$
when either start is that close to $y$. For $r<2R$
use both previous trace bounds without gain. The total
is bounded by

$$
 \frac C s+C_B\frac V\beta
 \left[\sum_{r<2R\ \mathrm{shells}} r^6g_s(r)^2+
 R^{-1/2}\sum_{r\ge2R\ \mathrm{shells}}r^6g_s(r)^2\right].
$$

Here $C/s$ includes the commutator. This proves (6)
because $V/\beta$ dominates $\sqrt R$.

## 5. Integrating the actual resolvent

The count in (3) gives $\|G\|_1\le C_B V$, with trace norm
here, by integrating the count against $v^{-2}dv$ from
$s$ to one and using $\eta/(\beta s)\le\eta$.
Use the exact identity
$G=K-KL+GL^2$ with $\operatorname{Tr}K=\operatorname{Tr}G_{\mathrm f}$.
In the part with two short factors,

$$
 |\operatorname{Tr}G L_1^2|
       \le C_B V R^4\beta^{-1+1/5000}.
$$

For $L^2-L_1^2=L_2L+L_1L_2$ use
$\|G\|\le1/s$, the bound in (6) on the squared
Hilbert–Schmidt cost of $L_2$, and
$\|L\|_{\rm HS}^2+\|L_1\|_{\rm HS}^2
 \le C_B(V/\beta)(1+\log\beta)$ by (5) of the transported
proof and (6) here. This costs
$C_B(V/\beta)(1+\log\beta)/(s\sqrt R)$ in absolute trace.
Since $F'(s)=\tfrac12\operatorname{Im}\operatorname{Tr}G$,
the integrated error between $u$ and $t$ is at most

$$
 C_B(V/\beta)\left[
 t R+t R^4\beta^{1/5000}
       +R^{-1/2}(1+\log\beta)^2\right]
 \le C'_B V\beta^{-1-1/100000}.                                       \tag{8}
$$

Finally, for each singular value $v$, the difference of the
two logs at $u$ is
$\log(v^2+u^2)-\log\max(v^2,u^2)$, between zero and
$\min(1,u^2/v^2)$ for $v>0$. The log difference itself
is zero at $v=0$.
Integrating the count in (3) against $2u^2 v^{-3}dv$
on $[u,1]$ and adding $u^2$ per slot bounds
$F(u)-\log C_m(u)$ by $C_B V(u^2+\eta/\beta)$.
On the free thermal grid $F_{\mathrm f}(u)-\log p_{m,\mathrm f}$
is at most $C V u^2$ by the free fourth-power count and
$\log(1+x)\le x$ for $x\ge0$. This proves (1).
All exceptional conditions were imposed on the original
links independently of the mass. In particular the estimate
does not exchange a small mass limit with the gauge integral.

[Finite checks](check_overlap_low_pressure_dec12.py) cover
Gaussian compression, strip incidence, the noncommuting
resolvent identity and the exponents.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
