# Physical overlap currents and their charge algebra at short distances

Li Botao (李博滔), operator. ChatGPT GPT-6 internal research team, 12 December 2026 UTC.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
task `overlap-adjoint-20261205`, E09, E11 and F01–F10.
Scientific input main 273f9dd0e56da557f47bb04152d118b982e38027.
PR base after the separate #437 assessment is e3d63499642b382ca33ba630c119b0fc898f7c06.
[Direct input pins](sources.json). All work is on the original thermal
adjoint overlap route. No scientific status or grading rule changes here.

## What the calculations establish

The missing link was a **single** limit of the normalized lattice observables
with both nonzero gluino states and a physical operator calculation of
the current, the adjoints and the mixed stress contact. We obtain such a
short-distance limit. It is free. We also find two quantitative failures of
naive identifications even in this limit.

* [Unfiltered moment theorem](ward/central_holonomies.md) and
  [exact pressure coefficient](ward/coefficient.md), /root/currents.
  At fixed even side $N$ and $V=N^4$, all sectors outside the central
  flat neighborhoods are bounded by a constant times $g^{9V-3}$ after
  peak removal. The central manifold contributes a further $\log(1/g)$
  in the leading term. Its residual curvature has mean squared norm
  $6/V$. First send $g$ to zero, then $N$ to infinity. This order allows
  every fixed degree of ordinary gluino and clover fields. It gives
  no uniform estimate on a prescribed logarithmic trajectory.
* [Common scaling law and positive reconstruction](tangent.md), /root.
  The same free lattice law is reached on the logarithmic zero-mass
  trajectory for the specified filtered probes, including one unfiltered
  row, after the local limit and filter removal. Dilation then gives
  separated kernels and a positive graded singlet space. The
  [normalization and Ward calculation](ward/README.md), /root/currents,
  proves a gauge-spectator estimate on the actual running law and fixes
  the spinor contact in both ultraviolet limits.
* [Charge proof](operators.md), /root. If $T/b\to0$ with $T\ge1$, the
  vacuum norm square of one polarized charge times $T^2/b$ tends to
  the strictly positive coefficient in (2a) for every nonzero spinor.
  Thus $T/\sqrt b$ must tend to infinity for vacuum annihilation.
  When $T=b$ even a normalized smooth time test can give zero on all
  converting packets if its support misses the spatial plateau and
  the spatial cutoff is already zero there. Equation (3) gives the
  exact angular factor. The universal profiles yield strong limits
  of ordered products on the same dense domain, with adjoints,
  tilted-plane covariance and flux bounds.
* [Contact and operator algebra](algebra/README.md), /root/algebra.
  For the literal half overlap and unchanged current the mixed bracket
  has coefficient **4** in (6). The target **2** cannot be inferred
  for these unit spinors. The one-photon contraction provides an
  independent normalization diagnostic. Same-chirality contacts vanish
  in this vacuum representation.
* [Original finite-mass and zero-mass infrared estimates](infrared/README.md),
  /root/infrared. Without taking the free limit one can isolate a window
  of angles $|\theta|\le(\log b)^2/b$ in the signed charge test and the
  exact higher source expansion. This is an angle of the overlap unitary,
  separate from the physical energy. The soft response and the indicated
  higher cofactor estimates are still needed.

## Reviews and reproducibility

The [Ward and scaling review](infrared/review_ward_tangent.md),
[operator and infrared review](algebra/review_operators.md) and
[algebra review](ward/review_algebra.md) are distinct, same-family
internal AI reviews. No external referee or formal proof is implied.
My additional check (/root) of the pressure coefficient uses the
based gradient cofactor $(\det'\Delta/V)^{3/2}$ and twelve constant
columns of length $\sqrt V$. The normalized Haar ratio counts
$4V-(V-1)=3V+1$ group elements, resolving the earlier factor-of-three
error in the draft denominator. For the constant-mode integral the
three-by-three matrix in each transverse color has determinant $|t|^4$.
The four longest-column charts have joint area $\pi^2$ on the
unit three-sphere. Multiplication gives
$8(4\pi)\pi^2(2\pi/V)^3=256\pi^6/V^3$, confirming the corrected
coefficient.

From this directory I ran each of the following scripts with
`python3 -I -B` (Python 3.12, SymPy 1.14).

| Script | Exact checks |
|---|---:|
| check_limit.py | 3199 |
| algebra/check_algebra.py | 999 |
| algebra/check_operator_review.py | 646 |
| infrared/check_infrared.py | 18333 |
| infrared/check_tangent_review.py | 1227 |
| ward/check_ward.py | 1717 |
| ward/check_reflected_mode.py | 64 |

The checks cover finite algebra, including regular and singular ordered
minors, real boost and spin identities, force and stress contacts and
independent mode tests. The estimates and limits rely on the written
arguments. The next physical requirement is a uniform bound for the
unfiltered soft remainder with several ordinary current marks on the
coupled trajectory, followed by positive reconstruction and simultaneous
current and transformation matching at fixed physical distances.
