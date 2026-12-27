# Uniform vacuum separation for the odd curl without local spectral projections in the original theory

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap, after D08, D09 and F05.
Li Botao, operator. OpenAI Codex GPT-6, 27 December 2026 UTC.
Input main **387424cb8646ff0d0a29a94401ec3675a5fa11a5**.
The file scope is this [mass-gap directory](README.md).
The extra hypothesis $\xi\ne0$ in the application is open. No grade change.

Let $H$ be the Hamiltonian in one vacuum sector, $P_L$ its projection onto $[0,L]$,
$\Omega$ the unit vacuum. In [Curl (2)](../overlap_adjoint_20261205/overlap_curl_identity_dec27.md)
the odd curl is $C=p_1\mathsf a_2-p_2\mathsf a_1$. Here $1,2$ are the two components
in the chosen undotted spin frame, $p_\alpha=\partial_{\alpha+}$ and $\mathsf a_\alpha$
is the stated supercurrent descendant. Write $C(z)$ for its dotted polarization as in
[Xu](https://arxiv.org/abs/2612.20720v2) §6. We use his energy units for estimates.
Positive constants in inequalities may depend on the sector and the finite list of fields.

**Claim.** Under the separated descent and simple-root inputs of §3,
for every component and its adjoint,
$$
 \lim_{E\downarrow0} E^{-9/2}\|P_E C(z)P_E\|=0 .
 \tag{1}
$$
The real projected tensor $D_I$ of Xu (7.1), with $I$ a component label, is obtained
by one more charge variation and conjugation. Thus
$\lim_{E\downarrow0} E^{-5}\max_I\|P_E D_I P_E\|=0$.
Only the ordinary graded locality on the smooth domain
$\mathcal D_\infty=\bigcap_m D((1+H)^m)$ is used in the input theory.
We prove neither essential self-adjointness of its general fields nor affiliation of
their closures with a net. We construct bounded measurements only after taking a
low-energy limit, where the odd curl has a linear energy bound.

## 1. Narrow transverse momentum

All local operators below, including their adjoints and charge variations, act on the
smooth domain after compact smooth smearing. Assume the spectrum condition, a unique
translation-invariant vacuum, a cyclic local polynomial domain dense in every energy
norm, spacelike graded commutation, translation covariant polynomial energy bounds
and the supersymmetry algebra of [Sectors, Theorem 3](../overlap_adjoint_20261205/overlap_schedule_sectors_dec26.md).
In particular a real charge $Q_0$ has $\|Q_0P_L\|\le c\sqrt L$, commutes with translations
and squares to a fixed multiple of a null translation generator. Four independent
null directions suffice. We can use $Q(u)+Q(u)^*$ for a spinor $u$,
where $Q(u)=u^\alpha Q_\alpha$. The coefficient of the generator is the one
in [Forward cone (30)](../overlap_adjoint_20261205/overlap_forward_cone_dec26.md).

Write $k$ for output minus input four-momentum. Multiplying by a smooth compact
function of $k$ means integrating translates against its inverse Fourier transform.
On any two spectral bands this costs at most its inverse-transform $L^1$ norm.
This norm is invariant under invertible linear changes of $k$. A fixed smooth
partition on $|k|/t$ between $1/2$ and $2$ will be called a shell of radius $t$,
using the Euclidean norm. Angular patches are smooth and taken from finite covers.
All multiplier estimates hold for bounded families of the cutoffs in smooth norms.

For an odd compactly localized smear $A$ write $A_{\mathbf x}$ for spatial translation.
If $F$ is any spectral subprojection of $P_L$, then
$$
 \left\|\int h(\mathbf x) A_{\mathbf x}\,d^3\mathbf x\,F\right\|^2
 \le \iint |h(\mathbf x)h(\mathbf y)|
 \|F\{A_{\mathbf x}^*,A_{\mathbf y}\}F\|\,d^3\mathbf x\,d^3\mathbf y
 \le c_L\|h\|_2^2 .
 \tag{2}
$$
The dropped square is positive. The integrand vanishes outside
$|\mathbf x-\mathbf y|\le R$ for a fixed $R$ by locality. Inside, use the bounds
on $A P_L,A^*P_L$ and Cauchy–Schwarz in $\mathbf x$ for each difference.
A smooth spatial box of widths $b_1,b_2,b_3$ therefore costs at most
$c_L(b_1 b_2 b_3)^{1/2}$, by Plancherel. For a point or a form at fixed
separated sites use a compact smooth time convolution nonvanishing in Fourier
space on the transfer interval, then undo it on that interval by a smooth
multiplier. This has fixed cost on each fixed interval.

Let $F$ now restrict energy to $[0,L]$ and two transverse momentum coordinates
to intervals of length at most $\delta\le1$. For every even local smear $B$,
with $\omega(B)=\langle\Omega,B\Omega\rangle$,
$$
       \|F(B-\omega(B)1)F\|\le c_{L,B}\sqrt\delta .
       \tag{3}
$$
Indeed on a patch take $Q_0$ with the corresponding transfer component of
modulus at least $ct$. In
$\{Q_0,[Q_0,B]\}=[Q_0^2,B]$,
the inner odd operator is local. The outer charge costs at most $2c\sqrt L$.
The inverse derivative costs $c/t$. Insert a spatial box equal to one on the
allowed transfers, with widths bounded by
$c\min(\delta,t),c\min(\delta,t),ct$. The shell costs at most
$c_{L,B}\min(\delta,t)t^{-1/2}$. The two dyadic series on the sides of
$t=\delta$ both have sum bounded by $c_{L,B}\sqrt\delta$.

Here and below the zero-transfer term in the original sector is the vacuum value.
Indeed the shell sum converges in norm. Subtracting it leaves a distribution supported
at zero in transfer, hence a polynomial in translation, bounded on the compressed
space and thus constant. Average translates against a smooth normalized test
dilated in a spacelike cone away from its vertex. On local vectors the average
passes through the preparations by locality. Acting on the vacuum it converges
in every fixed energy norm to the vacuum projection by the spectral theorem.
The polynomial bounds and graph density extend the calculation to bounded
energy vectors. The same proof applies to odd fields with graded signs and
zero vacuum value. In (3) all bounds are uniform on families with common
support radius and common bounds for the required smears, adjoints and variations.

Apply (3) to $B=\{A^*,A_{\mathbf y-\mathbf x}\}$ in (2).
The differences used lie in a fixed ball. The operators are even and the bounds
follow by composition on $\mathcal D_\infty$, also for variations. The vacuum
term is bounded by $\|A\Omega\|^2+\|A^*\Omega\|^2$. Consequently
$$
 \left\|\int h(\mathbf x)A_{\mathbf x}\,d^3\mathbf x\,F\right\|^2
 \le |B_R|\big(\|A\Omega\|^2+\|A^*\Omega\|^2+c_{L,A}\sqrt\delta\big)\|h\|_2^2 ,
 \tag{4}
$$
where $|B_R|$ is the volume of the spatial ball of radius $R$.
The term independent of $\delta$ now has **no dependence on $L$**.
The limit $\delta\downarrow0$ will always be taken at fixed $L$.

## 2. A boost chosen by transfer

Write $A_t$ for restriction to a transfer shell of radius $t$, dropping the
spatial translation subscript of §1. Suppose the odd form $A$ at the origin,
or at a fixed group of sites, has boost weight $j$ in the convention
$U_\eta^{-1}AU_\eta=e^{j\eta}A$. The boost fixes the site offsets.
For each fixed $L,s>0$,
$$
 \limsup_{E\downarrow0} (Es)^{-j-1}
       \|P_{EL} A_{Es} P_{EL}\|\le c_A .
 \tag{5}
$$
The constant is independent of $L,s$. Boost the two bands by rapidity
$\log(1/(Es))$. The transformed energies are at most $cL/s$, their transverse
widths at most $2EL$. The transformed transfer has bounded time and longitudinal
components and transverse widths at most $cEs$. Use a single compact time
smear with Fourier transform nonzero on the **transfer** interval, independent
of $L/s$. Undo it with a fixed multiplier. Insert a spatial box equal to one
on the boosted transfer support, then the transformed shell cutoff. The latter
has bounded cost by §1 even though one transformed width collapses.
Equation (4) for the smeared field gives a factor $Es$ from the square root of
the spatial volume. Undoing the boost contributes $(Es)^j$. The error in
the squared estimate goes to zero with $E$ for each $L,s$. This proves (5).

For an even form $B$ of weight $j$ take a transfer patch where the component
along the weight $+1$ null generator has modulus at least $cEs$ before the
boost. The generator expands under conjugation by $U_\eta^{-1}$ while its
eigenvalue on the transformed vectors contracts. Division is in the original
frame. The two inner
variations in the superalgebra have weight $j+1/2$. Applying (5), then the
outer charge and the derivative inverse, gives
$$
 \limsup_{E\downarrow0} E^{-j-1}
    \|P_{EL}B_{Es}P_{EL}\|
 \le c_B\, L^{1/2}s^{j+1/2}.
 \tag{6}
$$
Indeed the cost is $\sqrt{EL}(Es)^{j+3/2}/(Es)$.
For the original coarse bounds boost by $\log(1/(EL))$ when $EL\le1$.
The spatial widths are then $cEs,cEs,cs/L$. For $0<s\le cL$,
(2) and the same derivative argument give
$$
 \begin{aligned}
 \|P_{EL} A_{Es}P_{EL}\|&\le c_A(EL)^{j+1}(s/L)^{3/2},\\
 \|P_{EL} B_{Es}P_{EL}\|&\le c_B(EL)^{j+1}(s/L)^{1/2}.
 \end{aligned} \tag{7}
$$
These bounds also apply on a fixed larger band by enlarging constants.
For point fields, the extremal boost components in any open set of allowed
axes span the representation used here. For a pure dotted spin these are
powers of a binary linear form. For the vector and the mixed types this
follows by restricting to spatial rotations. The tensor of opposite extreme
weights of spins $j_1,j_2$ has projection of squared norm
$$
 \frac{(2l+1)(2j_1)!(2j_2)!}
 {(j_1+j_2-l)!(j_1+j_2+l+1)!}>0,\qquad
 |j_1-j_2|\le l\le j_1+j_2
$$
in each allowed spin $l$ by the extreme Clebsch–Gordan formula.
Analyticity gives spanning on the open set. Use finitely many choices
on each of finitely many patches. For fixed offsets we use only the
components and axes in the descent identity.

**Strict vacuum version.** For fixed $s,L$, the left side of (5) with
input $\Omega$ and output restricted to timelike momenta is zero.
For the fixed time smear let $\psi$ be its vacuum vector, $\mu$ its joint
spectral measure. Its spatial projection has bounded density by (2)
on $\Omega$, for arbitrary Schwartz $h$. With $\epsilon=Es$ the boosted
region is inside
$$
 p^0\le c,\qquad |\mathbf p_\perp|\le c\epsilon,\qquad
 0<p^0-|\mathbf p|\le c\epsilon^2 .
$$
Average $\psi$ against a smooth approximate identity $f_\delta$ on spatial
rotations, with Haar mass one. For fixed $\mathbf p$ the aperture occupies
at most $c\min(1,\epsilon^2/|\mathbf p|^2)$ of the directions. Cauchy–Schwarz
bounds the squared projected norm of the average divided by $\epsilon^2$ by
$$
 c\|f_\delta\|_2^2
 \int_{\substack{p^0\le c\\0<p^0-|\mathbf p|\le c\epsilon^2}}
 |\mathbf p|^{-2}\,d\mu(p)\ \longrightarrow\ 0 .
$$
The dominating integral is finite by the density in three spatial dimensions.
For the residual field, (2) on $\Omega$ costs at most the common volume
times the sum of the squared residual vacuum norms for it and its adjoint,
both tending to zero by strong continuity. Take $\epsilon\downarrow0$ first.
This also proves the timelike strict version of (6), since charges preserve
the spectral support. This paragraph gives the part of Xu C.2 used below.

## 3. The odd field before the last charge

Use the two-color identity of [the descent calculation](gap_separated_descent_dec27.md),
with $v$ the sector value of $\varphi$, $v^2=\xi\ne0$.
The null direction $n$ is perpendicular to the spatial line $w$, $z$ its
dotted spinor. For the component $a_n$ of Xu's descendant, $q$ the other
dotted charge and $R\ge1$, the input is
$$
  2v\cos(k\cdot w/2)a_n=
   \partial_n\left(K_w+\int_1^R N_r\,\frac{dr}{r}\right)
   +q\left(Z_{w,n}+\int_1^R M_r\,\frac{dr}{r}\right)
   +\partial_n Y_>-W_R .
 \tag{8}
$$
Here $K_w,N_r$ are linear in $z$, $Z_{w,n}$ is an even local form
of weight two on a fixed segment, and $Y_>$ is a finite sum of odd
point fields of pure dotted spin at least $3/2$. The weight-two form
$r^4 M_r$ and the odd weight-$3/2$ form $r^{9/2} W_r$ have uniform
polynomial bounds with their variations in units with Hamiltonian $rH$
and charges $\sqrt r\,Q$. Their sites are fixed in those units.
We also use the smooth finite-patch recovery modulo the gradient
in (8), at cost at most $cEs$ for the curl on the shell $Es$.
The cosine is bounded away from zero after division by $2v$ on small
shells. No assertion here is uniform at $v=0$.

Put $R=1/(EL)$. First, (7) in the scaled units gives
$$
 \begin{aligned}
 \|P_{EL}(M_r)_{Es}P_{EL}\|
 &\le c r^{-4}(rEL)^3(s/L)^{1/2}
   = c r^{-1} E^3 L^{5/2}s^{1/2},\\
 \|P_{EL}(W_R)_{Es}P_{EL}\|
 &\le c(EL)^{9/2}(s/L)^{3/2}.
 \end{aligned}
$$
The cost of $Z_{w,n}$ is the first bound at $r=1$.
For $\partial_nY_>$ it is at most $cEs(EL)^{5/2}(s/L)^{3/2}$.
A charge on the first two even terms costs $c\sqrt{EL}$.
After multiplication by the curl factor and using $s\le cL$ this gives
$$
 \|P_{EL} C(z)_{Es}P_{EL}\|\le c E^{9/2}L^3s^{3/2}.
 \tag{9}
$$
There is no constant term at zero transfer by the derivative in $C(z)$.
In particular $\|P_E C(z)P_E\|\le cE^{9/2}$.

At fixed $r$ apply (6) in the units $rH$, with $E$ replaced by $rE$.
The vacuum norms in (4) are uniformly bounded in these units.
Therefore
$$
 \limsup_{E\downarrow0} E^{-3}\|P_{EL}(M_r)_{Es}P_{EL}\|
       \le c r^{-1}L^{1/2}s^{5/2}.
$$
Extend the integrand by zero above $1/(EL)$ and use the preceding
$r^{-1}L^{5/2}s^{1/2}$ majorant for the limsup under $dr/r$.
For $Z_{w,n}$ use (6) directly. For $Y_>$ use (5) on the extreme
components and then the spanning argument. Spins above $3/2$ give
zero in this limit. The endpoint $W_R$ vanishes after the extra
curl factor. Thus
$$
 \boxed{\displaystyle
 \limsup_{E\downarrow0} E^{-9/2}\|P_{EL} C(z)_{Es}P_{EL}\|
    \le c\left(Ls^{7/2}+s^{9/2}\right) .}
 \tag{10}
$$
Both derivatives on $Y_>$ count. For the integral and $Z_{w,n}$ the
two half-powers of $L$ are from (6) and the remaining $q$.
All constants in (10) are independent of $L,s$.

On the vacuum with timelike output the right side of (10) can be
replaced by zero by §2 and the same majorant. There is also no null
part of $C(z)\Omega$. Indeed [Algebra (17)](../overlap_adjoint_20261205/overlap_supercharge_algebra_dec25.md)
gives $\bar J_{\beta++}=-\bar{\mathsf q}_+ R_{\beta+}$ for the axial
vector $R$. The covariant positive matrix measure of $R\Omega$ on the
punctured null cone is longitudinal. To see this, average its Lorentz
covariance identity against a smooth compact group test of integral one.
The orbit map is a submersion, so the averaged measure has smooth
density relative to invariant cone measure. This can be seen in local
product coordinates on the group by integrating first over the stabilizer.
At one point the range of the positive matrix carries a unitary little
group action in the metric from its inverse on the range. Null rotations
act unipotently in the vector representation. Their restriction must
be the identity since a unitary unipotent matrix is the identity.
Their common fixed space is the momentum line. Thus
$p_1R_{2+}-p_2R_{1+}$ has zero null part. The charge commutes with
spectral projections and kills $\Omega$. The derivative eliminates the origin.
The conjugate calculation holds for the adjoint. Sum the timelike bounds
using (9) as a summable majorant to obtain
$$
 \lim_{E\downarrow0}E^{-9/2}
   \left(\|P_E C(z)\Omega\|+\|P_E C(z)^*\Omega\|\right)=0 .
 \tag{11}
$$

## 4. A limit retaining the norm on the low band

Suppose (1) fails along $E_i\downarrow0$. In units with translations
$U(x/E_i)$, energy $H/E_i$ and charges $Q/\sqrt{E_i}$, take the form
$$
                  X_i(x)=E_i^{-9/2}C(z)(x/E_i).
$$
There are two sequences of unit vectors of scaled energy at most one
whose matrix elements of $X_i(0)$ stay bounded away from zero and
are real positive after adjusting one phase. By (9) and the original
high-energy polynomial bound there are $c,m$ independent of $i$ with
$$
 \|P_{E_i L}X_i(0)P_{E_i L}\|\le c(1+L)^m .
 \tag{12}
$$
Indeed above the fixed small physical threshold one may absorb
$E_i^{-9/2}$ into $c L^{9/2}$. The same holds for adjoints.
For smooth spacetime smears $f$ this implies, writing $I_j=[j,j+1)$
for the **scaled** intervals,
$$
 \|P_{I_j} X_i(f) P_{I_k}\|
 \le c_N(1+j+k)^m(1+|j-k|)^{-N} p_N(f) .
 \tag{13}
$$
Here $p_N$ is a continuous Schwartz seminorm. Restrict the time
Fourier transform smoothly to $[j-k-2,j-k+2]$, equal to the original
on the transfer interval, and use the inverse-transform $L^1$ cost.
The same estimate, with a higher polynomial if needed, holds for the
charge variations. In particular all these operators have uniform
bounds from a sufficiently high energy norm to any prescribed lower one.

For precision take a free ultrafilter on the integers. Take sequences of
vectors with bounded norms and a common finite scaled energy bound.
Use the ultralimit of the scalar products, divide out zero norm and
complete. This Hilbert space keeps both sequences of test vectors.
The scaled translations give a strongly continuous group, since on
each band the spectrum condition gives a common Lipschitz constant.
We use $H,P_L$ for its limiting energy and cutoffs within this section
and the next two. The spectrum is in the forward cone. Indeed continuous
compact spectral multipliers act componentwise by Fourier integration
and uniform approximation on finite bands. Every sequence in the band
$[0,L]$ gives a vector in $P_L$, and a vector in $P_L$ can be approximated
by sequences in $[0,L+\varepsilon]$ for every $\varepsilon>0$, by a smooth
plateau. We never identify a discontinuous spectral cutoff with its
componentwise limit at an atom.

The scaled charges on bounded bands give the same algebra, parity and
square-root bounds, by the plateau argument. Define $X(f)$ on band
vectors by applying $X_i(f)$ and taking the limit of increasing output
cutoffs. By (13) the discarded part tends to zero uniformly on bounded
input bands in every fixed energy norm. It vanishes on null sequences
by first fixing the cutoff. The same construction for adjoints and
variations, and the weighted row and column sums in (13), give continuous
maps on $\mathcal D_\infty$. Products pass to the limit by truncating
from right to left, making the tail small in the finitely many stronger
norms required by the factors to its left. Thus the adjoint form identity,
graded locality, including locality with each variation, and translation
covariance pass to the limit. This defines fields for all tests simultaneously.
The point form on finite bands is defined using (12), or by any test with
Fourier transform one on the possible transfers. Its compression to $P_1$
is nonzero.

**Linear bound.** For each Schwartz test $f$ and each of its time derivatives,
$$
                 \|X(f)\psi\|+\|X(f)^*\psi\|
                      \le c_f\|(1+H)\psi\| .
 \tag{14}
$$
In fact on the limiting band $[0,L]$, $L\ge1$, (10) bounds a shell of
radius $s$ by $c((L+1)s^{7/2}+s^{9/2})$. To take the limit for one shell
use the larger cutoff $L+1$ as above. There is no surviving term at zero
because the sum below $s$ is bounded uniformly in $i$ by
$c(L+1)^3s^{3/2}$ by (9) for sufficiently large $i$.
Multiplication on the shell by $\widehat f$ costs at most
$c_{N,f}(1+s)^{-N}$, by rescaling to a fixed annulus and bounding
finitely many derivatives. For the block $I_j,I_k$ use $L=1+\max(j,k)$.
Only $2s\ge |j-k|-1$ contributes. Summing the dyadic bounds with arbitrary
$N$ gives
$$
 \|P_{I_j} X(f)P_{I_k}\|
 \le c_{N,f}(1+j+k)(1+|j-k|)^{-N} .
$$
Dividing by $1+k$ loses at most $2+|j-k|$. The row and column sums
then prove (14), also for the formal adjoint. No bound linear in energy
has been assumed for the original smeared curl.

**Averages of squares.** For each fixed compact smooth $f$,
(11) and (13) give $\|X_i(f)^*\Omega\|\to0$, first fixing the output band,
then increasing it. For the positive local product $B_i=X_i(f)X_i(f)^*$
on the smooth domain, the constants in (3) on every fixed scaled band
are uniform by (13), the charge bound and common localization.
In the proof of (3), for a full ball of transfers of radius $\delta$,
use spatial widths $ct,ct,ct$ on each smaller shell. Thus a low transfer
multiplier supported there with a fixed smooth rescaled shape costs
$c_{L,f}\sqrt\delta$ on $B_i-\omega(B_i)1$. The constant term was
identified **before** taking the limit, in each original sector.
Take a nonnegative Schwartz density $h$ of integral one with compact Fourier
support, for example the squared modulus of a Schwartz function with
compact Fourier support divided by its integral of the squared modulus.
Put $h_R(x)=R^{-4}h(x/R)$ and use $(\cdot)_x$ for translation. Passing
the bound at fixed $R$ to the limit gives
$$
 0\le P_L\int h_R(x)\big(X(f)X(f)^*\big)_x\,d^4x\,P_L
       \le c_{L,f}R^{-1/2}P_L,\qquad R\ge1 .
 \tag{15}
$$
On finite bands integrals pass by the common norm bounds and translation
continuity, using finite quadrature on compact sets then Schwartz tails.
This use of the original sector avoids any vacuum or cyclicity hypothesis
in the limiting representation.

## 5. Local contractions in the limit

Fix $f$ supported in a double cone of radius $\eta$. On two copies of the
limiting smooth domain consider the symmetric operator
$$
             T=\begin{pmatrix}0&X(f)\\ X(f)^*&0\end{pmatrix}.
$$
Here and in (15) the star on the domain means the formal adjoint.
Let $N=1+H$ and $T_L=P_LTP_L$ acting diagonally in the cutoff indices.
The same bound (14) holds for every iterated time commutator of $T$,
since commutation with $H$ differentiates $f$. For integer $m\ge1$,
$$
 \|[N^m,T_L]\psi\|\le c_m\|N^m\psi\|,\qquad
 \|N^m(T-T_L)\psi\|\le c_m L^{-1}\|N^{m+2}\psi\| .
 \tag{16}
$$
Expand the first commutator with the iterated commutators on the left.
Each term of order $l\ge1$ costs at most $c_m\|N^{m-l+1}\psi\|$.
In the second inequality use $T-T_L=(1-P_L)T+P_LT(1-P_L)$ and
the spectral tail on each side. It holds also at $m=0$.

Differentiating the squared $N^m$ norm and using symmetry of $T_L$
gives $\|N^m e^{itT_L}\psi\|\le e^{c_m|t|}\|N^m\psi\|$.
For $L'\ge L\ge1$, Duhamel's formula and (16) bound the difference
of the two groups in this norm by
$c_m |t|e^{c'_m|t|}L^{-1}\|N^{m+2}\psi\|$.
The limit is a unitary group (pass both signs and the group law)
preserving the smooth domain and differentiable there with generator $iT$.
Its self-adjoint generator in the convention $e^{itT}$ extends the matrix
above. The smooth domain is a core since integrating the orbit of a smooth
vector against a compact smooth approximate identity gives graph convergence,
and at a fixed smoothing scale the Hilbert-space error bounds the generator
error by the $L^1$ norm of the differentiated kernel.

For $\lambda>0$ let $A$ be the upper diagonal entry of $1-e^{-T^2/\lambda}$.
It is an even positive contraction. The doubled parity used here is the same
physical parity on both copies. On the limiting domain,
$$
 0\le A\le\lambda^{-1}X(f)X(f)^*,\qquad
 \|(1-A)X(f)\psi\|\le \sqrt{\lambda/(2\exp(1))}\,\|\psi\| .
 \tag{17}
$$
The first comparison is quadratic-form order, by $1-e^{-u}\le u$ for
$u\ge0$. The second is the maximum of $|t|e^{-t^2/\lambda}$ applied
to the off-diagonal block. The even function of $T$ is diagonal by
conjugation by $\operatorname{diag}(1,-1)$.

For any homogeneous remote field or variation $F$, supported spacelike
to $f$, acting on both copies, $TF=(-1)^{|F|}FT$ on the smooth domain.
Differentiate $e^{itT} F e^{-i(-1)^{|F|}tT}$ there. Its derivative
vanishes. Gaussian integration gives $[A,F]=0$ on the smooth domain.
In detail,
$$
 e^{-T^2/\lambda}
   =\sqrt{\lambda/(4\pi)}\int_{\mathbb R} e^{-\lambda t^2/4}e^{itT}\,dt .
$$
The exponential graph bounds above justify every domain operation.
Applying this argument to a second doubled operator with entries
remote from the first, acting on the other two-copy factor, gives
commutation of the contractions. Also $[Q_0,A]$ graded commutes
with the remote entries since $A$ commutes with their variations.
Applying the same integration to the remote doubled operator makes
$[Q_0,A]$ commute with the remote contraction. All identities persist
under compact translation smoothing with spacelike margins.
For two such smoothed contractions $A_1,A_2$ at spacelike separation,
$$
 \{[Q_0,A_1],[Q_0,A_2]\}
   =[[Q_0^2,A_1],A_2]-[Q_0,[[Q_0,A_1],A_2]\}=0 .
 \tag{18}
$$
Here the outer graded commutator in the last term is an anticommutator.
The first term vanishes by differentiation of spacelike commutation.
The calculation uses no bound on the graph constants uniform in $f,\lambda$.

## 6. The uniform estimate and the contradiction

For $0<\eta\le1$ we claim
$$
                         \|P_1 A P_1\|\le c\eta ,
 \tag{19}
$$
with $c$ independent of $f,\eta,\lambda$. Change units once more to
$\eta H,\sqrt\eta\,Q$. The cone has radius one, the energy band ends at
$\eta$. Smooth $A$ in these units with a fixed real compact translation
kernel of integral one, supported small enough that its Fourier transform
has modulus at least $1/2$ on the transfers of the unit band. The smoothed
contraction and its time derivatives have uniform operator bounds by the
$L^1$ norms of the kernels. Thus its commutator with each scaled real charge
is uniformly bounded from the unit band to the Hilbert space, since
$\|Q_0\psi\|^2\le c\langle\psi,H\psi\rangle$ in the corresponding units
and the time derivative bounds the output energy on that band.
The same holds for its adjoint. The odd anticommutation (18) at a fixed
spatial margin gives (2) with a uniform constant.
On a shell of radius $t\le c\eta$ the two variations and division by
the chosen nonvanishing transfer component cost
$$
             c\,t^{3/2}\sqrt\eta/t=c\sqrt{\eta t}.
$$
The sum is bounded by $c\eta$. Undo smoothing by the smooth inverse on
the fixed band. The zero-frequency part of the original contraction
in these units vanishes by (17) and (15) for each fixed $\eta,f,\lambda$.
Indeed its positive large-scale averages are squeezed between zero and
the corresponding averages in (15) divided by $\lambda$. The convergent
shell sum has averages tending to zero by a tail split. A remaining
constant is therefore zero. This proves (19).

For a Schwartz test $g$ with $\widehat g=1$ on transfers of $P_1$ and
any $\epsilon>0$, choose $f$ in the cone of radius $\eta$ so that
$$
  \|(X(g)-X(f))P_1\|<\epsilon,\qquad
  \|X(f)P_1\|\le\|X(g)P_1\|+\epsilon .
 \tag{20}
$$
For completeness, transfers from the unit band are in
$\overline V_+-2e_0$, the forward cone shifted by twice the unit time
vector. Tests with compact Fourier support outside this set annihilate
$P_1$ on the right. Their sum with tests supported in any given open
cone neighborhood is dense in Schwartz space. A distribution annihilating
both subspaces vanishes on a spacetime box and has Fourier support in
a translated one-sided cone, up to sign. Pair it with a spatial test
inside the box. The time distribution vanishes on an interval and has
one-sided frequency support after modulation. Its Fourier–Laplace
extension continues through the interval by zero by the one-variable
edge-of-the-wedge theorem for distribution boundary values, hence is zero.
A compact time-frequency cutoff now yields compact spatial Fourier
support by the cone condition. Spatial analyticity extends zero from
the box to all space. Removing the cutoff proves the density by
Hahn–Banach. Equation (13) proves the required Schwartz continuity.
This is the one-sided density argument of Xu D.3.

Use $\|P_1 A\|^2=\|P_1 A^2P_1\|\le\|P_1 A P_1\|$. Equations (17)–(20) give
$$
 \|P_1 X(0) P_1\|
 \le \epsilon+\sqrt{c\eta}\,(\|X(g)P_1\|+\epsilon)
                   +\sqrt{\lambda/(2\exp(1))}.
$$
Let $\lambda\downarrow0$, $\eta\downarrow0$ and $\epsilon\downarrow0$.
This contradicts the two band vectors of §4 and proves (1).
The charge bound and the two conjugate projections of the last variation
give the claimed strict estimate for the real tensor.

The order of limits is essential in three places. In (4) the transverse
width tends to zero at fixed boosted energy. In (10) $E$ tends to zero
at fixed $L,s$ before the block summations in (14). In (19) the positive
averages are removed at fixed $f,\lambda$ before taking the other limits.
