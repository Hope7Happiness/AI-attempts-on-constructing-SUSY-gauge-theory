# The missing pair direction in the auxiliary integration

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use the [entry bound (5)](overlap_gram_heat_dec25.md)
through **8340b9690ecbefcd6efe2a97c8c750c1a677475a**.
We work at a step from $s+1$ to $s$ in the notation
of [components (1)](overlap_occupied_components_dec24.md)
and extend [November (120.5), pp. 977–982, and §125.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
to even arrays in both charges zero and two modulo four.
Use fixed covariant lists as in
[lifts §§1–3](overlap_occupied_lifts_dec24.md).
The scalar assumptions and the two kinetic tests are
unchanged. The physical zero-mass arrays remain in
the original charge-zero subspace.

## 1. A linear splitting inside the regular exponent

At each short two-letter term use its lift with the
actual endpoint signs. Sum at identity per unit site
and take $P_3$ of [insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
on the two **same-type** coordinates, using the
ordered signed basis in [scalar §1](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**.
In particular use $h^2$ on the coordinate reading
and $h^{-2}$ in its representing stencil. Both
readings coincide by the real structure and a
single spatial reflection. They continue as equal
complex linear readings on complexified data.
Write $P_3^{\rm sc}$ for this common coordinate.

Let $U$ denote the sum of the two corresponding
signed **formal** unit stencils at each root with
their good predicates, as in insertions §2. Here
$U$ in a product with a scalar coefficient denotes
the whole translated array, distinct from gauge links.
At any fixed cover exponent $A$,
$$
 P_3^{\rm sc}U=1,\qquad
 |P_3^{\rm sc}E|\le C\|E\|_A,\quad \|U\|_A\le C_A .
$$
Averaging the row over its first site removes the
translation multiplicity exactly as in inherited §4.
The projected zero-momentum subspaces are plus for
a particle and minus for a hole. Both alternating
spin pair spaces have dimension one there, and the
color contraction is unique by the irreducibility
of the adjoint. This proves that removing
$(P_3^{\rm sc}E)U$ removes the **whole** same-type
constant. The stencil does not contribute to the
opposite-type wave or scalar gauge tests.

For the resulting same-type symbol all first
derivatives vanish too. To see this, apply the
projection on **each** external leg at its own
momentum. For a particle the projection on its
ket coordinate is $1-P_M(p)$, for a hole it is
$\overline{P_M(-p)}$ in Fourier coordinates on the
conjugate space. The momenta of the pair are
opposite. The symbol in two-slot matrix order
therefore has the form
$$
       A(p)=Q(p)\,k(p)\,Q(-p)^T ,
$$
where $Q$ is the appropriate one of these projections
and the displacement convention is chosen with
the first-leg momentum $p$. If $A(0)=0$,
differentiation of $A(p)=Q(p)A(p)Q(-p)^T$ puts
the derivative in the two zero-momentum bands.
Full inversion in four dimensions is proper.
Its spin lift acts by $\Gamma$ up to sign, thus
by a common sign on each such pair of equal types.
It acts by $+1$ on the two-leg tensor and by $-1$
on the momentum derivative. This proves the
vanishing. The argument applies to the subtracted
**projected** symbol. Before the constant removal
the derivatives of the projections can contribute.

## 2. Contraction on the complement

Use [inherited (1)–(5)](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**,
with the extra condition $P_3^{\rm sc}E=0$,
and the corresponding opposite-type short value
and slope zeros. Here is the additional flat
calculation needed in its (5).
For either type write $F(x,Y)$ for the end
mapping the coarse test to the fine dual slot,
with transpose or conjugation in the appropriate
coordinates of [ends (5)–(8)](overlap_occupied_ends_dec24.md),
blob **3c27ff60b3809220492baf75556549295d15ff1b**.
Write $J(z)$ for the two-leg coefficients of $A$.
In bilinear order the transmitted kernel at
displacement $Y$ is
$$
    \sum_{\substack{x,z\in\mathbb Z^4\\
                     \mathrm{fine\ sites\ and\ displacements}}}
             F(x,0)^T J(z) F(x+z,Y).                               \tag{1}
$$
Indeed for a particle the coarse column of coordinates
obtained from a fine ket is $E_p^\dagger$ applied to
those coordinates, so its dual end is $\bar E_p$.
The conjugate hole uses $E_h$ as dual end. The
range projections of these ends supply the two
projections in $A$. Antisymmetrizing the output
is a norm-bounded operation, or sum in alternating
matrix coordinates with the factor $1/2$ on
both sides.

In (1) both $\sum_{z\in\mathrm{displacements}}J(z)$ and
$\sum_{z\in\mathrm{displacements}}z_\mu J(z)$ vanish
by §1. Use [cancellation (3)–(4)](overlap_occupied_cancellation_dec24.md),
blob **cd213eb2739fe44ee330d8cffb65d7b236714e6c**.
In detail, replace the shift on the right by
$T_z-1-z^\mu\nabla_\mu$, summing the four coordinate
differences by contraction. Up to $|z|_1=L$ this
is at most $|z|_1^2$ signed translates of two
differences. Sum by parts once on the full lift.
Each of the two cell square sums with a difference
costs at most $C L^{-1/2}$. The bounded relative
translation costs a constant in the coarse row
with second moment and exponential weight.
Above $L$ use the separate bounds in (4) there.
The resulting cost for a given $z$ in either case
is bounded by
$$
            C L^{-1}|z|_1^2 e^{\rho |z|_1},\qquad
       \rho=\{8(2b(y)+1)\}^{-1}.
$$
The two input projections have bounded exponential
second moments. The average over first sites
thus pays the whole output sum with $C_A/L$
times the input norm, by the same pre-restriction
of the full numerical sum as in inherited §4.
The terminal transpose in (1) changes neither
the summation by parts nor either absolute bound.

For clarity the other steps in this extension are
as follows.

* In a short two-letter occurrence transport both
  colors to its own anchor. The adjoint matrix is
  real orthogonal. Its invariant tensor on two
  equal types is the supplied color metric. The
  anchored gradient argument of inherited (4)
  is unchanged, since the endpoint rotations of
  a gauge potential vanishing at the anchor act
  trivially there. Thus the deterministic response
  difference costs $C L^{-2}$ and the actual
  variation errors cost $C_{L,h}(1+b)^C(t+S_y^{-1})$
  relative to the input. With $L^4$ child sites and
  two open factors $C L^{-3/2}$ these suffice.
  Two same-type slots cannot contract internally
  in this number-preserving transfer.
* When returning the flat tensor to the output
  frame use a path between its slots and the
  metric there. Reversing the path transposes its
  color matrix. Average the two placements with
  the alternating exchange sign and the same
  support and predicate exchanges. The alignment
  errors, completed numerical tails and forced
  attachments of inherited §§3–4 are estimated
  before (1). Winding paths are kept on their
  actual lists. The lift of a short summand
  projects both spin signs as in lifts §2.
* The bounds of inherited §2 at zero, four or
  more letters, for long covers and on the
  fully contracted input use only parity and
  absolute slot counts. The projected changes of
  reference preserve the two possible charges
  and the full even algebra is commutative.
  All estimates for forced mergers with assigned
  flags apply in value with the same branches.

This proves inherited (1) on the enlarged complement.
The use of $P_3^{\rm sc}$ is confined to the splitting.
In particular no mass term is deleted from the
integrated density.

## 3. Transmission of the scalar stencil

For a multiple $v U$ entering alone in the linear
principal response, the outgoing regular norm is
at most $C_A L|v|$. The $P_3^{\rm sc}$ reading
differs from $L v$ by at most $C_A |v|$ after
delay. The same estimates hold with the first
input $v B/h^2$ **raw on the left** of the bare
state. These are estimates in units of a coefficient
per site.

Indeed apply the principal two-open-slot calculation
of [linear §§2–3](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
Keep these stencil occurrences on their own list,
anchored at the parent of the insertion root.
On each of the $L^4$ offsets, the two physical
ends at coarse Taylor momentum zero have their
constant values $L^{-3/2}$ on the corresponding
bands. This follows from ends (6) on the principal
alias, $t_0=L^{-1/2}$ and the factor $L^{-2}$
from the cell coordinates. Every other alias
vanishes. The spin rotation has determinant one
and no alternating pair is reordered. Thus the
lifted complete numerical answer is
$L^4(L^{-3/2})^2 v=L v$. The two slots open on
the isolated stencil. Use the common good ball
of linear §2 about the parent, with its tested
tails, so the numerical reading is short.
The permitted errors per offset are at most
$C_A L^{-4}|v|$ by linear (1). In fact here
the two positions already coincide. Replacing
the kernels by their flat parts, integrating the
interior profile and restoring the discarded
lengths costs a factor tending to zero at fixed
$L,h$, uniformly on the coupling disks. This
uses the complex marginal bounds of inherited §2
and needs no positivity of the continued density.

For the first raw insertion use the third list
of [sites §2](overlap_division_sites_dec24.md),
blob **7f037e7b00c8360ffa27dfb527c7d95d375278cd**.
The ordered canonical arguments lack the two
input projections, but both zero tests are
already in their required bands. In the exponential
of the uniform raw term each repeated signed
coordinate vanishes. Distinct terms have the
ordinary exponential divisor. Contractions with
both of the other lists use the same signed
target and list checks, now also in a product
with the charge-two part of heat (5). Hence
the proof does not require the insertion to
be an excitation of the repaired field.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
