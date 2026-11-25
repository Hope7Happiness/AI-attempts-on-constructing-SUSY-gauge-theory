# Uniform constrained gauge covariance over the complete flat atlas

**24 November 2026. Deterministic input to C11; no global chart-gluing claim.**

The exact word fillings and their weighted incidence bound in
[`local_positive_energy.md`](../quartic/local_positive_energy.md)
also give a gauge-fluctuation gap at every flat compact background.
In this note a flat background means that every fine plaquette product
is the identity. Nontrivial commuting holonomies around the torus are
allowed. No physical gluino gap is asserted.

## 1. The exact forest fiber at a flat background

Perform the existing root-identity forest gauge change. The forest
links are identity and each solved last link is the prescribed coarse
edge. Flatness makes every internal free background link identity;
a free link crossing between neighboring coarse cells equals the
corresponding coarse edge in the root frames.

For a free edge write its varied group element as

\[
 U_e(t)=\exp(tu_e)U_{\mathrm{flat},e},
 \qquad u_e\in\mathfrak{su}(2),
 \tag{1}
\]

where the norm of a Lie-algebra element is the Pauli norm already
fixed in the Wilson packet. Hold every coarse edge fixed when
differentiating the free variables. The closed word used by the
certificate consists of the forest path, the free edge, the reverse
forest path, and, for a crossing edge, the inverse coarse path.
Its actual holonomy is exactly

\[
 U_e(t)U_{\mathrm{flat},e}^{-1}=\exp(tu_e).
 \tag{2}
\]

The certified reduction of that word is a product of conjugated
plaquettes. At the flat background every plaquette factor is the
identity. On differentiating the product, derivatives of its
conjugating paths therefore cancel; the remaining terms are
unitary adjoint transports of the linearized plaquette curvature.
Consequently the same rowwise Cauchy--Schwarz inequality gives

\[
 |u_e|^2\le n_e\sum_p m_{ep}
                 |\delta F_p(u)|^2.
 \tag{3}
\]

Here `n_e` and `m_ep` are the actual nonnegative word-factor counts
in the cited note, and `delta F_p(u)` is the derivative of the
principal logarithm of that plaquette at the flat field. Summing
(3), using its exact weighted column bound 192, yields

\[
 \sum_e|u_e|^2\le192\sum_p|\delta F_p(u)|^2.
 \tag{4}
\]

This argument does not identify a flat connection with the periodic
vacuum by a nonperiodic gauge transformation. The holonomies remain
in all adjoint transports.

## 2. The complete quadratic form and a uniform resolvent

With the normalization `S_W=4 sum_p(1-Tr U_p/2)`, the second
derivative at any flat background is

\[
 \left.\frac{d^2}{dt^2}S_W(U(t))\right|_{t=0}
       =\sum_p|\delta F_p(u)|^2.
 \tag{5}
\]

Let `H_ff` denote this real symmetric Hessian on all free
Lie-algebra variables. Equation (4) and the plaquette incidence
bound imply

\[
 \frac1{192}\mathbf1\le H_{ff}\le24\mathbf1.
 \tag{6}
\]

For the upper bound, a plaquette derivative is the sum of at most
four orthogonal adjoint transports. Cauchy--Schwarz costs four,
and each fine link belongs to six plaquettes. These counts retain
all three Lie-algebra directions.

Join two free edges in a graph if they share a plaquette. Each
nonzero off-diagonal Hessian block joins adjacent vertices of this
graph. Both the row and column sums of the block norms are at
most 24, including the diagonal. Put

\[
 \tau=\log\left(1+\frac1{9216}\right).
 \tag{7}
\]

Multiplication of edge variables by a positive weight whose logarithm
changes by at most `tau` on graph neighbors changes the Hessian in
operator norm by at most

\[
 24(e^\tau-1)=\frac1{384}.
 \tag{8}
\]

This is the block Schur estimate applied to each weighted entry.
Using (6), the Neumann resolvent identity then bounds the inverse
of the weighted Hessian by 384. Choosing the logarithm of the
weight to be `tau` times the graph distance from the second edge
proves the complete block estimate

\[
 \left\|(H_{ff}^{-1})_{e e'}\right\|
 \le384e^{-\tau\operatorname{dist}(e,e')}.
 \tag{9}
\]

One can first truncate this distance and then remove the truncation.
Distinct graph components have identically zero cross blocks. The
argument works on every finite periodic lattice and is uniform in
the flat holonomies.

For completeness, a graph ball of radius `r` has at most
`4(4r+3)^4` free-edge vertices: each graph step changes a fine
edge anchor by at most two coordinate steps. Quotienting by torus
periods cannot increase this covering-lattice bound. If
`q=exp(-tau/2)`, (9) therefore implies the explicit weighted row
and column estimate

\[
 \sup_e\sum_{e'}e^{\tau\operatorname{dist}(e,e')/2}
            \left\|(H_{ff}^{-1})_{e e'}\right\|
 \le384\cdot1024\,
       \frac{1+11q+11q^2+q^3}{(1-q)^5}.
 \tag{10}
\]

The elementary series used here is
`sum_(r>=0)(r+1)^4 q^r=(1+11q+11q^2+q^3)/(1-q)^5`.
The constants are large but finite and independent of the periods.

## 3. Exact quadratic centering and its limited conclusion

Let `v` be the list of small prescribed coarse-edge logarithms
relative to this fixed flat background, using the actual solved
last links. Write `H_fc` and `H_cc` for the other blocks of the
full vacuum Hessian in these free and prescribed variables. Its
quadratic polynomial completes exactly as

\[
\begin{split}
 &\frac12\langle u,H_{ff}u\rangle
   +\langle u,H_{fc}v\rangle
   +\frac12\langle v,H_{cc}v\rangle\\
 &\quad=\frac12\left\langle
     u+H_{ff}^{-1}H_{fc}v,
     H_{ff}(u+H_{ff}^{-1}H_{fc}v)\right\rangle\\
 &\qquad\quad+\frac12\left\langle v,
       (H_{cc}-H_{cf}H_{ff}^{-1}H_{fc})v\right\rangle.
\end{split}
 \tag{11}
\]

The mixed block has finite range and row and column sums bounded
by the same incidence argument. Equation (10) bounds the exact
linear center and its spatial dependence. It supplies the positive
Gaussian covariance required for a product-ball fluctuation integral
around that center.

At the same flat background, the existing all-compact Wilson fine
theorem gives the full Majorana conditional inverse bound on
`|m|<=1/2592`, including the temporal spin sign. It is a different
operator from `H_ff`; neither estimate deletes physical fields or
asserts that the retained massless operator is invertible.

This note proves only the fixed-chart quadratic input and its
uniformity over flat backgrounds. The nonlinear remainder, the
full fine determinant, the retained source polynomial and their
connected integration still require the separate C11 argument.
A field-dependent choice of chart is not automatically a local
activity. Gluing charts, integrating their compact complement,
and controlling nontrivial topological sectors remain additional
obligations.
