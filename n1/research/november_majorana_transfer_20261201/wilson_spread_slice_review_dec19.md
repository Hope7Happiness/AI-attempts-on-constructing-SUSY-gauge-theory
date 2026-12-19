# Independent review: ordered spatial slice limit with multiple sums

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `562e8f0a5312dc0c31db7c1fa01e34000499d891`
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_slice_dec19.md`

## Disposition

Conditionally acceptable for fixed word length, fixed local complexity, fixed number of summed operators, and unit spatial counting-$\ell^2$ profiles. The compact spectral split, corrected flat gauge/fermion rules, near-zero estimate, and induction on the number of sums are internally consistent. The conclusion remains dependent on the cited mixed-moment, patch, Fock-limit, ordered-slice, kinetic-transport, and spatial-algebra suppliers; it is not a uniform theorem for a number of sums or word lengths growing with $N$.

## Uniform fixed-order comparison and flat rules

The truncation/subsequence argument for fixed words is valid: bounded centers are grouped into finitely many patches, separated patches factor by the Fourier estimate, and exponentially summable walk tails are removed after the finite local comparison. The uncentered rule retains the scalar-free scaled difference, the imaginary generator factor, and

$$
 \partial/2\longmapsto \partial/2+C_s^\dagger x/4
$$

after Gaussian centering. The gauge force contributes $-C_s^\dagger x/2$ and the differentiated Fock factor is suppressed by $\beta^{-1/2}$, matching the cited patch and sheet-limit rules. The zero-longitudinal-variance limit is conditional on the auxiliary-$\epsilon$ estimate from patch (9).

For fixed local words and a fixed number of sums, the symbols and Fock conjugations remain uniformly bounded; no individual profile coefficient must be $O(N^{-1}$. The only needed profile estimate is the counting Cauchy--Schwarz bound

$$
 \sum_x|f(x)g(x+z)|\le\|f\|_2\|g\|_2\le1.
$$

## Spectral split and polynomial replacement

With $r=\tau_j/\tau_i$ and $w_i=\tau_i^N/Z_1$, the pair mass splits as

$$
 \frac{w_i}{w_i+w_j}=\frac1{1+r^N},
 \qquad
 \frac{w_j}{w_i+w_j}=\frac{r^N}{1+r^N}.
$$

This agrees with the left and right square norms in (3). The compact coordinate $s=r/(1+r)$ avoids orientation ambiguity. On compact $r$ intervals, iterating the odd-spectrum successor relation gives $R^{(j)}\simeq r^jR$ in the weighted square norm. Outside the compact interval, the row measure and its finitely many successors have vanishing mass; inside the transition band, the estimate

$$
 \nu(|\log r|\le u)\le C u(u+1/N)^3
$$

controls the near-zero region. The Fourier count and the $|k|$ row amplitude give precisely the cubic volume factor. The polynomial approximation $R(P)=\sum_jP_jR^{(j)}$ then yields (3) after taking the spectral tails and transition width in the stated order.

The claim of a common compact $r$ support is valid for the bounded lattice gauge/fermion dispersions under the cited finite-volume flat calculation; if one instead allowed an unbounded dispersion, the later tail argument rather than literal compact support would be required.

## Induction on summed operators

Moving the first summed odd operator through fixed factors creates graded commutators supported near the fixed factor. A second summed factor produces an anticommutator at positions $x,x+z$, and the profile product is controlled by the same counting Cauchy--Schwarz estimate. Only overlapping lengths contribute. The remaining sums have one fewer independent summed operator, so the induction closes. Full contracted color tensors and the original relative order are retained, and no fermion sign is replaced by an absolute value before the comparison.

Replacing the first row by $R(P)$ costs the polynomial approximation error times a uniform square bound on the remaining word. Commuting the polynomial through the remaining word gives the right-square estimate from the other side of (3); sending $N\to\infty$ before the approximation error $\epsilon\to0$ is the correct order.

## Scope

The theorem applies uniformly in locations, deterministic unit-$\ell^2$ profiles, fixed masses in the compact interval, and fixed ordered products. It allows concentrated profiles and near-zero spectral ratios, but it does not establish uniformity when the number of summed rows, local derivative degree, walk length, or Fock insertions grows with $N$. All flat covariance, Fock replacement, and exponential locality claims remain imported from the cited source proofs.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
