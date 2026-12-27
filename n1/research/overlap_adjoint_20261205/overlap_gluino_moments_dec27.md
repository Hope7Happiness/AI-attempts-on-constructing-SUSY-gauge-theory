# The two measured contacts and the summations by parts at short distance

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Window (1)–(6)](overlap_gluino_window_dec27.md)
  **143292b31c0dcf22f2c15ca0c69f3e392a8d90aa**.
* [Short (5)–(9), (16)–(25), Lemmas 3–4](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Free (4), (22)–(24)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Fields (1)–(5)](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Columns §§1–2](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Equations §3](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Spin history §§2–3](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Phase (1)–(2)](overlap_current_phase_dec25.md)
  **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**.
* [Supercurrent (3)–(7), (9)–(11)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Detector (2)](overlap_curvature_gauge_dec27.md)
  **69042975e1d9bbeacd82ed3324b76ff3aa3908df**.
* [Projection (1)](overlap_curvature_projection_dec27.md)
  **dc0b08dd826d19f136e698d31c973742f24b7e44**.
* [Charges (1)–(4), Lemma 1](overlap_physical_charges_dec25.md)
  **3748d6370edb846beba2f360eb611057151418b2**.

Keep the hypotheses and the two scales of Window.
We evaluate Window (4) on the four free null rows
of Projection (1). Use $V_E=(0,0,1,0,1)$ for
$\gamma(F)\cdot\slashed\partial X_-$ and
$V_S=(1,0,0,0,0)$ for $S$ on the **positive**
profile derivative. Here $\slashed\partial$ uses
the Euclidean Clifford matrices, and the equation
for the first row is the reading in Supercurrent
(11). Write $V_1,V_2$ for the first two rows
of Projection (1), the profile derivative plus the
divergence for $S,T$ respectively. These are
spin multiplicities. No normalization of the
interacting equations is made here.

Take $f_A$ one on a neighborhood of the support of
$g$ in Window (3), supported at a positive distance
from the support of $h$. Use the reverse conditions
for $f_B$. The same spin components are kept on both
tests. Write $D$ for the free field-order flux of
$S$ around the first observation, paired with the
second, with these profiles in continuum units.
Then
$$
 \boxed{\displaystyle
 \lim_q
 \begin{pmatrix}
 H_q(V_E;f_A)&H_q(V_S;f_A)&H_q(V_1;f_A)&H_q(V_2;f_A)\\
 H_q(V_E;f_B)&H_q(V_S;f_B)&H_q(V_1;f_B)&H_q(V_2;f_B)
 \end{pmatrix}
  =
 \begin{pmatrix}
   -D&D&0&0\\
    0&-D&0&0
 \end{pmatrix}.}                                                   \tag{1}
$$
For suitable spin components and smooth profiles $D\ne0$.
The estimates below give an error at most
$$
 P_q^C\frac{1+\log M}{M}
 + P_q^C M^C\big(M_{0,q}^{-14/5}
                +L^{-K/20}+\varepsilon_q^2\big)                    \tag{2}
$$
for every entry. In (1) the finer limits are already
taken, and $q$ runs through the interior of Short §1.

## 1. The flat quadratic form at a root

Consider $F'_s$ of Window §2 on the cover, with a
field of weight $w$ on its given profile. Strip the
factor $M^{w-4}$ at each root. By Short (24) this
leaves the open image with prefactor $M_{s,t}^{w-4}$.
Write an axial link as the strip of curls in Short
(17), with the linear orientation signs. For each slot
of the regular spin letter include its band projection
in the coefficient. This does not change the mixed
reading of Window §4. Each term now evaluates

* the profile at the root plus a descendant displacement
  $\delta$ in $s$ units,
* a unit oriented curl at integer offset $\xi$ from the
  root, indexed by its initial corner,
* a spin component at integer offset $\eta$.

For each pair of slots let $H_{\xi,\eta}$ denote the
linear functional of the descendant test, with the
chosen spin and plane indices suppressed. The
coefficients are the same at each root by translation
on the cover. The descendant offsets lie in a fixed
ball. For each fixed integer $m\ge0$ one has
$$
 \sum_{\substack{\xi,\eta\\\mathrm{slot\ offsets}}}
 (1+|\xi|+|\eta|)^m\,\|H_{\xi,\eta}\|
       \le P_q^C .                                                \tag{3}
$$
Here the dual norm is for smooth tests in the mesh
units on that ball, with the fixed number of profile
derivatives in Columns §1 or any larger fixed number.
In particular no absolute sum over arbitrarily fine
descendant point masses is asserted.

To prove (3), apply the proof of Short (25) at $s$.
For one label use the actual mesh as in Equations §3.
The open image and the linearized stencil have the
same readings through weight $w$, including the
profile monomials. With one parent sum the unread
remainder, divided by $M_{q,l}^{w-4}$ at level $l$,
costs at most $C_j/L$ times the preceding divided
remainder plus $C_j$. Indeed the factor is
$C_jL^{4-(w+1)}L^{w-4}$ from Columns (2)–(3).
The test is read inside the coefficient norm there.
Consequently this bound is on a profile functional
at the given root. Changing profile units back, if
needed, costs only powers of $b_s$ here. Short (17)
extracts the quadratic coefficients at zero background
with their slot moments. Evaluation of a coefficient
and the fixed derivatives used for extraction are
linear on this same space of tests. The supremum
over the tests is inside the coefficient sums in
Columns §1. Equivalently one can recover an individual
pair by one link direction on the common box and
one spin argument there. There are at most
$C(1+b_s)^8$ choices up to distance $C b_s$.
The strip expansion and extra fixed moments on this
box cost at most a further power of $1+b_s$.

For the longer coefficients use Short (16),(19)–(21)
on the open calculation, allowing the crude
$P_q^{CK}L^{CK}$ bound. Here one may even sum the
absolute descendant costs from $t$ before using
the exponential tail, since the factor for their
count is at most $L^{8K}$. The projections have
the exponential kernel bounds of Spin history.
Take the truncation radius a fixed sufficiently
large multiple of $b_s$, so the strip and projection
tails with any of these fixed moments cost at most
$P_q^{CK}L^{CK}t_q\le\varepsilon_q^3$, by the
tail estimate before Short (22). This argument also
controls the difference between a local extraction
and the full cover coefficients. It proves (3).
Below we discard such tails at a cost included in
the second term of (2).

**Readings.** At weight $7/2$ the constant plane
and spin test gives the indicated current. At
weight $9/2$ the constant and first profile
moments with constant plane and spin are zero.
The first spin moment is the coefficient of the
ordinary spin derivative in the polynomial being
tested. The first curl moment reads its curvature
derivative on closed affine two-forms. These
statements use the sum of $H_{\xi,\eta}$ on the
indicated monomials. To see the factors, a polynomial
of weight $w$ read upwards from $s$ contributes
$M_{s,t}^{-w}$ in the principal term, by the
polynomial test in Short (24). The number of children
is $M_{s,t}^4$. Thus
$$
   M_{s,t}^{w-4}M_{s,t}^4M_{s,t}^{-w}=1 .
$$
Lower tests vanish on the starting stencil at each
descendant by Fields (5). The weight on a reading
with one curl of $y$ and one letter in Fields (3) is
$t_s\sqrt{\beta_q}\,h_s$. It occurs on both sides
of the reading and cancels when reading the actual
unit slots. For a constant spin test the wrong band
vanishes at momentum zero. For an affine one its
wrong component can only give a constant in the
correct band by differentiating the projection.
That constant has zero reading at weight $9/2$.
This proves the stated moments, with the already
allowed error for truncated entries.

**Closed curls.** For unit link integrals of a
radial potential, the unit curl of an affine test
is its value at the plaquette center by Stokes'
formula. At weight $9/2$ the half-plaquette offset
multiplies the zero constant moment for that plane,
so one can read $\xi$ from the initial corner.
For each fixed spin component, the difference between
the first curl moment and a representative of the
desired derivative vanishes on the kernel of exterior
differentiation from affine two-forms to constant
three-forms. It is a linear combination of the four
alternating triple coefficients. For each ordered
triple $i<j<k$ with coordinate labels, use the
forward difference $\Delta_i$ by one unit to write
$$
   \Delta_i(\mathrm dy)_{jk}
   -\Delta_j(\mathrm dy)_{ik}
   +\Delta_k(\mathrm dy)_{ij}=0 .                                   \tag{4}
$$
These are identities on every discrete potential.
Multiplying (4) by the spin at the root and the
profile there changes precisely that moment in a
representative, with zero constant, descendant
and spin moments. The coefficients are bounded by
(3) and fixed finite-dimensional linear algebra.
We may thus use zero curl derivative for $V_E$
and the ordinary product rule for $V_1,V_2$ on
arbitrary smooth test arrays. No Maxwell equation
has been used to remove a contact.

## 2. The three lines

Use Window (5). In the connected flat value the spin
line joins the physical root to $A$. The curvature
at each of these positions joins one of the two
slots of $B$. The alternative contraction of the
two slots of $B$ is precisely the disconnected
partition removed in (4) of Window. In the units
of the profiles write $x,y,z$ for the root and
the sites of $A,B$ respectively, on a grid of mesh
$1/M$. Use a grid measure $M^{-4}$ per position.
For one pairing write $U_M$ for the mixed spin
kernel times $M^3$ in field order, $K_M$ for the
unit-curl to clover kernel times $M^4$ and $L_M$
for the clover to clover kernel times $M^4$.
These are just the contractions at level $s$.
Thus the factor outside the three grid integrals is
$$
         M^{12}M^{-3-4-4}M^{w-4}M^{-1/2}
        =
        \begin{cases}
           M,&w=9/2,\\
           1,&w=7/2 .
        \end{cases}                                                \tag{5}
$$
The test factor for weight $9/2$ is
$$
  H_{\xi,\eta}\big[\delta\mapsto f(x+\delta/M)\big]\,
       g(y)h(z)\,
  U_M(x-y+\eta/M) K_M(x-z+\xi/M) L_M(y-z) .                        \tag{6}
$$
Sum the slots, spin and color with the given stencil
coefficients and adjoint metric. At weight $7/2$ put
the indicated scaled derivative of $f$ in (6).
The shifts refer to integer corners, with any clover
averages in the kernels.

Off a fixed neighborhood of the origin each rescaled
kernel and its first two rescaled differences agree
with the free kernel and the corresponding derivatives
up to $P_q^C/M$ on the compact regions used below.
This follows from Short, Lemma 3(d), including the
analytic correction of Window §4. For a forward
difference in place of a centered one the symbol
$e^{\mathrm i p_i}-1$ has the same linear term and
a remainder of order two with symbol derivatives,
so the Fourier proof there gives the same statement.
A shift by a fixed half-plaquette has this error too.

On bounded sets the absolute grid integrals about the
near endpoint obey
$$
 \begin{aligned}
 M^{-4}\!\!\sum_{\substack{|n|\le C M\\s\text{-lattice offsets}}}
        |U_M(n/M)|&\le P_q^C,\\
 M^{-4}\!\!\sum_{\substack{|n|\le C M\\s\text{-lattice offsets}}}
        |K_M(n/M)|&\le P_q^C(1+\log M).
 \end{aligned}                                                    \tag{7}
$$
Indeed the unscaled bounds are $P_q^C(1+|n|)^{-3}$
and $P_q^C(1+|n|)^{-4}$, including the origin by
the symbol bounds of Short §5. The number of
sites in a unit radial layer of index $l$ is
bounded by $C(1+l)^3$. Moreover $U_M$ on a smooth
compact test agrees with the free distribution
of Charges (1) to within
$P_q^C(1+\log M)/M$ times the $C^1$ norm. The
origin and its adjacent cells cost $P_q^C/M$,
since the free singularity is locally integrable.
In every other cell at index $l$ the covariance
error and the derivative error of cell evaluation
are bounded after summing the layer by
$P_q^C/(Ml)$. This also bounds the analytic spin
terms, whose entire absolute integral costs
$P_q^C/M$. No distributional choice of an extension
of the degree-four curvature kernel at zero is
needed below.

## 3. Holding the singular line fixed

First take $f_A$. Shift the **summation variable**
from $x$ to $x+\eta/M$, keeping the name $x$ after
the shift. The two factors that change, besides
the fixed spin line, are now
$$
       f(x+(\delta-\eta)/M),\qquad K_M(x-z+(\xi-\eta)/M).
$$
The second argument stays a fixed distance from
zero for the retained offsets, by (2) of Window
and $b_s\le P_q^C$. Expand this product to first
order. The constant is $fK_M$, and the coefficient
of $M^{-1}$ is
$$
 ((\delta-\eta)\cdot\partial f)K_M+
            f\,(\xi-\eta)\cdot\partial K ,
                                                               \tag{8}
$$
where $K$ is the free far kernel. For the first
term of (8) one can replace $K_M$ by $K$. The
dot on displacement components denotes evaluation
of a differential on that displacement. The grid
expansion follows by telescoping along the integer
shift and using the rescaled second-difference
bound, so it does not require an interpolation of
$K_M$. Its remainder before (5) is bounded by
$P_q^C(1+|\eta|+|\xi|)^2/M^2$ in the test norm
of (3). For the profile factor take the Taylor
remainder also after differentiating in $\delta$.
Derivatives of order two and higher carry at least
$M^{-2}$ already, and the ball of $\delta$ is fixed.
This is why (3) suffices for (8).

At weight $9/2$ the constant cancels by §1.
On $V_E$ only the $\eta$ moment remains. Thus (8)
gives **minus** the derivative of $f K$ contracted
with the spin derivative coefficients of $V_E$.
By (3), (5) and (7) the total Taylor error costs
$P_q^C/M$, besides the long entries. Use the
weak spin comparison after (7). The two remaining
grid sums give ordinary Riemann errors of size
$P_q^C/M$, by differentiating the smooth factors
after translating the spin singularity to zero.
The resulting integral is exactly the distributional
derivative of the free spin line, with the whole
$f K$ as test. In particular it includes the
derivative on the far curvature when moving the
derivative off the spin line.

For $f_B$ instead shift $x$ to $x+\xi/M$.
Now the near curvature is fixed. In place of (8)
we have
$$
 ((\delta-\xi)\cdot\partial f)U+
              f\,(\eta-\xi)\cdot\partial U ,                       \tag{9}
$$
where $U$ is the free far spin kernel. Keep the
unexpanded $U_M$ in the zeroth term until its
cancellation. On $V_E$ only the $\eta$ term
in (9) survives. It gives $f\,\slashed\partial U$
in the given order, zero off the spin diagonal.
The error in the smooth calculation costs
$P_q^C/M$ after (5). Its absolute integral against
the fixed near line is bounded by the second line
of (7), giving (2).

For either $V_1$ or $V_2$ the divergence part has
one derivative on each of the two slots by the
product rule, added with the same current tensor.
In (8) the $+\xi$ and $-\eta$ contributions on
the kernel cancel and the remaining term is
$-(\partial f)K$. In (9) the $+\eta$ and $-\xi$
contributions on the kernel cancel and the
remaining term is $-(\partial f)U$. At weight
$7/2$ only the constant term in the shifted
product is needed. By (5) the positive profile
derivative gives precisely the opposite term
in both cases, with error (2). This proves the
last two columns of (1), including the collision
with the measured curvature.

## 4. Value and sign

In Charges (1)–(3) the free spin pair in field
order is $-\kappa\slashed x\,\mathsf C^{-1}/|x|^4$,
where $\mathsf C$ is the charge matrix and
$\kappa=1/\pi^2$. Its left Dirac derivative is
$-2\pi^2\kappa\,\mathsf C^{-1}\delta_0$, by the
area $2\pi^2$ of the unit three-sphere. Thus the
first entry of (1) is minus the flux from the
letter variation $c_1\gamma(F)\mathsf C^{-1}$
with $c_1=2\pi^2\kappa=2$. The flux at the
first curvature vanishes by (3) of Charges and
the free spin equation on the chosen duality.
Equivalently in this pairing it would have no
spin line to the separated observation.

For $V_S$ the support of $\partial f$ is separated
from both measurements. The zeroth moment of §1
and the ordinary off-diagonal limits give the
free flux directly. The sum for the two tests is
zero. Indeed $f_A+f_B$ equals one near both
supports. By conservation off these supports
one may replace the sum by a cutoff equal to one
on an expanding ball. On its outer annulus of
radius $R$ the two current lines cost $C R^{-7}$,
the derivative costs $C/R$ and the volume costs
$C R^4$. This proves the two signs for $V_S$.

Finally use the axis $x=R e_4$ in the covariance
between the two observations. In the supplied
orthonormal coordinates,
$$
 \partial_i\partial_j |x|^{-2}
       =R^{-4}(-2\delta_{ij}+8\delta_{i4}\delta_{j4}).
$$
Here $\delta_{ij}$ is the Euclidean metric.
By Free (4) the same-plane curl covariance per
color is $4/(\pi^2 R^4)$ for spatial planes
and $-4/(\pi^2 R^4)$ for planes containing axis
four. Different unordered planes give zero there.
Consequently the $F_{+,1},F_{-,1}$ entry for the
partition $12,34$ is $8/(\pi^2R^4)$, and the
entry between the first and second partitions
is zero. The coefficient of $F_{+,1}$ in the
plus block of $\gamma(F)\mathsf C^{-1}$ is the
restriction of $\gamma_1\gamma_2\mathsf C^{-1}$
there. Choose one nonzero matrix entry
$(\alpha,\beta)$ of that invertible block.
The spin output is $\alpha$ and the letter in
$A$ has component $\beta$. The point integrand
of $D$ at these two centers is
$$
  2\cdot3\cdot c_1
      \left(\frac8{\pi^2 R^4}\right)^2
       (\gamma_1\gamma_2\mathsf C^{-1})_{\alpha\beta}
  =\frac{768}{\pi^4R^8}
       (\gamma_1\gamma_2\mathsf C^{-1})_{\alpha\beta}\ne0 .
                                                               \tag{10}
$$
The first factor counts the two pairings with
the square, the next the three adjoint colors.
Self-contractions of the square do not enter.
Choose small disjoint balls about the centers
on whose product the integrand differs from (10)
by less than half its modulus. Nonnegative smooth
profiles supported there, each with positive
integral, give $D\ne0$. Reflection uses its
own spin order, opposite dualities and the
reflected matrix element. It gives the same
nonvanishing for the other output.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
