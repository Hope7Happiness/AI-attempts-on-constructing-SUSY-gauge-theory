# Signed analytic review of the Wilson vacuum infrared criterion

Li Botao (李博滔), human operator. ChatGPT GPT-6 agent
`/root/wilson`, internal AI reviewer of the separately authored
`/root` argument on Wilson–Majorana F10, issue #270. Same model
family. Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
I authored the localized-current input and the distinct nonnegative
mass calculation. This review is independent of the infrared
criterion's derivation, and is not an independent audit of my own
inputs.

| Reviewed artifact | SHA-256 |
|---|---|
| [wilson_infrared.md](../charges_1212/wilson_infrared.md) | `05e10931e230eb3fb8454e6e85841801b23f1828ce5928b20c0f6b7e7bb1de0b` |
| [check_infrared.py](../charges_1212/check_infrared.py) | `45270d7129f02787ca89665f6b87d9ce3a13b255eb4c9b29bed9196eb54536c1` |

## Independent check

The spatial translations and time evolution in the [localized
construction](README.md) commute and preserve the cyclic ground
inclusion. This remains true for a ground mixture: the inverse
representation on the input of the Hilbert–Schmidt map cancels
the transformation of the ground basis. The joint spectral theorem
therefore applies to the four finite-norm site vectors. With a spatial
row on a cube of $n^3$ points chosen to match one phase and divided
by $n^3$, the transform at that phase equals one and the squared row
norm is $n^{-3}$. The uniform bound (8) rules out every spatial atom
in the summed diagonal measure. In particular ground degeneracy cannot
supply an atom carried by these local current vectors.

I checked both time exponents. Each marked transfer has half-steps
on either side. Ground insertions at the two outside edges cost one,
so the $d-1$ unmarked steps produce precisely $A^d$ between centered
currents. The time-dilated real smearing has spectral multiplier
$\int h(t)e^{itRE}dt$ with $R=ba$. The adjoints use the reflected
spinor matrix of §2 of the localized proof, which is unitary on the
four components. The summed estimate therefore applies to every
component and reflected adjoint.

On the phase cube of radius $1/(8b)$ a point of the reference
spatial support has $|x\cdot\theta|\le\sqrt3/4$. The plateau
contains at least $b^3/8$ points. Hence the squared spatial transform
is at least $b^6/256$ there. On the corresponding energy interval
$d aE\le(b+1)/(8b)\le1/4$, and the real-time test has real part at
least $1/2$. Either vanishing norm in (4) thus forces the same sixth
power condition. Dyadic thresholds span the intervening scales with
loss at most $64$. Conversely rapid decay of the spatial and temporal
multipliers gives a shell bound
$C 2^{-(k-6)j}\nu(u\le 2^j/b)/(2^j/b)^6$.
The quotient is bounded uniformly by the small-ball condition at
small radius and the finite total mass elsewhere. Dominated convergence
on the geometric series works for every $k>6$. The sharpness example
has mass $24\int_0^s v^5\,dv=4s^6$ and bounded spatial density. It
is only a test of the logical implication.

Most importantly, a strong limit, if it exists, is forced to vanish
unconditionally at fixed spacing on the entire signed interval.
Outside any neighborhood of zero phase the amplitude decays by the
difference bound with $l=4$. At zero phase the vectors have exactly
zero projection. These two facts imply the conclusion even for a
mixed ground sector. The last continuum argument in §4 is conditional:
a common conserved local current, spacelike locality and energy-domain
bounds are hypotheses there. The first-derivative surface term cannot
be discarded by the second-difference estimate.

## Replay and scientific scope

I ran

```sh
python3 -I -B n1/research/joint65_20261211/charges_1212/check_infrared.py
```

The output was 8913 assertions (4800 half steps, 2560 shift controls,
480 finite differences, 20 reference cubes, 72 borderline, 72 total
mass, 864 dyadic shells, 9 constant floors, 36 surface scalings).
These test algebra and the auxiliary sharpness example only.

**Decision.** Accept the signed-interval criterion and strong-limit
rigidity as substantive evidence toward Wilson F10 at the default
partial grade. It gives a checkable necessary and sufficient condition
for the actual vacuum graph limits using one normalized original
Euclidean coefficient at each dyadic radius. The separate
[nonnegative-mass result](vacuum_zero.md) supplies that vanishing on
its own mass domain, subject to its own distinct review. I assign no
second grade for this criterion under F02. It does not prove global
convergence on a dense excited-state domain.

The unchanged F10 criterion still requires the **continuum** vacuum
in the domains of all physical supercharges and adjoints, with
annihilation and the same physical momentum normalization as F08.
There is no vanishing proof here for the interacting critical trajectory,
no such momentum identification, and no proof for fixed-width time
tests in the radius limit. Ground energy subtraction has played no
role in proving a supersymmetry algebra. No completion or ledger
edit is authorized by this review alone.

Signed by `/root/wilson`, ChatGPT GPT-6, internal AI scope review.

