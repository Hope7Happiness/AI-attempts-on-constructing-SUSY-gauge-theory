# An exponentially small pressure cost for a compact plaquette restriction

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Positive canonical transfer (2)–(7)](wilson_signed_pressure_dec12.md).
[Four-axis slab comparison (4)–(5)](../joint65_20261211/wilson_thermal_tails_dec12.md).
[Gaussian feature (2)](../joint65_20261211/joint_strip_law_dec12.md).

## 1. The comparison

Keep the canonical adjoint Wilson–Majorana matrix $D_W(m)$,
negative exponent and division by $\operatorname{Pf}(C)$
for the charge matrix $C$. Use a periodic gauge torus of
side $N$ divisible by eight, $V=N^4$, $\beta=4/g^2\ge1$,
$m\in J\Subset(-1,\infty)$. Use Haar probability and put
$k(U)=\exp[-\beta(1-\operatorname{tr}_{\mathbf2} U/2)]$.
For a scalar plaquette weight $w$ write $Z_{\rm g}(w)$
for the pure integral and $Z_4(w),Z_1(w)$ for the
oriented integrals with antiperiodic gluino spin in all
four directions or just in time respectively.
These include the full temporal holonomy.

For $0<R\le1$ with $\beta R^2\ge128$ we construct a
central positive definite $0\le k_R\le k$ supported
on $|1-U|\le R$ with $|\cdot|$ the quaternion norm.
There are constants $C_J,c>0$ such that, for
$D=C_J\beta^{1536}e^{-c\beta R^2}$,

$$
 \boxed{\begin{aligned}
 0\le\log\frac{Z_i(k)}{Z_i(k_R)}&\le V D
                  &&(i={\rm g},4),\\
 |Z_1(k)-Z_1(k_R)|&\le V D\, Z_4(k).
 \end{aligned}}                                                       \tag{1}
$$

This is an additive estimate for the original seam
in the indicated comparison units. The first line
has no spatial surface term. At fixed $R>0$ the
right side per site decays exponentially in $\beta$.
Here $k_R$ is an auxiliary comparison, with the
original fermion and no change of variables or fields.

## 2. Cutting the Gaussian vectors

Identify $SU(2)$ with the unit sphere in $\mathbb R^4$.
For unit quaternions $X,Y$ use the real vectors

$$
 \phi_X(z)=\frac{2\beta}{\pi}\,e^{-\beta|z-X|^2},
 \qquad
 \phi_X^R(z)=\phi_X(z)\mathbf1_{\{|z-X|\le R/2\}},
                           \qquad z\in\mathbb R^4 .
$$

Use Lebesgue measure. The scalar products define
$k(X^{-1}Y)$ and $k_R(X^{-1}Y)$ respectively.
Orthogonal invariance gives dependence only on
$|X-Y|$, hence centrality and inversion symmetry.
Both kernels are continuous by continuity of
translation in $L^2$. Their integral operators are
positive trace class since the vector maps are
square integrable on the group. The restricted kernel
vanishes for $|X-Y|\ge R$ and is nonnegative.

Put $h=k-k_R$. For $|X-Y|\le R/2$ the intersection
of the two cutoff balls contains the ball of radius
$R/4$ at the midpoint. Completing the square and
integrating the four-dimensional Gaussian tail gives

$$
 0\le h(X^{-1}Y)\le k(X^{-1}Y)(1+\beta R^2/8)e^{-\beta R^2/8}.
$$

At $|X-Y|\ge R/2$ use $h\le k\le e^{-\beta R^2/16}k^{1/2}$.
Thus on the entire group

$$
     0\le h\le C e^{-\beta R^2/16} k^{1/2},\qquad
     k_R\ge k/2 \quad (|1-U|\le R/2).                               \tag{2}
$$

The first estimate is pointwise. We will not use a
positive operator inequality for the difference $h$.

## 3. A single varying face

For $0\le x\le1$ put $w_x=(1-x)k_R+x k$. For one specified
face $f$ write $Z_i(w_x;f,h)$ for replacement of just
that factor by $h$ in the integral. We claim

$$
 \begin{aligned}
 0\le Z_i(w_x;f,h)&\le
 C_J\beta^{1536}e^{-\beta R^2/16}Z_i(w_x)
                                  &&(i={\rm g},4),\\
 |Z_1(w_x;f,h)|&\le
 C_J\beta^{1536}e^{-\beta R^2/16}Z_4(w_x).
 \end{aligned}                                                       \tag{3}
$$

The interpolation preserves the positive scalar
convolution in any transfer direction. The full
canonical transfer on the gauge-invariant gauge–Fock
space therefore has the same form as
[(2)–(6) of the signed pressure proof](wilson_signed_pressure_dec12.md).
Only the scalar crossing convolutions and spatial face
multipliers use $w_x$. To see the trace identity, in
temporal gauge insert those new scalar functions in
the very same coherent integral, and integrate the
last holonomy as the projection onto gauge invariants.
Replacing the kernel commutes with this projection
because the new function is central. The spatial
multiplication is nonnegative and commutes with the
Fock density. All rotations and spin-seam signs in
that proof are unaffected. In particular the min–max
comparison with the pure transfer tensored with the
empty invariant Fock state remains valid.

For $i=4$ take as time a direction outside $f$.
At $x>0$ the single insertion is the nonnegative
spatial multiplication $h/w_x$ against the positive
thermal density. This proves its sign. At $x=0$
use continuity of the original product integral.
The pure sign follows directly. All denominators
for $i={\rm g},4$ satisfy a common lower bound

$$
                  Z_i(w_x)\ge e^{-C_J V}\beta^{-6V}.                 \tag{4}
$$

Indeed restrict each of the $4V$ links to a Haar ball
of radius $1/(16\sqrt\beta)$ about identity, with
probability at least $c\beta^{-3/2}$. Every face
has chord at most $1/(4\sqrt\beta)\le R/2$ and hence
$w_x\ge e^{-1/32}/2$ by (2). This proves the pure
lower bound. For $Z_4$ apply the transfer comparison
with factor $e^{-18V}\min(1,1+m)^{6V}$ from (4)
of the signed pressure proof. In particular there
is no fieldwise lower bound on a signed integrand
in this last step.

Put $n=N/4$, even, and choose the grid of cells of
side four so the marked face is strictly interior to
one cell, at offsets one or two in each direction.
Apply [the slab inequality (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
in each of the four directions. We give the details
relevant to the change in the plaquette kernels.
In a direction used as time the slab operator $A_j$
contains the unmarked half spatial densities at
its ends. A transverse mark changes only an interior
spatial multiplication. A mark containing that axis
changes one central crossing convolution from $w_x$
to $h$. Both types are bounded kernels at fixed
cutoff after the slab integration. They respect Gauss
invariance and give Hilbert–Schmidt slabs. The adjoint
reverses the slab with exactly the reflected marks,
using inversion symmetry also for $h$. Thus

$$
 \left|\operatorname{Tr}\Pi A_1\cdots A_n\right|
       \le\prod_{j\ \mathrm{slabs}}
        \left(\operatorname{Tr}(A_j^* A_j)^{n/2}\right)^{1/n}.
$$

The seam operator $\Pi$ is Fock parity only when
the spin was periodic in this direction, identity
otherwise. The reflected factors all have ordinary
trace and hence antiperiodic spin in this direction.
All remaining directions retain their original
conditions, and the marks stay interior to their
cells. The same proof with scalar transfer applies
to the pure integral.

After the four operations there are $n^4$ factors
to the power $1/n^4$. All but one are the unmarked
$Z_4(w_x)$, or $Z_{\rm g}(w_x)$ for the pure case.
The remaining integral has one $h$ in each of $n^4$
disjoint cell interiors. Its modulus is at most

$$
       e^{C_J V}\left(C e^{-\beta R^2/16}\right)^{n^4}
$$

by (2), $w_x\le1$, Haar probability, and the all-field
bound $(m+8)^{6V}$ on the oriented coefficient in
the fermionic case. Divide by the corresponding
unmarked integral using (4), then take the $n^4$th
root. As $V/n^4=256$, the power of $\beta$ is
$6\cdot256=1536$. This proves (3).

Finally the derivative of each $Z_i(w_x)$ in $x$
is the sum of the $6V$ single replacements. For
$i={\rm g},4$ integrate the logarithmic derivative
and use (3). For $i=1$ use $Z_4(w_x)\le Z_4(k)$
before integrating the absolute derivative.
This proves (1), including the case when the
temporal modification has some negative Fourier
coefficients in its difference. No positivity of
the scalar density on a Wilson gauge history was used.

[Finite checks](check_wilson_gaussian_restriction_dec12.py)
test the Gaussian normalization, reflection counts,
interpolated kernels and mixed transfer powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
