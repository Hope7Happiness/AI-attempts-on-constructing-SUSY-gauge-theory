# Analytic review of the translated overlap projection bound

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (7)** under the stated many-line inputs. For the transported coisometry $Q_{b,x}$ of width $b$ at fine origin $x$ and the individual projection $P_{b,x}=Q_{b,x}^T Q_{b,x}$, the result concerns $n=N/b$ and $r_b=\lceil V\beta^{-1/220}/b\rceil$.

$$
 \left(\mathbb E\left\|
   \frac1V\sum_{x\ \mathrm{fine\ origins}}P_{b,x}
       \right\|_{\rm op}^{r_b}\right)^{1/r_b}
 \le C n^2\beta^{-1/440}\log\beta .
$$

The individual $P_{b,x}$ are orthogonal projections. Their mean is a positive contraction and need not be idempotent. The proof uses only this contraction property for the terminal step.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8841cf324f9c797b953dd56893a973d2abd99705) | `8841cf324f9c797b953dd56893a973d2abd99705` | `eabceb411c810afa18393e3aa8768f78e7e8e008` |
| [Coefficient-law input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c8775db817ff24ae0678e9c95527a82df5085ecb) | `c8775db817ff24ae0678e9c95527a82df5085ecb` | `e59cf9b2019dae336ae20d8a39b69a1ee078351b` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5a5c687522425878771527dce25779f1c722cf0a) | `5a5c687522425878771527dce25779f1c722cf0a` | `e8dadd791ce8036d3686c3418b35d8e785c7850b` |

| File in `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_translated_frames_dec13.md` | `0a823e2f83283f10f9cb323db65ab09ddc9c0e56` |
| `check_overlap_translated_frames_dec13.py` | `bb9cf8a19ac0ba5c6740c9ad66c2c436e4398156` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `overlap_coefficient_laws_dec13.md` | `37a32826380429dd1df0563966696c30135c3b6c` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` |
| `imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |

## Laws and available estimate

I read the open issue and the indicated sources. Keep $N=32\cdot3^i$, $V=N^4$, the specified compact positive range of $\beta/\log N$, the original thermal seam, gauge collar and positive Majorana exponent. For each chosen product require $L\ge C\beta$ distinct positive links occurring once in order. No two selected links may share a plaquette, no selected link may enter another product, and every remaining factor must be measurable in the common unselected links. The bounded complex test must have modulus at most one and zero Haar mean in each word separately at fixed other arguments. With $k_0$ words the available absolute expectation bound is

$$
 \exp(CV\beta^{-221/220}-c k_0 L/\beta).
$$

The many-line theorem supplies this for the physical law at $0\le m\le1$. The coefficient proof (1), (2), (7) supplies it in each normalized homogeneous coefficient law for $0\le j\le j_{\rm f}(1/2)$, including $j=0$. For the terminal top at fixed source origin the original bound uses $Z_0$. Its own integral is at least $3^{-r/2}Z_0$, with fixed $r=12\cdot32^4$, by the terminal transport proof §3. Thus changing to that probability costs at most $3^{r/2}$, absorbed in the displayed bound. The source width there is always $N/32$, irrespective of the tested width $b$. No invariance of the top law is used.

## Hierarchy, seam and common unselected links

For $b=3\ell$ the last step is a sum over 81 child maps, each multiplied on the left by its orthogonal transport and by $1/9$. Diagonal products sum to $3^{-4}P_{\ell,x}$. At a fixed time seam each concatenated path carries the product of its crossing signs. Equivalently, for a translation by $x$ the sign on a fine site $y$ is $(-1)^{\lfloor(y_0+x_0)/N\rfloor}$ in the chosen fundamental interval. The signs at intermediate endpoints square to one. The output-root sign cancels in $Q_{b,x}^TQ_{b,x}$. Orthogonality and the positive-link word orientation therefore persist across a wrapping cell.

Fix ordered offsets $Y,Z$ and, after taking the transpose if needed, choose $Y_\mu<Z_\mu$. In the upper path to $Z$ the directed edge beginning at longitudinal displacement $\ell Y_\mu$ is traversed once. The path to $Y$ stops before it. The transverse coordinates of this edge may differ from those of $Y$. For all $p=(\ell/3)^3$ transverse shifts, the lines in distinct shifted upper grids differ modulo $\ell$ in a transverse coordinate by cyclic distance at least three. Within a shift, different parents have disjoint segments and parallel lines are equal or separated by at least $\ell$. Two distinct collinear directed links cannot bound the same unit plaquette. These facts give disjointness and the plaquette condition simultaneously.

In units of fine steps relative to the common longitudinal parent grid, the selected starts lie in

$$
 [\ell(Y_\mu+1)-L,\ \ell(Y_\mu+1)-1]\pmod b .
$$

On $Y$ the gap $g=\ell-1-z_\mu\ge L$ places every lower longitudinal step start at most at $\ell(Y_\mu+1)-L-2$. On $Z$ every such start is at least $\ell Z_\mu$. Lower paths at every depth are coordinatewise monotone inside their child, so no transverse path pattern can spoil the exclusion. Taking residues modulo $b$ covers every parent, including cyclic neighbors. This verifies a common exterior before taking the trace expansion.

## Operator moments

The restricted child row times its transpose equals the included fraction of longitudinal sites times the identity. For $L\le g<\min(2L,\ell)$ this is at most $(L/\ell)1$, since each site contributes $\ell^{-4}$ and each slice has $\ell^3$ sites. Dividing (3) by $\sqrt{L/\ell}$ bounds each summand by one even with arbitrary fundamental word arguments. Denote the resulting sum over parents at transverse shift $x$ by $T_x$. Parent domains and ranges are disjoint for a fixed shift, hence $\|T_x\|_{\rm op}\le1$.

For the average of the $T_x$, the trace of its product with its adjoint raised to the $q$th power dominates the $2q$th power of its norm. Expand in alternating order. After the first parent is fixed, the next parent in a nonzero product must meet it. Two width-$b$ partitions have at most two intersecting cells per axis per fixed cell, so at most $n^4 16^{2q-1}$ parent lists survive, with $n=N/b$. Imposing the last cyclic overlap can only reduce this count. Every trace has modulus at most $12V$.

When at least $k_0$ shifts occur exactly once, choose $k_0$ such positions by the tuple of shifts alone. Each chosen word occurs in exactly one parent summand of that trace, through one adjoint matrix or its transpose. The Haar average of this representation is zero. All other selected links of the original packing can be treated as unselected for this application. The trace divided by $12V$ satisfies the common-exterior, uniform-bound and separate-centering conditions above. The law itself remains inside the many-line integral. No independence of the translated operators is assumed.

For $k_0=\lceil A V\beta^{-1/220}/L\rceil$ and $q=\lceil k_0\log\beta\rceil$, choose fixed $A$ large enough to absorb the positive exponent. The exact ratio and scale are

$$
 \frac{V}{pL}=3^7n^4\frac{\ell}{L},
 \qquad
 c\beta^{-1/220}\le\frac{2q}{p}
 \le C n^4\frac{\ell}{L}\beta^{-1/220}\log\beta .
$$

The upper bound gives (4) directly when $2q\ge p$. Otherwise a tuple with fewer than $k_0$ singletons repeats previous shifts at least $q-k_0/2$ times. At prescribed repeat positions sequential conditioning costs at most $2q/p$ per position. The union bound contributes $2^{2q}$ even after taking the required integer ceiling. Its rooted cost is bounded by

$$
 2\sqrt{2q/p}\exp\left(\frac{k_0}{4q}\log\frac p{2q}\right)
 \le C\sqrt{2q/p}.
$$

The many-line term after taking roots costs at most $\exp[-c'L/(\beta\log\beta)]$. In the nontrivial range $n\le\beta^{1/880}$ and $L\ge \ell\beta^{-1/220}$, this is smaller than $\sqrt{2q/p}$ eventually. Also $q\ge cN^3\beta^{-1/220}$ bounds the rooted dimension factor uniformly, and $2q\ge r_b=\lceil V\beta^{-1/220}/b\rceil$. This proves (4) at the stated moment.

## Gap intervals, iteration and probability

The separately estimated initial slice of length $L_0=\lceil\ell\beta^{-1/220}\rceil$ costs at most $\sqrt{L_0/\ell}$. Restoring the scale in every dyadic slice gives at most $Cn^2\beta^{-1/440}\sqrt{\log\beta}$ per slice. At a fixed base origin all transverse shifts preserve the output longitudinal coordinate class modulo $b$. Different gap intervals therefore have orthogonal ranges. The pointwise sum of squared norms bounds the squared norm of the sum. The triangle inequality in $L^{r_b/2}$ applies for large $N$ and at most $C\log\beta$ intervals give the single logarithm in (2). For a reversed ordered pair take the norm after transposing the entire sum. Each fixed transverse shift permutes the list of base origins, so the subsequent base average is exact.

At depth $a$, the period is $3^a n$, the moment order is no smaller, and $3^{-4a}(3^a n)^2=3^{-2a}n^2$. At the first trivial depth the same bound absorbs the terminal contraction. This proves (1), including the initial trivial range and $b=1$.

For a single field-dependent positive $A$ with trace at most one, (7) follows pointwise by the operator order for the average. Markov at $e$ times the moment bound costs $e^{-r_b}$. Under an invariant law and covariant $A$, each origin has the same expectation. For an invariant event of probability at least $e^{-r_b}$ the conditional bound costs at most $e$ by Hölder. A pinned top law retains only the averaged statement. Choosing a different matrix at each origin, a prescribed aligned test under the pinned top, and bounds on the integrated coefficient-to-vacuum ratios remain outside the argument.

## Executed checks

```sh
git diff --check c8775db817ff24ae0678e9c95527a82df5085ecb 5a5c687522425878771527dce25779f1c722cf0a
rev=5a5c687522425878771527dce25779f1c722cf0a
sub=n1/research/overlap_adjoint_20261205
for file in check_overlap_translated_frames_dec13.py check_many_line_cancellation_dec12.py check_overlap_coefficient_laws_dec13.py check_full_terminal_haar_dec12.py
do
  git show "$rev:$sub/$file" | python3 -I -B -
done
```

The whitespace check passed. In order, the four immutable checkers passed **336,562**, **37,455**, **50,423** and **77,492** assertions.

I also ran independent exact integer calculations via `python3 -I -B -`.

| Calculation | Assertions |
|---|---:|
| Four-dimensional cyclic grids with all 27 transverse shifts and 16 parents, including plaquette separation, common exclusion, gaps and support counts | 66,312 |
| Hierarchical adjoint transport at $N=288$, $b=9$ with noncommuting signed color permutations, full child products, seam conjugation and diagonal plus cross terms | 78,735 |
| Exact occupancy recurrence through tuple length 32, alternating noncommutative traces and separate singleton averages | 25,544 |
| **Total** | **170,591** |

The first calculation used a reduced period-two parent grid to stress wraparound. The second used the admissible period 32 in block units and checked 19,683 signed endpoint comparisons. These finite diagnostics test the algebra and geometry. No interacting gauge integration was simulated.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
