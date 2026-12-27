# Ordered microscopic variations of the weighted density at every current multiplicity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root.
Input main **4389351951c3d0d7d885a6ddcad02f286ae80fcb**.

Use [Measured (1)–(8)](overlap_gap_ward_measured_dec27.md)
**c764b5046916274e977075e67ae988b315510e36**
and [Lift (1)–(7)](overlap_gap_ward_lift_dec27.md)
**2bfc7e92992d2c84b69b37cf0fcae96265a36942**
with their November and selection hypotheses, in particular
the almost-every-coupling and zero-energy choices. Use zero
angle, mass zero, one adjoint Majorana half-overlap, periodic
SU(2) gauge links, four antiperiodic spin axes, trivial center
background, the original collar, positive Berezin exponent
and one vacuum normalization on the total functional.
Take the cutoff limit at fixed physical period before the
selected period limit.

* [Ward (4), (11), (13)–(20)](ward20_current_and_defect.md)
  **b329e53892664337843c780a5750c964309e57af**.
* [Original Ward (1)–(3), §§1–3](overlap_original_current_ward_dec27.md)
  **5ebe06f7204ec638758fd011d6a364b08e2ecc68**.
* [Matrix (1)–(3)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Prescription (1)–(6)](overlap_original_current_prescription_dec27.md)
  **ead8c229f462735691838a261f357c34e3747886**.
* [Events (1)–(6)](overlap_original_current_events_dec27.md)
  **066f39f36f9cdcb43d754ad9b3caa4b87225b948**.
* [Batches (1)–(3)](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Incidence (1)–(6)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Axial (1)–(4)](overlap_schedule_axial_anomaly_dec27.md)
  **d517f1289ea54951a6948ee0fa24ee3da62a02f3**.

## 1. The transpose on the original integral

At period $d$ and cutoff $N$ let $\rho$ be the smooth supported
original gauge and fermion density of Ward §5 before integration,
including the fermion exponential in the original variables
$\lambda$. Write $\int$ for integration against product Haar
and Berezin with the prescribed orientation. Thus
$\mathcal Z=\int\rho$ is the original vacuum. Work first
without dividing by $\mathcal Z$. Let $O$ be a coefficient of
a restricted list in Original Ward §1. It includes all observed
positions and their shared conditional law. Pull each output
functional back by the ordered Berezin complement there.
This makes $\rho O$ a density on the same original variables
also when the test depends on the gauge history. A bounded
Borel coefficient is sufficient. At any fixed cutoff and stage
the list is finite. Do not move the physical weight into a
conditional denominator.

Mark each divergence $i$ by a distinct odd parameter
$\epsilon_i$ on the left. Use its commuting spinor $\xi_i$,
row test $f_i=\xi_i^T C$ with charge matrix $C$, and the
positive centered physical difference $p_i=\partial^c f_i$.
Use the seam signs on each axis of both spinors in Ward (11).
The link velocity is periodic and the fermion shift has
the original spin signs. Keep both chiralities. With the
coupling $g$, units $h,t_N$, factors $Z_N,r_N$ and clovers
of Original Ward (1)–(3), put
$$
 \begin{aligned}
   S_i &=\epsilon_i Z_N S[p_i],&
   D_i&=\frac{Z_Ng}{ht_N}\epsilon_i Q_{\xi_i},\\
   L_i &=\epsilon_i J_N^{u_N}[p_i],&
   L_i-S_i
     &=\epsilon_i\big((1-r_N)(J_N^{u_N})^\sharp
                              +(J_N^{u_N})^\flat\big)[p_i],\\
   B_i&=\frac{Z_N}{ht_N}\epsilon_i
       \sum_{\substack{o\\\mathrm{lattice\ sites}}}
                        f_i(a_N o)B(o).
 \end{aligned}                                                       \tag{1}
$$
The vector contraction in the brackets uses the Euclidean
metric, $a_N$ is the spacing and $B(o)$ is the whole defect
of Ward (17) at zero mass. The $\flat$ projection is the gamma
trace, $\sharp$ its complement. The equality in (1) is Matrix
(1) in the actual finite polynomial. The constant channel
factor $\kappa$ of Original Ward §3 is restored at **each**
physical position after the calculation. No term in the link
velocity has been rescaled relative to the gluino shift.

The displayed operators have even parity, including their
parameters. For a density or distribution $F$ in the original
variables use
$$
                         \mathcal W_i F=L_i F-D_i F .
$$
The transpose is exact for every smooth even multiplier $a$:
$$
 \begin{aligned}
    \int a\,\mathcal W_i F &=\int(L_i a+D_i a)F,\\
    \mathcal W_i(\rho O)
      &=\big((L_i-S_i)\rho+B_i\rho\big)O-\rho D_iO,\qquad
    B_i\rho=S_i\rho-D_i\rho .
 \end{aligned}                                                       \tag{2}
$$
Indeed Ward (13) gives zero divergence, and (18) with
summation by parts gives $D_i\rho=(S_i-B_i)\rho$.
This uses the negative field divergence against the test
and the **positive** profile derivative in (1). At the
zero collar use the last formula in (2) as a smooth
weighted expression. The derivative in $\rho D_iO$ uses
the transpose on the whole coefficient, including the
conditional law as in Original Ward §1 and Incidence §1.
No separate differentiability of a polar frame at rank loss
or of a joint Borel coefficient is required.

For iterations use the first line of (2) at every step.
In particular $D_j(B_i\rho)$ uses the derivative of
$S_i\rho-D_i\rho$. All iterated derivatives of $\rho$
exist. The support has a neighborhood on which the Hermitian
kernel has the uniform gap of Ward §5. The matrix sign there
is smooth to all orders by a contour integral separating the
two parts of its spectrum, with one additional bounded
resolvent factor per matrix derivative. The smooth compact
collar multiplies this expression before extension by zero.
Every distributional derivative of $\rho O$ is defined by
transposition on smooth tests. Convergence of smooth
approximants in link $L^1$ suffices at fixed stage, since a
fixed string transposes to a smooth bounded polynomial there.
This construction never multiplies two distributional
derivatives.

## 2. Every ordering, including a variation of a variation

For a set $R$ of marked positions let
$$
       \mathcal I_R(a,F)=\int a
               \left(\prod_{\substack{i\in R\\\mathrm{positions}}}
                          L_i\right) F .
$$
Start with $a=1$ and choose any $j\in R$. Write $R'=R\setminus
\{j\}$. The exact rule is
$$
 \boxed{\begin{aligned}
 \mathcal I_R(a,F)
   &=\mathcal I_{R'}(a,\mathcal W_j F)
     -\mathcal I_{R'}(D_j a,F)\\
   &\quad-\sum_{\substack{i\in R'\\\mathrm{positions}}}
          \mathcal I_{R'\setminus\{i\}}(a\,D_j L_i,F),\qquad
     \mathcal I_\varnothing(a,F)=\int a F .
 \end{aligned}}                                                     \tag{3}
$$
In fact substitute $L_j F=\mathcal W_j F+D_j F$ and
transpose the second term. Each derivative obeys the even
product rule in the marked algebra. Every recursive call
has fewer positions and its multiplier is smooth. In
particular
$$
 \begin{aligned}
 \int L_1 L_2 F
   &=\int \mathcal W_1\mathcal W_2 F-\int(D_2L_1)F,\\
 [\mathcal W_1,\mathcal W_2]F
   &=(D_2L_1-D_1L_2)F+[D_1,D_2]F .
 \end{aligned}                                                       \tag{4}
$$
Here the $D_i L_j$ in parentheses are multiplication
operators. The integral of the last commutator vanishes by
zero divergence. Thus reversal of the two variations has
exactly the required difference of current variations.
In (3) a third variation also differentiates the velocity
in any earlier $D_j L_i$ when it strikes that multiplier.

For the two odd rows, write $L_i=\epsilon_i\ell_i$ and
$D_i=\epsilon_i d_i$ with the coefficients of (1). Then
$$
 \begin{aligned}
 L_1L_2&=-\epsilon_1\epsilon_2\ell_1\ell_2,&
 D_2 L_1&=+\epsilon_1\epsilon_2\,d_2\ell_1,\\
 [D_1,D_2]&=-\epsilon_1\epsilon_2(d_1d_2+d_2d_1).
 \end{aligned}                                                       \tag{5}
$$
In particular after conversion to field order the contact
subtracted in the first line of (4) contributes with a
**plus**. The sign for a variation on any further odd row
is obtained by passing its odd derivative through all
preceding odd entries, including fixed parameters, as in
Ward (20). For $p$ odd labels use one overall conversion
$(-1)^{p(p-1)/2}$. Equations (2)–(5) include the derivative
of the full spin transports, backwards links, shared noise
coefficients, gauge responses, forces and point-split cubic
term. The scalar contractions of a completed insertion are
differentiated in exactly the coefficient in which they occur.

The same integration by parts holds after inserting any
index indicator. It is constant locally on a neighborhood
of the support, and multiplying by it there followed by
zero extension introduces no derivative of the indicator.
Equivalently use a smooth extension agreeing with it on
the support, possible by compactness and the kernel gap.
This is Axial Theorem 2 also for the iterates (3). Gauge
pullbacks commute with the marked operators since both
velocities in Ward (11) transform at their original sites.
Translations by lattice steps conjugate them to the same
ones on the translated spinor with the seam signs. These
are identities of the unintegrated changes of variables
and of the transposed equations. They imply neither zero
of a separate action derivative in an index class nor a
continuum limit of each class.

## 3. The collision terms on a full physical word

Use now the original prescription for all finite polynomial
lists and measurements of Prescription §1. The graph and its
joint Borel tests, all coordinates of every finite collection
of fixed positive nested ternary widths with their actual
common births or noiseless alternatives, corrected equations,
and the indicated output and history are allowed. Include
any finite number of stresses and other currents as additional
positions. Higher surviving fields use the retained start
specified there. Use the initial changes of Lift on all
independent columns. By Prescription §§1–2, §4 these are
performed before splitting, with no dependence on the
spectators. Use the common system of pair events in §4 there.

Fix all other labels and marks and write $\mathsf T_N(R)$
for the completed restricted coefficient with the list $R$
of distinguished currents added, pulled back as in §1 before
the original integral. For a sublist $A$ write $L_A$ for
the product of its even marked $L_i$, with $L_\varnothing=1$.
For product tests set
$$
 \begin{aligned}
 C_N(R)&=\sum_{\substack{A\subseteq R\\\mathrm{sublists}}}
                (-1)^{|A|}L_A\,\mathsf T_N(R\setminus A),\\
 \mathsf T_N(R)&=\sum_{\substack{A\subseteq R\\\mathrm{sublists}}}
                          L_A\,C_N(R\setminus A).
 \end{aligned}                                                       \tag{6}
$$
In the second line a fixed nonempty union of omitted positions
has coefficient $(1-1)^{|A_{\rm union}|}=0$ by the two choices
for each omission. The empty union gives coefficient one.
Here $C_N(\varnothing)=\mathsf T_N(\varnothing)$ still
contains the other positions and every measurement. For
one position (6) is Original Ward (2) with both projections
of Matrix (1) included. In particular (6) is finite and
ordered even if two currents use an identical test.

For the support statement expand the first line by the
three steps of Original Ward §2 at each distinguished
position. In the physical product changes or the batches
retain the partition into field and scalar blocks. For a
singleton expand each remaining pair event factor that
meets it as one minus the close bump, using a single
choice for each shared factor. A derivative of that factor
kills the constant choice. Keep the actual incident
conversions for all deleted cross terms, including any
between two distinguished positions, in the marked
Grassmann polynomial. For a distinguished position left a
singleton, with no selected close factor or conversion
touching it, the rest is **exactly** the expansion with
that position omitted. Indeed all earlier identifications
among other positions use their same blocks, and any event
meeting this singleton only acts by the constant in this
term. The other pair events, levels and subsequent replacements
are those of its sublist by Batches and Prescription §4.
The raw singleton is ordinary multiplication by $L_i$.
As in Original Ward §2, if mutual fine contractions were
originally dropped by separation, use ordinary multiplication
in the entire event expansion and retain the resulting
equal-site corrections consistently.

Such a position cancels between its inclusion and omission
in the first line of (6). Hence every distinguished position
in a surviving term of $C_N(R)$ touches a nonsingleton
block, a close factor or an actual incidence. The physical
contacts are on the original diagonals or within the
shrinking distances $C_E a_{q_E}$ of Original Ward §2 for
the event $E$ at level $q_E$, enlarged by at most one
fine spacing per centered difference. This is on the
initial position tests, before replacing any surviving
field by lower-scale clovers. Incidence with a measurement
retains the support of its actual column, which may extend
through a whole fixed cell. The claim does not shrink that
cell.

Combining the second line of (6) and (3) gives the original
ordered identity
$$
 \boxed{\displaystyle
   \int\rho\,\mathsf T_N(R)=
       \sum_{\substack{A\subseteq R\\\mathrm{sublists}}}
              \mathcal I_A(1,\rho\, C_N(R\setminus A)) .}          \tag{7}
$$
Use (3) on **every** term on the right until only empty
lists remain. For example the two-position answer is
$$
 \begin{aligned}
  \int\rho\,\mathsf T_N(\{1,2\})
  =\int\big\{&
     \mathcal W_1\mathcal W_2(\rho C_N(\varnothing))
          -(D_2L_1)\rho C_N(\varnothing)\\
   &+\mathcal W_1(\rho C_N(\{2\}))
        +\mathcal W_2(\rho C_N(\{1\}))
        +\rho C_N(\{1,2\})\big\}.
 \end{aligned}                                                       \tag{8}
$$
This includes the action on both one-position contacts,
the double incident part and the derivative of the earlier
current. It does not square the one-position defect.
Any order in (3) gives (7) at **finite** cutoff. In particular
the difference between two orders, with their prescribed
lower terms, vanishes on the actual integral with every
measured coefficient. A recursive application to a smooth
coefficient gives exactly the ordinary differentiated Ward
identities by (2), including derivatives of the measure.
For bounded tests the distributions in (2)–(3) give the
same result by the fixed-stage limit of §1.

## 4. Convergence of the ordered result

At fixed splitting resolutions divide (7) by $\mathcal Z$.
By Prescription (4), in the total variation norm on the
specified graph and fixed observing history, the comparison
error of the **whole** right side is at most
$$
   C_t a_N^{1/4}+ C M_{s,t-1}^{-1/20}                               \tag{9}
$$
when surviving fields above four use the common retained
level $t$ and the observation is at level $s$. Here
$M_{s,t-1}$ is the scale ratio in Prescription. With no
retained positions use just $C a_N^{1/4}$. This follows
directly from the exact identity with the completed product.
Neither a derivative norm of the Borel array nor a sum of
absolute values of transposed differentiated terms enters
(9). In particular the formula also bounds the total
against an arbitrary output test of norm one.

For a compact smooth joint profile $\Phi$ use each difference
in its own argument before splitting. In a single component
$\partial_\mu^c$ is the average of the ordinary derivative
on a segment of radius $a_N$. For $n=|R|$ such operations
the difference from the product of the ordinary derivatives
has $C^k$ norm at most
$$
                  n\,a_N^2\|\Phi\|_{C^{k+n+2}}/6 .                  \tag{10}
$$
Telescope one difference at a time and use the vanishing
first moment and second moment $a_N^2/3$ of the uniform
average. Allow the corresponding finite component sums.
At fixed cutoff the product formulas extend to the joint
tests by smooth tensor expansion with all other coordinates
left in their order. At each fixed stage use (10) and the
higher-order unit balls of Prescription §4 for the whole
expression, then take the common cutoff choices there.
This works because all constants of fixed-stage comparisons
are allowed to depend on those resolutions.

Remove the inner replacements by Prescription (5) in its
order, then use the sum over event costs in Prescription
(6). All errors tend to zero, also for a further fixed
finite number of variations by including their higher
orders in the same exhaustion. Hence on each physical word
in §3 the right side of (7) divided by $\mathcal Z$, with
the $\kappa$ factors restored, converges to Measured (1)
with those distinguished current insertions on the positive
derivatives. Each $L_i$ has **both** limiting projections
by Matrix (2). In taking the period limit use the local
comparison of Prescription §3. The limit of every ordered
formula is therefore computed by iterating Measured (4)
with its changes on all incident sets, its gauge covariance
and its charge and translation normalizations. With extra
history tests at a coincidence the output is the full
measure of Prescription (1). No supercharge symmetry
conditional on a particular history has been used.

For the larger physical list in Measured §1, the finite
transpose (2)–(5) still applies to its entire original
coefficient. Equations (6)–(7) hold algebraically with
retained products on every sublist. In that version already
the single difference in (6) can contain a change of the
birth level of a current. Its limit as a **completed**
identity follows from Measured (1)–(4). The shrinking support
proof in §3 and the estimate (9) with the original microscopic
clovers are asserted here only on the domain of Prescription
§1. No claim that the change of birth is itself a local
contact on other measurements is made. In neither version
does convergence of (7) prove separate convergence of
$B_i$, $D_iO$, their gauge and gluino parts or higher
unsubtracted derivatives.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
