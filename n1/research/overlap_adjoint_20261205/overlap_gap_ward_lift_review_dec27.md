# Independent review of the all-weight Ward identities

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, E15.2 and E16.2, 27 December 2026 UTC.

**Accept the conditional result on the full independent polynomial
columns** of [Null directions (1)–(8)](overlap_gap_ward_null_dec27.md)
at [2755319272b564887c02b6a963d826a94d8c3add](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/2755319272b564887c02b6a963d826a94d8c3add),
blob **f02861e403875725d3b58c508a34430e15121453**, and
[Lift (1)–(7)](overlap_gap_ward_lift_dec27.md)
at [0f76495909c969453b9789ca34a64aec08613388](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/0f76495909c969453b9789ca34a64aec08613388),
blob **2bfc7e92992d2c84b69b37cf0fcae96265a36942**.
I checked the nine and seven listed input blobs respectively.
The first proof is unchanged at the second pin.

I retain the hypotheses of [Subtraction](overlap_gap_ward_subtraction_dec27.md),
including the selected massless single adjoint Majorana half overlap,
periodic gauge links, spin antiperiodic in four directions, trivial
imposed center, all rank strata and the original normalization.
The zero-angle proof uses the ordered cutoff and period limits,
almost-every-coupling choice with zero vacuum energy, common gap
and cited November inputs.

## The top of the null vector

Use the independent columns of [Short §1](overlap_schedule_short_distance_dec26.md).
Before imposing the field equations, [Equations (15a)](overlap_schedule_field_equations_dec26.md)
spans each weight by free derivatives of the complements.
[Derivatives (2)](overlap_schedule_derivatives_dec26.md) gives
exactly as many of these vectors as the dimension of that weight.
Thus a polynomial in the free total derivatives acts on a direct
sum of free polynomial modules. The Euclidean Laplacian has zero
kernel there. The constant was excluded. Two profile transfers
have positive sign, so the difference in Null directions (1)
is a free null with injective undifferentiated top. Using the
on-shell module instead would lose this argument.

By Equations (15) the orthogonal projections onto
$I_q^{-1}\mathcal N_w$ converge to the projection onto
$\mathcal N^0$. A nonzero maximal column minor after $\pi_w$
stays nonzero at some fixed interior $q$. Short (3), (4), (8)
and [Symmetry §§1, 8](overlap_schedule_symmetry_dec26.md)
show that $I_q$ carries $\ker\pi_w$ into itself. Invertibility
gives equality and an invertible induced top map. The same
reasoning applies to the individual reference levels.

The equivariance of the projected maps uses the invariant
inner product, Short Theorem 5 and [Reflection §5](overlap_schedule_reflection_dec26.md).
For [Charge Lemma 3](overlap_schedule_charge_equivariance_dec27.md)
the scalar relating inversion and charge satisfies
$$
                  \mathrm i^{2w}=\mathrm i^{2(w-2)}.
$$
The projected map already intertwines charge. Averaging the
whole lift over charge preserves its projected map term by term.
This uses invariance of the separated null space, with no
charge condition on a single projected spin reading.

## Source inversion and integration

In Null directions (2) the positive levels map isomorphically
onto the chosen image of $V_{w-2}$. The highest undifferentiated
coefficient is therefore invertible in both families in §2.
After solving there, each lower column of weight $w'$ costs at
most $w-w'$ derivatives. These differences telescope in successive
substitutions. In particular the inverse is polynomial in profile
derivatives on each original column.

In (5) the factor $y$ in each contact accounts for an input
position. The contact also contains a background source. At
degree $n$ only degrees below $n$ of the path are needed.
Replacing the input of top $d$ by the block on $C$ spends
at most $w_C-d$ additional derivatives. Thus the final source
is the identity plus terms of degree at least two, and the
number starts at degree two. This verifies [Null operators
(12)](overlap_schedule_null_operators_dec26.md) in the original
coordinates. The linear coordinate change by itself is used
only to express those terms.

For a fixed exterior the derivative along the path is
$$
 \frac{d}{dt}\big(e^{r_t}Z[\phi_t;W_{\rm ext}]\big)
   =e^{r_t}(-b_y+\partial_y-\partial_{X_y})Z[\phi_t;W_{\rm ext}]
   =0 .
$$
One path suffices even for noncommuting null operators.
No flatness or division by an exterior expectation is needed.
[Sector identities (1)](overlap_diagonal_density_charges_dec26.md)
passes the same compact identities to the sectors, using the
original means throughout.

At $y=0$ the $x$ column of $d\Phi$ is the identity into the
base, with zero null component, and $d_x r_1=0$. Taking the
two components of the equation for $D'$ in Null directions §4,
with subscripts $x,y$ denoting the corresponding projections,
gives at this point
$$
 \begin{aligned}
     D'_y&=-(d_y\Phi_y)^{-1}(X_{\rm old})_y,\\
     D'_x&=\xi-(X_{\rm old})_x-(d_y\Phi_x)D'_y,\\
        b'&=b_{\rm old}+(d_y r_1)D'_y .
 \end{aligned}
$$
Here $d_y\Phi_y$ has identity constant term. The $D'_y$
derivative of the transformed functional vanishes by (6).
Its contributions to the other two coefficients must be taken
first. For input tops through four, the supercurrent outputs
have top at most $9/2$. [Stress jets (1)–(2)](overlap_joint_stress_jets_dec27.md)
leaves the orbital derivative and terms with a profile derivative,
so stress outputs have top at most four. Then $(X_{\rm old})_y$
vanishes on every incident subset and the low field coefficients
are unchanged.

## The lift, Taylor orders and elimination

In $Z^\circ$ each level of $v$ differentiates the same base
profile. Null directions (8) makes the index in Lift (1)
a nonnegative integer. Consequently the projected value of
each field term agrees with the base equation for every source.
The difference from the conjugated operator annihilates
$Z^\circ$ beside every allowed exterior. Its constant insertion
cancels and its scalar term vanishes at zero sources. Both
operators have the original bounds after the polynomial inverse.
Null operators (8) applies with the arbitrary variation profile
as a further source. Equivalently one can first transport the
difference back by (12), apply (8), then transport forward.
This justifies choosing equation terms in addition to making
the finite change of products.

Let $h=w'_I+s$ as in Lift. The current or stress component
on $l$ internal profile derivatives has weight $3+s-l$.
Its undifferentiated list uses order $h-1-l$. For the field
output on $A$, direct substitution gives
$$
 \begin{aligned}
  w'_D+k
     &=\Delta+2j+k+
        \sum_{\substack{i\in I\setminus A\\\mathrm{positions}}}
                        (\Delta_i+2j_i-4)\\
     &=w'_A+s+
        \sum_{\substack{i\in I\setminus A\\\mathrm{positions}}}
                        (\Delta_i+2j_i-4)=h .
 \end{aligned}
$$
Thus both Taylor projections commute with the multipliers
in [Connected §2](overlap_gap_ward_connected_dec27.md),
including negative truncation orders. All numerical terms
already lie within the order $h$. This gives
$\mathfrak d^\circ u=b^\circ$ and Lift (5). Every lower
component in the inverse coordinate expansion reduces the
available Taylor order by at least its extra derivative cost.
There is no oversubtraction on an original low input.

After (3) the derivative in the direction $v[j]-v[0]$ is
$-(\partial_{n_j(v)}u)Z'$. For unraised inputs and a strict
drop $\ell=2j$, eliminating this output contributes
$$
       -P_k(p)\left([W(B)]_{\le w_B+\ell}
                       -[W(B)]_{\le w_B}\right)(Lp)
$$
with $B,L,P_k$ as in Subtraction (6). For the weight-three
pair this includes the fourth degree for $j=1$, although the
unraised pair permits only order two. This recovers the old
obstruction with its sign. The result gives pure Ward derivations
on the independent columns. It does not establish that every
null operator is free of numbers, or that eliminating equations
preserves the vanishing on a fixed reduced list.

## Repeated actions

With the parity parameters the second derivatives in the
commutator cancel. The first derivatives act on all earlier
coefficients. Each incident replacement of a current and
a nonempty set strictly decreases the number of positions.
The sum of numerical terms in a null decomposition of the
commutator vanishes by the operator identity. For a plateau
with empty exterior, [Outer (4)](overlap_full_action_outer_dec26.md)
applies to each term of the finite change. For nested plateaus
the current pair has unchanged field terms, and the Hessian
kills the antisymmetric improvements. [Ward §3](overlap_full_action_ward_dec26.md)
gives the positive mixed coefficient in enclosing order,
while Null operators (28)–(29) gives the minus sign in
source order on the functional. This verifies the scope of (6).
The charge, reflection and unchanged singleton conditions of
[Axial anomaly, Theorem 4(c)](overlap_schedule_axial_anomaly_dec27.md)
are preserved.

I ran **python3 -I -B** with exact integers and SymPy. For
homogeneous degrees zero through twelve the Laplacian matrices
had a unit triangular minor on rows shifted by two in the
fourth variable, covering 1,820 columns. I checked a seven-level
polynomial triangular inverse and a two-null flow with nonzero
commutator. Reversing the sign of the scalar correction failed
the latter check. For 28,120 doubled-weight cases satisfying the
character and order conditions, including 14,440 strict drops,
I tested Taylor degrees zero through eleven. The lifted degrees
matched and null elimination recovered the signed band.
These are finite consistency tests.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI review
with no cross-family, human referee, formal verification or grade authority.
