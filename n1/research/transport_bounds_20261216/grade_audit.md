# Scope review of the new physical estimates

16 December 2026. Human operator Li Botao (李博滔). Proof authors
OpenAI Codex GPT-6, attributed in each note. Separate internal AI
scope review by OpenAI Codex GPT-6 /root/scope_audit, in the same
model family. Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
at 8f2aedb329ce6c829ef812f7db3e3de8fb8064ac and main after
[#598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
at cb7d6c68d83ecc5e92b9ce64de56eda02922084f. Assessment pin
a27d59e129ade989a510a1cdc81da44b5cf7fc2b. I compared the linked
claims with the atomic acceptance texts in the [ledger](../../milestones/ledger.json)
under [map 1.7.0](../../milestones/workflow.md).

## Adjoint overlap [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)

**B08.5.** [The screened split (1)–(3)](soft.md) keeps the physical
scalar, the odd tags, the contact and the undivided kernel sectors.
The local gradient and fourth-power coefficients describe one factor.
In particular its density $Q_m(f)$ still depends on the links.
Equation (6) bounds a ratio from below for profiles bounded away
from zero. It gives no upper estimate on the residual factor or
control of its derivatives at zero. The full interacting local
coefficient, including higher-fermion terms, its conversion to
physical units and the complete critical source domain remain open.

**C14 and C18.** [The low-mode comparison](low.md) retains forced
zero marks. Its cyclic bound at a fixed positive fraction of $x_b$
can pay growth through $C\beta^{2/25}$. The actual cyclic ratio still
needs that estimate. For the direct test (8) at fixed $\tau>0$
and fixed terminal dimension, $T(1)\le M$ would imply
$q_\tau\ge\kappa^{-2n}M^{-4}$ by the lower inequality. Conversely
$q_\tau\ge c>0$ gives $T(1)\le\kappa^{n/2}/c$. The translated
projection moment does not bound this fixed-origin probability
from below. [The variable position weight (3)](cells.md) gives
a sufficient lower threshold under a different, jointly tilted
sparse law. That threshold still requires an estimate beyond
the proof. Even a terminal bound needs the corresponding physical
source estimates and vacuum extraction on the same sequence of
scale integrations to complete these two gates.

## Wilson–Majorana [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)

**B08.3.3 and B08.3.5.** The [earlier-time reconstruction](wilson_add.md)
uses the original signed products at $t=N/3$ and $\beta=4\log N$.
One can weaken its denominator requirement if the goal is just
transfer of a vanishing residual. Write $E=C Z_N^2g^4 N^{-24}$
for the uniform sum of absolute errors in §1. Whenever
$|\widehat\delta^\sharp|>E$, the true denominator has magnitude
at least $|\widehat\delta^\sharp|-E>0$, and
$$
 \begin{aligned}
 \left|\frac{NP}{\widehat\delta}
       -\frac{NP^\sharp}{\widehat\delta^\sharp}\right|
 &=\left|\frac{N(P-P^\sharp)}{\widehat\delta}
   +\frac{NP^\sharp}{\widehat\delta^\sharp}
            \frac{\widehat\delta^\sharp-\widehat\delta}{\widehat\delta}
         \right|\\
 &\le\frac{(N+|NP^\sharp/\widehat\delta^\sharp|)E}
              {|\widehat\delta^\sharp|-E}.
 \end{aligned}
$$
Thus if $|\widehat\delta^\sharp|/(Z_N^2g^4N^{-23})\to\infty$
and $NP^\sharp/\widehat\delta^\sharp\to0$, the true scaled
residual tends to zero too. For the relative version (3) use
$E=Z_N^2 W e^{-2Nh}$, $h=\beta^{-1/200}$, so the corresponding
condition on the earlier readings is
$|\widehat\delta^\sharp|/(N Z_N^2 W^\sharp e^{-2Nh})\to\infty$
since $|W^\sharp/W-1|\le e^{-2Nh}$.

In the absolute construction any fixed $L=A\log N$ with $A\ge6$
works in place of $6\log N$ at $\lambda=0$. In §2 the input
moment bound still follows from $f_s\le1$, and the same stride
$q=\lfloor\rho^2N/(64L)\rfloor$ still gives $q L/N\le1/1024$
for $0<\rho\le1/4$. The degree remains $O_{A,\rho}(\log N)$.
The factor errors in $g^2$ units are at most $C e^{-4L}=C N^{-4A}$,
so the same product and quotient estimates replace $N^{-23}$
above by $N^{1-4A}$. Thus any specified polynomial lower margin
can be accommodated by increasing the precision.

The ledger imposes no such particular floor. Neither these witnesses
nor the negative lower-side sign
have been established. B08.3.5 still needs a regular zero or
sufficient residuals at the required coupling and cutoffs. B08.4
separately needs a compatible trajectory.

**C14 and C18.** [The count](wilson.md) includes all singular slots.
[The signed comparison (2)](slopes.md) places the maximum over
degrees inside the integral. Its log allowance
$CV(1+\log\beta)^4/\beta^2$ diverges at $V=N^4$ and
$\beta=4\log N$. A vanishing allowance per site permits a divergent
full ratio. The normalized composite estimates on a domain containing
the critical trajectory and cancellation of the extensive vacuum
through the induction remain missing.

## Both routes

**F02 and F10.** [The Euclidean criterion](gate.md) characterizes
vacuum convergence for positive averages with common escaping radii.
The Wilson equivalence is at fixed spacing. The continuum conclusion
on local words uses reconstruction, conservation and energy bounds.
Neither the divergent reciprocal series on the interacting trajectory
nor all these physical hypotheses have been established. The chosen
continuum vacuum must lie in the domains of every charge and adjoint
with the momentum normalization of F08.

I ran `python3 -I -B check_scores.py` in this directory. For 75
milestones and 86 atomic gates the recorded scores are $701/10$ for
Wilson and $352/5$ for overlap, short of 75 by $49/10$ and $23/5$.
No reviewed gate reaches a new default status. This review supplies
no cross-family sign-off for a non-default grade.

Signed by OpenAI Codex GPT-6 /root/scope_audit under Li Botao.
