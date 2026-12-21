# Smooth and alternating tests of the full cubic overlap contact

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap E07 and D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **dfc756a0486892f97da2446a001cd213e541db0a**.

## 1. The physical test

Use [the full physical product (1)–(4)](overlap_defect_products_dec21.md)
at **e0e161f38a770265ed91faa5ddb705a0b3b2a3c3**, with $m=0$,
$r=1$, $k=3$, $l=0$, $a=1/N$ and $V=N^4$. Thus $B(x)$ is the
complete Ward breaking, followed by three contact-prescribed
equations. For displacement $y-x$ take the lift $d$ with entries
in $[-N/2,N/2)$. Let $T(x,y)$ carry the adjoint color at $y$
back to $x$ on the shortest coordinate-ordered path with the
spin seam sign. We also use the arithmetic mean over the 24
orders. Each term uses the actual path. For the $j$th equation
use a spin column $v_j$ of norm at most one and the row
$$
                v_j^T C [T(x,y_j)D\lambda(y_j)]^{i_j} ,
$$
where the transport acts on the output of $D$ at $y_j$.
Contract the three color outputs with $\epsilon_{i_1 i_2 i_3}$
in the oriented $T_i=-\mathrm i\sigma_i/2$ frame,
$\epsilon_{123}=1$. Use $h$ for one common scalar gauge
spectator with $|h|\le1$. Denote the resulting physical
spin column by $\mathcal B(\Phi)$ with joint test
$\Phi(x,y_1,y_2,y_3)$. Its prefactor before the four site
sums is $a^{-1/2}a^{9/2}/g=a^4/g$. The three equation rows
and the breaking together have even spin parity at $x$.

For smooth periodic tests of the transported fields,
$\Phi=\phi(ax,ay_1,ay_2,ay_3)$, one has
$$
        \|\mathcal B(\Phi)\|
              \le C g\left(g^2\|\phi\|_\infty
                                    +a\|\phi\|_{C^1}\right).         \tag{1}
$$
For the arithmetic mean of paths in each row and
$\beta=3\log N/\pi^2$ this sharpens to
$$
       \sup_{\|\phi\|_{C^1}\le1,\ |h|\le1}
                       g^{-3}\|\mathcal B(\Phi)\|\longrightarrow0.  \tag{2}
$$
In contrast to a smooth test, for $\Pi=(\pi,\pi,\pi,\pi)$ take
$\Phi=e^{\mathrm i\Pi\cdot(d_2+d_3)}$. In the donor spin basis
let $v_1=e_1,v_2=e_2,v_3=e_3$ be the first three coordinate
columns. For either path choice,
$$
 \boxed{\displaystyle
       \left\|\mathcal B(\Phi)-\frac{6g}{7}
                         \langle h\rangle_0 e_3\right\|\le Cg^3 .} \tag{3}
$$
Here $\langle\cdot\rangle_0$ integrates $p_0\,d\mu_\beta/Z_0$.
In particular the power of $g$ in the unrestricted bounded-test
estimate is sharp already at one breaking. The alternating test
has no uniformly bounded physical first derivative.

## 2. Local comparison including both kernel ends

At a fixed $x$ use $\mathcal X_{\mu i}$ for the sum of its
outgoing and transported incoming derivatives in
[the physical force §1](overlap_physical_force_dec21.md).
By (3) of the product proof the field ordering sign is $-1$.
The original cubic $-g^2/4$ gives $+g a^4/4$ including the
physical factor. In the determinant each row $v^T C$ evaluates
against $C^{-1}$ to $v^T$. A term with one permutation assigns
one column to $\gamma_\mu\lambda_x^i$, the other two to
$\lambda_y^TC(\mathcal X_{\mu i}D)(y,z)\lambda_z$. The two
path transports are transposed when inserted into these slots.
The third path, to the outer slot, is the identity. Sum over
$y,z$, axes, the three generator components and all six signed
permutations with the given color contraction. This is the
whole coefficient. The equation subtraction eliminates all
linear terms and all terms involving its self-pairs. No
fermionic inverse remains.

For the $n$th binomial term of the kernel write $q=1023/1024$
and $R=2n+2$. Its marked coefficient at each pair of sites
has norm at most $C q^n$ by the product proof. For $R<N/8$
every marked walk stays in the lifted cube of radius $R$
about $x$. A seam crossing on that lift is removed by the
spin signs in the two external transports. Compare the resulting
finite coefficient with that on the infinite flat lattice.
For this comparison set every site frame in the cube by the
coordinate-ordered path from $x$, with root frame fixed.
Write $\delta$ for the largest transformed fundamental link
chord to identity inside the cube. Interchanging coordinate
runs one step at a time fills each loop consisting of a root
path, an edge and the inverse root path. The two paths differ
by sliding one step through at most $4R$ steps, followed by
possible inverse cancellation. By bi-invariance,
$$
 \delta\le C\sum_{\substack{f\ {\rm faces}\\{\rm in\ cube}}}|1-U_f|,
 \qquad
 \delta^2\le C R^4\sum_{\substack{f\ {\rm faces}\\{\rm in\ cube}}}E_f ,
 \qquad E_f=1-\operatorname{Tr}U_f/2 .                              \tag{4}
$$
Here the chord is the fundamental operator norm.
In particular $\langle\delta^2\rangle_0\le C R^8g^2$
by [the energy estimate](overlap_physical_force_dec21.md).

The following estimates are uniform in $n$ up to the indicated
polynomial factors. For small $\delta$, interpolate all transformed
links as $\exp(t\log U_e)$, $0\le t\le1$, with identity outside
the cube. For each real $t$ one can vary $t$ in a complex disc
of radius $c/\delta$ and independently mark one link by a
complex left variation of radius $c$, with $c>0$ sufficiently
small. Indeed the represented transports and their inverses
remain within $1/2047$ of identity by the exponential series
and the bound $C\delta$ on the real logarithms. The perturbation
calculation of [marked locality §1](marked_locality.md) about
the flat shifts then gives $\|1-H^2/256\|\le q$. Cauchy's
inequality applied to the marked polynomial bounds its first
and second $t$ derivatives by $Cq^n\delta$ and $Cq^n\delta^2$.
The incoming generator is transported with the real link at
$t$ and adds derivatives bounded by $C\delta,C\delta^2$.
The outer path factors on the real segment cost at most
$CR\delta,CR^2\delta^2$ for the same two derivatives, by
the ordinary product rule. For $\delta=0$ the comparison is exact.

Thus the norm difference of the open tensor in these frames
is at most $C R^2 q^n\delta$. For the epsilon contraction the
linear derivative at flat links vanishes. Indeed the resulting
spin matrix or column is invariant under simultaneous conjugation
of all link variables. At identity its differential in any one
link is an invariant linear form on the adjoint representation,
zero by the three axis half turns. Therefore for the closed
color contraction the bound is $C R^2 q^n\delta^2$. Both bounds
also hold for $\delta$ above the fixed small threshold by the
unconditional marked bound at the two endpoints. This argument
compares the coefficient itself before multiplication by $h$.

There are at most $C R^8$ pairs $y,z$ per $n$. Terms with
$R\ge N/8$ on the torus and on the cover cost $C e^{-cN}$
after the sums, by (4) of the product proof. Summing the
preceding estimates gives an $O(g^2)$ mean absolute error
for the closed column at every $x$, uniformly over bounded
scalar position tests of modulus at most one. For smooth tests
replacing all $y_j$ by $x$ in the scalar factor costs
$Ca\|\phi\|_{C^1}$ by the first distance moment in the same
proof. These errors still have the factor $g/4$ after the
site mean. For later use the open tensor comparison, summed
over both ends in the path frames and averaged in $x$,
is bounded for each field by
$$
 C\left[\left(V^{-1}\sum_{f\ {\rm faces}}E_f\right)^{1/2}
                                      +e^{-cN}\right].              \tag{5}
$$
In fact averaging (4) in $x$ costs at most $CR^8$ times the
mean energy before taking the square root. All polynomial
factors are summable against $q^n$.

## 3. Flat vertex at the two momenta

At $x=0$ strip $(\operatorname{ad}T_i)^j{}_{k}=\epsilon_{ik}{}^j$
from the derivative on flat links. For the outgoing derivative
take its two-end Fourier sum with phase
$e^{\mathrm i(p\cdot y+t\cdot z)}$. The incoming derivative
multiplies this same sum by $e^{-\mathrm i(p+t)_\mu}$ by
translation. Thus the endpoint sum is zero for a mixed pair of
momenta $0,\Pi$ in either order.

At $p=-t$ the outgoing sum equals the symbol of the variation
marking **all** parallel positive links by the same generator.
Indeed in that translation-invariant kernel at row zero, changing
variables by the mark position gives exactly the phase
$e^{\mathrm i t\cdot(z-y)}$. The forward and backward hops
pick up opposite generators. After stripping the generator
this is $\partial_{t_\mu}D(t)/\mathrm i$ by the shift polynomial,
then the convergent marked series. Consequently the two-end sum
including both marks is
$$
 \frac2{\mathrm i}\partial_{t_\mu}D(t)=
 \begin{cases}
 \gamma_\mu,&t=0,\\
 -\gamma_\mu/7,&t=\Pi .
 \end{cases}                                                       \tag{6}
$$
In [the free symbol (12)](ward20_current_and_defect.md) the
denominators at these points are 1 and 7, their derivatives
vanish, and the differentiated sines are $+1,-1$.
All Fourier sums here are on the cover after the comparison
of §2. No thermal constant spin mode is assumed.

For a permutation $\pi$ assigning the equation labels to the
outer, first inner and second inner slots, the ordered color
sum is $-6\,\operatorname{sgn}(\pi)$, since the marked matrix
has color order $i,k,j$. The determinant contributes another
$\operatorname{sgn}(\pi)$. At zero momentum all six terms
therefore give the same coefficient times the symmetric sum of
$$
    \sum_{\substack{\mu=1,\ldots,4\\{\rm axes}}}
        (\gamma_\mu v_{\pi(1)})
        (v_{\pi(2)}^T C\gamma_\mu v_{\pi(3)}) .
$$
That sum over the permutations is zero by polarizing
[the donor Fierz calculation (11)](continuation40/current_basis/actual_overlap_EOM_jet_addendum.md)
at **60cbb8a62a173bc2ea79bd5c8be1faad2c45609f**.
Equivalently insert distinct odd coefficients times the
three columns in the three color slots and extract their
ordered product. This proves (1).

For the alternating test only $\pi(1)=1$ survives. Both inner
orders agree since $(C\gamma_\mu)^T=C\gamma_\mu$. In the
donor basis the column for $v_1=e_1,v_2=e_2,v_3=e_3$ is
$\sum_{\mu\ {\rm axes}}\gamma_\mu e_1(C\gamma_\mu)_{23}=2e_3$.
Thus the result including (6) is
$(g/4)(-6)(-1/7)\,2\cdot2e_3=6g e_3/7$.
The flat column is constant in $x$ and $a^4 V=1$, proving (3).

## 4. The quadratic correction under the massless vacuum

For (2) we have already replaced the scalar test by its
diagonal up to $O(ga)$, and $a/g^2\to0$. Fix the binomial
index $n$ first and sum both kernel endpoints. Close the
two colors of the transported marked matrix against the
alternating tensor with the generator as third color, leaving
a spin matrix for each direction $\mu$. The outer gamma,
charge form and spin columns can be applied afterwards.
Take every coordinate order with equal weight in both paths.
The coefficient is now a smooth conjugation-invariant
function of a fixed finite tuple of based loops near identity.
For example use the tree-frame links of (4), each a based
loop. Its first differential vanishes by §2. For the polynomial
in the links, inverse links and transports, the difference from
the flat value multiplied by $\beta$ thus has the following
limit under the weighted site mean. Use the quadratic Taylor
term in real link logarithms and take its expectation on the
Gaussian loop tuple of [the local loop law (1)–(2)](running_local_wilson_law.md)
at **03f93d38b27dc150d82014836544804f5b477005**.

Here convergence is in mean absolute error after subtracting
that expectation inside the site mean, uniformly for deterministic
scalar weights of modulus at most one. To verify it, truncate
the scaled tuple at a fixed radius by a Lipschitz radial cutoff.
On that ball the Taylor error after multiplication by $\beta$
is $O_n(\beta^{-1/2})$ with a radius-dependent constant, also
when replacing the scaled logs by the antihermitian parts of
$\sqrt\beta(U-1)$. The bounded Lipschitz weighted concentration
argument in [the chiral contact, smearing section](chiral_supercurrent_contact.md)
applies to each such component. Outside the ball the error is
dominated by $C_n$ times a fixed sum of $\beta E_f$ by (4).
These variables are uniformly integrable by the local law,
and the squared scaled tuple is bounded by the same finite sum
up to $C_n$. This removes the cutoff. A common $h$ may multiply
the mean before the final expectation by the absolute error
bound. The summed tail over $n$ after scaling by $\beta$ is
uniformly small by the $C R^2 q^n\delta^2$ estimate in §2,
the energy bound there and $\beta e^{-cN}\to0$.

It remains to evaluate the spin form of that Gaussian expectation.
The limiting covariance (1) of the loop law is invariant under
all signed coordinate permutations. This follows by changing
Fourier variables, with reverse-edge phases canceling between
the two currents in each coordinate. The two-mark sum is an
oriented vector since reversing its axis exchanges its endpoints
with a minus sign. The kernel polynomial transforms by spin
conjugation. Indeed the Wilson hops intertwine with the reflected
or permuted gammas and the two chirality signs in
$\mathrm{chir}\,H(1-H^2/256)^n$ cancel under an improper
transformation. The averaged coordinate paths are permuted.
This covariance can be checked before the tree-frame choice
on the polynomial in the original links. Its quadratic term
on any infinitesimal edge assignment depends only on the linear
loop sums because the first derivative in the tree frame is zero.
Hence the same covariance holds for the Gaussian expectation.

Under independent axis signs the sixteen ordered Clifford blades
have the distinct characters of the sixteen axis subsets.
Thus for a fixed $\mu$ the expected matrix must be a scalar
multiple of $\gamma_\mu$. Coordinate permutations give the same
scalar for all four axes. This uses the symmetry of the limiting
Gaussian, without any interchange of the thermal spin seam
with a spatial seam at finite cutoff. The six permutations
in the ordered determinant now cancel by the same Fierz sum
as in §3. The mean error tends to zero at scale $\beta$ for
the closed column, proving (2) since $\beta g^2=4$.

[Exact finite checks](check_overlap_cubic_contact_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
