# An invertible change including all forty equation directions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E12.2, E13.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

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

* [Stencils (1)–(5)](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Finite Equations (1)–(4)](overlap_dimension_four_equations_dec27.md)
  **e274999cd9f2af8bd57680f3514074f4d4e91ee5**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Minimal (1)–(5), Lemma 1 and §7](overlap_coinciding_ward_dec25.md)
  **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**.
* [Comparison](overlap_dimension_four_comparison_dec27.md)
  **059e53b25251c0012c822f718b9d97aac76d3d14**.
* [Planes](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Flow](overlap_dimension_four_flow_dec27.md)
  **1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
* [Older fields (1), (3)–(12), Theorems 2–3 and Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Algebra §1, Lemma 1, (18) and Theorem 3](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Ward numbers (26)–(27) and the independence proof](overlap_ward_numbers_dec26.md)
  **104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
* [Pair (1)–(4), Theorems 1–3 and §3](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Null operators (1)–(22) and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders (1)–(5) and §§1–4](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Contacts §§1–4, (1)–(7)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.

## 1. The linear part

Use Comparison (1) on the selected four-space
functional. Fix the matching $U$ on the low
columns as there. First work with centered
single fields on both sides. Precisely, subtract
the actual mean of each singleton in the exponent,
including its integral on the profile. In (1)
of Comparison this adds the second mean evaluated
on $\Psi$ and subtracts the first on the original
sources in $D'$. This has the same weight bound.
The new numerical change is zero on singletons.
We continue to write $\Psi,D'$ for the change
with this convention. Restore the two means by
the inverse operation when using the original
functionals.

Use $\mathcal V,\mathcal L$ and the two
40-dimensional null spaces of Planes (1) in the
even spaces of tops through four. Denote the
respective spaces by $\mathcal V^i,\mathcal L^i$.
Write $r$ for the singleton identification in the
centered quotients of Older fields (10).
On $\mathcal L^1$ the matching of representatives
is $U$ on $V_3$ and $v e_\mu\mapsto(Uv)e_\mu$ on
its test derivatives. We claim that one can use
a linear isomorphism
$$
       B:\mathcal V^1\longrightarrow\mathcal V^2,\qquad
       B\mathcal N_1=\mathcal N_2,\qquad
       [Bv]=r[v],                                                   \tag{1}
$$
with exactly these lower and derivative values.
Brackets here mean the classes modulo the
indicated null spaces. Use $U$ on $V_{7/2}$ too.
For the ten symmetric stress components we may
fix the actual representatives used in Pair §1
as their images.

Indeed (1) of Planes gives a direct sum of the
30 lower and derivative coordinates and the 40
null coordinates. The remaining dimension is
$115-30-40=45$. Choose 45 more vectors whose
classes complete the lower ones. Choose any
lifts of their images, and an isomorphism on
the null spaces. This gives (1). To include
the stress, Ward numbers after (26) gives
independence of the ten stress components
modulo the bilinear derivatives, using the
independent trace and axial divergence. No
undifferentiated bilinear introduces a relation.
At charge zero these are inversion odd whereas
the stress is even, and the other two have
charge two. Thus the ten may be the first ten
of the 45. This argument chooses no new
normalization of the current or the stress.

The choices can respect the finite signed
permutations with the spin lift and the reflection
conjugations when using equivariant representatives.
Here are the details. The two full coordinate
representations are the same before taking the
quotient, by the common stencils in Stencils §2,
with their real coordinate derivatives. The
induced quotient representations are isomorphic
by Older fields Theorem 2(c). Adjoin the circle
of scalar phases to the finite group, acting
on the underlying real spaces, and let an
antilinear element invert this circle. This
compact group has invariant orthogonal splittings
by averaging. Cancellation of the common quotient
in the two real representations gives isomorphic
kernel representations, by equality of the
multiplicities of every real irreducible. The
intertwiner commutes with the circle and hence
is complex linear. Average the other splittings
while fixing the specified equivariant subspaces.
If instead the prescribed singleton lifts only
transform modulo nulls, (1) uses those lifts
and transports the action with them. It does
not assert their literal equivariance.

Regard $B$ as a map of sources of independent
polynomial columns. A $v e_\mu$ component acts
by $\partial_\mu$ on the profile, including
the sign in the input if it came from a field
derivative. Let $B_4$ denote the $V_4$ component
on $V_4$ and $B_{34}$ the operator into
bilinear profiles from those inputs. Then
$B_4$ is invertible since it is the induced
map of $\mathcal V^i/\mathcal L^i$. In the even
source coordinates the map and its inverse are
$$
 \begin{pmatrix} U&B_{34}\\0&B_4\end{pmatrix},
 \qquad
 \begin{pmatrix} U^{-1}&-U^{-1}B_{34}B_4^{-1}\\
                         0&B_4^{-1}\end{pmatrix}.                  \tag{2}
$$
Here $U$ is restricted to the bilinears and
$B_{34}$ has constant coefficients and order
at most one. Both maps have the singleton
weight bound of Comparison (2). This argument
requires the direct intersection statement of
Planes. Invertibility on the quotient by the
equations alone would not imply (2).

## 2. Changing the lift without changing a product value

For source columns of dimension four with
profiles $\eta^i$, let $n_i$ be the difference
of their images under $B$ and under the linear
part of $\Psi$, including the tangential
coordinate. These are in $\mathcal N_2$ by
Comparison §3. On lower columns the difference
is zero. In the second functional for a
centered null direction $n$ on a profile $f$
write the identity of Null operators (4)
as
$$
     \partial_{\xi_{n,f}-X_{n,f}[\zeta]}Z^2[\zeta]
                              = b_{n,f}[\zeta] Z^2[\zeta] .         \tag{3}
$$
Here $\xi$ is the single direction, $X$ the
field contacts and $b$ the numerical contacts.
Use the centered version, moving the singleton
mean of each output into the number as in
Contacts §4. Thus $X$ and $b$ start in degree
one in $\zeta$. Equivalently take the limits
in (1)–(3) of the finite Equations note,
then conjugate by the singleton means.
The coefficients can be chosen linear in $n$.
Use the same choice for all profiles and
sublists, and an averaged equivariant choice
when the splittings are equivariant.

Starting at $(\Psi,D')$ define $\Psi(t),D(t)$
in this limiting algebra by
$$
 \begin{aligned}
  \dot\Psi(t)&=
       \sum_{\substack{i\\\mathrm{weight\ four\ inputs}}}
          \left(\xi_{n_i,\eta^i}-
                      X_{n_i,\eta^i}[\Psi(t)]\right),\\
  \dot D(t)&=-
       \sum_{\substack{i\\\mathrm{weight\ four\ inputs}}}
                            b_{n_i,\eta^i}[\Psi(t)] .
 \end{aligned}                                                       \tag{4}
$$
Use source profiles including their variables.
At fixed degree these equations terminate by
the same strict decrease as in Flow (2), since
each $\eta^i$ consumes a position. The weight
of every new term is allowed by Comparison (2).
Equation (3) gives
$$
                 \frac{d}{dt}
                   \big(e^{D(t)} Z^2[\Psi(t)]\big)=0 .
$$
Thus with $\widetilde\Psi=\Psi(1)$ and
$\widetilde D=D(1)$ we have
$$
     \boxed{\displaystyle
       Z^1[\eta]=e^{\widetilde D[\eta]}
                       Z^2[\widetilde\Psi(\eta)],\qquad
       \widetilde\Psi_1=B,\qquad \widetilde D_1=0 .}               \tag{5}
$$
The subscript one denotes the degree-one part.
The test functionals $X,b$ in this calculation
act on the argument $\Psi(t)$, not on the
initial $\Psi$ at each step. Omitting this
dependence would omit further collisions of
the changed fields.

## 3. Inversion and extension

Let $Y=\widetilde\Psi-B$ and let $\zeta$ be
a second-system source. Solve
$$
          \eta=B^{-1}\zeta-B^{-1}Y(\eta).
$$
Since $Y$ has least degree two, each step at
degree $l$ uses only terms already known
through $l-1$. Thus
$\eta=\widetilde\Psi^{-1}(\zeta)$ exists and
obeys the same local weight bound by Stencils
(5) and (2) above. In particular one can
invert without dividing by a profile or by
a differential operator of positive order.
The inverse numerical term is
$-\widetilde D\circ\widetilde\Psi^{-1}$.
The composition rules are the ordinary
chain rules on the joint tests. They include
all derivatives on grouped positions and all
signs of the original odd variables.

Alternatively express (5) as a change of
prescription with **identity** linear part
in the common schedule. Define
$$
            \Phi=\widetilde\Psi\circ B^{-1},\qquad
            s=\widetilde D\circ B^{-1},\qquad
            Z'[\zeta]=e^{s[\zeta]} Z^2[\Phi(\zeta)] .              \tag{6}
$$
There is then the literal equality
$Z'[B\eta]=Z^1[\eta]$ on the full indicated
lists, including all contacts with equation
inputs. On the other independent generators
of the common schedule extend by the identity,
adding no nonlinear block or number containing
one of them in (6). The high fields still occur
in the outer completed product. This is an
admissible change of Null operators Proposition 1.
It acts on the joint test of every other
position by the same rule. A finite change of
the older scheme by Minimal (3)–(4) with the
same weight bound can first be composed on
the right of $\widetilde\Psi$, adding the
corresponding number. It preserves the linear
part when the centered singletons are fixed.

The isomorphism on the forty null coordinates
is a choice of identification. Its change is
compensated in (4), not determined by separated
fields. Neither (5) nor (6) equates an arbitrary
bare gauge or fermion equation in the two
constructions. It is the **completed products**
which are compared. The convergent projected
coefficients of Comparison require no such
choice.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
