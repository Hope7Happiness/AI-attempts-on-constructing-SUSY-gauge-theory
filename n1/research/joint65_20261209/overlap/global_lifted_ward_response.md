# Global first-block source bounds and the undivided coarse Ward response

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_proof`. Date: 9 December 2026, Asia/Shanghai.
Task `overlap-adjoint-20261205`, Issue #305. Input main
`ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Route: the complete adjoint-overlap Majorana measure.
Output scope: `n1/research/joint65_20261209/overlap/`.
Milestone interface: C14/C15/E08; no status change is claimed.

The first missing estimate addressed here is the coarse response outside
the strict intrinsic domain of the previously proved compact-block Ward
bound. The result is a global weak-response estimate in the original
first-block lifted-scalar units. It includes all coarse fields and all
finite source degrees. Its conversion to physical vacuum units is written
explicitly in Section 6 and remains insufficient for continuum closure.

## 1. Inputs and original normalization

All paths in this section are relative to
`n1/research/overlap_adjoint_20261205/` at the input commit.
The exact file identities are in `source_manifest.json`.

- `measure_and_chiral.md`, Sections 1–3: the full half-overlap `D`,
  `D_m=m+(1-m)D`, the original charge forms and positive Majorana orientation.
- `uv20_exact_blocking.md`, Sections 1–2: the actual 81-site mean `Q`,
  `QQ^dagger=1`, the normalized kernel with precision three, and the
  original product-of-three coarse gauge map with its complete Haar fiber.
- `donor334-first-lift-review.md`: on every field in the original collar,
  `Re(D_m+Q^dagger Q)>=1/156`, positivity of the lifted Pfaffian, and
  `||1-Q(D_m+Q^dagger Q)^(-1)Q^dagger||<=1/2`, including `m=0`.
- `first_lift_local_action.md`: the same full first lift, its local
  inverse and determinant, and its uniform mass interval.
- `complete_quantum_defect_local_expansion_dec09b.md`, equations (1)–(6):
  the undivided pushed Ward identity, actual right coarse velocity,
  retained-field response, and all original source contacts.
- `quantum_supplier_obstructions_dec09.md`, Sections 1–2: the genuine
  coarse support boundary and failure of a bounded logarithmic force.

The donor definition underlying these inputs is
`yang-mills-group/OpenAI-chiral-20261115` at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean`, the unrestricted half-overlap definition
at lines 52–63. Only that full operator and its proved circle identity
are used; no restricted fermion space is imported.

The four fine extents are divisible by three. Each coarse spatial
extent is at least two and the coarse temporal extent is even and at
least two, exactly as in the original first-block prescription.

Use the existing notation
\[
L_m=D_m+Q^\dagger Q,\qquad G=L_m^{-1},\qquad
H=GC_f^{-1},\qquad M=\sqrt3GQ^\dagger .
\tag{1}
\]
The subscripts on the existing charge form distinguish the full fine and
coarse spaces. Every transpose and every source order is unchanged.
The physical theorem below fixes `m=0`; the estimates in Sections 2–3
hold uniformly for `0<=m<=1`. The original thermal seam is included in
`D_m` and `Q` throughout.

The scalar body of the actual unintegrated block is
\[
\left.\rho_b[1]\right|_{\chi=0}
=3^{-6V_c}\int_{\operatorname{fiber}(U_{\rm coarse})}
 \prod_p W_\beta(U_p)\operatorname{Pf}(C_fL_m)\,dU_{\rm free}.
\tag{2}
\]
It is positive on every fiber of positive original gauge weight.
At an empty weighted fiber the body and all inserted coefficients vanish.
Equation (2) is not the physical vacuum marginal after the retained
Berezin integral. That distinction is maintained in every bound below.

## 2. A uniform joint bound for all retained and original source slots

The imported estimates give `||G||<=156` and a coarse quadratic block
of norm at most `3/2`. The two mixed blocks have a smaller bound than
one obtains by applying `||G||` directly. Indeed
\[
\operatorname{Re}L_m\ge Q^\dagger Q,\qquad
G^\dagger(\operatorname{Re}L_m)G=\operatorname{Re}G,
\qquad
G(\operatorname{Re}L_m)G^\dagger=\operatorname{Re}G.
\tag{3}
\]
The last equality uses `G L_m=1` and `L_m^dagger G^dagger=1`.
Consequently
\[
\|QG\|^2\le156,\qquad \|GQ^\dagger\|^2\le156.
\tag{4}
\]
For clarity, the imported coarse bound follows for `m>0` from
\[
\operatorname{Re}D_m^{-1}\ge1,\qquad
(1-QGQ^\dagger)^{-1}=1+QD_m^{-1}Q^\dagger,
\tag{5}
\]
whose real part is at least two. Uniform continuity of the lifted
inverse as `m` decreases to zero extends the bound through all physical
zero modes. Equation (5) is used only at positive mass in this proof.

Before choosing any fine source rows, regard the coarse variables and
the complete fine source tags as one ordered exterior algebra. Integrating
the fine Gaussian gives its exact skew quadratic matrix
\[
\begin{pmatrix}
3C_c(1-QGQ^\dagger)&-\sqrt3 C_cQGC_f^{-1}\\
\sqrt3(C_cQGC_f^{-1})^T&H
\end{pmatrix}.
\tag{6}
\]
The lower left block is minus the transpose of the upper right block.
For actual rows `F`, compose the fine-source slot with `F` and its
transpose. This leaves all mixed retained/source and source/source
contacts in place. The body multiplying this exponential is exactly
the integrand in (2), including its factor `3^(-6V_c)`.

For any vector in the two slots, (3)–(5) bound the two output norms by
the nonnegative two by two matrix
\[
\begin{pmatrix}3/2&\sqrt{468}\\\sqrt{468}&156\end{pmatrix}.
\]
Its norm is strictly less than 159: subtracting it from `159` times
the identity gives diagonal entries `315/2` and `3` and determinant
\[
\frac{315}{2}\,3-468=\frac92>0.
\tag{7}
\]
Adding the same matrix to `159` times the identity gives positive
diagonal entries `321/2` and `315`, and determinant `100179/2>0`.
Thus both signs are bounded in operator order, which proves its stated
operator-norm bound.
Thus the complete matrix (6) has operator norm at most **159**. This
bound is independent of cutoff, volume, coarse field, physical zero
modes, the number of source labels, and `m` in the stated interval.
The imported bound for the retained-only matrix was `3/2`; the new
joint bound includes the entire original fine-source algebra.

## 3. Complete coefficients, singular sources, and positive fiber averaging

Take any ordered `2r` test rows in the direct sum of the full coarse
slot and the full fine-source slot. The coefficient is their pulled-back
Pfaffian of (6). Its absolute value satisfies
\[
\big|\operatorname{Pf}(\hbox{pulled-back matrix})\big|
\le159^r\prod_{i=1}^{2r}\|F_i\|.
\tag{8}
\]
Here a retained coordinate has row norm one; arbitrary linear tests
use their actual counting norms. To prove (8), if the rows are dependent
the Pfaffian is zero. Otherwise perform an orthonormal factorization
of their row space. The Pfaffian congruence gives the determinant of
the row change of basis, whose absolute value is the square root of
the row Gram determinant. The compressed skew matrix has norm at most
159, so its determinant has modulus at most `159^(2r)`. Taking the
Pfaffian square root and then applying the Gram determinant inequality
proves (8). This is an algebraic proof of an inequality; no field or
source is removed from the Gaussian or from its Haar integral.

Divide the original fine integral by the positive scalar (2) only
after the fine Berezin integral. Its coefficient is a positive
probability average of the coefficients just bounded. Thus (8) holds
on every nonempty coarse fiber. It is an inequality for the original
complete source polynomial, including coefficients supported on fine
physical null-Pfaffian strata. The lifted inverse in (1) is defined
there and none of these coefficients has been set to zero.

The same argument bounds raw ordered fine insertions. For an insertion
of `j` fine rows and an external coefficient of degree `q`, the bound is
\[
159^{(q+j)/2}
 \left(\prod_{i=1}^{q}\|F_i\|\right)
 \left(\prod_{i=1}^{j}\|F_i^{\rm insertion}\|\right)
\tag{9}
\]
when `q+j` is even; the coefficient is zero when it is odd. Both signs
of every raw ordered insertion are retained before this absolute bound.
Gauge-dependent rows are allowed using their pointwise norms, or
uniform bounds on those norms when integrating the gauge variables.

The existing finite-word sums `P_0,P_1,P_2` therefore give the bound
\[
159^{q/2}\big(P_0+\sqrt{159}P_1+159P_2\big)
\prod_{i=1}^{q}\|F_i\|
\tag{10}
\]
for any raw mark of degree at most two, in the units (2). These sums
include every actual color/spin response index and every finite word;
they are read from the mark before taking an expectation. They are not
assumptions about the quantum insertion.

For completeness, assign nonnegative external weights `w_i`, let
`S=sum_i w_i ||F_i||` as in `conditional_valence_blocking.md`, and use
the same sum of absolute exterior coefficients. Summing (8) gives
\[
\left\|\frac{\rho_b[e^{\eta^TF\lambda}]}{
                      \left.\rho_b[1]\right|_{\chi=0}}\right\|_w
\le\cosh(\sqrt{159}\,S),
\tag{11}
\]
where all retained coordinates are counted among the external slots.
For a raw mark with the three finite-word sums the complete bound is
\[
(P_0+159P_2)\cosh(\sqrt{159}\,S)
 +\sqrt{159}P_1\sinh(\sqrt{159}\,S).
\tag{12}
\]
These estimates retain every degree. A volume-independent bound requires
the displayed total row weight `S` to be bounded. Assigning one fixed
positive weight to each microscopic coordinate instead makes `S` grow
with the volume; (11) does not claim otherwise.

## 4. The complete coarse response in a weak derivative norm

Keep an arbitrary original ordered polynomial `O`, all four components
of the original parameter `xi`, and every original source row. Let `h`
be any smooth scalar function of the actual coarse links. Integrating
the existing undivided Ward identity against `h` gives exactly
\[
\begin{aligned}
&\int dU_{\rm coarse}\,h\,
 \rho_b[(\sum_x\xi_x^TCB(x))O]\\
={}&g\int dU_{\rm coarse}\,h\,\rho_b[Q_\xi O]
 +\int dU_{\rm coarse}\,h\,
       \rho_b[(\sum_{x,\mu}(\partial_\mu^c\xi_x)^TCS_\mu(x))O]\\
&-\sum_I\partial_{\chi_I}
   \int dU_{\rm coarse}\,h\,
       \rho_b[gQ_\xi(Q\lambda/\sqrt3)_I O]\\
&+g\sum_{E,a}\int dU_{\rm coarse}\,(X_{E,a}h)\,
       \rho_b[(U_E^{-1}Q_\xi U_E)^a O].
\end{aligned}
\tag{13}
\]
The coarse `X` is the right derivative of the imported pushed identity.
The velocity in its last line is exactly the corresponding right
velocity. The first three lines retain the complete fine variation of
the original source rows, the actual averaging map and the full current.
There is no derivative of a conditional normalized density in (13).

Every right-hand term is a globally bounded Gaussian mark of the type
in (9)–(12). In particular, the two pieces of the retained tangent are
\[
gQ_\xi(Q\lambda/\sqrt3)
=\frac2{\sqrt3}Q\gamma(F)\xi
 +\frac{g^2}{\sqrt3}\sum_{e,a}(v_e^a/g)(X_{e,a}Q)\lambda,
\tag{14}
\]
of fine fermion degrees zero and two. The right coarse velocity is
the transported sum of its three original endpoint velocities; after
multiplication by `g` it is `g^2` times a degree-one mark. The original
source variation is
\[
gQ_\xi(\eta^TF\lambda)
=-2\eta^TF\gamma(F_{\rm curvature})\xi
 -g^2\sum_{e,a}\eta^T(v_e^a/g)(X_{e,a}F)\lambda.
\tag{15}
\]
The subscript only distinguishes the original clover from the source
matrix. All its source/contact signs are inherited unchanged. Products
use the full graded Leibniz rule, so (13) covers every finite polynomial
`O`, not just an exponential or a two-source test.

For any external coefficient of degree `q`, a retained derivative in
(13) extracts the coefficient with one additional retained label.
If that label was already present the result vanishes. Otherwise (9)
is applied at degree `q+1`, with the exact Grassmann sign. There is no
factorial or hidden sum over eliminated coordinates. The explicit
response-index sum is retained in the raw mark's finite-word sums.

Equations (9), (13)–(15) are an explicit bound in the norm dual to one
coarse gauge derivative: each ordinary term pays `||h||_infinity`, and
the last line pays the actual `||X_(E,a)h||_infinity` before summing
its marked response. All constants are obtained from the original
finite words and 159. For a fixed finite parameter/source support and
`0<g<=g_0`, none contains a negative power of `g`. Source rows and
their actual link derivatives retain their displayed norms.

The bound integrates the entire coarse Haar space in the units
\[
\int dU_{\rm coarse}\left.\rho_b[1]\right|_{\chi=0}.
\tag{16}
\]
It uses no intrinsic coarse-domain indicator and no conditional
logarithmic force. Smooth zero extension of the original collar makes
the undivided identity legitimate on the compact group. In particular
empty fibers and the coarse support boundary introduce no boundary
term in (13). A discontinuous field-domain indicator would require
its own derivative term and is not inserted here.

## 5. What is gained beyond the earlier estimates

The earlier fine-gap review controlled the unmarked retained polynomial
by a positive fiber mixture and the constant `3/2`. The earlier quantum
defect proof controlled a local logarithmic insertion on a strict coarse
domain through the connected expansion. Here the joint fine-source and
retained matrix bound **159** controls every original finite source
coefficient on every weighted coarse fiber. The exact Ward response can
then be evaluated weakly over all coarse links without differentiating
the vanishing scalar denominator.

This is a global complementary-domain supplier in a different,
explicitly weaker gauge norm. It supplies neither a bounded pointwise
logarithmic force nor the locality and scaling properties of the
strict-domain connected expansion. Those two forms of control cannot
be substituted for each other without an additional estimate.

## 6. Exact physical extraction cost and remaining gap

The original normalized physical functional is exactly
\[
\frac1{Z_{\beta,0}}
 \int dU_{\rm coarse}\int d\chi\,\rho_b[O].
\tag{17}
\]
Consequently, if the retained observable has degree `q`, the remaining
Berezin integral can require a coefficient of degree `12V_c-q` of the
density. The coefficient estimate (9) then pays the corresponding
power of 159. In addition its normalization conversion is exactly
\[
\frac{\displaystyle\int dU_{\rm coarse}
                   \left.\rho_b[1]\right|_{\chi=0}}
     {Z_{\beta,0}}
=\frac{3^{-6V_c}\displaystyle\int dU\,
       \prod_pW_\beta(U_p)\operatorname{Pf}(C_f(D+Q^\dagger Q))}
      {Z_{\beta,0}}.
\tag{18}
\]
No bound uniform in physical cutoff units is claimed for (18). It must
not be omitted by calling the mixture in (2) the physical vacuum.
For example, at `m=1` the same exact kernel has
\[
\int dU_{\rm coarse}\left.\rho_b[1]\right|_{\chi=0}
=(2/3)^{6V_c}Z_{\beta,1}.
\tag{19}
\]
Indeed `Pf(C_f(1+Q^dagger Q))=2^(6V_c)Pf(C_f)`; the rank of `Q` is
`12V_c`. Even this endpoint exhibits an extensive scalar conversion,
and its retained top coefficient restores the exact normalized kernel.
Equation (19) is an identity at positive mass, not an estimate replacing
the target `m=0`.

A sharper physical extraction bound uses the three separate block norms
instead of applying 159 to every retained label. For `2r` original fine
source rows, expand the joint Pfaffian according to the number `2l` of
mixed retained/fine pairings. Choose their `2l` retained slots and `2l`
fine-source slots. Grouping all cross pairings gives the determinant of
that mixed submatrix, with its exact permutation sign. Its absolute
value is at most `468^l` times the participating fine-row norms, with
no additional pairing factorial. The unmixed retained Pfaffian costs
`(3/2)^(6V_c-l)` and the unmixed fine-source Pfaffian costs `156^(r-l)`.
Thus, after all retained variables are integrated, the coefficient
relative to (2) is bounded by
\[
 (3/2)^{6V_c}156^r
 \sum_{l=0}^{r}\binom{2r}{2l}\binom{12V_c}{2l}2^l
 \prod_{i=1}^{2r}\|F_i\|.
\tag{20}
\]
Here a binomial coefficient is zero when its lower index exceeds its
upper index. The factor two is the exact quotient
`468/[(3/2)156]=2`. At fixed source degree the sum is a polynomial of
degree at most `2r` in the number of retained coordinates.

Combining (20) with the actual scalar in (2) gives the all-field
original-normalized source estimate
\[
\begin{aligned}
&\left|\frac1{Z_{\beta,0}}\int dU\,\prod_pW_\beta(U_p)
 \int d\lambda\,e^{\lambda^TC_fD\lambda/2}
                    (F_1\lambda)\cdots(F_{2r}\lambda)\right|\\
&\quad\le
 \frac{2^{-6V_c}\displaystyle\int dU\,\prod_pW_\beta(U_p)
                   \operatorname{Pf}(C_f(D+Q^\dagger Q))}
      {Z_{\beta,0}}
 \;156^r\sum_{l=0}^{r}\binom{2r}{2l}\binom{12V_c}{2l}2^l
                  \prod_{i=1}^{2r}\sup_U\|F_i(U)\|.
\end{aligned}
\tag{21}
\]
This is a proved bound, not an assumed normalized-source estimate.
It keeps every saturation sector. The single remaining extensive
factor on the right is the explicitly displayed positive lifted
partition divided by the original massless partition. Its mass-one
counterpart equals one exactly by (19), but its massless value has no
cutoff-uniform bound here. This sharpening removes an avoidable
`159^(6V_c)` estimate without removing the actual physical denominator.

Physical row dilations, the `a^(-7/2)/g` current factor, the
`a^(-9/2)/g` defect factor, and any derivatives of physical tests remain
their original factors. The new weak estimate proves no suppression of
these factors, no vanishing supersymmetry defect, and no continuum
renormalized hierarchy. In particular E08 remains partial, E09/E11/E16
remain open, and no score change follows from this packet.

## 7. Reproduction

Run from the repository root:

```sh
python3 -I -B n1/research/joint65_20261209/overlap/check_global_lifted_ward_response.py
```

The checker uses exact rational/algebraic matrices with the full four
spin and three color coordinates in each test site. It checks the
joint Schur polynomial, mixed response bounds, complete selected source
coefficients, the physical-zero saturated coefficient, the two by two
majorant, normalized kernel scalar arithmetic, and the undivided
integration-by-parts sign on a smooth compact-support control.
These are finite algebra checks; neither the original gauge integral
nor its physical normalization ratio is numerically evaluated.
