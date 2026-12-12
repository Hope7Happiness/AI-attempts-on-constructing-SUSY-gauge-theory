# Signed Wilson estimates on every thermal period

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.

## 1. The full sequence

Use the [canonical measure](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
on $N^4$ for **every integer** $N\ge36$, with periodic gauge
and spatial variables, antiperiodic gluino time, negative
Majorana exponent and $d_C\lambda=d\lambda/\operatorname{Pf}(C)$.
Take $m\in J\Subset(-1,\infty)$ real and
$4\le\beta=4/g^2\le B_0\log N$, with $B_0$ fixed. Use the
[thermal tail notation](wilson_thermal_tails_dec12.md), in
particular the spatial probability for a face deficit $E_f$,
the kinetic probability $Q$ for twice the bond spin $l$, the
physical partition $Z_1$ and the pure partition $Z_{\rm g}$.
Uniformly in the parameters, for some $c>0$,

$$
 \boxed{\displaystyle
 \mathbb E_{\rm slice} e^{c\beta E_f}
   +\mathbb E_Q e^{c l\log(1+l/\beta)}\le C .}                          \tag{1}
$$

For the following limits let $\beta\to\infty$ in this domain.
For an oriented spatial face write
$U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$ with Pauli
matrices $\boldsymbol\sigma$ and $x_f=\sqrt\beta\,\boldsymbol q_f$.
Transport faces to one base by fixed spatial paths. For a real
column $w$ of fixed coefficients on a fixed spatial patch in one
slice, let $P$ be the periodic **four-dimensional** orthogonal
projection onto the range of the linear link curl, in the Euclidean
face metric. Extend $w$ by zero to all other faces. With
$L=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/L$,

$$
 \boxed{\begin{aligned}
 \mathbb E_{\rm slice}\left|\sum_{f\ \mathrm{patch}} w_f x_f\right|^2
      &=3 w^T P w+O_{J,w}(\sqrt\eta),\\
 \mathbb E_Q\frac{l(l+2)}\beta&=\frac32+O_J(\sqrt\eta).
 \end{aligned}}                                                       \tag{2}
$$

The constants allow the specified fixed paths and $B_0$.
In particular the hypotheses include the odd multiples of three
at $\beta=4\log N$. No assertion on the Ward root is used.

## 2. Unequal slabs with a mark at every time

Put $n=2\lfloor N/8\rfloor$. In each axis partition the circle
into $n$ slabs, $N-4n$ of length five and the rest of length four.
Indeed $0\le N-4n\le7<n$. In each spatial cell use the mark
at offset one in all three spatial axes, at **every** time.
There are $M=Nn^3$ possible marks. For a spatial event $E_f\ge r$
use $p=e^{-\beta r/2}$, $0\le r\le2$. For a crossing event
$l\in S$ use $p=p_\beta(S)$, the reference probability with
$p_\beta(l)=(l+1)^2\lambda_l(\beta)$ and
$\lambda_l(\beta)=2e^{-\beta}I_{l+1}(\beta)/\beta$ for the
modified Bessel function $I_{l+1}$. Denote the corresponding
physical event probability by $P_{\rm ev}$.

Let $B=vF$ be the spatial Wilson weight $v$ times the full
canonical Fock density $F$, and $K$ the temporal convolution.
Use $T_*=B^{1/2}K B^{1/2}$ for spatial marks and
$T_*=K^{1/2}B K^{1/2}$ for crossing marks, always restricted to
Gauss invariants. For $H$ the sum of the $n^3$ commuting event
projections on one layer and $y=\log(1+t)$, $t>0$, set

$$
 Z_1(t)=\operatorname{Tr}\left(e^{yH/2}T_* e^{yH/2}\right)^N
       =\|T_*^{1/2} e^{yH/2}\|_{2N}^{2N}.
$$

Imaginary increments act by a unitary on the right. The
three-lines inequality in the Schatten norm (the $\ell^{2N}$
norm of singular values) and the derivative at zero give

$$
        M P_{\rm ev}\log(1+t)\le\log[Z_1(t)/Z_1].                     \tag{3}
$$

Expand the $M$ factors. By [the kernel identity, §2](wilson_thermal_tails_dec12.md)
each subset $A$ has coefficient $t^{|A|}$ times the original
integral $Z_1[A]$ with the indicated spatial indicators or the
central crossing kernel $k_S$ replacing $k=e^{-\beta E_f}$.
Indeed at every crossing the projections commute with $K$,
and $|k_S|\le p$ by the character bound. The canonical density,
the Gauss integral and the temporal holonomy are unchanged.

For each of the three spatial directions successively use it
as transfer direction and group the steps of slab $j$ into the
operator $A_j$ between half spatial densities. The marks are
strictly interior in this direction, at offsets one or two.
A crossing kernel containing the new time axis is evaluated
between its two endpoint slices. A mark transverse to that axis
is a multiplication on a slice. These statements include the
possibly signed scalar ratio $k_S/k$. As in [the reflection
calculation, §3](wilson_thermal_tails_dec12.md), the canonical
rotation preserves the measure, and periodic fermions contribute
one parity operator $\Pi$ at the seam. Its norm is one. For
even $n$, Schatten Hölder gives

$$
 \left|\operatorname{Tr}\Pi A_1\cdots A_n\right|
 \le\prod_{j\ \mathrm{slabs}}
   \left[\operatorname{Tr}(A_j^\dagger A_j)^{n/2}\right]^{1/n}.
                                                                         \tag{4}
$$

The operators are Hilbert–Schmidt at fixed cutoff by bounded
kernels and finite Fock dimension. Taking the adjoint reverses
the slab, since the scalar face functions are real, central and
invariant under inversion. In the factor for slab $j$ of length
$d_j$ the new period is $n d_j$ and the new spin sign is
antiperiodic. All untouched axes retain their periods and spin
signs. Only the number of factors in (4) has to be even.

Apply (4) last in original time, with ordinary trace. For
**spatial marks**, cut between slices, using products of
$K^{1/2}B_i K^{1/2}$ with $B_i$ the marked spatial density.
For **crossing marks**, cut at slices, using products of
$B^{1/2}K_i B^{1/2}$ with $K_i$ the marked crossing convolution.
The $K_i$ are self-adjoint by inversion, regardless of the signs
of their eigenvalues. Thus in both cases each of the $d_j$
placements belongs to exactly one slab, also when adjacent times
are marked. The half factors are unmarked. Reversal permutes
the $d_j$ placements in reverse order.

The final product contains one factor to power $1/n^4$ per
original cell $b$. Write $d_{b,i}$ for its four lengths,
$V_b=n^4\prod_{i\ \mathrm{axes}}d_{b,i}$ for the replicated
volume and $k_b$ for its number of marks. Thus

$$
 n^{-4}\sum_{b\ \mathrm{cells}} V_b=N^4,\qquad
 \sum_{b\ \mathrm{cells}} k_b=|A|,\qquad
 0\le k_b\le5.
$$

The empty factor before its root is precisely the four-antiperiodic
partition $Z_{4,b}$ at these periods. A nonempty one has
$k_b n^4$ distinct marks in a common orientation. In a transverse
spatial direction their offsets alternate between $1$ and $d-1$
in slabs of length $d$. Adjacent marked transverse levels are at
distance at least two including across the seam. Consequently in
the crossing case the forward neighbor in that direction is
unmarked. For each removed face its opposite and four lateral
faces on this cube are all present. The unitary chord triangle
inequality on their ordered product gives the missing deficit
at most five times their summed deficits, each present face
used at most twice. Thus at least $1/11$ of the total action
remains. For spatial marks half the action suffices.

Writing $D_J$ for the canonical volume cost in [the thermal
tail proof, §§1,3](wilson_thermal_tails_dec12.md), the modulus
of a nonempty factor before its root is bounded by

$$
          Z_{4,b}\,e^{(D_J+9\log11)V_b}p^{k_b n^4}.
$$

Indeed the [pure comparison after (4)](../wilson_signed_electric_flux/README.md)
changes each of six orientations separately, taking one axis
in it as time. There are $V_b$ factors per orientation, each
comparison in multiplier order costing $11^{3/2}$ before
congruence and min–max, also for unequal periods. The [surface
estimate (3)](signed_surface_dec12.md) and the [physical seam
comparison (1)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
give

$$
 n^{-4}\sum_{b\ \mathrm{cells}}\log Z_{4,b}-\log Z_1\le C_J N^3 .
$$

In fact all periods are in $[4n,5n]$ and the terms involving
$p_\infty(\beta,m)$ cancel exactly by the volume identity.
Since $V_b/n^4\le5^4$ and each nonempty cell costs at least
one mark, (3) and the binomial sum give

$$
 P_{\rm ev}\log(1+t)\le\log(1+C_J t p)+C_J/N .                        \tag{5}
$$

For the spatial tail take $t=1$ and $r=s/\beta$,
$0\le s\le2\beta$, so $1/N\le e^{-s/(2B_0)}$. For the electric
tail put $d(l)=l\log(1+l/\beta)$. For $1\le j\le A\beta$ the
reference tail at $j$ is at most $4e^{-d(j)/16}$ and
$1/N\le e^{-d(j)/(B_0 A\log(1+A))}$. For $j>A\beta$ use
[screening (24)](../wilson_physical_flux_current/screening.md)
with the [mass extension, §4](wilson_thermal_tails_dec12.md)
for sufficiently large fixed $A$. It holds for all integer
temporal periods at least three and spatial sides at least eight.
This proves (1) by integration. The [mixed moment](wilson_mixed_moments_dec12.md),
[kinetic transport](wilson_kinetic_transport_dec12.md) and
[pointwise contact](wilson_pointwise_contacts_dec12.md)
proofs now apply to every such $N$. Their only divisibility
input was the thermal tail. In particular the [static comparison
(1)](wilson_static_frames_dec12.md) already has unrestricted periods.

## 3. An absolute upper comparison sufficient for the two tilts

Let $V=N^4$, $V_s=N^3$ and $D_m(1)$ be the thermal Wilson
matrix at all links equal to identity. Write $p(D)$ for the
oriented Pfaffian divided by $\operatorname{Pf}(C)$. The
same-mass lower and upper pressure estimate is

$$
 \left|\frac1V\log\frac{Z_1}{Z_{\rm g}p(D_m(1))}\right|
          \le C_J\beta^{-1/10}.                                       \tag{6}
$$

Indeed [the proof in §§2–3](thermal_mass_response_dec12.md)
passes from the even auxiliary side $2\lfloor\beta^{1/10}/2\rfloor$
to $N$ using only the signed and pure surface estimates and
the free shifted momentum cell bound. These cost at most
$C_J(\beta^{-1/10}+\log(1+\beta)/\beta^{4/10}
      +N^{-1}+\log(1+\beta)/N^4)$ in log density. The temporal
momenta are $(2j+1)\pi/N$ modulo $2\pi$ also for odd $N$.

For the absolute upper comparison work in temporal gauge with
the holonomy retained. The coherent trace at a fixed field is
a product of the $F(U_t)$ at spatial slices $t$ and a unitary
implementing the holonomy. At flat links the trace is ordinary.
Thus, writing $F_0=F(1)$,

$$
 |p(D_m)|\le 2^{6V_s}\prod_{t\ \mathrm{slices}}\|F(U_t)\|,
 \qquad
 \|F_0\|^N\le p(D_m(1))=\operatorname{Tr}F_0^N .
$$

Along a unit-speed one-bond rotation the [canonical two-row
bound (7)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
gives $-C_J F\le\partial F\le C_J F$ as forms: the differentiated
spatial hopping is a fixed number of row pairs with bounded
coefficients, $B_m\ge(1+m)1$. Integrate along shortest arcs,
of length at most a constant times the chord. For
$D(U)=\sum_{e\ \mathrm{spatial\ bonds}}\|1-U_e\|_{\rm op}$
in any chosen spatial frame this gives

$$
 e^{-C_J D(U)} F_0\le F(U)\le e^{C_J D(U)} F_0,\qquad
       \|\log F(U)-\log F_0\|\le C_J D(U).                            \tag{7}
$$

The second estimate follows by the integral formula for log
and reversal of order under positive inversion. Under spatial
gauge changes $F$ is unitarily conjugated.

On each slice partition the spatial circles into intervals of
lengths in $[R,2R]$, $R=\lfloor\beta^{1/4}\rfloor$, and choose
an independent uniform translation of the partition. Use the
increasing-coordinate tree in each box. Write $U^{\rm tr}$
for links in this frame and $\mathbb E_{\rm tr}$ for the
translation average. Then

$$
 \mathbb E_{\rm tr} D(U^{\rm tr})
 \le C V_s/R+C R\sum_{f\ \mathrm{spatial\ faces}}\sqrt{2E_f}.          \tag{8}
$$

The first term counts boundary bonds. For internal bonds sort
the added step past the later runs of the tree, at most $4R$
interchanges. Charge one face chord per interchange. The list
of all charged faces with multiplicities translates with the
partition and has length at most $12R V_s$. Thus each face
has mean multiplicity at most $12R$. This proves (8). The
same estimate holds with a common translation at all times.

Let $E$ be the sum of all face deficits in spacetime. On
$\beta E\le A V$, with fixed $A$, sum (8) over slices, apply
Cauchy–Schwarz, and use (7) in the trace norm bound above.
The cost per volume is at most
$C_{J,A}(1/N+1/R+R/\sqrt\beta)$. Therefore

$$
         |p(D_m)|\le p(D_m(1))\, e^{C_{J,A} V\beta^{-1/4}} .          \tag{9}
$$

This bound concerns the vacuum coefficient only. The same
frame in the positive spatial measurement, using (1), satisfies
$\mathbb E_{\rm tr,slice}D(U^{\rm tr})\le C_J V_s\beta^{-1/4}$.

## 4. Two differentiated estimates

For the spatial patch let $H_x$ denote the translate by $x$
of the square on the first line of (2). Take $S$ to be either
the sum over all sites of $H_x-3w^T P w$, or the sum over one
temporal orientation of $\beta E_f-\mu$, with
$\mu=3(V-1)/(4V)$. The latter centering is half the three-color
trace per face: $P$ has rank $3(V-1)$ and six equivalent
orientations. For all sufficiently small real $|s|$,

$$
 \frac1{Z_1}\int |p(D_m)| e^{sS}e^{-\beta E}\,dU
                  \le e^{C_J V(\eta+s^2)}.                          \tag{10}
$$

Here $dU$ is product Haar. To specify the uniformity of this
application of [the quadratic tilt (2)](signed_clover_contact_dec12.md)
and [the one-orientation tilt (6)](electric_thermal_law_dec12.md),
use $|S|\le C(\beta E+V)$. The complement of the shell in (9)
costs at most $e^{-V}$ by spending a quarter of its action,
using $|p(D_m)|\le(8+m)^{6V}$, the canonical lower bound
for $Z_1$ and $Z_{\rm g}(\beta/2)\le2^{9V}Z_{\rm g}(\beta)$,
and taking $A$ sufficiently large. On the shell (6),(9) remove
the fermionic factor for this upper bound at log cost
$C_J V\eta$.

The remaining pure bounds use [open boxes, §2](creutz_response_dec12.md)
of sides in $[L,2L]$. The fraction of translates retaining each
fixed patch in one box is at least $1-C/L$ by the boundary
count. Apply Jensen over translations after dividing each
retained sum by this fraction. On good boxes the squared
linear curl replacement costs at most $C(v+\beta\|BX\|^2)/L$
per box of $v$ sites, with $BX$ here the open linear curl of
the tree-frame logarithms. Bad boxes cost an arbitrarily large
fixed exponential in $-v$ by the remaining action. For the
Gaussian integrals the open and periodic projections differ
in trace norm by at most $CV/L$: the ranges agree after
deleting boundary rows, and the number deleted is at most
$CV/L$. Indeed restricting a periodic link field gives the
open curls and every assignment of internal links extends
to a periodic link field. The rank loss is at most the number
of deleted rows in either range. The precision change costs
$O(V/L)$ in log. The retained quadratic matrix has bounded norm
by bounded overlap, so its centered log determinant costs
$O(Vs^2+V/L)$ by the scalar log series. These are precisely
the box and projection estimates in the cited tilts; all use
only $N\ge 2L$ and $V/L$ boundary counts. This proves (10).

For $H_x$ the physical log partition with the tilt is convex
in $s$ as in (3). Both signs $s=\pm\sqrt\eta$ give the first
line of (2). For a temporal orientation replace $\beta$ by
$\beta e^h$ there and apply the kinetic log-multiplier tangent
of [§5, (11)–(13)](electric_thermal_law_dec12.md). In detail,
put $c_l=l+3/2$ and $\phi_{c_l}=\sqrt{\beta^2+c_l^2}-\beta$.
The adjacent Bessel estimate there yields

$$
 \begin{aligned}
 h\,\mathbb E_Q(\phi_{c_l}-3/2)
 &\le \mathbb E_Q\log\frac{\lambda_l(\beta e^h)}{\lambda_l(\beta)}
                       +C_J(h^2+|h|/\sqrt\beta)\\
 &\le (1-e^h)\mu+C_J(\eta+h^2+|h|/\sqrt\beta).
 \end{aligned}
$$

The first inequality uses (1) for the first two moments of
$c_l/\sqrt\beta$. For the second, truncate the logarithm
first as in the cited tangent and use (10) at $s=1-e^h$.
Both signs $h=\pm\sqrt\eta$ give
$\mathbb E_Q\phi_{c_l}=3/4+O_J(\sqrt\eta)$. Finally

$$
 0\le \frac{c_l^2}{2\beta}-\phi_{c_l}
    =\frac{\phi_{c_l}^2}{2\beta}\le\frac{c_l^4}{8\beta^3},
 \qquad c_l^2-l(l+2)=l+9/4 .
$$

By (1) the two replacements together cost $O_J(\beta^{-1/2})$
in the mean. This proves (2).

[Finite checks](check_wilson_all_periods_dec12.py) cover the slab
counts, reflected marks, time cuts, volume cancellation, tree
charges and the moment substitution.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
