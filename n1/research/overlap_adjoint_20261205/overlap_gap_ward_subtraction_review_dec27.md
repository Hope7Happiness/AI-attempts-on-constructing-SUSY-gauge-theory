# Independent review of connected coefficients and the numerical Ward change

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, E15.2 and E16.2, 27 December 2026 UTC.

**Accept the conditional implications** at
[fd01879fabddf04552fd6bc2f9adb445b3e593c2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/fd01879fabddf04552fd6bc2f9adb445b3e593c2).
I checked [Connected (1)–(4)](overlap_gap_ward_connected_dec27.md),
blob **33a85666600d0352851d8284d1390686ac34eefa**, and
[Subtraction (1)–(6)](overlap_gap_ward_subtraction_dec27.md),
blob **227151097cddfcf5ebc03654df07c4e3d850f2dc**,
including the seven and ten local input blob pins respectively.
Relative to the earlier Connected pin in Subtraction, the only
change to Connected specifies that all singletons keep their
original global centering. This restriction matters since
[Null operators (12)](overlap_schedule_null_operators_dec26.md)
allows a degree-one number.

I use [Uniform (1)](overlap_gap_ward_uniform_dec27.md) for the
selected massless adjoint Majorana half overlap, periodic gauge
links, four antiperiodic spin axes, zero angle, trivial imposed
center, all rank strata and the single original normalization.
The cutoff-first limits, almost-every-coupling selection with zero
vacuum energy, construction and November estimates remain hypotheses.

## The cut and the average

For diameter $R$ the four coordinate spreads have squares summing
to at least $R^2$. For $n$ boxes a cut between successive centers
therefore has width at least $R/(2(n-1))$. The slab margins and
the test enlargements in [Tempered §2](overlap_diagonal_density_tempered_dec26.md)
cost a fixed additive constant in this width. In each sublist
meeting both sides, an intervening heat factor of length $t$ gives
$$
 \left\|e^{-tH_\lambda}-(\mathsf E_0)_\lambda\right\|
 \le e^{-dt}
 \le C_I e^{-dR/(2(n-1))}.
$$
The other heat factors have norm at most one. The bounded component
widths in Tempered give uniform operator bounds even when the span
of an entire side diverges. By [Fibers (1), (3), (6)](overlap_diagonal_density_fibers_dec26.md)
the projection gives precisely the two smaller moments. In the
rotation back to the original products no local block intersects
both sides. If a whole side has reduced to numbers the projected
value is already exact. For bounded $R$ use Tempered (2).

With the parity parameters in place, projecting every block
amounts to multiplying the two moment series. Its logarithm has
zero coefficient on the mixed list. Telescoping before summation
retains one heat error per difference. In the joint Fourier series
the order $nr_0+4n+2$ leaves summable decay of order $4n+2$ on
the $4n$ frequency coordinates. No margin between slots on the
same side enters.

For each partition, separate its blocks by distinct multiples of
one diverging translation. Tempered (2), (4) give the integral of
the product of sector moments as the limit of the original
moments with the block shuffle. Thus the symmetries of the chosen
products descend to the averaged logarithm, including conjugate
reflection with order reversal. For a change of products this
uses equivariance for the claimed symmetries as in Subtraction §1.
No sector charge symmetry or clustering of the mixture is needed.
In particular the singleton average is the original centered mean.

## Reduction and the local equation

Fixing the origin slot $j$, the relative box with diameter $R$
costs at most a constant times
$$
 (1+R)^k
 \exp\!\left[-R\left(\frac{d}{2(n-1)}
       -\sum_{\substack{i\ne j\\\mathrm{positions}}}
                       |\operatorname{Im}p_i|\right)\right]
$$
for a momentum derivative of order $k$ on compact subsets of
Connected (3). Polynomial box counts give normal convergence.
Changing the origin subtracts one of the relative coordinates
from the others and negates it, with absolute determinant one.
Merging slots retains the coefficient one on the common momentum
constraint. With the positive exponential test, the translation
term of [Stress jets (1)–(2)](overlap_joint_stress_jets_dec27.md)
has multiplier
$$
      -\mathrm i(p_0+p_i)_\nu .
$$
In particular it vanishes for a single spectator on the plane.
Discarding the derivative on the variation profile would fail
even this test.

[Sector identities (1)](overlap_diagonal_density_charges_dec26.md)
keeps the original numerical coefficients for all incident
subsets. For the unit-constant sector series with no exterior,
$$
  \mathfrak d\log Z_\lambda=Z_\lambda^{-1}\mathfrak d Z_\lambda
      =b,\qquad
  \mathfrak d\int \log Z_\lambda\,d\mu(\lambda)=b .
$$
The common coefficients and finite order bounds justify the
second equality. The polynomial $b(I)$ is now on the whole list.
This calculation requires no division by the expectation of a
separated exterior, which could vanish.

## Degree and subtraction

Use the literally equivariant lift. [Inverse §1](overlap_dimension_four_inverse_dec27.md)
gives ten independent top-four stress directions modulo the
lower and derivative space. [Axial anomaly, Theorem 4(c)](overlap_schedule_axial_anomaly_dec27.md)
allows the symmetric Pair choices. The extra one-stress number
of [Stress (1)](overlap_dimension_four_stress_dec27.md) is the
difference of the corresponding vacuum logarithms at this degree,
so equivariance extends to it. On a neutral inversion-even stress
a weight-three field without a profile derivative is excluded by
the character $\mathrm i^{2w}$. A weight-three field with one
profile derivative counts at four. Consequently expansion of the
representative preserves the degree used for the left insertion.

For the field output of dimension $\Delta$ and $k$ test derivatives,
the ratio of the input and output inversion-charge characters is
$$
 \mathrm i^{2(w_A+s-\Delta-k)}=1.
$$
Hence a positive drop $\ell$ costs at least two. On inputs through
four, supercurrent terms have $\ell\le9/2-3=3/2$.
Stress translation has $\ell=0$. In the other stress terms
$\ell\le5-3-1=1$. The last unit is essential. Simultaneous
differentiation at constant profile commutes with a local field
substitution and integrates to zero on a number. The discrepancy
for a varying profile has a profile derivative, preserved by the
inverse substitutions. This excludes the possible drop from
$w_A=4$ to $\Delta=3$ at $k=0$ before taking a quotient.

For $h=w_I+s$ on a nonempty list the left insertion uses $h-1$
before the profile derivative. For each field term in $X$, with
output list $B$, $h-k=w_B+\ell$. Thus the two truncations
contribute to $b-\mathfrak d u$ in the order
$$
       P_k(p)\left([W(B)]_{\le w_B}
                   -[W(B)]_{\le w_B+\ell}\right)(Lp).
$$
This sign also follows by differentiating $e^{-u}Z$ directly.
Negative upper degrees give zero. The expression vanishes for
all the stated low inputs at every arity. The singleton shift
is zero and the even scalar exponential leaves every field
coefficient fixed. Its inverse on each side of a strict reflection
gap transports the same quadratic form. On [Applications (1)](overlap_dimension_four_applications_dec27.md)
one already has $b=0$, so $\mathfrak d u=0$ there. This does
not fix individual coincident numerical products. For the degree
example of Subtraction §4 the fourth homogeneous part enters with
a minus sign for $P_0=1$. Arbitrary higher input dimensions
remain open.

## Finite checks

I used **python3 -I -B** with exact integers and SymPy.
Through six positions I enumerated every unordered two-sided cut,
parity assignment and set partition. After intersection with the
two sides and deletion of odd moment factors, all 2,604 cut and
parity cases canceled, with 24,692 surviving terms before summation.
Omitting the within-block shuffle failed in 80 cases. Through
eight positions the momentum matrices passed 203 origin changes
and 1,757 mergers containing position zero. Omitting $p_0$ failed
in all 168 two-position mergers. For ordered incident lists of
lengths one through eight with input tops $3,7/2,4$, output tops
from three to five in half steps and $k=0,1,2$, the only arithmetic
strict drop allowed by the character had $s=1,w_A=4,\Delta=3,k=0$.
These finite tests supplement the all-length arguments.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI review
with no cross-family, human referee, formal verification or grade authority.
