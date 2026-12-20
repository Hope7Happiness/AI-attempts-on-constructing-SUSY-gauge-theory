# Two-loop trajectory matching and the chiral growth budget

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5. Li Botao, operator. OpenAI Codex
GPT-5 `/root`, 20 December 2026. Input main
`8eca7a768ef9a128ea8f6cda95dcbfc291bb731d`.

**Result.** The one- and two-loop coefficients, with a bounded higher-loop
remainder, determine the canonical weak-coupling trajectory more sharply
than classical dimensions. If the bare lattice coupling is matched to that
canonical coupling with a constant scheme shift and an inverse-coupling
remainder, they give the conditional candidate lattice trajectory

$$
 \beta_N={3\over\pi^2}\log N+{1\over\pi^2}\log\log N+\beta_*
 +O\!\left({1+\log\log N\over\log N}\right).                     \tag{1}
$$

Under that matching hypothesis, the translated gain `beta^(-3/50)` is a
`(log N)^(-3/50)` gain up to a relative error of order
`(1+log log N)/log N`.  A noncontact term which survives that gain must
therefore grow by at least `(log N)^(3/50)`.

The chiral anomaly multiplet gives a useful conditional exclusion before blocking. In
any scheme in which the RG-invariant gauge-kinetic insertion is
`[-beta_g(g)/g^3] Tr W^2`, its matching factor tends to a nonzero constant;
its anomalous dimension begins at `g^4`, not `g^2`.  Hence this protected
local chiral insertion, when bounded in the original-vacuum source norm,
cannot provide the required logarithmic growth.
The remaining terminal marked-neutral sums are multilocal and are not yet
identified with this protected insertion.  Proving that identification,
with a bounded mixing remainder and every physical source retained, is the
precise missing supplier; chiral charge alone does not control them.

## 1. Bounded-remainder trajectory theorem

Use the canonical continuum coupling `g` and put `B=4/g^2`. This `B` is
not identified with the bare lattice `beta` in this section. For pure
four-dimensional N=1 SU(2) super Yang--Mills,

$$
 {dg\over dt}=-b_0g^3-b_1g^5+R(g),\qquad
 b_0={6\over16\pi^2}={3\over8\pi^2},\qquad
 b_1={24\over(16\pi^2)^2}={3\over32\pi^4},                       \tag{2}
$$

where `t` is logarithmic inverse length.  Assume only

$$
                         |R(g)|\le K g^7                          \tag{3}
$$

on the weak-coupling interval. Direct differentiation,
without a classical scaling assignment, gives

$$
 {dB\over dt}=A+{C\over B}+\rho(B),\qquad
 A={3\over\pi^2},\quad C={3\over\pi^4},\quad
                       |\rho(B)|\le {128K\over B^2}.               \tag{4}
$$

Let `c=C/A=1/pi^2` and `F(B)=B-c log B`.  If

$$
 B\ge B_*\ge\max\left(2c,\sqrt{256K/A}\right),                    \tag{5}
$$

then `dB/dt >= A/2`, and

$$
 \left|{d\over dt}F(B)-A\right|
 \le {Cc+128K\over B^2}.                                          \tag{6}
$$

It follows by integrating with `dt <= 2 dB/A` that the limit

$$
 C_* = \lim_{t\to\infty}[F(B(t))-At]
$$

exists and obeys the explicit tail estimate

$$
 |F(B(t))-At-C_*|
 \le {2(Cc+128K)\over A B(t)}.                                    \tag{7}
$$

Since `dF/dB=1-c/B >= 1/2`, inversion of (7) gives constants
`t_0,K_0` and `beta_* = C_*+c log A` such that

$$
 \left|B(t)-At-c\log t-\beta_*\right|
 \le K_0{1+\log t\over t},\qquad t\ge t_0.                        \tag{8}
$$

To pass from (8) to (1), assume the explicit scheme-matching estimate

$$
 \beta_N=B(\log N+\tau)+\kappa+\epsilon_N,
 \qquad |\epsilon_N|\le {K_{\rm match}\over B(\log N+\tau)}.       \tag{9}
$$

Here `tau`, `kappa`, and `K_match` are fixed. Substitution in (8) proves
(1), after absorbing the fixed scale and scheme shifts into `beta_*`.
This is a conditional candidate trajectory. Neither perturbation theory
nor a fixed scale conversion alone proves (9) for the bare lattice law.

For comparison, the canonical NSVZ expression for SU(2),

$$
 {dg\over dt}=-{3g^3\over8\pi^2}
          \left(1-{g^2\over4\pi^2}\right)^{-1},                    \tag{10}
$$

gives `dB/dt=A/(1-c/B)` and therefore `F(B)=At+constant` exactly.
Equation (8) is the stable version needed when only two loops and a bounded
remainder are used.

## 2. Translation of the normalization gain

Assume (9). Let `q=3/50`. Equations (8)--(9) and the mean-value theorem
give, for all sufficiently large `N`,

$$
 \left|{\beta_N^q\over[A\log N]^q}-1\right|
 \le K_1{1+\log\log N\over\log N},                                \tag{11}
$$

and the identical estimate with exponent `-q`.  Therefore the
`beta^(-3/50)` translated gain in
[the normalization handoff](overlap_normalization_dec16.md) cannot turn an
extensive or polynomial-in-`N` allowance into an individual terminal
quartet bound.  It kills a bounded noncontact coefficient, but a persistent
one must carry at least the reciprocal factor

$$
       [A\log N]^{3/50}
       \left[1+O\!\left({1+\log\log N\over\log N}\right)\right].   \tag{12}
$$

This makes the earlier cyclic-growth requirement quantitative on the
conditionally matched two-loop trajectory. It also shows why changing classical
dimensions cannot close the terminal normalization: the only available
gain is a small logarithmic power.

## 3. Chiral protection before blocking

Write

$$
 h(g)=-{1\over g^3}{dg\over dt}
      =b_0+b_1g^2+O(g^4).                                         \tag{13}
$$

Suppose a local gauge-invariant chiral insertion is normalized by the
anomaly multiplet so that

$$
        \mathcal I=h(g)\,\operatorname{Tr}W^\alpha W_\alpha       \tag{14}
$$

is RG invariant, up to the standard contact, equation-of-motion and BRST
terms.  From (3), for sufficiently small `g`,

$$
 {b_0\over2}\le h(g)\le {3b_0\over2},\qquad
 {2\over3b_0}\le {1\over h(g)}\le {2\over b_0}.                   \tag{15}
$$

Thus its multiplicative matching is bounded at all sufficiently weak
scales and converges to `1/b_0`.  If the remainder is differentiable with
`R'(g)=O(g^6)`, then

$$
 {d\over dt}\log h(g(t))=-2b_1g(t)^4+O(g(t)^6),                   \tag{16}
$$

so the possible anomalous growth integrates to a finite number.  The
one-loop `g^2` logarithm cancels. Let `I_N` denote the insertion (14) at
the cutoff, with its fixed physical normalization and all required source
contacts. Combining (11) and (15), any contribution of the form

$$
 c_N h(g_N)^{-1}\mathcal I_N,\qquad
 \sup_N|c_N|<\infty,\qquad
 \sup_N\|\mathcal I_N\|_{\rm original\ vacuum\ units}<\infty,     \tag{17}
$$

vanishes after multiplication by `beta_N^(-3/50)`.  Conversely, a
nonvanishing translated limit from this sector forces `|c_N|` to grow at
least as `beta_N^(3/50)` along a subsequence. The physical-norm hypothesis
is material: a bounded matching factor alone says nothing about a growing
matrix element.

The exact finite axial identity in
[onsite axial sources](onsite_axial_sources.md) removes forbidden charged
two-row terms and fixes their contacts before any blocking.  It does **not**
put the marked neutral determinants, their image multiplicities, or the
two-list event into the one-dimensional protected sector (14). Those
objects can mix with multilocal neutral operators.  A valid use of chiral
protection in C14 therefore needs a source-preserving mixing theorem of the
form

$$
 \text{terminal neutral response}
 =c_N h(g_N)^{-1}\mathcal I_N+\mathcal R_N,                        \tag{18}
$$

with bounded `c_N`, a uniform original-vacuum-unit bound on `I_N`, and
`beta_N^(-3/50) R_N -> 0` in the original massless vacuum units. Neither
the extensive clipped pressure bound nor the real filling estimates in
merged #689 prove (18).

## 4. Scope and next usable test

Equations (1), (8), (9), (11), and the protected-sector exclusion are
conditional analytic consequences of the stated bounded-remainder,
scheme-matching, anomaly-multiplet and physical-norm hypotheses. They do
not bound the physical terminal least singular value,
the mean mark count, the marked neutral sums, or the two-list probability.
They close no C14--C18 gate and justify no score change.  Thermal resonance,
accidental kernels and charged saturation remain present in the full law.

The next decisive test is not another classical power count.  It is to
construct (18) for the first marked neutral quartet with all terminal images
and contacts, or to exhibit a neutral mixing coefficient growing at least as
`(log N)^(3/50)`.  The former would remove that noncontact sector; the latter
would identify the precise obstruction that can defeat the translated gain.

Run
`python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_two_loop_chiral_budget_dec20.py`
for exact coefficient and differential-identity checks plus rational sample
tests of the remainder inequalities. The finite samples do not prove the
all-`B` analytic bounds; the written inequalities (5)--(7) do.

Signed by OpenAI Codex GPT-5 `/root` under Li Botao.
