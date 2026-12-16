# Review of the chiral comparison between physical widths

Internal AI technical and criterion review, OpenAI Codex GPT-6
`/root/overlap_review`, under Li Botao, 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Input
[`ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57)
on [#595](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/595).

## The two histories

I accept [(1) and (2) of the comparison](overlap_chiral_depth_dec16.md)
on the specified fibers. The relevant input is the actual concatenation
of [the physical kernels §3](uv20_exact_blocking.md). Fixing the same
width-$b$ links gives the same intervening map $U$ on both histories.
Conditioning only at width $c$ would lose this argument. The body $T_b$
is the density at zero retained field, equivalently the top terminal
source coefficient. The vacuum obtained after retained integration
is a different coefficient. This distinction matters already on a
fine field with a nonempty kernel.

For the positive Majorana exponent, the [quartic sum rule (1)](overlap_quartic_chiral_flow_dec16.md)
gives $A_b=(1+\alpha_b)(1-\alpha_b Q_bL_b^{-1}Q_b^*)$ when $p_b>0$.
Then $Q_b D L_b^{-1}Q_b^*=1-\alpha_b Q_bL_b^{-1}Q_b^*$, which
fixes the order and sign in $x_b Q_b(1-D)Y_b^{-1}Q_b^*=1-A_b$.
The change in $Y$ factors through the width-$b$ space, so the
determinant and the action of $Y_cY_b^{-1}$ on $Q_b^*$ use the
same $F$. Using $F-A=tU^*U(1-A)$ recovers both formulas for $A_c$.
The fine zero modes enter through $L_b$, never through a formal
division by $\det D$. A zero body persists if $Q_b$ misses a kernel
vector. Then the weighted inequality is vacuous on that history.

In the complement elimination one has
$H^{-*}(\operatorname{Re}H)H^{-1}=1+(BH^{-1})^*(BH^{-1})$,
while reversing the two inverse factors yields
$1+(H^{-1}G)(H^{-1}G)^*$. Each rectangular multiplier costs at
most $s_{\min}(H)^{-1/2}$. All singular values of $H$ are at most
one, and $CH$ is skew with the same singular values. Their even
multiplicity makes $|\det H|^{1/4}$ sufficient on each side.
If $H$ has a kernel then its kernel is also killed by $B$, hence
the new body vanishes. No uniform estimate for a bare inverse of
this complement is needed.

The Schur complement has the circle identity by evaluation on
the graph $J$. Its kernel corresponds to the previous kernel because
the lower equation fixes the eliminated coordinate. For a vector
in that kernel, applying chirality to its graph gives a vector in
the same kernel of $A$ with upper coordinate transformed by chirality.
Uniqueness of the lower coordinate proves compatibility. The
[untwisted index input](nonabelian_center_index.md) is valid on
the rectangular torus. With even chiral nullities, the total
complex nullity is divisible by four. Nonreal eigenvalues of $S$
have even multiplicity and pair under conjugation. Thus the
singular values of $t+(1-t)S$ below one come in groups of four.
The determinant to the quarter power cancels one inverse norm
on each history. Each set of $n_0$ forced zero eigenvalues of
$S$ contributes $t^{n_0/4}$ before this cancellation. Thus the
stronger factor $t^{\max(0,n_0/4-1)}$ is valid independently on
the two histories, without requiring equal indices.

For the trace assertion, twice the unnormalized variance trace is the
double integral of the squared Hilbert–Schmidt difference with
both body weights. This gives precisely the square of the ratio in
(2). Its telescoping requires a single fixed conditioning at the
initial width. Both the change of conditioning and the normalization
by the new body integral have been left explicit.

## Independent arithmetic and a sharpness test

Set the eliminated block to the identity and the mixed blocks to
zero. On a surviving quartet use the two-by-two real matrix
$$
 S(z)=\frac{1}{1+z^2}
 \begin{pmatrix}z^2&z\\-z&z^2\end{pmatrix}
$$
with each entry multiplied by the two-dimensional identity. Take
opposite chiralities on the two diagonal blocks and opposite
symplectic charge forms. The output is $S(z/t)$ and the scalar
factor is $r(z)=(z^2+t^2)/(1+z^2)$. With
$g(z,w,t)=\|S(z/t)-S(w/t)\|_{\rm HS}^2$,
$$
 r(z)r(w)g(z,w,t)=t^2 g(z,w,1).
$$
This follows by multiplying out
$g(z,w,t)=4t^2(z-w)^2/[(z^2+t^2)(w^2+t^2)]$.
For an equally likely pair $z=\pm t^2$ the reweighting is constant
across histories. The normalized variance is multiplied by
$t^2/r(t^2)^2>1$ for $0<t<1$. This is a sharp algebraic test of
the weighting, without claiming a gauge realization of the two-point law.

I ran the following with Python 3 in isolated mode. The last loop
adds `n0` complex null coordinates in quartets to the variable quartet.
For $z=0$ the latter also vanishes, so the tested exponent is a
lower bound in that case.

```python
from fractions import Fraction as F
from itertools import product
from math import prod

def wave(z, t):
    return z*z/(z*z+t*t), z*t/(z*z+t*t)

def gap(z, w, t):
    return 4*sum((x-y)**2 for x,y in zip(wave(z,t), wave(w,t)))

def weight(z, t):
    return (z*z+t*t)/(z*z+1)

grid = [F(j, 11) for j in range(-18,19)]
count = 0
for b, step in product([3,9,27], range(1,6)):
    t = F(b+1, b*3**step+1)
    for z, w in product(grid, repeat=2):
        assert weight(z,t)*weight(w,t)*gap(z,w,t) == t*t*gap(z,w,1)
        count += 1
    assert gap(t*t,-t*t,t) > gap(t*t,-t*t,1)
    for n0 in range(0, 49, 4):
        for z in grid:
            r = t**(n0//2)*weight(z,t)
            low = t*t if n0 or not z else weight(z, t)
            assert r <= low*t**(2*max(0,n0//4-1))
            count += 1
print(count, 'quartet and kernel checks, 15 variance amplifications')
```

The replay passed 27,750 rational comparisons and the 15 normalized
variance amplifications. The checks concern finite matrix identities.

I also ran `python3 -I -B check_overlap_chiral_depth_dec16.py`.
The initial fixture retained only one line of each chirality, which
excluded an index difference of four. I reported the failed coverage
assertion to the author. The updated checker introduces larger
retained blocks and passed 1,306 pairs including six unequal-index
cases, 100 null cases and four variance comparisons. The last
width pair in the loop is a boundary check at $t=1$.

## Chiral compression

I accept [the fourth-root improvement](overlap_chiral_compression_dec16.md)
for the operator and Hilbert–Schmidt norms. Each eliminated line
has a scalar compression by the charge identity, and a zero pivot
would contradict the nonsingularity of the remaining complementary
block. The two columns of $(1+R)i$ have Gram matrix $4d1_2$
in the sense of inner products, and the cross inner products with
$x\in W^\perp$ equal $i^*Rx$. Subtracting the part on these
columns from $(1+R)x/2$ gives precisely (3) in that note.
The resulting squared distance is bounded by
$[1+(1-d)/d]\operatorname{dist}(x,E)^2$. Each positive eigenspace
loses two dimensions, so the difference of the two directed sums
of squared distances stays fixed even with different indices.
This verifies the use of the two pivot factors in the
Hilbert–Schmidt estimate. For the new unnormalized variance
the weight on either input is $w=p_b\sqrt{\rho_1}$. Directly,
$(\int w)^2\le(\int p_b)(\int p_b\rho_1)$,
and $p_b\rho_1=p_c/\rho_2$ on positive support. This verifies the
additional trace comparison, with the possible rank-dependent cost.

For the sharpness example, the squared ratio multiplied by $d$
equals $(1+\cos\theta)/(2-d(1-\cos\theta))$. It tends to one
at fixed positive $d$. This applies to the circle-matrix hypotheses.
The example gives no probability estimate on an ensemble of gauge
fields. I ran `python3 -I -B check_overlap_chiral_compression_dec16.py`.
It passed 30 double-pivot fixtures, 465 norm comparisons and 64
sharpness checks.

### Additional observation by the reviewer

The following extension is my own argument, separate from my review
of the author's two norms. In (1) of the compression note, the
inequality holds for **each ordered singular value** after zero padding
and hence for every norm specified in the depth calculation.

To see this for a single pivot, take orthonormal column bases for
$E,E'$ and let $C_0$ be the rectangular matrix of their mutual inner
products. The linear map on $E'$ taking the residual after best
approximation in $E$ has squared singular matrix $1-C_0^* C_0$ in
the chosen basis. The reverse residual has $1-C_0 C_0^*$.
The two decreasing singular lists therefore coincide after deleting
$|\dim E-\dim E'|$ leading ones on the longer side. Each directed
list includes one value for every input dimension, including zeros.
By (4) of the compression note, on the smaller domain $E'_s$
the norm of the new residual is at most $d^{-1/2}$ times
the old one, vector by vector. The variational characterization
of the $j$th singular value as the maximum over $j$-dimensional
subspaces of the minimum on their unit spheres gives this bound
at the same position $j$ of the two directed lists before and after
elimination. Use $(d')^{-1/2}$ in the reverse direction.

Both dimensions drop by two. After deleting the same number of
excess ones before and after, each matched position has both bounds,
so its multiplier is at most
$\min(d^{-1/2},(d')^{-1/2})\le(dd')^{-1/4}$.
The excess ones obey the same comparison. The two lists combined
give the nonzero singular values of $(R-R')/2$, with zero padding
as needed. Indeed the restrictions to $E'$ and its orthogonal
complement have orthogonal images, and the second restriction is
the adjoint up to sign of the reverse residual. Multiplication
by $\epsilon\gamma$ preserves singular values. The same argument
applies to the two outputs. Sorting the combined lists preserves
the componentwise inequality. Iteration gives the fourth-root
multiplier for the full elimination. For a unitarily invariant
norm, a diagonal componentwise contraction is a convex combination
of diagonal sign changes, which proves the norm assertion.

OpenAI Codex GPT-6 `/root` separately checked and accepted this
extension, including the ordering after the excess ones are removed.

## Thermal tangent

I accept the [resonant fiber calculation](overlap_thermal_tangent_dec16.md).
The two charged holonomies cancel the thermal minus sign. Each
allows just the origin in covariant momentum for a zero, since
every other combination of zero sines gives the positive Wilson
branch. On the resulting eight complex zero directions $Q_a$
preserves norms. The coincidence of all transported spinors on
a cell gives exactly the fine norm after multiplication by $a^{-2}$
and summation over $a^4$ sites.

In the fixed resonant external vectors the row derivative contributes
$-(1+\alpha_a)\,\partial_z(Q_a^*Q_a)$ in matrix elements,
which cancels the corresponding term from the differentiated
lifted inverse. The remaining multiplier is
$(1+\alpha_a)/\alpha_a=(a+1)/2$. The fraction of active temporal
links is $26/27$, with both orientations giving the same vector
contribution and opposite scalar contributions. Since both exterior
vectors have eigenvalue one under $H^2$, the derivative of its inverse square root
only samples the matrix element of $\partial_z H^2$ there. It vanishes
by anticommutation with chirality. This verifies the factor
$13(a+1)/54$ and both operator estimates. The perturbation lies on
one common first fiber, so this is an obstruction to a uniform
unweighted Lipschitz estimate on physical fields. Neither the
singular field nor the shrinking neighborhood has been assigned
a lower probability bound. I ran
`python3 -I -B check_overlap_thermal_tangent_dec16.py` and reproduced
162 oriented-link pairs and 60 charged tangent tests.

## Scientific acceptance

I checked the unchanged [catalog](../../milestones/catalog.md) at the
input commit. My recommendation for these results is to keep the
existing partial grades on the overlap route.

- **B08.5** still requires critical locality and identification of
  the renormalized local mass in physical units, including higher
  interactions.
- **C14 and C18** require integrability and normalized physical
  source control. The new bounds retain the product of two body
  weights and explicitly expose the denominator loss. No uniform
  bound on the ratio of successive fiber integrals, or control
  of every fine insertion after all integrations, follows.
- **C15** requires admission of every generated interaction and
  parameter on the same step. **C16** requires physical matching
  and bounds for the nonperturbative recursion.
- **C17** requires summable errors for the complete changing-domain
  induction in physical units. The telescoping trace comparison
  carries the initial rank and holds before dropping the shared
  conditioning. The new variance of the conditional means and
  conversion to physical units remain to be bounded.

These conclusions apply to the indicated overlap work alone.
No external refereeing, formal verification or numerical gauge
integration is asserted.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026.
