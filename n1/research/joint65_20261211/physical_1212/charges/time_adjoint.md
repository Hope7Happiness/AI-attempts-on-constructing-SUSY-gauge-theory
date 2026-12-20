# Finite charge adjoints and an obstruction for all real time tests on a fixed spatial profile

Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
[Wilson #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and
[#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
[adjoint overlap #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
F01–F10 on each route separately. Input main
`e89007616a452dc27f41307805e909267389404a`.

Use [the compact time tests (1)–(9)](time_tests.md) at
`858171f873e518eeec7923bf3fbcb52b41380b9a`.
The Hilbert adjoint restricted to $\mathcal D$ uses
$J^0_{R\bar\xi}$ and $\bar h$. The approximant for the reflected
polarization uses $J^0_{R\bar\xi}$ and $h$. We compare the two
at the vacuum, with any one spatial plateau $\chi$ of nonzero integral.

## 1. Both original weak windows

Use the actual four-space limits of the two thermal sequences
in [the charge calculation §6](README.md#6-evaluation-on-both-original-thermal-sequences).
For a unit polarization the temporal measure satisfies
$$
 \mu_\xi(E\le x)=
 \begin{cases}
 x^7/(560\pi^4)&\text{Wilson},\\
 x^7/(280\pi^4)&\text{literal overlap}.
 \end{cases}
 \tag{1}
$$
These are free limits. For either one the positive-energy
estimate (3) of the compact time tests gives, in every fixed
energy norm,
$$
 \|Q_{\xi,b}\Omega\|_s^2
 \le C_s b^6\int_0^\infty
        E^6(1+b^3 E)^{-6}(1+bE)^{-2}\,dE
 \le C_s b^{-13}.
 \tag{2}
$$
Indeed use $m=2s+2$ in (3) there and
$E^6(1+b^3 E)^{-6}\le b^{-18}$. This applies to both
polarizations chosen as ket tests.

For the actual finite adjoint choose fixed $d>0$ small enough that
on $d\le bE\le2d$ both the transform of the initial real bump at
$bE$ and $\widehat\chi(bp)$ have modulus bounded below, since
$|p|\le E$. With $q=bE/12$, conjugating the test replaces the
six sine factors by six copies of
$$
 \frac{\sinh\sqrt{q(2b^2-q)}}{\sqrt{q(2b^2-q)}}\ge
             c_d b^{-1}e^{c_d b}
$$
for large $b$. The spectral mass of this shell in (1) is exactly
$(2^7-1)d^7 b^{-7}/(560\pi^4)$ or twice this. Hence
$$
 \|Q_{\xi,b}^*\Omega\|^2\ge c b^{-13}e^{c b},\qquad
 \langle\Omega,Q_{\xi,b}Q_{\xi,b}^*\Omega\rangle
      =\|Q_{\xi,b}^*\Omega\|^2 .
 \tag{3}
$$
The identity uses the core, invariant for the smeared fields.
In particular the finite-adjoint product fails even in vacuum
matrix elements. Both limits in (1) already admit strong real
profiles by the earlier theorem. The new complex prescription is
needed only for the implication from the weaker spectral inputs.

## 2. Uniform lower bound for arbitrary real time shapes

Consider the [comparison spinor curl](../../../transport_bounds_20261216/gate.md#5-a-strict-threshold-and-its-scope)
in signature $(+---)$ with the mass integral now taken against
$dM$ on **all** $0<M<\infty$. The field is the divergence of
the antisymmetric spinor tensor formed with
$[\gamma^\mu,\gamma^\nu]/2$ and a free Majorana mass mixture.
On compact smooth tests its creation and annihilation functions
are square integrable with every energy power, since
$E^2=M^2+|p|^2$ and Fourier decay absorbs the four integration
variables and the derivative. The canonical anticommutation
bounds give continuity in each smooth energy norm by commuting
$H$ through, once per power. Compact-patch seminorms follow from
Fourier integration by parts. Finite mass truncations have graded
locality by the causal scalar kernels of the cited proof.
Their smeared two-point functions converge by the same bounds,
so the limiting anticommutators vanish at spacelike separation.
The direct integral preserves the covariant transformation law
and forward spectrum. Work on the cyclic subspace with the full
field and its derivatives. Conservation holds by antisymmetry.

The temporal component is a spatial divergence. Thus its
stabilized action vanishes on every compact word by locality,
and $K_\xi=0$. For a real smooth $f$ supported in $[-b,b]$
with $\int f=1$, take (1) of the compact time tests with
$b^{-1}h(t/b)=f(t)$. The function $f$ can change with $b$,
have signs, and have arbitrarily large derivatives. With $\xi$
running through an orthonormal spin basis,
$$
 \sum_{\xi\ {\rm spin\ basis}}\|Q_{\xi,b}\Omega\|^2
 =2 b^6\int\frac{d^3p}{(2\pi)^3}
   |p|^2|\widehat\chi(bp)|^2
   \int_0^\infty|\widehat f(-\sqrt{M^2+|p|^2})|^2\,dM .
 \tag{4}
$$
Indeed the spatial Clifford multiplier has squared norm matrix
$|p|^2{\bf1}$ and the spin sum is a rank-two orthogonal projection,
as in the cited curl calculation. Charge conjugation on the left
is unitary. The sum includes every spinor component.

Since $dM/dE=E/\sqrt{E^2-|p|^2}\ge1$, the inner integral is
bounded below by
$$
 \int_{|p|}^\infty |\widehat f(-E)|^2\,dE
 \ge (\pi-2b|p|)\|f\|_2^2
 \ge \frac{\pi-1}{2b},\qquad |p|\le\frac1{2b}.
 \tag{5}
$$
The first bound uses reality and Plancherel on the line, then
$|\widehat f|^2\le 2b\|f\|_2^2$. The second uses
$1\le2b\|f\|_2^2$. Setting $u=bp$ now gives
$$
 \boxed{\displaystyle
 \sum_{\xi\ {\rm spin\ basis}}\|Q_{\xi,b}\Omega\|^2
 \ge (\pi-1)\int_{|u|\le1/2}
      |u|^2|\widehat\chi(u)|^2\,\frac{d^3u}{(2\pi)^3}>0 .}
 \tag{6}
$$
This also excludes simultaneously making the two finite
adjoint orientations small with a complex $f$ of integral one,
since their average with the same polarization uses $\operatorname{Re} f$.
More explicitly the finite adjoint of the partner has polarization
$\xi$ and test $\bar f$, and the norm of the average is at most
the mean of the two norms. The lower bound is for a fixed spatial
shape with the time and space factors separated. The example has
no assumed supersymmetry stress contact. It diagnoses the logical
scope of a current-only inference and makes no claim about the
mass distribution of the interacting gauge theories.

[Exact checks](check_time_adjoint.py) cover the two Fourier signs,
shell powers, the spin trace and the positive lower-bound arithmetic.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
