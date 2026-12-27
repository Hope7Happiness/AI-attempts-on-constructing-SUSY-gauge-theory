# The four translation generators and their unitary groups on the joint hierarchy

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Space (1)–(7) and §4](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Charges §§1–3 and (1)–(4)](overlap_diagonal_density_charges_dec26.md)
  **f0725bfdee9839073c1b6a4699f8b62d2b297e58**.
* [Density §4 and corollary](overlap_diagonal_density_local_dec26.md)
  **35515869cc1bde938293cc00fcd9a11ad9090df2**.
* [Measured (1)–(3) and §4](overlap_joint_stress_measured_dec27.md)
  **4ce4f2a83f8b636b03723e37bc880a1b0f563936**.
* [Freedom (1)–(2) and §4](overlap_joint_stress_freedom_dec27.md)
  **556ddf606ea744dcd424d074ad8f2401c87b7893**.
* [Real (1)–(6) and §4](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.
* [Surface (1)–(6)](overlap_joint_stress_surface_dec27.md)
  **017fbb06adc8c1a9036107fe507a005e3f1ee0c5**.
* [Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
  **40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**.
* [Ends (1)–(8)](overlap_joint_stress_ends_dec27.md)
  **70b2c09524ae103d6f4f09968730a8ff6917d5c0**.
* [Stress (2), Lemma 2, Theorem 2(c) and §6](overlap_stress_generators_dec26.md)
  **fab02bb6850cad013f7e8b148a10a9d72a59de5b**.
* [Operators Theorems 1–4, (5)–(10) and §7](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.

## 1. Integrated stress on all positive words

Use Selection at its almost-everywhere choice of
reference coupling with energy density $e=0$.
Use exactly the physical lists of Measured §1,
with the common further selection there. Let
$E$ be a joint word on compact supports in
$0<x_4<\tau$. Include its internal coincidences.
Write $\mathcal M$ for measured evaluation and
$\mathbf O$ for the slab insertion. With the
identification of Space (1), (6)–(7), put
$$
    A=\mathbf O(\mathcal M E,\tau),\qquad
    [E]_{\rm joint}=A\Omega=[\mathcal M E] .
$$
Here $\Omega$ is the joint vacuum. The operator
$A$ has a positive heat margin on both sides.
The stated formulas include constant outputs,
for which the operator is the constant times
$e^{-\tau H}$, where $H$ generates time translations.

Use $h_R$ and $h^{(N)}$ of Real (1) with
$0<\theta<1/4$ as in Surface. In particular
$h_R=R^{-1}\eta(t/R)\chi(\mathbf x/R)$, with
real compact smooth profiles, time integral one
at the spatial origin, and $\chi=1$ on the
unit ball. The average uses the $N$ radii
$R=2^l$ with $N<l\le2N$. Use the four symmetric
densities $T^{00}=-\Theta_{44}$,
$T^{0j}=\mathrm i\Theta_{4j}$ from Stress (2),
the momentum generators $P_j$ in the three
spatial directions, and the two improvements
$\mathcal C^1,\mathcal C^3$ of Freedom (1).

**Theorem.** For every fixed integer $k\ge0$
and all large enough $N$,
$$
 \begin{aligned}
  \|(1+H)^k(T^{00}(h^{(N)})-H)[E]_{\rm joint}\|
      &\le C_{E,k}N^{-1/2},\\
  \|(1+H)^k(T^{0j}(h^{(N)})-P_j)[E]_{\rm joint}\|
      &\le C_{E,k}N^{-1/2},\qquad j=1,2,3,\\
  \|(1+H)^k\mathcal C^i_{4\nu}(h^{(N)})[E]_{\rm joint}\|
      &\le C_{E,k}N^{-1/2},\qquad i=1,3,\quad \nu=1,2,3,4 .
 \end{aligned}                                                       \tag{1}
$$
The same estimates hold after applying a fixed
word of compact real-time local fields on the
left of $[E]_{\rm joint}$ inside (1).

Indeed take each even row $Y_\mu$ of Surface (1)
with global action $G$. Apply Surface (2) to
$\mathcal M E$. This is a single polynomial
test for each output list by Measured §1, with
the required margins by Space (6)–(7). A
nonzero measured coefficient has even total
measured parity. The scalar output case follows
also by taking the empty polynomial word.
The triangle inequality gives
$$
 \begin{aligned}
 &\|(1+H)^k\big((Y_4(h^{(N)})-G)[E]_{\rm joint}
                      -A Y_4(h^{(N)})\Omega\big)\|\\
 &\qquad\le\frac{C_{E,k}}{N}
          \sum_{\substack{N<l\le2N\\\mathrm{dyadic\ scales}}}2^{-l}
       = C_{E,k}\frac{2^{-N}(1-2^{-N})}{N} .                        \tag{2}
 \end{aligned}
$$
By Real (2) on the vacuum, the remaining term
costs at most $C\|(1+H)^k A\|/\sqrt N$.
The time row has $G=-H$ and the spatial
rows $G=-\mathrm iP_j$, proving (1). A compact
real-time local word commutes with the
differences on the common smooth energy
domain for every sufficiently large summand
by Real (5) and its proof. Move it to the
left of the differences and apply Operators (5)
at a higher fixed energy power. This proves
the last assertion. No rate of approximation
of a contact product by separated words is used.

## 2. Bounded Ward actions and the real mixed bracket

For $Y_\mu$ any row of Surface (1), let
$|Y|$ be its parity and $\gamma=|Y|/2$.
Use $[X,A\}=XA-(-1)^{|X||E|}AX$ for
homogeneous $E$ and $X$. For another positive
joint input $F$, Space (6) and Surface (6)
give
$$
    \|(1+H)^k([Y_4(h_R),A\}-[G,A\})[F]_{\rm joint}\|
           \le C_{E,F,k}R^{\gamma-1}.                              \tag{3}
$$
The two measured evaluations can be used
in succession since the slabs are strictly
separated. In particular the translation
fluxes on the right of the commutator limit
are the bounded extensions
$$
 \begin{aligned}
   -[H,A]&=-\mathbf O(D_4\mathcal M E,\tau),\\
   -\mathrm i[P_j,A]&=-\mathbf O(D_j\mathcal M E,\tau).
 \end{aligned}
$$
Here $D_\nu$ is the simultaneous positive
profile derivative of Charges (2). Measured
(1)–(3) gives exactly this action with all
incident contacts and rigid displacement
of the full frame. The two odd rows give
the corresponding enclosing fluxes of
Charges (2) on $\mathcal M E$.

For the two chiral currents $J,\bar J$ use
the Weyl labels $\alpha,\dot\alpha$, coefficient
$a>0$ and matrices $t^\nu_{\alpha\dot\alpha}$
of Real (4). Let $\chi$ vanish outside radius
$c_\chi$ and take a dyadic outer radius $R'$
with $(1-\theta)R'>2(c_\chi+\theta)4^N$.
On every vector $\Psi$ of (1), including the
indicated real-time words,
$$
 \begin{aligned}
 &\left\|(1+H)^k\left(
     \{\bar J_{4\dot\alpha}(h_{R'}),J_{4\alpha}(h^{(N)})\}
     +a\left(t^4_{\alpha\dot\alpha}H+
         \mathrm i\sum_{\substack{j=1,2,3\\\mathrm{spatial\ frame}}}
                       t^j_{\alpha\dot\alpha}P_j\right)
                    \right)\Psi\right\|
                  \le C_{\Psi,k} N^{-1/2}.                          \tag{4}
 \end{aligned}
$$
Indeed Real (6) and (4) hold on the intersection
$\mathcal D_\infty$ of the domains of all energy
powers. This contains these vectors by the
two heat margins and Operators (5). Apply
(1) term by term. The bound is independent
of the admissible outer radius. This uses the
physical mixed bracket coefficient with
$m=-ae=0$ of Stress §6. An additional constant
$c\,\delta_{\mu\nu}1$ would contribute
$-c(\int\chi)\,8^{N+1}(8^N-1)/(7N)$ to the
vacuum energy by Real §4. Thus no nonzero
shift survives (1). No equal-radius or
individual odd limit is used in (4).

## 3. Translated inputs

For a real spacetime displacement $(s,\mathbf y)$
write $U(s,\mathbf y)=\exp(\mathrm i(sH-
\mathbf y\cdot\mathbf P))$. There is
$\epsilon>0$ depending only on $\theta$ such
that (1) holds on $U(s,\mathbf y)\Psi$, with
a constant independent of the displacement,
whenever
$$
                      |s|+|\mathbf y|\le\epsilon 2^{N+1}.           \tag{5}
$$
To prove this conjugate back with $U^{-1}$.
By Operators Theorem 2 this replaces the test
at each radius by $h_R(t+s,\mathbf x+\mathbf y)$.
Choose $0<\epsilon<(1-4\theta)/5$. For each
$R\ge 2^{N+1}$ the translated spatial plateau
contains the ball of radius $(1-\epsilon)R$.
The support of the time profile lies in
$|t|\le(\theta+\epsilon)R<(1-\epsilon)R/4$.
In units of $(1-\epsilon)R$ the new two
profiles vary in compact smooth families,
have the same time integral and have spatial
derivatives supported on the required annulus.

For precision, Strip (2) uses only the spatial
support and finite derivative bounds, and
Ends (4), (6)–(7) use these bounds and fixed
time derivative integrals. Surface (3)–(4)
uses rapid transform bounds uniform on the
same families. These are exactly the constants
needed in (2) at the new radius, so (2) holds
with the extra factor $1/(1-\epsilon)$ in
its bound. The norm of the translated average
on the vacuum is unchanged by unitarity,
also in each graph norm. The support margin
in Real §3 still tends to infinity uniformly
for the additional real-time factors. This
proves (5) with (1).

## 4. Translation groups of the real local integrals

Require in addition that both profiles be even.
For a displacement $(s,\mathbf y)$ write
$$
 \begin{aligned}
   L_N(s,\mathbf y)
      &=s T^{00}(h^{(N)})
         -\sum_{\substack{j=1,2,3\\\mathrm{spatial\ Euclidean\ metric}}}
                        y^j T^{0j}(h^{(N)}),\\
   L(s,\mathbf y)&=sH-\mathbf y\cdot\mathbf P .
 \end{aligned}
$$
Here $y^j$ are Cartesian components in this
orthonormal spatial frame. Initially take $L_N$ on $\mathcal D_\infty$
and $L$ by joint spectral calculus.

**Theorem.** Every $L_N$ has self-adjoint
extensions $\widehat L_N$. For each fixed
displacement all choices converge to $L$
in strong resolvent sense. Moreover, for
any finite sequence of real displacements
$(s_i,\mathbf y_i)$ with total length
$$
    d=\sum_{\substack{1\le i\le r\\\mathrm{successive\ steps}}}
                       (|s_i|+|\mathbf y_i|)\le\epsilon 2^{N+1},
$$
take arbitrary such extensions at the steps.
For every $\Psi$ as in (4) and all sufficiently
large $N$ independently of the steps,
$$
 \boxed{\displaystyle
   \left\|\left(
     e^{\mathrm i\widehat L_N(s_r,\mathbf y_r)}\cdots
     e^{\mathrm i\widehat L_N(s_1,\mathbf y_1)}
      - U(s_r,\mathbf y_r)\cdots U(s_1,\mathbf y_1)
              \right)\Psi\right\|
            \le C_\Psi\,d\,N^{-1/2}.}                               \tag{6}
$$
In particular the products converge strongly
to the corresponding exact translations,
in the sense of their difference tending to
zero, uniformly for bounded total length.

For existence, Stress Theorem 2(c) gives
the antiunitary CPT operator $\mathsf J$
on the old current-multiplet space. This is
the entire space by Density §4 and Space (1).
On its invariant local current domain it
takes every $T^{\mu\nu}(h)$ to
$T^{\mu\nu}(\bar h(-\,\cdot\,))$. It commutes
with $H$, since it reverses real translations
and is antilinear. Equivalently use (7) of
Stress on that core and differentiate the
reversed time test. The domain is dense in
every energy graph norm. Indeed it is dense,
invariant under real time translations and
contained in $\mathcal D_\infty$ by Stress
Lemma 2. Graph orthogonality to the entire
orbit of each such vector implies ordinary
orthogonality after restriction to bounded
energy intervals, by Fourier uniqueness for
the spectral pairings with weight $(1+H)^{2k}$.
Thus it implies zero. Use Operators (5) and
§7 to extend the CPT relation to
$\mathcal D_\infty$. The real even tests
and real coefficients now imply
$\mathsf J L_N\mathsf J^{-1}=L_N$ there.
The symmetric operator has equal deficiency
indices since $\mathsf J$ interchanges the
two kernels of $L_N^*\mp\mathrm i$.
No condition $\mathsf J^2=1$ is needed.

The span of the positive joint classes is a
core for $L$. Cut first by bounded spectral
intervals of $H$, commuting with $L$, then
use density in the energy graph norm and
$|L|\le(|s|+|\mathbf y|)H$. For any nonreal
$z$ the norm of the resolvent difference on
$(L-z)\Psi$ is at most
$\|(L-L_N)\Psi\|/|\operatorname{Im}z|$.
Use (1) on this core and the uniform resolvent
bound to obtain the strong resolvent statement.

Finally telescope the products in (6), keeping
the exact steps on the right. At one step with
displacement $(s,\mathbf y)$ let $\Phi$ be
the preceding exact translate of $\Psi$.
Differentiate
$$
         e^{\mathrm i(1-u)\widehat L_N}
                e^{\mathrm i uL}\Phi,\qquad 0\le u\le1 .
$$
The second factor acting on $\Phi$ is smooth
in every graph norm, hence in the graph of
$\widehat L_N$ by Operators (5) for fixed $N$.
The derivative has norm
$\|(L-L_N)e^{\mathrm i uL}\Phi\|$.
The displacement to this intermediate point
has length at most $d$. Thus (1) and (5)
bound the integral by
$C_\Psi(|s|+|\mathbf y|)/\sqrt N$.
The remaining factors on the left are
unitary. Summing proves (6), and density
and unitarity extend the stated uniform strong
limit to the entire space. This argument
requires neither strong commutation of the
extensions at fixed $N$ nor essential
self-adjointness of individual local fields.

These limits concern the retained physical
hierarchy of Measured. They do not identify
separate microscopic deformations of overlapping
systems, or a different start of the polynomial
marks beside measurements.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
