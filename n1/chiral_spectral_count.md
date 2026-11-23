# Low eigenvalues of the reconstructed chiral Dirac square

Let $N$ be the period in lattice cells, $V=N^4$, and $K=\not D^\dagger\not D$ the squared adjoint Dirac operator on Craig's reconstructed connection $\nabla^0$. The periodic spin structure and the orientation are those of the [chiral pair](chiral_pair.md). For $b\ge0$ let $n_+(b)$ count the singular values $s\le b$ on positive chirality, with their complex multiplicities, including zero. They are the square roots of the eigenvalues of $K$ on the image of $P_+=(1+\gamma_5)/2$. Write $F^-$ for the anti-self-dual part of the curvature of $\nabla^0$ in the project's Pauli norm. On every sufficiently fundamental-admissible field,

$$
n_+(b)\le C\bigl(1+Vb^4+\|F^-\|_2^2\bigr),
\qquad \|F^-\|_2^2\le C S_g .
$$

The constants are independent of $N$, the charge, and the links. In charge zero and charge one at fixed positive $g^2\log N$, the mean count is bounded by $C(1+Vb^4+V/\log N)$, uniformly in the lattice mass from zero to one. The constant may depend on $g^2\log N$. At mass zero and charge one use the scalar-mass saturated measure of the [sector matching proof](sector_mass_matching.md).

## 1. Heat kernel estimate on the torus

The spin curvature formula on positive chirality gives $K=(\nabla^0)^\dagger\nabla^0+E_+$, where $\|E_+(x)\|\le C|F^-(x)|$. Indeed $\gamma^{12}\gamma_5=-\gamma^{34}$ and its oriented permutations kill the self-dual part on this spin space. To control $\|F^-\|_2^2$, use a fixed cell tree gauge. In that gauge every link log is bounded by the sum of a fixed number of neighboring plaquette deviations. The unshifted curvature vanishes on identity links and has bounded first link derivatives there and on this local chart. Squaring the cell estimate and summing with bounded overlap gives $\|F\|_2^2\le C S_g$. [Spin curvature](self_dual_spectrum.md) · [Cell estimates and coercivity](plaquette_coercivity.md)

Use $T=(\nabla^0)^\dagger\nabla^0+N^{-2}$ on the positive spin space. Its diagonal heat kernel has trace at most
$$
6e^{-t/N^2}(4\pi t)^{-2}
\sum_{\substack{j\in\mathbb Z^4\\\text{period vectors}}}
 e^{-N^2|j|^2/(4t)}
\le C t^{-2},\qquad t>0 .
$$
There are six complex spin-color components. Unitary parallel transport bounds the covariant heat kernel by the scalar one. In one dimension the Gaussian sum is bounded by $1+2\sqrt{\pi t}/N$ by integrating the decreasing positive tail. The factor $e^{-t/N^2}(1+2\sqrt{\pi t}/N)^4$ is bounded on all positive times. The shift is essential at times comparable to $N^2$ and larger.

## 2. Counting the spectrum

Set $W(x)=\|E_+(x)\|+b^2+2N^{-2}$. On the spectral subspace for $K\le b^2$ one has $\langle (T-W)f,f\rangle\le-N^{-2}\|f\|^2$. Its dimension is at most the number of eigenvalues above one of $W^{1/2}T^{-1}W^{1/2}$. Indeed the map $f\mapsto T^{1/2}f$ identifies a negative form subspace for $T-W$ with a subspace on which $T^{-1/2}WT^{-1/2}$ has Rayleigh quotient above one. The positive spectra of the two factorizations agree by polar decomposition.

Factor the last counting problem by $Af(t)=e^{-tT/2}W^{1/2}f$ in $L^2(\mathrm dt\,\mathrm d^4x)$, so that $A^\dagger A=W^{1/2}T^{-1}W^{1/2}$. Split $A$ by multiplying its **input** inside the heat operator by $\mathbf1_{tW\le1/4}$ and $\mathbf1_{tW>1/4}$, respectively. By contraction the squared norm of the first map applied to $f$ is bounded by
$$
\int |f(x)|^2 W(x)
 \int_0^{1/(4W(x))}\mathrm dt\,\mathrm d^4x=\tfrac14\|f\|^2 .
$$
The squared Hilbert–Schmidt norm of the second map, denoted by $A_>$, satisfies
$$
\|A_>\|_{\rm HS}^2
 =\int W(x)\int_{1/(4W(x))}^\infty
           \operatorname{tr} e^{-tT}(x,x)\,\mathrm dt\,\mathrm d^4x
 \le 4C\int W(x)^2\,\mathrm d^4x .
$$
On any subspace where $A$ increases every nonzero norm, $A_>$ increases it by at least a factor $1/2$. Thus the dimension is at most $4\|A_>\|_{\rm HS}^2$. Using $V N^{-4}=1$ proves the first inequality. This is the heat-kernel proof of the Cwikel–Lieb–Rozenblum bound specialized to this torus.

For $0<b\le1$ the estimate also gives
$$
\sum_{\substack{s\ge b\\\text{positive-chirality singular values}}}
      \frac{e^{-s^2}}{s^2}
 \le C\left[V+\frac{1+\|F^-\|_2^2}{b^2}\right].
$$
For $s\ge1$ use the [heat trace at time one](fermion_refinement.md). For $b\le s<1$ use $s^{-2}=1+\int_s^1 2r^{-3}\,\mathrm dr$. The count gives a contribution at most $n_+(1)+2\int_b^1 r^{-3}n_+(r)\,\mathrm dr$. Its volume term is bounded by $CV$ since $\int_b^1 r\,\mathrm dr=(1-b^2)/2$. Taking the expectation uses only the uniform gauge-action estimate in §2 of the [mass matching proof](sector_mass_matching.md).
