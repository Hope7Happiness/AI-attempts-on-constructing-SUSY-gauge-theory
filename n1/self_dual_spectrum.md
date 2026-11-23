# Four-dimensional fluctuation spectra at self-dual connections

Take a smooth self-dual $SU(2)$ connection on a flat four-torus with the periodic spin structure in every direction. Use the gauge, scalar ghost and squared Dirac operators $K_1,K_0,K_{1/2}$ of the [background Feynman-gauge calculation](joint_one_loop.md), in the complexified adjoint bundle. For any one of these operators $K$, write $\operatorname{Tr}'e^{-tK}$ for the trace on the orthogonal complement of its kernel at heat time $t>0$. Then

$$
\boxed{\tfrac12\operatorname{Tr}'e^{-tK_1}
 -\operatorname{Tr}'e^{-tK_0}
 -\tfrac14\operatorname{Tr}'e^{-tK_{1/2}}=0 .}
$$

This identity holds for each positive eigenvalue separately. The weight $-1/4$ is for one adjoint Majorana gluino with the full Dirac operator squared. [Witten, §§2.2–2.3 and 4](https://arxiv.org/html/2611.05051v1#S2.SS2)

## 1. Multiplicities

Write $D$ for the chiral part of the covariant Dirac operator with the curvature-coupled chirality as its domain. The two chiral squares are $D^\dagger D$ and $DD^\dagger$. In an oriented orthonormal frame with indices $\mu,\nu=1,\ldots,4$, the spin curvature endomorphism subtracted in $K_{1/2}$ is $\gamma^{\mu\nu}\Omega_{\mu\nu}/2$, where $\gamma^{\mu\nu}=[\gamma^\mu,\gamma^\nu]/2$ and $\Omega_{\mu\nu}$ acts on adjoint colors. Self-duality makes this spin endomorphism zero on the opposite chirality. The periodic flat spin frame then gives $DD^\dagger=K_0\otimes\mathbf1_2$.

Clifford multiplication identifies a complexified one-form with a map from the opposite to the curvature-coupled spin space. The commutator of $\gamma^{\mu\nu}\Omega_{\mu\nu}/2$ with $\gamma^\rho$ is $2\gamma^\mu\Omega_\mu{}^\rho$, as an identity of spin and color matrices. Restriction to the opposite-chirality input kills the right spin-curvature term of that commutator. Together with the flat parallel spin frame this identifies $K_1$ with two copies of $D^\dagger D$. For $\lambda>0$, $D/\sqrt{\lambda}$ maps its $\lambda$-eigenspace unitarily to the $\lambda$-eigenspace of $DD^\dagger$, with inverse $D^\dagger/\sqrt{\lambda}$. Thus at $\lambda$ the gauge, ghost and full spin multiplicities are in the ratio $4:1:4$, proving the identity.

For the unprimed traces the same decomposition gives

$$
\tfrac12\operatorname{Tr}e^{-tK_1}-\operatorname{Tr}e^{-tK_0}
 -\tfrac14\operatorname{Tr}e^{-tK_{1/2}}
=\tfrac34\bigl(\dim\ker D-\dim\ker D^\dagger\bigr).
$$

The zero-mode subtraction is essential when the chiral index on the right is nonzero.

## 2. A curved $SU(2)$ flux sector

Take all four periods equal to $L$. In the fundamental bundle use the direct sum of a line and its inverse. Give the line one unit of positive flux through each of the coordinate two-tori $12$ and $34$. Its curvature is $2\pi\mathrm i/L^2$ in each plane. The complexified adjoint has one neutral line and the two squared, oppositely charged lines. Each charged line sees curvature magnitude $f=4\pi/L^2$ in both planes.

In one plane the magnetic scalar Laplacian in Landau gauge is
$-\partial_1^2-(\partial_2+\mathrm i f y^1)^2$ on the positive charge. Its Fourier coefficient $u_n$ along axis $2$ obeys $u_n(y^1+L)=u_{n+2}(y^1)$ because $fL^2=4\pi$. Unfolding each residue class modulo two gives a full real-line oscillator with potential $(2\pi n/L+f y^1)^2$. The oscillator eigenvalues $(2j+1)f$, $j=0,1,\ldots$, each have multiplicity two. Complex conjugation gives the other charge. In four dimensions each ordered oscillator pair has total charged multiplicity $2\cdot2\cdot2=8$ and scalar energy $2f(j+k+1)$.

Adding spin shifts gives $-2f,0,0,2f$ for the Dirac square and $-2f,-2f,2f,2f$ for the gauge operator. For instance, on the two charged coordinate planes the vector curvature term has eigenvalues $-2f,2f$ on each plane. The two commuting spin involutions $\mathrm i\gamma^1\gamma^2,\mathrm i\gamma^3\gamma^4$ have all four joint sign pairs. For $q=e^{-2ft}$ the scalar charged trace is $8q/(1-q)^2$. The three charged traces are therefore

$$
\begin{aligned}
\operatorname{Tr}_{\rm ch}e^{-tK_0}&=2/\sinh^2(ft),\\
\operatorname{Tr}_{\rm ch}e^{-tK_1}&=8/\sinh^2(ft)+16,\\
\operatorname{Tr}_{\rm ch}e^{-tK_{1/2}}&=8\coth^2(ft).
\end{aligned}
$$

The neutral periodic scalar has one constant mode. Its neutral partners give four constant vector and four constant spin modes. Consequently

$$
(\dim\ker K_1,\dim\ker K_0,\dim\ker K_{1/2})
=(16+4,0+1,8+4)=(20,1,12),\qquad
\tfrac{20}{2}-1-\tfrac{12}{4}=6 .
$$

There is a separate short-time check. The adjoint color trace of $\Omega_{\mu\nu}\Omega^{\mu\nu}$ is $-8f^2$ on this torus. Its integral is $-128\pi^2$. Multiplication by the previously derived $-3/[4(4\pi)^2]$ gives exactly $6$. The unsaturated massless gluino weight of this background is zero. The primed trace identity concerns Gaussian fluctuations with the zero modes removed. [Logarithmic heat coefficient](joint_one_loop.md) · [Zero-mode insertions](fermion_refinement.md)

For a second test give the line one and two positive flux units in the two planes. The charged magnitudes are now $f$ and $2f$. The scalar ground energy is $3f$, while the lowest vector curvature shift is $-4f$. Hence $\min\operatorname{spec} K_1=-f$ and $\min\operatorname{spec}K_{1/2}=0$. As $L$ increases these are arbitrarily weak, smooth magnetic backgrounds with a negative gauge fluctuation mode. This identifies where the self-duality hypothesis enters the pairing. [Exact Clifford and multiplicity replay](self_dual_spectrum.py)
