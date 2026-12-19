# A real opening for a whole cluster of thermal overlap modes

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the original thermal adjoint half overlap and gauge law of
[the link calculation](overlap_quartet_divergence_dec19.md)
and the local estimates of [the real openings](overlap_quartet_masks_dec19.md)
at **eb9f7a7d3a7ce3c3bcfde03b2c789f3b98ed24f7**. We allow
arbitrarily small internal spacings, repeated eigenvalues and
exact zeros. The physical normalization in the neutral sector
will be $Z_0$ throughout.

## 1. The sectors and the estimate

Fix the index with magnitude $2h$, where $h$ is even in the
untwisted prescription, and fix $q\ge0$. As in
[the rectangular Cayley block](multiple_quartet_gauge_integrability.md)
use one separated low window with $q$ quaternionic lines in
the smaller chirality and $q+h$ in the larger. Thus $P$ has
complex rank $4q+2h$. Let $\sigma_j$ for $1\le j\le q$ be
the paired singular values once per quartet in increasing order,
after omitting just $2h$ forced complex zeros. Require
$2N\sigma_j\le s_0$ and all remaining singular values outside
$P$ at least $g/(2N)$, with fixed $0<s_0<g$. Write $p_{\rm hard}$
for the product of square roots of the singular values outside
$P$. Let $p_{\rm red}$ on this index sector be the product
after deleting just the $2h$ forced zeros, zero at any extra
kernel. Write $Z_{\rm red}$ for its integral on the **whole**
index sector with the original $d\mu_\beta$. In the window,
$$
 p_{\rm red}=p_{\rm hard}
        \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
           \sigma_j^2 .
$$
For $h=0$, $p_{\rm red}=p_0$ and $Z_{\rm red}=Z_0$. For $h>0$
this is the homogeneous one-chirality source coefficient before
the physical strength and row projections, by the
[chiral kernel identity](chiral_kinetic_residue.md).
Comparison with $Z_0$ in those sectors is separate.

Use $G=2N\,\mathrm{chir}\,D$, $J=(1+G^2)^{-1/2}$ and $V=N^4$.
On the event $\mathcal E$ inside this window assume
$$
 \begin{aligned}
 &\sum_{\substack{f\\\mathrm{faces}}}(1-\operatorname{Tr}U_f/2)
                   \le C_E V/\beta,\qquad
           \operatorname{Tr}J^2\le C_0 N^2,\\
 &\#\{x:V|u(x)|\,|w(x)|\ge\epsilon\}\ge\epsilon V                     \tag{1}
 \end{aligned}
$$
for **every** pair of unit vectors $u,w$ in the smaller and larger
low chiral spaces. Their norms at a site use its spin and color
inner product. Use fixed positive constants. The last condition
is empty at $q=0$. For all sufficiently large $N$,
$$
 \boxed{\displaystyle
 \int_{\mathcal E} p_{\rm hard}
      \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
               (\sigma_j^2+V^{-2})\,d\mu_\beta
      \le C\beta^C Z_{\rm red}.}                                     \tag{2}
$$
The constants can depend on $q,h$ and the fixed tests.
All $q$ slots are lifted in this comparison, even when some
are much larger than $1/V$. The right hand side contains no
lift. At $q=0$ the assertion is immediate.

## 2. Matrix entries from many disjoint raw marks

Use quaternionic orthonormal bases on the two low spaces at a
reference in $\mathcal E$. A quaternionic entry between unit
vectors includes their antiunitary partners, with norm the
operator norm of that $2$ by $2$ complex block. We first record
a consequence of (1). There are fixed $R,c,A>0$, a compact
subcollar, and a shape consisting of two links $e,f$ at
separation $R$ in a third axis, such that for **each** pair $u,w$
at least $cV$ placements satisfy the following:
* At both links the regularity conditions of
  [real openings (1)](overlap_quartet_masks_dec19.md) hold
  with the current $P$.
* In some two unit raw directions, one on each link, the mixed
  derivative $S_{ef}$ of the fixed-$P$ Schur complement in (2)
  there satisfies $V\|w^* S_{ef} u\|_{\mathbb H}\ge c$.

Here and below take $u$ in the input, $w$ in the output.
For justification, repeat the center selection in §3 of that
proof with the full profile $V\operatorname{Tr}(P_x P)$,
where $P_x$ is a site's twelve-coordinate projection. Its mean
is $4q+2h$, and
$\operatorname{Tr}|D_h^{-1}|^2\le C N^2\operatorname{Tr}J^2
\le C V$, where $D_h^{-1}$ in this notation inverts **outside
the entire window**. The polynomial bounds at the retained
centers thus hold simultaneously for the full normalized low
space. The residual of each rescaled low column is bounded at
each fixed offset by $C_x s_0/(2N)$ even when the column mixes
different singular values. The limiting free solutions are
constant by the Fourier and weighted square-sum argument there.
The equation $DD_h^{-1}=1-P$ gives the same free Green column
limit. Apply the [separated insertion (4)](separated_link_quadratic_vertex.md)
to the two limiting constant vectors. In the half Pauli metric
the leading term is
$$
 -\frac{1}{2\pi^2R^3}\,
       w^*(\gamma^\mu\gamma^\nu\gamma^\rho\otimes
                         (\operatorname{ad}_X)^2)u .
$$
The [color fourth moment](rough_quartet_two_link_opening.md)
gives a direction with quaternionic numerator norm at least
$2|u|\,|w|/(5\sqrt{15})$ on these constants. The error is at most
$C R^{-4}|u|\,|w|$. Choose $R$ once, large enough, and use the
fixed metric conversion for both derivatives. The compactness
argument applies to a varying sequence of pairs and centers, so
the constants are common to all unit pairs. The two test axes
can be interchanged for the reverse chirality, or one can take
the adjoint off-diagonal block in the limiting chiral-odd
anti-Hermitian insertion. This proves the two assertions.

We need more than a single active placement. For a placement
at $x$ use the positive multiplication
$B_x=(w_e+w_f)^{1/2}$ of the real openings. For all placements,
$$
 \sum_{\substack{x,y\\\mathrm{placements}}}
       \|B_x D_h^{-1} B_y\|_{\rm HS}^2\le C V,                       \tag{3}
$$
since $\sum_{x\ {\rm placements}}B_x^2\le C1$ and the global
hard square sum is bounded as above. For any **fixed** finite
net of unit pairs, one can therefore choose one placement per
net element with the two properties above and also impose
$$
 \operatorname{dist}(x,y)\ge N^{1/2},\qquad
                 \|B_xD_h^{-1}B_y\|_{\rm HS}\le N^{-1}
                  \quad (x\ne y)                                    \tag{4}
$$
for every ordered pair of chosen placements. Indeed the distance
test removes at most $C V N^2$ ordered pairs and (3) removes at
most $C V N^2$ more. If the net size is $d$, at least $(c V)^d$
ordered tuples qualify before these removals. The excluded
number is at most $C_d N^{-2} V^d$. Thus at least $c_d V^d$
tuples qualify for large $N$. These estimates also prove the
claim when the selected axes and net frames depend on the
field. Only existence is used.

## 3. Additivity in the limit of separated marks

At a chosen tuple use $6d$ raw left coordinates $t=(t_x)$ around
the reference. For one placement write $S(t_x)$ for the fixed-$P$
Schur matrix, and use the same letter for all moving placements.
Let $Y(t)$ denote the larger-from-smaller quaternionic block
of $S(t)(1-S(t))^{-1}$. This matrix is chiral odd and skew
adjoint before taking the rectangular block, by the real graph
identity of the two-link calculation. Its complex entries
continue holomorphically in a fixed polydisc, using the original
complex representation of quaternionic matrices. The adjective
quaternionic below refers to the real parameter slice.

Write $F_{x,N}(t_x)=V(Y(t_x)-Y(0))$. Uniformly on a small
fixed complex polydisc at each single placement,
$$
             F_{x,N}(0)=0,\qquad \|F_{x,N}\|\le C .                   \tag{5}
$$
Indeed $S(0)=PDP$ on $P$ has norm at most $s_0/(2N)$ and
$\|S(t_x)-S(0)\|\le C |t_x|/V$ by the two low legs and the
bounded local hard inverse in the Schur identity. The Cayley
increment differs from the Schur increment by at most $C/(NV)$,
by the inverse identity at norm $C/N$. Cauchy on a smaller
polydisc gives the same bound for any fixed derivative.
Thus the mixed derivative lower bound in §2 passes to (5),
with a smaller fixed $c$. The domain and constants in (5)
are independent of the **later** choice of net size.

For every fixed $d$, on a common smaller polydisc,
$$
        V(Y(t)-Y(0))=
          \sum_{\substack{x\\\mathrm{chosen\ placements}}}
                        F_{x,N}(t_x)+o(1).                           \tag{6}
$$
We verify the estimate uniformly in the selected tuples. The
Wilson contour expansion of $E=D(t)-D(0)$ is a sum of single
placement changes $B_x H_x(t_x)B_x$ plus terms involving at
least two placements. Here $\|H_x\|\le C|t_x|$. Each mixed
term starts and ends at two placement weights, possibly the
same one, and its middle norm has an extra exponential
$e^{-c' N^{1/2}}$. In detail use the Neumann expansion of the
Wilson resolvent around the reference stencil. The first and
last resolvents have summable kernels after multiplication
by the inverse weights at their respective endpoints. At a
change of placement a middle resolvent between the two finite
endpoint sets has norm $C e^{-c' N^{1/2}}$ by (4) and Wilson
locality. All other resolvents have bounded norm. Summing the
geometric series for fixed $d$ proves this assertion.

The Schur increment has the convergent expansion
$$
 S(t)-S(0)=P E P-P E D_h^{-1}E P+
              P E D_h^{-1}E D_h^{-1}E P-\cdots .
$$
At each end $\|PB_x\|_{\rm HS}\le C/\sqrt V$. Within one
placement $\|B_xD_h^{-1}B_x\|\le C$, and a hard transition
between different ones costs at most $N^{-1}$ by (4).
After decreasing the fixed radius depending on $d$, all
contributions with more than one placement thus sum in norm
to $o(1/V)$. Also $\|E D_h^{-1}\|_1+\|D_h^{-1} E\|_1
\le C_d |t|$ by the same localized factors and
$\|B_x\|_{\rm HS}\le C$. This verifies convergence and
preservation of the complementary determinant within fixed
factors on the real slice. Passing from Schur to Cayley
increments as in (5) proves (6).

## 4. A finite Taylor order opens every singular direction

We choose the net in §2. By (5) the first three derivatives of
the single-placement functions on a smaller fixed box are
uniformly bounded, independent of the net size. For each pair
at its assigned placement use the two unit raw directions in §2.
Evaluate the derivative in the first direction at the two
points displaced by $\pm a$ in the second. Their difference,
tested between that pair, has norm at least $2ac-Ca^2$.
Choose $a>0$ fixed small enough that at one point the derivative
has tested norm at least $ac/2$. Choose a finite net of the
two unit spheres fine enough that changing either vector to
a neighbor costs in total at most $ac/4$ in the tested derivative.
The norm bound used here is the **single** placement bound.
The real spheres are in fixed quaternionic dimensions $q,q+h$.

Set
$$
  R_N=(1+V^2Y(0)^*Y(0))^{-1/2},\qquad T_N=VY(0)R_N,\qquad
  A_N(t)=VY(t)R_N .
$$
The first two matrices are contractions and
$T_N^*T_N+R_N^2=1$. We claim that among the full-column minors
of the complex matrix $A_N(t)$ some Taylor coefficient at zero
of total degree at most a fixed $k_0$ has modulus at least a
fixed $c_0>0$, at every qualifying tuple for sufficiently large
$N$. The constants do not depend on the low singular values.

If this fails, take a sequence with all coefficients through
successively increasing orders tending to zero. In orthonormal
quaternionic coordinates take limits $R,T$ of $R_N,T_N$. Take
subsequences for the test directions, choices of signs, and
the single-placement functions in (5), with derivatives on
smaller polydiscs, by their uniform analytic bounds. Denote
their limits by $F_x$. On the small product domain (6) the
limiting map is
$$
             A(t)=T+F(t)R,\qquad
               F(t)=\sum_{\substack{x\\\mathrm{chosen\ placements}}}
                          F_x(t_x).
$$
Every full-column minor vanishes identically there by the
Taylor coefficients. By the identity theorem this remains true
throughout the product of the **single** domains where the sum
defines $F$. In particular the chosen $\pm a$ can be used even
if the joint Schur expansion in (6) required a much smaller
radius. At the point using the chosen sign independently on
every placement, for every pair $u,w$ of unit vectors some
raw derivative satisfies
$$
                  \|w^*(\partial F)u\|_{\mathbb H}\ge ac/4 .          \tag{7}
$$
Only one summand enters each such derivative. The property with
half the bound persists in an open real neighborhood by compactness.

Take a point of maximum quaternionic rank of $A$ in this
neighborhood. The rank is constant locally, and by the assumed
vanishing it is less than $q$. Take a unit $v$ in the right
kernel and a unit $w$ in the left kernel. Then $Rv\ne0$, since
otherwise $Tv=0$ contradicts $T^*T+R^2=1$. The constant rank
condition gives
$$
                      w^*(\partial A)v=0
$$
in every direction. Indeed a nonsingular rank-size submatrix
lets one solve smoothly for a local kernel section through $v$,
and differentiating its equation kills the section derivative
against $w$. This includes rank zero by the constant zero map.
Applying (7) with $u=Rv/\|Rv\|$ contradicts the last display.
Complex rank is twice quaternionic rank on the real slice, so
full-column minors were the correct test. This proves the claim.

## 5. Real integration and comparison with the moving cluster

Take $\rho=1/\beta$. The complex minors just used are uniformly
bounded on the smaller polydisc by (5)–(6) and the contractions.
For the successful minor its quadratic mean norm on the real
cube $t=\rho s$, $|s|_\infty\le1$, with uniform cube probability,
is at least $c'\rho^{k_0}$. Indeed the Taylor polynomial through
$k_0$ has a coefficient of modulus at least $c_0\rho^{k_0}$,
and its coefficient norm is bounded by a fixed multiple of its
quadratic mean norm by finite-dimensional norm equivalence.
The tail is at most $C\rho^{k_0+1}$ by Cauchy. The minor is
bounded above in modulus by a constant, so its **first**
absolute moment is at least $c''\rho^{2k_0}$. By Cauchy–Binet
the same lower bound holds for the mean of
$\det_{\mathbb C}(A_N^*A_N)^{1/2}$.

Let $s_j(t)$ be the $q$ quaternionic singular values of $Y(t)$
on the real cube. The two sides of the Cayley matrix are
$Y(t),-Y(t)^*$ and there are $2h$ additional zero directions.
The product of square roots of the singular values of $S(t)$
after deleting $2h$ zeros is exactly
$$
     \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                \frac{s_j(t)^2}{1+s_j(t)^2}.
$$
By the determinant of the right factor $R_N$ we have
$$
 \det_{\mathbb C}(A_N^*A_N)^{1/2}
   =\prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                 \frac{s_j(t)^2}{s_j(0)^2+V^{-2}} .
$$
Indeed each $s_j$ is repeated twice in the rectangular complex
matrix. Here $s_j(0)^2=\sigma_j^2/(1-\sigma_j^2)$, and
$s_j(t)\le C/N$. It follows that the real mean of the Schur
product is at least
$c\rho^{2k_0}\prod_j(\sigma_j^2+V^{-2})$.

In the full block elimination the lower and upper triangular
factors and their inverses are identity plus bounded-rank
perturbations of norm at most $C_d |t|/\sqrt V$ by §3 and the
two estimates $\|D_h^{-1} B_x\|_{\rm HS}\le C$,
$\|B_xP\|_{\rm HS}\le C/\sqrt V$. All their exterior powers
cost at most a fixed constant. Use the top $12V-2h$ power on
the full matrix to read $p_{\rm red}^2$. At a real displacement
the index stays fixed by the Wilson gap. The complementary
compression remains invertible and its determinant magnitude
to power one half stays within fixed factors of
$p_{\rm hard}(0)$. Thus the mean lower bound on the Schur
product applies to $p_{\rm red}$ with an extra factor
$c p_{\rm hard}(0)$, even if extra zeros occur at some points.

For the upper bound on the **moving** lifted product in (2),
allow a fixed enlargement of the real cube and restrict to
fields tested by (2). The product of their largest $12V-4q-2h$
singular values is within fixed factors of the corresponding
product for the block diagonal matrix by the exterior estimate.
The smallest complementary singular value is at least
$g/(4N)$ by the preconditioned bound of §3, whereas
$\|S(t)\|\le C/N$. Therefore replacing up to $4q+2h$
complementary factors by larger low ones costs at most a
constant. The moving hard product is at most $C p_{\rm hard}(0)$.
For the bottom singular values, the ordered singular values of
the full matrix are at most a fixed multiple of those of the
diagonal factors together, by the triangular operator norms.
The bottom $4q+2h$ of that union are in turn at most the
corresponding ordered values of $S(t)$ alone. Since
$\|S(t)-S(0)\|\le C/V$, each moving paired singular value
in (2) is at most $C(\sigma_j+1/V)$ with the reference ordering.
This proves the whole upper comparison, including crossings
between low quartets.

All affected faces have fixed positive collar margin and there
are finitely many of them. The gauge density changes by a
bounded factor since $(1+\beta)\rho$ is bounded. In the $6d$
real coordinates the Haar Jacobian has fixed positive upper
and lower bounds. For each fixed tuple and exterior, cover the
qualifying references by the same maximal separated set
argument as in §2 of the real openings. Disjoint inner cubes
supply the lower bound and enlarged cubes cover the event.
The two Haar volumes have a bounded ratio. The integral of
the left density of (2) over the qualifying references is
thus at most $C\beta^{2k_0}$ times the original integral of
$p_{\rm red}$ on that fiber in the given sector. The qualifying
sets can be taken measurable in the completed Haar space
by projecting finite-dimensional tests on frames and axes.
All comparisons hold for every exterior with no choice of
frame entering the integrated reference density.
Sum over at most $V^d$ tuples and divide by $c_d V^d$ by §2.
This proves (2).

The comparison lifts the paired quartets at the inverse number
of fine sites. It does not lift the protected excess. The
co-presence and trace conditions in (1) and the charged
normalization remain to be controlled in the physical integral.

Signed by OpenAI Codex GPT-6 /root.
