# Spectrum of the mass-one Wilson test on actual long overlap links

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C15 and C17.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
[Full product law](full_terminal_haar_dec12.md)
**6e613ac6c16baa59f1fc7128524c65043cb9a33b**.
[Interval count](wilson_kernel_log_count_dec12.md)
**b4f3d045de080374504783edb0a2281c581cfd49**.

## 1. A test of the next sign condition

Take the original thermal adjoint overlap vacuum
$\mathbb P_m$ of the full product proof, $N=32\cdot3^j$,
$0\le m\le1$, $\beta/\log N$ in a compact positive interval.
At an actual intermediate spacing $b=3^i$ let $W$ denote
the straight fundamental products on the period-$n$ lattice,
$n=N/b$. Consider sequences with

$$
       b/\beta\longrightarrow\infty,\qquad n\longrightarrow\infty .
$$

At a fixed origin use these products as input to precisely
the [November negative-mass Hermitian Wilson matrix](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48)
$H(W)$ in [equation (1)](wilson_kernel_log_count_dec12.md),
with the physical temporal seam and adjoint representation.
This tests the proposal to reimpose the original gap at
each scale directly on the straight links. The physical
fine $H$ is gapped on the [original support](gauge_weight.md).
The [exact blocked interaction](uv20_exact_blocking.md)
is retained in the integration defining the law of $W$.
We never replace it by a freshly evaluated bare overlap.

For a Borel set $I\subset\mathbb R$ denote the normalized
eigenvalue count by
$\rho_n(I)=\operatorname{Tr}\mathbf1_I(H(W))/(12n^4)$.
On $\mathbb Z^4$ let $H_\infty$ have the same stencil
and independent normalized Haar links on all positive
edges. Its norm is at most seven by the same argument
as for the finite matrix. Define the probability $\rho$
by the spectral measure at the origin averaged over this
product law and over the twelve spin-color coordinates,

$$
  \rho(I)=\frac1{12}\mathbb E_{\rm Haar}
             \operatorname{tr}_{\rm spin,color}
                       [\mathbf1_I(H_\infty)]_{0,0}.
$$

Uniformly in $m$, for any fixed origin,

$$
 \boxed{\begin{aligned}
 \mathbb E_m\sup_{t\in\mathbb R}
    |\rho_n((-\infty,t])-\rho((-\infty,t])|^2 &\longrightarrow0,\\
 \operatorname{supp}\rho&=[-7,7],\qquad \rho(\{t\})=0 .
 \end{aligned}}                                                       \tag{1}
$$

In particular every fixed neighborhood of **zero** contains
a positive fraction of the spectrum with probability tending
to one, even at $m=0$. The quantitative bounds below hold
also for small intervals centered elsewhere. These are
properties of this specific test of the coarse links.
They give no vanishing gap claim for a Schur complement,
or for a sign only invoked on a restricted small-field set.

## 2. Convergence of the spectral measure

For a real polynomial $P$ of degree $d$ let
$F_x=\operatorname{tr}_{\rm spin,color} P(H(W))_{x,x}/12$
at each coarse site $x$. This trace uses paths of at most
$d$ steps in the coarse graph. For $n>2d+2$ every contributing
closed path has zero winding, including paths crossing the
spin cut. Thus each $F_x$ is the same bounded local function
as in the infinite lattice. Its modulus is at most
$\max_{[-7,7]}|P|$. By (2) and the four-direction replacement
in [the full product proof](full_terminal_haar_dec12.md),
the law of its inputs costs $C_d e_b$ in total variation
against Haar, where

$$
               e_b=\beta^{-1/440}+e^{-c b/\beta}.
$$

The same holds for the union of the inputs at any two
sites, at **arbitrary separation**, using the union of
their distinct positive edges. Under product Haar,
disjoint input sets are independent. At most $C_d n^4$
ordered pairs have overlapping inputs. Summing gives

$$
  \mathbb E_m\left|\int P\,d\rho_n-\int P\,d\rho\right|^2
                            \le C_P(e_b+n^{-4}).                     \tag{2}
$$

All measures are supported on $[-7,7]$. Uniform polynomial
approximation gives the same convergence for each continuous
function. Bound a closed interval of radius $0<t<1/2$
from above by a continuous cutoff supported in the interval
of radius $2t$ about the same center $E\in[-7,7]$.
The [fieldwise interval count (2)](wilson_kernel_log_count_dec12.md)
therefore gives

$$
      \rho([E-t,E+t])\le C/(1+\log(1/(2t))).                         \tag{3}
$$

This proves absence of atoms. For a fixed threshold
approximate the step function above and below by continuous
functions whose integrals differ by as little as desired,
using (3). This gives convergence of the cumulative
probabilities in squared mean. For any $\epsilon>0$ choose
a finite mesh from below $-7$ to above $7$ with $\rho$-mass
at most $\epsilon$ on each mesh interval. By monotonicity
the supremum in (1) before squaring costs at most
$\epsilon$ plus the maximum of the absolute differences
at the mesh points. Bound the square of that maximum by
their sum of squares and then send $\epsilon$ to zero.

## 3. Exact constant-link energies in the free gap

For $|E|\le1$ choose $0\le\theta\le\pi$ with
$-\cos\theta=E$. On positive links in axes 1 and 2 use
the constant fundamental matrices
$\exp(-i\theta\sigma_1/2)$ and $\exp(-i\theta\sigma_2/2)$
with the original Pauli matrices. On axes 3 and 4 use
identity. In the ordered adjoint color components along
the three Pauli matrices, the adjoint actions rotate
through $\theta$ about the first two axes respectively.
The forward shifts act by these rotations at zero momentum.

Let $u$ be a unit positive-chirality spinor and put

$$
           v=2^{-1/2}(u,\gamma_1\gamma_2 u,0).
$$

The three entries are color components, each a spinor.
The one-minus-symmetric-shift sum on color has diagonal
$(1-\cos\theta,1-\cos\theta,2-2\cos\theta)$.
The two antisymmetric shifts acting on $v$, with their
respective spin matrices, sum to

$$
   \frac{\sin\theta}{\sqrt2}
       (0,0,\gamma_1\gamma_1\gamma_2 u-\gamma_2 u)=0.
$$

Both nonzero components have positive chirality.
Consequently the constant vector solves
$H v=-\cos\theta\,v=E v$ on the infinite lattice.
At $\theta=\pi/2$ the two noncommuting links give
an exact zero-energy solution of unit pointwise norm.

For $1\le|E|\le7$ use constant identity links and equal
momentum $p$ in all four directions. By the
[free symbol](free_anchor.md),

$$
                H(p,p,p,p)^2=[1+12(1-\cos p)^2]1.
$$

Its trace vanishes since both chirality and chirality
times each spin matrix have trace zero by anticommutation.
Choosing $1-\cos p=\sqrt{(E^2-1)/12}$ gives either
required sign. Use the corresponding unit plane wave,
one fixed color and a unit spin eigenvector. Thus for
every $E\in[-7,7]$ there is a constant input and an
infinite-lattice solution of unit pointwise norm.

## 4. Positive density of approximate eigenvectors

Fix an integer $l\ge2$ with $n\ge 2(l+2)$. Pack

$$
                 M=\lfloor n/(l+2)\rfloor^4
$$

disjoint boxes of side $l+2$ in the coarse grid without
wrapping. In each box require all $4(l+2)^4$ forward
links with initial vertex there to be at fundamental
operator distance at most $1/l$ from the constant input
for $E$. Denote the common product-Haar probability by
$p_l$. With $\varphi=2\arcsin(1/(2l))$, the radial formula
gives

$$
    p_l=\left(\frac{\varphi-\frac12\sin(2\varphi)}{\pi}
         \right)^{4(l+2)^4}\ge (c l^{-3})^{4(l+2)^4}.                \tag{4}
$$

At such a box multiply the solution of §3 by the scalar
product of four copies of the unit sequence

$$
   h(k)=\sqrt{2/(l+1)}\sin(\pi k/(l+1)),\qquad 1\le k\le l,
$$

zero elsewhere, on the inner side-$l$ cube. Its squared
one-step difference norm including both ends is
$4\sin^2(\pi/(2(l+1)))$. Hence for the resulting unit vector
$\psi$ the residual at the constant input is at most
$8\pi/(l+1)$, by the eight hops of norm at most one
commuted through the scalar cutoff. All hops touching
the support stay within the box, including for boxes
touching the seam, because of the outer layer. A fundamental
displacement $1/l$ costs at most $2/l$ in adjoint norm by
conjugation. Thus at the actual links,

$$
                      \|(H(W)-E)\psi\|\le 48/l.                     \tag{5}
$$

The residuals and vectors from distinct boxes have disjoint
supports. Inequality (5) therefore holds on their entire
span for unit vectors. By the spectral theorem the count
in $[E-48/l,E+48/l]$ is at least the number of successful
boxes. In fact otherwise a nonzero vector in that span
could be taken orthogonal to the spectral subspace.

Two specified boxes require a list of at most $8(l+2)^4$
edges. Hence by [the product estimate (2)](full_terminal_haar_dec12.md)
and direction replacement, the second moment around $p_l$
of the fraction of successes is at most
$C(p_l/M+(l+2)^4 e_b)$, using independence in the comparison
law, where the variance equals $p_l(1-p_l)/M$.
Indeed every single and pair expectation differs from
its Haar value by at most $C(l+2)^4 e_b$ since
$\sqrt d$ in that proof is at most the list size.
This gives

$$
 \boxed{\displaystyle
 \mathbb P_m\left\{\rho_n([E-48/l,E+48/l])
                < \frac{M p_l}{24 n^4}\right\}
 \le C\left(\frac1{M p_l}+\frac{(l+2)^4 e_b}{p_l^2}\right).}         \tag{6}
$$

For fixed $l$, the right side tends to zero. Equations
(1) for the cumulative probabilities and (3) then imply

$$
       \rho([E-48/l,E+48/l])\ge \frac{p_l}{24(l+2)^4}.
$$

Taking $l=\lceil48/t\rceil$ gives the uniform lower bound
$\exp[-C t^{-4}\log(2/t)]$ for the mass of every such
radius-$t$ interval at $0<t\le1$, completing (1).
One can also take $l\to\infty$ in (6) whenever
$l^4\log l=o(\min(\log n,\log\beta,b/\beta))$, since (4)
then makes both right-hand terms tend to zero.

## 5. Implication for a proposed fresh gap

For any fixed $\Delta>0$, choose a fixed $l$ so
$48/l<\Delta/2$ and take $E=0$. With probability tending
to one, there is a subspace of dimension at least $M p_l/2$
on which $\|H(W)\psi\|\le(\Delta/2)\|\psi\|$. On this
event a perturbation of rank less than $M p_l/2$ leaves
a nonzero vector of that subspace unchanged. Even adding
a further perturbation of operator norm strictly below
$\Delta/2$ cannot give a smallest singular value of
$\Delta$. Changing one coarse link changes the stencil
at only two sites, hence has rank cost at most 24.
In particular altering $o(n^4)$ links cannot restore
the original [November guard](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md#2-fundamental-to-adjoint-admissibility-with-exact-constants)
$H^2\ge1/2$ on a set of probability tending to one.

Conversely, by the interval count one may move all
eigenvalues in $[-t,t]$ to endpoints of that interval
at rank cost at most $C n^4(1/n+1/(1+\log(1/t)))$.
This is a matrix comparison with a **shrinking** gap
$t$, with no claim of locality or that it realizes the
actual blocked theory. There is no contradiction with
the [conditional coarse estimates](claude_donor_transfer/all_level_complex_link_tube_exact.md)
that explicitly require a field guard.
The obstruction concerns integrating the unrestricted
fine vacuum and reimposing a fixed guard on its raw straight
products. The argument uses $n\to\infty$ and makes no
positive-density asymptotic claim for fixed $n=32$.

[Finite checks](check_coarse_wilson_spectrum_dec12.py)
replay the constant-link eigenvectors, four-axis symbol,
box disjointness, and interval scales.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
