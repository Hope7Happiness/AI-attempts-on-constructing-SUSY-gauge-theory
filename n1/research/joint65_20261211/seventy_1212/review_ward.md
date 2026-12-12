# Independent review of the Wilson normalization and breaking estimate

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, distinct internal AI
reviewer of /root/wilson_uv (same family). Issues #16, #270, Wilson
E09/E11. Input main 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
I wrote the underlying common-window construction. Its independent
review is [here](positive/review_comparison.md). This check concerns
the new applications to the Wilson current by the other author.
The [signed and rate review](action/review_wilson.md) checks the
logarithmic inputs separately.

## E09

In [the contact test](wilson/ward.md) (1)–(3), the ordered negative
exponent gives $D_W^{-1}C^{-1}$ at invertible fields. With the
equation on the other end the coefficient is $-(C^{-1})^T=C^{-1}$.
Differentiating the finite Grassmann polynomial makes this valid on
the singular set as well. For the actual transformation in
[Wilson (15)](../../stage30_20261124/wilson/ward/current_and_ward.md)
the two negative signs from $Q_\xi\lambda$ and transposing the
bivector cancel. Thus the tested tensor is
$(M_{\mu p}-\gamma^p\gamma_\mu)\langle G_{pq}\rangle$ with invertible
external spin factors. I checked the lower bound by restricting both
angles to the stated intervals. Each squared cosine is at least $1/4$,
the sine ratio at least $(1/2)/(1/2+2)=1/5$, and the fraction is
$1/9$, yielding $3/(16\cdot5\cdot9)=1/240$. The covariance of the
averaged clover square is summable in the limiting law since each
Fourier multiplier is bounded and the two Wick cross terms are
products of square-summable sequences. Tiling transfers the $L^1$
conclusion without assuming finite-volume decorrelation.

I also checked the second uniqueness argument. The Hessian of the
scalar Green function at temporal separation has one diagonal entry
$6/(4\pi^2 t^4)$ and three $-2/(4\pi^2t^4)$. The negatives of the
two corresponding diagonal sums resolve all six planes, with no
zero. Testing the leading singularity includes its delta term. The
Fourier symbol along an axis isolates $N_{\mu p}\gamma_\mu$.
Thus the local family and its spectator-independent coefficient are
genuinely fixed in this sector, with the stated restriction on
improvements. This is distinct from defining a coefficient by a
vacuum subtraction.

## E11

For [Ward §§3–5](wilson/ward.md) and the
[simultaneous extension](wilson/joint_ward.md) I checked the measure,
powers and collision arguments. At a collision with an elementary
spectator, at most one current leg is singular because all other
external sites stay separated. The spatial shell count in four
Euclidean dimensions is bounded by $C(j+1)^3$ per unit lattice
thickness. With the cell factor $n^{-4}$ the spin kernel contributes
at most $C(1+n\epsilon)/n$ and the scalar kernel at most
$C(1+n\epsilon)^2/n^2$. Moving both curl differences off the scalar
is legitimate on the localized test and the smooth remaining
contractions. The torus term $-L^{-4}$ is killed by the derivative
at the second curl. The random constant curvature contributes to a
spinor hit and is annihilated when differentiated. It cannot simply
be suppressed in the finite-volume law.

In the identity divided by $g_n$, the slot $n^{1/2}\xi$ produces
$n^{1/2}=n^{-4}n^{9/2}$ for the breaking term and
$n^{-1/2}=n^{-4}n^{7/2}$ for the current with a scaled difference
of the test. The exact gluino replacement costs $n^2 F/g_n$.
For the four leaves, differentiating the inverse gives the second
copy with equal sign at identity, and averaging the two endpoints
preserves the factor $1/2$. The stem terms retain an extra $g_n$,
which beats the finite polynomial losses since $N\le n^2$.
On the logarithmic sequence the analogous factor is
$2/\sqrt\beta$ and the length and all fixed polynomial losses in
the stated subpower observation scale are admissible. The uncapped
clover count is then limited as stated. The proof uses the variation
of the whole polynomial, with the graded order of earlier odd rows.
Both Weyl sectors are present. The limit concerns the sum of the
breaking terms, not individual vanishing or a separated test of the
mass term alone.

I reran the 796 exact checks in the Wilson directory. I recommend
**default partial** for both gates. The normalized UV current, exact
elementary transformation contacts and weak breaking limits supply
part of the acceptance. They leave the common interacting mixing,
all composite collisions and unrestricted fixed-distance interacting
Ward estimates open. This is internal analytic review, with finite
checks supporting only their tested identities.
