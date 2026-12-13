# Translation bounds for products of distinct overlap pairs

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

## 1. What has to be averaged

Use the original $24V$ ordered tags, coefficient norm
$\|\cdot\|_1$ and diagonal weights $W$ of
[quartic saturation §1](overlap_quartic_saturation_dec13.md)
**397acd0e2b7d16fecad1773d5dcbeca28651e754**.
Thus $V=N^4$, with a signed temporal translation on spinors.
Write $W_x$ for the translate by the lattice site $x$.
The two signs on a translated diagonal entry cancel.
Let $\mathbb E_x$ denote uniform averaging over the $V$
sites. For an integer $n\ge2$ put

$$
 b_n=\frac1V\sum_{i\ {\rm tags}}|w_i|^{2n}.
$$

For a complex skew two-form $B$, split the one-particle
space orthogonally in two with no cross block in $B$.
Call the two blocks low and high. Let $G$ denote
$[\exp B]_{2n}$, the homogeneous component of degree $2n$,
or the part of that component containing at least one
low pair. More generally one can select any collection
of allowed counts of low pairs. Select **before** the
weight substitution. We prove

$$
 \boxed{\displaystyle
       \mathbb E_x\|G(W_x)\|_1\le C_n b_n\|G\|_1,\qquad
       C_n=\sqrt{\frac{(2n)!\,n^n}{n!}} .}                           \tag{1}
$$

In particular no inverse pair value is ever required
twice from the same skew pair. A bound by a power of
the norm of $B$ would lose this property. For any two
forms $B,B'$ of degree two we also have

$$
 \mathbb E_x\|[(\exp B-\exp B')(W_x)]_{2n}\|_1
 \le \frac{\sqrt{(2n)!/2^n}}{n!}\, b_n
     \|B-B'\|_1(\|B\|_1+\|B'\|_1)^{n-1}.                            \tag{2}
$$

## 2. Products

Write $H_{ij}$ for the coefficient of the increasing
pair $i<j$ of a two-form $H$. At each translation,

$$
 \|H(W_x)\|_1^2\le
 \sum_{i<j\ {\rm tags}} |H_{ij}|^2
               \frac{|(W_x)_{ii}|^4+|(W_x)_{jj}|^4}{2}.
$$

For nonzero $H$ divide by $\|H\|_1^2$, take power
$n/2$ and apply convexity to the resulting probability
average over pair ends. For each end its translate
runs through the sites at fixed tag type, so

$$
       \mathbb E_x\|H(W_x)\|_1^n\le b_n\|H\|_1^n .
$$

This holds also at zero. The coefficient of a product
of $n$ two-forms has at most $(2n)!/2^n$ ordered
splits into increasing pairs. Cauchy–Schwarz followed
by summation over disjoint pairs and then Hölder gives

$$
 \mathbb E_x\left\|\prod_{j=1}^n H_j(W_x)\right\|_1
 \le \sqrt{(2n)!/2^n}\,b_n\prod_{j=1}^n\|H_j\|_1 .                 \tag{3}
$$

Two-forms commute. Factor $B^n-(B')^n$ using $B-B'$,
apply (3) to each product and bound the remaining
scalar sum by the binomial expansion. Division by
$n!$ gives (2).

## 3. Partitioning the skew pairs

In each block use the orthonormal skew pairs of
[exterior marks §2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
Write $B$ as the sum of these simple two-forms,
each including its singular amplitude. A simple pair
squares to zero. Thus $G$ is the sum over selected
sets of $n$ distinct pairs, each set once. These
products are orthogonal in the unweighted norm.

Assign each pair independently and uniformly to one
of $n$ bins. Each given set of $n$ pairs fills every
bin with probability $p=n!/n^n$. For a subset $J$
of the bins, use in bin $j$ the sum $H_{j,J}$ of
its low pairs if $j\in J$ and of its high pairs
otherwise. Denote assignment expectation by
$\mathbb E$. Over $J$ of allowed sizes we get

$$
 \begin{aligned}
 \mathbb E\sum_{J\ {\rm allowed}}\prod_{j=1}^n H_{j,J}
      &=p G,\\
 \mathbb E\sum_{J\ {\rm allowed}}\prod_{j=1}^n\|H_{j,J}\|_1^2
      &=p\|G\|_1^2 .
 \end{aligned}
$$

Indeed a set filling the bins has exactly one
corresponding $J$. In the second identity each
squared bin norm sums the squared singular amplitudes
and their products give the squared norms of the
distinct orthogonal terms. After arbitrary weight
substitution the **first** identity survives by
linearity. Use (3) on each product in the sum,
then Cauchy–Schwarz over assignments and at most
$2^n$ choices of $J$. This gives

$$
 p\,\mathbb E_x\|G(W_x)\|_1
 \le \sqrt{(2n)!/2^n}\, b_n\sqrt{2^n p}\,\|G\|_1 .
$$

This proves (1) without assuming orthogonality after
weighting.

## 4. Application at exactly zero mass

Use the massless doubled polynomial $\Phi$ of
[massless exterior §§1–2](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9** at unit weight,
with $D$ the thermal half overlap, $C$ the charge and
the low space in the physical tags given by the
spectral projection of $|D|$ through $h$ there.
All auxiliary tags are in the high block. For the
degree $2n$ part of $\Phi$ with any fixed selection
of low pair counts, (1) holds on every field,
including singular fields.

Indeed in the raw charged $\lambda$ integral alone
replace $D$ temporarily by $D+\epsilon(1-D)$,
$0<\epsilon<1$, keeping the independent auxiliary
contact and its division by $\operatorname{Pf}(-C)$.
This polynomial deformation is used only for
continuity. The physical massive doubled source
has extra mixed terms. The deformed physical
squared singular values are $v_i+\epsilon^2(1-v_i)$
with $v_i$ those of $D$ squared. The fixed spectral
projection commutes with this deformation and
respects charge transpose. Hence at positive
$\epsilon$ there is no cross block and one applies
(1) multiplied by the modulus of the vacuum
Pfaffian. The selected part is the projection onto
the corresponding numbers of low slots in the
**undivided** polynomial. Take $\epsilon$ down to
zero in these finitely many coefficients. This
also proves the claim on strata whose first nonzero
coefficient requires several complete quartets.

In a translation invariant gauge integral of the
norm one may translate the weights first, by
covariance of the original unweighted expression.
One can split on a geometric event after this
average without requiring invariance of that event.
A measurable rectangular substitution with
$TT^\dagger\le W^2$ is bounded by the original
weighted norm, by the contraction in quartic
saturation §1. This domination precedes translation.
Constants in (1)–(2) depend on degree.

[Exact checks](check_overlap_pair_partition_dec13.py)
test pair assignments, both identities, changes
of basis and weighted products.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
