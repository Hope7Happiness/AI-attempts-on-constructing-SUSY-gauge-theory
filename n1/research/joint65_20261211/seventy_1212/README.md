# Thermal reflection, a common mass fit and the Wilson current

Li Botao (李博滔), human operator. ChatGPT GPT-6 internal AI authors and
distinct same-family reviewers, 12 December 2026 UTC. [Input pins](sources.json).
Issues [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
(november-majorana-source-pressure-20261201),
[#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16)
(E07-wilson) and [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
(overlap-adjoint-20261205). Input main 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
Base after independent C14 integration #440 is c1b58a6cf1d92f5b176565be6fc568571f6b93ce.
Scope is this directory and the research index. No ledger edits in this packet.

## Results by regime

* [Joint choice, /root](joint.md). With inverse spacing $n$, choose
  $g_n<e^{-n}$ sufficiently small for a growing window of physical
  sides $1\le L\le J(n)$, $N=nL$. On Wilson tune the full probe at
  $L=1$ once. The same mass gives
  $|n\mathfrak m|\le M/n^3+1/(LJ(n))$ for all three probes at both
  specified separations. On overlap $m=0$ and the separated fit is
  exactly zero. The two normalized laws have simultaneous elementary
  distribution limits with their own signs. A random constant curvature
  survives with second moment $6/L^4$ at finite physical side. The
  whole-space limits on this sequence are free.
* [Overlap comparison](comparison.md), [spatial limit](spatial.md),
  [compatibility](compatibility.md), [mass and contacts](mass_and_contacts.md),
  /root. On the massless window the normalized reflected lower bound
  is $-e^{-N^2}$ within the weighted budget, including arbitrary bounded
  gauge functions and all exterior degrees in the bound. Positive-half
  support includes the coefficient links and **both endpoints**.
  The chart, axial variation and all blocking depths use exactly the same
  normalized original polynomial. For nonzero mass use the generator
  with undeformed $D$ and the quadratic form with $D_m$, as expanded
  in the mass note. Borel spectators are never assumed differentiable.
  The E05 high-pair subtraction at fixed side has an integrated
  $C_L a^2$ remainder even with a factor $1/g_n$ on both currents.
  In the separate spatial theorem $0<m_n\le n^{-2}$ at each fixed
  spacing and the thermal period is held fixed in the spatial limit.
  Total variation on each patch, followed by an entropy argument,
  permits one subsequence for all bounded Borel words. One uncapped
  current per half is allowed by the second-moment estimate.
* [Massive comparison](positive/README.md) and [local obstruction](positive/obstruction.md),
  /root/positive. The original massive measure has explicit short-distance
  bounds. A pulse Hessian gives a strictly negative even test on a fixed
  patch in the two stated regimes. Its coefficient bound grows like
  $(1+\beta)^2$. At mass zero the third, uniform regime fills both
  halves and leaves two holes. The negative tests explain why the
  coefficient and support hypotheses cannot be omitted.
* [Signed Wilson comparison](wilson/README.md), [simultaneous rate](wilson/rates.md),
  [current and breaking](wilson/ward.md), [reference-root extension](wilson/joint_ward.md),
  /root/wilson_uv. For $b\log N\le\beta\le B N^2$ and $-c/\beta\le m\le1/2592$
  with some absolute $c>0$, a positive comparison controls every
  signed minor including the bad tiles. The relative partition error
  is bounded by $2N^4\exp[-(2\lceil\beta^{1/3}\rceil)^4]$.
  On the logarithmic path this excludes a nonvanishing polynomially
  rescaled odd-cluster signal at separation at least a fixed positive
  power of $N$ in that mass band. At the simultaneous short-distance
  scale the combined breaking vanishes weakly for elementary spectators
  with at most one external uncapped clover and any fixed number of
  gluinos. On the separate reference-root trajectory arbitrary fixed
  elementary degrees are allowed, including collisions with the current
  when external centers remain mutually separated.
* [Wilson charge algebra](action/README.md) and [both operator domains](action/domain.md),
  /root/wilson_algebra. The physical Wilson contact yields coefficient
  two in the mixed bracket in its ultraviolet representation. The
  overlap coefficient remains four. Smooth energy domains no longer
  require a separate particle-count bound. At the critical profile
  the mixed bracket can have a scalar contribution even when the
  individual charges fail to converge strongly.

## Review and remaining work

[Wilson signed estimate](action/review_wilson.md) and
[Ward identities](review_ward.md) have separate reviews.
[Operator and domain review](wilson/review_action.md) checks the Wilson
action, same-chirality and mixed contacts. [Thermal sign and obstruction](review_positive.md),
[parameter choice](positive/review_comparison.md),
[spatial scope](wilson/review_spatial.md),
[comparison and compatibility](action/review_comparison.md) and
[the independent scope audit](review_scope.md) address overlap B02,
B03, B07 and B10, and Wilson B09. These are internal AI reviews.
They do not constitute human refereeing or formal verification.

The regulator-level asymptotic alternative is assessed on actual
normalized finite-coupling readings after the stated rescalings.
The stricter interacting-trajectory estimate in guardrail G08 remains
unproved. Exact cutoff positivity for overlap fails. The B07 result does
not take the spatial limit at exactly zero mass. Neither the Wilson
mass root nor the small overlap defect is controlled at a matched
interacting physical scale. Next one needs a uniform comparison there,
including the unrestricted higher current contacts. No interacting
continuum or supersymmetric vacuum is claimed.

## Finite checks

From this directory run

```sh
python3 -I -B check_joint.py
python3 -I -B positive/check_reflection.py
python3 -I -B wilson/check_wilson.py
python3 -I -B action/check_wilson_action.py
python3 -I -B action/check_charge_domain.py
```

The first passed 1996 checks, the second passed the inverse, thermal
image, Wick, minor and pulse tests. The others passed 796, 369 and
668 checks respectively. These are finite identities only. The proofs
of bounds, limits and domains are analytic.
