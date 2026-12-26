# A two-distance Wick test in four-space and in the vacuum sectors

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D05, D11, D12.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**.

Use the six fields $\mathsf M_+,\mathsf M_-,\mathsf A_\mu$ in this order,
with $\mu$ running through the four coordinate axes, in
[running (1), (14)–(22)](overlap_running_witness_dec25.md),
blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
Take the following inputs on that same main.

* [Common §1](overlap_antiperiodic_common_dec25.md)
  **7b906167516995dad0b39bbe0d74309ae5ea4eb4**,
  [zero energy Theorem 1](overlap_vacuum_energy_zero_dec26.md)
  **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.
* [Short distance Theorem 1](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
  [states §§1–3](overlap_antiperiodic_states_dec25.md)
  **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
  [sectors Theorems 2–4](overlap_clustered_sectors_dec25.md)
  **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**.
* [Energy (14)–(16) and Theorem 5](overlap_energy_bounds_dec25.md)
  **e5ce1550d18b6510a95680b5c2920a2690c8e831**,
  [cone Theorems 3–4](overlap_forward_cone_dec26.md)
  **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
  [locality Theorems 1 and 4, (4)](overlap_locality_dec26.md)
  **82b280a78353f3609c0a2977cbd866b9208d911b**,
  [generation (1), Theorems 1–3](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.

The statements use the cited estimates, including the running theorem,
its fixed large inverse-coupling threshold and the November inputs.
Use periodic SU(2) links, antiperiodic spin on all four axes, one
massless adjoint Majorana field and the common fit at length $a_0$.
Take the selected cutoff limit first and then the selected periods
at one of the couplings of the zero energy theorem. Denote the
result by $\omega_\infty$ and its extreme components by
$\omega_\lambda$ with probability measure $\mu$ as in sectors.
All subsequent distances are in this theory.

## 1. An identity with no spin symmetry hypothesis

For two different positions $x,y$ write $\mathsf W(x,y)$ for the
six by six matrix of connected two-point densities. The row labels
belong to $x$, the column labels to $y$. Subtract the product of the
two means in the functional being tested. The matrices below are
bilinear, with ordinary transpose.

Consider one Gaussian adjoint Majorana field with the color diagonal
covariance of running (24). Allow even the replacement of $S(x-y)$
by a general four by four spin matrix $S(x,y)$ continuous off the
diagonal and satisfying $S(y,x)^T=-S(x,y)$. The color metric is the
given adjoint dot. At each point allow arbitrary numerical linear
combinations of all six singlet bilinears and arbitrary scalar additions.
For distributional comparisons require measurable coefficients and
locally integrable mean and pair densities off the pair diagonal.
There are no derivatives or additional species in this comparison.

For spin components $i<j$ in $\{1,2,3,4\}$ use the ordered pair
$X_i\cdot X_j$. These six pairs span the bilinears, since the six
antisymmetric spin forms in running (1) are a basis. Write $Z(x)$ for
the total change from this pair basis. The two cross contractions of
$X_i X_j X_k X_l$ have signs minus and plus. The three diagonal colors
give
$$
 \mathsf W(x,y)=-3 Z(x)\big(\wedge^2 S(x,y)\big) Z(y)^T,\qquad
 (\wedge^2 S)_{ij,kl}=S_{ik}S_{jl}-S_{il}S_{jk}.                 \tag{1}
$$
Here the pairs enumerate minors. The within-site pairing has cancelled
against the means, independently of the chosen scalar additions.

For an invertible six by six matrix $B$ set
$$
 \mathsf w(B)=(\operatorname{tr}B)^3-
                       \det B\,(\operatorname{tr}B^{-1})^3 .       \tag{2}
$$
If $B=c\,T(\wedge^2 S)T^{-1}$, $c\ne0$, then $\mathsf w(B)=0$.
Indeed the exterior pairing by the coefficient of the oriented
four-volume in the product of two two-forms has an invertible symmetric
matrix. Its pullback by $\wedge^2 S$ multiplies it by $\det S$.
Thus $B$ is similar to $c^2\det S$ times its inverse transpose.
Also $\det B=c^6(\det S)^3$, by triangularization. This proves (2)
vanishes without a diagonalizability assumption.

For positive distances $s<r$ take the Euclidean time unit vector $e_4$.
In the translation invariant theory abbreviate
$\mathsf W(0,t e_4)$ by $\mathsf W(t)$. For constant mixing and
translation invariant covariance take
$$
 B=(s/r)^6\,\mathsf W(s)\mathsf W(r)^{-1}.                          \tag{3}
$$
With general mixing or covariance use the four positions
$x_1=0,\ y_1=s e_4,\ x_2=(r+s)e_4,\ y_2=r e_4$ and put
$$
 B=(s/r)^{12}\,
    \mathsf W(x_1,y_1)\mathsf W(x_2,y_1)^{-1}
    \mathsf W(x_2,y_2)\mathsf W(x_1,y_2)^{-1}.                       \tag{4}
$$
Whenever all the matrices of correlations are invertible, (1) forces
all participating changes of basis and spin matrices to be invertible.
The middle changes in (4) cancel, leaving conjugation by $Z(x_1)$.
Multiplicativity of the exterior square proves $\mathsf w(B)=0$
in both cases. This identity is at points. Taking a minor of a
smeared covariance would give a different expression.

## 2. Two simultaneous dilations in almost every component

Use $a_q=a_0L^{-q}$ of common §1. For $0<r<1$ let $D_r$ be the
diagonal matrix with entries $\log(1/r)$ on the two mass labels and
one on the four axial labels. It is a multiplier in the test only.
For smooth compact profiles $f,g$ with disjoint supports write
$f_r(x)=f(x/r)$ and $g_r(y)=g(y/r)$. Write $\mathsf W(f,g)$ for the
matrix paired with $f\otimes g$. With $u=x-y$, the limiting density
to be used below is
$$
 \begin{pmatrix}
 \displaystyle\frac{\mathfrak b}{|u|^6}
         \begin{pmatrix}0&1\\1&0\end{pmatrix} &0\\
 0&\displaystyle\frac{\mathfrak a}{|u|^6}
               \left(2\,\frac{uu^T}{|u|^2}-1\right)
 \end{pmatrix}.                                                    \tag{5}
$$
The constants are precisely running (22),
$\mathfrak b=a_0^6\beta_0^2/(3h^4K_\infty^2)>0$ and
$\mathfrak a=6a_0^6/(\pi^4h^4(K_\infty^{\rm a})^2)>0$.
The identity in the lower block uses the supplied Euclidean metric.

**Lemma 1.** For any countable list of such pairs there is one sequence
$q_j\to\infty$ such that
$$
             r^{-2}D_r\,\mathsf W(f_r,g_r)\,D_r                    \tag{6}
$$
converges to the pairing of (5) with $f\otimes g$, at both
$r=a_{q_j}$ and $r=a_{2q_j}$, in $\omega_\infty$ and for almost every
$\lambda$ simultaneously. In $\omega_\infty$ all $q$ work.

**Proof.** First use the six basis directions normalized at level $q$,
with the centering of sectors (11). The proof of sectors (12)
gives convergence in $L^2(d\mu)$ to the free pairing of the product
with $h^2$ on each bilinear. The one-point limits are zero. To recall
the estimate, the squared norm of the invariant projection of the
word is bounded by its reflected square with a positive time gap
$2Ta_q$. Take $q\to\infty$ at fixed $T$ by short distance, then
$T\to\infty$ in the free pairing. The upper limit is the squared
free mean and the first moment tends to that mean. Fixed compact
supports of any size are allowed by sectors §5. The centered products
give the same limit after subtracting the component means, by
Cauchy–Schwarz. This last assertion needs only $L^1$ convergence.

For each of the first $j$ pairs and their single factors use all
basis entries and both levels $q,2q$. Each of the finitely many
mean square errors before the connected subtraction tends to zero.
Choose $q_j>2q_{j-1}$ with their sum below $2^{-j}$. The integral
of the sum over $j$ is finite, hence each error tends to zero almost
everywhere. No independence of the scales or the components is used.

Now pass to the physical fields. The matrices of running (14)–(20)
are numerical coefficients on the common limit, before decomposition.
Subtracting the means removes the grid terms exactly. With $r=a_q$
the coefficients multiplying the level-$q$ fields divided by $r$,
including $D_r$, tend respectively to
$$
     a_0^3\frac{\pi^2\beta_0}{3K_\infty},\qquad
     \frac{a_0^3}{K_\infty^{\rm a}} .
$$
Indeed $a_0^4L^{-q}/r=a_0^3$ and
$\beta_q/\log(1/r)\to 3/\pi^2$. The residual two by two charged
mixing tends to the identity by running (15). The changes of
coefficients multiply bounded entries on the selected countable list.
The free values in running (21) give (5), with $h^{-4}$ from the two
factors. The mixed entries vanish in the free pairing since there is
one excess pair of a single chirality and only opposite chiralities
contract. This uses no chiral invariance of a component. $\square$

## 3. Removing the smearing at a positive time difference

**Lemma 2.** In Lemma 1 the list can be chosen so that for
$t=1$ and $t=-1$ one also has
$$
          r^6D_r\,\mathsf W(rt)\,D_r
                 \longrightarrow
          \begin{pmatrix}
            \mathfrak b\begin{pmatrix}0&1\\1&0\end{pmatrix}&0\\
            0&\mathfrak a(2e_4e_4^T-1)
          \end{pmatrix}.                                            \tag{7}
$$
For $\omega_\infty$ this holds along all integer levels.

**Proof.** We give the interior estimate because convergence on
products of smooth profiles alone does not imply (7).
The following argument also applies to an individual limiting
functional with positive energy and reflection. Use the time
orientation of states (3). In the first slot of the two-point matrix
apply the fixed reflection on field labels, writing the resulting
matrix at positive gap $t$ and spatial displacement $\mathbf x$
as $K(t,\mathbf x)$. This conversion is invertible and preserves the
mass and axial blocks by running Lemma 1 and sectors Theorem 3.
The same conversion therefore acts on the rescaled matrix
$r^6D_r\mathsf W D_r$ at the scaled points. Denote the reflected,
rescaled kernel by $K_r(t,\mathbf x)$.

For each $r$ it has a positive matrix spectral measure
$d\sigma_r$ with
$$
 K_r(t,\mathbf x)=
    \int_{E\ge|\mathbf p|} e^{-tE-\mathrm i\mathbf p\cdot\mathbf x}
                                     d\sigma_r(E,\mathbf p),\qquad t>0.       \tag{8}
$$
Indeed subtract the mean vector times the vacuum from each smeared
one-field vector. Their real-time Gram distribution is tempered by
energy (16), translation invariant and of positive type. Apply the
Bochner–Schwartz theorem to each constant linear combination and
polarize. The joint spectral theorem for the translations puts its
support in the forward cone by cone Theorems 3–4. The factor in (8)
is the positive-time continuation of these translations, as in
locality (4) with two arguments. The Fourier convention absorbs the
constant of the Fourier inversion in the measure. Scaling pushes this
measure forward by multiplication of energy and momentum by $r$
and applies the real congruence $r^3D_r$ on both legs. In particular
positivity holds with the component means removed, also in a mixture.

Choose a nonnegative smooth temporal profile of integral one in
$(1/32,1/16)$. For the spatial part take a nonnegative smooth bump
of integral one supported in the ball of radius $1/32$, convolve it
with its reflection and call the result $g$. Thus $\widehat g\ge0$
and $\widehat g\ge1/2$ in a ball about zero. Use the spatial profile
$$
 f(\mathbf x)=
    \sum_{\substack{j\ge0\\\mathrm{dyadic\ scales}}}
        e^{-2^{j/2}}\,2^{3j}g(2^j\mathbf x).
$$
Every spatial derivative converges uniformly since its order is
fixed. This is a compact smooth profile. Its Fourier transform obeys
$\widehat f(\mathbf p)\ge c\exp(-C\sqrt{1+|\mathbf p|})$
with fixed positive $c,C$. In the nonnegative sum keep the first
$j$ putting $2^{-j}\mathbf p$ inside the indicated ball.

Include the product of this spacetime profile with its reflection
in Lemma 1. Its two supports have a strictly positive time separation.
In (8) its weight is the squared Laplace transform of the temporal
profile times $|\widehat f|^2$. On the cone this is at least
$$
 c^2 e^{-E/8-2C\sqrt{1+E}}\ \ge\ c' e^{-E/4}
$$
with $c'>0$. By (6), after the reflection conversion, the trace
of the pairing stays bounded. Consequently, on both subsequences,
$$
 \sup_r\int e^{-E/4}\operatorname{tr}d\sigma_r<\infty .                 \tag{9}
$$
For a given component the bound may depend on that component.
The trace controls every matrix entry by positivity. Specifically
the nonnegative reflected form satisfies
$|F(v,w)|^2\le F(v,v)F(w,w)$ by minimizing
$F(v+z w,v+z w)$ over $z\in\mathbb C$, including the null case
by a limit. This is the step of November
[Garret.coreSchwarz, lines 24–31](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L31),
blob **69d8e6889e919100388ba39dbf2999be4b83be92**. There the
positive kernel is realized as a Hilbert inner product before applying
Schwarz. Here positivity comes from the physical reflected products,
not from an extra assumption on the unintegrated gauge density.

On $t\ge1/2$, (8) and (9) bound each derivative of total order $l$
by the right hand bound of (9) times
$\sup_{E\ge0} E^l e^{-E/4}$, using the cone also for spatial derivatives.
In particular the rescaled entries have a common Lipschitz constant
near $(1,\mathbf0)$. Add to the countable list pairs of nonnegative
unit-integral smooth approximate identities at $-e_4/2,e_4/2$
with radii $2^{-j-4}$ for $j\ge1$. Pairing the scaled density against
these profiles gives exactly (6), by the Jacobian $r^8$. The difference
from its point value is bounded by a constant times $2^{-j}$,
independently of the selected $r$. First take the two limits of
Lemma 1 with $j$ fixed as profile index, then let the profile radii
decrease to zero. This proves (7) at $1$. Exchanging the two even
fields transposes the matrix and proves it at $-1$. $\square$

## 4. Violation and a finite choice of smooth tests

**Theorem.** At $r=a_q,\ s=a_{2q}$, along all levels for
$\omega_\infty$ and the one sequence of Lemma 2 for almost every
component, all four matrices in (4) are invertible eventually, and
$$
 \boxed{\displaystyle
 \lim\mathsf w\big(B\text{ of (3)}\big)=-135/8,\qquad
 \lim\mathsf w\big(B\text{ of (4)}\big)=-57375/512.}                  \tag{10}
$$
Consequently the separated two-point family cannot come from (1).
This excludes a single Gaussian adjoint Majorana field with arbitrary
spin covariance in that test, even without either symmetry assumption
of running §7.

**Proof.** The right side of (7) is invertible and block diagonal.
Conjugate (3) by $D_r$. The two factors $D_rD_s^{-1}$ on either
side of the scaled short matrix tend to $1/2$ on the mass block
and one on the axial block, since
$$
       \frac{\log(1/a_q)}{\log(1/a_{2q})}
          =\frac{q\log L+\log(1/a_0)}{2q\log L+\log(1/a_0)}
          \longrightarrow\frac12 .
$$
Thus the conjugated (3) tends to the diagonal with two entries $1/4$
and four entries one. For (4) the second ratio uses the transposes,
with exactly the same limit. Its product has two entries $1/16$
and four entries one. The common signs and both unknown positive
constants have dropped out. For two entries $b$ and four entries one,
$$
     (2b+4)^3-b^2(2/b+4)^3=8(b-1)^3(b+1)/b.
$$
Substitution gives (10). At fixed sufficiently large $q$ the four
points are distinct at fixed physical distances. No value at a
coincidence enters this computation. $\square$

**Representatives.** Suppose that (1) holds only almost everywhere
for a continuous representative of the connected pair matrix on open
sets of strictly ordered times. This covers measurable mixing.
In disjoint small neighborhoods of the four points every pair used
in (4) stays strictly time ordered. By Fubini each of the four
exceptional pair sets lifts to a null set of quadruples. Approach
the four points through the common full-measure set. If the limiting
pair matrices are invertible, all four are invertible eventually.
Equation (2) for (4) then vanishes at the limit by continuity.
This applies to the representative from (8) as well as to the
target if the two distributions agree. The argument for (3) needs
only two pairs and constant mixing.

**Fixed profiles.** There is also a finite list of *smooth* separated
pair measurements excluding simultaneous matching by every comparison
(1) whose six measured fields satisfy (8) in the same reflection
convention. Translation invariance here is required of the measured
correlations. The list can depend on the functional, and its existence
does not supply a numerical value of $q$.

Indeed fix $q$ giving invertible matrices and a nonzero value in (10).
Use the early reflected tests of §3 at just the two fixed lengths
and include their one-point data. All candidate positive cone measures
matching those numbers have the same upper bounds in (9) at those
lengths, computed from the measured traces and $c'$. Thus the error
of each normalized unit-integral approximate identity at the four
positions is at most $C 2^{-j}$ for the candidate and the target
together. The constant is common to the comparison class, even if
the individual spin covariances have no common modulus of continuity.
Equivalently use one pair per length and transpose, by translation
invariance. Since (2)–(4) are continuous on the open set of invertible
inputs, there is a positive matrix tolerance around the target in
which the inputs stay invertible and (2) stays nonzero. Choose a
single $j$ making twice the error smaller than that tolerance, with
the fixed inverse scale factors included. Matching also those smooth
data and their means contradicts (1). The same contradiction holds
in a neighborhood of this finite data vector, by first increasing
the early trace bounds by one. This last neighborhood statement
passes to the selected continuum periods for the mixed functional
by convergence of this *finite list*. It asserts separation from
the stated comparison data. It imposes no forward cone on a
finite torus.

Without (8) for the comparison, the exact point identity still
excludes equality as distributions on all separated products. Equality of
locally integrable densities as distributions would give equality
almost everywhere, to which the preceding argument applies. No uniform finite resolution for
arbitrary continuous covariances is inferred. Convex mixtures of
different Gaussian covariances need not satisfy (1), which is
nonlinear. The argument does not exclude several independent species,
derivative composites or extra fields. It makes no claim about the
old surplus-eight margin under volume growth, the unrestricted D10
hierarchy, a mass gap or a grade.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
