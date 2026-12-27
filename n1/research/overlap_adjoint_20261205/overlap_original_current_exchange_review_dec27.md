# Independent technical review of the current exchange and stationary restriction

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root is the author.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. No grade action.

**ACCEPT** [Exchange (1)–(7)](overlap_original_current_exchange_dec27.md)
**1904ba197dab1fed14f0a06c1fde489272d7218d** at
**c3dd8b6fd8d46e50200b8b74d8b74ae161f11cd0**.
All sixteen pins agree there and at input
**c7986525081c5d64f16a0bde297526eaeb7dbc1a**.
On **4057c898c849740ab29bd95abb07552a06e0fc59**
I asked for the evaluation point in §3. The revision
specifies zero real tilt, zero spectator sources and zero
marks for the value of the derivative at zero noisy mean.

Assume the November estimates as in Exchange, with Proposition
118.6 and Lemma 118.7 on pp. 954–955 of PDF
**693327be07b624cd7c98344da10f6c6bab533fbb**.
Keep the massless adjoint Majorana overlap, periodic fundamental
$SU(2)$ links, all spin directions antiperiodic, trivial imposed
center, zero angle, all saturations and one vacuum denominator.

## 1. Reflection and a strict two-dimensional test

For input chirality $\sigma$, the matrix $\gamma_\mu$
changes chirality. Thus $\gamma_3\gamma_4=-\gamma_1\gamma_2\Gamma$
gives the sign $+\sigma$ on the $34$ plane in
[Current generation (2)](overlap_original_current_generation_dec27.md)
**45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**.
The unit spin component selects two orthogonal stencil coordinates
with coefficients $1,\sigma$. The trace projection kills $S$
and keeps $T'=T+S/2$ by
[Regulator parts (9)–(11)](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
Consequently [Matrix (1)–(3)](overlap_original_current_matrix_dec27.md)
**acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**
gives exactly the limiting multiplier
$\lambda_q(\sigma_q-\tau_q/2)$ for the chosen component.

The operator phase of a singleton in
[Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
is distinct from the physical reflection of a spin component.
By [Slots (2)–(3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**
the two spinors change sign from source to field order.
At displacement $-r e_4$, with $r>0$, use the charge matrix $C$
and time reflection $C\gamma_4$ of
[Matching (3)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
The spin and plane factors in field order are
$$
 (C\gamma_4)\frac{\gamma_4 C^{-1}}{\pi^2r^3}
       =\frac{1}{\pi^2r^3}1_4,\qquad
 \frac{(2+2)-\sigma^2(2-6)}{\pi^2r^4}
       =\frac{8}{\pi^2r^4}.
$$
The minus is reflection of the time plane. The color trace
gives three. At the four pairs of centers this yields
$24/(\pi^4(i+j)^7)$ for $i,j=1,2$. The determinant after
removing the common factor $24/\pi^4$ from each row is
$8^{-7}-9^{-7}=2685817/10030613004288>0$.

Continuity of the product kernel on separated compact
supports gives strict inequalities for fixed small radii.
Use [Short distance (8)–(9), (32)](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**
with the [supplement §§1–5](overlap_schedule_short_distance_review_supplement_dec26.md)
**2cacbd56e0331d7dec68ac81910a10ad801b6b72**.
Theorem 1 allows a fixed profile radius exceeding two.
Rescale each profile to its norm bound and use bilinearity.
Theorem 5 supplies the reflection covariance from its proof.
The lower bound
$|\kappa_q|\ge P_q^{-C}-O(\varepsilon_q^2)$ follows by
applying the inverse bound to $E_qv$. Thus the two reading
errors cost $O(P_q^C\varepsilon_q^2)$ on this fixed space.
Together with (9) they tend to zero. Reflection positivity
gives Hermiticity in the selected limit. Fix one such $q$
before the subsequent inverse calculation.

## 2. Left derivatives with all noisy coordinates

At zero real tilt and zero odd variables, the noisy mixed
rows vanish by the adjoint action at each root in
[Two-current (9)–(13)](double_current_legendre_contacts_dec08.md)
**b7e0a3ef6ad909ba5007fa9b676501a9a087f98a**.
All distinct positive nested grids retain their shared noise.
The inverse norm in [Inverse (1)–(2)](overlap_coincident_marks_inverse_dec26.md)
**c80f15c18716c5aa5ebd862ab497ebd919be5bea**
is at most $3(1+1/\sqrt3)^2=4+2\sqrt3$.
Repeated occurrences use the same variable. Neither noiseless
rows nor equations are inverted.

The separated singlets have no fine contact. Equal charges
give total charge $\pm2$, excluded by
[Axial anomaly (2)](overlap_schedule_axial_anomaly_dec27.md)
**d517f1289ea54951a6948ee0fa24ee3da62a02f3**.
At zero remaining sources the quadratic part in the probes
and marks of [Marked (3)–(4)](overlap_marked_identity_dec26.md)
**42e7bd87deb31f5a72dc61563e70c0e81b69614a**
in the restored logarithm is therefore
$$
 -G_{11}\zeta_1\zeta_2-G_{12}\zeta_1\tau_2
       +G_{21}\zeta_2\tau_1-G_{22}\tau_1\tau_2 .
$$
Here $G$ may still be the finite matrix. This gives the
Jacobian and both rows of Exchange (5) in their specified
order. The inverse exists eventually by convergence of
$G_{11}$ to a positive number. At zero classical fields
the noisy source has no linear mark term. The probe
source equations to first degree are
$$
 0=-G_{11}\zeta_2-G_{12}\tau_2,\qquad
 0=G_{11}\zeta_1+G_{21}\tau_1 .
$$
Substitution into the preceding quadratic leaves the
ordered coefficient $-G_{22}+G_{21}G_{12}/G_{11}$.
Higher coefficients cannot contribute at this degree.
Subtracting the zero-source logarithm adds $G_{22}$.
Taking the prescribed limits gives exactly (6).

## 3. Return to the original sources

By uniqueness of the full inverse, evaluating it at the
mean of the partial solution with $\zeta=0$ gives that
same solution and $\partial_\psi^L\mathcal K=0$.
This proves (7) over the whole mark algebra. At the stated
evaluation point the linear part of the stationary mean is
$(-G_{12}\tau_2,G_{21}\tau_1)$. Relative to zero probe mean
the change in the restored second derivative is
$-G_{21}G_{12}/G_{11}$. The noisy-only exchange vanishes
there by Two-current (13). For one fixed positive width
[Original exchange (2)–(3)](overlap_microscopic_marks_exchange_dec26.md)
**99fcd470bc5b7c7757f1745d07e88af527def71b**
bounds each even degree $k$ by
$C_{\epsilon,k}a_N^{3+k/2-\epsilon}$ under its test
hypotheses. The nonzero exchange in (6) uses the enlarged
list of transformed variables.

At fixed period use [Block (1)–(2)](overlap_microscopic_marks_block_dec26.md)
**c59bd402aae03b0d063e9504350be1bb5e587fdd**
and [Mixed starts (5)](overlap_original_current_hybrid_dec27.md)
**447ccfffabbbf4103f96167ce1f398de064e2c30**
on the separated physical groups, including the actual
microscopic incidences and bounded converging reference
vectors. [Fixed limit (1)](overlap_joint_schedule_limits_dec26.md)
**61cffc261002b5877ff8a6035100c614e8fbff8b**
and bounded tests give convergence on a small real box
by the exponential series and the finite inverse recursion.
[Joint volume (3)](overlap_joint_schedule_volume_dec26.md)
**48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**
here applies to local finite restrictions with the required
inverse bound. No inversion of a growing torus is inferred
from convergence of local entries.

For the fifth ball each exchange row still meets only a
separated probe. The direct term uses the completed pair,
with the fine and scalar terms of Marked (7). The strict
real parts persist by continuity in the two perturbations.
The stationary restriction requires the same completed
polynomial on both sides.

## 4. Finite controls

I checked the two chiral Clifford signs and the determinant
in exact arithmetic. With seed 30527 I used ten rational
exterior logarithms on two noisy sources, two probes, two
marks and two additional spectators, including terms through
degree eight. Five cases admitted mixed noisy and mark rows.
Degree recursion gave the full and partial inverses,
stationarity and equality of every coefficient in (7)
in all ten cases. Holding the probe mean at zero missed the
second derivative correction in every case. These finite
controls concern the algebra only.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
