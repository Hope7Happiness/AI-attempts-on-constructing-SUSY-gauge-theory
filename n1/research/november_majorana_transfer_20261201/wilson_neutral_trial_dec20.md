# A Wilson trial attaining the singlet Coulomb energy in one step

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4008e2068201d30fe33081231cfbe5103265a7d8**.

Use the fixed slots, real unit singlet $v$, root $o$, tensor $R$ and
path multiplication $P$ of [singlet insertion §1](wilson_neutral_coulomb_dec20.md)
at **55c7b0a72ef51b854e292009211c8fd292659461**, with empty input.
Write $H$ for its Coulomb operator on the slots. Use the original
$N^4$ signed law with $h=1/\beta$, $\beta/\log N$ in a compact positive
interval, $m\in J\Subset(-1,\infty)$ real, periodic links and spatial
spin, antiperiodic time spin, negative Majorana exponent and charge
divisor. All thermal norms and $w_j$ use the physical trace $Z_1$.
For spatial entries and transfer ratios as in
[real multiplication §1](wilson_neutral_square_dec20.md) we construct
equivariant real column multiplications $A$ into $R$ satisfying
$$
 \boxed{\begin{aligned}
   \|A-P\|_{1,s}^2&\le C h,\qquad \|A\|\le C h^{-3/500},\\
   \sum_{i,j\ {\rm states}}w_j(1-r)|A_{ij}|^2
                 &=h\langle v,Hv\rangle+O(h^{1+3/500}),\\
   \sum_{i,j\ {\rm states}}w_j(1-r)^2|A_{ij}|^2/r
                 &\le C h^{1+3/500}.
 \end{aligned}}                                                     \tag{1}
$$
The path on each leg may revisit sites or bonds.

## 1. One added elementary loop per term

Let $C$ inside operator expressions denote spatial curl in the
positive-bond and oriented face counting metrics on $\mathbb Z^3$.
For each slot at $x$ take the fixed flow $a_x$ from $x$ to $o$
given by the reversed outgoing leg, with repetitions counted.
Use $n=\lfloor\beta^{1/250}\rfloor$ and put
$$
 \begin{aligned}
   a_{x,n}&=(1-C^\dagger C/12)^n a_x=a_x-C^\dagger c_x,\\
   c_x&=\tfrac1{12}\sum_{\substack{0\le j<n\\\rm geometric\ series}}
                   (1-CC^\dagger/12)^j C a_x .
 \end{aligned}                                                       \tag{2}
$$
The supports fit a box of side $O(n)$, embedded without wrapping
in the spatial torus. In Fourier space set
$u=\sum_{i\ {\rm spatial\ axes}}|e^{{\rm i}q_i}-1|^2$.
On transverse vectors $C^\dagger C$ acts by $u$, on longitudinal
vectors by zero. Thus
$$
 \|a_{x,n}\|_2+\|c_x\|_2\le C_1,\qquad
 \|a_{x,n}\|_1+\|c_x\|_1\le C_1 n^{3/2}.
$$
Indeed the Fourier transform of $a_x$ is bounded, that of $c_x$
is bounded by $C_1/\sqrt u$ by the geometric sum, and $1/u$ is
integrable in three dimensions. Use Parseval and support size.
The squared norm of the transverse part of $a_{x,n}$ is bounded by
$$
 C_1\int_{[-\pi,\pi]^3}e^{-nu/6}\,\frac{d^3q}{(2\pi)^3}
                                    \le C_2 n^{-3/2}.               \tag{3}
$$
This uses $u\ge4|q|^2/\pi^2$. On the periodic grid with $N$ sites
per axis the same estimate holds, projecting out the curl kernel.
Indeed in each axis the normalized Gaussian sum is at most
$C_1(n^{-1/2}+N^{-1})$ by monotone comparison with its integral.
The polynomial (2) has the same coefficients there by finite range.

For each face $f$ choose a coordinate path of length $O(n)$ from
$o$ to its base. Modify the leg from $x$ to $o$ by continuing out
on this path, around the positive boundary of $f$, then back to $o$.
Use the adjoint transport on the outgoing leg, leaving every other
leg fixed. Call the resulting column $P_{x,f}$. Choose the boundary
orientation with signed flow $C^\dagger\mathbf1_f$ where
$\mathbf1_f$ is the unit face vector. Set
$$
          A=P-\sum_{\substack{x,f\\\rm slots,\ faces}}
                       c_x(f)(P_{x,f}-P).                           \tag{4}
$$
Every term is real in the fixed frame of singlet insertion §1,
is equivariant, and has operator norm one before taking differences.
The coefficient budget $M$ and length $L$ in
[growing products (1)–(3)](wilson_neutral_products_dec20.md)
at **45c9bf7f38ad96c30a59ab709d1bf9f867504f54** can thus be
taken as $C_1 n^{3/2}, C_1 n$. This proves the supremum bound.
At identity the derivative of (4) is exactly
$$
       -{\rm i}\sum_{x\ {\rm slots}} a_{x,n}(e) J_x^i v              \tag{5}
$$
on bond $e$ in generator direction $i$. The detour and return
cancel at first order. No product of growing independent sums
over the legs is used.

## 2. Distance to the original path on the spatial cut

Use the rotated face and momentum rows and the Gram matrix of
growing products (3). Write $R_0=\lfloor\beta^{1/4}\rfloor$ for
the lower box length in its translated partition. The fraction of
translations cutting the entire support box into different cells
is at most $C_1n/R_0$. On these translations treat all rows directly
by their bounded norms. For the other translations work in the
tree frame at the common cell root. The following estimates also
apply to a product placed to the left of one scaled derivative
$d_\nu$ or $p_\nu$ in the reading $\mathcal I$ of growing products §2.

* An edge in this frame is a product of at most $C_1 R_0$ conjugated
  faces or their inverses. Commute its unit step across the later
  coordinate runs of the tree. Replacing the edge by identity in
  a fixed spin costs at most $C_1 R_0\sqrt h$ in norm. Indeed each
  chord has this bound with $R_0$ omitted by
  [mixed moments (2)](../joint65_20261211/wilson_mixed_moments_dec12.md)
  and [all periods §2](../joint65_20261211/wilson_all_periods_dec12.md).
  The bound still holds next to one scaled face $x_f$, by adding
  that face to the fixed moment list. Unitary factors in these
  estimates act on colors and commute with the Fock weight.
* For one elementary loop the linear term in its spin matrix minus
  identity is $\pm 2{\rm i}\sqrt h\, x_f\cdot J_x$, with the
  sign fixed by the orientation and use of the inverse. Use the
  rotated $x_f$ in the tree frame. The remainder is bounded by a
  constant times the face deficit, hence costs $O(h)$ in norm.
  This follows by expanding the fixed symmetric power of
  $q_{0,f}1-{\rm i}\sqrt h\,x_f\cdot\boldsymbol\sigma$,
  using $1-q_{0,f}=E_f$ and $h|x_f|^2\le2E_f$.

In $P_{x,f}-P$ keep the loop difference, then replace its
surrounding transports by identity. The cost per difference
besides the linear term is $O(h(1+nR_0))$ on a common cell.
Frames on the output slots are a common unitary for all terms,
and the singlet is unchanged by the rotation at $o$.
Thus in the norm averaged in square over translations the linear
terms divided by $\sqrt h$ have squared norm bounded by
$$
 C_1\sum_{x\ {\rm slots}}\|c_x\|_2^2+C_2 h^{1/50} M^2
                                                                    \tag{6}
$$
by the first block of growing products (3), whose main operator
has norm at most one. Indeed a restriction to common cells can
only decrease this square. On the other translations the squared
norm of the actual difference divided by $h$ costs at most
$C_1 M^2 n/R_0$ after averaging, by the single-loop chord bound.
The common-cell remainder divided by $\sqrt h$ costs at most
$C_1 M\sqrt h(1+nR_0)$ in norm. These bounds and (6) prove
$\|A-P\|_{1,s}^2\le C_1 h$.

## 3. Energy and the derivative square

Keep $U,X,X_p$ of growing products for (4). For each generator
direction, rotate its frame at the start of its bond as well as
the output slots. Then $D_\nu A$ is an ordered sum with one
generator hit. Replace the remaining matrices by identity as
in §2. This gives (5) in the common frame. For $X_p$ multiply
by the corresponding rotated momentum, with rotation on its left.
All these frame changes are made **after** differentiations, so
there is no derivative on the frame. For $U$ use the direct sum
over directions with its Euclidean squared norm.

For either vector calculation the sum of the absolute coefficients
of the differentiated words is $O(ML)$ counting each occurrence
and each of three generators. The common-cell norm error is at
most $C_1 ML n R_0\sqrt h$ by §2. On the exceptional fraction use
$C_1 ML$ for both original and comparison vectors. Therefore the
error in the two **squared** readings after averaging is at most
$$
       C_1 M^2 L^2(n R_0\sqrt h+n/R_0).                             \tag{7}
$$
Here the comparison vector for $X_p$ on exceptional translations
is the same deterministic coefficient (5) applied to all rotated
$p$ rows regardless of cell, and it has the stated crude bound
by the sum of coefficients. The comparison square for $U$ is
independent of translation. It is the bond-counting contraction
of (5) with itself. By (3) on the infinite lattice this gives
$$
 2\langle U\rangle_{1,s}
    =\langle v,Hv\rangle+
       O(n^{-3/2}+M^2 L^2(n R_0\sqrt h+n/R_0)).
                                                                    \tag{8}
$$
Indeed longitudinal and transverse projections are orthogonal.
The longitudinal contraction gives the root-subtracted Green
function of singlet insertion §1. All root terms cancel.

For $X_p$ the second diagonal block in growing products (3)
has main operator of norm at most one and vanishes on the
longitudinal part. Use (3) above on the periodic grid for its
quadratic form. By (5) and (2) the sum of
absolute coefficients in the deterministic comparison vector is
at most $C_1 n^{3/2}$. Its entrywise covariance error therefore
costs at most $C_1 n^3 h^{1/50}$. Consequently
$$
 \mathcal I(X_p)\le C_1\left[
   n^{-3/2}+ M^2 L^2(n R_0\sqrt h+n/R_0)+n^3 h^{1/50}\right].
$$
With the chosen $n$ the three errors satisfy
$$
 n^{-3/2}=O(h^{3/500}),\qquad
 n^6 h^{1/4}=O(h^{113/500}),\qquad
 n^3 h^{1/50}=O(h^{1/125}).
$$
By growing products (2) this proves $\|X\|_{1,k}^2=O(h^{3/500})$
since $M^2L^3\sqrt h(1+\log\beta)^2=O(h^{3/500})$.
Growing products (1) therefore gives
$\|W(A)-V(A)\|_{1,k}^2\le C_1 h^{1+3/500}$.
Use the exact first equality of real multiplication (1)
with the commutator estimate of growing products (1) and (8).
This proves both remaining claims of (1).

[Exact checks](check_wilson_neutral_trial_dec20.py) test the
local curl algorithm, signed detours with repeated edges,
zero modes, transverse contraction and the powers in all errors.
These are one-step estimates in the actual neutral trace.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
