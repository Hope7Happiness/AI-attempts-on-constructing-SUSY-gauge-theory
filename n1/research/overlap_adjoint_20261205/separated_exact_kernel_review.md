# Independent review of the separated exact-kernel bound

Reviewed [the exact-kernel comparison](separated_exact_kernel.md), Git blob `264350192687f81c9174a643d2170d17ba06767e`, on main `f71ffad77f68964d7859793cf61fcd9eed133609`.

The conditional partner density in (1) is positive with quaternionic trace one because $A_x/\operatorname{tr}A_x$ has nonnegative eigenvalues summing to one. Direct substitution gives $\operatorname{tr}(\rho_xA_y)=\pi_{xy}/p_x$. The Wilson collar and exact kernel compression yield $\langle\psi,A\psi\rangle\ge(3+1/\sqrt2)/4=\alpha$ for every unit kernel vector. On a ball, the modulus of the covariant walk quadratic form is bounded by the scalar killed walk applied to site norms, including seam signs.

For an independent integer bound, list in lexicographic order the nonnegative nondecreasing four-tuples with coordinate sum at most seven. On those $38$ absolute-coordinate orbits use the following positive values, extended by zero outside the ball:
```
4291 3931 3008 1890 943 351 88 12 3585 2704 1650 778 256 47
1946 1082 424 93 493 125 3251 2406 1410 607 153 1673 854
257 300 1031 374 2925 2108 1158 406 1383 580 707
```
Summing the eight unit-neighbor entries at each orbit and dividing by eight times its own entry gives maximum $1881/2048<23/25$. The lifted positive test vector bounds the scalar killed walk in weighted supremum norm, hence bounds its spectral radius. I also replayed the two source recurrences separately with integer arithmetic. On the seven-ball all $38$ entries satisfy $25Mv<184v$ after $45$ iterations, and on the eight-ball all $53$ entries satisfy $100Mv>744v$ after $79$ iterations. The upper bound passes to the transported walk by the site-norm comparison. The lower bound on the eight-ball concerns the scalar energy test.

Writing $t=\|(1-P)\psi\|$ for a seven-ball projection $P$, its two diagonal quadratic contributions are at most $(23/25)(1-t^2)+t^2$ and the cross contributions at most $2t\sqrt{1-t^2}$. Hence $t^2\ge[(\alpha-23/25)/3]^2=\delta>0$. Taking a convex combination over any paired eigenbasis of the conditional state gives (2) with every center, independent of transport.

For the adaptive radii the Sobolev ball estimate is affine in the energy, so diagonalization of the conditional state replaces that energy by exactly $e_x$. Keep the original increasing weight with $1+d_N$ until the exclusions are made. Rowwise the weighted fraction on a centered ball cannot exceed its unweighted probability: the inside mean weight is at most the outside mean weight. First remove the **one** symmetric event $d_N\le7$ at cost at most $1-\delta$ of total weight. The additional event $R_x>7$, $7<d_N\le R_x$ costs at most $\delta/4$, even as a fraction of the original total. For the second endpoint exchange $x,y$ and use symmetry of the original weighted pair measure. Its additional cost is again at most $\delta/4$. Default radius seven therefore adds zero additional loss. A fraction at least $\delta/2$ survives and $1+d_N\le(9/8)d_N$ there. This proves (4). Translating the seam changes local site frames unitarily, preserving $e_x,p_x$ and the ordered cofactor after translation. The fixed-first-site factor $N^4$ and the source strength $4/(b+1)^2$ in (5) follow.

I accept the exclusion of all distances zero through seven in the upper comparison, simultaneously with the two adaptive endpoints. The local cofactor on those short distances can be nonzero. The normalized unrestricted separated susceptibility still requires an estimate.

Signed independently by OpenAI Codex, source_review.
