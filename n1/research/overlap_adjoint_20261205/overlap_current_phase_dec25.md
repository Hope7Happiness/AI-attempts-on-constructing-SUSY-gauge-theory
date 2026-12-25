# Flat contractions and the phase of the conserved current

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D11, E09 and E11.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **d7cf324047b85db9c37831631411c7768e73408c** after #852 and #851.
Use the revised #852 commit **2f63c14c88254997e97038ed537e15289ce4fba0**,
[short distance (1)–(24)](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
The source numbers, label order and units are those of that note.
The first three sections specify the use of its comparison on the actual
finite lattices. The last two give an additional conclusion for each
chirality on its one fixed sequence of limits. We use the same inputs
from the November construction.

## 1. Which two letters contract in (16)

In the flat step of §4 keep the signed formal exterior coordinates
of [rotation §4](overlap_occupied_rotation_dec24.md),
blob **9b74dea22bc3b6cf0aa8807c834afbf127780494**.
A particle with argument $x$ and a hole with argument $y$ are evaluated
as $a^\dagger((1-P)x)$ and $a(Py)$ with $P=P_M$ of bands (3).
Their arguments may have **all** spin components. At the stencil
use the plus and minus components and the plus rotation of
[words (1)–(3)](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
Always distinguish an insertion already in this exterior algebra from
a new raw insertion on the left of the ket.

For nonzero momentum let $X_M$ be the graph of the occupied space
over plus spin in bands (3). In the splitting into plus and minus spin,
the normalized empty-bra readings of **raw** and **projected** letters
in that order of operators are respectively
$$
\begin{aligned}
 \frac{\langle\Omega_+,a^\dagger(x)a(y)\Psi_P\rangle}
      {\langle\Omega_+,\Psi_P\rangle}
   &= y^\dagger\begin{pmatrix}1&0\\ X_M&0\end{pmatrix}x,\\
 \frac{\langle\Omega_+,a^\dagger((1-P)x)a(Py)\Psi_P\rangle}
      {\langle\Omega_+,\Psi_P\rangle}
   &= y^\dagger\left(\begin{pmatrix}1&0\\ X_M&0\end{pmatrix}-P\right)x .
\end{aligned}                                                        \tag{1}
$$
Indeed in the minor with one column replaced, use the spanning columns
$\binom{1}{X_M}$ instead of the orthonormal columns. The change of
determinant cancels. The plus bra reads the identity on the remaining
columns and the plus component of $x$ on the replaced one. This proves
the first line. The displayed block matrix has range $\operatorname{ran}P$
and is the identity there. Left multiplication by $P$ and right
multiplication by $1-P$ give the second line. Reversal uses the
anticommutator, zero in the second line. At equal types both readings
are zero. Replacing several columns gives the minors of the same
matrix, hence the ordered Wick rule. This computation is on the
flat comparison band only. At the zero momentum omitted on the cover
use the locally integrable kernel. No division on a gauge configuration
of the interacting law has occurred.

For clarity, use the **second** line for the state in (16) on formal
letters. In [rectangular (6)–(7)](overlap_occupied_determinant_dec24.md),
blob **99ccc444c8cc938df7160bc6f07061d8c77ef898**,
the fine contraction is then $y^\dagger(M-P)x$, since at zero
displacement $M$ has the same range and restriction. The open ends
are unchanged since $E_h$ has range in $\operatorname{ran}P$ and $E_p$
in $\ker P$. With $H$ the coarse occupied band, the exact pair identity is
$$
 \begin{pmatrix}1&0\\ X&0\end{pmatrix}-P
  = M-P+
    E_h\left(\begin{pmatrix}1&0\\ X'&0\end{pmatrix}-H\right)E_p^\dagger .
                                                                    \tag{2}
$$
In (2) $M$ is the matrix of rectangular (6), and $X,X'$ are
the direct sum over fine aliases and the coarse graph of ends (1).
To obtain (2), pair the output of rectangular (7) with the plus bra,
use chain (2) on the word and the empty word, and cancel the common
flat scalar. For a raw first insertion omit $-P$ on both sides.
Use the same operation on every pair of a word. The unused letters
have their inherited order. This proves (16) for the two possible
starts, with the respective first-step rule. Simply inserting the
raw two-letter expectation at every stage of a projected recursion
would fail (2).

The difference from the raw graph on a plus creation and minus
removal is the smooth block $-P_{-+}$. By bands §2 its position
kernel, including any fixed finite differences, has exponential
decay uniform in the width. The other additional blocks in (1)
are smooth too. The pole used in (20) is unchanged. More explicitly,
the principal alias of bands (2) has leading vector
$2M\theta_M p/|p|^2$. The smooth column has $j=4,\theta_M=1/M$.
The measured box has $j=1,\theta_M=2/(M+1)$, giving the different
multiplier $4M/(M+1)$ for $M>1$.

In (4), (7), (13), (16) and (19) read the spin indices with
the same order convention as in
[connected §1](overlap_division_connected_dec24.md) and
[current (1)–(3)](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**.
For $b_I$ odd labels in $I$, moving their variables to the left
of the ordered single factors gives $(-1)^{b_I(b_I-1)/2}$.
The physical conversion of the resulting coefficient is
$\mathrm i^{b_I}(-1)^{b_I(b_I-1)/2}=\mathrm i^{b_I\bmod 2}$.
The explicit ordered even stencils retain their assigned coefficients.
In particular, for two odd currents the scalar coefficient has
the minus from moving one variable and no further sign.
Keeping variables on the right throughout (13) reverses this placement
on an odd block, with no change on a scalar. A permutation of blocks
contributes exactly the sign of the odd labels moved past one another.
Contractions of the spin columns include the plus rotation in words (1).
For the raw centered pair in **source** order this is
$(D^{-1}-1)C^{-1}$ in bare units by words §2. In **field** order
the pair of odd singles has the opposite sign. In particular the
factor $C^{-1}$ converting a graph to two spin indices and the order
sign cannot both be omitted when testing the flux.

## 2. Which covariance is compared in (14a)

Use [integration §2](overlap_spin_gaussian_dec25.md),
blob **212e71e34a99046ca939b7b14b8947b2d1f4d4d5**.
Keep one no-hole row selection, with the same cell trees in every
overlap. At identity let $A,C$ denote its Gram precision and window
covariance and let $E=AC-1$. The derivative and row estimates used
here are precisely Lemmas 10.5–10.6 quoted there.
For a list $I$ of read coordinates the covariance at scale one is
$C[I,I]$. In particular
$$
 C[I,I]-A^{-1}[I,I]=(A^{-1}E)[I,I],\qquad
 \bar a+A^{-1}j=A^{-1}(A\bar a+j).                                   \tag{3}
$$
One first keeps all crossing Gram rows. Inverting $A[I,I]$ in place
of taking this marginal would impose a boundary condition on the
unlisted coordinates.

In the no-hole flat square the Hessian before cutting its rows
is the fixed-output Hessian in window step (2). For a row truncated
to a guard, the omitted part has both absolute matrix sums at most
$C_Le^{-c_L b_s}$ at a reduced exponential rate by the row bounds
of stationary §3 and the guarded comparison in linear §§3–4.
For the Gram product with the row this follows by differencing its
two factors separately. A product of exponentially summable
matrices has the product bound at the common smaller rate by the
triangle inequality for distance. Thus (3), and for a changed
precision the identity
$A^{-1}-A_{\rm id}(0)^{-1}=A^{-1}(A_{\rm id}(0)-A)A_{\rm id}(0)^{-1}$,
give the stated error for the marginal at identity. The gapped
inverse has exponential rows also for nonconstant choices of the
cell trees. Equivalently conjugate the precision by the exponential
of a small multiple of distance from any one coordinate. Its change
in operator norm is smaller than half the gap by the exponential
Gram bounds. Invert by a convergent geometric series, then reduce
the rate to sum over the second coordinate.
The mean residual in (3) has the extra factor $t_{s+1}$ before
passing to the scaled chart. The linear response of the affine
center at identity is stationary as in mixed §1. The factor
$\beta_{s+1}^{-1}$ on the actual covariance is accounted for before
changing to $\beta_q$.

On a connected list of the indicated short reads use one axial
frame on the enlarged good set. The normalized derivatives of
positive order of the window covariance cost $p_qt_q$ there.
For its value difference use the local comparison with the
identity germ, retaining every read in its guard. The axial links
and their required variations cost at most a polynomial in
$1+b_s$ times $t_s$ in the unscaled chart. The smooth local row
extensions on this chart and (10.20) give the same $p_qt_q$
bound by integration of the first variation. This comparison
uses the germ before the indicator, as in linear §§3–4. For
nonintersecting windows the corresponding covariance entry is
zero and the full cross row is estimated by distance. This also
treats two nonadjacent occurrences of a connected list.

For arbitrary cellwise forests the proof of (14c) takes place on
the uncut torus at fixed $B$. On every new tree set the site
potential to zero at the root and integrate $-u$ recursively
along its oriented edges. Applying the reverse procedure returns
$u$ by uniqueness on the first tree. The Jacobian cancels
between the numerator and denominator in every conditional moment.
The predictor used here is the common minimizing one. Its
root-fixed gradient identity says nothing about replacing its
transverse paths arbitrarily. One can therefore use a constant
forest for the full **curl** law after (3). On it the periodized
kernel is the sum over translates by uniqueness of the gapped
inverse. This order of operations avoids imposing a Fourier cut
on a nonperiodic choice of trees.

## 3. Short representatives on finite tori

For (12c) the axial coordinates on an infinite lift and those
on a finite torus must be distinguished. Winding translates may
represent the same formal coordinate on the torus. Here is a
precise way of using (12c)–(19) without inverting that identification.

Keep (13) and (16) on the whole cover, with **no** cutoff.
In a summand of a model coefficient record also the projected
sites of all its original labels. Write $D$ for the largest
distance of these sites from its assigned root, and give it the
additional factor $e^{\kappa D}$ in (12a) before collecting terms.
One may use absolute sums over these histories. This refinement
costs a bounded factor at birth. It has (13a) at a sufficiently
small fixed $\kappa$ as follows.

For one connected chain let $d$ run over the lengths of its
contraction and open rows, including the stationary rows, in
output units. For each input form count the two distances of
its slots from its own root, as well as $D$. A slot replaced
by the strip (12b) stays within its original distance plus a
fixed constant. A path from the chosen root to an endpoint or
a projected label traverses each vertex at most once, using a
simple path also for a cycle. Thus the **sum** of the two
outgoing slot distances and the new largest label distance is
bounded by
$$
 C_k+\frac{6}{L}\sum_{\substack{j\\\mathrm{input\ forms}}}
                (D_j+|\xi_j|+|\xi'_j|)
       +3\sum_{\substack{\mathrm{attached\ rows}}}d .                \tag{4}
$$
The estimate uses coordinate distances in cell units, allowing
a bounded rounding cost per vertex. For a scalar only the label
bound is needed. To read a lifted curl at a different axial
root, insert the coarse axial potential on the links of the
stationary row. Adding a gradient there has zero effect on the
full lifted curl by rooted covariance and uniqueness of the
minimizer. Keep the two fixed strip sums at the next evaluation.
All factors from the strips are polynomial in the two distances.

Use the large $L$ of the step estimates, $6/L<1$, and
$3\kappa<\kappa_0$ in (14a). A fixed fraction of each input
weight and a fixed positive exponential rate in each row
remain after (4) and the strip factors. Sum the rows absolutely
at the smaller rate. The sums over roots of the input
coefficients already include every choice of their sites.
For a closed chain keep any last edge bounded by its row sum.
This gives (13a) with the extra factor and no volume multiplier.
For a kernel joining two previously disjoint enlarged windows
one row must span at least $c_L b_s$, unless an input displacement
or an attached length already exceeds a fixed fraction of
$b_s$. In either case the spare rate gives the exponential
in (14b), also when one sums over all the formerly disconnected
groups. The same proof works for a cut in connected length with
nearby endpoints. The number of contractions is bounded at each
fixed number $k$ of labels.

On the actual lattice covariantize only the terms with
$D+|\xi|+|\xi'|\le c b_s$, for a small fixed $c>0$.
For the comparison at a step one can first restrict the sum
of *all* input distances in (4) and the attached lengths to
$c_{L,k} b_s$ with $c_{L,k}$ smaller still. The discarded flat
terms cost $C_{L,k} e^{-c'_{L,k} b_s}$ times the product of
the strengthened input norms by the spare rates just proved.
This handles sites outside the common lift of the
compact profiles. In the $3K$ steps their distance to a different
period exceeds any fixed multiple of $b_q$ for large $q$, since
$d/a_{q-K}\ge 3/a_{q-K}$. Move the cuts together with their spin
signs. For actual inputs above this inner cut, the coefficient
tail times the rough bound of connected (2)–(3) suffices. For
the actual kernel tails use the connected-length estimates of
[regions §§2–3](overlap_occupied_regions_dec24.md),
blob **12b8fbc35cb90ba60fa0fa61975948fdc33c61af**,
and (3). For the gauge fluctuation, take the Gaussian moments
of the polynomials with their actual profiles before removing
the profiles. A profile deficit on the retained lists costs
$p_qe^{-c_L S_{s+1}^2}$ by inherited §3. The finite number of
partitions in a cumulant pays the same bounds when one
differences its moments. With several tag blocks subtract
the tag-independent full moments in the outer cumulant, as
in §4 of short distance.

After this restriction, the ordinary projected supports,
the incident guards and the axial paths fit one short output
box as in inherited §4. Indeed the previous box radius divided
by $L$ is added to the maximum of the guard radii and the
total path displacement. The union uses the maximum of the individual guard radii.
Choose the common multiple of $b_s$ as in that section, then
$c_{L,k}$ small enough and $q$ large enough for the bounded
rounding errors. This keeps the cover below $m_L$ with $L$
chosen before $k$. Care is needed here for scalar extractions.
On this box first collect terms with the same anchor and
tensor, retaining the projected labels. For a change of test
from $X$ to a containing box $B$ keep
$$
 \chi_X f=\chi_B f+(\chi_X-\chi_B)f,\qquad
 \chi_B f=f(1)+\chi_B(f-f(1))-(1-\chi_B)f(1)
$$
in the zero-slot case. The second formula is
[local §2](overlap_division_local_dec24.md). Both differences use
the assigned flags and the full tests. The marked-radius argument
of components §5 and local §2 pays them with the compulsory flag
gain, before removing the radii. In fact one may take all marked
radii inversely proportional to a sufficiently large polynomial
in $1+b_q+S_q$ after scaling each incoming array to norm one.
The number of marks is fixed. This leaves the full hit small
at the mask change and costs only $p_q$ on undoing the scaling.
No derivative falls on a mask. Terms already above the cut
keep their actual extraction and masks in the error.

On the common box the ordinary link jets at identity in the
axial slice recover the sum of the retained coefficients. Use
the two-slot value, one-slot first differential or zero-slot
second Taylor coefficient, respectively. Test non-tree links
independently, with increments of size $t_s$. During this
calculation keep the formal slot array before evaluation by
$E_P$. There are at most $C(1+b_s)^8$ ordered pairs of
directions at a root. The two factors of $1+|\xi|$ in
(12c) cost at most $C(1+b_s)^2$. A term outside the box
in the actual array can be tested on these same directions
by extending them by zero, since only the coefficient on the
specified slot pair or link pair is read. For an exceptional
term keep its branch separate. It supplies no regular germ.
In particular this argument uses no inverse of the band projection.

It follows that at $s=q-K$ the weighted polynomial sum in the
proof of (19), now **without** the exponential weight, is bounded
for each $J$ by
$$
 p_q\big(|\widetilde A_s(J)|_1+|R_s(J)|_1\big)
       +p_q e^{-c_{L,k} b_s}|P_s(J)|_{\kappa,1}.                    \tag{5}
$$
Use the strengthened absolute norm of (4) for the last term.
Indeed the discarded tail still has this gain after the polynomial
weights of (12c). The same bound covers the jets of the omitted
terms on the constant and linear readings of (17). Only the
retained coefficients are recovered from the finite torus.
On the full lift the equality of the axial coefficients holds
without this qualification.

To see the total loss explicitly, expand (13a) and (14) down the
partition trees. There are at most $k$ nonempty blocks at each
of $3K$ levels. Their choices and all polynomial factors cost
$p_q^{C_kK}$. An error term has one marked remainder at the
start or a step with a loss bounded by
$p_q(t_q+e^{-c_{L,k}b_q}+e^{-c_L S_q^2})$. Take
$0<u<u_1<1$ in §6, so $K=\lceil(\log x_q)^{u_1}\rceil$.
Then
$$
   K\log p_q=o(\log x_q),\qquad
   p_q^{C_kK}e^{-c_{L,k} b_q}\le x_q^{-1},\qquad
   p_q^{C_kK}t_q\le x_q^{-1/4}
$$
for large $q$. Including the $L^{CK}$ at the initial stencils
changes only $C_k$. This proves the required use of (19) with
the same separated estimate. If the requested exponent in
(5) of short distance is nonpositive, take any positive one
less than one for the estimate.

## 4. A single line in the two-current space

Keep the limiting matrices of short distance §1 and the current in
[the separated identity (18)](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**.
At first use the plus output, with minus input letter in $S,T$ of
(7) there. Work in the two **component** coordinates $u_1,u_2$
of that note, for the whole vector-spinor multiplet.

**Claim.** The subspace of initial vectors $u\in\mathbb C^2$ for
which the divergence of $J^u$ vanishes against every separated
single current is exactly $\mathbb C u_\infty$. It is the same
subspace if one requires all the spectators in the separated
identity.

For a fixed $q$, transport the two current coordinates from
level zero to level $q$ as in short distance (2),(21).
This is an isomorphism. Indeed on the full space it is the product
in [inverse (1)–(2)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
with $L^{-4}$ on each step and the fixed overall factor in (2)
of short distance. The proper signed permutations and charge
restrict it to the $S,T$ space by the multiplicity calculation
of the separated note, Lemma 2. Its inverse at fixed $q$ is
bounded uniformly before both limits. Thus any vector at level
$q$ can be tested by a linear combination of the original currents.

Choose $f,W$ of short distance (22) with
$\langle T_\mu(\partial_\mu f) W\rangle_0\ne0$ on a spin component.
For instance take the reflected divergence test of a nonzero
two-particle amplitude there. A smooth bump in the positive
half has a nonvanishing Laplace–Fourier transform near some
such momenta. Real transverse polarization and nonparallel
momenta give a nonzero amplitude on an open set by (22).
The profiles can be put in the unit ball with a fixed positive
separation by a common free dilation and translation.
Now take the linear functional on the two initial coordinates
$$
      u\longmapsto a_q\,\omega_\infty
          \big(J^u_\mu(\partial_\mu(f^{(q)}))\,W^{(q)}\big),           \tag{6}
$$
where $W^{(q)}$ uses the normalized current at $q$ and the
rescaled test of $W$. Here $a_q\partial_\mu(f^{(q)})=
(\partial_\mu f)^{(q)}$. On the preimage of $T$ this number
multiplied by $\widehat S_q^2 h^2$ tends to the nonzero free
value by short distance (5). Thus **one fixed sufficiently
large** $q$ gives a nonzero functional on $\mathbb C^2$.
Its kernel has dimension one. The intersection of all the
separated kernels is contained in this one and contains
$u_\infty$ by the separated identity. The two inclusions
prove the claim for both lists of spectators.

## 5. The limit of the phase in (24)

The phase depends on the choice of the input vector.
The following conclusion uses the real structure of the
fitted transfer in addition to (21).

Use [lifts §1](overlap_occupied_lifts_dec24.md),
blob **fe1f110e8e3131c4253062172201c54d73afc2d4**,
and [the four seams §§1–3](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
The antiunitary $u\mapsto J_{\rm spin}\bar u$ on the one-particle
space has the exterior lift acting on each factor and fixing
the empty wedge. In the donor basis $J_{\rm spin}$ is real
skew, has square $-1$, commutes with chirality, and
$\gamma_\mu J_{\rm spin}=J_{\rm spin}\bar\gamma_\mu$ by
rotation §1. Hence the two operator columns $a^\dagger,a$
both transform by $J_{\rm spin}^T=-J_{\rm spin}$, with scalar
coefficients conjugated. The plus rotation of words (1)
commutes with this operation, so $X$ transforms by
$-J_{\rm spin}$ too. The clover components are real and
$\bar\gamma_\mu J_{\rm spin}=J_{\rm spin}\gamma_\mu$.
Consequently the images of the two columns are
$$
         S_\mu\longmapsto-J_{\rm spin} S_\mu,\qquad
         T_\mu\longmapsto-J_{\rm spin} T_\mu .                      \tag{7}
$$
The columns with the factor $\mathrm i$ of field order both
have the opposite sign in (7).

The paired bras and kets are fixed. The real fitted wave,
the real adjoint transports, the ordered contractions and
the summed kernel representatives commute with this lift by
lifts §1. The assignments, real tests and tree laws are the
same in both calculations. Differentiation on real link
directions and extraction at identity commute as well.
In particular the one-mark reading on the constant projected
spin test and the radial curvature intertwines (7).
Applying this to the two bare columns and then to $B_s^o$
of inverse (1) shows that the two-coordinate matrix $M_s$
on this channel satisfies $\bar M_s=M_s$. In detail the
left and right actions in the spin index are the same
invertible $-J_{\rm spin}$, while the two mixing coordinates
are untouched in (7). Cancel the spin matrix. Right
multiplication by $M_s^{-1}$ gives the induction for $U_s^o$.
Every finite product and its fixed-level limit therefore
act by real matrices on these coordinates.

For the separated two-current tests, conjugating the physical
value applies (7) to both currents and conjugates both
profiles. The two order phases give a real product, and the
spin maps on both arguments are invertible. Thus if every
separated test vanishes for $u$, it also vanishes for $\bar u$.
This passes to the same limits, since the family already
contains all spin components and conjugated tests.
The one-dimensional kernel in §4 is invariant under
conjugation. A real or imaginary part of $u_\infty$ is
therefore a nonzero real vector spanning it. It follows
that $u_\infty$ is a fixed complex number of modulus one
times a real unit vector. The same number multiplies a
real unit vector in (21) at **every** $q$, since $\Lambda_q>0$.

For adjacent scales use [powers (2)](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**.
On the two coordinates the update before positive normalization
is $L^{-4}M_q^{-1}$. Multiplication by $L^{1/2}$ gives
$(L^{7/2}M_q)^{-1}$, which tends to the identity. In particular
the difference of successive normalized unit vectors tends
to zero. For a unit vector and a matrix within $1/4$ of
the identity, the displacement after normalization is at most
twice that matrix error, by the reverse triangle inequality.
Since $|\sigma_q|\to1$ and the first component is real
after removing the fixed phase, it cannot switch signs for
large $q$. Write $\sigma_\infty$ for its limit including the
original phase. For all sufficiently large $q$,
$$
 |\sigma_\infty|=1,\qquad
 |\sigma_q-\sigma_\infty|=1-|\sigma_q|
     =\frac{|\tau_q|^2}{1+|\sigma_q|}.                               \tag{8}
$$
Exchange chiralities throughout for the second channel.
Each has its own initial vector. In particular (24) yields
$$
 \lim_{q\to\infty}\widehat S_q^{\,2}h^4\,\delta_q(B,g;W)
     =-\sigma_\infty\,\langle(\mathsf QB)(g)W\rangle_0 .               \tag{9}
$$
There is no further subsequence in $q$ and no change to
$\Lambda_q$, the operator normalization or the current chosen
at level zero. Changing that input vector by a phase changes
the answer by the same phase.

This identifies the line and a limit in the stated separated
tests. It leaves the absolute physical charge normalization,
general coincident products, an interacting four-space witness
and the mass gap open. No grade change is requested.
