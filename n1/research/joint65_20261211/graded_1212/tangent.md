# A graded short-distance limit of the massless overlap measure

Li Botao (李博滔), operator. ChatGPT GPT-6, /root. Issue #305,
adjoint overlap. Input main 273f9dd0e56da557f47bb04152d118b982e38027.
The question is whether physical gluino and clover insertions can occur
together in an actual positive scaling limit in which to test the charge.
The result here is an **iterated ultraviolet limit**, with a restriction
on the rows on the logarithmic trajectory. It does not assert the
fixed-physical-distance interacting reconstruction.

## 1. Sources and order of limits

Use [the local Wilson law](../../overlap_adjoint_20261205/running_local_wilson_law.md)
(1)–(2) at zero mass, zero center background, $N=32\cdot3^j$,
$\beta=4\log N/K_0$, $g=2/\sqrt\beta$. The spinor and ordered positive
Berezin exponent are those of [the measure](../../overlap_adjoint_20261205/measure_and_chiral.md)
and [the current](../../overlap_adjoint_20261205/ward20_current_and_defect.md)
(1). The November donor
[Gap.lean lines 20–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
takes the unitary forward difference with positive gamma coefficient.
[Overlap.lean lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
uses $D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$ and the gapped
sign square. We use its full domain and no projected columns. In particular
$2D-1$ is unitary, so $D$ is normal and $D^\dagger D=(D+D^\dagger)/2$.
The spin matrices, $C$, time label 4, thermal seam and periodic gauge
fields are unchanged. No fermionic inverse is taken on a singular field.

Work first with a fixed finite set of sites on the infinite lattice, lifted
inside the torus with its signed seam moved outside that set. Parallel
transport all color indices by fixed paths to a common site. Contract to
a singlet under the remaining color rotation. Use $F_{\rho\sigma}^a/g$
and rows of
\[
 [1-(1-D^\dagger D)^\ell]\lambda,\qquad \ell=1,2,\ldots .
\]
One of the gluino factors in the entire word can instead be the **bare**
$\lambda$. In particular we can keep a complete bare current. In words
of more than two curvatures, initially cap their rescaled Euclidean lengths
at a fixed height by radial truncation. This acts on the observable only.
With at most two no cap is required. One can also leave two uncapped
in a longer word. In order, take

1. $N\to\infty$ at fixed sites, paths, heights and $\ell$.
2. Remove any caps and take $\ell\to\infty$.
3. At distinct continuum positions evaluate at sites $\lfloor R x\rfloor$,
   then take $R\to\infty$, with the engineering factors $R^2$ on
   curvature and $R^{3/2}$ on a gluino. Thus the current factor is
   $R^{7/2}/g$ on the original $S_\mu$. Here $R$ counts lattice spacings.

The first limit includes every finite collection required at each later
fixed $R$. Equivalently there is a common diagonal sequence on a countable
test dictionary, with $R/N\to0$, by taking each inner accuracy below
$1/j$ for the first $j$ tests. It gives no predetermined rate of removal.
All bare complementary contributions are retained in the identity obtained
by expanding each $\lambda$ as the above row plus $(1-D^\dagger D)^\ell
\lambda$, and each curvature as capped plus excess. We estimate the stated
summand. In particular this is no estimate of the omitted low modes in
two simultaneous unfiltered rows on the running trajectory.

## 2. The mixed law before the dilation

For invertible $D$ the ordered covariance is $D^{-1} C$ since
$-(CD)^{-1}=-D^{-1}C^{-1}=D^{-1}C$. Transposition across $C$ preserves
$D$, and preserves $D^\dagger$ by $D^\dagger=\mathrm{chir}\,D\,\mathrm{chir}$
and $[\mathrm{chir},C]=0$. The covariance with one filtered end is
\[
 D^\dagger\sum_{r=0}^{\ell-1}(1-D^\dagger D)^r C.
\]
With two ends insert $1-(1-D^\dagger D)^\ell$ just before $C$.
Each has norm at most $\ell$ and both are polynomials. On any singular
field the kernel has dimension at least two by skewness. Every filtered
row vanishes on that kernel, and the one remaining row cannot saturate
it. Thus every word integral equals the original vacuum Pfaffian times the
Pfaffian of these polynomial entries, also there. There is no change of
the integrated denominator. Odd readings vanish. This argument does not
assume index divisibility.

In the common tree frame **each entry** of either covariance converges
in probability to its infinite identity-link value. Indeed approximate
$D$ by the range-polynomials of
[temporal forms](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
(33)–(34), with norm error at most $512(1023/1024)^p$. For a monomial
of length $d$ the telescoped norm error is at most
$d\,512(1023/1024)^p[1+512(1023/1024)^p]^{d-1}$.
At fixed order its entries with the two stems are finite sums of adjoint
holonomies of fixed closed paths times spin matrices. All these holonomies
tend to identity in probability by the local loop law. There is no winding
for sufficiently large $N$. Apply the same norm bound at trivial links on
the infinite lattice, then send $p$ to infinity. This also proves independence
of the choice of the fixed stems. Gauge averaging at the common root turns
each bounded continuous joint test into a rotation-invariant one, to
which the loop law applies by tightness and Lipschitz approximation on
compact sets.

The tangent basis $-i\sigma_a$ of that law is $2T_a$. Thus
$(U_p-U_p^{-1})/(2g)$ has limiting color coordinates equal to the
oriented plaquette curls of the Gaussian in (1) there. In fact
$(U-U^{-1})/2$ is the traceless part of $U$ and $g\sqrt\beta=2$.
A clover is their four-corner average. The plaquette variables
$\beta(1-\operatorname{Tr}U_p/2)$ converge in law **and** in mean
to the same nonnegative integrable variable by (2). Their tails are
uniformly integrable by truncation. Writing the two eigenvalues as
$e^{\pm i\theta}$, $\sin^2\theta\le2(1-\cos\theta)$ bounds the
squared lengths in the same way. The product of any two lengths is
bounded by half the sum of their squares. The uniform boundedness
of the polynomial Pfaffians at fixed $\ell$ now proves joint moment
convergence with the stated caps. After this step all gauge moments
are Gaussian, so cap removal is ordinary dominated convergence.

At identity links, writing $b=-1+\sum_\mu(1-\cos k_\mu)$ and
$\omega^2=b^2+\sum_\mu\sin^2 k_\mu$, the symbol is
\[
 D(k)=\frac{\omega+b+i\sum_\mu\gamma_\mu\sin k_\mu}{2\omega},
 \qquad D(k)^{-1}=1-\frac{i\sum_\mu\gamma_\mu\sin k_\mu}{\omega+b}.
\]
The inverse follows by multiplying by the opposite gamma sign and using
$(\omega+b)^2+\sum\sin^2 k_\mu=2\omega(\omega+b)$.
Only $k=0$ has a zero, because at other corners $b\ge1$.
Near zero $\omega^2=1+2\sum_{\mu<\nu}(1-\cos k_\mu)(1-\cos k_\nu)$,
so $\omega+b=|k|^2/2+O(|k|^4)$. The inverse is locally integrable.
The scalar filter belongs to $[0,1]$ and tends to one almost everywhere.
Dominated convergence of each entry followed by the finite Wick sums
proves the full free lattice law in step 2, with covariance $D(k)^{-1}C$,
independent of the Gaussian curls. This conclusion also applies whenever
a different inner limit supplies the same two free lattice laws.

## 3. Uniform separated limits, including derivatives

Use Fourier inversion with $e^{ik\cdot(x-y)}d^4k/(2\pi)^4$. The
gauge kernel is obtained by taking a curl in each variable on
$\delta_{\mu\nu}/(4\sum\sin^2(k_j/2))$, with the four-corner filter
$(1+e^{-ik_\rho})(1+e^{-ik_\sigma})/4$ on the first curl and its
conjugate for the corresponding second curl. The forward difference is
$e^{ik_\rho}-1$. These follow by summing the directed edges in (1)
of the loop law. On the annulus $1/2\le |u|\le2$, with $k=r u$,
the fermion symbol times $r$ and the double-curl symbol without a
factor extend smoothly in $(r,u)$ to $r=0$. Divide the denominators by
$r^2$ and the odd numerator or each curl by $r$ to see this directly.
The limits are $-2i\gamma\cdot u\,C/|u|^2$ and the two continuum curls
of $\delta_{\mu\nu}/|u|^2$. Every extra lattice difference divided by
$r$ is smooth there and limits to the corresponding derivative multiplier.

For clarity let $d=3$ for the gluino pair, $d=4$ for the curvature pair,
and add one to $d$ for each difference. A smooth partition into dyadic
annuli of radii $r$ obtained by subtracting adjacent dilations of a cutoff
gives a bound for the coefficient at nonzero integer displacement $z$
\[
 C_M r^d(1+r|z|)^{-M}.
\]
The volume contributes $r^4$, the multiplier $r^{d-4}$. Integrate
$M$ times in a coordinate with $|z_j|\ge |z|/2$ in the rescaled annulus
and use the absolute bound when $r|z|\le1$. The smooth periodic remainder
has the same bound at unit radius by periodic integration by parts.
After multiplication by $R^d$ the tails $Rr<\epsilon$ and $Rr>L$
are at most constants times $\epsilon^d$ and $L^{d-M}$ for $M>d$,
uniformly on compact separated sets. In the middle use $q=Rk$ on a
fixed smooth annulus and the above smooth extension, with
$z/R\to x-y$ uniformly. The continuum tails satisfy the identical
bounds. Smooth cutoffs can be placed at $\epsilon,L$ with bounded
rescaled derivatives. This proves the claimed off-diagonal convergence,
including scaled central, backward and forward differences. Local
unitarity of the frame is used in step 1, before taking any difference.

Write $G(x)=1/(4\pi^2|x|^2)$, the Fourier inverse of $1/|k|^2$
by integrating $(4\pi t)^{-2}\exp(-|x|^2/(4t))$ over $t>0$.
The answers per color are
\[
 \langle\lambda(x)\lambda(y)^T\rangle=-2\gamma\cdot\partial_x G(x-y)C,
 \qquad F=dA,\qquad
 \langle A_\mu(x)A_\nu(y)\rangle=\delta_{\mu\nu}G(x-y)
\]
inside curls. Distinct colors are independent. $A$ here only describes
the curl covariance. Each current contains one curvature and one
gluino, hence has no internal contraction. Products of these currents and
elementary insertions at mutually separated points converge by multiplication
of the displayed kernels and the ordered Wick rule. Differences of products
use $(fg)(x+e)-(fg)(x)=(f(x+e)-f(x))g(x+e)+f(x)(g(x+e)-g(x))$.
Uniform convergence also gives convergence for Riemann sums on disjoint
compact supports. There is no claim about a coincident extension obtained by
a bare pointwise limit.

## 4. Physical reflected space of this limit

On the logarithmic trajectory the filtered row is not supported
strictly in the positive-time half at finite spacing. Our sign statement
is for the resulting local kernels only. For singlets separately in
each half choose stems and a root inside that half. To evaluate the
combined reading, join the roots by an additional path: rotating all
indices of one singlet leaves it unchanged. The frame argument in §2
therefore applies to the cross pairings as well. The
[fixed-box weak-coupling calculation](ward/central_holonomies.md) supplies
the same step-2 kernels for unfiltered tests in its own order of limits.

The reflection on the gluino is $C\gamma_4$ with order reversal,
as in [temporal forms](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
(9)–(17). The gauge electric curl is reflection odd. A link-plane shift
of one lattice unit disappears in step 3. For spatial momentum $p\ne0$
write $w=|p|$. For reflected time separation $-s<0$ the scalar spatial
transform is $e^{-ws}/(2w)$ by the elementary one-dimensional inverse
of $-\partial_t^2+w^2$. Thus the reflected spin kernel is
\[
 e^{-ws} C\gamma_4(-\gamma_4-i\gamma_jp_j/w)C
 = e^{-ws} C(1+i\gamma_4\gamma_jp_j/w) C^\dagger .
\]
The middle gamma product with $i$ is a Hermitian involution before
adding 1. This has rank two and eigenvalues 0 and 2 for the sum,
with the original factor two retained. For the curls, the spatial
polarization metric is the transverse projector
$\delta_{ij}-p_ip_j/w^2$ with weight $1/(2w)$. Indeed the two
magnetic curls kill $p$ on both sides, one magnetic curl kills a
longitudinal term on the other side as well, and for two electric
curls reflection gives $(w^2\delta_{ij}-p_ip_j)/(2w)$. These are
exactly the kernels obtained by taking the curls on transverse spatial
waves, temporal potential zero.

On Wick words internal contractions have been subtracted. The cross
contractions form symmetric tensor products on the curl factors and
exterior tensor products on the gluino factors, because the order on
the left is reversed. Thus arbitrary finite Gram matrices are positive
here, including odd words. This supplies the sign hypothesis used in
[November coreSchwarz, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33)
on this limit only. In particular this is a direct free-field
verification, without importing a sign for the interacting history law.
Wick subtraction at distinct fixed times is triangular in the degree,
and is realized by combinations of lower words with the limiting internal
contractions. No singular extension at a common time is needed to span
a dense space. Fixed strictly positive distinct times, with arbitrary
spatial smearings, already give dense one-particle factors in each
slot. The scalar exponentials are nonzero, the curls span both transverse
polarizations away from zero, and the spin matrix spans its range. One
may first restrict the density argument to compact momentum annuli,
where the inverses on these ranges are bounded, then exhaust them.
Fourier transforms of compact smooth spatial tests are dense for these
weighted factors by smooth approximation and spatial cutoff. Tensor
products give the full Fock completion, followed by the compact global
color average for gauge-invariant words. The average is a bounded
projection and commutes with translations. All three colors and both
spin polarizations occur. Time translation is multiplication by
$e^{-tw}$ on each leg, so the energy is the sum of the same $w$'s.

The [operator argument](operators.md) uses precisely this space.
The result leaves the full undressed interacting infrared theory,
physical wavefunction factors, low-mode comparison and sign of general
positive-time histories on the coupled trajectory unresolved.
