# Independent review: prefix rotations and sparse hard-density cancellation

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `1c899a4ce0f819e1ff64496280fb315961bbd4ad`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_quartet_rotations_dec19.md`

## Verdict

Conditionally acceptable as a finite-degree sparse-rotation estimate on the prescribed regular-link event and separated spectral window. The prefix-field construction, Haar divergence, state-dependent derivative bookkeeping, common cutoffs, and exponent arithmetic are internally consistent. The result remains conditional on the moving-projector estimates, Wilson locality, the regular-event mass bounds, and the existence of a common cutoff for the finite word list. It does not establish that the regular-event hypothesis is typical.

## Prefix field and Haar Jacobian

For a word $W=U_1\cdots U_L$ in the prescribed order, the prefix field

$$
Y_e=W_e^{-1}XW_e,
\qquad
\mathcal L U_e=\xi_eY_eU_e
$$

has the required property. A variation of an earlier link $f<e$ changes $W_e$ by left multiplication by $\xi_fX$, while the variation of $U_e$ itself does not change $W_e$. Therefore $\mathcal L W_e=(\sum_{f<e}\xi_f)XW_e$ and $\mathcal L Y_e=0$. Since $Y_e$ is independent of $U_e$, the product-Haar divergence is exactly

$$
\operatorname{div}\mathcal L=\sum_{e\in W}\partial_{e,Y_e}\xi_e.
$$

The dependence of $\xi_e$ on all links is not omitted; it is precisely the displayed directional derivative. Prefix overlap causes no extra divergence term because each $Y_e$ is independent of its own link coordinate.

## State-dependent speeds and moving projectors

With $M=\sqrt L$, the induction in (4)--(6) has the correct scaling. A $k$-fold flow derivative on an active regular link costs $C_kM^k$; the Wilson stencil has bounded endpoint incidence, so summing the $L$ moving links does not create an additional operator-norm factor $L$. The Hilbert--Schmidt prices $C/N^2$ for resolvents and $C/V$ for the low projection, followed by the prefactor $N$ in $G$, give

$$
\|G^{(l)}R\|_{\mathrm{HS}}+\|RG^{(l)}\|_{\mathrm{HS}}\le C_lM^l,
\qquad
\|G^{(l)}P\|_{\mathrm{HS}}\le C_lM^l\frac{N}{\sqrt V}.
$$

The Riesz differentiation and the differentiated identity $P^2=P$ then justify the bounds for $P^{(k)}$, $B_eP^{(k)}$, and $B_eR^{(k)}$. These estimates require every active derivative to remain inside the relaxed regularity/collar event; the proof explicitly gates all cutoffs so this condition is met.

The hard-density derivative identity

$$
\log p_{\mathrm{hard}}
=\tfrac12\log|\det(G+\mathrm iP)|
-\tfrac12\log|\det(GP+\mathrm i1)|
-\tfrac{12V-4}{2}\log(2N)
$$

has the correct low-mode cancellation. The first determinant is handled by the shifted inverse $R_*=(G+\mathrm iP)^{-1}$; the second has unit modulus on the complementary block. The remaining one-insertion trace uses the endpoint-localized Wilson derivative and gives $C_kLM^{k-1}$ after the $N$ prefactor. Thus

$$
|\mathcal L^k\log(p_{\mathrm{hard}}w)|\le C_k\beta L M^{k-1}.
$$

The estimate is conditional on the cited resolvent locality and on the rank-four moving-projector control; it is not a consequence of a pointwise hard-column supremum.

## Cutoffs, supports, and logarithmic moment

The trace-power cutoff for the fifth spectral height is sound. If $g'<g_*<g$, then with

$$
T=(1+g_*^2)(1-P)(1+G^2)^{-1},
$$

the $p=\lceil C\log N\rceil$ power separates heights at $g$ and $g'$. Schatten Hölder gives the stated $(pM)^k$ derivative cost. The listed word cutoffs can be combined into one common smooth cutoff for a finite list of at most $V^c$ words by enlarging the fixed constants in the trace-power threshold; this dependence must be understood in the constants.

On the common support, $\omega=\sum_e\xi_e$ is bounded below by a fixed multiple of $L$. The outer slack permits flow times $|t|\le H_L^{-1}$ with

$$
H_L=\sqrt\beta\,L^{3/4},
$$

because the cutoff displacement is $O(M\log N/H_L)=o(1)$. The logarithmic derivative $b_{\mathcal L}=\operatorname{div}\mathcal L+\mathcal L\log(p_{\mathrm{hard}}w)$ has $k$th derivative bounded by $C_kH_L^{k+1}$. The two-sided flow change-of-variables argument therefore yields

$$
\int_{\operatorname{supp}\chi}e^{|b_{\mathcal L}|/H_L}\,d\nu\le C M_j,
$$

provided the flow images lie in the enlarged event whose mass is bounded by $M_j$. This is an integral bound, not a pointwise logarithmic-density bound.

## Fourier cancellation and exponents

Finite-degree centered adjoint polynomials decompose into nonzero frequencies under left multiplication by the chosen Pauli circles. Since the three circles generate $SU(2)$, the common zero-frequency subspace is the constants. For a frequency component,

$$
\mathcal L F=\mathrm i n\omega F,
$$

and repeated integration by parts with the smooth inverse of $\omega$ gives a factor $H_L/L$ per step. With $M_j$ denoting the relevant event-mass bound,

$$
M_j\left(\frac{H_L}{L}\right)^k
=M_j\,\beta^{k/2}L^{-k/4}.
$$

For $L=N^\theta$, any prescribed $N^{-m}$ follows by taking fixed $k$ sufficiently large. The constants depend on the polynomial degree, number/list exponent, test margins, and the chosen $m$, as they must.

## Scope

The proof controls bounded finite-degree adjoint-polynomial tests with Haar mean zero on one long regular word, under a common regularity/spectral cutoff. It does not estimate the probability of the regular event, arbitrary unbounded words, unrestricted state-dependent supports, the complete physical source hierarchy, signed normalization outside the hard measure, or C14/C18/D01--D04/E11 closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao.
