# Independent adversarial review: overlap quartet weighted divergence

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `5e16247d94ef74d08e96f92c18bd418d1db8fb59`
Prior main: `10e9360503826775fbeb999443673ab4233d4023`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_quartet_divergence_dec19.md`

## Verdict

The local weighted-divergence mechanism is internally coherent on a fixed separated spectral window, but the note is not an unconditional theorem. The main estimate (4) is conditional on several strong imported analytic inputs and on a collar/extension argument that is only sketched. The final comparison in Section 5 is heuristic rather than a proved cost bound. I found no definite sign reversal in (11), but the normalization of (2), the moving-window uniformity, and the boundary passage must be made explicit before using this as a C14/C18 or D01--D04/E11 closure.

## Measure and moving projection

On the intended exact quartet interpretation, $P$ has four $G$-eigenvectors of magnitude $2N\sigma_1$, so

$$
\frac14\|PGP\|_{\mathrm{HS}}^2
=4N^2\sigma_1^2,
$$

and the definition $d\nu=p_{\mathrm{hard}}(4N^2Z_0)^{-1}d\mu_\beta$ gives the stated $p_0$ identity. This requires the fourfold complex degeneracy to be part of the hypothesis. If “four low slots” means four arbitrary ordered singular values rather than one exact quartet, (2) is false as written: it must contain the sum of the four squared singular values. The note should state the degeneracy explicitly.

The cutoff function $f(G)$ is a valid way to avoid differentiating a moving eigenbasis: it is zero on a fixed low neighborhood and equals $\tfrac12\log|\lambda|$ on the hard cluster. The Riesz and divided-difference argument in (6)--(9) then gives local estimates provided the enlarged window has fixed margins $s_0<s_1<g_1<g$ uniformly in the cutoff. This fixed-margin assumption is essential and is not a consequence of (1) alone.

## Estimates (6)--(10)

The weighted block factorization in (7), exponential separation, and the square-summability statement in (6) are plausible consequences of the cited gapped Wilson resolvent estimate. In particular, the first estimate in (6) follows from the row/column bounds for $B_i$ and the floor $\beta/N^2$ in $d_i$. The derivative estimates for $h_i$ and $d_i$ use only off-diagonal spectral derivatives and are compatible with a moving $P$.

The curvature estimate (8) is conditional on the hard-log Hessian estimate imported from `gaussian_hard_hessian_poincare.md`, and on the corresponding exponential locality for all differentiated resolvents. The $G''$ term and the mixed-link vanishing need the stated Wilson stencil convention; they are not established by the present note alone. The assertion that the cutoff $\chi$ has

$$
\sum_i\frac{|\partial_i\chi|^2}{d_i}\le C
$$

also requires a uniform spectral-coordinate Lipschitz bound across low-slot ties and a cutoff whose derivative is supported at bounded scaled height. The note sketches this correctly but does not prove the uniform perturbation statement.

## Divergence identity, signs, and collar passage

With the convention $\operatorname{div}_\nu F=\operatorname{div}F-d\Phi(F)$, the sign in (11) is consistent with the contracted commutator

$$
\nabla_j\nabla_iF^i
=\nabla_i\nabla_jF^i-\operatorname{Ric}_{jk}F^k,
$$

so the resulting curvature term is $\operatorname{Ric}+\operatorname{Hess}\Phi$. The mixed derivative term in (11) is not pointwise positive, but the subsequent reciprocal-weight Cauchy--Schwarz argument only needs its absolute value and correctly reduces it to (13).

The algebra of (12)--(15) is consistent: on the active set $u_i\le C$, $\|F_i\|_{\mathrm{HS}}=\phi_i^2\alpha u_i^3$, the derivative bounds in (14) give (13), and

$$
\sum_i\langle A_i,F_i\rangle
=\sum_i\phi_i^2\alpha^2d_i u_i^4=S.
$$

The extension argument around the positive collar is the weakest local step. To pass from the density supported on the separated window to a globally smooth positive density, one must prove uniform domination of the added-collar terms, including derivatives of $\chi$, $\xi_i$, $d_i^{-1}$, and the hard potential, before taking the collar thickness to zero. The note asserts that the off-support integral vanishes but does not provide this domination or show that no boundary flux survives. The argument is acceptable only as a fixed-cutoff Sobolev approximation under that additional uniform-bound hypothesis.

## Equation (4) and event estimate (5)

Equation (15) yields (4) once (2), (8), (11), (13), and the collar approximation are granted. The dyadic argument from (4) to (5) is algebraically sound: the low-ratio axes contribute at most half the response, the band inequality gives

$$
(r_*/2)^4
\le C\left(\sum_i h_i\right)^3
\sum_{m\ge1}\frac{W_{2^mt}}{2^mt},
\qquad t=\frac{r_*}{6CD_*},
$$

and integrating the bound $\int W_\alpha d\nu\le C$ gives $\nu(\mathcal E)\le CD_*r_*^{-5}$. This controls a measure of responsive low-$d$ links; it does not by itself produce a responsive link in a typical configuration.

The final paragraph's statement that the response “costs at most $CN^2\beta$” is not derived. Equation (5) gives a probability bound proportional to $D_*r_*^{-5}$, while a response of size $1/V$ and a conversion using $d_e\simeq\beta/N^2$ require a separate counting or local-weight argument. No inequality in the note turns (5) into the asserted $N^2\beta$ price. That sentence must be removed or replaced by an explicit subsequent estimate.

## Exact scope

The result is a conditional simultaneous link-response estimate for the neutral four-slot overlap sector on the separated window (1), with weighted local derivatives and a measure bound for sparse low-$d$ responses. It does not prove:

- uniformity when the quartet margins or index sector vary with the cutoff;
- a positive-probability responsive link or a transported physical Ward insertion;
- the original terminal/local-current hierarchy or its renormalized weights;
- signed normalization and continuum/volume reconstruction;
- C14, C18, D01, D02, D03, D04, or E11 closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
