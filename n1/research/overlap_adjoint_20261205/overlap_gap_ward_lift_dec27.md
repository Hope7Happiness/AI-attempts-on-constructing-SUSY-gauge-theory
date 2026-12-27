# All weights in one local prescription for the supersymmetry and stress variations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root.
Input main **61a858571f31eff36f876d250264167745fda9b1**.
Use [Null directions (1)–(8)](overlap_gap_ward_null_dec27.md)
at **2755319272b564887c02b6a963d826a94d8c3add** including its
hypotheses for the massless single adjoint Majorana half-overlap
with four antiperiodic axes, periodic SU(2) gauge links, trivial
center background and original normalization on all rank strata.
Use zero angle first, cutoff at fixed period first, then the
selected period limit. Keep the almost-every-coupling, zero
energy and November hypotheses.

* [Connected (1)–(4)](overlap_gap_ward_connected_dec27.md)
  **33a85666600d0352851d8284d1390686ac34eefa**.
* [Subtraction (1)–(6)](overlap_gap_ward_subtraction_dec27.md)
  **227151097cddfcf5ebc03654df07c4e3d850f2dc**.
* [Null operators (4)–(12), (27)–(29)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Outer (4) and §4](overlap_full_action_outer_dec26.md)
  **f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
* [Ward (1)–(5)](overlap_full_action_ward_dec26.md)
  **607f2d52319db1f4cb2e03dc23d88e2f89852852**.
* [Stress jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.
* [Axial anomaly (5)–(9), Theorems 3–4](overlap_schedule_axial_anomaly_dec27.md)
  **d517f1289ea54951a6948ee0fa24ee3da62a02f3**.

**Theorem.** In the full space of independent polynomial columns
there is an admissible finite change of Null operators (12) with
identity singleton and a common choice of the equation terms of
(8) there such that the local Ward operators for both chiralities
and the symmetric stress are pure source derivations. They have
zero numerical right side at every arity and every finite weight,
for arbitrary variation profiles. This holds in one prescription,
including repeated current and stress insertions. The derivations
use the original independent columns **before** eliminating null
fields. Formula (7) below computes the contact of the selected
null directions after the change. It specifies precisely what
reappears upon eliminating them.

## 1. A homogeneous output for each local field coefficient

Use the test basis $v[j]$ of Null directions (3). Its base
field $v\in B_{\Delta}$ has weight $\Delta$, the index $j$
is a nonnegative integer and the assigned weight is
$\Delta+2j$. The source of $v[j]$ is $\eta_{v,j}$.
Let $x$ denote the source of the base fields with
$x_v=\sum_{\substack{j\ge0\\\mathrm{weight\ levels}}}\eta_{v,j}$.
Denote the product after (6) there by $Z^\circ$. Thus
$Z^\circ[\eta;W_{\rm ext}]=Z[x;W_{\rm ext}]$ for any allowed
separated exterior.

In (7) of Null directions use $s=1/2$ for the supercurrents
and $s=1$ for the stress. For a nonempty incident set $A$
with base weights $\Delta_i$, put
$$
 w_A=4+\sum_{\substack{i\in A\\\mathrm{positions}}}(\Delta_i-4),
 \qquad
 w'_A=w_A+2\sum_{\substack{i\in A\\\mathrm{positions}}}j_i .
$$
Expand each field term of $X$ on $A$ with output $v\in B_\Delta$
in homogeneous test derivatives of total order $k$ including
the derivatives of the variation profile. Any derivative on a
common argument is first expanded by the product rule. By Null
directions (8) the following is an available output in the
original columns,
$$
 \boxed{\displaystyle
       v[j],\qquad
       j=\sum_{\substack{i\in A\\\mathrm{positions}}}j_i
                    +\frac{w_A+s-\Delta-k}{2},
       \qquad \Delta+2j+k=w'_A+s .}                               \tag{1}
$$
Keep the old tensor, all signs and differentiated tests.
Do this for every field term. Call the resulting local vector
field $X^\circ$. Use $b^\circ[\eta]=b[x]$ for the numbers.
Every coefficient depends on the incident slots only.
The singleton orbital term of stress keeps the same $j_i$,
since it has $k=1$, $\Delta=\Delta_i$. The numbers have order
at most $w_A+s\le w'_A+s$.

On the right side of Null directions (6), differentiation in
the indicated output $v[j]$ on any test is differentiation in
$v$ on that test for all $\eta$. Therefore exactly
$$
      \mathfrak d^\circ Z^\circ=b^\circ Z^\circ,\qquad
      \mathfrak d^\circ=\partial_\xi-\partial_{X^\circ}.           \tag{2}
$$
Here $\xi$ is the same divergence insertion as in Null directions.
In particular (1) is used for an output already raised by any
number of earlier operations. No division by a vanishing vacuum
coefficient has occurred. By the linear inverse in Null directions
§2, $X^\circ$ on the original labels satisfies the original
power counting. The difference of (2) from the transported Ward
operator is a proper local annihilator of $Z^\circ$ beside all
exteriors. More precisely their constant insertion is $\xi$,
and their parts on $x$ agree at $y=0$ in the notation of Null
directions. Null operators (8) with the variation profile as a
further source applies. One can also see the change by subtracting
the operators, for arbitrary $y$, and using independence of $y$
in (6) there. It need not be a change of the numerical part alone.

## 2. The change of products

For a list $I$ with the index $j_i$ at each position let
$W(I;p)$ be the mean of the sector connected coefficients of
the underlying **base** products at conserved momenta $p$,
as in Connected (2). This is also the coefficient for $Z^\circ$
on the indexed list because (6) of Null directions holds in
each good sector. Apply (2) to the sector logarithms and
integrate. As in Connected (4) this gives the linear equation
$\mathfrak d^\circ W=b^\circ$ on coefficients. For a singleton,
$W=0$ by the original global centering.

Let $[\,\cdot\,]_{\le t}$ mean Taylor truncation at zero
through total degree $t$ on the momentum plane, zero if $t<0$.
With empty coefficient zero define one numerical change by
$$
       u(I,\mathbf j;p)=[W(I;p)]_{\le w'_I},\qquad
       Z'[\eta;W_{\rm ext}]
              =e^{-u[\eta]} Z^\circ[\eta;W_{\rm ext}] .            \tag{3}
$$
Here $\mathbf j$ is the list of weight indices. Connected §2
makes (3) a local number of precisely the allowed order bound.
For an arbitrary original label, expand by the linear inverse
before (3). For a term with test derivatives of total order
$l$ introduced by this expansion, the resulting list budget
is at most the original one minus $l$. The bound in the
original prescription follows, including for a declared
derivative on its own profile. There is no higher subtraction
on a low-weight product. Odd numerical blocks vanish.
The same signs, permutation law, support factorization and
reflected triangular equivalence as in Subtraction §2 apply.
In particular this gives a single change with inverse at each
finite degree, compatible with omitting arbitrary source
coordinates. It fixes all singletons and the constant term.

For nonempty spectator list $I$ put $h=w'_I+s$. A component
of the current or stress of actual column weight $\Delta$
on $l$ internal profile derivatives has $\Delta+l=3+s$.
Indeed it has that upper bound, and inversion and charge
exclude a decrease by less than two. No positive column of
weight below three occurs. Thus its list has budget $h-1-l$
before applying the $1+l$ derivatives, including the divergence.
For each field term on $A\subseteq I$ the new list $D$ of
the output (1) and untouched slots has budget
$$
    w'_D=\Delta+2j+
        \sum_{\substack{i\in I\setminus A\\\mathrm{positions}}}
                    (\Delta_i+2j_i-4)=h-k .                       \tag{4}
$$
Consequently by Subtraction (5) the Taylor projection of (2)
on the mean connected coefficients to order $h$ gives
$\mathfrak d^\circ u=b^\circ$ without any remainder. This
uses the full momentum of the output, the sum of the momentum
of the profile and all momenta on $A$. The empty spectator
case follows by centering. Hence
$$
 \boxed{\displaystyle
       (\partial_\xi-\partial_{X^\circ})Z'[\eta;W_{\rm ext}]=0 .}    \tag{5}
$$
The cancellation is local and therefore holds with every
allowed exterior, and in each good sector with its actual
means. Those exteriors were not used to choose the numbers.
One can equally apply the same change on the exterior separately
where it is a product in the hierarchy.

For the example in Subtraction §4 the input weights $9/2,3$
give $h=4$ and the output $v$ of weight three now occurs as
$v[1]$ of top five. Thus the output pair has budget
$5+3-4=4$. A quartic term is available there. The unraised
pair retains budget $3+3-4=2$. Inserting $v[1]$ costs the
actual independent combination of Null directions (3) with
its contacts, including the one in §3 below.

## 3. Consistency and the cost of eliminating equations

The same (5) holds for every component, so the two chiralities
and all their real combinations use one product. If two
variation profiles carry the parity parameters of their slots,
write $\mathfrak d^\circ_i=\partial_{D_i}$ with
$D_i=\xi_i-X_i^\circ$. Differentiating the coefficients too
gives
$$
     [\mathfrak d^\circ_1,\mathfrak d^\circ_2]
        =\partial_{\partial_{D_1}D_2-\partial_{D_2}D_1},
     \qquad
     [\mathfrak d^\circ_1,\mathfrak d^\circ_2]Z'=0 .                 \tag{6}
$$
The second derivatives cancel by the marked permutation law.
Higher commutators iterate (6). After removing the parameters
the bracket of odd rows is the anticommutator. In particular
no new numerical multiplication operator is generated.
The right side of (6) has the reduction (8)–(10) of Null
operators. There the **sum** of the numerical parts is zero,
without requiring every null row separately to have zero
number. For repeated insertions themselves, differentiate
(5) with all other markers present, including the subsequent
distinguished tests, and then set the marked variables to
zero. At each application a nonempty set of further positions
and the current are replaced by one output. Thus evaluation
terminates. Any order gives the corresponding coefficient of
the same $Z'$ and retains all earlier differentiated tests.

For a plateau on all positions with separated exterior,
the product of the current on its derivative and $Z'$ factors
across the gap by locality of both changes. Thus the flux is
the plateau specialization of $X^\circ$. With $W_{\rm ext}=1$
this total flux vanishes by Outer (4) applied to every
term of the finite expansion. For nested plateaus, first
remove the outer current as in Null operators (28) and Ward §3. The
variation on the inner current alone is unchanged, since
all its output tops are at most four. Its improvements
have zero flux by the symmetric Hessian. Thus (29) there
holds on all $Z'$ with the same coefficient $a$ of the
mixed bracket and unit translation. In the source order
the mixed anticommutator is $-a\,t^\nu_{\alpha\dot\alpha}$
times the translation row, with $t^\nu_{\alpha\dot\alpha}$
the spin tensor of that equation. Both equal-chirality
anticommutators and the translation commutators vanish on
the functional. The low field coefficients, including the
two derivative terms of Subtraction §3, are unchanged.
A numerical coincident value can change by (3). The inverse
of (3) followed by the inverse of (5) of Null directions
recovers the original product, including its scalar values.

For a selected null direction $n_j(v)=v[j]-v[0]$,
$j>0$, its insertion in $Z^\circ$ vanishes identically.
In $Z'$ the exact equation is
$$
 \begin{aligned}
   \partial_{n_j(v)}Z'&=-(\partial_{n_j(v)}u)\,Z',\\
   (\partial_{n_j(v)}u)(I,\mathbf j;p)
       &=\Big([W(v,I;p)]_{\le w'_{v,I}+2j}
                   -[W(v,I;p)]_{\le w'_{v,I}}\Big).
 \end{aligned}                                                     \tag{7}
$$
Here $w'_{v,I}$ uses $v[0]$ and the indicated remaining
indices, and the distinguished test momentum is included
in $p$. For unraised inputs the index in (1) for a strict
drop is half that drop. Replacing its output by $v[0]$ and
using (7) produces exactly the negative Taylor band of
Subtraction (6) for the base system. This calculation is an
inverse check. Ignoring the contact of $n_j(v)$ would give a
false vanishing claim on a fixed reduced system. Equations
(5)–(6) prove removal in the presence of equation sources
and the allowed freedom of (8) of Null operators. They do
not prove scalar removal on a prescribed complement to all
null fields with the field coefficients held fixed.

The changes commute with charge modulo four, proper signed
axes and antilinear reflection. For the numerical term this
uses Connected §3 on the base lists and the equivariance of
(2)–(3) of Null directions. Translation invariance and graded
permutation compatibility hold termwise. By Axial anomaly
Theorem 4(c) the same prescription transports by (8) there
to the angle family, including the integer-index factor and
periodicity. Its single-field anomaly (9) is unchanged.
All this uses invariant polynomial fields. There is no
assertion of an anomaly-free axial current or a separate
limit for each topological index.

## 4. Extent of the result

The change is made on the full space of independent columns
of Short §1 in Null directions, where the equation sources
are available. The declared derivative prescription is a
restriction of the input lists by Derivatives (8) there.
After restriction an output may still require independent
equation columns, exactly as (7) records. The proof does
not identify separated zero classes with zero insertions
in a coincident product. It uses no new subtraction beyond
the weight bounds in Null operators (12), and it does not
give a splitting of the single-field supercharge action
on the separated quotient by exact scaling dimensions.

Equation (5) concerns the physical divergence and the
renormalized local operators on these source columns. A
comparison with separately prescribed microscopic gauge
and fermionic variations, including measurements meeting
the varied position, requires their own limits. In particular
(5) alone does not supply the estimates on each differentiated
term of the microscopic identity.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
