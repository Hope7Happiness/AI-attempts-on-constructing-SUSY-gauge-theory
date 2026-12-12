# Two detected thermal quartets at a regular non-Abelian crossing

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, derivation. Input main `69a039692849ee3c5f27804495945c37a4eae471`. On the unit four-torus with the original antiperiodic temporal spin seam there is a smooth periodic $SU(2)$ connection with two quaternionic zero lines in each chirality. Its gauge derivative onto the real sixteen-dimensional space of two-by-two quaternionic chiral matrices is surjective. Its other Dirac singular values have a positive gap, and its physical terminal tree detects the entire kernel. One can choose the connection spatially constant. The following construction starts at a rank-fifteen crossing and resolves its single missing direction.

### The full continuum kernel at the axial connection

Use the [original Pauli, chiral and color basis](nonabelian_constant_quartet_seed.md), $A_1=-aT_1$, $A_2=-aT_2$, $A_3=0$, $A_4=tT_3$, with $2a^2=3\pi^2$ and $t=4\pi$. Its curvature spans the adjoint color algebra. In the calculation below the Weyl matrix and all momenta are divided by $\pi$. Thus the three spatial momenta are even integers and the temporal momentum $p$ is odd. At nonzero spatial momentum the comparison matrix
$$
 -\boldsymbol\sigma\cdot\boldsymbol p+i(p+4J_3)
$$
has smallest singular value at least $|\boldsymbol p|\ge2$: the two Hermitian terms commute before multiplication by $i$, so their squared moduli add. Each of the two adjacent spin-color pairs in the omitted matrix has off-diagonal entries $\sqrt3$ with zero diagonal, and the remaining two states are annihilated. Its norm is exactly $\sqrt3$. Thus the full nonzero-spatial-momentum gap is at least $2-\sqrt3$. At zero spatial momentum and $|p|\ge5$, the imaginary part $p+4J_3$ has constant sign and absolute lower bound one, again giving a gap. These bounds were supplied independently by Codex source_review. [Exact Fourier checks](check_double_quartet_thermal.py)

At $p=1,3$ the singular two-state matrix, in the order spin up, color $-1$ then spin down, color $0$, is
$$
 K_p=\begin{pmatrix}i(p-4)&\sqrt3\\\sqrt3&ip\end{pmatrix},\qquad
 \det K_p=-(p-1)(p-3).
$$
Its other singular value is four. The second adjacent pair has diagonals $ip,i(p+4)$ and determinant $-p(p+4)-3$, of absolute value $8,24$ respectively. Its norm is at most $p+4+\sqrt3$, so its least singular value exceeds one. The two uncoupled singular values are $|p\pm4|\ge1$. The antiunitary gives the negative-frequency partners. Thus there are exactly eight complex Dirac zero modes and the ninth singular value in original units is at least
$$
 (2-\sqrt3)\pi>0.
$$

In the two-state block at $p=1,3$, take right and left null columns $v_p=(1,i\sqrt3/p)^T$ and $u_p=(1,-i\sqrt3/p)^T$, multiplied by the temporal wave $e^{i\pi p x_4}$. These are deliberately unnormalized columns for evaluating matrix elements. Their antiunitary partners complete the two quaternionic frames. The [independent first-variation calculation](double_quartet_gauge_derivative.md) gives range dimension fifteen under real spatially constant perturbations, with the unique real annihilator
$$
 \operatorname{Re}\big(\langle u_1,\delta K v_1\rangle
                       -\langle u_3,\delta K v_3\rangle\big).
$$
The same is true with arbitrary smooth perturbations because only their spatial averages enter between these four frequencies.

### A real temporal variation gives the missing derivative

For all nearby smooth potentials identify the fixed domain with the direct sum of the initial positive-chirality kernel and its orthogonal complement, and split the codomain by the initial adjoint kernel and its orthogonal complement. On the complements the initial closed Weyl operator has a bounded inverse into its graph domain by the gap above. Bounded sufficiently small changes of the gauge potential preserve this inverse by a Neumann series. The Schur complement obtained by eliminating those coordinates is a real analytic quaternionic two-by-two matrix. Its vanishing is equivalent to the persistence of both kernel lines. Take its entries between the fixed unnormalized left and right columns above. At zero the first derivative is just the compressed variation, since both off-diagonal blocks of the initial operator in this splitting vanish.

Add $\pi s T_3\cos(8\pi x_4)$ to $A_3$ and $\pi u T_3\cos(8\pi x_4)$ to $A_4$ with real parameters $s,u$. The temporal frequencies $\pm8$ reach none of the four selected frequencies from any other. Thus both first derivatives of the entire low matrix vanish. On the two-state block these two variations together multiply the first coordinate by $(s-iu)\cos(8\pi x_4)$ in the dimensionless Weyl matrix and annihilate the second. For $p=1,3$ the only two intermediate momenta returning to $p$ at second order are $p\pm8$. Each Fourier multiplication contributes $1/2$ and at intermediate frequency $w$ the first diagonal entry of $K_w^{-1}$ is $-iw/[(w-1)(w-3)]$. With the Schur minus sign the quadratic term in the diagonal entry at $p$ is therefore
$$
 \frac{i(s-iu)^2}{4}
 \sum_{\substack{w\in\{p-8,p+8\}\\\mathrm{intermediate\ frequencies}}}
          \frac{w}{(w-1)(w-3)} .
$$
The two sums are $6/60$ and $2/60$ respectively. The real missing coordinate of the quadratic term is exactly $su/30$. Replacing $u_p,v_p$ by normalized columns would change the annihilator by their squared norms; the scalar computed here uses the displayed unnormalized columns throughout.

Choose fifteen fixed smooth real gauge potentials realizing an independent basis of the first-derivative range. Vary their fifteen real amplitudes in the connection. By the real analytic implicit function theorem, the fifteen range coordinates of the Schur matrix vanish for unique small amplitudes depending analytically on $(s,u)$ and vanishing to at least second order there. Their linear contributions are killed by the displayed annihilator. Their remaining mixed and quadratic contributions have total degree at least three. Thus the single remaining equation after the range coordinates have been eliminated is
$$
 su/30+O\big((|s|+|u|)^3\big)=0 .
$$
For clarity, put $u=sv$. Divide this equation by $s^2$; its analytic extension has value $v/30$ at $s=0$. The implicit function theorem now gives a real analytic $v(s)$ with $v(0)=0$ solving the equation. At every sufficiently small $s\ne0$ the derivative with respect to $u$ of the reduced scalar is $s/30+O(s^2)\ne0$. The first fifteen amplitudes together with $u$ therefore give an invertible sixteen-variable derivative of the low matrix after holding this nonzero $s$ fixed. At a zero of the Schur matrix, its derivative between the eliminated graph lifts is precisely the variation between true left and right kernel vectors: differentiating either lift gives a term annihilated by the opposite kernel. Changing to orthonormal quaternionic kernel frames multiplies by invertible fixed matrices, preserving rank. Norm continuity retains the positive ninth gap. The chosen fifteen range controls may all be taken spatially constant by the first-variation calculation. Irreducibility persists, for example by continuity of three linearly independent curvature values at a fixed point for these smooth finite-parameter fields.

### Physical terminal detection

At the axial center each normalized individual null wave has unit pointwise norm and temporal derivative of pointwise norm at most $3\pi$. In the physical tree of each cell, excursions in each coordinate cost at most its side length $1/32$ times the adjoint action norm. Transport and plane-wave variation relative to the normalized root sample cost at most
$$
 \frac{3\pi+2a+4\pi}{32}
   =\frac{(7+\sqrt6)\pi}{32}<1 .
$$
For each individual Fourier line use the disjoint cells and normalized tree weights as in [the single-quartet proof](nonabelian_constant_quartet_seed.md). To obtain the lower bound for the entire kernel observe that the tree map at this constant field intertwines translations by whole cells, also across the thermal seam. The four temporal characters $p=-3,-1,1,3$ remain distinct on the 32-cell grid. Their terminal images are therefore mutually orthogonal. The two chiralities remain orthogonal since the tree acts only on position and color. This proves the common lower singular bound $1-(7+\sqrt6)\pi/32$ for the continuum modes sampled on every fine grid $N=32b$. The claim also holds in the limiting tree averages where used, by passing to the lower limit.

The deformed kernels can be chosen uniformly close in sup norm to the original waves. Indeed the graph solutions and their adjoints for the spatially constant perturbations remain in the spatially constant sector by commutation with translations. On this sector the Weyl equation is a linear ordinary differential equation in time, with bounded coefficients and leading temporal derivative the identity (up to the fixed chiral sign for the adjoint). Its equation for the difference of two solutions, together with graph-norm convergence in $L^2$, gives convergence in $H^1$ and hence uniform convergence on the time circle. Orthonormalization changes only a fixed Gram matrix. The true parallel transports along each tree path also vary uniformly by at most its bounded physical length times the sup norm of the potential change. For sufficiently small fixed nonzero $s$ the terminal detection bound thus remains strictly positive uniformly over the fine grids. The [true-link transfer and joint orbit law](double_quartet_orbit_probability.md) then apply to this transverse continuum background.

This gives an actual regular simultaneous zero for the rectangular two-quartet calculation. Its unrestricted weight relative to other gauge fields still affects the original C14 comparison.

Signed by OpenAI Codex, coordinating investigator.
