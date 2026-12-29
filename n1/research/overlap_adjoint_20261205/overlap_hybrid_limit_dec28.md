# Measured limit with the signed mass responses and no site exclusions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **89b46fa02ab72db7e5e37073e7f3826b58d9d69f**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Paths (1) and §5](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Triples (1)–(2) and §§2–4](overlap_hybrid_triples_dec28.md)
  **3a3c9abc70c7fe396764cedc84e07621e01185c5**.
* [Axial (1)](overlap_hybrid_axial_dec28.md)
  **ce73c945174547116eb1356aa1039c8b01e4567d**.
* [Mass (1)–(4)](overlap_hybrid_mass_dec28.md)
  **ffedb402005dc50adcc84dae4e2651be13a4ecec**.
* [Pairs (1) and §5](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Table §§1–4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Products (1) and §5](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Expansion §§1–3](overlap_breaking_multiple_rows_dec28.md)
  **48920715959bb98c7ecb04967ebad418c799a75e**.
* [Ordered (1)–(5)](overlap_breaking_multiple_limits_dec28.md)
  **e76167f22358c31f20e99b2385e8594835aa8db6**.
* [Schedule §§1–5](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Modulus (1)–(3)](overlap_absolute_modulus_dec27.md)
  **64b90e0074fa9b9a9a95203aedb9696c237441f2**.
* [Bilinear (1) and (9)–(12)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Breaking (16a)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Retained §§3–4](overlap_ward_mass_retained_dec28.md)
  **0f259f23f73aeeabee22681076625f26198c4c84**.

## 1. Formula on the original separated supports

Use Triples §1. Keep its measurements and positive
physical gaps between the original physical rows.
In particular there is **no** gap condition between
a physical support and an elementary site. Take
smooth lifted profiles on the local equations. Use
the same physical normalization and the same
selection as Mass. Use total variation on the
full exterior output and history from a sufficiently
large fixed level $t$, and on the specified graph.
Keep all spin and color indices until contraction.
All lists and the selected period $d$ are fixed.
Use $a=a_N$, $M=a_0/a$, $y=x_N$, and $\beta_N$
of Triples.

Write $\mathfrak m_N$ for the measured comparison
of Schedule, **in its discrete version**. Its
fermionic part is the exponential of Table with
the joint equation-to-ordinary entries and all
the prescribed ordinary births. In particular
use $G_{ij}$ in the local-to-local entries with
the discrete spin and site sum. Use the small
gauge means and the larger gauge factors on the
same Haar experiment as the path entries and
the graph. There are no physical sources in
$\mathfrak m_N$.

Define $\mathcal L_N$ as follows. Use the original
physical rows including their coefficients. At any
subset of these occurrences, attach one distinct
local **equation** label to each selected occurrence.
Replace that row on $f$, with its assigned label
on $b$, by
$$
      \mathsf O_N(v_{d,N}^{\rm m};fb),                             \tag{1}
$$
the on-site field of Bilinear (1) with the mass
projection in Mass (1), and with zero axial vector.
Equivalently take the exact two-dimensional part
of the reading of Six as used in Mass §1.
Use the prescribed left-source sign of that reading.
For each coefficient use exactly the indicated
labels, sum the injections, and take the unmeasured
physical integral together with **all** untouched
rows in their original order. This defines a vector
measure on the remaining history, including the
output. Attach no elementary factor to a new field.
In particular $\mathcal L_N$ with none assigned is
the unmodified physical measure.

Then coefficient by coefficient,
$$
 \boxed{\displaystyle
    \left\|[e^{-P}Y_*-\mathfrak m_N\otimes\mathcal L_N]_I
                              \right\|_{\rm TV}
                    \le C_{I,t,d}\,y^{-1/60}.}                     \tag{2}
$$
Use the unmasked $Y_*$ of Paths §1. In (2) the
tensor product includes the signed disjoint-label
product into the original order, including any
output slots. The coefficients of both sides are
bounded. The choice $P$ of actual vacuum pairs
works even with bounded deterministic ordinary
local weights. With smooth local profiles one
can instead use its fixed local polynomials of
Pairs §5 of orders two on the ordinary and three
on the equation pairs.

### Proof

In Triples (1), decompose each replacement on
the fixed six physical basis vectors. Their
coefficients are bounded by Mass (1) and Axial
(1), and the latter gives $O_d(y^{-1/3})$ on
the axial entries. Products §5 gives a uniform
bound on **each** physical marginal in this
expansion by the fixed separations, including
after deleting a subset of the physical rows.
All other polynomial costs on the comparison
side are now bounded by Triples (2). Erasing
terms with an axial response therefore costs
$O_d(y^{-1/3})$. Those with a triple cost
$O_d(y^{-1/30}+\beta_N^{-1/2})$. There are
boundedly many of both at fixed order and
$\beta_N\asymp y$. This leaves $\mathcal L_N$.
Replace $B$ by the local prescription of Table
as in the last paragraph of Triples, with cost
$C y^{-1/60}$. This estimate needs only the
one-pair vacuum bound from that prescription.
Every remaining path entry has the same shared
connectors as in Table, and the mixed local and
transported scalar entries are zero. This proves
(2). For the stated Taylor choice multiply
the **subtracted** expression by the exponential
of the pair errors of Pairs (7) and §5, of size
$C_\epsilon M^{-1+\epsilon}$ each. This has no
effect on the stated bound. An exponential of
the original pairs could not be restored this way.

## 2. The limit

For a limit use the sampling, finite measurements,
fixed graph $W_0$, shrinking families and common
selection of Schedule §§1–4 within the above
profile and site bounds. In particular use fixed
Lipschitz sampling for the local ordinary profiles
in this limit. The bounded moving weights allowed
in (2) need not have Riemann limits. Use the clover components
in their converging physical coordinates. Write
$\mathfrak m_d$ for the joint elementary measure
of Schedule §3. Let $d_*^{(d)}=\lim_N d_N$ in the
notation of Mass. Write $J,J^\flat,\ell^k$ first
for the corresponding fixed-period limits of
Products. Define $\mathcal L_d$ by the following
rules at each occurrence on $f$. Include its row
source and use the ordered placements of §1.

| Row | No attached label | Attached local equation on $b$ |
|---|---|---|
| $Z_N\mathcal E_1$ | $0$ | $0$ |
| $Z_N\mathcal E_2$ | $J(\partial f)$ | $\mathsf O(4 d_*^{(d)}\mathsf Y_d^{-1} I;fb)$ |
| $Z_N b_k$ | $-\ell^k J^\flat(\partial f)$ | $\mathsf O(4 d_*^{(d)}\mathsf Y_d^{-1} I;fb)$ |
| $Z_N(\mathcal E_1-\mathcal E_2)$ | $-J(\partial f)$ | $\mathsf O(4 d_*^{(d)}\mathsf Y_d^{-1} I;fb)$ |
| $Z_N b$ | $-J^\flat(\partial f)$ | $\mathsf O(4 d_*^{(d)}\mathsf Y_d^{-1} I;fb)$ |
| clover current | corresponding physical field | $0$ |

The middle column is for the full rows of the
chosen output. For an individual charge piece
project that column too, as in Expansion (3)
and Products §5. For example, on plus output
the untouched charge $+1$ piece is zero in the
limit by those estimates with Breaking (16a),
while a cubic hit on it can still have a mass
reading. On minus output use the reflected rule.
Here $I$ is the **signed column of the particular
row and label** in Mass §2. Thus among the six
parts only the overlap term can have a nonzero
right entry and it uses the negative of that
for $\mathcal E_2$. The positive derivative in
the middle column is on the indicated test. For
each assignment take the one physical coefficient
of the indicated fields, including the fixed
output and its joint history. A zero kills its
whole term. With these conventions,
$$
   \boxed{\displaystyle
   \lim_N (W_0,A)_*(e^{-P}Y_*)=
                 \mathfrak m_d\otimes\mathcal L_d}                  \tag{3}
$$
in coefficient total variation. The limit allows
bounded jointly Borel observations there, in the
sense of Schedule §4. No rate for (3) is asserted.

In fact take the fixed graph marginal of (2).
The elementary variations are bounded, and converge
by Schedule §3 after the stated selection. No
physical slot enters this calculation. In (1)
use Mass (1) and the uniformly bounded physical
marginals on the fixed bases. Products §5 and
Expansion §3 now give precisely the displayed
physical table, retaining the numbers already
included by the physical product. All limits
are simultaneous at a fixed order and one may
exhaust the fixed orders on the same choices.
The finitely many attached columns need no
selection beyond Mass. These facts prove (3)
by telescoping in variation. With a smooth
joint test of the positions, use restriction to
the assigned diagonals in the attached entries.
For a surviving current the positive derivative
is in its own independent argument. To see the
extension to such tests, use a finite partition
into separated rectangles in the physical
positions and the absolutely summable tensor
expansion of Products §5 with enough additional
derivatives to cover Pairs §5. Take a cutoff
on each argument identically one on the support
piece and preserve the margins. In the scalar
subtractions the expansion acts on the full
profiles, with the original distances and both
spin arguments. At each fixed order only finitely
many profile derivatives have been used in the
preceding estimates.

On the local data of Volume §1 take next the
selected periods with the same graph convention.
Volume §§2–4 give the corresponding elementary
measure and local physical readings, since the
new profiles are just products on fixed supports,
with even transitions, and the finitely many
coefficients have the limits in Mass (2). For
example after multiplying the gauge equation by
$|\kappa|/\sqrt{A_{\rm tr}}$ with $A_{\rm tr}$ the
translation coefficient of Mass (2), the field paired
with a local equation has reference vector
$2\mathsf Y^{-1} I$. This assertion only takes
the scalar or local reads allowed in Volume,
not a variation limit on a growing history.

With no local equation labels the last column
is absent. With one and no local ordinary labels
it can give a genuine physical mass correlation,
even on a separated product, as in the gamma-trace
example of Mass §2 with one gauge equation and
one local equation. There a separated passive
mass detector may use a sufficiently large fixed
retained level by Retained §§3–4. In particular deleting all
unpaired directions in a neighborhood of the
rows can change this prescription. We have
kept the physical separations in (2)–(3).
There is no claim about coincident bare products,
the separate limits of $P$, or any grade.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
