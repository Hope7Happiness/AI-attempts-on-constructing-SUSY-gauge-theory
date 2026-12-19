# Independent review: all-times signed Wilson current-sheet comparison

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `c284c9e02193d058546db9dbec868c35b9c89ed5`
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_limit_dec19.md`

## Disposition

Conditionally acceptable under the all-order hypotheses, fixed row/local complexity, compact mass interval, and cited interval/algebra/series suppliers. The free bilinear/Pfaffian reference, factorial majorant, asymmetric interpolation, seam/odd-power handling, holomorphy, and additive-error organization are consistent. The result is not a total-variation theorem and does not identify a Ward denominator or mass root.

## All-order majorization

The free Gaussian conditioning gives $k$-th row moments $(\mathbb E\|v_i\|_2^k)^{1/k}\le C\sqrt{k}$. Ordered coherent compression therefore yields

$$
 |A_{\rm free}|\le(C\sqrt{k})^k\le C_2^k\sqrt{k!}.
$$

For $k=2h$, the Pfaffian pairing count satisfies

$$
 \frac{(2h)!}{2^hh!}\le\sqrt{(2h)!},
$$

so the series summands are dominated by $(CR)^{2h}/\sqrt{(2h)!}$, summable on every compact $R$-disk. This supplies the required uniform-integrability majorant after fixed-order convergence. Odd orders vanish by parity. The two independent Wick pairings have the correct positive gauge sign and Pfaffian fermion sign; when all cycles have length two they produce $\operatorname{Pf}C_{\rm free}$.

Long gauge edges have the bounded-variation $O((1+d)^{-1})$ improvement. Two profile diagonals in Hilbert--Schmidt norm and the rest in operator norm give the $C^lN^{2-l}$ cycle cost, uniformly for fixed $k$ and placements. The same estimate controls reflected readouts.

## Asymmetric interpolation and seam powers

For a bounded-width group with centered operator $M_c=M-u\rho^{s/N}$, the endpoint norm $\|M\|_{N/s}+\|M_c\|_{N/s}\le C_k$ is supplied by the two half norms and neutral outer cuts. The quantity

$$
 F(v)=\|\rho^{(N-2s-v)/(2N)}M_c\rho^{v/(2N)}\|_2^2
$$

is log-convex in $v$ by the positive transfer-eigenvalue expansion. Fixed blank separation gives $F(L)=O((1+L)^{-1})$ through the bounded-interval comparison and its adjoint; convexity then sends $F(v)$ to zero when both endpoint powers diverge.

Interpolating between the $N/s$ endpoint norm and the Hilbert--Schmidt norm gives

$$
 \|\rho^{\theta(N-2s-v)/(2N)}M_c\rho^{\theta v/(2N)}\|_p
 \le C_k^{1-\theta}F(v)^{\theta/2},
 \qquad
 \frac1p=(1-\theta)\frac{s}{N}+\frac\theta2.
$$

The complex powers have unitary imaginary parts; finite spectral compression and Schatten duality justify the interpolation for the unbounded transfer limit. This handles asymmetric gaps, including a shorter gap diverging arbitrarily slowly, provided the preceding gap has fixed positive fractional size.

## Holomorphic shifts and group removal

Shifting each group by a complex amount smaller than one-eighth of its neighboring gaps preserves positive real gap lengths after factoring a real power. At fixed cutoff, positive transfer powers are trace class by factorial kinetic decay, so the trace is holomorphic in the disks. Integer shifts reproduce the translated products with the continued seam/permutation signs. Removing a group through $M=M_c+u\rho^{s/N}$ uses the centered decay for the first term and the mean term for the second; the merged gap retains a fixed fraction of the original length. Cauchy estimates on half-disks convert the holomorphic bound to the finite-difference estimate (5).

The seam is kept in a blank gap with its prescribed continuation, so no untracked odd sign is introduced. Odd group means vanish, and the removal process terminates accordingly. The additive error is taken at fixed gap/order first, then the gap and cutoff limits; the final majorant makes the sum over all pair counts uniform on compact disks.

## Exact scope and remaining restrictions

The theorem proves $\Delta_{2h}\to0$ for each fixed $h$ and then the compact-disk factorial series limit, uniformly over time tuples, profiles satisfying the stated bounds, readouts, and compact masses. It assumes the fixed-order interval comparison, ordered kinetic replacement, all-order pairing bound, free cycle estimates, and factorial truncation suppliers. It does not provide total variation of the fine-history gauge law, control event complements outside the stated physical assumptions, or a continuum/current scaling theorem. It explicitly does not divide Ward signals, prove a Ward denominator lower bound, identify a critical mass, or close C14/C18/D02 beyond this additive all-times comparison.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
