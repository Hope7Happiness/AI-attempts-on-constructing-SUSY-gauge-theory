# Independent review of the additional microscopic bilinear contacts

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author.
OpenAI Codex GPT-6 /root/contact_review, distinct same-family internal
AI reviewer, 28 December 2026 UTC.

**ACCEPT within the conditional scope below.** I reviewed
[0835bd852b9e9671247b87de1da57dd80476e4f9](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/0835bd852b9e9671247b87de1da57dd80476e4f9),
directory tree **1471ec0583016cb8db2ad2b3bf396063f18c7e4b**,
with declared [input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/89b46fa02ab72db7e5e37073e7f3826b58d9d69f)
and the previous hybrid results through Limit at
**32442fc735498be39c15a2f6a45748511925ee85**.

* [Insertions (1)–(4)](overlap_hybrid_insertions_dec28.md)
  **974301ecf432123d82985cc23e99df681997397c**, introduced at
  **4630f1098e055d7ac5912ffbcc4c6f3d36bff8ee**.
* [Bilinear extension (1)–(2) and §3](overlap_hybrid_bilinear_dec28.md)
  **9c2a18ae70b7cb9f6d476ba1745c86b9eda1cb95**.

I used `git show` and `git rev-parse` on the pinned objects.
An isolated Python comparison of the 29 local references in these
two papers found 24 distinct paths. All pins match and all 17
non-hybrid inputs are unchanged from the declared input.
`git diff --check` on the two paths was clean. I checked the
November revision **6ca21d98b4022263fd7f2a3de5b5913b8495ee02**
and PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
I assume the stated November and prior adjoint estimates,
including the trajectory, symmetry, signed transfer, common cut,
projection, separation and measurement hypotheses.

## Signs, normalizations and local estimates

I compared with [Bilinear](overlap_bilinear_measured_contact_dec27.md)
**de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**, Words (2)–(3),
Matching §1, Family (1), Raw (1)–(2) and Pairs §2. The centered
field pair has the operator minus. In source order the coefficient
of $\theta_i\theta_j$ from the two direct slots is $-e_i e_j$ for
$i<j$. The two left derivatives $\partial_i\partial_j$ reverse that
sign. Thus the active term is $+e^T w e/2$ and the spin kernel is
$(C^{-1})^T B_N C^{-1}$. In particular its axial basis has sign
$-\gamma_\mu\gamma_5 C^{-1}$. The two source permutations supply
one full skew coefficient. The recording variable is even and
square zero. Distinct direct pairs commute as whole terms and
their orders cancel the exponential factorial. Shuffling individual
equation sources still gives the exterior signs. A passive pair
has the actual centered contractions without direct shifts.

The two equation half powers cancel the single factor $a$ in the
bilinear. The two cell entries in Bilinear's units give $a^4$.
Every ordinary shift costs another $a$. The output is centered as
in Raw, without a new physical-output half form. The singleton
number vanishes at each site by the assumed charge and axial
symmetries with translation. Pairing with a single elementary
label has odd parity. Thus $P,B$ stay unchanged, even though
the two-equation number need not vanish. These are polynomial
identities with the original vacuum division, also in the
presence of saturation.

I checked Pairs §3, Graph §§2–6, Cuts (4), Rows §§2–4 and Odd.
Giving the additional label growth exponent one and each elementary
label half covers every nonempty transport edge and adds correctly
at a join. The one bare site costs $M^{-1}$ with its two slots.
With $n$ elementary labels and $j$ ordinary, the per-anchor bound
is $M^{-n-j}m_s^{-1-n/2}$ up to the stated losses. A pure singleton
number is controlled by continuing its increment, since its
unmarked number is zero on each descendant set. For a numerical
term with $n>0$ parity requires even $n$, and the anchor count
$m_s^4$ gives at worst $M^{-n-j}\max(1,M^{3-n/2})$.
At $n=2$ this pays exactly $M^{-j}$.

A shifted slot cannot leave its site's component. The joint
held links, full descendants, dummy numerical sites and union
inspections preserve the restricted estimates and crossing
subtractions. The new unselected block cannot obstruct a selected
odd singleton at another physical support. No additional support
enters $b$. Each prescribed odd group keeps the physical margins,
so a block used to pay for its early stop still consists only of
elementary labels. The exceptional pure ordinary pairs are unchanged.
This gives the same ceiling in $j$ and the same $J,p$ gains.

In Equation §§2–5 and Response, the new single is odd and the
double after rootwise subtraction is even. The total-root factors
$H_s^{4-7/2}$ and $H_s^{4-3}$ give $M^{-2}m_s^{-1/2}$ and
$M^{-3}m_s^{-1}$ from their respective bare prices. The remaining
number in the second case uses continuation of the same centered
increment. An untouched row keeps $m_s^{-1}$. The latter is also
its price beside a restricted last multiplication. At fixed first
choices the actions and numerical terms do not depend on the site
within the eligibility class. The two Output bounds there leave
$M^{-2/15}m_r^{2/3}m_s^{-1}$ by Hölder, sufficient for the claimed
error. The residual in Six §4 retains its own numerical subtraction,
the full prescribed probe gain and its $M^{-1}$.

## Transported hits and the measured limit

I checked Paths §§2–5 against Cycles (1), Count §§2–4, Rays,
Projection, Even and Triples. On a singly path-hit bilinear the
terminal is fixed by that hit. A local shift of its other slot
supplies no independent endpoint. An unshifted slot stays prescribed.
At short length the exposed root rotation still requires a witness.
At long length only the bounded terminal stencil must be avoided
in addition to the original windows. There can be only one direct
equation among the remaining paths in this distance component.
A small cycle with that hit leaves $(9k-19)/4\ge-1/4$ before
the bilinear's own unit of spacing power. A cycle without it
leaves at least $3/4$. Leaves and macroscopic cycles cost $1/4$
per vertex. Thus the old odd-group deficit case is unnecessary
at this support. The margins for the old groups persist.

Two path hits have one common site. Their absolute site bound
$Ca^4$ gives the conditional fraction estimate for every
deterministic exclusion, with other positions fixed. Their turns
can already be included in the target lists for the remaining
arrows. Both ordinary choices have an extra spacing power.
For two equations only the color maps use the mixed-entry
projection. The spin kernel, actual lifts and ordering remain
fixed. A common terminal descent cancels in the adjoint metric.
Reversing the connector transposes it. Identical anchored rays
cancel pointwise, and the mixed ray and grid exclusions use the
same free-stretch bounds. This includes the four- and six-run
orders of Table. The additional scalar entries fit the union over
intermediate connector lists. For a smaller unequal nested corner
below $h'$ the rotation in the exterior integral still forces an
exposed end, costing at most $C y^C a^{15/4}(h')^4$ in the scalar
sum. All surviving connectors, gauge arguments and the graph
use the same fundamental Haar variables with their actual inverses.

The mixed local and transported hit is removed by the single-path
bound. For two local equations the additional bounded site
multiplier preserves the unmarked mean estimate of Table §4.
I checked the order of operations against Limit and Products §5.
After expansion on fixed physical bases the unmeasured marginals
are uniformly bounded at fixed period. Thus the local replacements
cost $O_d(y^{-1/60})$ in the full finite product. The extra
$O_d(y^{-1})$ on mass entries applies on the comparison side.
Only the axial component of the direct term survives the selection.
For the same fixed tree cell the two-equation coefficient recovers
Bilinear (11)–(12), including the negative sign.

The smooth multiplier preserves Schedule §3 at fixed intersections
and in shrinking cells. Unequal smaller corners still give a
squared Haar bound $O_d(u^4)$, and equal corners keep the fourth
power of the selected width ratio. With a joint smooth profile
the two hits restrict to the same site, retaining both spin signs.
Volume applies on its specified local reads after the fixed-period
limit.

## Independent diagnostics and limits

I ran `OPENBLAS_NUM_THREADS=1 python3 -I -B -W error -` in memory
with seed 3051228. Direct left exterior differentiation on six
skew spin matrices passed 36 double shifts, 36 expansions with
spectator and partial terms, and 36 two-insertion comparisons
with fully signed minors, including repeated columns. All 4,608
checks using proper signed color frames, reversed connectors,
lift signs and half powers passed. On the 24 proper signed
permutations a shared off-diagonal entry has second moment $1/3$
and mean zero, detecting a spurious independent averaging.
Exact rational checks passed on 46,359 anchor choices, 198 cycle
cases and 561 level interpolations. These finite checks alone
do not establish the analytic estimates.

Acceptance concerns a fixed number of separated physical positions
in the fitted massless SU(2) adjoint Majorana half-overlap, periodic
gauge, four antiperiodic spin axes, fixed collar and orientation,
zero angle, trivial imposed center and positive exponent.
It uses the common almost-every-coupling and zero-energy selections,
bounded physical reference vectors, smooth local equation and
physical profiles, fixed orders, the actual $Ca^2$ transported
site envelope and the stated observation class. The variation
limit requires the converging vectors and profile sampling,
including fixed Lipschitz local ordinary profiles, fixed graph
and fixed retained history. The subsequent period limit concerns
local readings only. The estimate applies to $e^{-P}Y'$.
Multiplying its error by growing unsubtracted pair coefficients,
allowing colliding physical supports or inferring a general
microscopic composite law remains unjustified. A further extension
would need control of the new connected meetings and their
incident subtractions. This is an internal conditional AI review
without grading, external refereeing or formal verification.

Signed by OpenAI Codex GPT-6 /root/contact_review under Li Botao.
