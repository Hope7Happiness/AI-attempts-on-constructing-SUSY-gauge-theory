# A uniform relative estimate on matched thermal boundary layers

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use the same thermal spin, full massless adjoint Majorana
field and charge as in [boundary sign (1)–(5)](overlap_boundary_sign_dec20.md)
at **c074590b967f538138163da9e285cc41ee204696** and
[paired minors (1)–(3)](overlap_boundary_minors_dec20.md)
at **127d4df22939d5b57c248e0703bf1ab781e34a54**.
Take $N=32\cdot3^i$, $V=N^4$, $T=1+\log N$, $0\le\beta\le B T$
with fixed $B$. Use the original [smooth gauge weight](gauge_weight.md)
and [cut coordinates](overlap_cut_observation_dec19.md).

## 1. A common compression

Fix $C_0>0$. Use any nonempty class of halves of positive
internal gauge weight with $S_A\le C_0 N T$. Within each
of the first and last $\lceil C_1 T\rceil$ layers require
each internal link to belong to its specified cell of
fundamental chord diameter $N^{-100}$. Take $C_1$ sufficiently
large. All other internal links are free of any matching
requirement. Any two halves in the class give an admitted
pair by [two-cut average §3](overlap_cut_average_dec19.md).
Fix a member $A_0$ of this class. On $E_+\mathcal H$ write
$\widehat Z_0=\widehat Z_{A_0}$ and
$H_0=\mathrm{sign}(\operatorname{Re}\widehat Z_0)$ here
for the Hermitian background involution, taking $+1$ at zero.
It commutes with the common antiunitary $Q_{\rm H}\mathcal J$
of sign §3. By sign §2 the range of $\widehat Z_0-H_0$
has dimension at most $6V$.

Uniformly in the class, for sufficiently large $N$,
$$
 \|\widehat Z_A-\widehat Z_0\|\le N^{-80}.
$$
Indeed $\widehat Z_A=(2P_A-1)Q_{\rm H}|_{E_+\mathcal H}$.
Apply the boundary resolvent proof of [mixed (3)](overlap_cut_mixed_dec19.md)
to the two self doubles. On both legs the stencil difference
is bounded by $C N^{-100}$ in the matched layers. Outside
them the exponential distance estimate applies to the two
boundary resolvents, with the same admitted Wilson gap.
This gives $C(N^{-100}+e^{-c C_1 T})$ in norm. Choose
$C_1$ for the asserted bound.

Let $P_J$ be the [Fourier projection of mixed (4)](overlap_cut_mixed_dec19.md)
at integer $J=\lceil C_2 N T\rceil$. By link (3), taking
$C_2$ sufficiently large depending on $C_0$,
$$
 \|(1-P_J)W_A\|
 \le C e^{-cJ}\|b_A^{-1}\|\le N^{-80}.
$$
Use the finite span of $E_+P_J\mathcal H$ and the range of
$\widehat Z_0-H_0$. Include its images by $H_0$, by
$Q_{\rm H}\mathcal J$ and by their product. Write $\Pi$ for
orthogonal projection on this enlarged span. Its dimension
is at most $C N^4 T$. It reduces both operations since they
commute and their squares are $1,-1$, respectively. It also
reduces $\widehat Z_0$, since $\widehat Z_0-H_0$ is normal
and vanishes on its range complement.

By sign §3,
$$
 \widehat R_A-\widehat Z_A
     =-2\mathrm i\sqrt2\, E_+W_A Z_A X_{A+}^\dagger .
$$
Consequently $\|(1-\Pi)(\widehat R_A-H_0)\|\le C N^{-80}$.
The adjoint estimate holds since $\widehat R_A$ and $H_0$
are Hermitian. Thus $\Pi\widehat R_A\Pi+(1-\Pi)H_0$
differs from an involution by at most $C N^{-80}$ in norm,
namely from $\widehat R_A$. Its eigenvalues on the finite
span lie within this distance of $\{-1,1\}$ by the unitary
norm of $\widehat R_A$ on every unit vector. Replace the
compression by its sign on $\Pi$ and keep $H_0$ on the
complement. Denote this paired Hermitian involution by $R'_A$.
The spectral sign preserves the common antiunitary, and
$\|R'_A-\widehat R_A\|\le C N^{-80}$. Both the positive
projection on the finite span and its paired volume $g_A$
are measurable by finite spectral calculus followed by
paired Gram–Schmidt in a fixed pivot order. Varying degrees
are allowed.

## 2. From the combined operator to the physical weight

Put
$$
 X_{AB}=(\widehat Z_A+\widehat Z_B)^{-1}(\widehat R_A+\widehat R_B),
 \qquad X'_{AB}=\widehat Z_0^\dagger(R'_A+R'_B)/2 .
$$
Then
$$
 \|X_{AB}-X'_{AB}\|\le N^{-70},\qquad
 \operatorname{rank}(X_{AB}-1)\le12V,\qquad
 X'_{AB}|_{(1-\Pi)E_+\mathcal H}=1                                      \tag{1}
$$
where the complement is taken inside $E_+\mathcal H$.
The first bound follows by the inverse identity using sign §3.
For each pair take the span of $\Pi$ and the ranges of
$X_{AB}-1$ and its adjoint. It reduces both operators with
identity on its complement. Pad the singular lists by ones
to an integer $D_*=\lceil C_3 N^4 T\rceil$ with $C_3$
large enough also to allow $24V$ additional directions.
All such padded lists are measurable, for instance by
orthogonalizing columns from the finite factorizations in
sign §§1–3. The singular values of $X'_{AB}$ are those of
the average of the signs on $\Pi$, with extra ones.
Singular min–max on the common finite span gives the
$\epsilon=N^{-70}$ comparison of minor §2. In particular
there is no determinant of $\widehat Z_0$ on the infinite
space.

Use increasing complex singular values $y_i$ of $X_{AB}$
in this list and $L_r=\prod_{i>r} y_i^{1/2}$ for deletion
of $r$ slots. Thus $L_0=p_{AB}/\sqrt{p_{AA}p_{BB}}$ exactly.
Let $d\mu(A)=w_A\sqrt{p_{AA}}\,dA$ on the class, where $w_A$
is the product of internal plaquette factors and $dA$ the
original internal probability Haar measure restricted to
the class. We may take any measurable subcollection by
restriction. Write $g_\mu=\int g_A\,d\mu$.
For another such restriction $\nu$ in the same class,
$$
 \boxed{\begin{aligned}
 \iint|L_0-\langle g_A,g_B\rangle|\,d\mu\,d\nu
    &\le N^{-60}\|g_\mu\|\|g_\nu\|,\\
 \iint L_r\,d\mu\,d\nu
    &\le e^5(2D_*^{3/2})^{r/2}\|g_\mu\|\|g_\nu\|.
 \end{aligned}}                                                      \tag{2}
$$
This is [minor (3)](overlap_boundary_minors_dec20.md)
since $e^5 D_*^{3/2}N^{-70}\le N^{-60}$ eventually.
The statement is unchanged for any two finite positive
measures in the class.

Write $w_{AB}$ for the original $6N^3$ crossing factors.
Smoothness and positivity near one imply
$$
 \left|\frac{w_{AB}}{W_\beta(1)^{6N^3}}-1\right|\le N^{-90}
$$
for large $N$. The log variation per crossing is at most
$C(1+\beta)N^{-100}$ by the chord tolerance. In particular
the [gauge-fixed original integral](overlap_cut_average_dec19.md)
restricted on both legs to this same collection satisfies
$$
 Z_\mu=\iint w_{AB}L_0\,d\mu\,d\mu,\qquad
 \left|\frac{Z_\mu}{W_\beta(1)^{6N^3}}-\|g_\mu\|^2\right|
                                \le 2N^{-60}\|g_\mu\|^2 .           \tag{3}
$$
The total mass need not be bounded from below.

## 3. Reflection of gauge histories on this event

For any complex measurable half observable $f$ with $|f|\le1$,
$$
 \left|\frac{\iint\overline{f(A)} f(B) w_{AB} L_0\,d\mu\,d\mu}
                  {W_\beta(1)^{6N^3}}
       -\left\|\int f(A)g_A\,d\mu(A)\right\|^2\right|
                           \le 2N^{-60}\|g_\mu\|^2 .                 \tag{4}
$$
Indeed the first line of (2) is an absolute error before the
two integrations. The same proof applies to arbitrary bounded
two-leg tests in the comparison to the paired kernel.
Equation (3) gives a normalized reflected lower bound
$-3N^{-60}$ in this conditional law whenever $\mu(1)>0$.
The reflection form is real by symmetry of the pair under
exchange. Summing the disjoint same-cell restrictions
preserves the normalized lower bound, since the denominators
are positive. The bin choices may cover all internal links
in the stated layers.

The bound has no low-mode-count event or threshold on the
mixed singular values. It concerns matching through both
boundary layers with the specified slice costs. Unmatched
pairs in the original integral have not been estimated by
(4). It gives neither unconditional reflection positivity
nor a bound on physical minors by replacing them with $L_r$.
The latter replacement requires checking the physical
insertions through the two boundary rows.

The [finite checks](check_overlap_boundary_bins_dec20.py)
test varying backgrounds, paired rotations, padding by ones
and the eventual error budgets on explicit dimensions.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
