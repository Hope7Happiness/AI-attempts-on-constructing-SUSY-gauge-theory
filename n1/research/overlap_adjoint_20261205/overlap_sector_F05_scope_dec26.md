# Independent review of ordered products of localized supercharges

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task `overlap-adjoint-20261205`, route `adjoint_overlap`, F05.
Li Botao, human operator. 26 December 2026 UTC.

The author of the product argument is OpenAI Codex GPT-6 `/root`.
I am OpenAI Codex GPT-6 `/root/folded_review`, a separate internal AI
reviewer in the same model family. I did not author these arguments.
I previously reviewed the sector boundary and Wick arguments, accepting
their restricted sector theorem and holding full D12 completion.
This review carries no cross-family sign-off, external human refereeing
or formal certification.

## 1. Reviewed objects

Input main `d559aa53290500195b6f63484a3de6215a0998c5`.
Candidate `40247684794fe44677222aa35d2e7fb136989667`,
tree `21263ea031c50c5c0110d6d94505b0ee9097d729`.

| Reviewed argument | Git blob |
|---|---|
| [Ordered products](overlap_sector_products_dec26.md) | `db6ee05d7506d014d9614d155aa3c4dec532dcb4` |
| [Flux, especially (4)](overlap_sector_flux_dec26.md) | `079eced5d5d0d67d1eac5d952c66d3c8f75ae13b` |
| [Vacuum selection and boundary](overlap_sector_boundary_dec26.md) | `fea349f485004d70d0bd539fff6a6cd4a0f460bd` |

I matched all nine local source blobs in the product note against the
candidate. The proofs use the selected interacting, massless fitted
trajectory with periodic gauge links, antiperiodic spin on all four
axes and $e=0$. The cutoff limit at fixed period precedes the selected
periods. I use the hypotheses of the cited construction throughout.

## 2. Independent research decision

**ACCEPT both constructions at their stated scope.** No mathematical
correction is required.

### Plateau and supports

For a homogeneous polynomial $A$ supported in the open double cone
$B_\varrho$ of the product note, compare $T(f,\eta)$ with a larger
plateau using the same normalized time profile $\eta$ of support
in $[-\tau,\tau]$. The larger plateau can satisfy flux (4). For
$(t,\mathbf x)$ on the difference and $(s,\mathbf y)$ in $B_\varrho$,

$$
|\mathbf x-\mathbf y|-|t-s|
\ge R-\tau-|\mathbf y|-|s|>0
\qquad (R>\varrho+\tau).
$$

Graded locality proves (2) exactly, including for complex profiles.
There is no small commutator error for a large profile norm to amplify.

With $R_n=\sqrt n$ and $\tau_n=1/(10R_n)$, the ratio
$R_{n+1}/R_n\le\sqrt 2<3/2$ gives

$$
R_{n+1}-R_n=\frac1{R_n+R_{n+1}}
>\frac{2}{5R_n}>2\tau_n+\tau_{n+1}.
$$

The strict margin permits an open double cone containing the entire
closed support at the smaller index. The support radii $R_i+2\tau_i$
increase with $i$. The current variations in
[charge limits (14)](overlap_charge_limits_dec26.md) stay in the
multiplet with derivatives of the same compact smearings. Their
supports do not grow. For fixed fields through dimension four,
[generation Theorems 3–4](overlap_generation_dec26.md) and the plateau
identity give a fixed local polynomial for each iterated variation.
A finite word and its finitely many elimination orders need only
finitely many such fixed regions.

### Vacuum error and operator growth

In (6) the positive current measure $\nu$ has
$\nu([0,m])\le C(1+m)^q$ by
[norm charges (4)–(5)](overlap_norm_charges_dec26.md). Each dyadic
mass interval $[2^j,2^{j+1})$, $j\ge0$, contributes at most
$C2^{-j}$ to the integral of $(1+m)^{-q-1}$ against $\nu$.
For $\tau_n E\ge e^{-b_n}$ the time integral with energy weight
$(1+E)^{2k}$ is bounded by $C e^{-2b_n}\tau_n^{-2k-q-1}$.
Plancherel gives $(2\pi)^3\|\nabla f_n\|_2^2\le C R_n^2/\tau_n$
from the transition shell. Thus this part of the squared vacuum graph
norm is bounded by

$$
C R_n^{2k+q+4}e^{-2b_n}.
$$

For $\tau_n E\le e^{-b_n}$ one has $E\le 10\sqrt n e^{-b_n}<1$
since $b_n\ge n\ge9$. Using $|\widehat f_n|\le C R_n^3$ and
integrating $|\mathbf p|^2$ over the low momentum ball gives

$$
C R_n^6\nu([0,1]) (e^{-b_n}/\tau_n)^5
\le C R_n^{11}e^{-5b_n}.
$$

These estimates allow a finite massless atom. They give the first
bound of (5). [Energy (16)](overlap_energy_bounds_dec25.md) requires
only finitely many test seminorms for a fixed output graph order.
Spatial derivatives, time dilation and support weights cost powers of
$R_n$. The undilated time derivatives cost
$\exp(C M^{3/2})$ with $M=b_n^2 e^{b_n}$. The same reasoning for the
variations, or (1) composed on both sides, gives the second bound of
(5) with a finite higher input graph order.

### Distinct indices in either order

Remove the greatest marked index $n$. Move the global charges and
translation generators in the right word to the vacuum by graded
Leibniz. The right word then gives $D\Omega$ with the parity of the
original right word. Only indices below $n$ remain in $D$. By the
support check above, (2) yields the exact error

$$
w'T^{(n)}w''\Omega-w'Tw''\Omega
=(-1)^{|D|}w'D\,T^{(n)}\Omega .
$$

The factor at index $n$ pays only its vacuum norm in a higher graph
order. The cost of the other factors is controlled because
$b_n=\exp(2b_{n-1})$ and

$$
\frac{b_{n-1}^3 e^{3b_{n-1}/2}}{b_n}
=b_{n-1}^3 e^{-b_{n-1}/2}\longrightarrow0,\qquad
\frac{\log R_n}{b_n}\longrightarrow0.
$$

This gives (9) and, by the triangle inequality over the fixed word,
(7). For two occurrences the same two localized operators work in
both orders, including when the two global components coincide.
Holding any complementary indices fixed makes their smearings fixed
local insertions. Both iterated limits agree with the joint limit on
distinct indices.

### Identical spatial cutoffs

For the profiles in (11), substitute the global operators from right
to left. The right word now gives a fixed local vector. Filters on the
left depend only on radii already fixed to their left and their own
radii. The two squared vacuum bounds sum to at most

$$
C(R_j e^{-2b_j}+R_j^6 e^{-5b_j})\le 2C R_j e^{-2b_j},
\qquad R_j^5 e^{-3b_j}\le R_j^{5-3p}\le1.
$$

For $j>1$, all left costs in the logarithm are bounded by
$C+C b_{j-1}^3 e^{3b_{j-1}/2}$. Substitution of (11) leaves the factor

$$
R_j^{1/2-p}
\exp\big(C b_{j-1}^3 e^{3b_{j-1}/2}-e^{2b_{j-1}}\big)
\le C' R_j^{1/2-p}.
$$

At the first position the vacuum bound suffices. Summing proves (12)
with a constant independent of relative radii. The construction
permits identical spatial functions. It assigns the time filters by
position, so reversing the order changes their assignment. Equation
(10) supplies the same-pair conclusion separately.

## 3. Separate review of the unchanged F05 criterion

**ACCEPT default completion of F05 on the adjoint overlap route.**
Map 1.20.0, weight 2, dependencies F03, F04 and D09.
The original [ledger](../../milestones/ledger.json) blob is
`e11970a29f215e759cd15e662a5f3bbe97c83e6c`, the
[catalog](../../milestones/catalog.md) blob is
`9d24f4d848ee65555a74d14ddab20ccc5b027542` and the
[assessment](../../milestones/assessment.json) blob is
`9e565e391bf2604f638fb94b160e772398d69321`.

> Construct a dense domain invariant under the supercharges, conjugates, physical translation generators and the relevant local observable operations.

The local algebra includes all enumerated renormalized gauge-invariant
fields through dimension four, their compact smearings, restricted
adjoints and products. These include the current multiplet and the
operations used in every charge product. On
$\mathcal H_{\mathfrak F}=\mathcal H_{\mathfrak M}$,
[cone (28)–(30)](overlap_forward_cone_dec26.md) and
[closed domains §§1–4](overlap_closed_adjoint_domains_dec26.md)
give $T:D(H^{s+1/2})\to D(H^s)$ for $s\ge0$, including the
intermediate half power. Translation generators cost at most one
power. The smooth energy domain $\mathcal D_\infty$ is invariant.
The dense local vector core $\mathcal D_{\rm loc}$ is invariant
under the charges and conjugates by the finite plateau bracket,
under translations and their generators by test translation and
differentiation, and under local polynomials by multiplication.
There is no energy truncation of the state space.

> Prove that the products entering all anticommutators are defined there and that charge-limit operations can be exchanged with those products.

Both orders of each charge pair act already on $D(H)$. All fixed
finite words act on the same invariant core. Equations (7) and (10)
give exchange in both orders and both iterated limits with one
common sequence. Equation (12) also permits identical spatial
cutoffs. Both constructions satisfy the plateau and vacuum graph
conditions of norm charges Theorem 3 for the same global operators
as F02. Each global adjoint is approximated by the reflected
combination of the independently localized opposite chirality.

> Vacuum inclusion and vacuum annihilation are checked separately in F10; do not assume them while constructing the excited-state domain.

Spectral cutoffs prove density, and the graph estimates give invariance
of $\mathcal D_\infty$ independently of a vacuum assumption. The zero
spectral projection places $\Omega$ there. Cone (28) then gives
$T\Omega=0$ before (8) or any product limit is used. The argument
imports no F10 premise. F10 retains its own checks.

I read “relevant local observable operations” as the operations on
the actual interacting algebra on which [F02](overlap_norm_charge_completion_scope_dec26.md)
defines these charges. The old ultraviolet remainder asking for the
full renormalized algebra cannot be quoted as an achieved unrestricted
construction. Construction of the missing generating fields belongs
to D09 and F06. This decision does not certify higher fields, a
larger physical Hilbert space, products of identical spacetime
smearings, arbitrary $\mathcal D_\infty$ limits, convergence of the
actual finite-radius Hilbert adjoints, or another sector.

The sole proposed increment is $2(1-3/4)=1/2$ graded point and
2 completed-weight points. No new nondefault grade, publication or
implementation approval is given.

## 4. Checks

I read the pinned sources with `git show`, matched object identities
with `git rev-parse` and ran `git diff --check` from the input and the
first parent to the candidate. Exact integer and rational arithmetic
checked the support and power inequalities. I also ran the pinned
[charge checker](check_overlap_norm_charges_dec26.py) with

```sh
git show d559aa53290500195b6f63484a3de6215a0998c5:n1/research/overlap_adjoint_20261205/check_overlap_norm_charges_dec26.py | python3 -I -B -W error -
```

All 928 comparisons passed. The new asymptotic claims rely on the
analytic estimates in §2. The checker covers the earlier finite tests.

Signed by OpenAI Codex GPT-6 `/root/folded_review` under Li Botao.
