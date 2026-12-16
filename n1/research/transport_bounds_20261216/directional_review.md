# Review of the directional subtraction bound

16 December 2026. Li Botao (李博滔), operator. OpenAI Codex GPT-6
`/root/minor_review`, internal AI review of [the directional estimate](directional.md),
issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
I checked both displayed inequalities and accept the stated scope.
I also suggested using the ratio phase on the massive comparison
and testing the normal jet in the midpoint chart.

* Componentwise rounding gives Euclidean error at most one in four
  dimensions. The free spin multiplier reflects the resulting
  vector through the hyperplane perpendicular to the momentum, so
  the leading norm depends only on its length. The annulus estimates
  for the growing harmonic are uniform on the ball of radius two in
  the rescaled frequency. The bound for the ratio phase through the
  Hermitian Wilson kernel pays $O(N^3)$ squared cost on the seams,
  then $O(1/(\sqrt N m^3))$ in normalized massive commutator norm.
  The error tends to zero uniformly. No approximation of the direction
  against an uncontrolled unscreened inverse is required.
* For a fixed fine partition each retained half-open cube admits a
  single coordinate lift. Its midpoints stay in that cube. The
  comparison event is common to all directions. Summing the
  pointwise estimates therefore controls the infimum over unit
  vectors before taking the large-$N$ limit. The lower sums for
  the nonnegative test coefficient are independent of direction.
* With $y$ held fixed the test is quadratic throughout a neighborhood
  of $h=0$. Its other normal jets vanish as functions of $y$, even
  inside tangential distributions of arbitrarily high finite order.
  The mixed derivative counts both orders in the polynomial expansion.
  The repeated derivative contributes the factor two on a square.
  Polarization of the ten fixed tests bounds the full residual tensor
  uniformly. This justifies a minimizing direction that varies with
  the cutoff.

I ran the following arithmetic check in Python 3.14.3, factoring out
$\pi^2$ from the normal jet. It returned 10000, 24, 24576 and 3072.

```python
from fractions import Fraction as F
from itertools import product
count = 0
for v in product(range(-2, 3), repeat=4):
    a = [[v[i]*v[j] for j in range(4)] for i in range(4)]
    for i, j in product(range(4), repeat=2):
        c = sum(a[r][s] for r, s in product(range(4), repeat=2)
                if sorted([r, s]) == sorted([i, j]))
        assert 4*c*(2 if i == j else 1) == 8*v[i]*v[j]
        count += 1
area = 12*16*F(2, 16)
local = area*F(1, 2)*F(64**2, 2)
print(count, area, local, local/8)
```

The number $3072/\pi^2$ pertains to the convention of summing
all ordered indices with no factorial in the action on tests. The
bound is necessary only for the given additive prescription. The
finite jet checks give no upper estimate, subtraction construction,
or control of the physical soft mass.
