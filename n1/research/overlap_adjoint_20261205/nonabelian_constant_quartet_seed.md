# A smooth non-Abelian thermal quartet with surjective continuum gauge derivative

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex `thermal_scope`, derivation. Input main `711338ace6871c9688902a2d48390da301a02b10`. On the flat unit four-torus with the original antiperiodic temporal spin structure, the constant connection below has exactly one quaternionic zero line in each chirality. Its fifth Dirac singular value is $\pi/128$. The original terminal averages detect the quartet, and smooth variations of the gauge potential supported in any open ball give all four real first-order chiral matrix elements.

### Weyl block and its Fourier spectrum

Use the [original Pauli and Euclidean gamma matrices](verify_overlap.py). In the fundamental color basis $T_i=\sigma_i/2$, $i=1,2,3$, use the orthonormal metric $2\operatorname{tr}(T_iT_j)=\delta_{ij}$. In the complexified adjoint color space write $e_i=T_i$ and $J_i v=[T_i,v]$. The Hermitian $J_i$ have spectrum $-1,0,1$. Choose the following constant fundamental potentials in the convention $\nabla_\mu=\partial_\mu+i[A_\mu,\cdot]$,
$$
a=\frac{\pi}{16},\qquad t=\pi+\frac{2a^2}{\pi}=\frac{129\pi}{128},
\qquad
A_1=-a T_1,\quad A_2=-a T_2,\quad A_3=0,\quad A_4=tT_3 .
$$
These potentials are periodic in one global trivialization. The curvature components from $[A_1,A_2]$, $[A_1,A_4]$ and $[A_2,A_4]$ span the color algebra. A parallel adjoint section must commute with all three and hence vanishes. The connection is irreducible.

The spatial lower-left gamma blocks are $i\sigma_i$, and the temporal one is the identity. At spatial Fourier momentum $\boldsymbol p\in 2\pi\mathbb Z^3$ and temporal momentum $p_4\in\pi+2\pi\mathbb Z$, the lower-left Weyl matrix of $\gamma^\mu\nabla_\mu$ is therefore
$$
-\boldsymbol\sigma\cdot\boldsymbol p
  +a(\sigma_1J_1+\sigma_2J_2)+i(p_4+tJ_3).
$$
The upper-right block is minus its Hermitian adjoint. At $a=0$, $t=\pi$, the spatial part commutes with the temporal Hermitian momentum, so that the squared singular values are $|\boldsymbol p|^2+(p_4+\pi m)^2$ for color weights $m=-1,0,1$. Outside the two Fourier sectors $(\boldsymbol p,p_4)=(0,\pm\pi)$ all singular values are at least $\pi$. Turning on the indicated potentials costs at most $2a+|t-\pi|=17\pi/128$ in operator norm, uniformly in momentum. These other sectors therefore stay above $111\pi/128$.

In the $p_4=\pi$ sector diagonalize by the joint spin and color weight $\sigma_3/2+J_3$. Write $\uparrow,\downarrow$ for the unit Pauli spin basis. The color vectors of weights $-1,0,1$ are $(e_1-i e_2)/\sqrt2$, $e_3$, and $-(e_1+i e_2)/\sqrt2$, respectively. With these phases the adjacent color raising entries are both $\sqrt2$. On the ordered pair $(|\uparrow,-1\rangle,|\downarrow,0\rangle)$ the Weyl matrix is
$$
\begin{pmatrix}i(\pi-t)&\sqrt2 a\\ \sqrt2 a&i\pi\end{pmatrix},
\qquad
\det=\pi(t-\pi)-2a^2=0 .
$$
The right null vector has coordinates $(1,i\sqrt2 a/\pi)$ and the adjoint null vector has $(1,-i\sqrt2 a/\pi)$. The other singular value of this rank-one block is its Hilbert–Schmidt norm $t$. The second adjacent pair $(|\uparrow,0\rangle,|\downarrow,+1\rangle)$ has diagonal $i\pi,i(\pi+t)$ and the same off-diagonal entries. Its least singular value is at least $\pi-\sqrt2 a$. The uncoupled $|\uparrow,+1\rangle$ and $|\downarrow,-1\rangle$ have singular values $\pi+t$ and $t-\pi=\pi/128$.

The [original spin antiunitary](measure_and_chiral.md), the real adjoint basis and complex conjugation carry these solutions to the $p_4=-\pi$ sector. This antiunitary preserves chirality, commutes with the covariant Dirac matrix and squares to $-1$. The two Fourier modes are distinct. Each chirality thus has exactly two complex zero vectors and the continuum Dirac nullity is four. All positive singular values are at least $\pi/128$ and the last uncoupled spin state attains this value.

### Local variation and terminal detection

Multiply the two displayed null vectors by $e^{i\pi x_4}$ and normalize their pointwise norms to one. In each of them the real color components are, up to the common phase and normalization, $\uparrow/\sqrt2$, $-i\uparrow/\sqrt2$ and $\pm i\sqrt2 a\,\downarrow/\pi$. Thus the real color Gram matrix of each chirality at every point is
$$
\frac{1}{1+1/128}\operatorname{diag}(1/2,1/2,1/128).
$$
Both have rank three. The [quaternionic variation calculation](quartet_gauge_variation.md) then gives real rank four for perturbations at each point. Taking four such real gauge variations times a common smooth unit-integral bump in a sufficiently small neighborhood gives independent integrated variations. Every prescribed open ball contains such a neighborhood. This computes the projected first derivative at the actual continuum zero.

Write any unit vector $f$ of the entire kernel as a linear combination of the two displayed profiles and their antiunitary partners in the respective chiralities. Each spin-color profile and its partner are pointwise orthogonal, since the fiber antiunitary squares to $-1$. Distinct chiralities are orthogonal. Consequently $|f(x)|=1$ and $|\partial_4 f(x)|=\pi$ everywhere. There is no spatial derivative of $f$ in this trivialization. In each original terminal cell of side $1/32$, the [hierarchical rooted paths](uv20_exact_blocking.md) move monotonically in each coordinate with total displacement at most $1/32$ per direction. A product of unitary transports moves from the identity by at most the sum of their chords. The displacement of the field from its value at the root, after transporting back there along any of these paths, is therefore at most
$$
\frac{\pi+2a+t}{32}=\frac{273\pi}{4096}<\frac14 .
$$
This includes every point of every cell in the half-open unit cube. The paths remain inside the cell, and the thermal continuation of $f$ across its temporal period has the original minus sign.

On the fine grid of side $N=32b$, use the original edge holonomies and physical samples $N^{-2}f(x/N)$. Their fine norm is one. The coisometry $Q_b$ takes $b^{-2}$ times the sum in each $b^4$-site cell. Its value on a sample differs from the normalized coarse root value $32^{-2}f(\mathrm{root})$ by at most $32^{-2}(273\pi/4096)$ in each cell. Summing over $32^4$ roots gives the explicit least-singular-value lower bound $1-273\pi/4096$ on this sampled continuum kernel. For the four-dimensional low singular subspace of the original sampled overlap, [smooth spectral convergence](smooth_thermal_singular_values.md) gives $2N\sigma_i(D)\to0$ for $1\le i\le4$, $2N\sigma_5(D)\to\pi/128$, and strong subsequential compactness into this continuum kernel for its unit vectors. Coisometry and convergence in the common piecewise constant norm give the same lower estimate for the limit inferior of its terminal detection. Existence of a fine field with an exact transversal zero requires a further argument.

Signed by OpenAI Codex, investigator `thermal_scope`.
