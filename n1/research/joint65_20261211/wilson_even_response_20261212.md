# Original signed Wilson state: connected mass response controlled by pressure curvature

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/wilson_mass_response. Date: 12 December 2026, Asia/Shanghai.
Input main: bd90f3b276f005664e51824c187ce37bf34cb9d9.
Workstream: Issue 134, with the existing Issue 270 C14/C18 interface.
Output scope: this note and its accompanying exact checker and receipt in
the existing joint65_20261211 directory. No ledger or acceptance change.

## 1. Claim and exact original conventions

Keep the original four-dimensional SU(2) Wilson gauge integral, one full
adjoint Majorana field, periodic gauge and spatial spin boundaries,
antiperiodic temporal spin, the complete temporal holonomy integral, and
the canonical Berezin normalization. Let the temporal period \(N_t\) be
even, \(N_t\ge2\), and let \(V=N_tV_s\), with \(V_s\) the number of spatial
sites. The gauge coupling satisfies \(\beta>0\), and the real bare mass
satisfies \(m>-1\). Every original occupation sector and physical state
remains present.

Use the existing kinetic-centered transfer \(T_m\), its strictly positive
thermal partition \(Z_m=\operatorname{Tr}_{\mathrm{physical}}T_m^{N_t}\),
and its full normalized state
\(\rho_m=T_m^{N_t}/Z_m\), as in [the earlier state response][state].
Use the existing logarithmic mass \(\tau=\log(1+m)\) and the complete
scalar insertion
\(\Sigma=\tfrac12\sum_x\lambda_x^TC\lambda_x\), as in
[mass convexity][convexity]. The trace norm is the sum of singular values.
The semicolon in \(\langle\Sigma;\Sigma\rangle_m\) denotes the original
connected expectation, with its original signed denominator.

The new full-state estimate is

\[
\boxed{
\|\partial_\tau\rho_m\|_1^2
\le \partial_\tau^2\log Z_m
=(1+m)^2\langle\Sigma;\Sigma\rangle_m
 -(1+m)\langle\Sigma\rangle_m.}
\tag{1}
\]

The right side is nonnegative. Its scalar contact is part of the formula;
the signed mass covariance alone need not be nonnegative.
Equivalently,

\[
\boxed{
\|\partial_m\rho_m\|_1^2
\le \langle\Sigma;\Sigma\rangle_m
       -\frac{\langle\Sigma\rangle_m}{1+m}.}
\tag{2}
\]

Both formulas refer to the original physical state. No absolute-Pfaffian
normalization or field restriction is used. The earlier bound
\(\|\partial_m\rho_m\|_1\le3V/(1+m)\) remains available independently.
The constant one in (1) is optimal for the transfer-polynomial hypotheses,
as the exact two-state example in section 5 shows.

For \(-1<m<m'\), retaining the actual endpoint scalar response gives

\[
\begin{split}
\|\rho_{m'}-\rho_m\|_1^2
&\le
\log\frac{1+m'}{1+m}
\left[-(1+m')\langle\Sigma\rangle_{m'}
       +(1+m)\langle\Sigma\rangle_m\right]\\
&\le 6V\log\frac{1+m'}{1+m}.
\end{split}
\tag{3}
\]

In particular the independently valid bounds combine as

\[
\boxed{
\|\rho_{m'}-\rho_m\|_1
\le\min\left\{
2,\;
3V\log\frac{1+m'}{1+m},\;
\sqrt{6V\log\frac{1+m'}{1+m}}
\right\}.}
\tag{4}
\]

At a mass where the logarithmic pressure curvature per site is bounded,
(1) has a square-root volume cost. No uniform curvature bound at an
interacting critical mass is assumed or inferred.

## 2. The positive transfer polynomial supplies the exact contact inequality

[Mass convexity][convexity], sections 1–2, gives on the full physical
Hilbert space

\[
T_m=\sum_{j=0}^{6V_s}e^{j\tau}(T_m)_j,
\qquad (T_m)_j\ge0.
\tag{5}
\]

Here \((T_m)_j\) denotes the mass-independent coefficient called
\(\widetilde{\mathcal T}_j\) in that source, restricted to the unchanged
physical Hilbert space. Equation (5) comes from the complete hole
exterior factor of the original slice density, followed by the unchanged
pairing, spatial gauge weight and kinetic congruences. In particular
it includes every mass contact and every unoccupied-mode coefficient.
The coefficient notation does not mean differentiation of \((T_m)_j\).

The coefficients are positive trace-class operators. At \(\beta>0\),
\(T_m\) is injective, and the earlier state-response proof establishes
the required bounded extensions of relative quadratic forms. Directly
from (5),

\[
0\le\partial_\tau T_m\le6V_sT_m,\qquad
0\le\partial_\tau^2T_m\le(6V_s)^2T_m.
\tag{6}
\]

For full Hilbert-space vectors \(f,g\), without restricting either vector,

\[
\begin{split}
&\langle f,\partial_\tau^2T_m f\rangle
 -2\operatorname{Re}\langle f,\partial_\tau T_m g\rangle
 +\langle g,T_m g\rangle\\
&\qquad=\sum_{j=0}^{6V_s}e^{j\tau}
 \|(T_m)_j^{1/2}(jf-g)\|^2\ge0.
\end{split}
\tag{7}
\]

The bounded relative forms in (6) and (7) imply the Schur-complement
inequality

\[
\boxed{
T_m^{-1/2}(\partial_\tau^2T_m)T_m^{-1/2}
\ge
\left[T_m^{-1/2}(\partial_\tau T_m)T_m^{-1/2}\right]^2.}
\tag{8}
\]

For completeness, first use (7) on the dense ranges where the inverse
half powers exist. Completing the square in the second vector gives
the bounded operator inequality (8); continuity extends it to the
whole physical Hilbert space. No lower spectral gap for \(T_m\) is needed.

Reuse the centered bounded insertion \(B\) from the trace-norm argument
in [the earlier state response][state], now with differentiation in
\(\tau\):

\[
B=
T_m^{-1/2}(\partial_\tau T_m)T_m^{-1/2}
 -\frac{\partial_\tau\log Z_m}{N_t}1,
\qquad B=B^\dagger,\qquad
\operatorname{Tr}_{\mathrm{physical}}(\rho_mB)=0.
\tag{9}
\]

The full product rule gives two exact formulas:

\[
\partial_\tau\rho_m
=\sum_{j=0}^{N_t-1}
\rho_m^{(j+1/2)/N_t}B
\rho_m^{1-(j+1/2)/N_t},
\tag{10}
\]

\[
\begin{split}
\partial_\tau^2\log Z_m
={}&N_t\operatorname{Tr}_{\mathrm{physical}}\rho_m
\left\{
T_m^{-1/2}(\partial_\tau^2T_m)T_m^{-1/2}
-\left[T_m^{-1/2}(\partial_\tau T_m)T_m^{-1/2}\right]^2
\right\}\\
&+N_t\sum_{k=0}^{N_t-1}
\operatorname{Tr}_{\mathrm{physical}}
  (\rho_m^{k/N_t}B\rho_m^{1-k/N_t}B).
\end{split}
\tag{11}
\]

In (11), the distinct-slice derivative terms give \(k=1,\ldots,N_t-1\).
The \(k=0\) term restores the squared relative first insertion. The
remaining first line contains the entire same-slice second derivative,
and the centering subtracts \((\partial_\tau\log Z_m)^2\) exactly.
By (8), the first line of (11) is nonnegative. It has not been discarded
from the identity.

The prior [signed mass-curvature calculation][curvature] already proves
the corresponding exact second-derivative identity in the additive mass
variable and bounds its contact by \(6V/(1+m)^2\). That result is credited
as an input. The positive polynomial in logarithmic mass supplies (8);
this is the stronger contact statement needed for (1).

## 3. Full trace-norm control, with the sharp constant

For every bounded self-adjoint \(B\), every density \(\rho_m\), and
\(0\le s\le1/2\), the Schatten Cauchy–Schwarz calculation in the earlier
state proof gives

\[
\|\rho_m^sB\rho_m^{1-s}\|_1^2
\le
\operatorname{Tr}_{\mathrm{physical}}
 (\rho_m^{2s}B\rho_m^{1-2s}B).
\tag{12}
\]

Indeed factor off \(\rho_m^{1/2}\) on the right. The squared
Hilbert–Schmidt norm of the other factor is exactly the displayed
trace. Taking adjoints handles \(s\ge1/2\).

Each trace
\(\operatorname{Tr}(\rho_m^sB\rho_m^{1-s}B)\) is nonnegative and symmetric
under \(s\mapsto1-s\). Its midpoint convexity follows directly from
Hilbert–Schmidt Cauchy–Schwarz:

\[
\begin{split}
&\operatorname{Tr}
  (\rho_m^{(s+t)/2}B\rho_m^{1-(s+t)/2}B)\\
&\quad\le
\sqrt{\operatorname{Tr}(\rho_m^sB\rho_m^{1-s}B)
      \operatorname{Tr}(\rho_m^tB\rho_m^{1-t}B)}\\
&\quad\le\tfrac12\operatorname{Tr}(\rho_m^sB\rho_m^{1-s}B)
       +\tfrac12\operatorname{Tr}(\rho_m^tB\rho_m^{1-t}B).
\end{split}
\tag{13}
\]

The first line is the Hilbert–Schmidt inner product of
\(\rho_m^{s/2}B\rho_m^{(1-s)/2}\) and
\(\rho_m^{t/2}B\rho_m^{(1-t)/2}\), after cycling the trace. These
operators are Hilbert–Schmidt, including the endpoints, because \(B\)
is bounded and \(\rho_m\) is trace class. This proof uses no
finite-dimensional replacement of the physical space.

Pair the adjoint terms \(j\) and \(N_t-1-j\) in (10), apply (12), and
then apply ordinary Cauchy–Schwarz to the \(N_t/2\) nonnegative terms.
The result is

\[
\|\partial_\tau\rho_m\|_1^2
\le2N_t\sum_{j=0}^{N_t/2-1}
\operatorname{Tr}
\left(\rho_m^{(2j+1)/N_t}B
      \rho_m^{1-(2j+1)/N_t}B\right).
\tag{14}
\]

Apply (13) between each pair \(2j/N_t,(2j+2)/N_t\), and sum.
The endpoint traces at zero and one agree. Consequently

\[
\begin{split}
&2\sum_{j=0}^{N_t/2-1}
\operatorname{Tr}
\left(\rho_m^{(2j+1)/N_t}B
      \rho_m^{1-(2j+1)/N_t}B\right)\\
&\qquad\le
\sum_{k=0}^{N_t-1}
\operatorname{Tr}
\left(\rho_m^{k/N_t}B\rho_m^{1-k/N_t}B\right).
\end{split}
\tag{15}
\]

Equations (8), (11), (14) and (15) prove (1).
Finally the original negative Majorana exponent gives
\(\partial_m\log Z_m=-\langle\Sigma\rangle_m\) and
\(\partial_m^2\log Z_m=\langle\Sigma;\Sigma\rangle_m\).
Since \(\partial_\tau=(1+m)\partial_m\), its product rule gives exactly
the scalar contact in (1) and proves (2).

## 4. Integrated connected response and the thermodynamic susceptibility

Integrating (1) and using the already proved
\(0\le\partial_\tau\log Z_m\le6V\) gives the exact bound

\[
\int_{\log(1+m)}^{\log(1+m')}
 \|\partial_\tau\rho_{e^\tau-1}\|_1^2\,d\tau
\le
-(1+m')\langle\Sigma\rangle_{m'}
 +(1+m)\langle\Sigma\rangle_m
\le6V.
\tag{16}
\]

Integrating the state derivative in trace norm and applying
Cauchy–Schwarz proves (3). The entire original signed normalization
subtraction has been retained.

There is a uniform exceptional-mass statement at each finite regulator.
For any interval \(I\) of logarithmic masses and every \(a>0\), where
\(|\cdot|\) means Lebesgue measure in \(\tau\),

\[
\left|
\left\{\tau\in I:
 \|\partial_\tau\rho_{e^\tau-1}\|_1^2>aV\right\}
\right|\le\frac6a.
\tag{17}
\]

This follows from (16) by integration over the displayed set.
The exceptional set can depend on the regulator. Equation (17) does
not locate a fixed supersymmetric Ward root or choose one common
mass at every cutoff.

The fixed-bare-parameter pressure theorem in [PR 451][pressure] proves
locally uniform convergence in \(\tau\) of
\(V^{-1}\log Z_{e^\tau-1}\) to the actual original pressure, both at fixed
even temporal period \(N_t\ge4\) with spatial periods at least three
tending to infinity and along
every jointly diverging sequence of even temporal periods and spatial
rectangles. Convexity gives the positive finite mass-response measures

\[
\frac1V
\left[(1+m)^2\langle\Sigma;\Sigma\rangle_m
      -(1+m)\langle\Sigma\rangle_m\right]d\tau,
\qquad m=e^\tau-1.
\tag{18}
\]

Their total mass on the whole real \(\tau\) axis is at most six.
For every twice continuously differentiable compactly supported
test function \(f\), integration by parts twice gives

\[
\begin{split}
&\lim
\int_{\mathbb R}
 f(\tau)\frac{\partial_\tau^2\log Z_{e^\tau-1}}V\,d\tau\\
&\qquad=
\int_{\mathbb R}
 f''(\tau)p_\infty(\beta,e^\tau-1)\,d\tau.
\end{split}
\tag{19}
\]

Use \(p_{N_t}\) instead of \(p_\infty\) for the fixed-time limit with
\(N_t\ge4\). The finite-state inequalities (1)–(17) also hold at \(N_t=2\);
no \(N_t=2\) pressure-limit extension is imported here.
Thus (18) converges weakly against compactly supported continuous
tests to the second distributional derivative of that actual pressure:
the uniform mass bound extends (19) from smooth tests by uniform
approximation. At a pressure kink its atomic mass is exactly the jump
of the one-sided first derivatives. No existence of such a kink is
asserted. Pointwise convergence of the second derivatives is not needed
and does not follow from this argument.

For a fixed bounded physical observable, trace duality and (1) control
its connected mass response by its operator norm times
\(\sqrt{\partial_\tau^2\log Z_m}\). This includes every bounded even
physical insertion already realized on the full common Hilbert space.
For a mass-dependent insertion, the derivative of that insertion must
be added exactly as in equation (13) of [the earlier state proof][state].
The mass derivative of a full source map, temporal clover placement or
contact cannot be omitted.

## 5. Optimality, finite checks and acceptance boundary

The abstract positive transfer polynomial
\[
T_m=\begin{pmatrix}1+m&0\\0&1\end{pmatrix}
\]
is an exact two-state optimality example, not a replacement for the
physical gauge theory. At \(m=0\),
\[
Z_m=(1+m)^{N_t}+1,\qquad
\|\partial_\tau\rho_m\|_1^2=N_t^2/4
=\partial_\tau^2\log Z_m.
\tag{20}
\]
It also shows why omitting the scalar contact is false: for \(N_t=2\)
at \(m=0\), \(\partial_m^2\log Z_m=0\), while
\(\|\partial_m\rho_m\|_1^2=1\).

The accompanying checker passed 1,795 exact assertions using rational
arithmetic only. Run it from the repository root:

    python3 -I -B n1/research/joint65_20261211/wilson_even_response_20261212_check.py

It writes wilson_even_response_20261212_receipt.json and
tests noncommuting positive transfer coefficients, the complete ordered
first and second product derivatives, the contact inequality (8),
the sharp state-norm bound, the midpoint/trapezoid comparison, equality
in (20), and the failed contact-free statement. These are finite
algebraic tests of the displayed mechanism. They do not evaluate the
physical SU(2) Haar integral or prove a new cutoff-uniform curvature
bound. The analytic proof is sections 2–4.

The new estimate is a connected original-state response supplier for
C14/C18 and B08. It preserves the earlier pressure theorem's
fixed-bare-parameter scope. Its remaining necessary inputs are the
actual critical-mass control, uniformly normalized complete physical
source realizations and their explicit mass derivatives, and a
susceptibility or endpoint bound strong enough on the moving physical
trajectory. It does not prove the complete even-block source norm or
the next full gauge–Majorana input condition. No status or grade is
raised.

## Immutable source bindings

All four repository files below were read at input
bd90f3b276f005664e51824c187ce37bf34cb9d9.

| Source | Git blob | Exact role |
|---|---|---|
| n1/research/team_20261124/b08/mass_convexity.md | fff2a65b9b06e07de6a0fae4e316beab04e764ea | Sections 1–4: full positive transfer polynomial and scalar slope interval |
| n1/research/stage41_physical_20261125/mass/thermal_state_mass_response.md | 23fdfe029212e1ea07a638a82aeb67a2a63dc7e4 | Sections 1–4: common physical state, bounded relative forms, exact centered derivative and source-map derivative |
| n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md | 893f67f7d8ca929e450324d9ac63a467876355fd | Sections 1–5: actual signed pressure limits and local uniformity in logarithmic mass |
| n1/research/shaoyang-verified-evidence-20261126/C14/c14_signed_mass_curvature_susceptibility.md | ec5b43e002138210b8cece18e0f5eb494203df9d | Prior additive-mass second derivative and worst-case contact comparison; no duplicate claim |

The selected November donor is YM.Massive.Pressure.Ray.Budget and its
pressure theorem, Runs.lean lines 87–94 and 122–135, at
53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7, Git blob
b12a6b350499b95c4c2f7d7b79d8650ce16da347. The full move, budget, jointFit
and pressure declarations and proof were read in the exact copied source
at n1/research/november_majorana_transfer_20261201/signed_pressure_dec12_inputs/Runs.lean,
lines 74–138. Its hypotheses were also audited in section 6 of the pinned
PR 451 source: a nonvanishing analytic extracted
scalar, a complete complex-mass upper budget and a common real lower
budget are required. Equations (1)–(19) are actual real-mass response
estimates. They do not supply those complex analytic hypotheses, a
common selected Ward root or the donor pressure conclusion at that root.
No new Lean build is claimed.

[convexity]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bd90f3b276f005664e51824c187ce37bf34cb9d9/n1/research/team_20261124/b08/mass_convexity.md
[state]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bd90f3b276f005664e51824c187ce37bf34cb9d9/n1/research/stage41_physical_20261125/mass/thermal_state_mass_response.md
[pressure]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bd90f3b276f005664e51824c187ce37bf34cb9d9/n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md
[curvature]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bd90f3b276f005664e51824c187ce37bf34cb9d9/n1/research/shaoyang-verified-evidence-20261126/C14/c14_signed_mass_curvature_susceptibility.md
