# Scientific review of translation Ward identities with measurements

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct
same-family internal AI reviewer. I also reviewed
Joint, Transport and the joint covariance scope.

**ACCEPT [Measured §§1–4, (1)–(3)](overlap_joint_stress_measured_dec27.md)**
at **4ce4f2a83f8b636b03723e37bc880a1b0f563936**.
I checked the fifteen inputs on disk and at
**6cde8e8ead5cd66446710e53e61915906dcbf3e8**.
All except Jets, Transport and Symmetric also match
input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
including Proposition 118.6 and Lemma 118.7 on
pp. 954–955 for ordered joint insertions.
I retain the stated November and adjoint assumptions.
The coincidence prescription is the adjoint one.
Keep [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**,
including its almost-everywhere coupling choice and
$e=0$. Use the massless adjoint Majorana overlap,
periodic fundamental $SU(2)$ links, four antiperiodic
spin axes, zero angle, trivial imposed center,
all saturations and the original vacuum denominator.
Take the cutoff limit at fixed period first.

## 1. Which joint products

[Fixed limit §§1–5](overlap_joint_schedule_limits_dec26.md)
**61cffc261002b5877ff8a6035100c614e8fbff8b**
uses one retained start $t(N)<N$ tending to infinity
on all sublists. I checked the added qualification on
independent derivative columns against
[Equations (15b), Labels](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**.
The bounds before choosing a derivative complement
allow the further common diagonal selection.
Only the polynomial marginal is identified with
its microscopic start. No raw equation at level
$N$ beside a measurement is required.

[Volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
**48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**
and [Evaluation (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
**b05723c06ecd352845b0eed53e1d945ec387f16e**
give the measured evaluation $\mathcal M$ on the
same ordered graph, including all repetitions,
common noise and bounded joint Borel coefficients.
The physical list leaves the auxiliary history
unobserved. Inserting a polynomial stress leaves
the joint measure on measurement coefficients unchanged.
For $q>0$ continuous measured positions at
separate order $m$, after allowing $k'$ polynomial
derivatives the Fourier shell exponent is
$$
 (4q-1)+mq-((m+4)q+2)=-3 .
$$
The test cost is $k'+(m+4)q+2$. For $q=0$ use
variation directly. The bound also carries each
discarded row norm in the telescoping estimate.
Thus the position expansion commutes with finite
polynomial differentiations, restrictions and
scalar integrations. A distribution vanishing
on every such tensor test with every bounded
graph multiplier vanishes on all the joint tests.

Use [Jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
**9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**
on the original polynomial positions and
[Transport §§1–4](overlap_joint_stress_transport_dec27.md)
**6dd0765ca4a57fba179b3266357d5bb04c8edb5f**
on the representatives in $T^\circ$.
[Covariance (1), (5)](overlap_full_action_covariance_dec26.md)
**1557853631869268666bd7bf68d3ff42cfce6106**
changes the entire list including the stress.
[Symmetric (1)–(5), §4](overlap_joint_stress_symmetric_dec27.md)
**96c925efc533d89c3d398527d501033624f470b0**
retains the original incident angular terms in
the original coordinates. For a joint test the
second term of Jets (1) differentiates **after**
$x_0=x_i$. It does not differentiate a measured
position. No mixed contact is left undetermined.

## 2. Moving a frame

[Motion §§1–4](overlap_joint_covariance_motion_dec27.md)
**2abc5d845f10834a53ddbcb38f20336ddba59775**
transports widths, cells, all incident paths and
endpoint layers, anchors, spin tests and graph
arguments together. At corresponding arguments the
measure on the graph is constant. For a second region
use the strict gap of Evaluation §§3–4 including
the actual paths and cells. A jointly Borel array
on both graphs stays inside the product integral.

By [Joint (2)–(5)](overlap_joint_covariance_joint_dec27.md)
**9fa47ef5e44830ca1cd6a6b248637c0a923896e0**
and [Space (1)–(3)](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**,
only the pullback of the active polynomial test
remains after the measured change of variables.
Its derivative at zero is $-D_\nu$ with the
positive profile convention. This is precisely
the enclosing flux by [Ward (2)](overlap_full_action_ward_dec26.md)
**607f2d52319db1f4cb2e03dc23d88e2f89852852**.
The empty polynomial list gives zero. This step
does not differentiate an isolated holonomy or
move two overlapping measuring systems independently.

## 3. Signs and point contacts

[Mixed entries (2)](overlap_division_joint_dec24.md)
**a6eabf5dfdace4684494449f516d7c7c81bdc2af**
uses the source order equation then ordinary.
For $n$ of each with mixed matrix $M$, each term
of the determinant uses $n(n-1)/2$ swaps of
ordinary sources with equation sources. Passage to field order
on $2n$ labels adds $n(2n-1)$ transpositions.
The field coefficient in that order is therefore
$$
 (-1)^{n(n+1)/2}\det M .
$$
In particular it is $-M_{11}$ for one pair.
I checked by exterior multiplication on 30
matrices through six pairs including singular
cases. For interleaved odd labels the actual
shuffle is still needed. The cross exponent
between an even surviving measured group and
any other group is even. I checked 6,143 splits
through ten odd labels.

[Table §§1, 4](overlap_joint_schedule_table_dec26.md)
**e740066ac9bbe1c41b68ec70286c9397fefc5486**
and [Measured columns (1)–(3), §4](overlap_joint_covariance_local_dec27.md)
**f313563a52e2686f529c1ac126859c21336d48d8**
give the inverse charge matrix $C^{-1}$ times
the full sixteen-column
Gram entry, including the plane and spatial
cross terms. On two shrinking trees the color
factor is the identity times the fourth power
of the selected smaller-to-larger width ratio.
Between a shrinking tree and a fixed positive
tree width the mixed entry vanishes. The birth multiplier between
noisy positive widths $u,v$ is $\min(u,v)/2$,
zero in the shrinking limit. A corrected equation
square is absent. Differentiating invariance of
both the spin pairing and the full Gram pairing
kills the sum of the two spin terms on the
diagonal even with the common local multiplier.

For the smooth joint profile $\Psi$ of a point
pair, write $g(z)=\Psi(z,z)$. After restriction
the two positive test derivatives have sum
$$
 2(\partial_\nu f)g+f\,\partial_\nu g
       =(\partial_\nu f)g+\partial_\nu(fg).
$$
The last term integrates to zero. The negative
test action thus requires one positive copy of
the first term with the same extraction sign.
I checked 3,750 exact polynomial moment cases
on the unit interval, using both endpoint factors
$z^a(1-z)^c$ with each exponent from 1 to 5
and multipliers of degrees zero through five.
A shrinking gauge average gives its selected
constant times a single total derivative integral,
zero. Fixed grid corners do not enter this point
calculation.

All 15 [joint covariance tests](check_overlap_joint_covariance_dec27.py)
**ff9efe571cd948307209bc835b7b555e8ed39e08**
passed. This review accepts the stated physical
distributions and rigid motions. It assigns no
grade or formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
