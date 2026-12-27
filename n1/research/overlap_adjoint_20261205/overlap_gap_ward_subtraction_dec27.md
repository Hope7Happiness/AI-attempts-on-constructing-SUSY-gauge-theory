# Removing numerical Ward contacts at arbitrary stress multiplicity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root.
Input main **fd51be19139e4eccc88401304d7f292a406dc87c**.
Use [Connected (1)–(4)](overlap_gap_ward_connected_dec27.md)
at **2e12041a4e98a40cc3b56860d212b084875b7d37**, with the same
massless four-axis antiperiodic adjoint Majorana half-overlap,
periodic SU(2) links, trivial center, original vacuum, all rank
strata and both chiralities. Keep its cutoff-first, almost-every-coupling,
zero-energy and selected-period hypotheses and the cited November
estimates. Work at zero angle first.

* [Contacts (1)–(4)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Orders (1)–(5)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Null operators (2)–(12)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Charge equivariance, Lemmas 2–4 and §4](overlap_schedule_charge_equivariance_dec27.md)
  **774f7d196de902755b396a1c8f978bb5ead849b0**.
* [Axial anomaly (5)–(8), Theorems 3–4](overlap_schedule_axial_anomaly_dec27.md)
  **d517f1289ea54951a6948ee0fa24ee3da62a02f3**.
* [Symmetry (1)–(5)](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Stress jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.
* [Derivatives (2), (8)](overlap_schedule_derivatives_dec26.md)
  **fbdcb76d2c635202ced943ba9b9ca62f88abf29e**.
* [Pair, Theorems 1–4](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Applications (1)–(3)](overlap_dimension_four_applications_dec27.md)
  **b489b2071233e84bd24a85cc9af2ab35f85c9fd4**.

**Theorem.** On one fixed polynomial product prescription of §1
there is one admissible finite numerical change with zero singleton
part for which the local divergence identities of **both**
supercurrents and the symmetric stress have no numerical right
sides on lists of arbitrary length of fields of dimensions at most
four. This includes every number of further stresses and both types
of currents, nonconstant variation profiles and all derivatives
on the individual tests. It includes independent columns before
the equation quotient. No field coefficient in the identities
is changed. Formula (6) below gives the residual of the same
prescription at all higher dimensions.

## 1. Products and the degree of a field output

Use the independent centered columns of Contacts §1 at their
own levels in $T$, with prescribed profile derivatives taken
on the original slot. One may instead use the derivative
prescription of Derivatives §4, by first moving every declared
total derivative to the test, with its own sign. Keep independent
columns distinct from such declarations. Use a literally symmetric
centered representative of $\Theta$ of top four with its given
charge and lifted signed-axis symmetries as in Stress jets §1
and Axial anomaly (6). The labels $J,\bar J$ have dimension $7/2$.
The same proof applies after any fixed equivariant admissible
change of Null operators (12) preserving **all** single
fields with their original global centering, by conjugating the
contact identities. In the notation of Null operators (12) set
the entire degree-one part of the number to zero. In particular use the
choice of Pair and Applications with the stipulated low field
contacts. In taking those changes choose the finite symmetries
as in Pair §3 and Axial anomaly Theorem 4. An unchanged
independent column outside the specified subspaces uses an
invariant linear complement for each such extension.

For a nonempty list $A$ of labels of dimensions $\Delta_i$ put
$$
      w_A=4+\sum_{\substack{i\in A\\\mathrm{labels}}}(\Delta_i-4).
$$
Write $s=1/2$ for a supercurrent divergence and $s=1$ for
the stress divergence. The divergent position zero carries
the current of dimension $3+s$ on the positive profile
derivative, summed over the Euclidean frame as in Symmetry (1).
Use Contacts (1)–(2) and the normal directions of Stress jets
for all local profiles $f$. A field term on $A$ contributes
one output column of dimension $\Delta$ with $k$ test derivatives
in total. Include all profile derivatives in its representative
in $k$ by expanding the output. Then
$$
         \ell=w_A+s-\Delta-k\ \ge0 .                               \tag{1}
$$
Use $\ell$ for this difference. For a numerical contact the
bound is $k\le w_A+s$.

Every field term can be taken with
$$
                              \ell\in2\mathbb Z .                   \tag{2}
$$
Indeed lift inversion in all four axes as in Charge equivariance
Lemma 3. On a polynomial of weight $w$, of $n_-$ minus letters
and $l$ derivatives, the sign is $(-1)^{l+n_-}$ and the charge
$q$ modulo four is $2(l+n_-)-2w$. Thus on each component
$$
                  (-1)^{l+n_-}\mathrm i^{-q}=\mathrm i^{2w}.
$$
Adding a profile derivative multiplies the left side by $-1$.
Taking products adds the exponents. The reference changes,
the derivative prescription and the products intertwine
inversion and charge by the filtered reading and column
argument of Charge equivariance. In particular one does
not commute a single projected spin reading through charge.
The separated null spaces are invariant, so the nested
splittings can be taken equivariant by Orders §2. Equivalently
average the contact system in the fixed products over the
finite group, acting on the complete lists and outputs.
This is linear in the field and number coefficients of one
divergence. Detection in Contacts or equivariance then gives
$$
               \mathrm i^{2(4+s)+
                      \sum_{\substack{i\in A\\\mathrm{labels}}}2\Delta_i}
                    =\mathrm i^{2(\Delta+k)}
$$
for each nonzero component, proving (2). Centering uses
the global means. A nonzero mean has trivial character.

For a stress use Stress jets (1)–(3) to write the translation
part explicitly as
$$
       -\sum_{\substack{i\in I\\\mathrm{positions}}}
              T(F_I)\big(\partial_{x_i^\nu}(f(x_i)\Phi)\big) ,
                                                                    \tag{3}
$$
where $\nu$ is the translation component, $F_I$ the full
spectator list and $\Phi$ its joint test. Use this **before**
projecting the derivative of $F_i$ to any quotient. The
derivative acts on both factors. This term has $\ell=0$.
In all remaining field terms $k\ge1$, with at least one
derivative on $f$. For a changed product this follows also
by expanding its local partitions in the original identity.
At constant $f$ the simultaneous derivative of the original
test commutes with every local substitution, and the common
derivative integrates to zero at a number. The terms involving
derivatives of $f$ retain that property on applying the inverse
change. The order bound follows by adding the spent orders
as in Orders (2)–(3). A term in the changed distinguished
block of size greater than one already contains the original
profile derivative on $f$.

If $\Delta_i\le4$ on $A$, then $w_A\le4$. For a supercurrent
$w_A+s\le9/2$, whereas $\Delta\ge3$. For stress outside (3)
we have $w_A+s\le5$ and $\Delta+k\ge4$. Thus (1)–(2) imply
$\ell=0$ in both cases. More generally this holds for these
two actions if respectively $w_A<9/2$ and $w_A<5$ for every
incident set. This is a statement about **field** terms.
A numerical contact can still have smaller degree.

## 2. One numerical exponential

Write $W(I;p)$ for the reduced coefficient of Connected (2),
the sector mean of the connected coefficients in the chosen
products. Denote Taylor truncation on the momentum plane at
zero through total degree $h$ by $[\,\cdot\,]_{\le h}$,
using zero for $h<0$. Use zero on odd lists. Define the local
number $u$ of Null operators on the entire source space by
its polarized coefficients
$$
      u(I;p)=[W(I;p)]_{\le w_I},\qquad
      Z'[\eta;W_{\rm ext}]=e^{-u[\eta]}Z[\eta;W_{\rm ext}].          \tag{4}
$$
Here $\eta$ are the sources of Null operators (2),
$W_{\rm ext}$ is an unchanged separated exterior, and the
empty coefficient of $u$ is zero. For an exterior also using
the new prescription, expand its own change separately.
The input $Z$ on the right is the **original state** on the
chosen products. No sector has been substituted for this state.

By Connected §2 each coefficient of $u$ is a local number with
the permitted derivative count. The singleton coefficient
vanishes. Connected §3 and the intrinsic Taylor projection
give the grading, reflection with conjugation, permutation
and axis symmetries. A total derivative declared on a slot
acts by its test momentum, including its sign. Its increase
in the assigned dimension is exactly its degree, so (4)
commutes with the declaration. More explicitly, for a
homogeneous polynomial $P_k$ of degree $k$ and linear momentum
map $L$ between the corresponding planes,
$$
    [P_k(p) W(B;Lp)]_{\le h}
       =P_k(p)[W(B;\cdot)]_{\le h-k}(Lp).                           \tag{5}
$$
This follows by pulling back each homogeneous Taylor term,
including zero terms when the map is not onto.

For clarity, (4) on a finite list sums over arbitrary collections
of disjoint nonempty subsets, inserting $-u$ on each of them
and $T$ on all unused slots. The subsets are unordered because
the factorial in the exponential cancels their permutations.
Only even blocks survive. This is one prescription under deletion
of labels, with inverse given by $+u$ on each chosen subset.
It factors across a positive separation. Across a reflection
plane with a strict gap the two changes occur separately as
conjugates. Thus the reflected quadratic form on the changed
words is the old one on their triangular image. The inverse
has the same support property and transports the same form
back. The scalar vacuum, all separated insertions and all
one-point normalizations remain as given. A fixed numerical
coincident product need not retain its old value. Equation
(4) specifies the entire change, in both directions.

## 3. Cancellation and the general remainder

Use the contact convention
$\mathfrak d=\partial_\xi-\partial_X$ of Connected (4), so
$\mathfrak d Z=b Z$. Include (3) in $X$ with its displayed
minus sign when the distinguished insertion is stress.
At fixed spectator list $I$, set $h=w_I+s$ when $I$ is
nonempty. The left insertion on the connected series is
a current with one profile derivative. Its list before
that derivative has bound
$4+(3+s-4)+(w_I-4)=h-1$. By (5) its truncation to degree
$h$ is precisely the insertion on $u$. A field term of $X$
on $A$ has output list $B$ consisting of the field and
$I\setminus A$. Then
$$
         w_B=\Delta+
                 \sum_{\substack{i\in I\setminus A\\\mathrm{labels}}}
                    (\Delta_i-4)=h-k-\ell .
$$
Its reduced multiplier, including coefficient, $\mathrm i$
factors and the graded sign, is $P_k$. Its map $L$ adds the
momenta of position zero and $A$, keeping the others in order.
For (3) this uses the derivative of the restricted test, hence
the sum of both momenta. Every numerical term $b(I)$ has
degree at most $h$. Applying (5) to Connected (4) and using
$\mathfrak d Z'=(b-\mathfrak d u)Z'$ gives the exact identity
$$
 \boxed{\displaystyle
  (b-\mathfrak d u)(I;p)=
    -\sum_{\substack{A,\Delta,k,\ \ell>0\\
                       \mathrm{field\ terms\ of}\ X}}
       P_k(p)\left(
              [W(B;\cdot)]_{\le w_B+\ell}
                  -[W(B;\cdot)]_{\le w_B}\right)(Lp).}             \tag{6}
$$
The notation for the sum includes all output components.
Indeed $b$ is the truncated first insertion minus the truncated
$X$ insertion. Subtracting $\mathfrak d u$ cancels the former
and restores just $P_k[W(B)]_{\le w_B}$ in the latter.
For the empty spectator list the centered divergence and all
numbers vanish directly. Every appearance of the output,
including one of dimension $9/2$, uses the same (4).

For the lists in the theorem the sum in (6) is empty by §1.
Thus the desired identity holds as an equality of polynomial
multipliers on the plane, hence of local numerical functionals.
The same vanishing holds beside every exterior of Contacts
and in each good sector with its original singleton means.
Indeed $b-\mathfrak d u$ is the **same** numerical coefficient
there by conjugation, even though the sector used in the
calculation of (4) has been integrated out. This proves
the theorem. It covers arbitrary derivatives on compact joint
tests by the distributional identity, including when a
second current is tested on its own divergence.

A check on the low scheme is useful. For the products of
Applications (1), $b=0$ already on the current and bilinear
lists of that identity. Thus $\mathfrak d u=0$ there,
including the insertion of the stress produced by the
opposite current. The change can modify individual numbers
in the products while preserving that equality. In Pair (1)
the field coefficient $a$, the two improvements with
coefficients $\pm1/2$ and $\varsigma/4$, and the two chosen
derivative coefficients $c,c'$ are unchanged. Here $\varsigma$
is the orientation sign and $a$ the physical mixed bracket
coefficient of Pair. In particular their invariant sum
in Pair (2) and the unit coefficient in (3) persist.
In a further admissible change one transports the entire
identity by Null operators (12), including its numerical part.

All repeated removals on the full space use this same
conjugation. For example with two variation profiles already
marked by the appropriate parity parameters one obtains
$$
  [e^{-u}\mathfrak D_1e^u,e^{-u}\mathfrak D_2e^u]
                = e^{-u}[\mathfrak D_1,\mathfrak D_2]e^u ,
  \qquad \mathfrak D_i=\mathfrak d_i-b_i .
$$
Both derivations differentiate all earlier coefficients.
This gives the transformed consistency conditions of Null
operators (9)–(11). If an intermediate field is outside
the bound of §1, (6) applies to the new list. No vanishing
at such an intermediate stage has been assumed.

## 4. Where this estimate stops

A strict drop cannot simply be ignored by projecting to the
input degree again. For example, consider the allowed degrees
$\Delta_1=9/2$, $\Delta_2=3$, $s=1/2$, $A=\{1\}$,
$\Delta=3$, $k=0$. Then $h=4$, $w_B=2$, $\ell=2$.
An output Taylor term $(p_2\cdot p_2)^2$ survives on the
right of (6) and is forbidden as a numerical change on $B$.
This tests the polynomial operation. It makes no assertion
that this particular contact occurs in the theory. In general
only the finite band of orders in (6) can contribute. It
remains to solve the common admissible change equations
there or rule out the relevant strict drops. Neither an
oversubtraction on $B$ nor a deletion of its higher Taylor
coefficients is used.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
