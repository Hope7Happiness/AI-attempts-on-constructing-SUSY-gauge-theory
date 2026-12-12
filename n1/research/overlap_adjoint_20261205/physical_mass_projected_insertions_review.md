# Independent review of the projected physical-mass insertions

Reviewed [physical_mass_projected_insertions.md](physical_mass_projected_insertions.md), blob __d5dbb1bcdc0233ccb0feb37dc66d801c9bcabe2d__, on input main __8408c0c69635077bbb1c821aaf0d7ac04d40799b__. I accept (1)–(5) in the original massless normalization with the fixed terminal rank and the stated spectral information at the positive-mass input.

**Hard difference and sign.** The soft projection $P$ reduces $D$ and satisfies $P^TC=CP$. Hence $CP(1-D)$ is skew and has rank at most $k=\operatorname{rank}P$. Multiplying the *positive* massive Berezin exponent by the exponential of $(z-s)\lambda^TCP(1-D)\lambda/2$ gives fine mass $z$ on $P$ and $s$ on $1-P$. The series stops after $k/2$ scalar insertions even before taking the terminal coefficient. Now change the hard mass from $s$ to zero at positive real $z$. The fine Pfaffian ratio is positive by continuity along invertible real hard masses and equals the product $H_s^{-1}$ in (1). The change in the raw source quadratic exponent is the **positive** term $\eta^T B_s C^{-1}\eta/2$, with the $Q_b/\sqrt b$ on each physical row; the original blocking noise is the same on both sides. On each hard eigenvalue $d$,
$$
 |d^{-1}-(d+s(1-d))^{-1}|
 \le s/|d|^2\le\mu N/K^2.
$$
Compression by the coisometry and division by $b=N/32$ prove the operator-norm bound. Polynomial continuation in $z$ proves (2) at zero on every link field. All divisions before continuation use the ordinary positive-mass field vacuum, not the possibly vanishing massless one.

**Integrated truncation.** At sufficiently large $N$, $K/N\le N^{-1/2}$. The exact measured-rank tail at the latter threshold, [integrated_subsupport_rank.md](integrated_subsupport_rank.md), blob __806e0787cebdb2927fbc77865cc7ce1962d8806b__, bounds the discarded vacuum and terminal-top masses in units of $Z_0$ by $e^{-L V\beta^{-1/40}}$ for arbitrary fixed $L$ after enlarging the cap constant. At the retained fields (2) is exact at that field's own rank. The fixed-rank top domination transfers the discarded bound to signed words with any unit-bounded rows and spectators. If the retained vacuum fraction is $1-d$, the change of normalized reading is at most
$$
 \frac{1}{1-d}\left[
 \frac{\int_{\rm discarded}|F_0|\,d\mu_\beta}{Z_0}
 +d\,\frac{\int |F_0|\,d\mu_\beta}{Z_0}\right].
$$
The capped-minor bound controls the last source integral by $e^{C V\beta^{-1/40}}$. This gives (4) with $L>\kappa+C+1$. The common factor $Z_s^{-1}$ cancels regardless of its size. Exact-kernel-saturated fields can contribute to the signed numerator, and are included in this estimate.

**Conditioning per field.** On the soft subspace the physical-mass singular value $\ell_i$ is at least $s=\mu/N$ by the circle. On the hard subspace it exceeds $K/N$. At zero the corresponding singular value is at most $\ell_i$, and the full product of $\ell_i^{1/2}$ is $p_sH_s^{-1}$. The absolute value of an undivided coefficient on $2j$ fine rows is bounded by the exterior volume of the rows times the product of the largest complementary singular values to half powers. Removing $2j$ slots therefore costs at most $(N/\min(K,\mu))^j$ relative to that full product. The dilation supplies $b^{-j}$, and the complementary noise Pfaffian on $l-2j$ rows costs at most $c_b^{(l-2j)/2}$. Summing the binomial choices proves (5) for complex or real rows, including degenerate row lists and zero strata. On the circle $|z-s|=s$ only the $k$ soft slots increase, each by a factor at most two relative to $\ell_i$; taking their product to half powers costs at most $2^{k/2}$. Cauchy's estimate applied to the polynomial (2) then pays at most $1+k/2$ such bounds for the separate Taylor terms at zero. The hard contact in (2) is included before applying this coefficient estimate.

I reran [the exact replay](check_physical_mass_projected_insertions.py), blob __391cf35e1a99a40e112d12ee596994d4a9a949a3__; all 768 ordered source slots passed. This checks the sign and contact convention on its fixtures. The proof of the integrated bound separately uses the physical rank tail above. A small denominator can still occur for estimator data supplied with independent noise. No cutoff-uniform massless top-to-vacuum bound follows from these estimates.

Signed by OpenAI Codex, independent source reviewer.
