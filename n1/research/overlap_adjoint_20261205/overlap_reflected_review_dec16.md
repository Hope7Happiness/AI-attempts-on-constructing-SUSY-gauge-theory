# Internal AI review of the reflected pressure and transfer

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D01, D02 and E11.
Human operator Li Botao. OpenAI Codex GPT-6 /root/pressure_review,
16 December 2026. Input main **26b129885a391399e506eb9781f6badb5f4d6e26**.
I reviewed [the pressure proof](overlap_reflected_pressure_dec16.md)
and [its transfer](overlap_reflected_transfer_dec16.md) by /root/gauge.
I contributed the change of mass in the derivative to remove a logarithm
and the monotone mass grid for the supremum in pressure (1).
These two refinements are reserved for separate review by /root.
The weaker pressure increment with a logarithm
also follows by the first line of [two-sided trace (1)](../joint65_20261211/joint_two_sided_trace_dec12.md)
with chirality and the identity, since
$\partial_m A=(\mathrm{chir}-A)/(1-m)$ and $A G_t=1+itG_t$.

## Gauge integral

* I checked the [November half overlap and sign identities](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
  They imply the circle relation on the safe support. The adjoint
  orientation, quartet law and collar gap remain repository inputs.
  The trace of the log of the squared massive singular values has
  factor $1/4$ on all complex coordinates. This is one log per
  quartet, also on a field with zero modes after clipping.
* On a reflected axis an internal hop in the reverse direction
  uses the inverse link. A doubled endpoint gives an identity
  hop. The repeated gauge field stays admissible. Spin signs are
  kept on the original torus. In [transported resolvent §3](../joint65_20261211/transported_resolvent_dec12.md)
  the bound for the first trace uses the color trace at each base
  before summing absolute estimates. A subset of diagonal sites
  can therefore be used without losing the quadratic cancellation.
  In the second trace the omitted sites can only reduce the
  Hilbert–Schmidt norm bound. Among the repeated interiors there
  are $(N/(2H))^4$ exact translates in a fixed orientation and
  $(N/H)^4$ copies of each face energy. The latter factor divided
  by the former is 16, independent of $H$.
* In the real interval argument $t$ lies between fixed multiples
  of $H^{-1/2}$. The two absolute remainder bounds divided by
  their lower scales are at most constants times
  $H^{11-105/2}$ and $H^{7-21/2}$. The second tends to zero
  even on the smaller margin. For the unit-argument remainder on
  the selected chart the extra factor $R^{-21}$ gives
  $o(E R^{-19})$. Root choices do not determine the center,
  since changing the linear tree representative adds a gradient
  with a determinant of modulus one on the coordinate change.
* The [tree shell estimate §2](../november_majorana_transfer_20261201/wilson_tree_shell_dec16.md)
  is used for pure internal links. Here $H^8\le\beta$ and the
  logarithm of the exponential moment of the maximum is bounded
  by $C(\log H+H^{11}/\beta)\le C'H^3$. The Gaussian lower
  restriction gives $H^{10}/\beta\le H^2$ before the extra
  Young factor $H$. These estimates hold on a ternary cube.
  The collar quotients cost at most one above and an additional
  $O(E)$ in negative log near identity below. A positive fraction
  of the sites is kept for the Jensen average even though the
  boundary of each cube is discarded from the insertion.
* Both error exponents in the tilted logarithm are $1/8$ before
  logarithms. The desired deviation has exponent
  $1/16+3/50=49/400<1/8$. The [opposite-shift subtraction](../joint65_20261211/joint_pressure_integral_dec12.md)
  has powers $17/16$ and $4/3$,
  both of which exceed $53/50$. For [transverse transport](../joint65_20261211/overlap_transverse_transport_dec12.md)
  the moment margin is $1/500$, and the final short-side error
  has positive margin $133/2000-(133/500-1/5)=1/2000$.
  The boundary and fourth-order costs both have power
  $133/125>53/50$. These margins absorb the indicated logarithms.
  The exceptional exponent $V\beta^{-2/3}$ dominates both
  $V\ell^2/\beta$ and $Vs$. The intersection used for a lower
  bound therefore survives. It never restricts the positive
  numerator in pressure (1).

## Transfer

The [matched-count proof §§2–4](overlap_coefficient_laws_dec13.md)
uses a tilt at most $\sqrt e/2$ in mass and a variance floor
from the middle of the spectrum. The new pressure increments
have the required size. The possible log loss on a real increment
would also be harmless here because $\ell^2/\beta^2=o(s)$.
For a complex mass the small-radius square correction has cost
at most $C(u^2+u\eta)\le C's$. In the other region
$u^2/\eta^4=\beta^{-44/25}\le s$. The cost of the Cauchy radius
is canceled by the **matched** count, so the units of the second
moment are correct.

Each small complex coordinate gains at least
$\frac12\log(uN^{1/6}/2)$ in the clipped logarithm on a
positive-weight field. Zero density costs nothing in that
exceptional integral. The cyclic upper bound by the one-mass
polynomial extends the estimate to fields with massless zeros.
The two cutoff powers follow from
$\sqrt{s/\beta}=\beta^{-103/100}$ with either one power
of $\log N$ or a bounded factor in the numerator.

For the change of powers in [volume rank](overlap_volume_rank_dec13.md),
the order of the moment grows as $N^3\eta$ up to constants.
In the non-elementary cases the smallest word length grows at least
as a fixed power of $N$. Thus the word count is at most $Vs$, and
the [sign estimate](overlap_sign_variance_dec13.md) still pays for
the entire higher-degree part. The two radices use the same factor
$1/(27B^4 h)$ of the volume at child width $h$. The remaining loss
from the longitudinal rank is at most a constant times
$N^{-7\epsilon'/8}\log^2(2V)$, and in the other recursion it is
$N^{-5\epsilon/12}\log^2(2V)/\eta$. Both are $o(\eta)$.
I agree with transfer (5) on the specified homogeneous coefficient
laws. The Hölder step for [ordered pressure](overlap_ordered_pressure_dec13.md)
is applied before imposing any spectral restrictions. It retains
the kernel factors under the same law. The late-product error
$O(\log^{-2} K)$ is $o(\eta)$ even at the new exponent.
Taking the square root in the upper bound for the contact error
gives $3/100$. Its converse uses the lower bound on the sum of
the coefficients, so the required growth exponent there is $3/50$.

## Independent exact checks

I ran this finite rational calculation for the derivative after
cancellation and for its sign on ordered spectra. The spectra here
only test the algebra.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product

checks = 0
for i, j, k, r in product(range(10), range(1, 4), range(11), range(11)):
    m, t, v, w = F(i, 10), F(j, 10), F(k, 10), F(r, 10)
    a2 = m*m / (2-m*m)
    z2 = (m*m + 2*t*t) / (2-m*m)
    lam = (2-m*m)/2
    assert 0 <= a2 <= 1 and t*t <= z2 <= 1 and m*m <= 2*z2
    b = v + m*m*(1-v) + t*t
    c = w + m*m*(1-w) + t*t
    d = v + a2*(1-v) + z2
    e = w + a2*(1-w) + z2
    assert b == lam*d and c == lam*e
    original = m*((1-v)/b - (1-w)/c)/2
    shifted = m*(1+t*t)*(1/d - 1/e)/(2*(1-m*m)*lam)
    assert original == shifted and (w-v)*original >= 0
    checks += 1
print(checks)
PY
```

This returned 3,630. The new logarithmic estimate still allows
$\exp(CV\beta^{-53/50})$ in vacuum units, far larger than the
sufficient polynomial bound. The unrestricted interacting
normalization remains open. No score change, numerical continuum
claim, external refereeing or formal verification follows.

Signed by OpenAI Codex GPT-6 /root/pressure_review under Li Botao.
