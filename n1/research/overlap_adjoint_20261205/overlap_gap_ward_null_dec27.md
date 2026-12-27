# Independent null directions at each excess of two units

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root.
Input main **61a858571f31eff36f876d250264167745fda9b1**.
Use [Subtraction (1)–(6)](overlap_gap_ward_subtraction_dec27.md)
at **fd01879fabddf04552fd6bc2f9adb445b3e593c2** with its hypotheses.
Keep the selected massless adjoint Majorana half-overlap, four
antiperiodic spin directions, periodic SU(2) gauge links, trivial
imposed center, zero angle and all saturations in the original
normalization. Keep the cutoff-first and selected-period limits,
almost-every-coupling and zero-energy selections and November
inputs. No auxiliary measure is introduced.

* [Fields, Lemmas 1–2](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Derivatives (2)–(8)](overlap_schedule_derivatives_dec26.md)
  **fbdcb76d2c635202ced943ba9b9ca62f88abf29e**.
* [Short §§1–2, Theorems 1, 5](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Equations (1), Theorem 1, (15a–b)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Symmetry §§1, 8](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Reflection (13) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Charge, Lemmas 2–4](overlap_schedule_charge_equivariance_dec27.md)
  **774f7d196de902755b396a1c8f978bb5ead849b0**.
* [Null operators (1)–(12)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders §§1–3](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.

## 1. A rank statement before taking the equation quotient

Use the independent polynomial columns $V_w$ of weight $w$ in
Short §1, with zero space below the first weight of either
parity. The constant is separate. All columns use their original
global centering. In $\mathcal V_w$, the labels through total
weight $w$ with their test derivatives, let $\pi_w$ read just
the undifferentiated column at weight $w$. Let $\mathcal N_w$
be the subspace with vanishing separated centered insertions.

**Lemma.** There is a linear map of $V_{w-2}$ into $\mathcal N_w$
injective even after applying $\pi_w$. It may be chosen to
intertwine the lifted proper signed axes, antilinear reflection
and charge modulo four, with all indices on the test derivatives
transformed too.

**Proof.** In free coordinates use the Euclidean Laplacian on
the polynomial, with the commuting free total derivatives
$\partial^0_\mu$ of Equations (15a). Write $\Delta^0$ for
this Laplacian, $\Delta$ for that on the test. For
$v\in V_{w-2}$ take the following free null vector on $f$,
in the coordinates of Equations (1),
$$
           \Phi(\Delta^0 v;f)-\Phi(v;\Delta f).                    \tag{1}
$$
The sign follows from two integrations by parts. The first
column of (1) is $\pi_w$ of this vector. Multiplication by the
nonzero quadratic polynomial giving the Laplacian is injective
on the free polynomial labels. Indeed apply Derivatives §§2–3
to the linearized jets before imposing the equations. The
graded module there has zero positive Koszul homology and the
same least-weight argument in §3 makes it free over the four
derivatives. Equivalently, use (15a) to span by all free total
derivatives of the complements of Derivatives (2). At each
weight their number is exactly $\dim V_w$ by (2), so they
are independent. This proves injectivity, including on
polynomials which **after** imposing the free equations
would be zero. Map (1) respects the signed axes and reflection.

At fixed $w$ and interior level $q$, let $I_q$ be the
invertible comparison of Symmetry Theorem 3, converting to
the individual field references at the end. Thus
$\mathcal N_q$ of Equations (15) there is $I_q^{-1}\mathcal N_w$.
It converges as a subspace to $\mathcal N^0$ at this weight.
To avoid confusing the level and weight indices, write the
former space in full below. On $\mathcal V_w$ take an inner
product invariant under signed axes and antilinear reflection.
Project the vector (1) orthogonally onto $I_q^{-1}\mathcal N_w$.
The result tends to (1), so its $\pi_w$ is still injective on
$V_{w-2}$ for each sufficiently large interior $q$. This is
openness of full column rank in a single finite matrix.

By Short (3), (4), (8) and Symmetry §1 the map $I_q$ preserves
$\ker\pi_w$. Lower weight and positive profile order cannot
produce the undifferentiated column of top weight. Its induced
map on the quotient is invertible by finite dimensionality.
The same facts hold for the reference changes. By Short
Theorem 5 and the proof of Symmetry (17), $E_q$ commutes with
the signed axes and the antilinear reflections, as do the
column transports by Reflection §5. Thus applying $I_q$
after the projection gives a signed-axis and reflection
equivariant injection into $\mathcal N_w$ with injective
$\pi_w$. This step uses one sufficiently large **fixed** $q$
at each weight, with no lower bound required on its singular
values as $q$ varies.

For the charge assertion it suffices first to work at the
top. At any weight $w$ the character of a column under the
lift of inversion is the charge character times
$\mathrm i^{2w}$ by Charge Lemma 3. This factor is identical
at $w$ and $w-2$. Therefore the map **after** $\pi_w$
intertwines charge. The original $\mathcal N_w$ is invariant
under charge by Charge §4 applied to separated words, and
$\pi_w$ is equivariant. Average the map into $\mathcal N_w$
over charge by conjugation. This preserves its entire
$\pi_w$ and all signed symmetries since those normalize the
charge group. This argument needs no charge action on an
individual projected spin reading. It proves the lemma.

## 2. Source coordinates

Choose one injection of §1 at each weight. In $V_w$ take
the invariant orthogonal complement $B_w$ to its projected
image. Thus $B_w=V_w$ below weight five. In particular
neither current, the symmetric stress, nor any of their
constituents through top four requires a change of coordinates.

For $v\in B_b$ use $v[0]=v$. Recursively the map
$$
   \bigoplus_{\substack{j\ge0\\\mathrm{weight\ levels}}} B_{w-2j}
       \longrightarrow V_w,\qquad
   (v_j)_j\longmapsto
       v_0+\sum_{\substack{j>0\\\mathrm{weight\ levels}}}
                      \pi_w n_j(v_j)                               \tag{2}
$$
is an isomorphism. Here $n_j(v)$ at weight $w=b+2j$ is
the image by the injection of §1 of the vector of $V_{w-2}$
given by (2) at $w-2$ on just $v$ at level $j-1$.
Indeed the sum over positive $j$ covers exactly the chosen
image at $w$, by the isomorphism at $w-2$. Now put
$$
            v[j]=v+n_j(v)\quad (j>0),\qquad
            \text{assigned top of }v[j]= b+2j .                   \tag{3}
$$
This is notation for fixed linear combinations of existing
columns on the given test and its derivatives. No new
physical field or source is adjoined.

Both families $v,n_j(v)$ and $v[j]$ for all $j\ge0$,
with the first family using only $j>0$ for $n_j$, are
invertible changes of the original independent test
coordinates. In fact first invert (2) on the highest
undifferentiated columns. The remainder involves only
columns of strictly smaller weight on derivatives of the
tests. Repeat there, commuting each polynomial in test
derivatives with the expansions on that position. Every
replacement of a column of weight $w$ by one of weight $w'$
costs at most $w-w'$ test derivatives. This proves the
same bound for the inverse. In particular no inverse
Laplacian or differentiated delta of inadmissible degree
occurs. The changes preserve parity, charge, the two signed
symmetries and compact supports. A finite local change
tangent to the identity in these coordinates is therefore
admissible in the original coordinates if its weights obey
Null operators (12).

The indices in (3) do not enumerate several independent
external fits to a declared derivative. In the prescription
of Derivatives (8) each such derivative is first moved to
its own test. The independent columns of Short §1 remain
available inside the contacts. On the physical sublist
one uses the same inclusion through (8) at every arity.
It would in general be false to replace $v[j]$ by $v$
inside the original products. We next compute a change
on **all** their coefficients.

## 3. Removing the selected null columns before subtraction

Let $x$ be a source in the $B_b$ directions and $y$ a source
in the $n_j$ directions of (2). When written as an original
source, $y$ already includes the differentiations in these
null vectors. Use the even marked convention of Null operators.
Write $Z$ for the original functional there, allowing an initial
fixed admissible change as in Subtraction §1. Denote by $X_y$
and $b_y$ the contact vector and number for the sum of the
marked null insertions $y$. Use the same choices in each
fixed direction and extend linearly. They can be averaged
equivariantly on each finite set of weights. Thus
$$
                 (\partial_y-\partial_{X_y}) Z=b_y Z.              \tag{4}
$$
Here $\partial_y$ is the constant insertion in direction $y$.
Both $X_y$ and $b_y$ have positive degree in the background
source, by centering. Use the same identities beside separated
exteriors throughout.

There is an admissible change tangent to the identity, with
no singleton number, taking $Z$ on $x+y$ to $Z$ on $x$.
To see this, let $\phi_t$ for $0\le t\le1$ be the source solving
$$
        \phi_0=x,\qquad
        \frac{d\phi_t}{dt}=y-X_y[\phi_t],\qquad
        r_t=-\int_0^t b_y[\phi_\tau]\,d\tau .                      \tag{5}
$$
Its linear term is $x+t y$. At source degree $n\ge2$ the
integrand on the right uses only degrees through $n-1$
of $\phi_t$, since $y$ accounts for one position. It is a
polynomial in $t$ of finite local expressions at each list.
All terms obey the local degree bounds. Indeed if a slot of
top $d$ on a list with budget $w_A$ is replaced by a local
term on $C$ of output top $d$ with $k$ derivatives, then
$d+k\le w_C$. The new budget is $w_A-d+w_C$. Distributing
further derivatives by the product rule costs no more than
the number applied before replacement. This argument also
works for numerical outputs and for derivatives on the
inputs of $y$. Thus $\phi_1-(x+y)$ and $r_1$ have degree at
least two and satisfy precisely (12) of Null operators.
Their inverse change is obtained inductively by degree with
the same bounds.

With $W_{\rm ext}$ a fixed exterior, differentiation by (4)
gives
$$
 \begin{aligned}
 \frac{d}{dt}\big(e^{r_t} Z[\phi_t;W_{\rm ext}]\big)
   &=e^{r_t}\big(-b_y+\partial_y-\partial_{X_y}\big)
                        Z[\phi_t;W_{\rm ext}]=0,\\
 e^{r_1} Z[\phi_1;W_{\rm ext}]&=Z[x;W_{\rm ext}].                    \tag{6}
 \end{aligned}
$$
There is no division by an exterior moment in this calculation.
At $y=0$ both changes are trivial. The substitution on
**sources** is invertible even though its action on this
particular functional gives a result independent of $y$.
It is the numerical and nonlinear contact terms in (5) that
make (6) true.

In the coordinates (3) with source profiles $\eta_{v,j}$
in a homogeneous basis, the $x$ in (6) has profile
$\sum_{\substack{j\ge0\\\mathrm{weight\ levels}}}\eta_{v,j}$
on $v$. The $y$ uses the same $\eta_{v,j}$ for $n_j(v)$
at $j>0$. Thus on each ordered list the changed product in
(6) has the product on the underlying $v$'s, without a
factor counting the assignments. For an odd label use
distinct left parameters as in Subtraction before extracting
the graded sign. This proves the assertion also for joint
tests by finite order and tensor expansion. Since (5) uses
only the given null identities, it works simultaneously
in the good sectors of [Sector identities (1)–(4)](overlap_diagonal_density_charges_dec26.md)
**f0725bfdee9839073c1b6a4699f8b62d2b297e58**.
The sector means of a base field need not vanish.

## 4. Ward identities on the base variables

Conjugate the local current and stress operators by (5)
as in Null operators (12). At $y=0$ drop the components
of the output in the $n_j$ directions. This is legitimate
**after** (6), since differentiation there in a pure $y$
direction gives zero. The distinguished insertion on the
left is unchanged, of top at most four before taking its
profile derivative. Thus on $Z[x;W_{\rm ext}]$ we have a
fixed system of the form
$$
      (\partial_\xi-\partial_X)Z[x;W_{\rm ext}]
                       =b\,Z[x;W_{\rm ext}] .                       \tag{7}
$$
Here $\xi$ is the current or symmetric stress on the positive
profile derivative, with all components as in Subtraction.
Both $X$ and $b$ are local in the incoming profiles, including
the variation profile. To specify them completely, for
$\Phi=\phi_1$ solve
$$
    d\Phi\,D'=(\xi-X_{\rm old})\circ\Phi,\qquad
    b'=b_{\rm old}\circ\Phi+\partial_{D'}r_1 .
$$
Then $\xi-X$ is the $x$ component of $D'$ at $y=0$, and
$b$ is $b'$ there. The sign of the second term is fixed by
differentiating $e^{r_1}Z[\Phi]$. This is also a finite
algorithm on any inputs. Parity, the two signed symmetries
and charge are retained. In particular, for a field output
of top $\Delta$ carrying $k$ derivatives on a nonempty
incident list $A$ of base weights $\Delta_i$,
$$
 w_A=4+\sum_{\substack{i\in A\\\mathrm{positions}}}(\Delta_i-4),
 \qquad
     w_A+s-\Delta-k\in2\mathbb Z_{\ge0}.                            \tag{8}
$$
Here $s=1/2$ or $1$ as in Subtraction, whose proof of
(1)–(2) applies directly. A number has order at most
$w_A+s$. This also follows by triangular substitution
in the displayed equation for $D'$. These conclusions do
not assume a homogeneous splitting of the physical
supersymmetry representation.

For stress, retain Subtraction (3) before making the changes.
Conjugating its constant-profile simultaneous translation
commutes with the local changes by translation covariance,
and integration of a total derivative of a number gives
zero. Thus the constant-profile field action is still the
orbital derivative, with coefficient one, and the extra
terms have derivatives of the variation profile. In the
original representative computation this is seen directly
by commuting the orbital derivative through each replacement
in (5). The differentiated test in a changed block containing
the distinguished current already carries a derivative of
that profile. At most four on all incident fields, (8)
therefore has difference zero in the field terms of both
operators. Their outputs before any residual test derivatives
have top at most $9/2$ for a supercurrent and four for stress.
None then uses a selected null coordinate. In particular
the field coefficients in Subtraction §3 at these weights
are unaffected. Formula (7) has kept the numbers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
