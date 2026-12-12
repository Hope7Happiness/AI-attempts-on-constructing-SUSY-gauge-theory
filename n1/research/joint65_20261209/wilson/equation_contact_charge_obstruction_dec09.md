# Equation-surplus contacts cannot supply a nonzero Wilson supercharge

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/majorana_proof`. Date: 9 December 2026, Asia/Shanghai.
Route: Wilson–Majorana. Input main:
`ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
This is a bounded obstruction for the proposed use of the equation-contact
hierarchy in F01. It requests no status, grade or score change.

## Inputs and unchanged source meaning

Use the actual gauge-history Hilbert space, reflected form, histories
`F,G`, normalized vector `Omega` and nonnegative generator `H` from
`wilson_gauge_history_reconstruction_dec07.md`, Git blob
`655c241ca7959556fbfb745e54698ef8bfd27498`. Its bounded boundary operators
and dense invariant energy domain are in
`wilson_boundary_operators_dec08.md`, blob
`2e270cef2884dc7fbc9e6283ba79316a4139f1ac`. Both files are under
`n1/research/november_majorana_transfer_20261201/` at the input main.

Use the full equation-contact identity in the same directory,
`wilson_equation_distributions_dec07.md`, blob
`3e30c28545f76b2563ca8681e35fe39fafca7275`, equations (3)–(6).
Its source word has `k` original equations `D_W lambda` and `l`
ordinary gluinos, with the full source counterterm

\[
e^{+\xi^TD_WC^{-1}\xi/2}Z(\eta,\xi;U)
=e^{-\xi^TC^{-1}\eta}Z(\eta;U).
\tag{1}
\]

Equation (1) is undivided and holds on every singular field. It
retains all equation–equation contacts; it annihilates a coefficient
with `k>l`. For `k=l` the reading is its complete contact determinant
times the original vacuum Pfaffian.

The original fermionic reflection convention is
`n1/research/continuum_20261123/wilson_majorana_reflection.md`,
sections 2–4, at immutable commit
`7dd2f9a1126e1532cb0ecde08b77e271f8076fa1`. It is antilinear and
reverses product order, with field matrix `-C gamma_0`. The later
one-Majorana transfer theorem retains that convention. Only this
explicit finite reflection and its effect on equations are used below;
no open-slab continuum result is imported.

## 1. Reflection preserves the equation count

The original charge relations give

\[
\overline{\gamma_i}(-C\gamma_0)=(-C\gamma_0)\gamma_i
\quad(i=1,2,3),\qquad
\overline{\gamma_0}(-C\gamma_0)=-(-C\gamma_0)\gamma_0.
\tag{2}
\]

Indeed the Euclidean gamma matrices are Hermitian, so their complex
conjugates are their transposes, and `gamma_mu^T C=-C gamma_mu`.
Time reflection leaves the oriented spatial shifts in place;
time reflection exchanges the forward and backward temporal shifts.
Inserting (2) into the complete Wilson operator therefore gives

\[
\Theta(D_W\lambda)(x)
=-C\gamma_0(D_W\lambda)(1-x_0,\mathbf x)
\tag{3}
\]

in its original lattice link-reflection coordinates. The real adjoint
transport and the original reflected link inverses are retained. The
physical reflection plane tends to time zero. For fixed compact tests
inside the thermal fundamental patch, the thermal seam stays outside
their supports at all sufficiently fine cutoffs.

Thus reflection of a word with `k` equations and `l` ordinary fields
has the same two counts. Reversed ordering changes the known finite
Grassmann signs, but does not change the counts. Applying the same
reflection to (1) proves compatibility of its full quadratic contact
prescription. In particular the equation–equation kernel remains local:
the complete Wilson operator has nearest-neighbor range.

## 2. Every strictly positive-time equation-surplus word is null

Take a contact-prescribed word `F` whose physical tests are contained
in `x_0>epsilon`, for some fixed `epsilon>0`, and suppose `k>l`.
Bounded original gauge-history spectators and their complete gauge
coefficients are allowed.

For sufficiently fine cutoff, for instance `a_n<epsilon/4`, the
reflected and unreflected equation supports have distance greater than
the Wilson stencil range. Their mixed equation–equation counterterm is
therefore exactly zero. The global contact exponential for the combined
list is precisely the product of the two original half-list
counterterm exponentials. No mixed contact is dropped by assumption:
its complete nearest-neighbor kernel vanishes on these supports.

The reflected product has `2k` equation slots and `2l` ordinary slots.
Equation (1), with `2k>2l`, gives before Haar integration

\[
\rho[(\Theta F)F]=0.
\tag{4}
\]

The same argument applies to the mixed reflected reading of any two
equation-surplus words. It also applies after multiplication of either
word by any bounded gauge history, since that changes no fermion count.
The original positive partition is nonzero, so normalization preserves
the exact zero. All physical source scaling factors multiply a zero
already established at each sufficiently fine cutoff.

Consequently every reflection-positive extension of the controlled
limiting hierarchy that includes these words must satisfy

\[
\|[F]\|_{\rm OS}^{\,2}=0,
\qquad [F]=0.
\tag{5}
\]

This does not assume that the currently uncontrolled full gluino
hierarchy has already been reconstructed. It determines the only
possible vector represented by these already controlled moments in
any such positive extension. On the actual gauge-history completion,
adding them gives only zero vectors.

Every odd word within the controlled family `k>=l` necessarily has
`k>l`, because `k=l` makes its total fermion degree `2k` even.
Thus the entire controlled odd equation-contact family has zero
reflected norm. Its balanced even words retain their original
gauge-valued contact determinants. Those contact determinants do not
provide odd physical state vectors.

## 3. Consequence for a proposed localized supercharge

Suppose a proposed odd current insertion is built only from a finite
linear combination of the above equation-surplus words. Smearing in
space, translating inside the positive half-space and multiplying by
any of the bounded original gauge-history operators preserves (4).
Its action on the existing dense gauge-history domain therefore has
norm zero. Any operator defined by these source readings acts as zero
on that entire domain. Its Hilbert closure is the zero operator.

The same conclusion holds for a norm limit with a fixed positive-time
support followed by approach to the time-zero boundary: every vector
in the approximating family is already zero. A simultaneous boundary
layer whose support shrinks on the scale of the lattice spacing may
have mixed contact terms, but it is outside this fixed-physical-test
argument. Constructing such a boundary limit would require new bounds
and a proof of independence from its smearing prescription.

This rules out obtaining a nonzero F01 supplier merely by relabelling
the controlled equation-contact currents or the vanishing E07
equation-surplus defect as physical supercharges. The exact bound
`||0||=0` is no physical energy/domain estimate for the required
renormalized supercurrent. It supplies no conserved charge, no
nontrivial action on gluino states and no supersymmetry algebra.

The obstruction is to this particular use of the controlled source
family, not to the original full theory. A nonzero F01 supplier would
require the renormalized ordinary supercurrent from E09 and controlled
odd source vectors with quantitative reflected-source and energy bounds
in the same physical hierarchy. Those inputs are absent from the
established gauge-history domain.

No physical field or integration sector is removed by this argument.
It evaluates the source readings already supplied by (1) and the
consequences of their zero norm in the existing reconstruction.

## 4. The actual first missing source estimate

The ordinary current `S_mu/g` is degree one in the original gluino,
without an equation factor. Its squared source norm requires the
ordinary two-gluino minor on the same original physical trajectory.
Equation (1) does not replace that coefficient by a contact.

For a full output-spinor covector of norm at most one, the original
compact clover bound `|F^a_(rho,sigma)|<=2` gives coefficient sum at
most `6*3*2=36` per output row, and at most `sqrt(4)*36=72` after
the full output contraction. The physical smeared current therefore
has a complete fine-field row whose squared norm is bounded by

\[
\frac{72^2a_n}{g_N^2}\sum_x|f(a_nx)|^2
\le\frac{5184}{g_N^2a_n^3}
 (2R+2)^4\|f\|_\infty^2
\tag{6}
\]

for a scalar test supported in `[-R,R]^4`, using the same elementary
site count as the equation-distribution theorem. All original spinor
and color coordinates are retained in this row estimate.

At strictly positive bare mass, the complete Wilson accretivity bound
gives `||D_W^(-1)||<=1/m_n`. The original positive vacuum marginal
then yields the available two-current estimate, with a bounded gauge
history whose expression bound is `M_G`,

\[
\left|
\left\langle
\Theta\!\left(\frac{S_\mu(f)}{g_N}G\right)
\frac{S_\mu(f)}{g_N}G
\right\rangle_n
\right|
\le
\frac{5184M_G^2}{m_ng_N^2a_n^3}
(2R+2)^4\|f\|_\infty^2.
\tag{7}
\]

The notation `S_mu(f)/g_N` in (7) denotes precisely the physical
smearing whose canonical fine-field row was evaluated in (6).
At the established bare-zero sequence, this inverse estimate is
unavailable. Even at positive bare mass the displayed upper bound
has no cutoff-uniform value. That fact does not prove that the actual
correlator diverges; it identifies the loss which the current
normalization and full Pfaffian-minor estimate must overcome.

Thus the next meaningful F01 supplier is a uniform physical reflected
bound for this ordinary supercurrent acting on the same dense gauge
history domain, together with its adjoint and common current
renormalization. Replacing its two ordinary gluinos by equation
insertions changes the required observable and gives only the null
family proved above.
