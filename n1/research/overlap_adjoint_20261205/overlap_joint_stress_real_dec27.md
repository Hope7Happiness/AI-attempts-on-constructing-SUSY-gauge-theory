# One real spacetime smearing for the energy and three momenta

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

* [Selection §§1–2, (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Space §§1–4, (1)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Stress §§1–6, (2), (8)–(15), (23) and (27)–(29)](overlap_stress_generators_dec26.md)
  **fab02bb6850cad013f7e8b148a10a9d72a59de5b**.
* [Stress scope §§1–2](overlap_stress_generators_scope_review_dec26.md)
  **ec675ee975e7221d1513b95c6ff25a8594794b41**.
* [Operators Theorems 2–4, (5)–(10), §§6–7](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.
* [Flux §1 and (6)](overlap_full_action_flux_dec26.md)
  **9316e4b64ba9e0dbcae94c8efed73b8657c4bad3**.
* [Algebra (5), (17) and (23)](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Norm charges §4](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.

Use the common physical space of Space (1). In particular
the polynomial completion has the local fields of every
fixed weight, and the stress tensor of Stress (2) is
the one in the operator bracket there. Throughout use
Selection (1)–(3) with its almost-everywhere choice of
reference coupling and its selected periods. The
energy density $e$ vanishes in that choice.

## 1. The same real smearing for the four components

In the orthonormal frame of Stress the spatial
component labels are $j=1,2,3$ and Euclidean
directions have labels $\nu=1,2,3,4$.
Write $T^{00}=-\Theta_{44}$ and
$T^{0j}=\mathrm i\Theta_{4j}$ in real time, where
$\Theta$ is the symmetric stress tensor. Write $H$
and $P_j$ for the generators with translations
$\exp(\mathrm i(tH-\mathbf x\cdot\mathbf P))$.
Use the real spatial cutoff $\chi_R(\mathbf x)=
\chi(\mathbf x/R)$ of Stress (15), equal to one on
the ball of radius $R$. Take $\eta$ smooth and real,
of integral one with compact support in $(-1,1)$.
Choose $0<\theta<1$ with this support in
$[-\theta,\theta]$. For the smearing $h$ of
Stress §3 use the following real tests, indexed
by the spatial scale $R$ and positive integer $N$.
Here $N$ counts scales in the continuum, independently
of any cutoff depth.
$$
   h_R(t,\mathbf x)=R^{-1}\eta(t/R)\chi_R(\mathbf x),
   \qquad
   h^{(N)}=\frac1N
    \sum_{\substack{N<l\le 2N\\\mathrm{dyadic\ scales}}}h_{2^l}.
                                                                    \tag{1}
$$
The integral in time is one for every position in
the ball of radius $2^{N+1}$. Each term of (1) has
its own support margin. Using the largest time
width for the smallest radius would lose it.

**Theorem.** Let $\Omega$ be the vacuum of Space
and $A$ any finite word in the local algebra
$\mathcal P_{\rm loc}$ of Operators, including
the identity. For each nonnegative integer $k$
and all large enough $N$,
$$
 \begin{aligned}
 \|(1+H)^k(T^{00}(h^{(N)})-H)A\Omega\|
      &\le C_{A,k}N^{-1/2},\\
 \|(1+H)^k(T^{0j}(h^{(N)})-P_j)A\Omega\|
      &\le C_{A,k}N^{-1/2},\qquad 1\le j\le3,\\
 \|(1+H)^k\mathcal C^i_{4\nu}(h^{(N)})A\Omega\|
      &\le C_{A,k}N^{-1/2},\qquad i=1,3 .
 \end{aligned}                                                       \tag{2}
$$
Here $\mathcal C^1,\mathcal C^3$ are the two
derivative improvements of Algebra (5), continued
as in Stress. Thus each momentum density can be
integrated in the original frame with exactly
the same real test as the energy density. The
time support grows. The obstruction in Stress
(23) for a fixed time profile still applies.

## 2. The vacuum estimate

For each component in (2) use the positive
mass measure $\nu$ of Stress Lemma 3, (12),
with its corresponding choice for the
improvements. It satisfies
$\nu([0,b])\le C(1+b)^q$ for $b\ge0$.
Set $E=(m^2+|\mathbf p|^2)^{1/2}$
at mass $m$. For the vacuum squared graph
norm use the upper bound there on the
**whole** test $h^{(N)}$. In the Fourier
convention of that lemma,
$$
         \widehat h_R(E,\mathbf p)
             =R^3\widehat\eta(RE)\widehat\chi(R\mathbf p).
$$
For two scales $1\le R\le R'$ bound the
absolute cross integral of the upper bound
by
$$
 \begin{aligned}
 &R^3 R'^3\int d\nu(m)\int d^3\mathbf p\,
   E^3(1+E)^{2k}
     |\widehat\eta(RE)\widehat\eta(R'E)
       \widehat\chi(R\mathbf p)\widehat\chi(R'\mathbf p)|\\
 &\quad\le C_{k,b}\left(\frac R{R'}\right)^3
      \int (1+m)^{-b}\,d\nu(m)
      \int |\widehat\chi(\mathbf y)|\,d^3\mathbf y .
 \end{aligned}                                                       \tag{3}
$$
Indeed use the bounded transforms at $R$.
For $b>q+1$, rapid decrease gives
$$
     E^3(1+E)^{2k}|\widehat\eta(R'E)|
        \le C_{k,b}R'^{-3}(1+m)^{-b}
$$
since $m\le E\le R'E$. The remaining
change $\mathbf y=R'\mathbf p$ gives
$R'^{-3}$ once more. Both right integrals
in (3) are finite. There is no negative
power of $m$, including at its atom at zero.

The ordered double scale sum of the factor
in (3) and its reverse is at most
$$
       N\left(1+2
        \sum_{\substack{l\ge1\\\mathrm{scale\ differences}}}
                          8^{-l}\right)=9N/7 .
$$
Divide by $N^2$ and take square roots.
This gives (2) for $A=1$, since $H$ and
the momenta annihilate the vacuum. The
factor $E^3$ in (3) is essential. The
same estimate with $E^2$ would have an
additional power $R'$ and would not
prove convergence of the local odd
charges in these real tests.

## 3. Exact commutators on all compact local words

Write $\mathcal D_\infty$ for the intersection of
the domains of the powers of $H$. The energy
bounds of Operators (5) give an invariant
domain for the fields smeared at any **fixed**
$R$. The charges $Q_\alpha,\bar Q_{\dot\alpha}$
also preserve that domain. The labels on them
are the two Weyl components in each chirality
of Stress (9). Use the same factor $a>0$ in
their mixed anticommutator, and the matrices
$t^\nu_{\alpha\dot\alpha}=(\gamma_\nu C^{-1})
_{\alpha\dot\alpha}$ of Flux with $C$ the charge
matrix. By Stress (9) and Operators (8), on this
domain for a compact spacetime test $h$,
$$
 \{\bar Q_{\dot\alpha},J_{4\alpha}(h)\}
   = a
   \sum_{\substack{\nu=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
     t^\nu_{\alpha\dot\alpha}
       (\Theta+\mathcal C^1/2+\varsigma\mathcal C^3/4)_{4\nu}(h).
                                                                    \tag{4}
$$
Here $J$ is the current of Stress, and $\varsigma$
is the orientation sign of Algebra. This is the
same single-field identity on the common space,
by Operators §7 and Space §4. All the stress and
charge fields in it were identified before the
test (1) was chosen.

Suppose the supports of $A$ are in
$|t|+|\mathbf x|<\varrho$ and first take
$A$ homogeneous. For $(1-\theta)R>2\varrho$,
Operators (9) says that the graded commutator
of $J_{4\alpha}(h_R)$ with $A$ is the one
of $Q_\alpha$. This applies also to the graded
commutator of $\bar Q_{\dot\alpha}$ with $A$,
since that is again a local word with those
supports by Operators (8). The graded Jacobi
identity therefore gives
$$
    [\{\bar Q_{\dot\alpha},J_{4\alpha}(h_R)\},A]
        =[\{\bar Q_{\dot\alpha},Q_\alpha\},A] .
$$
In both improvements only spatial derivatives
of the axial current occur in the components
$4\nu$, by Stress after (8). Moving the derivative
to $h_R$ puts the support in $|\mathbf x|\ge R$,
$|t|\le\theta R$, spacelike to $A$. The two
improvements commute with $A$ by Operators (7).
The four Weyl blocks $t^\nu$ form a basis of
complex two-by-two matrices, since in a Weyl
basis the four off-diagonal Clifford blocks
are the identity and three Pauli matrices up
to nonzero factors and the same invertible
charge factor. Equate their coefficients in
(4) and Stress (28). This yields
$$
 \begin{aligned}
  [\Theta_{44}(h_R),A]&=-[H,A],\\
  [\Theta_{4j}(h_R),A]&=-\mathrm i[P_j,A].
 \end{aligned}                                                       \tag{5}
$$
These are exact on $\mathcal D_\infty$ for each
such $R$. The argument uses the localized
current as one field. It does not require that
the sequence of these odd fields converge.

By (5), the errors in (2) on $A\Omega$ equal
$A$ applied to the corresponding errors on
$\Omega$, once $(1-\theta)2^{N+1}>2\varrho$.
The bound of Operators (5) iterated on $A$
only raises $k$ to a fixed larger integer.
This proves (2) for every word by linearity.
No scale-dependent field norm occurs in that
last step.

## 4. Identification with the generators and mixed bracket

By Operators Theorem 3(c) the domain
$\mathcal P_{\rm loc}\Omega$ is a core for
$H$. For $P_j$ first cut a vector in its domain
by the spectral projections of $H$ on $[0,b]$.
They commute with $P_j$, so this approximates
it in that graph norm as $b$ increases. Now
use the core for $H$ and $|P_j|\le H$. Thus
the graph limits in (2) determine the actual
closed generators, also on the joint space
of Space (1). For real $h^{(N)}$ each of the
four localized densities is symmetric on
$\mathcal D_\infty$ by Stress (2). This does
not require essential self-adjointness of
a local density.

There is also a direct two-current formula
with real tests. Choose a dyadic $R'$ large
enough that
$$
        (1-\theta)R'>2(c_\chi+\theta)4^N ,
$$
where $\chi$ vanishes for $|\mathbf x|\ge c_\chi$.
The support of every summand of (1) lies
inside a common double cone of radius
strictly below $(1-\theta)R'/2$. Apply the
reflected version of Operators (9) to the
inner odd word. At each such pair of cutoffs,
$$
 \{\bar J_{4\dot\alpha}(h_{R'}),J_{4\alpha}(h^{(N)})\}
       =\{\bar Q_{\dot\alpha},J_{4\alpha}(h^{(N)})\}.                \tag{6}
$$
By (4) and (2) the left side tends, on every
$A\Omega$ in every fixed energy graph norm,
to
$$
      -a\left(t^4_{\alpha\dot\alpha}H+
         \mathrm i
        \sum_{\substack{j=1,2,3\\\mathrm{spatial\ frame}}}
                 t^j_{\alpha\dot\alpha}P_j\right)
$$
with error at most $C_{A,k}N^{-1/2}$.
The bound is independent of the permitted
outer scale. This is the mixed bracket in
Stress (28), without taking limits of either
of the two ordered products by itself.
For a real test the reflected charge
combination is the actual adjoint restricted
to $\mathcal D_\infty$ by Operators (5),
with the spin matrix of its Theorem 4.
The two tests in (6) differ. One cannot
infer convergence of an equal-radius
anticommutator, or of an individual
real-smeared charge, from (6).

Finally a shift $c\,\delta_{\mu\nu}1$
of the Euclidean stress changes the energy
on the vacuum by the vector
$$
   -c\left(\int\chi(\mathbf x)\,d^3\mathbf x\right)
            \frac{8^{N+1}(8^N-1)}{7N}\,\Omega .
$$
The factor is nonzero and unbounded for
$c\ne0$ since the specified cutoff is
nonnegative. In the actual Ward identity
the possible number is $m=-ae$ in the
notation of Stress §6. It vanishes by
Selection before taking these integrals.
Thus the zero in (4) is the physical one
and (2) leaves no freedom to add vacuum
energy. We use no mass gap, uniqueness of
the vacuum or additional subtraction.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
