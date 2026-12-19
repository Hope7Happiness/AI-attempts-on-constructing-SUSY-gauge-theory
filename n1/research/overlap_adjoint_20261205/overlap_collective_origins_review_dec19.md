# Independent review: transverse origins and ternary transport geometry

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `1cce2e9df7a753122d5384bacaba08ba96742cc4`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_origins_dec19.md`

## Verdict

Conditionally acceptable for the stated fixed $p,l$, fixed rank and spectral/spatial relaxations, and the original translation-covariant gauge law. The residue count, product Hölder estimate, and $\Gamma_l$ exponents are consistent. One geometric premise must be made explicit: the scale property defining $m_i(s)$ must be hereditary under ternary divisors for the partial-suffix argument in §2. If “anywhere on the torus” is read literally without this hereditary property, (4) is not proved by the displayed argument.

## Three-residue count

For a fixed scale $r=3^j$, the transverse residue classes modulo $r$ have $r^3$ possibilities because $r$ divides $b$. A qualifying string of $r$ links with total edge length at most $R'$ obeys

$$
 \sum_{e\ \mathrm{in\ string}}d_e^p
 \ge \frac{r^{p+1}}{(R')^p}
$$

by convexity of $x^{-p}$ and the bound $\sum d_e^{-1}\le R'$. At fixed scale, strings from distinct transverse residue triples are disjoint, so the number of qualifying triples is at most $D_{\rm sum}(R')^p/r^{p+1}$. Dividing by the $r^3$ uniform residue classes gives

$$
 \Pr_s\{m_i(s)\ge r\}
 \le \min\!\left(1,\frac{D_{\rm sum}(R')^p}{r^{p+4}}\right),
$$

which is the factor in (6). No extra $b^{-3}$ factor is missing: origins are uniform over lifts of the same residue class, and the residue probability is $1/r^3$.

On $\mathcal A_{p,\eta}$, $D_{\rm sum}\le C N^{4+\eta}$ and $R'^p=O(N^{p\epsilon})$. Thus the threshold exponent is

$$
 a'=\frac{4+\eta+p\epsilon}{p+4},
 \qquad
 c'=\min\!\left(1,\frac{4+\eta+p\epsilon}{p+1}\right).
$$

The low-scale sum contributes $N^{3la'}$; the high-scale branch contributes an additional $(3l-p-4)_+(c'-a')$. This reproduces $\Gamma_l(p,\eta+p\epsilon)$.

## Partial ternary suffixes

The full-run part of the tree-ball argument gives displacement at most $3m_i$ per suffix. For a suffix beginning inside a run, choosing the largest ternary divisor $r'\le u$ is geometrically appropriate: $r'$ divides the original scale and the transverse congruences reduce modulo $r'$. However, the definition of $m_i(s)$ says that every straight $r'$-string in the selected transverse residue class has total length at most $R'$. The proof displays only one such partial subrun, not the required uniform bound for all longitudinal starts.

Therefore (4) is rigorous if the scale predicate is explicitly downward-hereditary under ternary divisors, or if $m_i(s)$ is defined using all ternary subruns that can occur in the root paths. Without that added interpretation, a bad $r'$-string at another longitudinal start could make $r'$ fail the literal “anywhere on the torus” predicate, and the inference $r'\le m_i$ does not follow. This is the only material geometric gap found.

With the hereditary predicate, each of the two suffixes has directional displacement below $12m_i$, including seam crossings because seam signs do not affect $d_e^{-1}$. Hence the tree-ball count

$$
 |B_{\omega}(s,R')|\le C\prod_{i=1}^4m_i(s)
$$

is valid.

## Product Hölder exponents

Each $m_i(s)$ depends only on the three origin coordinates transverse to direction $i$. Under the product uniform measure, every origin coordinate occurs in exactly three of the four factors. The iterated Hölder argument therefore gives

$$
 \mathbb E_s\prod_{i=1}^4m_i^l
 \le \prod_{i=1}^4\bigl(\mathbb E_s m_i^{3l}\bigr)^{1/3}.
$$

Independence of the four widths is not assumed. Combining this with (6) produces the logarithmic factor $(1+\log N)^{4/3}$ and the exponent $-\Gamma_l(p,\eta+p\epsilon)$. Choosing $\epsilon$ sufficiently small and then absorbing the logarithm into $N^\rho$ yields (3) with $\Gamma_l(p,\eta)$.

## Translation covariance and original gauge law

The origin average is legitimate only because the original gauge law, $d\lambda$, $B$, the global moment event (1), the index, and the spatial tests are translation invariant. Under a lattice translation, $P$ conjugates with the thermal spin sign; the terminal root signs cancel inside $\operatorname{Tr}(Q_bPQ_b^*)$. Therefore the integral of the origin-dependent $X_P^l$ is identical for every origin after a change of variables in the same unmodified gauge measure. The argument would fail for a fixed-root non-covariant path restriction, but no such restriction is present here.

The smooth cutoff for (1) has fixed-order derivative bounds because $|d_e^{(k)}|\le C_kd_e$ in the metric. Applying weighted-word moment estimate (5) to $T=P$ and $\widetilde B=B$ is therefore valid. Positivity permits discarding the common enlarged cutoff on the right, and the relaxed moment bound is used before the origin average.

## Scope

The estimate controls the spatial moment on $\mathcal A_{p,\eta}$ for fixed $p,l$, ranks, and relaxations, with no directional placement condition on large $d_e$ and with the original gauge law. It does not by itself control the complement of (1), growing moment order, or a non-translation-covariant rooted event. The ternary-ball conclusion additionally requires the hereditary/divisor interpretation of the $m_i$ scale predicate stated above.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
