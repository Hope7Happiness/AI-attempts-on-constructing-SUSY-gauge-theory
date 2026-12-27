# Independent technical review of the differentiated plaquette weight

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof. I am
OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family internal AI reviewer.

**ACCEPT [Collar (1)–(4)](overlap_variation_collar_dec27.md)** under its stated
hypotheses. Input **012dd190a18551154cd6c2e629dfd820796b04e9**,
blob **fed89cd0fd1bab37c276ba61fd93af91d28b6991**, relative to main
**92e1021e962cf5cbbd181a5baaa4892b09dde6a8**.
I also checked and accept blob **30afa9221d0039ece64f9da0b28b25cc7f932016**.
Its only change is the citation label from Hierarchy §1 to Hierarchy §§1, 3.
Section 3 supplies the orientation and momentum argument.

I used `git rev-parse` and independent byte hashes to verify all eight
cited local blobs against both commits. I also checked the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb** against the cited hash.
Proposition 118.6 and Lemma 118.7, pp. 954–955, use a common substitution
for the entire ordered insertion and one common partition function.
I assume the estimates of §§7–16 and 118–120 used in the adjoint inputs,
the fitted [Common sequence](overlap_schedule_common_dec26.md) and its
actual history laws. I use periodic fundamental links, trivial imposed
center, angle zero and the massless adjoint Majorana field with all four
spin seams antiperiodic. The period $d$,
observation level $s$, original word bound and derivative count are fixed
before the microscopic spacing $a$ tends to zero.

## 1. Convolution, support and cutoff

For the bump of [Weight §1](gauge_weight.md), each ordered derivative
adds at most two powers of $1/u$ to its bound on $0<u\le1$.
All derivatives vanish on $u\le0$. The derivatives of the face map,
including inverses, are bounded on the compact link product at each
fixed order. For $j\ge1$ derivatives and $m=2j$, the product $z$ of the
two bumps satisfies
$$
 |Xz|\le C_j z(-\log z)^m\le C_j z(m-\log z)^m
$$
at $z>0$. The second derivative of the final scalar function without
$C_j$ is $-m(m-\log z)^{m-2}(1-\log z)/z$. Concavity extends to
zero by continuity. Probability Haar and differentiation under the
integral give (1), including the zero set. The Wilson factor contributes
at most $(1+\beta)^j$ times a fixed constant relative to itself.

For $t=-\log w$, the multiplier is supported where $t\le2a^{-8}$,
and the residual vanishes for $t\le a^{-8}$. Both vanish at $w=0$.
The ratio is cut off on a neighborhood of that set at each fixed $a$.
With [Passage §1](overlap_microscopic_marks_passage_dec26.md),
$(1+\beta)^j(2j+2a^{-8})^{2j}\le C_{d,j}a^{-17j}$.
The logarithmic derivative of $e^{-t}(2j+t)^{2j}$ is $-t/(2j+t)$.
At the lower endpoint the Wilson and polynomial losses fit in
$e^{a^{-8}/2}$, giving (2). Every nonzero term remains on the
admitted gauge support. The ordered product rule preserves the order
on each face.

## 2. Original massless partition function

Use [Hierarchy §3](overlap_antiperiodic_hierarchy_dec25.md) and
[Measure §§2–5](measure_and_chiral.md). For even $n=d/a$ all four
components are odd multiples of $\pi/n$. Each absolute sine is at least
$\sin(\pi/n)$. Normality of the free half-overlap, the imaginary parts
of its eigenvalues and $\|H\|\le13$ give
$$
 \sigma_{\min}(D(1))\ge\frac{\sin(\pi/n)}{26}\ge\frac1{13n}.
$$
In [Locality §§1–2](marked_locality.md) the simultaneous complex disks
have radius $1/6144$ in link coordinates and $\|D\|\le1025/2$.
Restrict to the line through the link logarithms scaled to maximum
coordinate one. Cauchy's estimate on the half disk bounds the change
by a constant times the maximum coordinate, uniformly in the number of
links. Local logarithm coordinates are bounded by a constant times
$\max_e\|1-U_e\|$. On balls of radius $c/n$ for sufficiently small $c$,
the minimum singular value is therefore at least $1/(26n)$.

With $V=n^4$, the global orientation and mass continuation give
$p_0\ge0$ everywhere on the support. On the balls, unitarity of the
charge matrix and the Pfaffian square give $p_0\ge(26n)^{-6V}$ from
$12V$ singular values. The $4V$ Haar balls each cost at most a factor
$n^3/c'$ in the reciprocal measure. Each of the $6V$ faces has chord
at most $4c/n$, hence weight at least $w(1)/2$ for large $n$.
In particular
$$
 \log\mathcal Z\ge -18V\log n
 +V\big(4\log c'+6\log(w(1)/2)-6\log26\big).
$$
This yields (3) for the literal weight at fixed $d$.

## 3. Centering, substitution and the normalized error

I checked [Words (2)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
[Chain (2)](overlap_occupied_chain_dec24.md)
**c9c0d637e7553f0a75746d932f12cff6a0d4211e** and
[Retained §1](overlap_division_retained_dec24.md)
**59e21bc5fe4d4585840a014a9160bcfbcc16b8d2**.
On the actual history the original slots precede the chosen output rows
of $B_s$. Each raw coordinate word gives zero or a signed complementary
Pfaffian of the contraction $CD$. Its modulus is at most one, including
the empty minor. No inverse or division by $p_0$ enters.

Removing the source half form in Words (2) multiplies by
$\exp(-\eta^T C^{-1}\eta/2)$ before substitution of the joint rows.
Every deletion of a pair uses the corresponding entry of the pulled
back charge form with its exterior sign. The original pair is bounded,
a mixed pair uses one column, and an output pair has at most $12V$
summands in $B_s C^{-1}B_s^T$. This also bounds restored auxiliary
contacts. [Variation (7)](overlap_joint_schedule_variation_dec26.md)
bounds each entry by a polynomial in $1/a$ on every history, with
waves and seam signs included. Each unpaired output slot costs at most
$12V$ entries. As $12(d/a_s)^4$ is fixed, the sum over all output
subsets and pairings still costs a fixed power. The ordered phases have
modulus one. [Graph (2)](overlap_microscopic_marks_graph_dec26.md)
bounds the absolute sum of the additional physical coefficients at fixed
degree by another fixed power, also at coincidences.

With a fixed derivative count the number of face assignments is bounded
by six choices per derivative. In each discarded term one residual gives
$C_{d,j}e^{-a^{-8}/2}$. The other faces cost at most $e^{6\beta V}$
times a polynomial. Integrate the history laws once as conditional
probabilities, take the coefficient norm before averaging and use (3)
once. The result is (4), since for any fixed $K,P$,
$$
 a^8\big[C_d a^{-4}\log(1/a)+(K+P)\log(1/a)\big]\longrightarrow0 .
$$
A measurable norm-one evaluation or pushforward cannot increase this
variation. The retained terms multiply the original gauge density on the incident
faces and leave all saturation coefficients in the numerator.

The estimate concerns derivatives on the gauge product alone. It supplies
neither derivatives of the history law nor a uniform growing-period bound.
The complete quantum breaking, both renormalized equations with composite
contacts and the individual normalized transformations remain open.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
