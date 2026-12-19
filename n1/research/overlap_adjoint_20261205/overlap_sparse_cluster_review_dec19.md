# Independent review: cluster opening for arbitrary fixed protected index

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `5bb1faa2b6ad9820250b449cc80192ee849645d4`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_cluster_opening_dec19.md`

## Verdict

Conditionally acceptable for fixed $q,h$ on the stated separated spectral window. The finite-net/disjoint-placement argument, additive holomorphic limit, maximal-rank contradiction, determinant exponents, and moving-product comparison are internally consistent. The theorem remains conditional on the cited profile-limit, Wilson-locality, regularity, and protected-sector inputs; it does not control the complement of the event or establish the physical C14/C18/D01--D04/E11 closure.

## Finite net and many disjoint tuples

For every unit pair in the two low chiral spaces, the co-presence hypothesis gives $cV$ candidate placements. For a fixed finite net of pairs, the global hard-square estimate

$$
\sum_{x,y}\|B_xD_h^{-1}B_y\|_{\mathrm{HS}}^2\le CV
$$

and the distance count remove at most $C_dN^{-2}V^d$ ordered tuples, while the candidates number $\ge(cV)^d$. Since $V=N^4$, a positive fraction of tuples remains for sufficiently large $N$. The net size is fixed because $q,h$ are fixed; constants may depend on it. The argument only needs existence of a tuple, so field-dependent frames and selected axes do not create a measurable-selection problem at this stage.

## Localization and additive holomorphic limit

For a fixed tuple, mixed Wilson-resolvent terms carry endpoint weights and either the $e^{-cN^{1/2}}$ locality gain or the imposed $N^{-1}$ hard transition bound. The Schur Neumann expansion therefore gives

$$
V\bigl(Y(t)-Y(0)\bigr)=\sum_xF_{x,N}(t_x)+o(1)
$$

on a fixed smaller polydisc. The constants are uniform in the selected tuple for fixed $d$; they are not uniform for an unbounded net or growing $q$.

The single-placement Cayley correction is $O(N^{-1})$ after multiplication by $V$ in this cluster-opening normalization, so the mixed derivative lower bound passes from the Schur matrix to $F_{x,N}$. The complementary determinant remains within fixed factors under the same localized trace-norm bounds.

## Maximal-rank contradiction

The normalization

$$
R_N=(1+V^2Y(0)^*Y(0))^{-1/2},
\qquad T_N=VY(0)R_N,
\qquad T_N^*T_N+R_N^2=1
$$

is correct. If all full-column minors vanish, the limiting map $A(t)=T+F(t)R$ has rank below $q$. At a locally maximal-rank point, choose right and left kernel vectors $v,w$. If $Rv=0$, then $Av=Tv=0$, contradicting $T^*T+R^2=1$; hence $Rv\ne0$. Constant-rank differentiation gives $w^*(\partial A)v=0$ in every direction, while the finite net and single-placement derivative lower bound applied to $u=Rv/\|Rv\|$ give a contradiction. This is valid also at rank zero. Complex full-column minors are the right test because real quaternionic rank doubles complex rank.

The compactness argument for a fixed Taylor order is valid for fixed $q,h,d$ provided the stated uniform analytic bounds and a diagonal subsequence are available. It would not give a uniform $k_0$ for $q$ or the net size growing with $N$.

## Real integration and determinant powers

If a successful minor has degree at most $k_0$ and coefficient bounded below, the real cube $t=\rho s$, $\rho=\beta^{-1}$, has first absolute minor moment $\ge c\rho^{2k_0}$. Cauchy--Binet transfers this to $\det(A_N^*A_N)^{1/2}$. With the complex repetition of quaternionic singular values,

$$
\det(A_N^*A_N)^{1/2}
=\prod_{j=1}^q\frac{s_j(t)^2}{s_j(0)^2+V^{-2}}.
$$

Since $s_j(0)^2=\sigma_j^2/(1-\sigma_j^2)$ and $s_j(t)\le C/N$, this supplies the lower factor $\prod_j(\sigma_j^2+V^{-2})$. The fixed-dimensional triangular block factors and the complementary hard determinant change only by constants. The moving-product upper bound uses the separated complementary gap after the $4q+2h$ low slots, together with $\|S(t)\|=O(N^{-1})$ and $\|S(t)-S(0)\|=O(V^{-1})$; replacing the bounded number $4q+2h$ of low/complementary factors costs only a fixed constant. Crossings and repeated low singular values are therefore covered by ordered singular-value inequalities.

## Exact scope and qualifications

The estimate is an integrated bound on the event satisfying the plaquette, trace, and co-presence conditions, with fixed protected index magnitude $2h$ and fixed $q$. It does not prove that the event has positive mass, control the complement, compare $Z_{\rm red}$ with $Z_0$ for $h>0$, or lift protected excess modes. It also does not establish arbitrary growing $q$, unrestricted terminal rows, signed normalization, continuum/volume reconstruction, or closure of C14, C18, D01, D02, D03, D04, or E11.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
