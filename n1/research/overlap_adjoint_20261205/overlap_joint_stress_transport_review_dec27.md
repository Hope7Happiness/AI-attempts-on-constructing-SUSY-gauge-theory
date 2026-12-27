# Scientific review of translation contacts in covariant products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct
same-family internal AI reviewer. I also reviewed
Freedom and earlier joint covariance results.

**ACCEPT [Transport §§1–4, (1)–(4)](overlap_joint_stress_transport_dec27.md)**
at **6dd0765ca4a57fba179b3266357d5bb04c8edb5f**.
All ten inputs match disk and commit
**4e8e4ff92cbdb609a5451384639085185a5fe898**.
All except Jets also match input main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955
with the ordered joint insertions. I retain the cited
November and adjoint hypotheses. Coincidences use
the adjoint completed products. Keep the massless
adjoint Majorana overlap, periodic fundamental
$SU(2)$ links, four antiperiodic spin axes, zero angle,
trivial imposed center and all saturations under
one original vacuum normalization.
[Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
gives $e=0$ at the specified almost-everywhere
coupling choice, with the cutoff limit at each
fixed period before the selected period limit.

## 1. The distinguished derivative

Use [Jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
**9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**
and the common translation derivative $D_B$ and
normal derivatives $d_i^B$ of
[Orders (1)–(5)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
In the next formulas suppress one frame label
and let $\partial_i$ differentiate the test at
position $i$. On the second line of Jets (1)
restriction $x_0=x_i$ comes first. The derivative
at $i$ and every normal in its block $B$ lift to
$$
\begin{aligned}
 \partial_i+\partial_0
 &=d_i^B+(1-m_i/m_B)\partial_0
              +(m_i/m_B)(\partial_0+D_B),\\
 d_j^B&\longmapsto d_j^B+
           (\mathbf 1_{j=i}-m_j/m_B)\partial_0 .
\end{aligned}
$$
The second substitution preserves the zero sum of
the normals. Products of these linear substitutions
retain the binomial coefficients. On the first line
an initial change joining the stress to $B$ uses
the actual $m_0$. In particular its root normal is
$\partial_0-m_0(\partial_0+D_B)/(m_0+m_B)$.
Only after restriction does the common derivative
act on the output test. Its integral on an identity
vanishes at positive order. On a field it has
the plus profile-derivative sign and spends one
unit of top per derivative.

If the stress stands alone, first contract the
whole divergence of top five as a centered null,
by [Outer §§3–4](overlap_full_action_outer_dec26.md)
**f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
For an output acquiring profile derivatives, split
again into $U$ and the separated kernel.
[Contacts (1)–(4), §4](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**
then absorbs nonempty sets of remaining field
blocks for either null input. The derivative
of the stress is already counted in five.
An initial change joining the stress uses top
$w_B$ and one extra test derivative. For any
later merger, the selected bound $w_B+1$ gains
$w_L-4$ per added block $L$ when all previous
orders are counted. This gives $w_A+1$ on
the union $A$.

## 2. Multiplicities and inverse

The original $T$ is independent of multiplicities.
Once $0,B$ give one output, attach $m_B$ to it
in passing back to $T^\circ$. For example let
$(m_0,m_1,m_2,m_3)=(2,3,5,7)$ and $B=\{1,2\}$,
$A=\{1,2,3\}$. The two lifted outer normals are
$$
 \partial_0+D_B-\tfrac8{15}(\partial_0+D_A)
      =\tfrac7{15}\partial_0+d_1^A+d_2^A,\qquad
 \partial_3-\tfrac7{15}(\partial_0+D_A)
      =-\tfrac7{15}\partial_0+d_3^A .
$$
Using $m_0+m_B$ would leave a common derivative
in the coordinates of Jets. In general the two
root coefficients are $1-m_B/m_A$ on the
selected block and $-m_L/m_A$ on each other
block $L$. They sum to zero. Orders (2) lifts
the earlier internal normals without a common
derivative. I checked the linear forms on every
coordinate vector for one through six spectators,
with unit, consecutive and geometric multiplicities.
There were 19,980 restriction checks, 2,223
selected lifts and 16,794 each of other-block
lifts and nested lifts.

By [Angular §§1–3](overlap_full_action_angular_dec26.md)
**c8fba3ce8c9d555f1e94685377ab3d878ab79918**
and [Covariance (1)–(5)](overlap_full_action_covariance_dec26.md)
**1557853631869268666bd7bf68d3ff42cfce6106**,
fix the partitions giving the final selected output.
Every other final block has all its internal
partitions available. It thus has the coefficient
of $\widehat Z^{-1}\widehat Z$, including the
terminal numerical option. The sign of permuting
outputs equals that of permuting their original odd
members as groups. A number is even and can never
be joined again. There is no interleaving factor.

I checked this cancellation separately by expanding
the inverse in powers of $1-\widehat Z$ until the
next power vanished. For each nonsingleton I used
one plus the sum over unordered input pairs of
$(m_i k_j-m_j k_i)^2$, where the $k_i$ are integer
derivative symbols adding on collapse. The scalar
option multiplies this value by three plus the
merged multiplicity and is allowed only in even
parity. I used all parities through four spectators
and the all-even, all-odd and alternating lists at
five and six. For 592 selected field cases and 341
selected numerical cases, all 20,758 grouped
coefficients having a nonsingleton outside the
selected union vanished. I also reran the
[full-action tests](check_overlap_full_action_dec26.py)
**f5cb0ce1b19e16584200b835afeeafb0175ecb51**.
All 16 passed.

## 3. Detection and scope

A plateau removes every correction joining the
stress shell to the interior. The sum of test
derivatives commutes through the local changes
by the diagonal chain rule, with total derivatives
of integrated numbers zero. Thus [Ward (1)–(3)](overlap_full_action_ward_dec26.md)
**607f2d52319db1f4cb2e03dc23d88e2f89852852**
kills order zero in the root derivative. Induct on the active list
length. After subtracting all proper selected
terms the residual has one output and
$T^\circ=T$ there. The divided tests of Jets (4)
isolate each root and spectator normal derivative.
Connected probes detect the field, and the
unit-integral empty-exterior test detects the
number. [Translations (1), (5), §3](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
allows these fixed finite operations on joint
tests. The continuum change is held fixed in
the cutoff evaluation.

The stress carries two vector slots by
[Algebra (38)](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**,
[Cubic rotations §3](overlap_cubic_rotations_dec26.md)
**761076e776bd379ccd248d98130a9c9072e2fe91**
and [Symmetry §§1–2, (1)–(5)](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**.
Literal symmetry cancels the two plateau terms.
The shell gives spin minus the orbital test action,
and the second line of Jets (1) restores that
orbital term. Detection leaves precisely the singleton
spin action in Transport (1). Every root order
$|\alpha|\ge1$ leaves at most $w_A+1-|\alpha|$
for the top and spectator normal order together.

The identities hold in the indicated exterior
pairings. Rotation of the detecting probes needs
only separated polynomial fields. No rotation law
on fixed-grid observations follows. Returning
to original columns applies $\widehat Z^{-1}\widehat U$
also at the differentiated stress slot, including
its nonsingleton terms, and separately after the
second test operation. Multiple divergences are
allowed as differentiated products. There is no
claim that each intermediate contact is unchanged
between presentations, or that $Z$ removes
the original separated null columns by inversion.
This review makes no grade or formal verification claim.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
