# Nonzero exchange for two physical legs and the exact return to the noisy sources

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **c7986525081c5d64f16a0bde297526eaeb7dbc1a**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
ordered substitution with shared draws. Assume the
November estimates of §§7–16 and 118–120 used in the
cited adjoint inputs. Use the selected massless SU(2)
adjoint Majorana overlap, periodic fundamental links,
spin antiperiodic on all four axes, zero angle, trivial
imposed center, all saturations and one original vacuum
denominator. Take the cutoff limit at fixed period before
the selected period limit in the same physical units.

* [Two-current (9)–(19)](double_current_legendre_contacts_dec08.md)
  **b7e0a3ef6ad909ba5007fa9b676501a9a087f98a**.
* [Marked (1)–(10)](overlap_marked_identity_dec26.md)
  **42e7bd87deb31f5a72dc61563e70c0e81b69614a**.
* [Original exchange (1)–(8)](overlap_microscopic_marks_exchange_dec26.md)
  **99fcd470bc5b7c7757f1745d07e88af527def71b**.
* [Inverse (1)–(6)](overlap_coincident_marks_inverse_dec26.md)
  **c80f15c18716c5aa5ebd862ab497ebd919be5bea**.
* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Current generation (1)–(11)](overlap_original_current_generation_dec27.md)
  **45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Short distance (1)–(9), (32), Theorem 5](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Short distance review §§1–5](overlap_schedule_short_distance_review_supplement_dec26.md)
  **2cacbd56e0331d7dec68ac81910a10ad801b6b72**.
* [Regulator parts (6)–(11), Theorem 3](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Axial anomaly (2)–(4)](overlap_schedule_axial_anomaly_dec27.md)
  **d517f1289ea54951a6948ee0fa24ee3da62a02f3**.
* [Mixed starts (1)–(5)](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Block (1)–(4)](overlap_microscopic_marks_block_dec26.md)
  **c59bd402aae03b0d063e9504350be1bb5e587fdd**.
* [Fixed limit §§1–5, (1)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Joint volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.

## 1. A two by two test of the original clover

Use the actual $Z_NS$ of Matrix (1), with the
smearings there. The same proof works with the
$\sharp$ projection of the full normalized
current at the cutoff. Keep one chirality $\sigma$
and the linear combination of components in
Current generation (2) giving
$$
             v=(F_{12}+\sigma F_{34})\cdot X_\alpha
$$
in the stencil basis of Matching, with a unit
spin component $\alpha$ of chirality $\sigma$.
In this basis $|v|^2=2$. Use the time plane and
the antilinear reflection $\Theta$ of Short
distance, Theorem 5. For $i=1,2$ let $J_i$ be
this component of the limiting $J^\sharp$
of Matrix (2), on the profile
$f_i^{(q)}(x)=f_i((x-z_q)/a_q)$ of Short distance.
Here $z_q$ is on the plane, $q$ is interior,
$a_q$ is the spacing, and $f_i$ are nonnegative
smooth integral-one functions in small balls
about $i e_4$ in the rescaled coordinates.
Use the same profiles at the cutoff. The four
supports including reflections have positive
mutual distances at fixed $q$. We use the plane
common to the chosen regulators, or the converging
planes of Reflection, with the converging reflected
profiles.

Write $G_{ij}=\omega_\infty((\Theta J_i)J_j)$
in field order. Use the corresponding finite
matrix with the original marks before the limits.
All pair subtractions vanish across these gaps,
including the difference of centered and raw
slots by Marked (7). The convergence to $G$ is
Matrix (2). There are choices of the two bumps
and **one fixed** $q$ for which
$$
       G=G^*,\qquad G_{11}>0,\qquad
       |G_{12}|>0,\qquad \det G>0.                                \tag{1}
$$

In fact with $\lambda_q,\sigma_q,\tau_q$ from
Short distance (32), the component in its units is
$\lambda_q(\sigma_q-\tau_q/2)O^{[q]}(v)$.
On this space the free comparison matrix $E_q$
has $E_qv=\kappa_q v+O(\varepsilon_q^2)|v|$
with $\kappa_q$ of Short distance (9).
Its inverse costs at most $P_q^C$, hence
$|\kappa_q|^{-1}\le 2P_q^C$ eventually and
$E_q^{-1}(\kappa_q v)=v+O(P_q^C\varepsilon_q^2)|v|$.
Also $|\sigma_q-\tau_q/2|\to1$. Apply (9) to
this last reading vector and its reflected
partner, using covariance as in Theorem 5.
For fixed bumps the matrix
$$
       \left|\frac{\kappa_q}
           {\lambda_q(\sigma_q-\tau_q/2)}\right|^2G               \tag{2}
$$
therefore tends to the free smeared Gram matrix.
Indeed $P_q^C\varepsilon_q\to0$ and the separated
free form is bounded on this finite space.
The numerical factor in (2) is used only to
prove strict inequalities.

By Matching (3) and continuity off the diagonal,
the free matrix as the bump radii decrease tends to
$$
 \frac{24}{\pi^4}
       \begin{pmatrix}2^{-7}&3^{-7}\\3^{-7}&4^{-7}\end{pmatrix},
 \qquad
 \det=\left(\frac{24}{\pi^4}\right)^2(8^{-7}-9^{-7})>0.             \tag{3}
$$
First fix small radii, then take $q$ large.
Reflection positivity gives Hermiticity. This
proves (1). The proof does not replace a smeared
product of kernels by the product of its separate
averages. Multiplying the channel by its physical
factor of Pair as in Matrix §2, and the reflected
channel by its conjugate, multiplies $G$ by the
squared modulus. All strict statements survive
each prescribed nonzero factor. In what follows
$G$ includes the chosen factors.

## 2. Enlarging the Legendre variables

Keep **every** coordinate of the noisy family
of Inverse §1 on its distinct positive nested
grids, with odd sources $\eta$. In the same
original exponential use the two extra odd
sources $\zeta_1,\zeta_2$ and the two odd marks
$\tau_1,\tau_2$, always on the left, coupling to
$$
        P_1=\Theta J_1,\quad P_2=J_1,\qquad
        O_1=\Theta J_2,\quad O_2=J_2 .                            \tag{4}
$$
At finite cutoff these are the corresponding
original clover rows of §1. No independent copy
of the links or Majorana field occurs here.
The $P_i$ are gauge singlet composites in the
sense following Two-current (13). This changes
which variables are transformed. It leaves
the original source polynomial on $\zeta=0$.

First take zero real tilt and examine the
Jacobian at zero odd sources and marks.
Its noisy block is that of Inverse (1). Its
mixed noisy and probe blocks are exactly zero
by Two-current (13), separately at each root.
The same holds for the mixed noisy and mark
blocks. Two separated equal-charge legs have
zero pairing by Axial anomaly (2), since at
the separated supports the two letters are
already centered. Odd singletons have zero
expectation. For an odd insertion $O$, the
coefficient linear in $\zeta_j$ in its
expectation is $-\langle O P_j\rangle$,
by moving $\zeta_j$ to the left. Thus in the
Jacobian convention of Two-current (10), with
row the component of the mean and column the
differentiated source, the probe block, its
inverse and the two rows of marked derivatives
are respectively
$$
 \begin{aligned}
    &\begin{pmatrix}0&-G_{11}\\G_{11}&0\end{pmatrix},\qquad
       \begin{pmatrix}0&G_{11}^{-1}\\-G_{11}^{-1}&0\end{pmatrix},\\
    &(0,-G_{21}),\qquad (G_{12},0).
 \end{aligned}                                                     \tag{5}
$$
These are finite identities using finite $G$.
At large selected periods and then sufficiently
large cutoffs $|G_{11}|$ is bounded below by
half its limiting value. No finite reflection
positivity is needed. The norm of the full
inverse is bounded above by the maximum of
$4+2\sqrt3$ and $1/|G_{11}|$ with the finite entry.
The nonlinear inverse over the whole marked
algebra exists by degree recursion as in
Two-current (9)–(11). Its constant in the
classical fields can contain marks.

Use $\mathcal K,\Gamma$ of Marked (3), now with
both $\eta,\zeta$ transformed. Take both left
marked derivatives, first in $\tau_1$ and then
in $\tau_2$, at fixed zero classical fields.
At zero marks the inverse sources are zero.
The exchange, the restored derivative of
$\mathcal K$, and the derivative of $\Gamma$
tend respectively to
$$
 \boxed{\displaystyle
  \frac{G_{21}G_{12}}{G_{11}}=\frac{|G_{12}|^2}{G_{11}}>0,\qquad
  -G_{22}+\frac{G_{21}G_{12}}{G_{11}}
       =-\frac{\det G}{G_{11}}<0,\qquad
  \frac{|G_{12}|^2}{G_{11}} .}                                    \tag{6}
$$
Indeed the first row in (5) times the inverse
block gives $(G_{21}/G_{11},0)$. The direct
term is $-G_{22}$. The subtraction in $\Gamma$
removes that same term. Thus neither the exchange
nor the restored contact vanishes. In particular
the two marks are not just source translations.

For the full fixed list at fixed period all
coefficients used to form the inverse, including
the higher ones beside the measured and auxiliary
rows of Mixed starts (5), converge for these
separated legs. Use the graph and the tilt
of Fixed limit, including finitely many bounded
tests. Derivatives in the real parameters insert
the same tests and convergence is uniform on
fixed compact boxes by the variation bound and
the exponential series. At any sufficiently
large fixed period a sufficiently small box
about zero still has a uniformly invertible
body by (5) and continuity. The inverse and
all fixed derivatives then converge on that box
by the finite recursion. For local data the same
continuity argument applies after the period
limit on finite restrictions for which Joint
volume supplies the entries and the inverse
has a uniform bound. The strict assertion (6)
itself uses only zero tilt and the four legs,
independently of the number of noisy coordinates.

## 3. Restriction and contacts

Write $\varphi,\psi$ for the noisy and probe
classical fields. Write $Z$ for the common
polynomial, suppressing the other variables,
and use restored logarithms. The full and
partial transforms are
$$
 \mathcal K=\log Z-\eta^T\varphi-\zeta^T\psi,
 \qquad
 \mathcal K_{\eta}=\log Z-\eta^T\varphi
$$
with only the indicated variables solved for.
For given $\varphi$ and marks, solve the noisy
equation at $\zeta=0$ and put $\psi_*$ equal
to the probe mean there. Uniqueness of the
full inverse and Two-current (9) give
$$
 \boxed{\displaystyle
 \partial_\psi^L\mathcal K(\varphi,\psi_*;\tau)=0,\qquad
 \mathcal K(\varphi,\psi_*;\tau)
       =\mathcal K_\eta(\varphi,0;\tau).}                           \tag{7}
$$
The second argument on the right is $\zeta$.
This is an identity on **all** coefficients
and implies the same equality after differentiating,
including the dependence of $\psi_*$ on the
marks. Now put the real tilt, the other spectator
sources and $\varphi$ at zero, and evaluate the
resulting derivatives at zero marks. The first
marked derivative along this section is the partial derivative,
by stationarity. The second on the right is
$-G_{22}$ by Two-current (13). Thus the change
from (6) in the restored second derivative is
exactly $-G_{21}G_{12}/G_{11}$. Setting $\psi=0$
throughout the differentiation would lose this
term. In the original one-width noisy variables
alone the exchange still satisfies Original
exchange (2)–(3), including its vanishing
limit at every fixed classical degree.

The exchange itself also gives a test with
overlapping marks. Add to each $O_i$ a small
real multiple of a same-charge clover row in
a common fifth ball disjoint from the four
supports. Choose two nonzero profiles overlapping
in this ball. The probe block stays fixed.
The two mark-probe rows have separated limits
and depend linearly on the changes. Thus the
real part of the exchange remains strictly
positive for sufficiently small changes.
The direct term now requires the completed
pair, for example Matrix (3) with the scalar
and fine correction of Marked (7). At zero
other sources this limit exists by Matrix
and is continuous in the two amplitudes,
so the restored derivative still has negative
real part for small changes. Equation (7)
persists for any common polynomial completion
with the invertible body of (5). Mixed terms
in that polynomial must be differentiated
as well. No claim of convergence of an
unsubtracted product at the fifth ball or of
a nonzero exchange for the noisy block alone
is made.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
