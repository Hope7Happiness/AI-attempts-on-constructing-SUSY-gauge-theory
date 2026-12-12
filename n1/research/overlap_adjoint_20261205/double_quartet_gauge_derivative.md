# The real gauge derivative at the axial double quartet has rank fifteen

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex `thermal_scope`, independent derivation. Input main `69a039692849ee3c5f27804495945c37a4eae471`. Use the unit thermal torus and the basis of the [constant quartet calculation](nonabelian_constant_quartet_seed.md), now with $2a^2=3\pi^2$, $a>0$, and $t=4\pi$. The two positive temporal frequencies are $p\pi$, $p=1,3$. The [full Fourier calculation](double_quartet_thermal_construction.md) identifies the complementary spectral gap.

Write $e_-=(e_1-i e_2)/\sqrt2$, $e_0=e_3$ in the real adjoint frame. Use the unnormalized adjoint-null and right-null spin-color vectors at frequency $p\pi$,
$$
u_p=|\uparrow,-1\rangle-i r_p|\downarrow,0\rangle,\qquad
w_p=|\uparrow,-1\rangle+i r_p|\downarrow,0\rangle,\qquad
r_p=\sqrt3/p.
$$
The time dependence of both vectors is $e^{ip\pi x_4}$. Their other paired columns are obtained by the original spin antiunitary, the matrix $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ times complex conjugation in the real adjoint frame. Denote this operation by $\mathcal J$. For fixed $(p,q)\in\{1,3\}^2$ the two complex entries $A_{pq}=\langle u_p,\delta D^+w_q\rangle$ and $B_{pq}=\langle u_p,\delta D^+\mathcal J w_q\rangle$ specify one quaternion. These inner products include the full torus integral.

For gauge component $(\mu,i)$ the Weyl variation matrix is $-\sigma_\mu J_i$ if $1\le\mu\le3$, and $iJ_i$ if $\mu=4$, with $J_i=[\sigma_i/2,\cdot]$ in color. Only the spatial average of each variation occurs. Its time Fourier coefficient at $(p-q)\pi$ enters $A_{pq}$, and the one at $(p+q)\pi$ enters $B_{pq}$. For positive frequency $f\pi$ let the real and imaginary control coordinates be defined by the actual real potential $2x\cos(f\pi x_4)-2y\sin(f\pi x_4)$; its positive Fourier coefficient is $x+iy$ and its negative one is $x-iy$. At frequency zero the real control is the constant itself.

For reproducibility the following are the matrix elements before multiplication by that Fourier coefficient. The spatially uniform gauge components are ordered by $(\mu,i)$; an entry omitted in a row is zero. At zero frequency,
$$
A_{pp}=-i\sqrt2 r_p(\delta A_1^1+\delta A_2^2)
           +\delta A_3^3-i\delta A_4^3 .
$$
At the signed frequency appropriate to each letter, the other entries are
$$
\begin{aligned}
A_{13}&=-\tfrac{2i\sqrt6}{3}(\delta A_1^1+\delta A_2^2)
 -\tfrac{\sqrt6}{3}(\delta A_1^2-\delta A_2^1)+\delta A_3^3-i\delta A_4^3,\\
A_{31}&=-\tfrac{2i\sqrt6}{3}(\delta A_1^1+\delta A_2^2)
 +\tfrac{\sqrt6}{3}(\delta A_1^2-\delta A_2^1)+\delta A_3^3-i\delta A_4^3,\\
B_{pp}&=\sqrt2 r_p(i\delta A_3^1-\delta A_3^2),\\
B_{13}&=\tfrac{2\sqrt6}{3}(i\delta A_3^1-\delta A_3^2)
 -\tfrac{\sqrt6}{3}(\delta A_4^1+i\delta A_4^2),\\
B_{31}&=\tfrac{2\sqrt6}{3}(i\delta A_3^1-\delta A_3^2)
 +\tfrac{\sqrt6}{3}(\delta A_4^1+i\delta A_4^2).
\end{aligned}
$$
For example $A_{13}$ uses the **negative** Fourier coefficient at $-2\pi$, while $A_{31}$ uses the positive one at $2\pi$. The signs of their imaginary control columns are consequently opposite.

The table gives one nonzero real minor for each frequency. List real and imaginary rows consecutively for each displayed complex component except for the explicit three real rows at frequency zero. Input pairs denote $(\mu,i)$ and specify the real control except where the imaginary control is indicated.

| $f$ | Selected real output rows | Selected input components in order | Determinant |
|---:|---|---|---:|
| $0$ | $\operatorname{Re}A_{11},\operatorname{Im}A_{11},\operatorname{Im}A_{33}$ | $(1,1),(3,3),(4,3)$ | $-2\sqrt6/3$ |
| $2$ | $B_{11},A_{13},A_{31}$ | $(1,1),(1,2),(3,1),(3,2),(3,3),(3,3)_{\rm imag}$ | $-32$ |
| $4$ | $B_{13},B_{31}$ | $(3,1),(3,2),(4,1),(4,2)$ | $64/9$ |
| $6$ | $B_{33}$ | $(3,1),(3,2)$ | $2/3$ |

At frequency zero $\operatorname{Re}(A_{11}-A_{33})=0$ for every real perturbation. The other three groups have precisely $6,4,2$ real rows. Distinct frequency groups admit independent real variations, and all other Fourier components vanish in every entry. Hence the full real rank for *all* smooth gauge perturbations is exactly $3+6+4+2=15$. In normalized kernel frames the missing equation is $(1+r_1^2)\operatorname{Re}A_{11}^{\rm norm}-(1+r_3^2)\operatorname{Re}A_{33}^{\rm norm}=0$. The fifteen explicit controls in the table form coordinates on the derivative image.

[Exact rank and spatial Hessian replay](check_double_quartet_variation.py)

Signed by OpenAI Codex, investigator `thermal_scope`.
