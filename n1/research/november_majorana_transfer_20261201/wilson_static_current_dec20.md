# The electric current of a local Wilson transport depends only on its flat restriction

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. The quadratic form

Use [local maxima (1)–(5)](wilson_static_maxima_dec20.md)
and [electric reality (1)–(3)](wilson_static_reality_dec20.md)
at **4d1815c464c3e24a554197099e35768af29ea6b7**. Keep the
original Wilson thermal transfer, the same sequence, singlet
input, static cap, local tests, ratio $r$, weights $w_j$ and
center restriction for $p=2$. Write $\langle\ \rangle_k$
for the input kinetic thermal trace. For fixed local polynomial
multiplications $A,B_1$ mapping the static indices to a common
output, acting trivially on Fock space, write
$$
 \mathcal D(A,B_1)=
 \frac1h\sum_{i,j\ {\rm states}}w_j(1-r)
                     \overline{A_{ij}}(B_1)_{ij}                    \tag{1}
$$
using spatial entries, $h=1/\beta$. Include all output indices.
Unless using explicit changed static tensors we can keep the
original slots by tensor identities and take arbitrary constant
matrices on local static slots. Alternatively each rectangular
output row can be embedded in those original slots with one
fixed unit vector for the changed factors. The transfer before
projection acts trivially on all such factors. For equivariant
maps to a changed tensor the spatial image already lies in
its singlets, so either description gives (1).

Let $D_i$ act on a multiplication as a derivative of its
coefficient. Write $J_i=-\mathrm i D_i$ for the Hermitian
generator acting on a vector. For a Hermitian matrix list
$a_i$ of local coefficients let
$$
     \mathcal J(a)=\operatorname{Re}
       \sum_{i\ {\rm bond\ directions}}\langle a_i J_i\rangle_k .
$$
The list can depend on links. The following identity uses the
original product order:
$$
 \begin{aligned}
 \mathcal D(A,A)
 &= 2\sum_{i\ {\rm bond\ directions}}
                    \langle (D_i A)^\dagger D_i A\rangle_k
    -8\left\|\sum_{i\ {\rm bond\ directions}}
                     (D_i A)\sqrt h D_i\right\|_{l,k}^2\\
 &\quad +4\mathcal J\left(
       \frac{A^\dagger D_i A-(D_i A)^\dagger A}{2\mathrm i}
                       \right)+o(1).                                \tag{2}
 \end{aligned}
$$
All estimates are for fixed polynomials as the fine cutoff
increases. No inverse on a fermion zero is used.

Indeed $A$ commutes through the spatial weight, and the
entry identities of electric reality give exactly
$$
  \mathcal D(A,B_1)
     =h^{-1}\langle [V(A)-W(A)]^\dagger W(B_1)\rangle_k .
$$
Write $\mathcal C$ for the kinetic Casimir sum. Applying
local maxima (4) gives
$$
  \mathcal D(A,B_1)=
       2\langle [\mathcal C,A]^\dagger B_1\rangle_k
       -2h\langle [\mathcal C,A]^\dagger[\mathcal C,B_1]\rangle_k
       +o(1).
$$
For the first term at $B_1=A$ take the real part. On each
direction use
$[J_i^2,A]=-(D_i^2 A)-2\mathrm i(D_i A)J_i$.
Writing $Z=A^\dagger D_i A$, the real part of
$-2\mathrm i Z J_i$ in expectation equals
$2\mathcal J_i((Z-Z^\dagger)/(2\mathrm i))$
plus the real part of $D_i Z$ in expectation.
Here $\mathcal J_i$ is just the single summand. This follows
by $[J_i,Z+Z^\dagger]=-\mathrm i D_i(Z+Z^\dagger)$.
The $A^\dagger D_i^2 A$ cancels, leaving the gradient
square. The second term gives the displayed derivative
norm with factor $-8$ since the coefficient-only derivatives
are bounded and $\sqrt h D_i$ has bounded kinetic norm.
The discarded products with the second-order term of $W$
are $O(\sqrt h)$ after division, by the same bounds on
derivative words. This proves (2).

## 2. A scalar estimate with static matrices

For real local polynomials $f,g$ and a constant positive
matrix $C$ as in electric reality let
$\mathcal D_C(f,g)=\mathcal D(C^{1/2}f,C^{1/2}g)$.
The contribution of $r>1$ in (1) tends to zero, using
local maxima (2) above $t_N$ and $(t_N-1)/h\to0$
on the rest. For $r\le1$ the form is positive.
In particular every limit obeys Cauchy–Schwarz. By (2)
$$
 \begin{aligned}
 -o(1)&\le\mathcal D_C(f,f)
 \le2\|C\|\sum_{i\ {\rm bond\ directions}}\langle |D_i f|^2\rangle_k
                     +o(1),\\
 \operatorname{Im}\mathcal D_C(f,g)
                 &=4\mathcal J\big(C g D_i f\big)+o(1).             \tag{3}
 \end{aligned}
$$
In the second formula use the expansion before (2).
The undifferentiated coefficient product involving $D_i^2 f$
has real expectation. The two-derivative term has real
limit by electric reality (1) at the constant function one
with vectors $\nabla f,\nabla g$. The only remaining imaginary
part is that of $4\mathrm i\sum_{i\ {\rm bond\ directions}}\langle J_i C (D_i f)g\rangle_k$. This gives the order shown in (3).

A pure gauge in a box containing the support has links
$U_{xy}=g_xg_y^{-1}$ with arbitrary site frames. We prove
$$
 \boxed{\displaystyle
     \lim_{N\to\infty}\mathcal J(C g D_i f)=0
       \quad\text{if either } f\text{ or }g\text{ vanishes on all pure gauges}.}    \tag{4}
$$
In particular this conclusion needs no estimate of the
order of an individual unscaled electric generator on
nonflat fields.

First take $g=\sum_{i\ {\rm bond\ directions}} q_i b_i$
with real local coefficients as in electric reality.
On $r\le t_N$ use the two identities
$$
 \begin{aligned}
 (1-r)(C^{1/2}f)_{\rm spatial}/\sqrt h
    &=-4\sqrt r\,X(\nabla f)+o(1),\\
             \sqrt r\,Y(q)&=(1-r)X(q)+o(1).
 \end{aligned}
$$
The first is the $W-V$ expansion for multiplication and
the second was proved in [electric reality §1](wilson_static_reality_dec20.md).
Inserting in (1) gives
$$
   \mathcal D_C(f,g)=
     -4\langle X(\nabla f),(1-\min(r,1))X(q)\rangle+o(1).
$$
Indeed $Y(q)$ has bounded column norm, and local maxima (2)
removes the upper tail. This expression has vanishing imaginary
part by electric reality (1).

## 3. Density of force derivatives

Suppose $g$ vanishes on all pure gauges. Work on the infinite spatial lattice
for the following finite-support tests. Its gradient $\nabla g$
on any pure gauge is perpendicular to every infinitesimal
gauge variation: differentiate $g$ along the gauge orbit.
In the pure gauge frame these variations are the lattice
gradients of finitely supported site variations.
By [static limit §2](wilson_static_limit_dec19.md), on this
frame $H=\operatorname{curl}^*\operatorname{curl}$ separately
in each color. In momentum $k$ let $d_j=e^{\mathrm i k_j}-1$.
Except at one point the orthogonal complement to the gradients
has eigenvalue
$|d|^2=\sum_{j\ {\rm spatial\ axes}}|d_j|^2\in(0,12]$.
This also follows by expanding the face deficits to second
order, giving the coefficient $1/8$ on the squared curl.

For $n\ge1$ fixed choose the polynomial
$P_n(t)=[1-(1-t/12)^n]/t$, extended at zero by $n/12$.
Use the finite-range coefficient list $q=-4P_n(H)\nabla g$
and the real polynomial
$$
              g_n=\sum_{i\ {\rm bond\ directions}} q_i b_i .
$$
All coefficients retain the center restriction when needed.
At a pure gauge $b_i=0$ and $D_j b_i=-H_{ij}/4$, so
$$
           \nabla(g-g_n)=(1-H/12)^n\nabla g .                       \tag{5}
$$
Its squared counting norm tends to zero uniformly over all
pure gauges. Indeed in the flat frame it is bounded by the
integral of $(1-|d|^2/12)^{2n}$ times a fixed constant:
the Fourier amplitude of the transformed finite input
is bounded by its absolute coefficient sum, uniform under all
site rotations. Dominated convergence applies.

For each fixed $n$ the sum of squared derivatives in (5)
is a continuous function of a fixed finite set of links.
Its kinetic expectation has upper limit at most its supremum
on pure gauges, by local flatness (4), taking a larger
contractible box and rotating along a tree. For a function
which is not gauge invariant this uses proximity to **some**
pure gauge field in the original frame. Thus (3) applied
to $g-g_n$ and Cauchy–Schwarz on $r\le1$ allow first $N$
then $n$ to tend to infinity. This proves (4) when $g$ vanishes
on all pure gauges. Interchange $f,g$ by Hermiticity for the other
case.

## 4. Link-dependent matrix coefficients

Every Hermitian polynomial list $a_i$ can be expanded in a
fixed real basis of Hermitian static matrices with real scalar
coefficients. For a nonpositive basis matrix use the
difference of two positive matrices. If the list vanishes
at every pure gauge, then
$$
                      \mathcal J(a)\longrightarrow0 .               \tag{6}
$$
Indeed at a positive bond use as real coordinates $f_\alpha$
the nine entries of its adjoint matrix. Its three invariant
derivatives are orthogonal in this coordinate space with
squared norm two, by the spin-one generators of
[transport §3](wilson_static_transport_dec19.md).
Thus any scalar vector $a$ on its three directions equals
$$
               \frac12\sum_{\alpha\ {\rm adjoint\ entries}}
                     (a\cdot\nabla f_\alpha)\nabla f_\alpha .
$$
Each coefficient here vanishes on pure gauges. Apply (4).
In particular the current in (2) depends in the limit only
on the coefficient one-form evaluated on pure gauges.

We will also need the spatial divergence of this current.
For any real polynomial $f$ and positive constant $C$,
$\mathcal J(C D_i f)\to0$ by (3) with $g=1$:
the constant column has only $r=1$ entries because $C^{1/2}$
commutes with the unrestricted transfer. In (3)–(6) one may
pass to a subsequence with limits of all fixed polynomial
current readings, since they are bounded by the same
adjoint-coordinate expansion and Cauchy–Schwarz in (3).

The [exact checks](check_wilson_static_current_dec20.py)
cover the matrix derivative order, the current sign, the
adjoint-coordinate decomposition and the transverse
polynomials. The limiting density step uses the analytic
bounds above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
