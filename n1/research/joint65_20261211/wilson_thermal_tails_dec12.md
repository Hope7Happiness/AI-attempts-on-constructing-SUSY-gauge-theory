# Local exponential moments in the original signed Wilson theory

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **596e349550ee9921d83db491597bdb181b0ce8cb**.

## 1. Physical measurements

Use the [canonical compact Wilson theory](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
on the $N^4$ torus, $8\mid N$, $\beta=4/g^2\ge4$, real mass
$m$ in a fixed compact interval $J\subset(-1,\infty)$. Keep Haar
probability on every link, the full factor
$\exp(-\lambda^T CD_W(m)\lambda/2)$ with measure $d_C\lambda$,
periodic space and antiperiodic fermion time, including the holonomy.
Write $Z_1$ for this partition, $Z_4$ for four antiperiodic axes,
$Z_{\rm g}$ for the pure gauge partition and $V=N^4$.

On the complete physical space let $K$ be the temporal gauge
convolution, $B=vF_m^{\rm can}$ the spatial gauge and canonical
Fock multiplication of (2) there. Use the two positive transfers

$$
 T'=B^{1/2}K B^{1/2},\qquad T=K^{1/2} B K^{1/2},\qquad
 \operatorname{Tr}(T')^N=\operatorname{Tr}T^N=Z_1 .
$$

Here and below the power is inside the trace. The spatial probability
uses $(T')^N/Z_1$ and the electric probability $Q$ uses $T^N/Z_1$.
They measure, respectively, the deficit
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ of any spatial face $f$
and the [Peter–Weyl label](../wilson_signed_electric_flux/README.md)
$l\ge0$ of any spatial bond, equal to twice its spin.
Write $\nu=l+1$ for its dimension, $I_\nu$ for the modified Bessel
function and use the Wilson reference probabilities

$$
 \lambda_l(\beta)=2e^{-\beta} I_{l+1}(\beta)/\beta,\qquad
 p_\beta(l)=(l+1)^2\lambda_l(\beta).
$$

For a spatial event $E_f\ge r$ with $0\le r\le2$ use
$P=\Pr_{\rm slice}(E_f\ge r)$ and $p=e^{-\beta r/2}$.
For any electric label set $S$ use $P=Q(S)$ and
$p=p_\beta(S)$. Define the uniform comparison cost from the
canonical upper and lower bounds by

$$
 D_J=\sup_{m\in J}
  \left[18+6\log\frac{8+m}{\min(1,1+m)}\right],\qquad
 C_J=\exp[4^4(D_J+9\log11)] .
$$

For every $t>0$ we obtain

$$
 \boxed{\displaystyle
 P\log(1+t)\le
 \log(1+t C_J p)+\frac{72\cdot4^4}{(1+m)N}.}                       \tag{1}
$$

If also $\beta\le B_0\log N$ for fixed $B_0>0$, there are constants
$c>0$ and $C<\infty$ depending only on $J,B_0$ such that

$$
 \boxed{\displaystyle
 \mathbb E_{\rm slice} e^{c\beta E_f}
    +\mathbb E_Q e^{c l\log(1+l/\beta)}\le C .}                       \tag{2}
$$

In particular, this controls every power of $(l+1)/\sqrt\beta$
at either mass sign. Equation (1) is for every set of a single
label, with no threshold in angular momentum.

## 2. A periodic positive insertion in the original time

Divide the torus into cubes of four steps per axis. Write
$n=N/4$ for the even number of slabs in each axis and $M=n^4$
for the number of cubes. Mark the same translate in each cube,
with the lower vertex at offset one in every coordinate. A spatial
mark uses the slice there. An electric mark uses the forward
transition there. All vertices have offsets one or two.

In a marked spatial layer let $H$ be the sum of its $n^3$
event projections. These commute, as spatial multiplications in
the first case and as bond label projections in the second.
They preserve Gauss invariance. Use $T_*=T'$ in the first case,
$T_*=T$ in the second. For real $y=\log(1+t)$ put

$$
 Z_1(t)=\operatorname{Tr}\left(e^{yH/2}T_*^4e^{yH/2}\right)^n
       =\|T_*^2e^{yH/2}\|_{2n}^{2n}.
$$

The last norm is the Schatten norm, the $\ell^{2n}$ norm of
the singular values. The three-lines inequality for this norm
gives convexity of $\log Z_1(t)$ as a function of $y$, since
imaginary increments multiply on the right by a unitary.
Differentiating at zero gives $n\operatorname{Tr}(H T_*^N)/Z_1
=MP$ by translations. Hence

$$
                     M P\log(1+t)\le\log[Z_1(t)/Z_1].                \tag{3}
$$

Cyclicity gives one factor $1+t$ times the identity on the
range of each marked projection, and one on its complement.
For spatial marks this inserts $1+t\mathbf1_{E_f\ge r}$ in the
path integral because the projection commutes with $B$.
For electric marks the projection commutes with $K$. Thus
$K^{1/2} e^{yH}K^{1/2}$ on the selected transition replaces each
selected central kernel $k(U)=e^{-\beta E(U)}$ by $k+t k_S$,
where $E(U)=1-\operatorname{tr}_{\mathbf2}U/2$ and
$\chi_{l/2}$ is the spin-$l/2$ character,

$$
 k_S(U)=\sum_{\substack{l\in S\\\mathrm{representations}}}
             (l+1)\lambda_l(\beta)\chi_{l/2}(U),\qquad |k_S|\le p .
$$

The series converges absolutely by the character expansion at
identity. The gauge averages restore the temporal links on each
transition. The ratio $k_S/k$ is bounded and real at fixed cutoff
and may take negative values. Neither the other plaquettes nor
the Majorana polynomial change. This is the [single-gap identity
(3)](../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md)
applied at the prescribed times.

## 3. Reflection in the three periodic directions

Expand the product of the $M$ factors, using either
$\mathbf1_{E_f\ge r}$ or $k_S/k$ as a mark. For a subset $A$
of cubes denote the unnormalized physical integral of just its
marks by $Z_1[A]$. We claim

$$
             |Z_1[A]|\le Z_4(C_J p)^{|A|}.                            \tag{4}
$$

Apply the [slab calculation](../wilson_temporal_clover_sources/chessboard_review.md)
first in a periodic spatial axis. When that axis is time the
trace has an extra [fermion parity](../wilson_spin_winding/operator_review.md)
$\Pi$. Indeed $\Gamma(-1)$ multiplies the degree-$q$ coherent
overlap by $(-1)^q$, changing the sign of its argument across
the seam. It commutes with the Gauss average and the even Fock
density. The real scalar marks do not affect this operation.
The rotation and canonical normalization for arbitrary $m>-1$
are exactly those in [§3 of the pressure proof](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md).
No seam intersects a marked cube interior when put at offset zero.

Let $A_j$ be the operator of slab $j$, including the square roots
of the unmarked slice densities at its two ends. Marks purely
in a slice multiply that configuration. Crossing marks multiply
the corresponding gauge kernel. The marked kernels in temporal
gauge are invariant under simultaneous endpoint site rotations.
They give the same trace after restriction to invariant states.
Reflection reverses the operator order and interchanges kernel
arguments, so gives $A_j^\dagger$. Both mark functions are invariant
under conjugation and inversion of the plaquette. Each slab is
Hilbert–Schmidt at fixed cutoff by boundedness of its kernel and
the finite Fock dimension. Thus

$$
 \left|\operatorname{Tr}\Pi A_1\cdots A_n\right|
 \le\prod_{j\ \mathrm{slabs}}
       \left(\operatorname{Tr}(A_j^\dagger A_j)^{n/2}\right)^{1/n}.
                                                                         \tag{5}
$$

This is Schatten Hölder and $\|\Pi\|=1$. Each factor now has
ordinary trace in that axis, hence antiperiodic spin, with
alternately reflected copies of one slab. All other spin signs
stay as before. Iterate in the other two periodic axes and then
in original time, dropping $\Pi$ in the already antiperiodic
direction. At every step the remaining coordinates are interior
to their original slabs. A reflected offset can be three, still
strictly interior. The final product has $M$ factors to the power
$1/M$, one per initial cube. An empty cube gives $Z_4$. An
occupied one gives a four-antiperiodic integral with one mark
in each cube, all in the same plane.

The [canonical bounds (3)–(5)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
give $|\operatorname{Pf}(CD_W)/\operatorname{Pf}(C)|\le(8+m)^{6V}$
and $Z_4\ge e^{-18V}\min(1,1+m)^{6V} Z_{\rm g}(\beta)$.
For a fully replicated spatial mark spend half the action at
each marked face to gain $p^M$, leaving at most the pure weight
at $\beta/2$. For an electric mark use $|k_S|\le p$ at each
replica. The other weights retain at least $1/11$ of the total
action. Indeed translate each missing face forward by a fixed
axis transverse to its plane. The opposite face is unmarked,
since the transverse offsets are one or three and all missing
faces lie at odd transverse coordinates. The four lateral faces
also are unmarked. An ordered product of the other five transported
faces gives the missing face by cancellation on the cube. The
unitary chord triangle inequality, $\|1-U\|_{\rm op}^2=2E(U)$
and Cauchy–Schwarz give its deficit at most five times the sum of
the other deficits. A lateral face is used at most twice, an
opposite face at most once. Thus the sum of missing deficits is
at most ten times the remaining sum.

In both cases use the [pure comparison (4) and following paragraph](../wilson_signed_electric_flux/README.md),
$Z_{\rm g}(\beta/11)\le11^{9V} Z_{\rm g}(\beta)$. The resulting
upper bound for each occupied factor before its root is
$Z_4 e^{(D_J+9\log11)V}p^M$. Since $V/M=4^4$, this proves (4)
including the cost of the unmarked factors. Summing (4) gives

$$
                 Z_1(t)\le Z_4(1+t C_J p)^M .
$$

The [physical seam comparison (1)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
bounds $\log(Z_4/Z_1)$ by $72N^3/(1+m)$. Substitution in (3)
proves (1). In particular the surface loss occurs **once** before
division by $M$, even for a signed temporal multiplier. Applying
a single spin comparison to a single spatial or temporal mark
would leave an exponential in the area.

## 4. Removing the remainder in the tails

Take $t=1$ in (1) and use $\log(1+x)\le x$. For $0\le s\le2\beta$,

$$
 \Pr_{\rm slice}(\beta E_f\ge s)
 \le C'_J(e^{-s/2}+N^{-1})
 \le C'_J(e^{-s/2}+e^{-s/(2B_0)}).
$$

For the electric label put $d(l)=l\log(1+l/\beta)$. The
[reference character bound, §2](../wilson_physical_flux_current/README.md)
gives
$p_\beta(l\ge L)\le4e^{-(L/4)\log(1+L/(4\beta))}
 \le4 e^{-d(L)/16}$ for positive integer $L$.
Indeed a uniformly chosen weight of spin $l/2$ in doubled units
has exponential moment $e^{\beta(\cosh t-1)}$ after mixing over
$p_\beta$, by the character expansion at imaginary angle. At
least a quarter of the weights exceed or equal $l/2$. Optimize
the exponential bound at $\operatorname{arsinh}(L/(2\beta))$
and integrate its exponent over the last half of $[0,L/2]$.

For every fixed sufficiently large $A$ the
[screening theorem (24)](../wilson_physical_flux_current/screening.md)
gives $Q(l\ge L)\le C'_J e^{-c_J d(L)}$ for $L>A\beta$, with
$c_J>0$. We specify the extension of its mass interval.
Its only mass-dependent estimate compares the spatial density
with the density after cutting the internal hopping bonds.
By the [canonical two-row bound (7)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
each of the six unit pairs on a bond costs at most $2/(1+m)$
relative to the current density. This holds throughout cutting
because all partially reduced shifts are contractions and
$B_m\ge(1+m)1$ in (2) of the pressure proof. Integrating the
form derivative in each cut parameter therefore costs at most
$12/(1+\min J)$ in log per bond, in addition to the deletion of
at most four plaquettes of deficit at most two. This supplies
the same $C(J)\beta |I|$ comparison for the internal bond set $I$.
The remaining counting in (25)–(26) and the increasing-box sum in
(24) depend on this constant, the unchanged site spin bound two
and the kinetic multipliers alone. In particular
$u_l=\log(\lambda_0/\lambda_l)$ is increasing and
$u_l\ge c\,d(l)$ above a sufficiently large multiple of $\beta$
by the Bessel recurrence there. Increase $A$ to put $u_L$ above
the threshold of (24) for the single bond.

For $1\le L\le A\beta$ use (1) with the upper tail set.
Here $d(L)\le A\beta\log(1+A)$, so

$$
 Q(l\ge L)\le C'_J
 \left(4 e^{-d(L)/16}
       +e^{-d(L)/(B_0 A\log(1+A))}\right).
$$

Taking the first integer $L$ with $d(L)\ge s$ proves a uniform
exponential tail in $s$ at all $s>0$. Integrating both tails
proves (2).

## 5. Joint consequences on the original thermal family

Write $R=(l+1)/\sqrt\beta$, $\phi_\nu=\sqrt{\beta^2+\nu^2}-\beta$
and $Y=\sqrt{2\beta E_f}$ for the spatial chord. The inequalities

$$
 R+\phi_\nu\le C(1+d(l)),\qquad Y^2=2\beta E_f
$$

follow for $l\le\beta$ from $d(l)\ge l^2/(2\beta)$ and
$\phi_\nu\le\nu^2/(2\beta)$, and for $l>\beta$ from
$d(l)\ge l\log2$. Hence on any fixed list of $k$ bonds measured
at one kinetic boundary the expectation of
$\exp[c_k\sum_{i\ \mathrm{bonds}}(R_i+\phi_{\nu_i})]$
is uniformly bounded for small $c_k>0$ by scalar Hölder.
The same is true of $\exp[c_k\sum_{i\ \mathrm{faces}} Y_i^2]$
on a single spatial slice. Locations can depend on $N$.

Now specialize to $N=32\cdot3^j$ and $\beta/\log N$ in a compact
positive interval. Let $P_k$ be the compression of the one-color
periodic linear curl projection to the $k$ distinct tested faces,
using temporal faces at the common transition for the electric
labels. By [the thermal law (1)–(2)](electric_thermal_law_dec12.md)
all fixed polynomial moments of these two lists differ by
quantities tending to zero from the corresponding Gaussian radius
moments, uniformly in the list and in $m\in J$. The centered
Gaussian three-vectors have independent color columns with
covariance $1-P_k$ for the $R_i$ and $P_k$ for the $Y_i$.
Indeed from any failing sequence take a subsequence with $P_k$
convergent. The two stated laws give weak convergence there,
and (2) and Hölder give uniform integrability of every polynomial.
This proves the assertion, also for continuous tests of fixed
polynomial growth.

In particular this removes the angular cutoff for every moment
in the **physical** measure. Temporal plaquette deficits require
a separate conversion from the electric labels. The bound does
not give positivity of a spacetime Pfaffian, nor absolute control
of all physical Majorana source coefficients at the Ward root.

[Finite checks](check_wilson_thermal_tails_dec12.py) test the
replication, parity, face deletion, positive tangent and tail
calculations. The inequalities uniform in the regulator use the
analytic proof.
