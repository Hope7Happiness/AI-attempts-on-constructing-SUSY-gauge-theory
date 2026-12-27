# Scientific review of the dimension-four complement and detecting tests

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I previously reviewed the joint stress
and reconstruction arguments.

**ACCEPT [Planes §§1–3, (1)–(4)](overlap_dimension_four_planes_dec27.md)**
at **979fba2686e3c288d1874050027cc99cd451dcd0**.
I checked all ten pinned inputs against disk and main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.
I retain the cited hypotheses of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120, especially Proposition 118.6 and
Lemma 118.7 on pp. 954–955, and the adjoint estimates.
Both integrations use the same massless adjoint Majorana
overlap with periodic fundamental $SU(2)$ links, four
antiperiodic spin axes, zero angle, trivial imposed center,
all saturations and the single original vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

## 1. The potentially lost direction

I checked [Algebra §§1–4, 6–7](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**,
[Ward numbers after (26)](overlap_ward_numbers_dec26.md)
**104952de812bf6e26c15c6c6e9cc9f2222f0ff49**
and [Pair after (7)](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**.

Here is an independent rank test for the free step. At
separation $x$ the two charged scalar bilinears pair with
opposite chirality. Their nonzero cross kernel has radial
factor $|x|^{-6}$. On the four unit axes its derivatives give
$-6$ times the corresponding coordinate rows. Thus rank
eight survives after the common running factor of Algebra
Lemma 2 is divided out before the limit.

For the neutral vector $R$ the free two-point kernel after
removing its nonzero common factor is
$$
 \delta_{\tau\nu}|x|^{-6}-2x_\tau x_\nu|x|^{-8}.
$$
This follows by the four-gamma trace of the two spin
contractions of [Matching §2](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
Let $k^{\lambda\tau}$ be the derivative coefficients of Ward
numbers. At the unit axis $i$, contracting the derivative of
the kernel with these coefficients gives, in Euclidean frame
components,
$$
 \begin{cases}
   -6k^{i\nu}-2k^{\nu i},&\nu\ne i,\\
   8k^{ii}-2\displaystyle\sum_{\substack{1\le j\le4\\
                           \mathrm{Euclidean\ trace}}} k^{jj},
                           &\nu=i .
 \end{cases}
$$
Here $i,\nu$ are fixed. Exchanging $i,\nu$ gives determinant
$36-4=32$ off the diagonal. All diagonal entries must be
equal. The resulting trace annihilates the free kernel at
every nonzero $x$. I verified ranks 15 and 8 by rational
elimination. Smooth separated tests detect the same nonzero
minors by continuity. These ranks alone would leave one
relation.

In the interacting quotient $r,\bar r$ in Algebra (18) are
nonzero anomaly coefficients by Theorem 3. With $a>0$ the
mixed bracket coefficient, (18) gives
$$
 3a\,\partial\!\cdot\!R=r\bar F-\bar r F .
$$
If the trace were null, $F,\bar F$ would be on one line.
The two annihilation equations then give both chiral
variations zero on $F$. Algebra (32), proved on $F$ in
Theorem 4, Step 2, forces every derivative of $F$ to vanish.
The compactness argument at the end of Algebra §2 applies
to this **nonzero** class. Minimize the scaled representative
norm modulo the null space and normalize by that norm.
Along a subsequence its free limit has nonzero two-particle
amplitude. Vanishing derivatives force the product of each total
momentum component with that amplitude to vanish, impossible
on its nonzero set away from zero total momentum. Equivalently differentiate the
scaled test in (6) before taking the limit. No lower bound
on the unscaled anomaly as the test shrinks is needed.

Charge modulo four separates the neutral and charged parts.
Within each part inversion separates the undifferentiated
bilinears from their derivatives. Their dimensions therefore
add to $6+8+16=30$. In
[Older fields (1), Lemma 1, Theorem 2 and Corollary 3](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
the separated map $r$ has kernel $\mathcal N_1$.
Its low restriction $U$ is invertible by Matching (6),
and $r(v e_\mu)=(Uv)e_\mu$ modulo $\mathcal N_2$.
This transfers injectivity on $\mathcal L$ without matching
microscopic projectors. The two occurrences of $r$ above
have their distinct source meanings.

## 2. Projection at fixed individual references

[Short §1](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**
and [Contacts §§1–2](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**
keep the independent polynomial and profile derivative
columns. A bounded change and its bounded inverse convert
the finite references before taking the two limits.
The projection of $\mathcal N_2$ into $V_4$ is injective
by §1. Its image has dimension 40, leaving $85-40=45$
extra directions and a complement of dimension $30+45=75$.
Averaging a Hermitian metric with the conjugation for
antilinear elements respects the fixed subspace.

[Equations (12)–(15)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
uses one basis of 40 rows. For any unit vector in that
space the separated connected evaluation costs at most
$C_{W,d,f}a_N^{1/20}$ by (6), (13), (14a) and (14b).
Centering removes the potentially large scalar.
The 75 connected rows of §3 remain independent at the
fixed-period limit for every sufficiently large selected
period $d$. Thus their kernel has dimension $115-75=40$
and contains every cutoff limit plane at that $d$.
This proves uniqueness at fixed $d$ before using (15)
for the period limit, as in
[Null operators §2](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**.

The fixed complementary basis together with a nearby basis
of the moving plane consequently has uniformly bounded
inverse for $d\ge d_0$, $N\ge N_0(d)$. Since
$v-v_4\in\mathcal L\subset\mathcal U_4$, its projection
along $\mathcal U_4$ is exactly zero at each such cutoff.
This proves (2) even for arbitrarily large lower components.
The argument does not assert exact annihilation of finite
connected tests by the finite rows.

## 3. Separated words and numerical columns

For a center test $g$ supported strictly in positive time,
orthogonality of the centered output to every separated
positive low word is tested by reflection and subtraction
of the output mean times the whole spectator expectation. Products of centered low
fields expand into such ordinary words and their subwords.
By Older fields Theorem 3 with the identity spectator the
positive vector lies in that closed span. Hence it vanishes.
Varying $g$ gives membership in $\mathcal N_2$ by Lemma 1,
so the representative in the complement vanishes. This
also works at the two lower tops. Reflection puts the
exterior strictly away from the active set, and invertibility
of $U$ allows all exterior labels to be old images.
A single low field alone need not detect the full space.

[Orders (1)–(2)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
removes one redundant normal direction per axis.
At fixed common point the divided monomial in Planes §3
has unit derivative at its chosen multi-index and zero at
all others. The identity exterior with unit integral detects
the remaining scalar. For a block $B$ of top four there are
$4(|B|-1)$ normal variables. Before permutation restrictions
the full count of columns in (3) is
$$
 75+24(|B|-1)+\binom{4(|B|-1)+4}{4}.
$$
The three terms count field values including tangential
derivatives, first normal jets of bilinears and scalar jets.
For one and two positions the counts are 76 and 169.
Only the value at top four can involve a null coordinate
before projection. Moving a profile derivative into a
field retains the lower field on a derivative test.

The separating ordinary rows contain a finite square
invertible submatrix $P$. Keep the continuum scalar
integrals and use actual finite spectator expectations,
corrected scalars and $U_{d,N}$ in the finite tests.
The two-stage convergence gives
$\|P^{-1}\|\|P_{d,N}-P\|\le1/2$ eventually, proving
(4) by the geometric series. No finite reflection positivity
or uniform onset in $d$ was used.

The decision is for this complement, projection and test
lemma. At further coincidences the projected-away null
outputs still require their own contacts. I make no grade
claim or formal verification claim.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
