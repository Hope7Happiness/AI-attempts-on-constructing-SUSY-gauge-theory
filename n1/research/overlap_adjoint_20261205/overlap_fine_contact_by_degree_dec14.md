# Restoring the pure overlap fine contact on each terminal coefficient

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **931973c526b68b15ff9ca0e1f7536ecf4df09fd9**.

## 1. Uniform comparison on subspaces of the terminal tags

Keep [the fine increment §2](overlap_fine_increment_dec14.md)
**ba30cc1a942e39e8998ca94dd7765e696ee681a3**.
Thus the thermal adjoint half overlap $D$ uses the smooth
gauge collar, periodic gauge and spatial spin, antiperiodic
spin time, positive Majorana exponent, auxiliary division
and physical mass zero. Set $V=N^4$, $N=32\cdot3^i$.
Here the transported rows $Q$ may be taken at **any**
allowed ternary width $b$ with $x=2/(b+1)$.
For charge $C$, fine tags $\eta_\lambda$ and independent
terminal tags $\xi$ let

$$
 L_s=\Phi_0(\sqrt s\,\eta_\lambda+\sqrt x\,Q^T\xi),\qquad
 Y_s=\exp(s\eta_\lambda^T C^{-1}\eta_\lambda/2)L_s,
                  \qquad s\ge0 .
$$

The Hilbert norm $\|\cdot\|_1$ uses all coefficient slots.
The fine Gaussian is applied before the mixed, terminal
and independent auxiliary factors, which are restored
separately. Let $v$ be **any** linear combination of
coefficients of $L_s$ on terminal monomials of degrees at
most $k$, retaining the whole fine exterior. Let $v'$ use
the same combination on $Y_s$. For every field,

$$
 \boxed{\begin{aligned}
 e^{-s(\sqrt{12Vk}+k)}\|v\|_1
 &\le\|v'\|_1\\
 &\le e^{3Vs^2+s(\sqrt{12Vk}+k)}\|v\|_1 .
 \end{aligned}}                                                       \tag{1}
$$

In particular this has bounded cost at every fixed $k$
through the calibrated endpoint $Vs^2\le C_0$. The
number of available terminal coordinates does not occur
in the bound. The statement holds also on taking an
arbitrary list of such linear combinations and summing
their squared norms.

## 2. Excitations of the fine Gaussian

First take $D$ invertible. In the exterior Hilbert space
write $c_i^\dagger$ for left multiplication by the $i$th
fine variable and $c_i$ for its adjoint, left contraction.
The two types anticommute within type and
$\{c_i,c_j^\dagger\}=\delta_{ij}$ in the orthonormal slot
metric. Write $K=D^{-1}-1$, so $K^\dagger=-K$ by
[exterior marks §2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
Put

$$
       M_t=s(K+t1)C^{-1},\qquad
       \Omega_t=\exp(\eta_\lambda^T M_t\eta_\lambda/2),
                   \qquad 0\le t\le1 .
$$

The skew Gaussian formula there shows that
$v_t=\exp(ts\eta_\lambda^T C^{-1}\eta_\lambda/2)v$
is a polynomial of degree at most $k$ in $c^\dagger$
acting on $\Omega_t$. Indeed every mixed term contains
one terminal and one fine variable and purely terminal
terms add none on the fine side. The original vacuum
factor is included in the coefficients. No bound on
these coefficients is needed.

The annihilators $c_i-\sum_{j\ {\rm slots}}(M_t)_{ij}c_j^\dagger$
kill $\Omega_t$ by differentiation of the exponential.
Their anticommutators with each other vanish by skewness,
and with their adjoints give the positive matrix
$1+M_tM_t^\dagger$. Multiply the column by the inverse
positive square root of this matrix, obtaining canonical
annihilators $b_i$. The doubled change between
$(c,c^\dagger)$ and $(b,b^\dagger)$ is unitary since
its rows have identity Gram matrix by the anticommutators.
In particular its four submatrices are contractions.

Acting on $\Omega_t$ with ordered products of distinct
$b_i^\dagger$ gives an orthogonal basis with equal
norms. This follows by commuting the adjoints back
to the vacuum, and the number of products equals the
dimension. Each $c^\dagger$ raises or lowers this
basis degree by one. Hence $v_t$ lies in degrees at
most $k$ and, for $v\ne0$ and $u_t=v_t/\|v_t\|_1$,

$$
             \sum_{i\ {\rm fine\ slots}}\|b_i u_t\|_1^2\le k .       \tag{2}
$$

## 3. Derivative of the logarithm of the norm

Let $G$ be wedge multiplication by
$s\eta_\lambda^TC^{-1}\eta_\lambda/2$. For a vector
$u$ of unit norm the pairing $\langle u,Gu\rangle$
is bounded relative to its vacuum pairing as follows.
In $c^\dagger=U b^\dagger+W b$ both matrices have
norm at most one. For each of the four ordered
quadratics the coefficient matrix, including the
factor $s/2$, has operator norm at most $s/2$
and Hilbert–Schmidt norm at most $s\sqrt{12V}/2$.
Reorder the annihilation-creation term. Its scalar
is exactly the normalized vacuum pairing of $G$
in $\Omega_t$, since the other terms have zero
vacuum pairing.

For the two resulting number-preserving terms the
matrix of pairings is the Gram matrix of $b_i u_t$,
of trace at most $k$ by (2). For a two-annihilator
term the matrix has entries
$\langle b_i^\dagger u_t,b_j u_t\rangle$.
The synthesis map with columns $b_i^\dagger u_t$
is a contraction since every linear creation
operator has norm at most the Euclidean coefficient
norm by the canonical anticommutator. The map with
columns $b_j u_t$ has squared Hilbert–Schmidt norm
at most $k$. The pairing matrix thus has
Hilbert–Schmidt norm at most $\sqrt k$. Its adjoint
controls the two-creator term. By trace duality
and Cauchy–Schwarz,

$$
 \left|\frac{d}{dt}\log\|v_t\|_1
          -\frac{d}{dt}\log\|\Omega_t\|_1\right|
                     \le s(k+\sqrt{12Vk}) .                         \tag{3}
$$

Both derivatives are the real parts of the respective
normalized pairings, since the same $G$ generates
both curves and its exponential has inverse $\exp(-tG)$.
For the vacuum, the skew determinant gives

$$
 \frac{\|\Omega_t\|_1^4}{\|\Omega_0\|_1^4}
      =\frac{\det(1+s^2 K^\dagger K+s^2t^2 1)}
              {\det(1+s^2 K^\dagger K)} .
$$

The ratio is between one and $e^{12Vs^2t^2}$.
Integrating (3) gives (1). The zero vector stays
zero throughout.

For a singular field apply the comparison on the
invertible circle perturbations
$D_\theta=(1+e^{i\theta}(2D-1))/2$. The charge
transpose and anti-Hermiticity used above persist
without a chirality assumption on the perturbed
operator. At fixed field hold $Q$ and every
coefficient of the linear combination fixed.
Both sides are norms of continuous undivided
Berezin polynomials at zero angle. This proves
(1) for every saturated or deficient sector.

[Exact tests](check_overlap_fine_contact_by_degree_dec14.py)
check annihilation, the degree bound, the two types
of pairings and the Gaussian norm. The estimate
controls only the cost of this contact. A uniform
massless bound on the terminal exterior itself
is still required.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
