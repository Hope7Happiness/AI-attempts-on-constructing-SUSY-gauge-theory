# Scientific review of local supercharges and ordered products on joint inputs

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2, E12.2 and E13.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed the
polarization lemma used by Strip, Ends, Real and Prepared.

**ACCEPT [Uniform §§1–4, (1)–(6)](overlap_joint_stress_uniform_dec27.md)**
at **a75ececd62d3174de146215912c010306ad13002**.
All eleven direct pins match disk and
**cfd4afeaadff1d33252c738903ea4c17332d51ca**.
The five predating this branch match main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955,
for ordered transfer and support. Assume the cited
November and adjoint estimates. Keep the massless
SU(2) adjoint Majorana overlap with periodic links,
spin antiperiodic on four axes, trivial imposed
center, zero angle, all saturated terms and one
vacuum denominator. Keep the almost-everywhere
choice with $e=0$, cutoff limit and subsequent
selected period limit of [Prepared §1](overlap_joint_stress_prepared_dec27.md)
**9968e811981bda7224672023d0c50c130cc34489**.

## 1. Time tests

Fix the desired integer $p\ge1$ before choosing
the profile of [Filter (1)–(5)](overlap_joint_stress_filter_dec27.md)
**aa3664da5e10754451ca3e77d5b57a7651e5b7f6**.
The width sum gives type $\theta$ in $RE$.
The sinc product has decay exponent
$1/\sigma>1/2$, so the cosine costs at most
$\exp(C M^{1/(2-\sigma)})$ in the derivative
bound. The value at zero is one. On the positive
spectrum the split at $RE=R^{-(p+1)}$ gives
$E\le R^{-(p+2)}$ below and a multiplier bounded
by $2R^{-(p+2)}$ above. In the squared vacuum
norm of [Surface (1), (3), (5)](overlap_joint_stress_surface_dec27.md)
**017fbb06adc8c1a9036107fe507a005e3f1ee0c5**,
the powers of $R$ after division by
$R^{-2p-2l-2j}$ are respectively
$$
 6+2p-(p+2)(6-2\gamma)-2j(p+1),
 \qquad -4+2\gamma .
$$
Both are negative for $\gamma=0,1/2$.
The remaining positive-axis decay pays for
the graph weight and the mass measure, with
$C_k^{j+1}(j!)^\sigma$ after taking the root.

For the Taylor order $n$ in Filter,
$$
 \frac{p+1}{2-\sigma}<2(p+1),\qquad
 2(p+1)(\sigma-1)=\frac12 .
$$
Thus $M^{1/(2-\sigma)}/n$ tends to zero and
$n^{\sigma-1}\le2\sqrt R$. With fixed extra
order $r$, $(n+r)!/n!\le(n+r)^r$ costs only
a polynomial. After the Taylor factorial,
the remaining factor $(C R^{-1/2})^n$ absorbs
this polynomial, the exponential and all
fixed powers of $R$ with $R^{-n/4}$ to spare.
The same estimate on $n^{\sigma-1}$ gives
ratio at most $2C/\sqrt R$ for the low terms.
The interpolation denominators of Filter §3
pay at most an exponential in $n$ by the
binomial theorem and the factorial bound.
The representing polynomial times the bump
therefore has the required fixed derivative
bounds with support strictly inside each gap.

## 2. End and side terms

Use [Space (1), (6)–(7)](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**
for the positive polynomial evaluation, retaining
both heat margins of the slab $A$ and expanding
by parity. In Surface (5) the signs are lower
minus upper plus side, with $(-1)^{|Y||E|}$
inside the upper term. The translation rows
are $-H$ and $-\mathrm iP_j$.
At $s-\mathrm i t$ the identity
$\partial_s=\mathrm i\partial_t$ in
[Ends (1)–(4), (7)](overlap_joint_stress_ends_dec27.md)
**70b2c09524ae103d6f4f09968730a8ff6917d5c0**
puts $(-\mathrm i)^n\eta_R^{(n)}$ on the
test. The lower heat margin still bounds the
input. On the upper side $(1+H)^k A$ is bounded.
[Operators (5), (8)–(9)](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
therefore needs only its fixed extra time
derivatives and spatial factor $R^3$. Taylor
integration gives (2). The upper constant
term uses Filter (3) directly with $l=j=0$.

For [Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
**40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**,
[Tempered (1)–(3)](overlap_diagonal_density_tempered_dec26.md)
**d86d12b4a6a882aa7330ddf524ee465583071b7c**
is uniform on translated fixed boxes. The four
copies in the squared auxiliary norm cost at
most $(C_k^n R^{-1})^4$ per box tuple. Taking
a root, summing over at most $C R^6$ pairs
and taking the polarization root yields
$C_k^n R^2$. Common time derivatives raise
the fixed test order by at most $k$. The
rectangle contains the entire integration
support since $\theta<1/4$. This proves the
remainder estimate (3) with $n!$ in the
denominator.

For the lower Taylor coefficients,
$b'=b_--b_+$ gives
$$
 (j+1)\int s^j b(s)\,ds
   =\int s^{j+1}(b_+(s)-b_-(s))\,ds
   =\tau^{j+1},\qquad 0\le j\le n-2 .
$$
The integral over $[0,\tau]$ thus cancels
all these terms. Choose $B,C_0$ from the
profiles before fixing $L_0$. The tail in
(4) is bounded by $C_0/2^{n-1}$ uniformly
on the nonnegative spectrum. In Ends (7)
the multiplier stays to the right of $A$,
so its norm costs only $\tau+C_0$. Apply
Filter (3) with $l=1$ and sum the terms with
$L_0^j/j!$. This gives (5), hence (1).

## 3. Mixed products

By [Charges (2)–(4)](overlap_diagonal_density_charges_dec26.md)
**f0725bfdee9839073c1b6a4699f8b62d2b297e58**
the global rows acting on the input give
prepared polynomial classes. To the right
of the largest substituted radius, first
expand each global row through compact factors
by the graded Leibniz rule. Operators (8) and
translation covariance preserve the supports.
Only a fixed list of prepared inputs remains.
The largest local difference now passes each
homogeneous compact factor with its graded sign,
by Operators (9) and [Real (4)–(6)](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**.
The imaginary part of the test has integral
zero. The improvements commute separately
by spatial support. No interchange of the
difference with a bare global row is needed.

With smaller indices present, their total
logarithmic cost divided by $R_{m-1}^{2(p+1)}$
tends to zero, also for fixed iterated graded
commutators by expansion and the graph bounds.
Thus $R_m^{-p}$ pays that cost with at least
$R_{m-1}^{-p}$ decay left. Without smaller
indices the cost is fixed. Induction preserves
the prescribed power at the minimum radius
in either order of each pair.

The mixed bracket has the sign of Charges (3)
and Prepared (4). Same chirality gives zero.
By [Norm charges (1)–(3), (11)–(15)](overlap_norm_charges_dec26.md)
**1e98715c10fbfb5ad50f63ccba0405e9e37b9994**
the reflected field with the fixed spin matrix
uses the same test to approximate the global
adjoint. The finite adjoint conjugates the test.
A positive zero-mass atom obstructs simultaneous
vacuum convergence of the latter pair. The result
is for fixed words, distinct separated radii and
a profile family for each $p$. It supplies no
equal-radius or operator-norm limit.

I reran [Norm charges checks](check_overlap_norm_charges_dec26.py)
**1a22e4103af95a8e83bdfac8ef62021fa3849283**
and [Operators checks](check_overlap_schedule_operators_dec26.py)
**563fae4be01888b2a5a51127b91016e2680bbc0e**.
All 928 and 34,029 comparisons passed. Independent
exact controls covered 11,520 spectral power cases,
435 primitive moments in atomic interpolation
models with 29 first omitted moments and tail
majorants, and 768 graded matrix identities with
two global and two compact factors.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
