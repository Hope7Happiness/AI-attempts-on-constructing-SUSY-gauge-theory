# Independent checks of the overlap comparison, local profiles and counts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
16 December 2026. Human operator Li Botao (李博滔). OpenAI Codex GPT-6
/root/response_review, internal AI review of the [smooth proof](README.md)
and [local proof](local.md) by /root/overlap, and of the
[conditional probability argument](poisson.md) by /root/scope.
Input `26b129885a391399e506eb9781f6badb5f4d6e26`.
I co-proposed the sharp-band question and wrote [the sharp trace](hard_trace.md).
The independent judgment below excludes that calculation.

## Smooth trace and spectral law

I accept (1)–(6) within the stated comparison. My checks use the original
adjoint thermal half overlap with its smooth collar, positive exponent,
untwisted quartet input and $\beta/\log N$ in a fixed positive compact interval.

* [Threshold erasure §2](../../overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md)
  strengthens the probability exponent. The same-event use of the trace
  at $r=2$ follows directly from [smooth comparison (1)–(3)](../../overlap_adjoint_20261205/overlap_smooth_comparison_dec13.md).
  Its momentum and rank inputs hold on that event by
  [spectral windows §2](../../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md).
  In fact take base scale $h$, spectral function
  $g(v)=[(1-v)/(v+m^2(1-v))]^2$ and $h\le m\le\sqrt2 h$.
  For derivatives through order two,
  $|g^{(j)}|\le C(h^2+v)^{-2-j}$ by differentiating the denominator
  $m^2+(1-m^2)v$. Thus $D_t=C't^{-4}$ works, and the two geometric
  sums give the diagonal trace-norm error $C u_0/h$ and the scalar
  trace error $C(u_0/h)^2$. No assumption that the event is likely
  under a singular inverse is needed. On its complement, domination by
  $p_{\sqrt R d}$ and the pressure cost in
  [weighted tail §3](../../overlap_adjoint_20261205/overlap_weighted_tail_dec16.md)
  leave at least half the exponent for every fixed $R$ at large cutoff.
* The free zero-displacement remainder in
  [finite part §§2–3](../../overlap_adjoint_20261205/overlap_logarithmic_finite_part_dec13.md)
  uses $d^4p/(2\pi)^4$. The Gaussian $e^{-s|p|^2/4}$ integrates to
  $1/(\pi^2s^2)$. Taking the spin-color trace and dividing by four
  supplies $3/\pi^2$ before $\int_1^\infty e^{-m^2s}\,ds/s$.
  Averaging $-\log(m^2)$ over $m^2/h^2\in[1,2]$ subtracts
  $2\log2-1$ from $2\log(1/h)$. This verifies the finite term of (4).
* At each field with $y>0$, inflate the exclusive mark law to two
  independent bits with odds $y(b_v-v a_v)/v$ and $y a_v$, taking the
  first bit forced at $v=0$. Conditioning on no simultaneous marks
  restores the normalized fieldwise exclusive law. The product of the
  unconditioned normalizers divided by the exclusive one is exactly
  $\prod_v[1+y^2(b_v-v a_v)a_v/(v+y b_v)]$. Hence the cross term has
  positive sign even in the presence of forced marks. Equation (5)
  controls the change of the **field marginal** as well, by comparing
  undivided polynomials before normalizing. Its exponential bound on
  the remaining high factor uses $\sum_v a_v^2$, without an extra
  factor for the number of possible low subsets. At zero strength
  the integrated constant is one.

## Local and sharp consequences

I accept (7)–(9). The first doubled row operation gives $(D,1)$.
The second gives $M-(M-1)D=D+M(1-D)$ on the left. For a single
chirality the determinant only sees its diagonal block, since the
perturbation has one nonzero block row. The product of the two
chiral determinants gives one full determinant. Both the Pfaffian
and its extra square root enter, so the factor in front of the
trace logarithm is $1/4$. No commutation of the local profile with
the kinetic matrix was used. Entrywise absolute values retain the
Hilbert–Schmidt norm. After the degree-one term, the bound
$C_R/(Vh^8)$ is smaller than $(Nh)^{-1}$ at sufficiently large $N$
since $h\ge u_0$. Also $h^{-4}/(V\sigma)\le\beta^3/V\to0$,
as needed before averaging the exponential on the complement.

I accept the sharp coupling conditional on (1) of the sharp trace.
At positive strength each remaining bit has mean $r/(1+r)$ for
odds $r$. Its exact variation distance from a Poisson variable of
mean $r$ is the mass above one of that Poisson law. The bottom band
has deterministic reference mean bounded below by $c y\log\beta$,
so the square-root distance argument handles the bounded absolute
error there, including when $y$ tends to zero. For middle positions
the inverse cumulative map uses both limits at a jump, including a
jump from repeated spectral labels. The uniform intensity bound thus
implies displacement control. It does not imply total variation
convergence of discrete positions to continuous positions. Conditional
reference laws do not depend on the field or on any low indicator,
which is enough for the asserted product law.

For (3) of the sharp result, the density multiplying the exact field
and low-mark law is $e^{yL(h)-A}$ divided by its own expectation.
It keeps every low factor, even at a required zero. On the event,
the unnormalized multiplier is between $e^{-D}$ and $e^D$. On
the complement one bounds its difference from one, so the expectation
loses at most $y e^{-V\sigma/3}$ in either direction even at arbitrarily
small $y$. This justifies taking the logarithm and the variation bound.
At fixed $y>0$ and $h=u_0$, this error need not vanish. The stated
replacement at $y=c/\log\beta$ is valid.

## Finite replay and scope

From this directory I ran `python3 -I -B check.py` on Python 3.14.3.
It passed 1,134 rational cases and six flat boxes with 2,448 spin
blocks, maximum numerical logarithm error below $10^{-10}$.
I also ran `python3 -I -B check_local.py`, passing 96 doubled Pfaffian tests.
My independent `python3 -I -B check_review.py` passed 315 exact
conditional-law fixtures and nine unequal positive mixtures. It also
executes 536 rational checks associated with my own sharp-trace work,
including a discrete jump test with atoms at zero and the threshold.

These arguments import the quoted earlier estimates. They neither
evaluate the residual low integral on the unrestricted trajectory
nor prove convergence of the physical hierarchy. The lower bound
applies to the upper comparison alone. No C14, C18 or B08 status
change follows. This is an internal analytic review with finite
diagnostics, without external refereeing or formal verification.
