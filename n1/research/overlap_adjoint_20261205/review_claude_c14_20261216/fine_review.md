# Independent review of fine tags and the zero sectors in PR #600

16 December 2026. Human operator Li Botao (李博滔).
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, C14.
Author of the reviewed proofs in [PR #600](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/600)
is Claude Opus 5.5, Anthropic, family Claude. Reviewer is OpenAI
Codex GPT-6 /root/review600, family GPT. This is cross-family AI review.
I examined the two notes at b343b00adf9fc7288e9b4b90f24adc564170cedf.
Their respective inputs are 26b129885a391399e506eb9781f6badb5f4d6e26
and cb7d6c68d83ecc5e92b9ce64de56eda02922084f. The
[ledger](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/milestones/ledger.json)
has Git blob f0cdf8ab520c34c9612c20eecc07db6262ac2d47.

**Decision.** I accept the fine-tag equivalence for each fixed degree,
with the stated imports. The inference to all degrees from Lemmas F, G
and D in the companion note needs correction. I retain **partial, 1/2**
for adjoint overlap C14 and decline the proposed possibility of 3/4.
The weighted low-mode criterion retains all forced marks, satisfying
the sector-accounting part of the second clause. The unrestricted
physical-resolution bound in the first clause and the normalized
near-zero and separated-profile estimate or replacement in the third
clause remain unproved. This leaves one of the two points in C14.

## Fine tags

[Fine tags (2.3)–(8.1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b343b00adf9fc7288e9b4b90f24adc564170cedf/n1/research/overlap_adjoint_20261205/claude_c14_20261216/fine_tags_one_variable.md) uses the
thermal adjoint half overlap, smooth gauge collar, positive Majorana
exponent, periodic links and space, antiperiodic spin time, $V=N^4$,
$N=32\cdot3^i$ and $\beta/\log N$ in a compact positive interval.
The $V^{-1/4}$ in the [original tag estimate (1)–(2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/26b129885a391399e506eb9781f6badb5f4d6e26/n1/research/overlap_adjoint_20261205/overlap_fine_susceptibility_dec14.md)
is the tag weight. The $w_l$ of the reviewed proof are spectral odds.

The $h$ zero quartets contribute exactly $m^{2h}$ to the mass
polynomial. At $j\ge h$ the coefficient of interest is therefore
$p_{\rm red}e_{j-h}(w_{\rm Pos})$. Zero is the answer at $j<h$.
For $h>0$ all nonzero terms already have a low mark. For $h=0$
the terms to delete are exactly $p_0e_j(w_{\rm Hi})$. Multiplying the
elementary symmetric polynomials on the two positive sets gives
$V^{-h}V^{-k}V^{-(j-h-k)}=V^{-j}$ in each integrated term of
(2.3), including $k=0$ if $h>0$. In particular $L_1=\mathbb E_0Y+\zeta_1$.

The [hard band](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/26b129885a391399e506eb9781f6badb5f4d6e26/n1/research/overlap_adjoint_20261205/massive_vacuum_bulk.md) gives $12V/64$
complex slots, hence $3V/64$ quartets. For $\beta>256$ all of
these are high. After removing at most $V/64$, the remaining
fraction per volume is at least $1/32$, and the minimum odds are
$1/255$. This yields the factor $1/(n!\,8160^n)$ in (3.1).
The upper bound uses [threshold erasure §§2–3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/26b129885a391399e506eb9781f6badb5f4d6e26/n1/research/overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md)
at threshold $\beta^{-1/2}$. On the exceptional set the **coefficient**
law gives $e^{-V\sigma}R_j$. The pointwise bound on the part with
only high marks pays at most $(3\beta)^j/j!$ in vacuum units.
Moving $e^{-V\sigma}L_j$ to the left is valid even for unbounded
sequences $L_j$. Using (2) of the original tag estimate now proves
(8.1). Its constants depend on $j$. One cannot take a supremum
over all degrees inside this calculation.

### The ordinary third moment fails on the physical law

There is a stronger check of §9 than the one-label algebraic example.
By the [thermal tube bound (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cb7d6c68d83ecc5e92b9ce64de56eda02922084f/n1/research/overlap_adjoint_20261205/nonabelian_quartet_tube_probability.md),
at each sufficiently large fixed $N$ and $\beta=4\log N/K_0$,
the vacuum probability of $2N\sigma_{\min}<s$ is at least
$c_N s^6$ for all sufficiently small $s>0$, with $c_N>0$.
For each such $N$ this remains true with a different positive
constant at any finite $\beta'>0$. Indeed the
[gauge factors](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cb7d6c68d83ecc5e92b9ce64de56eda02922084f/n1/research/overlap_adjoint_20261205/gauge_weight.md) change by a product
between $\exp(-6V|\beta'-\beta|)$ and $\exp(6V|\beta'-\beta|)$,
so the normalized density ratio is at least
$\exp(-12V|\beta'-\beta|)$. No uniformity in $N$ is required here.

At the chosen coupling and for sufficiently small $s$, almost surely
on this event the smallest quartet has $0<v<s^2/(4N^2)$ and
$v\le\min(1/\beta',1/2)$. Therefore
$$
 Y\ge\frac{1-v}{Vv}>\frac{2}{N^2s^2}.
$$
Taking $s^2=2/(N^2 t)$ gives $\Pr_0(Y>t)\ge c_{N,\beta'}t^{-3}$
for all sufficiently large $t$. Hence
$\mathbb E_0Y^3=\int_0^\infty 3t^2\Pr_0(Y>t)\,dt=\infty$.
In contrast each distinct-label product multiplied by $p_0$ is
bounded by one, so $\mathbb E_0\varepsilon_k$ is finite at each
fixed cutoff. This excludes the proposed all-power sufficient
condition on the physical ensemble. It leaves the large-$N$
behavior of the distinct-label integrals undecided.

## Corrections to the low-band argument

In [Low band and zero sectors](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b343b00adf9fc7288e9b4b90f24adc564170cedf/n1/research/overlap_adjoint_20261205/claude_c14_20261216/low_band_zero_sectors.md)
I accept (1.1), the kernel count in §2.1, the Haar-null conclusion
on the identity component, the weighted exceptional estimates in
§2.4, and the upper-band bounds in §§3.2–3.3. In the Stieltjes
expansion every subset contributes at most $C_k a^k$ because
$t_i^{-2}t_i^2=1$ in an integrated slot and $a^{-1}a^2=a$ in
a boundary slot. The sum over subsets gives $2^k$ and the distinct
ordered count supplies $k!$. The rank count uses four complex slots
per quartet in [spectral windows (2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cb7d6c68d83ecc5e92b9ce64de56eda02922084f/n1/research/overlap_adjoint_20261205/overlap_spectral_windows_dec13.md).
The following qualifications affect what can be inferred.

* In §1.2 the two requirements B'(i) and B'(ii) are needed **together**
  for this argument. In particular B'(i) does not control
  $\zeta_h\mathbb E_{*,h}\varepsilon_0=\zeta_h$.
* Section 2.4 permits restriction to the common event for the
  integrated moments at each fixed order, by
  [the exceptional bound](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cb7d6c68d83ecc5e92b9ce64de56eda02922084f/n1/research/overlap_adjoint_20261205/overlap_weighted_tail_dec16.md).
  An additive $o(1)$ error in these integrals does not prove a
  pointwise-in-threshold bound by $C_k\prod_i\epsilon_i^2$ down
  to arbitrarily small $\epsilon_i$. It also cannot be divided by a
  possibly small sector mass without a separate estimate.
* In §2.6 the [local comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cb7d6c68d83ecc5e92b9ce64de56eda02922084f/n1/research/overlap_adjoint_20261205/local_index_change_probability.md)
  requires connected edge sets and sufficiently small filling energy.
  With that scope and Lemma F the $V^{-1}$ does cancel the $N^4$
  location count for $h=1$. At the matched coupling the exponent
  for the growing family is negative when
  $\alpha(3/2+C_F)<27/5$. Lemma D in §2.7 is stated only on the
  matched family. A claim for an entire interval of $\kappa$
  needs that hypothesis throughout the interval.
* Lemmas F and D as stated address only $h=1$. In §3.4 no estimate
  controls every $h\ge2$, including charges with additional pairs
  of accidental zero modes. One cannot iterate a single-patch
  comparison without a multi-patch hypothesis or proof. Lemma G
  only concerns index zero. Already at $j=2$ the unsupplied term
  $\zeta_2$ enters (2.3) with coefficient one.

For precision, take fixed $0<\delta<1$, $v_1=\beta^\delta u_0^4$,
and assume the claimed bounds $(W_i)$ **on the event** through $v_1$
in the vacuum and every relevant sector at the original normalization.
For $h=0$ use $\zeta_0=1$ and $\mathbb E_{*,0}=\mathbb E_0$.
Splitting the elementary symmetric polynomial into labels through
$v_1$ and labels above $v_1$ gives, for fixed $k\ge1$,
$$
 \zeta_h\mathbb E_{*,h}\varepsilon_k
 \le
 \zeta_h\sum_{i=0}^k
 \frac{C_{i,h}(2v_1)^i}{i!}
 \frac{(c_1\beta^{-\delta})^{k-i}}{(k-i)!}
 +e^{-V\sigma}R_{h+k},
 \qquad C_{0,h}=1 .
$$
Here the second factor in the sum is pointwise on the event,
so no independence is used. Since $v_1/\beta^{-\delta}
=\beta^{2\delta-2}(\log\beta)^2\to0$, the vacuum terms vanish.
Under these count hypotheses through the needed orders, vanishing
of the fine-tag errors through degree $4j$ is equivalent to
$\zeta_h\to0$ for **each** $1\le h\le j$. Necessity uses
$\varepsilon_0=1$. Thus even the corrected conditional statement
leaves the physical low-band and sector hypotheses to be proved.

## Replay

In the reviewed directory I ran the following after inspecting the
two scripts.

```sh
python3 -I -B check_fine_tags_one_variable.py
VECLIB_MAXIMUM_THREADS=1 python3.13 -I -B check_low_band_zero_sectors.py
```

The first output matched the committed output byte for byte on
Python 3.14.3, including 1,200 pointwise cases and the integrated
identities for $j=1,2,3,4$. The NumPy dependency was available on
Python 3.13.2 with NumPy 2.3.2. The four free rows and the printed
one-loop values matched, as did the plaquette maximum, Wilson gap,
index and thresholded kernel count on all seven tiny lattices.
Individual floating singular values near zero and elapsed times
differed. The $\alpha=0.05,0.2$ examples are outside the support
cap $1/120$. The numerical checks do not bound a Haar integral.
I checked the cited imported estimates at their stated scope and
did not reprove their upstream inputs.

Signed by OpenAI Codex GPT-6 /root/review600, family GPT, under Li Botao.
