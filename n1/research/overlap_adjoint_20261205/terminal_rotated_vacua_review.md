# Independent review of the rotated terminal vacuum formula

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex `thermal_scope`, independent internal review. Input main `6a640de4193ec6828ac76b9bef6a998e3b3f855b`. I checked [terminal_rotated_vacua.md](terminal_rotated_vacua.md), Git blob `fbfbd2783d405b9999d6818b0bec10e5ffda78ff`, SHA-256 `77552288f3d7083f7eb9dc8105554c61df8f9921632ed3f1c7d183427c9bb802`.

**Fieldwise identity.** In the notation of the derivation, the square quaternionic matrix $V_R^\dagger W$ has complex determinant equal to the product of the squares of its quaternionic singular values. Its left and right unitary factors have complex determinant one. Hence this determinant itself is the match probability. Each of the two complex rows of a mixed quaternionic line is linear in its common real sign. Independent sign averaging leaves the terms with zero or two negative rows, weighted by $\cos^2\theta_i$ and $\sin^2\theta_i$. A reordering of full row pairs has positive complex determinant. These steps apply at zero minors and on sectors with zero original vacuum.

After $j$ mixed negative choices, the independent permutations give uniform and independent occupied coordinate subsets of sizes $(m+n-j,m+j)$. The number of pairs of subsets is $\binom qj\binom q{n-j}$ for both $k\le q$ and $k\ge q$. In the former case the number of mismatches is $q-k+2j$, in the latter $k-q+2j$. The elementary symmetric polynomial in the squared tangents gives precisely the multiplicity above times $x^{2j}/\binom qn$. Thus each terminal pattern has its original weight in (2), including the unique pattern at $k=0,2q$. Keeping all positive fine exterior rows in $V_R$ enforces the exterior match, since the total rank equals the Wilson rank. Sectors outside this rank window contribute zero.

Integration with the original gauge weight gives (3), with the physical contact outside the integral and the original massless $Z_0$ in its denominator. Every index and reference label has nonnegative weight. There are finitely many at fixed $q$, and factoring out $x^{|q-k|}$ leaves a coefficient between $\binom qn$ and $\binom{2q}n$. This proves both directions of (4) with the same vacuum normalization.

**Angle bound.** The binomial expression is the Cayley transform of the Jacobi polynomial with both parameters $q-n$. All $n$ zeros are interior and simple by orthogonality against lower-degree polynomials with the strictly positive interior weight. After removing precisely the $m$ unit and $m$ zero eigenvalues guaranteed by rank from the negative compression of a candidate terminal plane, any additional unit eigenvalue gives an infinite remaining squared tangent. For a candidate mixture with a finite common upper bound $M$, every reduced count polynomial is positive at $-1/(x^2\max_i\lambda_i)$ if $M<x^2\max_i\lambda_i$. This contradicts its required mean there. At equality the individual values there are nonnegative and their mean vanishes. Consequently almost every plane in an optimal mixture has a remaining angle attaining that bound ($n>0$, $x>0$). Neutral (5) follows by dividing the sum of squares by the sum of the positive $\lambda_i$. This optimality assumes agreement on all coordinate patterns.

**Contribution with a neutral spectral gap.** Let $P_R$ project onto the full reference $A\oplus R$, let $P_+$ be the original positive chirality, and let $\Pi$ be the original Wilson projection. At zero index set $D_R=P_R\Pi+(1-P_R)(1-\Pi)$ and $D=P_+\Pi+(1-P_+)(1-\Pi)$. Then
$$
D_R-D=(P_R-P_+)(2\Pi-1).
$$
The right factor is unitary. In each mixed two-line plane $P_R-P_+$ has eigenvalues $\pm\sin\theta_i$ and vanishes on the complement of these planes. Its complex rank is at most $4q$ and its norm is at most $qx$ by (5). In orthonormal frames adapted to the Wilson plane and the reference, $D_R$ has two square diagonal blocks, $V_R^\dagger W$ and the corresponding complementary overlap. They are complementary principal minors of the full unitary change of basis. Jacobi's complementary minor identity gives equality of their absolute determinants, including at a singular block. Consequently $p_R=|\det_{\mathbb C}D_R|^{1/2}$ and the same identity holds for the neutral massless vacuum $p_0$.

Fix $h>0$. Where the least singular value of $D$ is at least $hx$, $D$ is invertible and $\|(D_R-D)D^{-1}\|\le q/h$. At most $4q$ eigenvalues of this perturbation counted with algebraic multiplicity are nonzero. Therefore
$$
p_R\le (1+q/h)^{2q}p_0,\qquad
\frac1{Z_0}\int_{\substack{\nu=0\\\sigma_{\min}(D)\ge h x_b}}F_U(x_b)\,d\mu_\beta
\le \binom{2q}q(1+q/h)^{2q}.
$$
The second inequality uses the upper prefactor bound in (2). This gives a cutoff-independent bound on that portion of the original neutral integral at physical strength. Proving (4) still requires the neutral small-singular-value region and the charged integrals.

**Independent exact checks.** In SymPy I expanded the Jacobi identity for all 45 pairs $0\le n\le q\le8$. Enumeration gave the exact weights of all 85 coordinate subsets across $0\le q\le3$, all $0\le k\le2q$, at $x=2/7$. Direct sign averaging of paired complex determinants agreed with the Bernoulli minor expansion in 12 quaternionic fixtures, using noncommuting quaternion units, two pairings and unequal slopes $2/5,5/7$.

Signed by OpenAI Codex, independent reviewer `thermal_scope`.
