# The bare trace admixture from the physical anomaly

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

Use the selected massless SU(2) adjoint Majorana half-overlap,
periodic gauge, four antiperiodic spin axes, fixed smooth collar,
trivial imposed center and zero angle. Keep the positive exponent,
fixed orientation, all saturations and original single denominator.
Take the cutoff limit at fixed period before the selected period
limit. Retain the almost-every-coupling and zero-energy selections
and the hypotheses of the cited adjoint results, including
[November §§7–16, 118–120 and 126–127](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.

* [Contact (1)–(8)](overlap_regulator_contact_dec27.md)
  **0ffe727ea77ee197c1e3dd19444332640ebde5b7**.
* [Common (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Breaking (8)–(14)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Parts (1)–(11)](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Matrix (1)–(5)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Witness (1)–(3), (14)–(22)](overlap_running_witness_dec25.md)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Line §§1–3](overlap_physical_current_line_dec26.md)
  **033ce6d20691f5d7dcf0cb69eda3142b63755f15**.
* [Algebra (3), (13)–(18), Theorem 3](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Trace (1), Theorem 2](overlap_trace_constant_dec27.md)
  **5281b99e49c98f2f83a373c617becd99e0ef1b46**.
* [Reflection (13) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Plane (3)](overlap_gram_plane_dec25.md)
  **c278ff8605df25b6f17d1f8dacf7f1de356e0ef6**.
* [Signs §§1–2](overlap_gram_current_dec25.md)
  **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**.
* [Older (10), Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Flux (1)–(3)](overlap_full_action_flux_dec26.md)
  **9316e4b64ba9e0dbcae94c8efed73b8657c4bad3**.

## 1. The coefficient

Use the exact units of Contact (1)–(3). In particular
$\beta_N$ is the top inverse coupling of Common,
$g_0^2=4/(\beta_N-2\kappa)$ is the bare squared coupling
with collar slope $\kappa$, and $k_1>0$ and
$\hat u=(\hat u_1,\hat u_2)$ are those of Breaking (8).
Let $J_N$ denote the actual current of Matrix (1),
before any further constant rescaling. Thus
$$
   J_N=\frac{\hat u_1 S+\hat u_2 T}{a_N\Lambda_N},
        \qquad Z_N=\frac{k_1}{a_N\Lambda_N}
$$
in the physical smearing of Parts. The fields $S,T$
are the two curvature–gluino vector spinors there.
Take first the plus output and charge $-1$.

**Theorem.** In the indicated order of limits the
complex number $\beta_N\hat u_2/k_1$ has a nonzero
limit, determined with its phase by (6) below.
Its magnitude satisfies
$$
 \boxed{\displaystyle
   \lim_d\lim_N\beta_N\left|\frac{\hat u_2}{k_1}\right|
           =\frac{3}{2\pi^2},\qquad
   \lim_d\lim_N\frac1{g_0^2}
                  \left|\frac{\hat u_2}{\hat u_1}\right|
           =\frac{3}{8\pi^2}.}                                    \tag{1}
$$
For all sufficiently large selected periods $d$ and
then all $N\ge N_0(d)$,
$$
        c\,\beta_N\ \le\ \left|\frac{k_1}{\hat u_2}\right|
                   \ \le\ C\,\beta_N                              \tag{2}
$$
with $0<c<C$ independent of $d,N$. The same assertions
hold for minus output with its own coefficients.
In (1) the magnitude calculation uses the marked
complex-coupling hypotheses of Trace. The bounds (2)
only need the nonzero anomaly of Algebra and the
two-sided mass estimate of Witness.

## 2. Two exact conversions

By Matrix (1), $S$ has zero gamma trace,
$T'_\mu=T_\mu+S_\mu/2=\gamma_\mu\gamma(F)X/2$.
Take $\bar J_N$ to be the reflected current in
the ordinary opposite output frame. Its coefficients
are the conjugates with the same real denominator.
Indeed the spin reflection matrix in Signs is
$C\gamma_4$. Use
$\epsilon_4=-1$, $\epsilon_i=1$ on spatial axes.
In the Hermitian Euclidean Clifford convention
$\overline{\gamma_\mu}C=-C\gamma_\mu$, hence
$$
  \overline{\gamma_\mu}\,C\gamma_4
                =\epsilon_\mu C\gamma_4\gamma_\mu .
$$
The two clover signs cancel the two Clifford
signs in $\gamma(F)$. The remaining vector sign
and the spin frame are common to both currents.
In particular for the second bracket of Contact (2)
we have the literal identity
$$
 \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
              \gamma_\mu\bar J_{\mu,N}(g)
     =\frac{2\overline{\hat u_2}}{a_N\Lambda_N}\,
                        [\gamma(F)X_+](g).                        \tag{3}
$$
The factor two is $4/2$. The reflected current has
its own nonzero limit by Parts and Line. Its gamma
trace is nonzero by Parts, Theorem 3(a). In fact
it has a nonzero separated two-point test by
Matching (3)–(6).

For the other conversion use the bilinear in
Contact (2), with its displayed field order.
Write $\varphi=\mathsf M_+$ and
$\bar\varphi=\mathsf M_-$ for the *limiting fields*
of Witness (16) in Algebra (13)–(14), transported
by Matching (7). To distinguish the original
fixed-ratio parameters write $h^1$ for its fixed
slot weight, $a_0^1$ for its reference spacing,
$\beta_0^1$ for its fitted reference coupling
parameter and $K_\infty$ for the limit of Witness
§6. The modulus of the scalar multiplying
$\varphi$ in the limit of
$a_N\mathsf M_+[g]/\beta_N$ is
$$
  \frac{(h^1)^2K_\infty}{(a_0^1)^3\beta_0^1}
                 =\frac1{\sqrt{3\mathfrak b}},                    \tag{4}
$$
where $\mathfrak b$ is the charged two-point
coefficient of Witness (19). The other chirality
has the same modulus.

Indeed let $L_1$ and $N_1$ be the original
ratio and depth at the common spacing. On the
two-dimensional charged block the forward
product of the singleton matrices $M_j$ of
Witness is
$$
 M_0\cdots M_{N_1-1}
  =L_1^{-3N_1}
    \frac{\beta_N}{\beta_0^1}\,K_{N_1}\mathsf G_{N_1},
$$
using the finite products of Witness (15), §6.
Matching (1) represents a field on reference
vector $v$ by the bare coefficients
$a_N^4(h^1)^{-2}(M_0\cdots M_{N_1-1})^{-1}v$.
The bare factor $a_N/\beta_N$ therefore yields
the original vector
$$
 \frac{(h^1)^2K_{N_1}}{(a_0^1)^3\beta_0^1}\,
             \mathsf G_{N_1}v_+
$$
when the ordered pair is written in the same
coordinates as $v_+$ of Witness. Converting a
field-order pair to an operator pair supplies
$\mathrm i^2=-1$ if the latter coordinates are
used, by Reflection (13). This sign is common
to the two chiralities. It does not enter (4).
We keep the actual field-order test in (6).

For the convergence of these finite products
first stop both at fixed $q$. The tails of
$\mathsf G$ have the uniform bound of Witness
(2), (15). The difference of logarithms for
$K$ is bounded by Witness (3), uniformly down
to the chosen $q$. These bounds go to zero as
$q$ increases. Thus the finite-depth products
converge in the stated successive limits,
including at each selected period. The final
equality of (4) is precisely Witness (22).
In particular the two scalar limits are
nonzero.

## 3. Solving for the trace coefficient before passing to the limit

Let $g$ be a compact spinor test, factoring off
a fixed component if preferred. Take $f$ equal to
one on a neighborhood of its support. Choose a
separated local spectator $W$ outside the support
of $f$. Write $J_{\mu,N}(\partial^c_\mu f)$ for
the sum with the Euclidean metric and the physical
central derivative of Parts (1). With the same
test component on both sides put
$$
 \begin{aligned}
 A_{d,N}&=\omega_{d,N}\left(
       J_{\mu,N}(\partial^c_\mu f)
             \frac{a_N}{\beta_N}\mathsf M_+[g]\ W\right),\\
 B_{d,N}&=\omega_{d,N}\left(
       \gamma_\mu\bar J_{\mu,N}(g)\ W\right).
 \end{aligned}
$$
Here $g$ smears the scalar site polynomial and
contracts the component of the enclosing current
in the first line. In the second it contracts
the spinor after the gamma trace. The spin
transition on the enclosing profile uses the
same local lift. Both tests have limits, since
the derivative of $f$ and $g$ have separated
supports. In particular $\partial^c f$ stays
separated and converges smoothly. Use (4) and
Matching for the bilinear and Matrix (1)–(2)
for the currents.

Multiply Contact (1) by $Z_N$ and move the
divergence to the other side, using
$\operatorname{div}_N(\hat u;f)/(a_N\Lambda_N)
=-J_{\mu,N}(\partial_\mu^c f)$. Thus the
coefficients of the equations are $-Z_N$
and $Z_Nq_N$, and each remainder has coefficient
$Z_N$. Contact (3) and $q_N\to1$ give
$$
 \begin{aligned}
 A_{d,N}
    &=(2+o(1))\frac{Z_N}{\beta_N}
        \omega_{d,N}([\gamma(F)X_+](g)\ W)+o(1)\\
    &=(1+o(1))\frac{k_1}{\beta_N\overline{\hat u_2}}
                                    B_{d,N}+o(1).                 \tag{5}
 \end{aligned}
$$
The second line uses (3). Its denominator is
nonzero eventually by Parts. The first $o(1)$
in the second line is a *relative* error. No
bound on the ratio has been used in absorbing
the six errors into this factor.

Select the test so that $B=\lim_d\lim_N B_{d,N}$
is nonzero. Its existence was proved after (3).
The corresponding $A=\lim_d\lim_N A_{d,N}$ is
also nonzero. Indeed the limiting current $J$
is a nonzero multiple of the transported older
one by Line. Use the anomaly coefficients
$r,\bar r$ in Algebra (17) for this pair of
currents and the normalization (4) of the
test relative to $\varphi$. For
$\Lambda_\alpha=\mathsf q_\alpha\varphi$ in
Algebra (14), $\mathsf q$ meaning enclosure by
$J$, the trace is
$$
 \begin{aligned}
 (\gamma_\mu\bar J_\mu)_\beta
 &=\bar r\operatorname{tr}_{-}(CC^{-1})\,\Lambda_\beta
   =2\bar r\,\Lambda_\beta .
 \end{aligned}
$$
In this component formula $\beta$ is a plus
spinor component and dotted labels are minus.
The trace is on the minus Weyl block. The
first equality uses $t^\mu=\gamma_\mu C^{-1}$
of Algebra (3). In its component order the
two dotted slots of $\bar J$ are the vector
slot followed by the spinor slot. The symmetric
part drops out against $C$. By (17) the
antisymmetric part uses $C^{-1}$ in the
reversed order, giving the displayed trace.
The undotted equation is
$\gamma_\mu J_\mu=2r\bar\Lambda$.
The two anomalies are nonzero by Algebra,
Theorem 3. Thus (4) and the definition of the
enclosure show $|A|=|B|/(2|\bar r|\sqrt{3\mathfrak b})$.

Both test limits are nonzero also at each
sufficiently large selected period. At that
period $|B_{d,N}|$ is bounded below eventually.
Equation (5) first bounds the ratio on its right
and then determines it. In the same order
$$
   \boxed{\displaystyle
      \lim_d\lim_N\frac{\beta_N\overline{\hat u_2}}{k_1}
                      =\frac{B}{A}.}                              \tag{6}
$$
This proves (2) and fixes the phase in the
literal finite tests. The quotient is independent
of the nonzero test. The two-sided bound also
follows using only the corresponding nonzero
scalar in (4), before substituting its value.

## 4. Evaluating the magnitude

In the reflected pair of currents $|r|=|\bar r|$.
For completeness reflect the two spin-trace
relations after (5). The gamma identity proved
before (3) intertwines the spin frame of
one trace with that of the other. The vector
sign cancels against the reflected index.
The same frame acts on the current enclosing
the reflected bilinear, since the derivative
has the reflected vector sign. The bilinear
has at most a unit phase by Plane (3),
$(C\gamma_4)^T C(C\gamma_4)=-C$ and order
reversal. The charged block comparison of
Witness and Matching intertwines this
reflection. Reversal through the even
bilinear has positive graded sign. Hence
the two nonzero proportionality factors have
equal magnitude. This argument fixes the
relative magnitudes of the two currents
even if their normalization differs from
the one used in Trace.

Under separate nonzero rescalings of $J,\bar J$,
$r$ is multiplied by their ratio and $\bar r$
by its reciprocal, since $\bar\Lambda,\Lambda$
are obtained by the opposite enclosures.
Thus Trace (1), Theorem 2, applies to their
product. Taking moduli in (6) gives
$$
 \begin{aligned}
 \left|\frac{B}{A}\right|^2
    &=4|\bar r|^2\,3\mathfrak b
      =12|r\bar r|\mathfrak b
      =12\frac{3}{16\pi^4}
      =\frac9{4\pi^4},\\
 \frac{|\hat u_2/\hat u_1|}{g_0^2}
    &=\frac14\left(1-\frac{2\kappa}{\beta_N}\right)
         \left|\frac{k_1}{\hat u_1}\right|
                        \beta_N\left|\frac{\hat u_2}{k_1}\right|.
 \end{aligned}
$$
Now $\hat u_1/k_1\to1$ by Breaking (9).
This proves (1). In particular the current
factor in Parts (11) on the gamma trace
divided by the one on $S$ has growth bounded
above and below by positive constants times
$\beta_N$. There is no estimate here on the
other three directions of the five-coordinate
transport.
