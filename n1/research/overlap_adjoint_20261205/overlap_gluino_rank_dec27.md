# Rank two of the measured equations and a nonzero pure gluino operation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Window (1)–(6)](overlap_gluino_window_dec27.md)
  **143292b31c0dcf22f2c15ca0c69f3e392a8d90aa**.
* [Moments (1)–(10)](overlap_gluino_moments_dec27.md)
  **ca5ca3d599f92fbbe5b6d59509c4f6e8c83b3940**.
* [Projection (1)–(7)](overlap_curvature_projection_dec27.md)
  **dc0b08dd826d19f136e698d31c973742f24b7e44**.
* [Current (1)–(5)](overlap_marginal_current_dec27.md)
  **ded8854379930864d38f6ac3f2b21acf75ce1a54**.
* [Gauge (1)–(7)](overlap_marginal_gauge_dec27.md)
  **ec581b658b70975412b0f395bc928f2358c1d897**.
* [Short (3)–(9), Theorems 3–4](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Symmetry (6), Theorem 3 and Proposition 1](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Equations (1)–(18), Theorem 1](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Separated §§2–4](overlap_physical_current_deletions_dec26.md)
  **edab90a8a9682744de1942fb76ac6a3278f9a0cc**.
* [Incidence (1)–(6)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Null (13)–(22)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Breaking (4)–(16a)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Reflection (12)–(14), §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Detector (1)–(4)](overlap_curvature_gauge_dec27.md)
  **69042975e1d9bbeacd82ed3324b76ff3aa3908df**.

Keep the zero vacuum energy selection of Symmetry,
Proposition 1. Use the physical null space
$\mathcal N$ of Projection §1 for one output
chirality, of dimension four in the five spin
multiplicities. The simultaneous kernel on this
space of all physical singletons beside fixed
measurements has dimension **two**. One measurement
and two tests suffice. It is the limit of the two
effective summations by parts. The three-dimensional
gauge kernel of Projection §3 therefore contains
a nonzero pure gluino operation, unique up to a
scalar on this quotient. We give both ratios and
their precise contact scope below.

## 1. Passing to physical null vectors

Use the two observations of Window (3), with the
spin components and the nonnegative profiles of
Moments §4. At each interior $q$ the measurement
is the same in both rows,
$$
                    Y_q=A(B-\omega_\infty(B)).
$$
Write $V_E,V_S,V_1,V_2$ for the four vectors of
Moments (1), and $V_T=(0,1,0,0,0)$ for the other
current on the positive profile derivative. The
separated test with this $T$ from Short, Theorem 4,
defines a functional on the five coordinates.
Use its fixed free profiles and spectator with the
map $I_q$ of Window §1 on both fields. Call this
functional $\ell_q$, and $\ell_0$ its free value.
By Short (9) on a basis, including the derivative
profiles,
$$
       \|\ell_q-\ell_0\|\le C\varepsilon_q,\qquad
       \ell_0(V_T)\ne0,\qquad
       \ker\ell_0=\operatorname{span}(V_E,V_S,V_1,V_2).
                                                               \tag{1}
$$
The last identity follows from the two equations
and the two summations by parts in Projection (1).
Since $I_q$ is invertible in this channel and
$\dim\mathcal N=4$, the inclusion
$I_q^{-1}\mathcal N\subset\ker\ell_q$ is equality
for all large $q$. For $V\in\ker\ell_0$ use
$$
        V^{(q)}=V-V_T\,\ell_q(V)/\ell_q(V_T),\qquad
        |V^{(q)}-V|\le C\varepsilon_q |V| .
                                                               \tag{2}
$$
Here the superscript on a vector denotes this
correction, and on a profile it denotes only the
spacetime scaling of Short §1. The correction on
$V_S$ stays in the two-dimensional profile-current
space. That space is preserved by $I_q$ in both
directions. Indeed a derivative profile kills the
constant test identically at every step, including
the reading of dimension $9/2$, and the two
current multiplicities are invariant as in Short,
Theorem 4. Thus $I_q V_S^{(q)}$ is a nonzero
multiple of the current vector $V_J$ of Projection
(4), by uniqueness there.

Test $U\in\mathcal N$ by the two numbers
$$
  \begin{aligned}
   m_A(U)&=\omega_\infty(O(U;f_A^{(q)})Y_q),\\
   m_B(U)&=\omega_\infty(O(U;f_B^{(q)})Y_q).
  \end{aligned}                                                    \tag{3}
$$
Both functionals depend on $q$. By Window (5)
the change incurred in Moments (1) by using
$V^{(q)}$ costs at most $P_q^C M^C\varepsilon_q$
for each unit vector. This tends to zero by
Window (2). Consequently the matrix of (3) on
$$
   I_q V_E^{(q)},\quad I_q V_S^{(q)},\quad
   I_q V_1^{(q)},\quad I_q V_2^{(q)}
$$
tends to the matrix in Moments (1). The first
two columns have limiting determinant $D^2\ne0$.
The last two tend to zero, and $m_B(V_J)\ne0$
for each sufficiently large $q$. This proves a
lower bound of two for the measured rank at
one **fixed** $q$, with no extrapolation from
measurements whose resolution grows with $N$.

## 2. The gauge functional on this same measurement

Let $\lambda_N(U)=a_r^4\alpha_2(U)/(Z_N q_N)$
be the finite functional in Projection (4).
The dependence on the selected period $d$ is
implicit. Write $\lambda$ for its successive
limit. The relative coefficient $q_N$ here is
that of the physical current, distinct from
the interior level $q$. We have
$$
                   \lambda(U)=m_B(U)/m_B(V_J).                    \tag{4}
$$
In fact, the derivative of $B$ may see the whole
variation at $f_B$. But every **exterior letter**
in $Y_q$ comes from $A$. For large fixed $q$ the
margin in Reflection §5 for $A$ remains separated
from $f_B^{(q)}$ by a distance $\delta_q>0$.
Hence in the primary term of Incidence (1)
$$
 \big|\mathcal I_N(\mathcal E_1(f_B^{(q)}),1;Y_q)\big|
         \le C_{q,d} a_N^{-C} e^{-c\delta_q/a_N}.
$$
Indeed the one deletion acts only at an exterior
slot of the pulled-back letter. Its kernel is
$(1-D)C^{-1}$ in the operator convention of
Separated §3, where $D$ in this kernel is
the overlap matrix. The identity part is
disjoint. The remaining entries are exponentially
small. All other dependence on the history,
including $B$, is bounded at fixed $q$ and
is allowed in Separated (3). The site sums,
unit factors and coefficients of the pullback
cost at most powers of $a_N^{-1}$ by Separated §2.
No link derivative has been taken in this estimate.
It applies also to the current coefficient and
to the projected coefficients by their polynomial
bounds in Current §1 and Projection §2.

Subtract $\lambda_N(U)$ times the current in
the two singleton expressions, as in Projection
(6). There are no secondary terms here. The
remaining gluino term tends to zero for $f_B$,
proving (4) with the whole gauge derivative
of the conditional law still present. In
particular in the basis following (3) the row
$\lambda/\lambda(I_qV_S^{(q)})$ tends to
$(0,1,0,0)$ as $q$ increases. This conclusion
uses only fixed-$q$ limits.

## 3. Second coefficient and exact kernel

For one successful $q$ put
$$
 \begin{aligned}
   U_*&= I_q V_E^{(q)}
                 -\lambda(I_q V_E^{(q)})V_J,\\
   \beta_N(U)&=a_r^4\big(\alpha_1(U)+\alpha_2(U)/q_N\big).
 \end{aligned}                                                    \tag{5}
$$
The symbol $\beta_N(U)$ here denotes the coefficient
in Projection (6), with a vector argument. The
couplings of Window have no vector argument.
Then $\lambda(U_*)=0$ and
$$
 m_A(U_*)=
 \frac{m_A(I_q V_E^{(q)})m_B(I_q V_S^{(q)})
       -m_B(I_q V_E^{(q)})m_A(I_q V_S^{(q)})}
      {m_B(I_q V_S^{(q)})}\ne0 .
$$
The quotient tends to $-D$ on letting $q$ vary.
Fix $q$ once from now on. At finite cutoff the
subtracted primary row acting on this measurement
at $f_A$ is exactly
$\beta_N(U)\mathcal I_N(\mathcal E_1(f_A^{(q)}),1;Y_q)$.
For $U_*$ it tends to $m_A(U_*)$ by Projection
(6)–(7). It is therefore nonzero beyond the
successive thresholds. Dividing the two finite
products and using (4) gives convergence in linear
map norm,
$$
 \boxed{\displaystyle
    \lim_d\lim_N\frac{\beta_N(U)}{\beta_N(U_*)}
       =\frac{m_A(U)-\lambda(U)m_A(V_J)}{m_A(U_*)}.}               \tag{6}
$$
This uses a fixed basis and the nonzero limiting
denominator first at large $d$ and then at the
outer limit. Denote the right side by $\mu(U)$.
We have
$$
   \begin{pmatrix}
   \lambda(V_J)&\lambda(U_*)\\
   \mu(V_J)&\mu(U_*)
   \end{pmatrix}=
   \begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

For **any** allowed singleton test $f,Y$ the
finite subtracted value is the value at $U_*$
times the finite ratio in (6). Thus
$$
 \begin{aligned}
 \omega_\infty(O(U;f)Y)
   ={}&\lambda(U)\,\omega_\infty(J^u(\partial f)Y)\\
      &+\mu(U)\,\omega_\infty(O(U_*;f)Y).
 \end{aligned}                                                     \tag{7}
$$
This gives the matching upper bound two,
including arbitrary exterior content, with
the same two coefficients for every test.
It also proves independence of the test
used to read the second ratio once $U_*$ is
fixed. There is no need to invert a measured
density or a propagator on an occupied sector.

For the subspace assertion take the two finite
functionals in (4),(6) on $\mathcal N$ before
the limits. Their matrix on $(V_J,U_*)$ tends
to the identity. Project onto their common kernel
along these two vectors, multiplying the two
functionals by the inverse of this matrix. The
projections converge in norm in both limits.
By (5) the finite kernel is precisely
$\alpha_1=\alpha_2=0$. Under $U\mapsto U_N$
of Projection §1 this is the span of the two
transported effective summations by parts.
That isomorphism tends to the inclusion in the
successive limits. Hence the two-plane itself
converges to $\ker\lambda\cap\ker\mu$, which
by (3),(7) is exactly the simultaneous measured
kernel. In $I_q^{-1}$ coordinates this plane
tends to $\operatorname{span}(V_1,V_2)$ as
$q\to\infty$. Indeed (2) tends to the identity
on the four vectors and the invertible minor
of (3) has bounded inverse while the last two
columns go to zero.

## 4. Physical spectators

Use the same coefficient $\beta_N(U_*)$ for
every list in Projection §4. The primary
$$
     \beta_N(U_*)\,\mathcal I_N(\mathcal E_1(f),
                                  T_N(O_I);Y)                     \tag{8}
$$
is the pure gluino variation with the two
chiral inputs, full centered kernel and ordered
signs of that section. Its limit exists by itself
on the vanishing-jet lists there, in variation
at fixed observation level and period, followed
by the local limits. In particular this holds for
any finite number of the six bilinears at arbitrary
coincidences. For any $U$ the analogous primary
limit on these lists is $\mu(U)$ times this one,
by (6). On a general physical list retain the
secondary differences in Projection (7), using
$\lambda_N(U_*)$ before the limits. The completed
expression at $U_*$ then converges to
$\mathfrak D_{U_*,f}Z[\eta;Y]$ of Incidence.
Equation (7) concerns singleton measurements.
It does not discard secondary rows on an incident
physical product. The other output chirality has
its own reflected tests and coefficients.

The second functional has been read using a
fixed physical vector. Formula (6) does not
determine $\beta_N(U_*)/Z_N$. A separate limit
of the pure gauge row on an arbitrary exterior
measurement at the current normalization, and
separate primary limits for unrestricted composite
contacts, are still open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
