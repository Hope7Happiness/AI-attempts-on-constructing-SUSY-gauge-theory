# Uniform pointwise Wilson contacts on one or two finite time intervals

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b9c82d1090e4070ee938f74c128929838f6ef85e**.
[Mixed moments](wilson_mixed_moments_dec12.md) **3e8d2073ff18278934a85d0e9449c417afd1ec9a**.
[Kinetic transport](wilson_kinetic_transport_dec12.md) **52b6cc54d56bb343f603652e13f6625dd2a5f034**.

## 1. Physical coefficients

Take $N^4$, $8\mid N$, $4\le\beta=4/g^2\le B_0\log N$,
$m\in J\Subset(-1,\infty)$. Use the original gauge-periodic,
spatially periodic and temporally antiperiodic Wilson–Majorana
law of the mixed moments. Denote by $\langle\cdot\rangle_m$
the **signed** normalized functional with the complete negative
Majorana exponent and $d\lambda/\operatorname{Pf}(C)$, where
$C$ is the charge matrix. Keep the spin seam for every
translation or cyclic reordering.

Take a fixed number of gauge-invariant local polynomials with
bounded degrees, lattice diameters and scalar coefficients, in

* canonical site gluinos $\lambda$,
* fundamental link entries and their conjugates,
* entries of $\sqrt\beta(U_f-1)$ and their conjugates, for any
  oriented elementary spatial or temporal face based at a vertex.

Adjoint rotations are included as polynomials. Use any fixed
contractions and keep the original order. Thus $\beta E_f$ for
the half-trace deficit is included by
$\beta E_f=\tfrac\beta4\operatorname{tr}[(U_f-1)^\dagger(U_f-1)]$.
Assume their support lies in a time interval of bounded width,
or that the polynomials partition into two groups each with
that property. Spatial positions of the different polynomials
and the time separation of the two groups are arbitrary.
For the complete product $O$,

$$
              \boxed{\displaystyle
            \sup_{\mathrm{allowed\ positions}}
                         |\langle O\rangle_m|\le C_O .}               \tag{1}
$$

Constants can depend on the fixed degree, count, diameter,
width, coefficient and parameter bounds. At any coincidence or
overlap one can take any fixed number of repetitions, including
on a single kinetic bond. In particular (1) gives

$$
 \sup_{x,y}\left|\left\langle
          \frac{S_\mu(x)}g \frac{S_\nu(y)}g
                  \right\rangle_m\right|\le C_J                     \tag{2}
$$

componentwise for the [actual Wilson current (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md).
This also covers the clover–gluino probe in either position.
For comparison [the separated bound](wilson_time_moments_dec12_followup.md)
treated both cyclic gaps at least three on $N=32\cdot3^j$ and
its time average used $C\beta^5$ on the other placements.
The [two-sided thermal placement proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7655913308)
concerns time moments for longer rosters. We require no time
averaging in (1).

## 2. The uncollapsed trace and a coarse derivative estimate

Use $B,K,L=K^{1/2},G=B^{1/2}L,T=G^\dagger G$ from the
two inputs. Let $t=\|T\|_N$ in the physical sector so that
$Z_1=t^N$. In any marked time interval spanning $s$ spatial
slices the original word is a sum of

$$
                 L C_1 K C_2 K\cdots K C_s L .                       \tag{3}
$$

Here the $C_i$ are spatial multiplication matrices, including
the entire Fock density and all row and path coefficients
at that slice. Blank slices have $C_i=B$.
We use the [temporal-link rule](../wilson_physical_flux_current/ward_compression.md)
and [static comparison (1), (9)](wilson_static_frames_dec12.md).
One may set temporal links to the identity inside the interval
by a change of variables with the holonomy outside. Through
each internal gap the open colors of the contracted words are
then transmitted unchanged. Equivalently they are the static
indices in the temporal Haar projector there. On the full
spaces $L,B$ act trivially on those indices, and the complete
slice maps intertwine. In a temporal gauge calculation a basis
sum on a gap is the same contraction. On that sum a projector
onto simultaneous invariants can be retained or dropped because
the vectors reaching it from the invariant ends are invariant.
There is no neutral projection between the open colors.
At coincident times map **all** the original rows by the
[joint coherent integral (8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md),
so each term has ordered annihilators on the left of $B$ and
creators on its right, with the exact Grassmann permutation
sign. We do not split this integral into single-row insertions.

For an actual static tensor $R$ use $G_R$ and $T_R$ on
the simultaneous invariants. For each original local word,
the center sign on all its sites on one side of the gap
shows that the sum of doubled spins crossing it is even.
These legs form a bounded cluster. The static comparison
therefore gives $\|T_R\|_N/t\le C\beta^b$ for some fixed
$b$. The estimate persists on adding a bounded number of
adjoints at arbitrary sites, each in its own integer-spin
cluster. Each original $L C_i L$ is $G_{\rm left}^\dagger$
times a relative matrix of norm at most a fixed polynomial
in $\beta$ times $G_{\rm right}$. This follows by the
coincident row estimate and the crude bound $2\sqrt\beta$
on each scaled face. For a crossing face use its separated
entries as in §3, temporarily charging the full scalar cost
at one endpoint. Schatten Hölder thus costs at most $C\beta^b t$
per marked step, with $b$ enlarged as necessary.

Here is the extension used on a slice after some of its
neighbors have been removed. For a differential sum $X$ of
the class in [mixed moments §5](wilson_mixed_moments_dec12.md)
between such sectors, with path length $h$, one has

$$
 \|L B X L\|_N\le C\beta^{b'} t,\qquad
 \|L B X_{h>H} L\|_N\le C\beta^{b'}e^{-\eta' H}t
                   \quad\text{for some }\eta'>0.                     \tag{4}
$$

Use invariant endpoint restrictions in these norms. In a
term, move all scaled derivatives to the right of the
multiplication $f$ and commute them through the last $L$.
Its left factor is $G_{\rm left}^\dagger$, of $2N$ norm
$\|T_{\rm left}\|_N^{1/2}$. Next $B^{1/2}f B^{-1/2}$ has
norm polynomial in $\beta$ and $1+h$ by the canonical
half similarities. To bound the remaining $G d_1\cdots d_q$
on the right input, keep all three components for each
derivative. A left or right derivative transforms by a
triplet at its corresponding endpoint. The tensor of all
components thus maps invariant inputs to the invariant space
with these extra adjoints. Individual components can be
extracted by contractions of norm one afterwards.

On these enlarged invariants the derivative map preserves
all link labels. On the shell with maximum doubled spin $u$
on its at most $q$ bonds, its norm is at most
$C_q[(1+u)/\sqrt\beta]^q$. For $u\le A_0\beta$ use this
bound for the whole low projection. Above, the
[repeated screening estimate (29)](../wilson_physical_flux_current/screening.md)
in each sector as in [static comparison §2](wilson_static_frames_dec12.md)
bounds the $2N$ norm of $G$ restricted to the shell by

$$
       C\exp[-c u\log(1+u/\beta)]\|T_{\rm enlarged}\|_N^{1/2}
$$

for sufficiently large fixed $A_0$. Indeed use the union over
the differentiated bonds with kinetic cost at least
$c u\log(1+u/\beta)$ and take the square root. Summing the
shell bounds gives only polynomial growth, including the
static comparison. For $q=0$ use $G_{\rm right}$ directly.
The path coefficient sum absorbs fixed powers of $1+h$.
Hölder proves (4), also for the adjoint step. In particular
the exponent $b'$ is fixed before choosing $H$. This use of
repeated screening at labels above $A_0\beta$ is separate
from the one-time bound at much lower labels in kinetic
transport.

## 3. Passing one gap, with all temporal coincidences

First suppose at least $a\ge N/4$ unchanged neutral steps
immediately precede the left end of (3). The current first
slice can be written $B X$ by moving all operators on the
left of $B$ to its right as in [mixed moments (8)–(9)](wilson_mixed_moments_dec12.md).
Inductively $X$ belongs to the differential class there except
for scalar factors $\sqrt\beta$ on each scaled temporal face
crossing the **next** gap. Their left and right matrix entries
must be kept together in the contraction.

Specifically, let $U,V$ be the spatial link arrays at the two
ends of this gap, in temporal gauge. Each crossing leaf has
entries of the form

$$
   \sqrt\beta\sum_{\alpha\ \mathrm{color\ terms}}
       p_\alpha(U)q_\alpha(V),\qquad
   \sum_{\alpha\ \mathrm{color\ terms}}p_\alpha(U)q_\alpha(U)=0 .      \tag{5}
$$

For example use $U_e V_e^{-1}-1$ or $U_e^{-1}V_e-1$,
their reversals or adjoints, including the constant subtraction.
The $p,q$ are unscaled finite link polynomials. Temporal
indices in other factors transmit unchanged. Formula (5)
is componentwise at the base of that leaf, before contraction
with any other color tensors. In each scalar component we can
put all its left entries on the far right of the first slice
multiplication and the right entries on the far left of the
second. If operators have arrived from earlier gaps, they act
also on the left entries. Keep them composed on the left of
the multiplication by those entries until the gap is passed.
In particular the differential part before those entries is
independent of the summation indices in (5) for fixed external
components. This is true initially and follows at each subsequent
slice because the new operators act from its left. For multiple
leaves use separate sums even on the same bond.

Choose any desired final error $C\beta^{-A_*}$, $A_*>0$,
in normalized trace units. Truncate the path part of $X$
at $H=D\log\beta$, excluding the finitely many explicit entries
of (5) from this count. Use full matrix transports at every
retained length. The truncation thus preserves covariance
and is common to all terms of each leaf. The omitted part
costs at most $C\beta^{-A_*}$ for $D$ large, by (4) with the
extra crude scalar costs, the polynomial estimates on the
remaining fixed number of marked slices, and Hölder. Indeed
$\|T^b\|_{N/b}=t^b$ for every positive unmarked power $b\le N$.
The powers of $t$ multiply to exactly $t^N$. The retained length
is at most $D'\log\beta$ for fixed $D'$ including the leaves.

Apply [kinetic transport (1)–(2)](wilson_kinetic_transport_dec12.md)
to the truncated $X$ including the left entries, carrying
the powers of $\sqrt\beta$ outside that estimate. With $C_2$
the next multiplication, the replacement is

$$
 T^a L B X K C_2 L
  = T^{a+1} L\mathcal P(X) C_2 L
        + T^{a+1}E L C_2 L .                                        \tag{6}
$$

The equality uses the output projection and full contracted
color indices. The last term has
$\|T^{a+1} E\|_{N/(a+1)}\le C t^{a+1}\beta^{-A}$
before the external powers. The remaining marked steps cost
only fixed polynomials by §2. Choose $A$ above $A_*$ plus
those exponents including the external powers. Thus its
normalized trace contribution is at most $C\beta^{-A_*}$.
There is one extra unmarked step and one fewer marked step.
No static partition ratio is raised to a growing time.

For the retained term expand (7) of the kinetic transport in
left and right scaled derivatives. Use the same total order
and link list for every component of (5), including constant
subtractions. Left and right Casimirs commute with all site
rotations. Thus after summation the contracted output
intertwines between the original outside sectors, also when
the two terms of a subtraction used different internal
representations. All unsummed static legs at the next gap
are precisely the ones of the original remaining word.

Each term now acts on a **single** spatial variable. Expand
the derivatives by the ordered Leibniz rule. For each leaf
having no hit on either of its entries, sum its internal
index first. Its coefficient vanishes by (5). More explicitly,
in an ordered derivative expansion every hit is assigned to
one factor or to the final test vector. Holding all other
assignments fixed, the unhit entries are scalar multipliers
at the same argument and give exactly the second sum of (5).
There is no dependence on that internal index in the remaining
coefficient. For a surviving leaf with $k\ge1$ hits the scalar
cost is

$$
                \sqrt\beta\,\beta^{-k/2}\le1 .                       \tag{7}
$$

The differentiated entries are bounded link polynomials. Hits
on different copies of the same bond are counted by the usual
Leibniz multiplicities. In particular a term with two hits
distributed to two different leaves survives even if their
bonds agree. None of these contacts has been dropped.

The next multiplication has the ordered form $f c\cdots B
c^\dagger\cdots$ with its own signs and faces. Move $B$ all
the way to the left in the new differential expression by
[mixed moments (8)](wilson_mixed_moments_dec12.md). This
includes derivatives of the entire density. The class is
closed by §5 there. Equivalently in the Leibniz expansion one
can first stop all unused derivatives immediately before this
$B$, conjugate them, and retain all subsequent factors in their
original order. The next outgoing entries of (5) can again be
kept on the right. The coefficients at total path length $h$
remain exponentially summable with constants independent of
the cutoff. Indeed (7) of kinetic transport marks a bounded
number of steps, and the new walks are precisely (9) of the
mixed moments. Polynomial factors in $1+h$ and convolution
of finitely many geometric bounds only reduce the decay
exponent. Truncation indicators on earlier lengths can be
kept. The next $D$ and Taylor order may be chosen anew
*after* these fixed orders are known.

This proves the induction until a single marked slice remains,
with no outgoing scaled temporal entry. At this slice the
normalized trace of $L B X L$ against $T^{N-1}$ is bounded
by [mixed moments (7), (10)](wilson_mixed_moments_dec12.md).
There have been only a bounded number of errors. For one
interval the available preceding gap is $N-s$, so the argument
applies for all sufficiently large $N$.

## 4. Two intervals and the full bare Ward insertions

If the intervals touch or overlap, join them. Otherwise the
larger outside gap has at least $(N-s_1-s_2)/2$ unmarked
slices, where $s_i$ are the two widths. For $N\ge2(s_1+s_2)$
it supplies the $N/4$ steps needed in §3. Collapse the interval
following this gap from left to right. Collapse the interval
preceding it from right to left by the adjoint argument. Indeed
the adjoint of a joint slice reverses the order and exchanges
creators with annihilators, and the adjoint of a crossing
coefficient exchanges and conjugates the endpoints of (5).
During the second calculation the first retained differential
slice costs only a fixed polynomial by (4), which is already
known when choosing the new exponents. Both collapses add to
the same long neutral gap. Each error term uses this gap only
once. For the finitely many smaller $N$ the compact parameter
range, compact integration and strict positivity of $Z_1$
give a common finite constant.

The retained two steps are $G^\dagger\mathcal X G$,
$G^\dagger\mathcal Y G$ on the neutral sector. Each spatial
insertion is a mixed-moment similarity or its adjoint. Use
$T'=GG^\dagger$, $\rho'=(T')^N/Z_1$. The trace with the
two intervening neutral powers $T^a,T^b$, $a+b=N-2$,
becomes by $G T^a G^\dagger=(T')^{a+1}$

$$
 \operatorname{Tr}((\rho')^{1-z}\mathcal X(\rho')^z\mathcal Y),
                    \qquad z=(a+1)/N .
$$

In the eigenbasis of $\rho'$ of weights $w_i$ use
$w_i^{1-z}w_j^z\le(1-z)w_i+z w_j$ and Cauchy–Schwarz. The
absolute value squared is at most

$$
 \begin{aligned}
 &\big[(1-z)\operatorname{Tr}\rho'\mathcal X\mathcal X^\dagger
                 +z\operatorname{Tr}\rho'\mathcal X^\dagger\mathcal X\big]\\
 {}\times{}&
 \big[(1-z)\operatorname{Tr}\rho'\mathcal Y^\dagger\mathcal Y
                 +z\operatorname{Tr}\rho'\mathcal Y\mathcal Y^\dagger\big].
 \end{aligned}                                                       \tag{8}
$$

Both factors are bounded by mixed moments (10). The same
estimate with finite spectral sums proves absolute convergence
and justifies this trace evaluation for the differential
expressions. This proves (1).

For (2), each of the four leaves of
$F_{\mu\nu}=\tfrac18\sum_{f\ \mathrm{clover}}(U_f-U_f^{-1})$
has its actual base and orientation. Since $1/g=\sqrt\beta/2$,
each term of $F_{\mu\nu}/g$ is the difference of two allowed
scaled entries times $1/16$. The current uses this curvature,
fixed spin matrices and one original gluino. All contacts of
its components therefore satisfy (2).

Finally use [the exact bare defect and variation (7)–(9),
(15), (19)–(21)](../stage30_20261124/wilson/ward/current_and_ward.md).
Write $B(x)$ **here** for the Ward defect (19), distinct from
the spatial multiplication $B$. Each term of $B(x)/g$ belongs
to the same class. In the force, the differentiated half trace
reads the trace of a traceless generator times $U_f-1$ in
the appropriate frame. The central differences, products,
Wilson hopping and mass terms contain a single scaled clover
or force with bounded transports or differences. The cubic
hopping derivative after division has coefficient $g/4$
and bounded matrices. For the variation $Q_\xi$ with fixed
bounded spinor entries, $Q_\xi\lambda$ uses $F/g$, while
$Q_\xi U$ contributes a factor $g$ times bounded transports
and gluino rows. Differentiating a scaled face thus costs
$\sqrt\beta\,g=2$. These operations enlarge the support by
a bounded number of lattice steps. In particular for a single
local polynomial $O_y$ of §1 at $y$, and a unit site polarization
$\xi_x$ with the prescribed continuation, we have componentwise

$$
 \sup_{x,y}\left(
 |\langle B(x)O_y/g\rangle_m|+
 |\langle Q_{\xi_x}O_y\rangle_m|+
 \sum_{\mu\ \mathrm{axes}}
       |\langle (\partial_\mu^c S_\mu)(x) O_y/g\rangle_m|
                   \right)\le C_O .                                 \tag{9}
$$

Here $\partial_\mu^c$ is the centered unit-lattice difference
with the original seam. This controls every local term of the
bare identity divided by $g$. It does not prove smallness of
the defect, a tuned Ward mass, uniform bounds for arbitrarily
many separated time groups, or any continuum scaling estimate.
