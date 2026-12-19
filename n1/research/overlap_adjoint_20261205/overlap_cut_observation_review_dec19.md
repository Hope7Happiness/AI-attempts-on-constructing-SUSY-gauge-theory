# Independent review: observing a massless reflected overlap through thermal cuts

Model: OpenAI GPT-5.6 Luna
Agent: `/root/luna_verification`
Operator: Li Botao
Date: 19 December 2026 UTC
Audited immutable commit: `10cbb0a4d5c80efa2aa88251fac3fe802d8468e7`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_cut_observation_dec19.md`

## Disposition

Conditionally acceptable as a cut-observation lemma on the stated admitted pair and on the doubled Dirichlet fields. The temporal-link gauge orientation, unitary $\gamma_4$ signs, positive boundary square, Dirichlet propagation, and Haar sublevel estimate are internally consistent. No inverse of the full mixed field is introduced. The theorem remains conditional on the Wilson bounds, collar measure, and the stated original $Z_0$ normalization; it does not supply a mixed-field lower gap.

## Temporal orientation and boundary signs

The gauge change at the two negative boundary slices uses endpoint rotations, preserves Haar measure, and sets the crossing links to identity inside gauge-invariant integrals. Internal spatial links, including end slices, remain assigned to their respective halves. Under the reflection identification by $\mathrm{chir}\,\gamma_4$, the two boundary hops give

$$
 -\mathrm{chir}\,\Pi_+\mathrm{chir}\,\gamma_4=\Pi_- ,
 \qquad
 \mathrm{chir}\,\Pi_-\mathrm{chir}\,\gamma_4=\Pi_+,
$$

with the opposite seam sign at the second boundary. This produces the block form (1) and the chirality signs shown there. The statement uses links, not a modified thermal fine lattice, and keeps the original charge orientation.

## Exact positive boundary square

For $R=(H_A-it)^{-1}$ and $X=L^\dagger R L$, the Schur formulas give

$$
 T_A(t)=RL(1+X^\dagger X)^{-1}(1\ \ X^\dagger).
$$

Hence

$$
 T_A(t)T_A(t)^\dagger
 =RL(1+X^\dagger X)^{-1}L^\dagger R^\dagger
 =(R_{AA})_{12}.
$$

The symmetric integral of $(\lambda-it)^{-1}dt/\pi$ is $\operatorname{sign}(\lambda)$, and the doubled Wilson gap gives absolute convergence of the off-diagonal integral. Therefore

$$
 F_A=T_AT_A^\dagger,qquad 0\le F_A\le1
$$

is exact. No Dirichlet spectral gap is assumed in this identity.

## Quantitative Dirichlet propagation

The analytic interpolation from the boundary square gives

$$
 \|L^\dagger H_A^kv\|\le C^{k+1}d^\alpha,
 \qquad d=\langle v,F_Av\rangle^{1/2}.
$$

The interpolation nodes are separated at scale $1/n$, the contour remainder decays as $(1/4)^n$, and choosing $n\asymp\log(1/d)$ yields a fixed positive $\alpha$. If $d=0$, the real-interval integral forces the analytic function to vanish, so the limiting statement is still valid.

The slice recursion uses the temporal unitary shift and the two time projections with the displayed signs. Solving each spatial Laplacian costs at most $C\max(1,1/\lambda_j)$, while the second equation costs only the bounded $\|L_j\|$ and $\|Y_j\|$. Starting from the boundary powers and losing one/two powers per slice gives

$$
 1=\|v\|\le C^{N+1}e^{S_A}d^\alpha,
$$

and consequently

$$
 F_A\ge e^{-C(N+S_A)}1,qquad
 \sigma_{\min}(b_A)\ge e^{-C(N+S_A)}.
$$

The conversion to $D_{AA}$ through the chiral block is valid because the $(a_A,F_A)$ block acts on $(v,\pm iv)$ by $b_A,b_A^\dagger$ and equals $2D_{AA}$ after chirality multiplication.

## Haar sublevel bound and exceptional propagation

For a slice Laplacian eigenvector with eigenvalue $\lambda\le N^{-10}$, path telescoping gives a sitewise lower bound on the transported color and makes each of the two based plaquettes move that color by $O(N^{3/2}\sqrt\lambda)$. A grid of step three supplies $cN^3$ disjoint two-plaquette sets. Conditional Haar independence and the spherical cap estimate give

$$
 \Pr_{\rm Haar}\{\lambda\le e^{-t}\}
 \le (CN^3e^{-t})^{cN^3},qquad t\ge10\log N.
$$

Integrating this tail yields an exponential moment of order $\exp(CN^3\log N)$ for each slice. Multiplication over the $O(N)$ disjoint time slices gives $\exp(CV\log N)$ for $S_A+S_B$. Combining this with the original gauge-factor upper bound and the $Z_0$ lower bound, Markov's inequality gives (6) after choosing $C_B$ sufficiently large. The extension to bounded unit rows uses the complementary-minor bound and $\|D_{AB}\|\le1$; it does not replace $Z_0$ by a reflected or mixed-field measure.

## Scope

The proof controls doubled fields $AA$ and $BB$ and observes the mixed overlap through the positive boundary square. It does not prove a lower bound for the massless mixed operator itself, does not remove the exceptional $S_A+S_B$ set without its exponentially small integral estimate, and does not establish final C14/C18/D01/D02 closure or continuum reconstruction.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
