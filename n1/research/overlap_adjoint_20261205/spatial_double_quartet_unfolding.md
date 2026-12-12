# A spatial gauge wave opens the sixteenth double-quartet direction

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex `thermal_scope`, independent derivation. Input main `69a039692849ee3c5f27804495945c37a4eae471`. At the [axial thermal double quartet](double_quartet_thermal_construction.md), use the [fifteen temporal gauge controls and unnormalized frames](double_quartet_gauge_derivative.md). Two additional smooth spatial controls provide exact nearby continuum double zeros with surjective real derivative of rank sixteen.

Divide the physical Weyl matrix by $\pi$ and vary the fundamental potentials in units of $\pi$ by
$$
\delta A_1^1/\pi=x\cos(2\pi x_3),\qquad
\delta A_2^1/\pi=y\sin(2\pi x_3).
$$
Every first derivative in $(x,y)$ projected to the two quaternionic kernels vanishes by the spatial average. Take the Schur complement of the full Weyl map between the orthogonal complements of its right and adjoint kernels. The complementary block from its $H^1$ domain to its $L^2$ range is invertible by the spectral gap; adding these bounded smooth potentials gives an analytic Schur map near zero by the Neumann series. Write $F$ for its entries between the fixed unnormalized adjoint and right frames, including their antiunitary partners. Its vanishing is equivalent to persistence of both quaternionic null lines.

For directions $x=\epsilon$, $y=\pm\epsilon$ compute the coefficient of $\epsilon^2$ in the missing real entry $\operatorname{Re}(F_{11}-F_{33})$. Here $F_{pp}$ means the entry from $w_p$ to $u_p$ in the notation of the derivative calculation. Only spatial modes of momentum $k\pi$ in direction $3$, $k=\pm2$, enter the quadratic Schur term, with unchanged positive temporal frequency $p\pi$. Let $W(p,k)$ be the dimensionless axial Weyl block on such a mode. Write $V_1=-\sigma_1J_1$, $V_2=-\sigma_2J_1$. For the positive sine choice the two spatial Fourier components are $V_+=(V_1-iV_2)/2$ and $V_-=(V_1+iV_2)/2=V_+^\dagger$. The coefficient in $F_{pp}$ is
$$
-u_p^\dagger\left[V_-W(p,2)^{-1}V_++V_+W(p,-2)^{-1}V_-\right]w_p.
$$
There is no direct quadratic term in the continuum covariant Weyl operator.

At either $p=1,3$, the restriction of $W(p,k)$ on $|\uparrow,-1\rangle,|\downarrow,0\rangle$ and its determinant are
$$
\begin{pmatrix}-k+i(p-4)&\sqrt3\\\sqrt3&k+ip\end{pmatrix},\qquad
\Delta(k)=-k^2-4ik,
$$
using $p(p-4)=-3$. The extreme $|\uparrow,+1\rangle$ has scalar $-k+i(p+4)$. The lowering spin matrix in $V_+$ takes $w_p$ and $u_p$ to $-|\downarrow,0\rangle/\sqrt2$. The raising matrix in $V_-$ takes them, respectively, to $\mp i r_p(|\uparrow,-1\rangle+|\uparrow,+1\rangle)/\sqrt2$. The latter two colors lie in distinct conserved weight blocks, so their off-diagonal inverse entry is zero. For positive sine put $k=2$, and for negative sine put $k=-2$. Substitution yields the same scalar formula for both choices,
$$
-\frac{-k+i(p-4)}{2\Delta(k)}
+\frac{3}{2p^2}\left(\frac{-k+ip}{\Delta(-k)}+
                       \frac{1}{k+i(p+4)}\right).
$$
The four evaluations are

| $k$ | $p=1$ | $p=3$ | Real part of the difference |
|---:|---:|---:|---:|
| $2$ | $59/290-i/116$ | $-43/1590+13i/212$ | $5314/23055$ |
| $-2$ | $-59/290-i/116$ | $43/1590+13i/212$ | $-5314/23055$ |

Now allow the fifteen temporal controls to vary as well. Project the Schur matrix onto the fifteen real rows in the rank calculation. Their derivative in those controls is invertible, so the implicit function theorem gives unique analytic control coefficients near zero as functions of $(x,y)$ making all fifteen rows vanish. These coefficients start at degree two since the spatial controls have zero projected first variations. In the remaining real equation their quadratic correction contributes zero: its linear coefficient is $\operatorname{Re}(A_{11}-A_{33})$, which vanishes identically on the entire derivative image. The table is therefore also the quadratic coefficient in the *reduced* remaining equation.

The reduced real scalar has zero gradient at the origin and its Hessian takes both signs on the real plane. In two dimensions this is a nondegenerate indefinite Hessian. By the Morse lemma the scalar's zero set consists locally of two smooth crossing arcs. At each sufficiently nearby noncentral point on these arcs its derivative is nonzero. The first fifteen equations still have an invertible fifteen-control Jacobian there. The full Schur map consequently has real rank $16$ while its value is zero. The complement remains invertible, so these smooth connections have precisely two quaternionic zero lines in each chirality. This argument concerns the continuum unit thermal torus.

[Exact Fourier-block replay](check_double_quartet_variation.py)

Signed by OpenAI Codex, investigator `thermal_scope`.
