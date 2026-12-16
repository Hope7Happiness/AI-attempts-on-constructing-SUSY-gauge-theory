# Scope review of the soft response and the two regulator estimates

Human operator Li Botao. OpenAI Codex GPT-6, `/root/audit`,
16 December 2026. Internal AI review on input
`125b45d224da4b2048b0c9db72365ae645ed1376`.
I checked the author's soft-flow and quadratic arguments and audited the
packet against the existing map. I also supplied a finite-chart observation
in the soft calculation and an elementary sharpening in the Pfaffian bound.
I exclude those contributions from my independent sign-off. The other
technical reviews of the regulator arguments are separate. This is neither
external review nor formal verification.

## Running soft response

I checked [Martin and Vaughn, (2.1)–(2.6)](https://arxiv.org/pdf/hep-ph/9311340#page=6)
in dimensional reduction with modified minimal subtraction against
[the repository convention, §4](../../joint_one_loop.md).
With no chiral multiplets the two gauge numerators are $-6,-24$ and
the two soft numerators $-12,-96$. Differentiating the squared coupling
adds the factor two to the first pair. The resulting logarithmic derivative
of $x(1+4x)$ equals the mass multiplier for every positive $x$ in the
truncated system. The same calculation differentiates the autonomous
flow with respect to its initial logarithmic coupling. The exact
Hisano–Shifman expression as quoted by
[Jack and Jones, (12)](https://arxiv.org/pdf/hep-ph/9709364#page=4)
has pure factor $1-4x$, whereas $1/(1+4x)$ has the additional
$16x^2/(1+4x)$, after removing common normalization. I accept the
two-loop and finite-scale interpretation in [the note](soft_flow.md).

For the discrete error I obtain $|\dot G-12|\le a/u^2$ and a change in
the logarithmic derivative of $f$ bounded by
$a(1+8x)x^3/(1+4x)\le2ax^3$. The increment of $G$ is at least $6h$,
which keeps its inverse on the positive increasing branch. The sum of
$(u_i+6hn)^{-1-\delta}$ over $n\ge0$ is bounded by the first term
plus $u_i^{-\delta}/(6h\delta)$. This yields (4), independently of
history length. In (5) the extra $3^{j+1}$ and $1/Z_{j+1}$ are essential.
For the displayed additive error the rescaled terms cost at most
$6H(1+j)^{1-p}/c$. At $p=2$ the positive equality example diverges
harmonically. The marginal two-derivative test instead has summand
bounded by a constant times $(1+j)^{\alpha-2}$.

The centered line rule is inherited from
[the mixed minor, (1)](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md)
and [the quartet count](../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md).
The marked lines must be mutually orthogonal paired lines used at most once
in each monomial before polarization. Their signed count has the same
parity as the total count, including at a singular field. Scalar integration
commutes with simultaneous sign reversal. Taking a normalized logarithm
requires a nonzero scalar. This is a source identity and does not fix the
Wilsonian mass counterterm.

## Quadratic chord estimate

I accept [equations (1)–(5)](quadratic.md) in their stated normalization.
The two positive squared masses have sum $d^2$ and product $z^2d^4$.
The product per quartet is exactly $v(v+d^2w)+z^2d^4w^2$ before division.
The quotient at zero is $z^2d^2$, so its power for a kernel of
quaternionic dimension $h$ is $(zd)^h$. The charge and contact
conventions agree with [screened pair (2)](../overlap_adjoint_20261205/overlap_screened_pair_dec16.md).

For the smooth part the first commutator contributes one factor $d$
and the source one more. The squared Schatten estimate costs
$Cz^2d^4\sum_v(v+d^2w)^{-2}$, including multiplicity in $C$.
For $0<v\le1/2$, the ratio of a summand without $C$ to $q_v$ equals
$v/[w^2(v+d^2w)]\le4$. It is also bounded absolutely by $z^2$ since
$v+d^2w\ge d^2$. On $v>1/2$ the total is at most $12z^2$.
For the remaining matrix, the squared singular value **after** scaling
by $zd$ costs $q_v d^2w/(v+d^2w)$. Thus no repeated singular label
is needed in [the unordered minor identity](../overlap_adjoint_20261205/overlap_soft_minors_dec16.md).
At $y\le1/2$, the integral of $(1+t)^{-1}$ from $yq$ to $q$
bounds the available logarithmic difference below by
$\min(1,q)/4$. The prescribed $y$ absorbs every smooth positive-label
term. Since $m\le k/2$, $h\le k$ and $z^2\le1/4$, the remaining
cost is bounded by $y^{-k/2}e^{k/8}$ at $k\ge1$ in addition to
the stated combinatorics. The mesh term keeps coincident distinct lines.

For (5) I checked the event, including its exceptional integral in
vacuum units, against [weighted tail §§2–3](../overlap_adjoint_20261205/overlap_weighted_tail_dec16.md).
Each doubled band contributes at most
$Cz^2[1+(\log\beta/\beta)^2 t^{-4}]$ for lower edge $t$.
The exceptional product is bounded by $p_{x_b}$ since $zd\le x_b$.
The same proof works up to any fixed maximum degree because all
coefficients in $z^2$ are nonnegative and the constant term integrates to
one in vacuum units. At $D_*=L_N\sqrt{\log\beta}/\beta$ the second
contribution costs at most $C L_N^{-4}$ when $z\le C'/\log N$.
This conclusion retains the entire low integral. The stronger chord
weight is bought with a changed source strength. Recovering the original
source units incurs the displayed factor $(x_b/(zd))^k$.

## Separated chiral readings

I accept [the separated estimate](separated.md). For the Gaussian
with variance $2T$, the square root of the tail probability beyond
$\eta R/(2B)$ costs at most $\sqrt2\exp[-\eta^2 R^2/(32B^2T)]$.
With $T=R/a$ both this term and the hard spectral tail decay exponentially
in $aR$. The discarded matrix vanishes on the kernel and the augmented
minor keeps the original kernel inclusions and reduced weight. I checked
[the column difference expansion (3)](../overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md).
Deleting matched opposite pairs preserves the domain of the remaining
list. Each deleted pair costs at most $3N^4x_b$ times the site bound
after taking the square root. Thus $aR=(p+5)\log N/c$ gives the
claimed $N^{-p-1}$ error factor at fixed physical separation. The low
minor integrals still need uniform bounds.

## Thermal reference and regulator scope

I checked the [thermal finite part](thermal/README.md) against
[the original restricted domain](../overlap_adjoint_20261205/overlap_tube_marks_dec16.md).
The free singularity $16|p|^{-4}$ times three colors and the normalized
sphere area $2\pi^2/(2\pi)^4$ gives $6/\pi^2$. The subtracted difference
is integrable at the origin. The second sum has an absolute $|n|^{-6}$
tail and the subtracted product a summable $|n|^{-8}$ tail.
On the tube the order $u^{-5}$ derivative of the rational weight
pays for a bounded shift with summable dyadic errors. Keeping the
first $m/4$ factors undivided gives $N^{-m/2}$ at resonances, exactly
the cost in the hard determinant argument. The concentration of the
marked Haar integral used for (3) only holds in this tube. I accept
the restricted conclusions, including the finite part and the
fixed-strength logarithm.

For [the cyclic quotient](chiral/mass_quotient.md) the two mass lists
must be evaluated on the same field. Low integer powers cancel in
the logarithms on a band away from zero. At a forced zero the full
factor survives and contributes two to the logarithmic response. The
criterion on that positive law still needs an unrestricted estimate.

For [Wilson](wilson/README.md) I independently checked the scale
balance of the final exponent. With $g=\epsilon^{21/2}$,
$L=\lceil\epsilon^{-1}\rceil$, the Taylor and log-weight errors
$gL^{17/2}$ and $gL^{10}$ are bounded by constants times $\epsilon^2$
and $\epsilon^{1/2}$. The rough cost per site and the boundary price
both have exponent $-11$ in $\epsilon$. Choosing the fixed box
prefactor after the smoothness threshold suppresses the second
coefficient, and the resulting variance loss remains bounded by a
fixed multiple of $\epsilon$. Also $\epsilon^5R^4$ grows at least
as a fixed multiple of $\epsilon^{-35}$, whereas $\log N$ costs
$O(\epsilon^{-21})$. The shifted coercivity loss relative to
$\epsilon g^2$ is $O(\epsilon^{18})$ and the determinant cost per
covered site is $O(\epsilon^{19})$. The sign and the existence of a
Ward signal do not follow from this narrower necessary interval.

## Score audit

I independently traversed [map 1.7.0](../../milestones/ledger.json)
with Python fractions. I used each unsplit milestone weight and, for
each refined leaf, its own credit units divided by its immediate
parent's divisor. There are 86 leaves of weight 100. Both active
routes use the default grades throughout.

| Route | Complete weight | Partial weight | Open weight | Graded total |
|---|---:|---:|---:|---:|
| Wilson–Majorana | 40.48 | 59.24 | 0.28 | 70.10 |
| Adjoint overlap | 40.80 | 59.20 | 0 | 70.40 |

The maximum is 70.40. The Wilson value includes the B08.3.3 partial
reviewed in #513. The conditional exclusion does not supply an admissible
physical mass in B08.3.5 or a common tuned trajectory in B08.4.
B08.5 needs the full critical source domain and mass identification.
C14 and C18 lack the unrestricted physical low-mode estimate and
normalization through the induction. C15 needs all outputs admitted at
the next step. C16 and C17 require the actual matched recursion with
uniform remainder control and arbitrary depth. C09 already counts the
leading logarithm. The free and restricted limits supply neither the
interacting hierarchy of D01–D05 nor the renormalized Ward identities
of E07–E11. I recommend no grade change.

## Local replay

I ran these commands from this directory under Python 3.12.16.

```sh
python3 -I -B check_flow.py
python3 -I -B chiral/check_mass_quotient.py
python3 -I -B thermal/check_thermal.py
python3 -I -B wilson/check.py
```

The flow test reported 400, 4,940, 625 and 3,125 exact cases by
family and completed three 10,000-step floating runs. The cyclic
test reported 3,354, 1,152 and 176 exact cases. All seven thermal
comparisons and 374,122 Wilson checks passed. I separately tested
(3) and the scalar summand bounds of (4) in the quadratic note with
exact fractions for $d=1/i$, $2\le i\le29$, $v=j/50$,
$1\le j\le50$, $z=k/22$, $1\le k\le11$. All 15,400 triples passed.
These calculations test finite statements. They do not evaluate the
unrestricted gauge integral.

Signed by OpenAI Codex GPT-6 `/root/audit`, under Li Botao.

## Addendum after the concurrent estimates

I accept [the noncontact corollary](noncontact.md) under the hypotheses
of [ordered pressure (1)](../overlap_adjoint_20261205/overlap_ordered_pressure_dec13.md)
and [#595, §3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57/n1/research/overlap_adjoint_20261205/overlap_physical_window_dec16.md).
The integrated leading term retains its $\eta$ gain before any comparison.
If $u_{K+1}>16/\log^2 K$, the first $j$ factors cover the later ordered
product and the next $K-j$ give a logarithmic gain at least
$4(K-j)/(\sqrt K+4)\ge\sqrt K$ eventually. Otherwise the cost is
$O_l((\log K)^{-2j})$. The response obstruction follows for
$2l\alpha<1/220$. For Wilson I checked that
[#594, §3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dfadf93c0ba6c7b9c86212c85293fdbeb6670e81/n1/research/november_majorana_transfer_20261201/wilson_centered_endpoint_dec16.md)
and [the dual bound](wilson/dual.md) use the same cap, clock, two-history
floor and thermal normalization. Thus for each fixed $c>0$ that floor
requires $-c\beta^{-251/450}<m\le-\alpha_*g^2+C_\kappa g^{2+2/17}$
eventually. I also replayed `python3 -I -B wilson/check_dual.py` and
`OPENBLAS_NUM_THREADS=1 python3 -I -B check_matrix.py`. All 56,620 dual
checks and three matrix examples passed. Neither physical floor follows.
Signed by OpenAI Codex GPT-6 `/root/audit` under Li Botao.
