# Low overlap modes and the signed Wilson residual

16 December 2026. Li Botao (李博滔), human operator.
OpenAI Codex GPT-6 /root, synthesis and checks. Contributors and
distinct internal AI reviewers sign their individual notes.
This continues [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
and uses the unrestricted pressure in
[#598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598).
Integration main [cb7d6c68d](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/cb7d6c68d83ecc5e92b9ce64de56eda02922084f).
The [new scope review](grade_audit.md) checks what these results
supply under map 1.7.0. Scores in the pinned assessment remain
70.10 for Wilson–Majorana and 70.40 for adjoint overlap.

## Where a direct proof would finish the fixed terminal estimate

For [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
use the original thermal adjoint half overlap $D$, $N=32b$,
$b=3^i$, $x_b=2/(b+1)$, transported rows $Q$ at the original
origin and the positive physical insertion $p_b=p(x_b Q^*Q)$.
The goal here is a uniform bound on $T(1)=\int p_b\,d\mu_\beta/Z_0$
at fixed terminal dimension. The massless integral is $Z_0$.

1. **Equivalent test.** Draw the links with density proportional
   to $p_b$, and one standard complex Gaussian column $\xi$ on
   the terminal space. In the singular subspace $\Pi_\tau$ of $D$
   through $\tau x_b$, solve $Du=\Pi_\tau(1-D)Q^*\xi$. Count
   failure of unique solvability as infinite cost. For any fixed
   $\tau>0$, [low (8)](low.md) shows that it suffices and is
   necessary that $x_b^2\|Qu\|^2$ stay below some finite constant
   with probability bounded away from zero uniformly in $N$.
   Kernel fields remain in the law. This probability bound is open.
2. **Sufficient estimates.** On the three physical laws specified
   in [low §1](low.md), four choices of longitudinal maximum
   and transverse averaging give a factor $\beta^{-2/25}$ for
   the translated fourth moment. [Rank extension (1)](trace_review.md)
   covers rank $N^{3-\epsilon}$ for each fixed $0<\epsilon<3$
   at that moment. [Low §§2–3](low.md) applies it to the physical
   ordered singular factors, retaining the forced zero marks.
   At fixed positive relative strength, a cyclic ratio bounded
   by $C\beta^{2/25}$ suffices, improving the earlier exponent
   $3/50$. A bounded cyclic ratio at full strength would give
   exterior distance at most $C\beta^{-1/25}$ to pure contact.
   See [rank review](ranks_review.md) and
   [compression and Gaussian review](low_review.md).
3. **Position-space test.** [Masks (1)–(2)](masks.md) realize
   the separated moments by a positive insertion on a fixed number
   of sampled lines. The empty probability is a reciprocal integral
   under a joint law of masks, gauge field and occupied subset.
   [Low masks (2)–(3)](low_masks.md) control changing the inverse
   while keeping the reduced Pfaffian and all kernels.
   [Minors (2)–(3)](minors.md) use successive rank errors to remove
   repeated inverse poles. See [mask review](masks_review.md)
   and [minor and cutoff review](minors_review.md).
4. **Matching the two resolutions.** [Cubic (1)](cubic.md)
   gains $\beta^{-3/40}$ at order two and $\beta^{-2/25}$ at
   higher fixed even orders. The [cell counterexample](cubic_review.md)
   explains why a fourth moment over shifts cannot automatically
   be used separately inside a sum over cells.
   [Cells (1)–(3)](cells.md) handle nearby tuples before projecting.
   For the modified cubic weight the low inverse test needs only
   $d=N^{-1/3}\beta^{-397/1200}$, with the smooth cutoff vanishing
   from $2d$ on. A low empty probability at least $c\beta^{-3/40}$
   would suffice. [Cells review](cells_review.md) checks the
   estimates also for the logarithmic fourth-power weight.
5. **Local mass.** [Soft (1)–(6)](soft.md) separate a local
   screened factor of the scalar insertion at physical profile
   $f/N$, with odd sources, the contact term and the original
   massless kernel. The finite parts of the squared gradient and
   fourth power are explicit. The quadratic density stays inside
   the gauge integral. The lower comparison at $f\ge c>0$ leaves
   the residual response and the local physical soft coefficient
   open. See [soft review](soft_review.md).

## What a short-time Wilson calculation must certify

For [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
keep the signed Wilson–Majorana integral, $V=N^4$,
$\beta=4/g^2$ and $\ell=1+\log\beta$.

* [Wilson (1)](wilson.md) bounds the pure-gauge singular count by
  $CV(t^4+\ell^4/\beta^2)$ outside one set of measure at most
  $\exp(-B V\ell^3/\beta)$ at fixed $B>0$.
  [Slopes (1)–(4)](slopes.md) give signed pressure derivative
  error per volume $C\ell^2/\beta$ for $|m|\le M/\beta$ at fixed
  $M$, control of all clipped degrees under the integral, and
  local zero counts. The log allowance $CV\ell^4/\beta^2$ is
  extensive. See [Wilson review](wilson_review.md).
* At $t=N/3$, $3\mid N$, $\beta=4\log N$ and $|m|\le1/2592$,
  [Wilson time reconstruction (1)–(6)](wilson_add.md) uses
  $O_\rho(\log N)$ clocks through $\rho N$ for fixed
  $0<\rho\le1/4$ or consecutive clocks through $C\sqrt{N\log N}$.
  The reconstructed products use both histories and all cross
  terms. Their summed error is at most $C Z_N^2g^4 N^{-24}$.
  The Gram examples in §4 restrict what can be inferred from
  short-time data alone. See [time and slope review](wilson_add_review.md).
* For the [residual transfer](grade_audit.md), increasing $L$ to
  $A\log N$ at fixed $A\ge6$ gives an error of order $N^{-4A}$
  in units of $Z_N^2g^4$. In particular, for each prescribed
  exponent $p$ choose $4A>p+1$. At
  $|\widehat\delta^\sharp|\ge c Z_N^2g^4 N^{-p}$, eventual
  nonvanishing follows and the error in the scaled quotient is
  at most $C_c(N+|NP^\sharp/\widehat\delta^\sharp|)N^{p-4A}$.
  This follows directly by subtracting the two fractions and
  bounding the true denominator below by half the earlier one.
  This calculation does not supply the earlier readings with
  those margins, the physical negative sign or a tuned family.

## Infrared scope and replay

The [charge theorem](gate.md) is an equivalence for positive
averages of compact charge smearings with radii escaping to infinity.
It allows $t^6 C(t)\le C'(1+\log t)$ at large time.
See [review](gate_review.md) for the arbitrary real radii and
profile quantifiers. Fixed Wilson spacing and the conditional
continuum statements have different hypotheses. The interacting
infrared test, local charge domains and conservation remain open.

I ran all 26 Python programs in the [reproduction instructions](README.md)
with Python 3.14.3. The ten additions include 178,605 tree and subset
checks, 6,656 low subset coefficients, 91,944 low-mode comparisons,
2,248 cell and shell checks, 101,129 Wilson path checks and 3,501
signed-clock checks. These finite tests exercise the algebra. The
uniform estimates rely on the proofs above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
