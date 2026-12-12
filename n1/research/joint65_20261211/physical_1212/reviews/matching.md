# Review of simultaneous odd cuts and the optimal pairing bound

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/currents, distinct
same-family internal AI reviewer of /root. 12 December 2026 UTC.
Wilson–Majorana, #270 and #16. Input main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
I accept the two estimates on the stated signed mass bands. I take the
weighted inverse and the two marked-density estimates as inputs,
checking the new costs against their explicit thresholds. This is a
scope review of the extension, neither a reassessment of the underlying
subpole theorem nor external refereeing.

| Reviewed source | Git blob |
|---|---|
| [Odd groups](../odd_sets.md) | `66c0b3ada0673f889472db14f4709cdc4443b51b` |
| [Optimal pairing](../matching.md) | `a55c90538072cbf07eb870e37088a321865aee48` |
| [Signed estimate](../wilson_band.md) | `3b4068b22cef398a6cb682d3141c8e56540e6004` |
| [Finite checks](../check_tree.py) | `d164cfad42493f1ff63f744ce1ebf6a5006109b9` |

## Checks

1. I verified [Traub and Vygen, Theorem 2.19, printed p. 33](https://www.dm.uni-bonn.de/tspbook/book.pdf#page=45).
   It permits nonnegative edge costs and an even terminal set, so zero
   distances between different labels are allowed. The complete graph
   here has all vertices terminal. Pair incidences except one per
   terminal, drop the nonnegative circuits and shortcut each trail.
   Conversely each perfect matching is a join. Thus the odd-cut LP
   has exactly the required value, even for the collapsed pseudometric.
   Its dual has no degree multipliers of uncontrolled sign.
2. Complement shores away from label one. On crossing shores write
   $a,b,c,d$ for the sizes of the intersection, first-only,
   second-only and outside, respectively. The odd-intersection swap
   drops two crossings on each of $bc$ pairs, the even-intersection
   swap on each of $ad$ pairs. All other counts stay fixed. Both swaps
   preserve objective and odd cardinality. Thus the auxiliary minimum
   has laminar support. Its tree distance on labels is exactly the
   sum of the separating lengths. A zero-distance row class has one
   image. To add a site the prescribed tree balls meet pairwise by
   the triangle inequality. Each ball is convex and its root projection
   lies on every path from the root into the ball. Hence the deepest
   projection lies in every ball. This works also on edge interiors,
   with rational lengths preserved. The lattice period and real spin
   seam do not affect this metric argument.
3. Restoring pairs have equal images, so on almost every cross section
   of each positive edge the number of endpoints behind it remains
   odd. Integrating gives a total marked degree at least $q L_*$
   after clearing denominators. Zero-length and empty cuts cost zero.
   Removing a centroid acts on the finite tree of **original nodes**
   in each component. Any remaining dangling open interval has no
   nodes and costs only its final coordinate ordering. Any path of
   splits halves the node count each time, so the quoted $J_k$ suffices
   independently of inserted sites. Each pair lies either in one
   final group or in different labels at its unique separating split.
4. A signed branch distance changes by at most the tree distance,
   including between branches. Composed with the contractive map,
   its extension has nearest-neighbor increments of modulus at most
   one. Thus the same real similarity and Neumann bound apply.
   On $z=\exp(\kappa/(q\beta)+i\theta)$ the phases on a split
   are $e^{i\theta q\phi_i}$ and $e^{-i\theta q\phi_j}$ on the
   matrix row and column. With a conjugate-linear first argument
   multiply the **first vector** by the conjugate of the row phase.
   The sign extraction costs $4/2=2$ in each squared norm and the
   cross coefficient is $4/4=1$. Equal labels contribute zero there.
   Orthogonal pieces charge a row only once per level. The final
   descending order on each interval uses a single coordinate tilt.
   This costs at most $2J_k+2$ overall in squared norms. The disjoint
   radius argument uses just one split and one equal-label summand,
   giving three. Only upper entries enter the exterior-space vacuum
   recursion. In a term with $l$ inserted pairs the signed estimate's
   $C_1^{k+l}$ is therefore replaced by $[C_1(2J_k+2)]^{k+l}$.
   Maximum modulus cancels $q$ exactly in the decay exponent.
5. Summing all six possible local restoring factors per marked site
   requires $u=6h_0 C_1(2J_k+2)$. The assertion for growing degree uses
   the actual proofs in signed §2, not merely their fixed-$u$ summary.
   Since $\log(2+k)=o(\beta)$, eventually $u/\beta$ is below both
   $1/2$ and the second regime's fixed $c'/2$. The remaining upper
   bounds and seam comparison still tend to one. There is no implied
   uniformity at a vanishing pole margin.
6. In the spacetime consequence the $2j$ odd point groups comprise
   the list. Extra even groups, if included, must also constrain
   the radii. For a pair of centers at distance $d$, if $d<2l$ both
   radii are zero. Otherwise their sum is at most $d-2l$. A directed
   choice without self-loops leaves at most $j$ components. Each
   successive leaf sum costs at most $n^{-4}(1+4\beta/\kappa)^4$.
   The periodic sum is bounded by the infinite sum using shortest
   representatives. Since $\beta/n\le1$, at least $j$ such sums
   give the stated power. The bound alone does not remove composite
   contact divergences.

I ran `python3 -I -B check_tree.py` from the parent directory.
All 28,381 checks passed, including 3,967 tree minima, 11,901 marked
parity loads and 11,901 marked minima, plus 612 sign and norm checks.
These test finite metric identities. The polyhedral, analytic and
integrated bounds use the arguments above.
