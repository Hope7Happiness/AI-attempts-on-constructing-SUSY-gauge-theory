# Localized Wilson supercurrent operators in infinite spatial volume at positive spacing

Li Botao (李博滔), human operator. ChatGPT GPT-6, internal AI worker
`/root/wilson`. Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
Wilson–Majorana source transfer, D09, F01 and the local adjoint question in F04.
Input [main e0db2ff](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e0db2ff6877dbcad0645d7fe72ad54e410580f7c).
This work uses no draft PR input. The missing estimate is the action of
the **centered** electric clover on physical energy domains. A bound on
$JT$, or on thermal traces of two separated currents, leaves an inverse
half-step in that question.

## 1. Statement and normalization

Use the full unfluxed thermal compact Wilson transfer on a spatial
$N^3$ torus, $N\ge8$, one adjoint Majorana gluino, $|m|\le1/2592$,
$\beta=4/g^2\ge4$. The thermal time seam is antiperiodic, space periodic.
Take infinite time first (equal-weight ground mixture), then a common
increasing spatial-volume subsequence at fixed positive isotropic spacing
$a=a_t$. The subsequence includes both spatial and kinetic slices as
constructed below. All estimates before extraction are uniform in $N$.

The current is precisely
[the Wilson Ward current (1)–(5)](../../stage30_20261124/wilson/ward/current_and_ward.md),
$S_\mu=\sum_{j,\rho<\sigma}\gamma^{\rho\sigma}\gamma_\mu
F_{\rho\sigma}^j\lambda^j$.
The canonical current is $S_\mu/g$. Restoring physical dimensions
multiplies it by $a^{-7/2}$. Use every spinor component $\alpha=1,2,3,4$.
In formulas for operators the same field denotes the **centered**
insertion defined in §2. Let $h$ be any smooth compactly supported
real-time test. A precise choice of spatial and temporal cutoffs uses
$b(s)=\exp(-1/s)$ for $s>0$ and zero otherwise. Take
\[
 \chi_R(x)=\frac{b(4-|x|^2/R^2)}
 {b(4-|x|^2/R^2)+b(|x|^2/R^2-1)},\qquad
 h(t)=\frac{b(1-t^2)}{\int_{\mathbb R}b(1-u^2)\,du}.
\]
Thus $R>0$, $\chi_R=1$ for $|x|\le R$, $\chi_R=0$ for $|x|\ge 2R$.
Write $\|\chi_R\|_2^2=\sum_x|\chi_R(ax)|^2$ with $x$ a spatial lattice
index. The charges in this note are localized approximants
\[
 Q_{\alpha,R}(h)=\frac1{g\sqrt a}\sum_x\chi_R(ax)
 \int_{\mathbb R}h(t)e^{itH}S_{0,\alpha}(x)e^{-itH}\,dt.       \tag{1}
\]
Here $a^3a^{-7/2}=a^{-1/2}$. Spatial tests below can also have arbitrary
finite support and complex coefficients. The four-dimensional curvature,
all temporal leaves and the upper and lower Majorana rows are retained.

**Result.** The same physical Hilbert space carries the localized
approximants, their reflected adjoints, the vacuum and the full bounded
spatial source algebra. For every integer $r\ge0$, on the common dense
domain $\mathcal D_\infty=\bigcap_{p\ge0}\mathrm{Dom}\,H^p$,
\[
 \begin{split}
 \|(1+aH)^r Q_{\alpha,R}(h)\psi\|
 &\le
 \frac{C_r\|\chi_R\|_2}{g\sqrt a}
 \bigl(\|h\|_1+a^{r+3}\|h^{(r+3)}\|_1\bigr)
 \|(1+aH)^r(1+aH/\beta)\psi\|,\\
 \|(1+aH)^r Q_{\alpha,R}(h)\Omega\|
 &\le
 \frac{C_r\|\chi_R\|_2}{g\sqrt a}
 \bigl(\|h\|_1+a^{r+3}\|h^{(r+3)}\|_1\bigr).
 \end{split}                                                   \tag{2}
\]
The constants are independent of volume, $a,\beta,m,R$ and the tests.
Both inequalities hold for the adjoints and every $\mu$. The domain is
invariant under these smeared operators and the time and spatial translation
groups. The closures of each pair of reflected smearings are mutual
Hilbert adjoints. This includes the real and imaginary Hermitian
combinations. Separated Euclidean two-point functions of the **original**
currents give a direct test of the vacuum norms (§6).

This is a fixed-spacing result. For example,
$\|\chi_R\|_2\le(1+4R/a)^{3/2}$. Neither the $a$ nor the $R$ cost
in (2) allows a continuum supercharge conclusion. The E09 renormalized
current, its critical normalization and the global infrared limit remain
open.

## 2. Putting the whole electric insertion at its proper time

Use $B=vF$, $T=K^{1/2} B K^{1/2}$ and
$\tau=\|T\|_{\rm phys}$ from
[the Wilson physical transfer](../../wilson_physical_flux_current/infinite_volume_time.md),
with $v$ the spatial Wilson weight, $F$ the canonical Fock density and
$K$ the product of the central kinetic convolutions. For this proof absorb
the existing factor $\tau^{-1/2}$ in the map between slices,
\[
 G=B^{1/2}K^{1/2}/\sqrt\tau,\quad A=G^\dagger G=T/\tau,\quad
 V=GG^\dagger,\quad G=U A^{1/2},\quad H=-a^{-1}\log A.
\]
The last two formulas are on the physical kinetic slice. In a finite
box $G,G^\dagger$ are injective with dense range, $U$ unitary to the
spatial slice, and $K$ smooths every bond. We also use the unprojected
$G,A$ in differentiated formulas, with exactly the same scalar $\tau$.
Only the physical restriction of $A$ is assumed contractive.

Let $D=D_i^j(x)=L^j_e+R^j_b$ with the outgoing and incoming bonds and
skew derivatives of
[the temporal clover identity (1)](../../wilson_temporal_clover_sources/README.md).
Write $c$ for the matching canonical annihilation row. The original
coherent variables are $v_{\rm spin}=\psi_{\rm coh}$ and
$u_{\rm spin}=\epsilon\bar\psi_{\rm coh}^{\,T}$ in the
[one-Majorana basis (2)–(7)](../../continuum_20261124/all_slab_majorana_transfer.md).
The [canonical source map](../../stage35_followup_20261124/sources/wilson_source_compatibility.md)
gives the two marked densities $cB$ and $Bc^\dagger$.
For the electric annihilation row the normalized marked step is
\[
 \frac{K^{1/2}c(DB+BD)K^{1/2}}{\tau\beta}
 =\frac{2 cD A-c[D,A]}{\beta}.                               \tag{3}
\]
Here $DB$ is a composition, $[D,B]$ a derivative of a multiplier.
Color is summed in every physical insertion. The creation row has
$K^{1/2}(DB+BD)c^\dagger K^{1/2}/(\tau\beta)$ and is the **negative**
adjoint of (3), because $D^\dagger=-D$. A spatial clover is an ordinary
multiplier in place of the two derivatives and has positive adjoint sign.
Together these are the electric time-reflection sign and the coherent
$\psi_{\rm coh}\leftrightarrow\bar\psi_{\rm coh}^{\,T}$ involution.
Conjugate every spin coefficient and reverse the source order under
reflection, as in
[the graded transfer theorem (4)–(10)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md).
This prescription fixes the reflected spinor component without a choice
of polarization.

This prescription has an explicit four-component form. In the frame
$\gamma_0=\mathrm{diag}(I_2,-I_2)$,
$\gamma_i=\left(\begin{smallmatrix}0&i\sigma_i\\-i\sigma_i&0\end{smallmatrix}\right)$,
write $\epsilon_{12}=1$ and $C_{\rm spin}=
\left(\begin{smallmatrix}0&\epsilon\\ \epsilon&0\end{smallmatrix}\right)$
for the charge matrix. With $s_0=-1$ and $s_i=1$ the elementary
reflection and Clifford identities are
\[
 \Theta\lambda=-C_{\rm spin}\gamma_0\lambda,\qquad
 -C_{\rm spin}\gamma_0=
 \begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix},
 \qquad
 \overline{\gamma_\mu}(-C_{\rm spin}\gamma_0)
 =C_{\rm spin}\gamma_\mu\gamma_0
 =s_\mu(-C_{\rm spin}\gamma_0)\gamma_\mu .
\]
The first formula uses $u_{\rm spin}=\epsilon\bar\psi_{\rm coh}^T$,
$v_{\rm spin}=\psi_{\rm coh}$ and $\epsilon^2=-1$.
The color components of $F_{\rho\sigma}$ are real and reflect with
$s_\rho s_\sigma$. Moving the reflection matrix through the three
Clifford factors contributes $s_\rho s_\sigma s_\mu$. Consequently
$\Theta S_\mu=s_\mu(-C_{\rm spin}\gamma_0)S_\mu$ at the reflected
time. For $\gamma_5=\gamma_0\gamma_1\gamma_2\gamma_3$ the four signs
multiply to $-1$. The componentwise adjoints of the localized charges
with real spatial cutoff therefore obey, on the common domain,
\[
 \left[\frac{1\pm\gamma_5}{2}Q_R(h)\right]^{\dagger}_{\rm componentwise}
 = C_{\rm spin}\gamma_0\,\frac{1\mp\gamma_5}{2}Q_R(\bar h).
\]
Here $Q_R$ collects the four entries of (1). This uses real-time
evolution after reflection of the time-zero insertion. The adjoint
of a Heisenberg operator at $t$ is its adjoint evolved to the same $t$.
Section 6 proves the equality for closed operator pairs as well.

For a finite spatial linear combination, write $M$ for the normalized
marked step, $S$ for the corresponding centered component:
$M=A^{1/2} S A^{1/2}$. First construct it on finite energy bands.
Use the weighted spatial norm
$\|p\|_B^2=\int p^\dagger Bp\,dU$. The electric differential expression
and its formal adjoint in this norm, omitting $1/\beta$, are
\[
 L=B^{-1}[D,B],\qquad C=B^{-1}cB,\qquad
 X=B^{-1}c(DB+BD)=2CD+CL,\qquad
 X^\sharp=-(2D+L)c^\dagger .                                  \tag{4}
\]
The last equality follows from
$B^{-1}(DB+BD)^\dagger c^\dagger= -B^{-1}(BD+DB)c^\dagger$.
A magnetic annihilation row is just the magnetic coefficient times $C$.
The scalar $C$ used in inequalities below denotes an absolute constant,
distinct from the row in (4).

For $\psi$ in a finite band set
$y=A^{-1/2}\psi$ and $p=K^{1/2}y/\sqrt\tau$. Then
$U\psi=B^{1/2}p$, $\|p\|_B=\|\psi\|$. The centered electric operator is
$U^\dagger B^{1/2} X B^{-1/2}U/\beta$, so
\[
 \|S\psi\|=\|Xp\|_B/\beta .                                   \tag{5}
\]
This follows by multiplying on each side by $A^{1/2}$ and using
$G^\dagger B^{1/2} X B^{-1/2}G/\beta=(3)$.
No bound on a free inverse half-transfer has been assumed.

## 3. A physical energy estimate for a weighted color derivative

For a single bond let $P_l$ project onto doubled spin $l$.
[The repeated mark bound (29)](../../wilson_physical_flux_current/screening.md)
at Schatten exponent infinity and its large-$l$ Bessel estimate give
\[
 \|P_l A^{1/2}\|^2\le C e^{-c l}\quad(l\ge C_0\beta)
\]
on the physical space. Indeed $u_l=\log(\lambda_0/\lambda_l)$ grows at
least as $c l\log(l/\beta)$ there on increasing $C_0$. The same estimate,
by a union bound, holds for the projection to maximum label $l$ of the
two incident bonds. The norm of $D$ on that shell is at most $l+1$.
For $n\le aH<n+1$, $n=0,1,\ldots$, and $y$ in this band, split
$D^2Ay$ at $l=C_1(\beta+n+1)$. Below the split use $\|Ay\|\le
e^{-n}\|y\|$ and the shell operator norm. Above it use
\[
 \sum_{l>C_1(\beta+n+1)}
 (1+l)^2 C e^{-cl/2}\|A^{1/2}y\|
 \le C e^{-n}\|y\|
\]
by increasing the absolute $C_1$. Consequently
$\|D^2 A y\|\le C(\beta+n+1)^2 e^{-n}\|y\|$.

The estimate on $D^2 A$ alone would place the derivative on the wrong
side of $G$. The relative derivative
$\|B^{-1/2}[D,B]B^{-1/2}\|\le C\beta$ follows from the spatial staples
and the finite-rank quadratic derivative of $F$ in
[the current review](../../wilson_physical_flux_current/current_review.md).
On smooth finite-band vectors integration by parts now gives
\[
\begin{aligned}
 \|Dp\|_B^2
 &=\|G D y\|^2
 =-\langle D^2 A y,y\rangle-\langle y,[D,A]D y\rangle\\
 &\le C(\beta+n+1)^2 e^{-n}\|y\|^2
       +C\beta\|Gy\|\,\|G D y\|\\
 &\le C(\beta+n+1)^2\|p\|_B^2+\tfrac12\|Dp\|_B^2 .
\end{aligned}                                                  \tag{6}
\]
Here $[D,A]=K^{1/2}[D,B]K^{1/2}/\tau$,
$\|Gy\|\ge e^{-(n+1)/2}\|y\|$, and $D$ commutes with $K$.
The individual derivative can leave the physical space. Its quadratic
norm uses full $G$ on that vector. All uses of the spin estimate have
physical input $Ay$ or $A^{1/2}y$. Finite-band vectors are smooth at finite
volume because the positive eigenvalues in the band are bounded away
from zero and $A$ contains the smoothing convolution.


## 4. Spatial square summation without removing electric or fermion sectors

Here is a useful consequence of the exact coherent map. A multiplier is
measured pointwise in the norm $\|B^{1/2}(\cdot)B^{-1/2}\|$.
The rows $C_x,c_x^\dagger$ in (4) have uniformly bounded norm.
$L_x$ costs $C\beta$. Each has an expansion into CAR monomials of
bounded degree with exponentially summable coefficients about $x$.
More explicitly, weighting a coefficient by the exponential of a small
fixed positive constant times the maximum distance from $x$ of its
fermion sites, the sum of absolute coefficients is bounded respectively
by $C,C,C\beta$. The color, spin and direction labels are implicit here.

To verify this, $F^{-1}cF$ acts by the full inverse doubled matrix in
[the source theorem (12)–(16)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md).
Its entries are finite sums of products of nearest-neighbor matrices
and the inverse of the spatial Wilson matrix. For that inverse the
$k$-step Neumann term has norm at most $(6\kappa)^k$,
$6\kappa=3/(4+m)<4/5$, and reaches distance at most $k$. Polynomial
growth of the spatial shells gives the stated exponential sums.
The half-conjugations have the same property by
[the weighted source bounds (1)–(14)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/wilson_source_locality.md).
In $F^{-1}[D,F]$, differentiation of the coherent integral inserts
a bounded sum of ordered quadratic Grassmann monomials at the endpoints
of the differentiated bonds. Each monomial first moves its annihilation
rows to the left with its exact Grassmann sign. Multiplication by $F^{-1}$
on the left then replaces each such row by $F^{-1}cF$, leaving the
creation rows on the right unchanged. $[D,\log v]$ contributes the
local scalar, bounded by $C\beta$. This proves the assertions with full
coincident contacts. It also shows that conjugating these multipliers by
$B^{1/2}$ gives elements of the norm-completed spatial CAR and continuous
link algebra: truncate the exponential tails and use the finite-link
matrix approximations of the cited source bounds.

For a derivative at $x$ acting on a multiplier centered at $z$, the
commutator formula
\[
 [D_x,F^{-1}c_zF]=[F^{-1}c_zF,F^{-1}[D_x,F]]
\]
shows exponential decay in $d(x,z)$. Products of disjoint odd and even
CAR monomials commute in that expression. For $[D_x,L_z]$ differentiate
the preceding quadratic expansion, including the explicit link
coefficients, whose derivatives vanish off their bonds and neighboring
plaquettes. Thus these multiplier derivatives cost at most
$C\beta e^{-c d(x,z)}$. Also the anticommutator of two odd multipliers
from different sites costs their two coefficient bounds times
$C e^{-c d(x,z)}$: an overlap of their fermion supports forces the sum
of their two radii to be at least $d(x,z)$. Scalar link coefficients
commute. These arguments are uniform in the periodic distance.
In particular one expands each CAR polynomial in the original modes
to discard disjoint anticommuting terms algebraically. For every
surviving monomial of degree $d$ the weighted norm is bounded by
the product of $d$ ordinary operator norms of its half-conjugated
rows. The uniform one-row bound then costs at most a constant to
the power $d$. Here $d$ is bounded independently of the box and
one never estimates the norm of a many-body half-density alone.

For one row and orientation, write $X_x=a_xD_x+b_x$ and
$X_z^\sharp=a'_zD_z+b'_z$ as in (4). The leading coefficients cost
$C$, the remaining ones $C\beta$. Leading derivatives cost
$C e^{-c d(x,z)}$ by the commutator formula without the scalar staple.
On expanding in the displayed order one gets
\[
\begin{aligned}
 \{X_x,X_z^\sharp\}
 ={}&\{a_x,a'_z\}D_xD_z+a'_z a_x[D_z,D_x]\\
 &+a_x[D_x,a'_z]D_z+a'_z[D_z,a_x]D_x\\
 &+\{a_x,b'_z\}D_x+\{b_x,a'_z\}D_z\\
 &+a_x[D_x,b'_z]+a'_z[D_z,b_x]+\{b_x,b'_z\}.
\end{aligned}                                                  \tag{7}
\]
For equal axes and color $[D_z,D_x]=0$, including opposite endpoints
of one bond. Sum different choices of color, spin and plane by the
triangle inequality **after** the estimate for each fixed choice.
For $E=\{a_x,a'_z\}$ use
\[
 \langle p,E D_xD_zp\rangle_B=
 -\langle D_xp,E D_zp\rangle_B
 -\langle p,(L_x E+[D_x,E])D_zp\rangle_B .
\]
The derivative of $E$ has exponential decay, since in (4) $a'_z$
is a bare creation row and the derivative of $a_x$ is still localized
at $x$. Therefore (6)–(7) prove
\[
 |\langle p,\{X_x,X_z^\sharp\}p\rangle_B|
 \le C e^{-c d(x,z)}(\beta+n+1)^2\|p\|_B^2 .
\]
Summing with $w_x\overline w_z$ and using
$2|w_x w_z|\le |w_x|^2+|w_z|^2$ bounds the two squared norms of
$\sum_x w_x X_x$ and its weighted adjoint on $p$. The same argument
without derivatives applies to magnetic rows, with $C$ in place of
$C(\beta+n+1)^2$. Although an individual colored row need not preserve
the physical subspace, the estimates above are on $p$ before the
color sum. The color sum does preserve that subspace.

By (5), including the electric $1/\beta$, for the spectral projection
$P_n$ onto $n\le aH<n+1$ the finite boxes satisfy
\[
 \left\|\sum_x w_x S_{\mu,\alpha}(x)P_n\right\|
 +\left\|\sum_x\overline w_x S_{\mu,\alpha}(x)^\dagger P_n\right\|
 \le C\|w\|_2(1+n/\beta).                                      \tag{8}
\]
Here $P_n$ is an **energy** projection, distinct from the single-bond
label projections in §3. The adjoint in (8) is initially the reflected
operator on this band. All estimates also hold with the interval enlarged
by one unit at each end: split it into at most three neighboring bands.

## 5. Passing the marked step and its energy bounds to infinite volume

An extension by kinetic slice insertions needs an injective transfer
on the extended space. We give the details, including which subsequence
is used.

At finite volume use the two copies connected by $G,G^\dagger$, with
the same physical ground mixture mapped by $U$. At the spatial copy use
the norm-completed bounded gauge-invariant link and CAR algebra above.
At the kinetic copy use the unital star algebra generated by the bounded
color sums $J=\sum_j c^j D_i^j$ with the two incident bond labels bounded
by any fixed integer, and their adjoints. These are **test operators**
on the original spaces. Every label sector remains in the transfer.
The kinetic tests commute with $K$ and all bond label projections.
For each fixed kinetic test $Y$,
\[
 \|B^{-1/2}Y B^{1/2}\|\le C_{Y,\beta}.                         \tag{9}
\]
Indeed disconnect the finitely many indicated bonds in $B$ as in
[the one-bond proof](../../wilson_physical_flux_current/tube_review.md#disconnecting-the-spatial-bond-in-fixed-gauge-charge-sectors).
The detached $B_0$ satisfies $e^{-C\beta k}B_0\le B\le
e^{C\beta k} B_0$ for $k$ such bonds. The differentiated link variables
are absent in $B_0$. With $B_0$ the angular and label factors commute
through, while the canonical factors have the uniform half-conjugation
bound, valid also for contracted shifts. Insert the factors
$B^{-1/2}B_0^{1/2}$ and $B_0^{-1/2}B^{1/2}$ to get (9).

Apply the countable diagonal extraction of
[the source theorem §7](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md)
also to alternating words with these kinetic tests. Take the Gram
forms of vectors ending at each copy, null quotient and completion.
At finite volume the Gram forms are the equal-weight sums of the
ordinary physical inner products. They converge and stay nonnegative on
every finite linear combination, including the odd words. This implements
the Hilbert-space comparison in the November chiral donor
[Garret.coreSchwarz, lines 24–31](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L31):
for a complex sesquilinear form positive on the entire space the null
quotient embeds isometrically in its completion, so the squared mixed
value is bounded by the two diagonal norms multiplied together.
The positivity hypothesis here comes from the complete Wilson transfer.
No chiral odd-sign hypothesis or donor continuum limit is imported.
Bounded tests and the two contractions descend by their norm bounds.
They retain all star identities and the adjoint relation between the
two contractions.

To rule out new zero-transfer states, use the following uniform
finite-box estimates. First
\[
 \|A^{-1/2}Y G^\dagger\|
 =\|B^{-1/2}Y B^{1/2}\|_{\rm phys}\le C_{Y,\beta},
\]
since $Y G^\dagger=G^\dagger(B^{-1/2}Y B^{1/2})$.
For a spatial test $Z$, approximate it uniformly to any $\eta>0$ by
$B^{1/2}D_0 B^{-1/2}$ for a gauge-invariant spatial polynomial $D_0$,
exactly as in
[the physical time proof (40)–(43)](../../wilson_physical_flux_current/infinite_volume_time.md).
Here $D_0$ is a multiplication and CAR polynomial, unrelated to the
electric derivative. For words entering from a kinetic test $Y$,
\[
 \|V^{-1/2}(B^{1/2}D_0 B^{-1/2}) G Y G^\dagger\|
 =\|K^{-1/2}D_0 K^{1/2}Y G^\dagger\|\le C_{D_0,Y,\beta}.
\]
Indeed on maximum input label $j$ of the finite link support the
conjugation by $K^{1/2}$ costs at most $C(1+j)^b$ by (40) there.
$Y$ preserves these labels, and the shell norm of $G^\dagger$ decays
exponentially by §3. The sum converges in norm and justifies the inverse
on its domain. Ground vectors themselves are images under either
appropriate half-step, so these estimates include a word ending on
the ground vector.

Thus the norm on $[0,t]$ of any fixed limiting word is bounded, in the
finite approximants, by a word-dependent multiple of
$\eta+C_{\eta}\sqrt t$. Continuous spectral cutoffs and convergence
of all integer moments pass this bound to the limit. Take $t$ down to
zero and then $\eta$ down to zero. The dense word spans give injectivity
of both limiting contractions $A,V$. Polar decomposition of the limiting
$G$ identifies the two copies unitarily. Hence $H=-a^{-1}\log A$ is
selfadjoint on the full physical kinetic copy. The construction extends
the bounded spatial histories on the selected subsequence. No assertion
that these histories alone are cyclic for the extended algebra is needed.

Now (3) is a uniform norm limit of words on these copies. In the
color-contracted $J A$ truncate both label sums in the **operator**
approximation: by §3 the error is at most
$C\sum_{l>L}(1+l)e^{-cl/2}$ once $L\ge C_0\beta$.
The remaining $c[D,A]$ is $G^\dagger(B^{-1/2}c[D,B]B^{-1/2})G$,
with a bounded spatial multiplier by §4. Magnetic rows are already
of the same type. The creation formulas follow by adjunction. This
proves convergence of all finite words containing $M,M^\dagger$
and continuous functions of $A$, with their actual products.

For precision about the inverse half-steps, take continuous
energy functions $f_1,f_2$ of compact support. The operators
$f_1(aH) A^{-1/2} M A^{-1/2} f_2(aH)$ are words of the preceding
type. On a unit input band the finite-box bound (8) is independent of
the output support. Continuous cutoffs equal to one on the input band,
supported in its one-unit enlargement, transfer it to the limit.
Output cutoffs increasing to one show by spectral calculus that
$M A^{-1/2}f_2(aH)$ takes values in $\mathrm{Dom}\,A^{-1/2}$.
This defines the centered $S$ on every bounded band with (8).
On bounded bands the reflected operators are adjoints as forms.
Summing the bounds with Cauchy–Schwarz extends the centered
operators to $\mathrm{Dom}(1+aH)^2$ and preserves the adjoint pairing.
The bounded identity $A^{1/2} S A^{1/2}=M$ follows first on the bands
and then on the whole Hilbert space. In particular separated marks
have the full two-step and higher products, with no compression to
a smaller state space.

## 6. Real-time smearing, closed adjoints and the vacuum test

For clarity put $S=\sum_x w_x S_{\mu,\alpha}(x)$ and
$S(h)=\int h(t)e^{itH}S e^{-itH}dt$ on $\mathcal D_\infty$.
This is a strong integral there by the preceding two-power bound.
On a pair of energy bands $m,n$ (here $m$ is a band index),
integrating by parts $k$ times in $t$ yields
\[
 \|P_m S(h)P_n\|
 \le C\|w\|_2(1+n/\beta)
 \begin{cases}
  \|h\|_1,& |m-n|\le1,\\
  a^k\|h^{(k)}\|_1/(|m-n|-1)^k,&|m-n|\ge2 .
 \end{cases}                                                   \tag{10}
\]
Indeed for $m>n+1$ the inverse of
$X\mapsto (aH)_m X-X(aH)_n$ on this rectangular block is
$\int_0^\infty e^{-s(aH)_m}X e^{s(aH)_n}\,ds$,
of norm at most $1/(m-n-1)$. Differentiating the integrand proves the
inverse identity, with the boundary at infinity zero. Swap the bands
and reverse the sign for $n>m+1$. Apply this inverse $k$ times to
the block smeared with $h^{(k)}$. This gives (10) including the
operator norm, without an entrywise multiplier assumption.

The ratio of the output to input graph weights is at most
$(2+|m-n|)^r$. With $k=r+3$ the scalar kernel of the resulting bound
has summable rows and columns uniformly. Applying the $\ell^2$ convolution
inequality, then multiplying by the physical factor $1/(g\sqrt a)$,
gives (2). Translation of the finite support and time evolution preserve
$\mathcal D_\infty$. Spatial translations pass through the joint
extraction by invariance of all box inner products, and commute with $H$.
All finite products of the localized smeared operators and their
reflections act on this domain. This does not exchange an infrared
limit with a product.

**Adjoint equality.** Denote the reflected smearing, with conjugated
test and coefficients, by $S^\sharp(\bar h)$. On two copies of the
physical domain form the symmetric operator
\[
 Y=\begin{pmatrix}0&S^\sharp(\bar h)\\ S(h)&0\end{pmatrix},
 \qquad L=1+aH
\]
with $L$ diagonal on the two copies. These copies are the graph test
for a pair of adjoints and introduce no new field. Equation (10)
implies $\|Y\psi\|\le C\|L\psi\|$. Moreover
$[L,S(h)]=ia S(h')$ on the domain, by time differentiation.
The same estimate (10) for $h'$ with $k=4$ gives
$\|L^{-1/2}[L,Y]L^{-1/2}\|\le C$ since
$(1+n)/\sqrt{(1+m)(1+n)}\le\sqrt{1+|m-n|}$.
These constants can depend on the fixed tests and spacing.

Here is a direct deficiency-space proof. The closure of $Y$ contains
$\mathrm{Dom}\,L$ by spectral approximation and the first graph
bound. If $Y^*z=\pm iz$, let $R_\epsilon=(1+\epsilon L)^{-1}$.
Test against $R_\epsilon^2 z$. The term
$\langle R_\epsilon z,Y R_\epsilon z\rangle$ is real, hence
\[
 \|R_\epsilon z\|^2
 \le|\langle z,[Y,R_\epsilon]R_\epsilon z\rangle|
 \le C\epsilon\|L^{1/2}R_\epsilon z\|
                  \|L^{1/2} R_\epsilon^2 z\| .
\]
The commutator identity is
$[Y,R_\epsilon]=\epsilon R_\epsilon[L,Y]R_\epsilon$,
first on $\mathcal D_\infty$, then by the displayed form bound.
The right side tends to zero by dominated convergence on the spectral
measure of $z$, using $\epsilon u/(1+\epsilon u)^2\le1/4$.
Thus both deficiency spaces vanish. The closure and adjoint of the
off-diagonal matrix decompose componentwise, giving
$\overline{S(h)}^*=\overline{S^\sharp(\bar h)}$ and the converse.
The same proof directly applies to Hermitian linear combinations
on $\mathcal D_\infty$. For instance, the domain of $\overline{S(h)}$
consists exactly of those $\psi$ for which
$\phi\mapsto\langle S^\sharp(\bar h)\phi,\psi\rangle$
is bounded in Hilbert norm on $\mathcal D_\infty$.
Neither the formal Grassmann conjugation nor the finite trace alone
implies this domain statement.

**Original separated test.** For the spatial sum $S$ let
$d\nu(E)=d\langle S\Omega,\mathbf1_{[0,E]}(H) S\Omega\rangle$
denote its finite positive spectral measure, so that
\[
\begin{aligned}
 \langle\Omega,M^\dagger A^{d-1}M\Omega\rangle
 &=\langle S\Omega,A^d S\Omega\rangle
   =\int_0^\infty e^{-daE}\,d\nu(E),\qquad d\ge3,\\
 \|(1+aH)^r Q_{\alpha,R}(h)\Omega\|^2
 &=\frac{1}{g^2a}\int_0^\infty(1+aE)^{2r}
   \left|\int h(t)e^{itE}\,dt\right|^2\,d\nu(E)
\end{aligned}                                                   \tag{11}
\]
in the second equality of interest with $\mu=0,w_x=\chi_R(ax)$.
The first line is the zero-temperature, spatial subsequential limit
of the original normalized, reflected two-current **Berezin**
coefficient at separation $d$. The disjoint temporal strips use the
exact transfer insertion (3), the $d-1$ intervening steps, and the
ground vector at both ends. This explains the exponent $d$ and the
electric adjoint sign. Adjacent or coincident strips still require their
original joint derivative and Berezin contacts. No naive equal-time
product replaces these.

The separated data for all integers $d\ge3$ determine $\nu$ uniquely:
push forward by $x=e^{-aE}$ and multiply by $x^3$. All polynomial
moments on $[0,1]$ are then known. Polynomial density determines that
measure, and injectivity excludes an atom at zero before multiplication.
This is uniqueness at fixed spacing. The inference does not bound
the inverse moment uniformly under refinement.

## Scope and replay

The full finite-spacing operator mechanism in §§2–6 supplies the localized
charge estimate requested by the F01 next action and a local
closed-adjoint statement towards F04. The actual normalization in E09
and convergence on the interacting trajectory have not been derived.
No restoration, charge algebra, vanishing vacuum norm or critical
continuum limit is claimed. No score is set here. A separate review
must decide how this fixed-spacing result bears on those criteria.

Run from the repository root:

```sh
python3 -I -B n1/research/joint65_20261211/wilson_1212/check_current_operators.py
```

The checker tests the ordered weighted differential algebra, including
noncommuting CAR coefficients and the creation sign, and the centered
transfer powers. It does not evaluate any original gauge integral or
establish analytic uniformity.

