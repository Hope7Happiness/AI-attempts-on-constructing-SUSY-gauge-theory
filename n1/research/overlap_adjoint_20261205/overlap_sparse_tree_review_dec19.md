# Independent review: terminal tree averaging and low-kernel removal

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `84d884f7e339cd5178c5cbdfeb85398e33f4ff92`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_quartet_tree_dec19.md`

## Verdict

Conditionally acceptable as a hard-measure tree estimate on the stated tree event. The hierarchical path union, Haar/color cancellation, isolated-leaf principle, group counting, contact expansion, and $q$-power arithmetic are consistent. The result remains conditional on the prefix-rotation estimate, the thermal tree coisometry, the regular-path event, and the cited low-kernel/source bounds. It does not exhaust the physical C14/C18 integral.

## Tree and Haar averaging

The increasing-coordinate width-three construction has one predecessor for every nonroot vertex. The induction over width-$b/3$ subcells adds exactly one intercell edge per noninitial subcell, so no cycle is introduced. Hence the union of root-to-site paths is a tree and every ordered transport agrees with its unique tree path.

After compressing at roots and branch points, a long segment has no marked or branching site in its selected first $L$ links. Its product therefore occurs only through its holonomy variable in the adjoint factor. The prefix rotation estimate applies to the difference between this physical product and an independent Haar product while $P$, $\chi$, and all exterior factors are retained in the amplitude. This use is legitimate because the rotation proof controls arbitrary bounded amplitudes through its logarithmic-density moment; it is not an assertion of independence in the original gauge law.

For a short-segment component containing exactly one marked occurrence, parallel transport of a color rotation through the tree leaves short holonomies unchanged. Endpoint rotations on adjacent long edges are absorbed by their independent Haar variables, and root contractions are invariant under the common adjoint rotation. The remaining lone adjoint tensor would have to be an $SU(2)$ invariant vector, hence vanishes. This argument requires the root contraction edges to be included in the same connected transport component; the stated tree construction supplies that inclusion, including shared roots and marks in the interior.

## Counting and powers of $q$

Let $p(x)=\|P_xP\|_{\mathrm{HS}}$. Since $\operatorname{rank}P=4$,

$$
\sum_xp(x)^2=\operatorname{Tr}P=4,
$$

and every projected matrix entry is bounded by $p(x)p(y)$. After isolated one-mark components are removed, each surviving group has at least two marks and diameter at most $6qL$. Its ball contains $D=C_qL^4$ sites. The first two weights cost at most $4D$, while each remaining weight costs at most $2\sqrt D$ by Cauchy--Schwarz. Thus a group of size $k$ costs at most $2^kD^{k/2}$. Summing the finitely many partitions and using $b^{-4q}=32^{4q}/V^q$ gives the pointwise Haar-averaged bound

$$
C_q\left(\frac{L^4}{V}\right)^q.
$$

Multiplication by the common cutoff and integration gives (1), with $\int\chi\,d\nu\le M_j$. The estimate is for fixed $q$; constants may depend on $q$ and the fixed terminal resolution.

## Low-kernel source and contacts

The $P\oplus(1-P)$ basis respects chirality, quaternionic reality, and the Majorana ordering. The hard propagator is bounded by $2N/g$ on the separated fifth-gap window. The explicit terminal contacts contribute at most $c_b=(1-b^{-1})/2$ per contact. The $P$-row expansion has at most two or four low rows because the low space is a quartet. Two low rows leave one low skew pair, bounded by $\sigma_1$; four low rows leave the unit empty complement. Therefore

$$
|I-I_h|
\le C\,p_{\mathrm{hard}}\left(\frac{\sigma_1X}{b}+\frac{X^2}{b^2}\right)
\le C\frac{p_{\mathrm{hard}}}{4N^2}(zX+X^2),
\qquad z=2N\sigma_1.
$$

Using $p_0d\mu_\beta/Z_0=z^2d\nu$ and $\int z^2d\nu\le1$, Cauchy--Schwarz plus (1) at $q=2$ yields the two terms in (2): $\sqrt{M_j}L^4/V$ and $M_jL^8/V^2$. This includes the exact-zero residue and preserves the original exterior signs.

For the contact comparison, on $\mathcal T'_j$ the tree estimate gives

$$
\int \operatorname{Tr}(Q_bJ^2Q_b^*)\,p_0\,d\mu_\beta/Z_0
\le C\frac{L^4}{N^2}.
$$

The flow cutoff in $\operatorname{Tr}J^2$ has the same derivative bounds as the prefix cutoff. The short-pair counting uses $p(x)=\|P_xJ\|_{\mathrm{HS}}$ and $\sum_xp(x)^2=\operatorname{Tr}J^2\le C_0N^2$. The resulting $b^{-4}L^4N^2$ equals $CL^4/N^2$ because $b=N/32$. A hard Wick contraction then gives (3), including the $L^2/N$ term.

## Scope

The proof controls fixed terminal coefficients with original contacts, bounded spectators, and bounded terminal rows on the regular tree event. It does not prove that the tree event has positive mass or that its complement is negligible. Multiple soft quartets, protected index sectors, separated profiles, failure of the path test, temporal transports, and the unrestricted physical source remain open. Consequently the estimate is not a complete C14/C18 result and does not close D01, D02, D03, D04, or E11.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
