# Two transverse quartets with a gap for translated copies

Use the [fixed inputs and conventions](README.md). We construct actual fine fields. No interacting distribution is replaced by random independent links. An auxiliary product law below serves only to prove existence in the interior of the real support.

## 1. Reflection on a four-sign torus

Use coordinates on the cover and $T_j=-i\sigma_j/2$. Put
$$
 g(x)=\exp(\pi\textstyle\sum x_\mu\,T_3/n),\quad h=\exp(\pi T_3),
 \quad R=\operatorname{Ad}h=\operatorname{diag}(-1,-1,1),\quad
 U_\mu(x)=g(x)e^{A_\mu(x)}g(x+\hat\mu)^{-1}.
$$
The Lie coordinates have transition $R$ in every direction. Then $U$ is a periodic fundamental link array in the trivial center background. This is a parametrization, with no change to the measure. A gluino in the moving adjoint frame has transition $-R$, so the first two colors are periodic and the third is AP on **every** axis. The transformed link adjoins by $\exp A$ in this frame. In particular a constant first-color column here represents the appropriate combination of the two charged AP plane waves in laboratory coordinates. Color contraction with the clover transforms back identically. One can check the identity directly on the seam using $g(x+n\hat\nu)=g(x)h$. Choose a small open product ball around $A=0$ in real coordinates. All plaquettes are well inside the collar and the Wilson sign is analytic.

Restrict the centers temporarily to the linear subspace
$$
                 A_\mu(-x-\hat\mu)=-A_\mu(x).                    \tag{1}
$$
Site inversion $I$ on the twisted spinors takes each forward hop into its backward hop. Polar calculus gives $IDI=D^\dagger=\Gamma D\Gamma$ and $I$ commutes with $D^\dagger D$. At zero potential the kernel comprises the constants of colors 1 and 2, dimension eight complex, four in each chirality, all $I$-even. There is a positive next gap at each fixed $n$. In a neighborhood in (1) take the isolated eight-dimensional small subspace. Its odd rank stays zero and its chiral ranks stay four. Thus $D$ is self-adjoint there. The half-overlap identity $D+D^\dagger=2D^\dagger D$ forces all eight heights to be exactly zero. This uses neither a physical gap uniform in $n$ nor a periodic gluino law.

The minors giving rank at most the dimension of each chiral input minus four for $D|_\pm$ vanish identically on the connected small-link ball in (1), by real analyticity. Consequently at least four zeros of each chirality persist everywhere in that ball. Exact minimal rank loss is open dense by the other minors at the origin. At a minimal center take the nearby eight-dimensional spectral subspace of $D^\dagger D$ **allowing arbitrary link variations**. Use paired orthonormal chiral frames there, for instance the polar transport from the center. The spin reality is that of [quartet §2](../quartet.md). In those frames set
$$
                  B=\big((D-D^\dagger)/2\big)_{-+}
                       \in M_2(\mathbb H).                         \tag{2}
$$
We prove that the real derivative of $B$ in all link variables has rank 16 on an open dense set of minimal centers for all sufficiently large admitted $n$.

## 2. Calculating the opening rank

Write $\theta=\pi/n$ and use $z=\theta x$ for this calculation. Use the Weyl basis $q=(1,i\sigma_1,i\sigma_2,i\sigma_3)$ for the lower-left blocks of the four gammas, reversing one physical axis if required by the chirality convention. This frame change may be made in all potentials and Fourier vectors below. It preserves the four signs. Write $q(v)=\sum q_\mu v_\mu$. A constant potential in color 3, differentiated in the four directions, gives the four quaternion directions times the real skew matrix on the constant colors, up to the common nonzero factor $\theta/2$. We differentiate potentials of size $\theta$.

For the other twelve directions take three vectors $w_r=(1,0),(0,1),(1,1)$, $r=0,1,2$. For each $r$ use two frequencies
$$
       p_{ri}=(1+2r,1,1,(-1)^i), \qquad i=0,1 .
$$
The six are distinct up to sign. Choose planar color $b_r$ so the row into the third color under $\operatorname{ad}_{b_r}$ is $w_r^T$. Use as center, multiplied by $\lambda\theta$, the sum of the six sine potentials in direction $i$, color $b_r$, frequency $p_{ri}$. On bonds frequencies are evaluated at midpoints. These are legal twisted potentials and obey (1). For each mode take two unrestricted cosine variations in directions $j=2,3$ with the same color, multiplied by $\theta$. At $\lambda=0$ their first compressed derivatives vanish. Their derivatives in $\lambda$ at zero, after division by $\theta$, tend up to a common nonzero factor to
$$
     w_r w_r^T\otimes
       \frac{q_i q(p_{ri})^\dagger q_j-q_j q(p_{ri})^\dagger q_i}
            {|p_{ri}|^2}.                                        \tag{3}
$$

Here is the calculation. Use $S=(D-D^\dagger)/2$. In differentiating the compression at a center with $D=0$ on the small space, frame derivatives disappear in the first variation. The mixed derivative has a direct second derivative and the two derivatives of the center frame. The direct term is $O(\theta^2)$ by the Wilson resolvent contour and bounded shifts. For a first frame derivative the exact equation is $D_0 V'=-D' V_0$ on the complementary space, with constant projection of $V'$ zero in the polar frame. Only the two third-color frequencies $\pm p$ occur for each sine. On these modes and the constants the free operator is $\theta\gamma\cdot\partial_z/2+O(\theta^2)$ and the first variation for a potential $\theta a$ is $\theta\sum\gamma_\mu\operatorname{ad}_{a_\mu}/2+O(\theta^2)$ between the indicated modes. Indeed the symmetric part of the Wilson hop has zero linear term at zero momentum, the skew part has the displayed derivative before the half factor, and the derivative of the polar part at $-1$ keeps precisely that skew part. These expansions have bounded remainders for this fixed frequency list by the contour formula between the two Fourier blocks. In particular the derivative of the frame is computed to error $O(\theta)$ by inverting $\gamma\cdot\partial_z$ on those frequencies.

In the compressed derivative this gives the two cross terms of
$-\gamma\cdot\operatorname{ad}_{a}\,(\gamma\cdot\partial_z)^{-1}\gamma\cdot\operatorname{ad}_{a}$
between a sine and a cosine, with overall half factor. The inverse maps cosine to sine times $\gamma(p)/|p|^2$, sine to minus cosine times the same matrix. The averages of both squares are $1/2$, and the product of color maps is $-w_rw_r^T$. This proves (3), including the **difference** between the two orders. All uses of this expansion precede any $n$-dependent choice of nonzero small $\lambda$.

In real quaternion coordinates the four numerators at fixed $r$, divided by two, in order $(i,j)=(0,2),(0,3),(1,2),(1,3)$, are
$$
 (0,-1,0,1),\quad (0,1,-1,0),\quad
 (-1,0,0,-p),\quad(-1,0,p,0),\qquad p=1+2r .
$$
They span four dimensions. The three outer products span real symmetric color matrices. Together with skew color from the constants the rank is 16. For sufficiently large fixed $n$ this remains true for the exact derivative columns after dividing the last twelve by $\lambda$ and taking $\lambda\to0$, hence at some nonzero centers. There is no interchange of a small-parameter limit and a gauge integral.

For density throughout (1) use the frame-free map
$\dot A\mapsto P_-\dot S P_+$ with the chiral kernel projections. Its real rank at a minimal center is exactly the rank just computed. On the minimal locus each projection has entries analytic after multiplying by the first nonzero coefficient of $\det(D^\dagger D|_\pm+z)$ at zero, by the adjugate formula for $z(D^\dagger D|_\pm+z)^{-1}$. This uses a fixed coefficient index four. Hence after clearing denominators a nonzero real minor continues analytically across higher loss. This proves the density claim without assuming connectivity of the minimal locus.

## 3. R5 translation tests at the same centers

Fix any constant $\kappa>0$ in the test of R5 §3. Call a site successful for offset $h'\ne0$ if the two adjoint plaquettes $P_i$ in planes $01,23$ there and their translates $Q_i$ satisfy
$$
       \sum_i\|P_i M-M Q_i\|_2^2 >
             (\kappa^2/\beta)\|M\|_2^2\quad(M\ne0),                \tag{4}
$$
and the vector version with right action one. We use strict inequalities. This condition is unchanged by separate base frames. We can impose it at strictly more than half the sites of **every** R5 box for **every** nonzero displacement while retaining (1) and the generic ranks above.

In the twisted frame choose independent uniform vectors in the ball of radius $L_*/\sqrt\beta$ on inversion orbits of bonds, assigning the other bond by (1) including the transition signs. Here $L_*$ is a sufficiently large fixed number independent of the blocking radix. There is no fixed bond since $2x=-\hat\mu$ has no solution. All these fields lie strictly inside the original small-link ball after delay. This product experiment only proves nonemptiness.

For each offset exclude sites where one of the two bounded plaquette neighborhoods meets the reflection of either. There are $O(1)$ such sites globally for that offset, since $2x$, $2x+h'$ or $2x+2h'$ must be within a fixed distance of zero modulo $n$. For each remaining site choose in each left face a bond absent from its translate. The two choices are from distinct orbits and do not occur on any right face. This includes overlapping translated neighborhoods. Expand the four rotations to first order in $L_*/\sqrt\beta$ with a uniform quadratic error. The limiting infinitesimal test uses skew matrices for the four curls of the unit-ball variables. Given the others, the two left vectors have independent densities and the right ones are fixed. Almost surely the left vectors are nonzero and nonparallel and each has length different from its right counterpart. In a common intertwiner the first equation then forces its range onto the first left axis by the skew spectra. The second equation forces the range onto the other axis. Thus only zero survives, also for the column test. The minimum joint singular value is positive almost surely. There are only finitely many local patterns of shared edges and transition signs. Taking $L_*$ large and then $\beta$ large makes the probability of failure of either strict test below any fixed $\rho>0$, uniformly in all those patterns.

Dependencies in a box have uniformly bounded degree. Overlap of bond orbits requires a second site within fixed distance of one of finitely many translates or reflections of the first, with shifts determined by $h'$. If at least half the $v$ sites fail, a greedy choice gives at least $c v$ independent failures after the exceptions. This costs at most $2^v\rho^{cv}$. With $\rho$ sufficiently small it beats all $n^8$ box and displacement choices since $v\gtrsim y^{3/2}$ and $\log n=O_d(y)$. The strict tests thus hold on a nonempty relatively open set in (1). Intersect with the open dense rank conditions here and in [the current calculation](currents.md). The tests persist on a full-dimensional neighborhood after opening. This verifies the actual geometric complement of R5's event. Its probability bound is unnecessary here. Other exclusions, in particular tests against reflected copies, might still discard these neighborhoods at small integrated cost.
