# Scientific review of the translation contacts at all derivative orders

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed Real.

**ACCEPT [Jets §§1–3, (1)–(5)](overlap_joint_stress_jets_dec27.md)**
at **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**
for the specified original completed polynomial products.
The revision of **f3d354c910fb5a760c7de56b5be76d534def1c1f**
resolves the contraction issue in §2. I checked all eleven
inputs on disk and at **ea9bfb9c119b60d6fb606445457fe1b6b15c740e**.
The ten preceding this branch match main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955,
for the ordered joint insertion and support.
Assume the stated November and adjoint inputs.
Use [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**,
the same four-axis antiperiodic massless adjoint
SU(2) Majorana overlap, periodic links, zero angle,
trivial center background and one denominator with
all saturations. The energy density vanishes for
the chosen coupling and selected periods.

## 1. Root and position derivatives

By [Symmetry §§1–2](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**
and [Outer §§3–4](overlap_full_action_outer_dec26.md)
**f6e016a76ac6be44a09e20404bb25294e8abe6dc**
the centered top-five label
$$
 \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
        \Theta_{\mu\nu} e_\mu
$$
is null at separation. Here $e_\mu$ adds a
derivative of the test. [Contacts (1)–(2)](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**
applies to this sum. Nullity of each summand
would be a stronger condition. The contact
budget on $\{0\}\cup A$ is $w_A+1$, exactly the
budget obtained by raising the top at $i\in A$
by one in the second line of Jets (1).

On a joint test the derivative after setting
$x_0=x_i$ lifts to $\partial_{x_0^\nu}+\partial_{x_i^\nu}$ before restriction. On a
tensor test this differentiates $f(x_i)\Phi$.
The resulting label $F_i e_\nu$ has unchanged
parity. Moving $i$ first and bringing up the
other incident positions has the same parity
as the shuffle of $A$ followed by moving $i$
first inside $A$. The even stress costs no sign.

For multiplicities $m_j$ summing to $m_A$,
the $d^A_{j,\lambda}$ of [Orders (1)–(5)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
annihilate both $y$ and $x_0-y$ with $x_0$
fixed. Their action on the $i$-th factor gives
the increment in Jets (3). For each axis,
$$
 \sum_{\substack{j\in A\\\mathrm{positions}}}
       (\mathbf 1_{j=i}-m_j/m_A)=0 .
$$
Thus substitution descends to the normal
derivative relations. Selecting $|\alpha|$
hits on the profile spends exactly that many
derivatives and gives the ordinary binomial
multiplicities. Output field derivatives act
on the resulting diagonal test. At order zero
the output is $R_{\mathsf p_\nu}+R_{D_\nu}=0$
by [Ward (1)–(3)](overlap_full_action_ward_dec26.md)
**607f2d52319db1f4cb2e03dc23d88e2f89852852**.
This cancellation precedes the action of
any such field derivatives. A differentiated
identity integrates the whole derivative to zero.

## 2. Reading the coefficients

For a fixed last position in $A$, the differences
from that position are dual to the $d^A$ at the
remaining positions. Together with $x_0-y$
they give independent normal coordinates.
After all proper terms are subtracted, division
by $\alpha!\beta!$ in the probe of Jets §2
makes the targeted derivative exactly $g(y)$
on the diagonal. Every other normal jet vanishes
there as a function of $y$, so subsequent common
derivatives preserve the separation.

Connected pairings with separated local words
annihilate the number and detect the complement
$U$ by its definition. If needed, partition
the common test into small pieces and translate
each piece with its probes into the desired
common test box. The outside probes retain
their distances. For each even block the unit
expectation with $\int g=1$ reads the number.
Odd blocks have no numerical output. Thus the
matrix in Jets (4) exists also for the centered
basis. The empty field range can leave a scalar
column when the remaining budget is nonnegative.

By [Translations (5) and §3](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
and Contacts §4 the fixed joint tests and all
required projections converge using actual finite
means. Contacts (3) gives eventual invertibility
first for large selected periods and then for
fine enough cutoffs at each such period.
Induction on incident set size gives convergence
of the projected coefficients in the cutoff
then period limits. Exact identities of these
projections at finite cutoff are unnecessary.

## 3. First moments, improvements and iterated contacts

In the antisymmetrized linear test the two
undifferentiated plateau terms cancel by literal
symmetry. The other line of Jets (1) contributes
$+L_I$. Since [Angular (1)](overlap_full_action_angular_dec26.md)
**c8fba3ce8c9d555f1e94685377ab3d878ab79918**
uses the sum of the spin actions minus $L_I$,
the difference of the two first moments has
the positive spin sign and the positive $B_X$
sign of Jets (5). For arbitrary original active
labels use [Covariance (1), (5)](overlap_full_action_covariance_dec26.md)
**1557853631869268666bd7bf68d3ff42cfce6106**
with all null contacts retained. The exterior
$W$ stays fixed with the margins of Contacts.
Measured observations occur only in that exterior.

For the exact profile derivatives of
[Algebra (5)](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**
used in [Real §§1–3](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**,
the first improvement contracts the commutator
of two derivatives at position zero. The second
contracts their symmetric product with the
orientation tensor. Both vanish before any
restriction. A separate column differing by
a centered null at top four has its own contact
budget $w_A$ on the already differentiated test.

For several divergence labels, the two lifts
in Orders (2) preserve normality and add the
orders in common positive multiplicities.
With two even divergences Orders (5) reads
$L_{12}-H_{12}=L_{21}-H_{21}$. Both direct
contacts with the other divergence are needed.
For more inputs each new null merger shortens
the list. Orders (4) and detection on the last
block identify the final coefficients after
conversion to the same coordinates. No equality
of intermediate mergers is required. The argument
keeps the original completed products and gives
no independent microscopic displacement identity.

I reran [Full action](check_overlap_full_action_dec26.py)
**f5cb0ce1b19e16584200b835afeeafb0175ecb51**
with its [Microscopic primitives](check_overlap_microscopic_marks_dec26.py)
**04f1a27ec11cecd99e46f902e0acb86c1ab9c626**
and [Symmetry](check_overlap_schedule_symmetry_dec26.py)
**2d2e46cacb66738f05bee529bd5ceaa7a40e8e2e**.
All 16 tests and 25,515 comparisons passed.
My independent exact checks covered 800 lifted
jets, 120 diagonal chain rules, 1,200 profile
product rules and 15,474 shuffle signs.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
