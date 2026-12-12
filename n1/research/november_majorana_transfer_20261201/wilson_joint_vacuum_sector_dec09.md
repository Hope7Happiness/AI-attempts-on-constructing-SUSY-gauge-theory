# Joint translation-extremal sectors of the actual Wilson gauge-history law

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root.
Date: 9 December 2026, Asia/Shanghai. Issue #270; coordination #134.
Route: Wilson–Majorana. Input main:
2dfa7aa14f60c34d65ca5c51d4eab31b473c1919.

This constructs translation-extremal, reflection-positive components of
the previously constructed **actual bounded gauge-history law**, proves
their positive-energy reconstruction and joint spacetime Cesaro clustering,
and realizes the chosen components by limiting remote-source boundary
conditions in the original finite Wilson measure. It is a bounded-sector
contribution to D12. It supplies neither the full renormalized gluino/current
algebra nor the infrared limits of charges.

## 1. Exact inputs, unchanged bulk sequence, and the history space

Use the complete Wilson measure, full Majorana field, antiperiodic thermal
time, periodic space, zero topological angle, and the same common subsequence
in these pinned inputs:

1. [Equation distributions](wilson_equation_distributions_dec07.md),
   blob 3e30c28545f76b2563ca8681e35fe39fafca7275, Sections 2 and 4–5:
   the positive full vacuum marginal and one common physical gauge-history
   law with every original field integrated.
2. [Gauge-history reconstruction](wilson_gauge_history_reconstruction_dec07.md),
   blob 655c241ca7959556fbfb745e54698ef8bfd27498, Sections 2–7:
   arbitrary positive-time histories, reflection positivity, strongly
   continuous time and space translations, and nonnegative energy.
3. [Boundary operators](wilson_boundary_operators_dec08.md),
   blob 2e270cef2884dc7fbc9e6283ba79316a4139f1ac: bounded spatial
   Wilson operators and the specified common energy-controlled domain.

In particular the bulk parameters remain

\[
a_n=\frac1{36\,3^n},\quad L_n=3^n,\quad N_n=36\,3^{2n},\quad
m_n=0,\quad\beta_{N_n}=4\log N_n,\quad\kappa_n=\frac18 .
\tag{1}
\]

There is no new claim that this bare-zero sequence has the required
interacting renormalized mass or coupling. Retain the source labels
\(L_j(f)\), histories \(F,G\), involution \(\Theta\), and expression bounds
\(M_F,J_{F,\mu}\) of the reconstruction input:

\[
|L_j(f)|\le\|f\|_1,\qquad |F|\le M_F,\qquad
\|\tau_{h e_\mu}F-F\|_\infty\le |h|J_{F,\mu}.
\tag{2}
\]

Realize the history law on the countable product of the weak-star unit
balls of \(L^\infty(\mathbb R^4)\), one for each bounded spatial
Wilson-cylinder label. These balls are compact and metrizable because
\(L^1(\mathbb R^4)\) is separable. Evaluation on a countable dense
collection of smooth tests generates their Borel structure. The already
proved common moments determine the same probability law on this space;
no new limit or probability ansatz is taken. Retain its closed support
if the label relations are imposed explicitly.

Translations and time reflection act continuously on this space.
Evaluation after translation is evaluation on a translated \(L^1\) test;
the error from changing the translation is bounded by the \(L^1\)
difference of the tests. Thus the full \(\mathbb R^4\) action is continuous
on a standard Borel space. Finite polynomials in smeared fields and their
conjugates are dense in ordinary \(L^2\) of the actual law. A countable
rational version of that algebra suffices.

The measure decomposition input is V. S. Varadarajan,
*Groups of Automorphisms of Borel Spaces*, Transactions of the American
Mathematical Society 109 (1963), 191–220, Theorems 4.2 and 4.4,
[DOI](https://doi.org/10.1090/S0002-9947-1963-0159923-5);
the author's [full-text copy](https://www.researchgate.net/publication/243771684_Groups_of_Automorphisms_of_Borel_Spaces)
was inspected. It gives conditional ergodic components of an invariant
probability under a locally compact second-countable group acting on a
standard Borel space. Those hypotheses hold here for the actual history
law and \(\mathbb R^4\). Reflection positivity of the components is **not**
part of that input; Sections 2–3 prove it.

The inspected November mechanism remains
yang-mills-group/OpenAI-chiral-20261115 at
986dd35e0c0c930b90b0cd5886fb066ff7126be0,
YM/SU5/Reconstruction/AllGrades/GChess.lean,
blob 69d8e6889e919100388ba39dbf2999be4b83be92,
declaration coreSchwarz, lines 24–33. Its reflected-kernel
Cauchy–Schwarz consequence is used only after actual Wilson positivity
is supplied. No donor odd-source positivity or continuum representation
is imported, and no Lean build is claimed.

## 2. Translation-invariant weights are fixed by reflection

Let \(h\) be a bounded function of the histories invariant, almost
everywhere, under every spacetime translation. Approximate it in ordinary
\(L^2\) by a finite full-history polynomial. Translate that approximant
far enough forward that every test has support in \(x_0>R\), for any
prescribed finite \(R\). The translation preserves the approximation
error because both the law and \(h\) are time invariant. Thus \(h\)
lies in the ordinary \(L^2\) closure of histories supported arbitrarily
far in the positive-time half-space.

The same preliminary approximation holds for every bounded time-invariant
function. Complex conjugation and time reflection act isometrically on
ordinary \(L^2\). The reflected form is continuous there:

\[
\left|\langle(\Theta F)G\rangle_\infty\right|
\le\|F\|_{L^2}\|G\|_{L^2}.
\tag{3}
\]

For real \(h\), its reflected function is again real and time invariant.
Apply positive-half-space positivity, extended by (3), to the real
function \(h-\Theta h\). Its reflection is its negative, so

\[
0\le
\left\langle\Theta(h-\Theta h)(h-\Theta h)\right\rangle_\infty
=-\|h-\Theta h\|_{L^2}^{\,2}.
\tag{4}
\]

Hence \(\Theta h=h\) almost everywhere for real invariant \(h\).
For complex invariant \(h\), the conclusion is
\(\Theta h=\overline h\). Here \(\Theta\) includes complex conjugation,
as in the original convention. In particular invariant real events
are fixed by the geometric reflection.

For bounded invariant \(h\ge0\), approximate \(\sqrt h\) in ordinary
\(L^2\) by positive-time histories \(g_r\). For fixed bounded positive-time
\(F\), the product \(g_rF\) is a positive-time history and converges to
\(\sqrt h F\) in ordinary \(L^2\). Consequently

\[
0\le\lim_r\langle\Theta(g_rF)\,g_rF\rangle_\infty
=\langle h\,(\Theta F)F\rangle_\infty .
\tag{5}
\]

These are expectations in the original limiting law. Positivity for
arbitrary gauge-density weights is not assumed; invariance of the
weight is essential.

## 3. Conditional components retain all translations and positivity

Disintegrate the actual law over the sigma-algebra of events invariant
under **all four** translations. Label its ergodic components by \(\xi\),
and add the subscript \(\xi\) to the same expectation, reflected Hilbert
space, vacuum, and generators when formed with that component.
The component law is translation invariant and ergodic almost everywhere.

For every \(F\) in the countable rational positive-time algebra, (5),
tested against all bounded nonnegative invariant \(h\), gives

\[
\langle(\Theta F)F\rangle_\xi\ge0
\quad\hbox{for almost every }\xi .
\tag{6}
\]

Intersect the countably many full-measure sets. Rational complex
polarization gives every finite reflected matrix on that algebra.
The pointwise bounds (2) and density in the stated test norms extend
(6) to arbitrary positive-time histories in the original dictionary.

Reflection invariance also passes componentwise. For every full bounded
history \(F\), original reflection invariance and (4) imply

\[
\langle h F\rangle_\infty
=\langle h\,\overline{\Theta F}\rangle_\infty
\tag{7}
\]

for every bounded invariant \(h\). Conditional expectations, first on
the countable dictionary and then by density, prove geometric reflection
invariance for each retained component. Normalization and compatible
bounded-source identities pass by the same disintegration.

Joint translations are necessary. The random static field
\(\cos(x_1+\phi)\), with uniform phase \(\phi\), is stationary under
all translations and reflection positive in time. Its time-ergodic
components fix \(\phi\), while spatial translations move them. A time-only
decomposition therefore need not supply a spatially invariant vacuum.

Apply the original reconstruction proof with (2), (6) and (7).
Its dyadic reflected-form estimate, time contractivity and
test-translation continuity hold unchanged, yielding

\[
\|\Omega_\xi\|=1,\qquad H_\xi\ge0,\qquad
H_\xi\Omega_\xi=0,\qquad
U_\xi(\mathbf x)\Omega_\xi=\Omega_\xi.
\tag{8}
\]

Here \(e^{-tH_\xi}\), \(t\ge0\), and \(U_\xi(\mathbf x)\) are strongly
continuous. The same nonnegative selfadjoint \(H_\xi\) gives unitary
real-time evolution. The bounded Wilson boundary-operator and
energy-domain estimates in input 3 use the same pointwise and reflected
bounds, so apply componentwise. This does not produce a Lorentz
representation or the forward-light-cone spectrum.

## 4. The precise cluster statement and the joint invariant vacuum

On an ergodic component, the ordinary \(L^2\) closure of the linear
span of differences \(\tau_yG-G\) is the space of functions of mean
zero. Indeed a continuous linear functional annihilating all these
differences is represented by an invariant \(L^2\) function; ergodicity
makes it constant. Dual separation gives the asserted density.

Averages over \([0,T]\times[-R,R]^3\) are contractions in ordinary
\(L^2\). For a fixed translation \(y\), the relative symmetric
difference of this box and its translate is bounded by

\[
2\left(\frac{|y_0|}{T}+
\sum_{i=1}^3\frac{|y_i|}{2R}\right)
\tag{9}
\]

when the displacements do not exceed the corresponding side lengths.
First for translation differences, and then by density, this proves

\[
\frac1{T(2R)^3}\int_0^Tdt\int_{[-R,R]^3}d^3\mathbf x\,
\tau_{(t,\mathbf x)}G
\longrightarrow\langle G\rangle_\xi
\quad\hbox{in ordinary }L^2
\tag{10}
\]

as \(T,R\) independently tend to infinity. The reflected norm is at
most the ordinary \(L^2\) norm by (3). For positive-time \(G\), every
history in this average stays in the positive half-space. Therefore

\[
\frac1{T(2R)^3}\int_0^Tdt\int_{[-R,R]^3}d^3\mathbf x\,
e^{-tH_\xi}U_\xi(\mathbf x)[G]
\longrightarrow
\Omega_\xi\langle\Omega_\xi,[G]\rangle .
\tag{11}
\]

The precise cluster/extremality axiom established is

\[
\lim_{T,R\to\infty}
\frac1{T(2R)^3}\int_0^Tdt\int_{[-R,R]^3}d^3\mathbf x\,
\langle[F],e^{-tH_\xi}U_\xi(\mathbf x)[G]\rangle
=
\langle[F],\Omega_\xi\rangle\langle\Omega_\xi,[G]\rangle .
\tag{12}
\]

If a vector is invariant under the time semigroup and every spatial
translation, pair it with (11) and the dense history states. It must
equal its vacuum inner product times \(\Omega_\xi\).
Thus the **joint** invariant vector is unique in the component.
The kernel of \(H_\xi\) alone need not be one dimensional.
Equation (12) is joint spacetime Cesaro clustering. Neither pointwise
clustering nor spatial-only clustering is claimed.

## 5. Actual remote-source boundary conditions selecting a component

Choose increasing finite partitions generating the joint invariant
sigma-algebra modulo null sets; the standard Borel component space
allows this. For a fixed component outside the null set, let \(E_n\)
be its positive-probability partition atom and use

\[
h_n=\frac{\mathbf1_{E_n}}{\langle\mathbf1_{E_n}\rangle_\infty},
\qquad \langle h_n\rangle_\infty=1.
\tag{13}
\]

Conditional-expectation convergence for increasing finite partitions,
simultaneously on the countable full-history dictionary, gives

\[
\langle h_nF\rangle_\infty\longrightarrow\langle F\rangle_\xi.
\tag{14}
\]

By Section 2, choose a rational finite history polynomial \(g_n\),
all of whose tests lie in \(x_0>n\), with

\[
\|g_n-\sqrt{h_n}\|_{L^2}\le2^{-n-4}.
\tag{15}
\]

Every \(g_n\) is bounded; its bound may depend on \(n\). Writing
\(\varepsilon_n=2^{-n-4}\), the complete normalization estimate is

\[
\begin{aligned}
\big\||g_n|^2-h_n\big\|_1
&\le\|g_n-\sqrt{h_n}\|_2
       \big(\|g_n\|_2+\|\sqrt{h_n}\|_2\big)\\
&\le(2+\varepsilon_n)\varepsilon_n\le3\varepsilon_n,\\
\langle|g_n|^2\rangle_\infty&\ge1-3\varepsilon_n>0,\\
\left|
\frac{\langle|g_n|^2F\rangle_\infty}
     {\langle|g_n|^2\rangle_\infty}
-\langle h_nF\rangle_\infty\right|
&\le\frac{6M_F\varepsilon_n}{1-3\varepsilon_n}.
\end{aligned}
\tag{16}
\]

The last line pays both the numerator error and scalar normalization
error. Equations (14)–(16) give component convergence without an
uncontrolled volume-dependent ratio.

For fixed \(n\), insert the actual discretized gauge polynomial \(g_n\)
in the original full Wilson measure on the already chosen cutoff
subsequence. Common moment convergence applies to \(|g_n|^2F\) and
\(|g_n|^2\). Its denominator limit is positive by (16), so the normalized
ratio converges. Every gauge link and the complete Majorana field
remain integrated with the original bulk action and spin boundary.

Take first this cutoff limit at fixed \(n\), then \(n\to\infty\).
Equivalently, select an increasing cutoff subsequence so that at stage
\(n\) the first \(n\) history ratios have error at most \(2^{-n}\)
and all boundary test supports fit inside the thermal period. This
gives one actual diagonal sequence of finite-regulator remote-source
readings for all component moments. The countable rational choice of
\(g_n\) keeps every inserted function in the already controlled common
moment dictionary.

Finite boundary-weighted measures are not assumed reflection positive;
limiting positivity was proved independently in (5)–(7). The specified
infrared condition fixes the component's complete invariant conditional
data and uses (13)–(16), without an added twist, wall, flux, or string
insertion. This is not a theorem that such sectors are absent from
the full target theory.

## 6. Acceptance boundary and reproducible checks

New content beyond D08–D09 comprises componentwise reflection positivity,
joint translation extremality, the averaged cluster theorem, uniqueness
of the joint invariant vector, and an actual remote-source boundary
prescription using the unchanged bulk regulator. Unit vacuum norm makes
the representation nonzero; no nonvacuum interacting witness is proved.

The companion exact checker tests complete reflected finite-history
matrices and conditional sectors of rational reversible Markov fixtures,
the normalization error inequality, and the need for joint rather than
time-only invariant data. These are checks of the stated algebraic and
normalization steps, not a simulation of the Wilson measure or a
substitute for the analytic limit proof.

Default partial D12 is proposed for distinct review. The full
renormalized physical gluino/current algebra and the infrared charge
setting remain open. No mass gap, confinement, unique physical phase,
condensate, physical vacuum-energy normalization, spatial-only
clustering, or F-gate charge theorem is claimed.

