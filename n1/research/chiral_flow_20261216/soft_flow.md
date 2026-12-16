# Transporting the soft source through an arbitrary number of ternary steps

Li Botao (operator), OpenAI Codex GPT-6 /root (analysis). Issues #305 and #270.
Inputs and scope are in [the handoff](README.md). The conditional calculation here
gives a quantitative test for C16 and C17. Section 4 is an exact statement
about insertions at finite cutoff. The [contact estimate](quadratic.md)
accepts any positive weight and does not assume supersymmetry of the lattice.

## 1. Which direction is attracted?

Use the canonical coupling $g_{\rm R}$ of
[the earlier gauge calculation, §4](../../joint_one_loop.md) and a dimensionful
real soft mass $M$. Set $x=g_{\rm R}^2/(16\pi^2)$ and let $t$ be log energy in
units of the reference energy. In dimensional reduction with modified minimal
subtraction, [Martin and Vaughn, equations (2.1)–(2.6)](https://arxiv.org/pdf/hep-ph/9311340#page=6)
have pure gauge numerators $-3C(G),-6C(G)^2$ for $\dot g_{\rm R}/g_{\rm R}$
and $-6C(G),-24C(G)^2$ for the multiplier of $M$. There is one vector
multiplet, no matter or Yukawa coupling and $C(G)=2$. Thus the **truncated**
vector field, exactly, is

$$
 \dot x=-12x^2(1+4x),\qquad
 \dot M=-12x(1+8x)M .                                           \tag{1}
$$

Define $f(x)=x(1+4x)$. Then $\dot f/f=-12x(1+8x)$.
Hence $M/f(x)$ is constant including when $M=0$.
The soft and gauge flow linearizations are linked. For the solution
$x(t)$ with $x(0)=x_0$, differentiation of the scalar flow gives
$\partial x(t)/\partial x_0=\dot x(t)/\dot x(0)$ by uniqueness of the
linearized equation. In particular

$$
 \frac{\partial\log x(t)}{\partial\log x_0}
 =\frac{f(x(t))}{f(x_0)}
 =\frac{\partial M(t)}{\partial M(0)}.                          \tag{2}
$$

The dimensionless perturbation $M/\mu$ has $d\log|M/\mu|/dt=-1-12x-96x^2$ for nonzero $M$. Toward lower energies it grows.
The response of the dimensionful source decays toward the ultraviolet.
The local scaling exponent of the conjugate insertion in this linearized
description is $3-12x-96x^2$ (subtract the relevant exponent from four).
It varies with scale. There is no infrared attraction in the mass direction.

The exact two-loop invariant above differs beyond this order from
the pure [Hisano–Shifman combination in Jack and Jones (12)](https://arxiv.org/pdf/hep-ph/9709364#page=4).
For changes $x'=x+a x^2+O(x^3)$, $M'=M(1+b x+O(x^2))$ analytic at zero,
the new mass multiplier is $-12x'-12(8+b-a)x'^2+O(x'^3)$ by the chain rule.
If $M'/M=d\log x'/d\log x$, the coefficients obey $b=a$.
General lattice matching has to supply both constants. In a sequence of
charts the outgoing matching factor must also serve as the next incoming
factor for the interior factors to cancel.

## 2. Uniform error budget with a fixed physical input

Here is a sufficient discrete hypothesis. It can be tested on the induced
coupling and linear response of the **same** sequence of blocks.
It allows signed, history-dependent defects. Index steps toward the ultraviolet
by $j=0,\ldots,J$, $N=32\cdot3^J$, and write $h=\log 3$.
Prescribe $u_0=1/x_0\ge16$ at the fixed physical grid. Write $u_j=1/x_j$,
$F(u)=(u+4)/u^2$ and $G(u)=u-4\log(u+4)$.
The unperturbed equation gives $G'(u)=u/(u+4)$ and $\dot G=12$.
For a positive response $Z_j$ with $Z_0=1$ assume, on the positive branch,

$$
 \begin{aligned}
 G(u_{j+1})-G(u_j)&=12h+r_j,& |r_j|&\le A/u_j^2,\\
 \log(Z_{j+1}/Z_j)&=\log(F(u_{j+1})/F(u_j))+s_j,
    & |s_j|&\le B/u_j^{1+\delta},
 \end{aligned}                                                    \tag{3}
$$

with $\delta>0$, $A/u_0^2\le6h$. The first line is a test in a
monotone coordinate, so an input step function $r_j$ obeying its bound
also gives a unique next $u$ when $r_j$ is specified before solving.
For implicit defects, (3) alone asserts no existence or uniqueness.
For example continuous errors $|\dot x+12x^2(1+4x)|\le a x^4$,
$|\dot M/M+12x(1+8x)|\le b x^3$ on an increasing-$u$ step give
$A=ha$, $\delta=2$, $B=h(b+2a)$ by differentiating $G,\log F$.
For a linear equation one uses its multiplier at $M=0$.

Since $1/2\le G'\le1$ for $u\ge4$, induction gives

$$
 u_0+6hj\le u_j\le u_0+36hj,\quad
 |G(u_j)-G(u_0)-12hj|\le A(u_0^{-2}+(6hu_0)^{-1}).
$$

Indeed the increment is in $[6h,18h]$ in the $G$ coordinate,
and the decreasing sum is bounded by its first term plus its integral.
For every $0\le i\le j\le J$, telescoping similarly gives

$$
 \left|\log\frac{Z_j F(u_i)}{Z_i F(u_j)}\right|
 \le B\left(u_i^{-1-\delta}+\frac{u_i^{-\delta}}{6h\delta}\right).
                                                                    \tag{4}
$$

The estimates are uniform in $J$, without a sign condition on either error.
For a compatible infinite history $Z_j/F(u_j)$ has a strictly positive
finite limit, with the same error bound on its logarithmic tail.
The linear bounds and $1/u\le F(u)\le(5/4)/u$ give explicit constants
$c,C>0$ with $c/(1+j)\le Z_j\le C/(1+j)$ even for unrelated finite histories.
For instance, with $D=B(u_0^{-1-\delta}+u_0^{-\delta}/(6h\delta))$ take
$c=e^{-D}/(F(u_0)\max(u_0,36h))$ and
$C=5e^D/(4F(u_0)\min(u_0,6h))$.
The two-loop primitive also gives
$u_j=12hj+4\log(1+j)+O(1)$ directly from the linear bounds.
Thus $Z_J^2\log N\to0$ for the physically anchored flow.

A bounded linear response alone would give no such conclusion. For example
on $g_N^2=1/\log N$ with the canonical identification at the fine scale,
$u_J=16\pi^2\log N$. In the exact truncated equation,
$G(u_0)=G(u_J)-12\log(N/32)$. Hence $u_0/u_J\to1-12/(16\pi^2)$
and $Z_J\to1-12/(16\pi^2)$. This family moves the physical input
toward zero. It cannot be used to import the preceding logarithmic gain.

## 3. Which errors can accumulate?

An additive lattice error is different. Let $m_j$ denote the dimensionless
soft displacement in a fixed matching chart. For
$m_{j+1}=3^{-1}(Z_{j+1}/Z_j)m_j+e_j$, exact iteration gives

$$
 \frac{3^J m_J}{Z_J}=m_0+\sum_{j=0}^{J-1}\frac{3^{j+1}e_j}{Z_{j+1}} .
                                                                    \tag{5}
$$

Thus an arbitrary same-sign power of $1/u_j$ in $e_j$ is fatal for this
absolute error argument. If $|e_j|\le H3^{-j}(1+j)^{-p}$ then the
tail starting at $j=L$ is bounded for $p>2$ by
$6Hc^{-1}[(1+L)^{1-p}+(1+L)^{2-p}/(p-2)]$.
For $p\le2$ the positive equality example diverges by the upper bound
on $Z_j$. A fixed-order Wilson critical mass subtraction alone does not
meet this test. Wilson needs additive tuning about its actual critical line.

In contrast, suppose a marginal shell contribution with $q$ soft derivatives
has norm at most $H(1+j)^\alpha$ **before** multiplying the $q$ linear
responses. Its tail is bounded by
$HC^q[(1+L)^{\alpha-q}+(1+L)^{1+\alpha-q}/(q-\alpha-1)]$
for $q>1+\alpha$. The scalar equality example gives divergence at and
below threshold. The mixed second derivative needs only $\alpha<1$.
Products of first derivatives, contact terms and nonlinear matching jets
must be separately included when testing that premise.
The [quadratic chord theorem](quadratic.md) proves a finite-measure
analogue of this gain without postulating a shell decomposition.

## 4. Chiral restriction before taking a logarithm

Use the actual centered insertion law of
[the mixed minor, §1](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md)
and the same untwisted index input as
[weighted marks, §1](../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md).
This part inherits its index hypothesis. For a mutually orthogonal list of normalized quaternionic lines of definite chirality, each listed once, use the Berezin integral of
$\prod_i[1+z_i(\lambda^T C P_i\lambda/2-1)]$, where $P_i$ selects line $i$ and $z_i$ is its source. The number of plus and minus centered line insertions
must differ by $h_+-h_-$, half the complex index. This is even.
Thus the polynomial is invariant under simultaneous negation of both
chiral source lists **on each gauge field**. This includes zero fields
of the vacuum Pfaffian. Any sequence of source-independent linear gauge
integrations preserves the identity, as does a chirality-preserving linear
change in the lists. On every fiber where the scalar is nonzero, the
formal logarithm normalized by its scalar is also even, by expanding
$\log(1+X)$ degree by degree. On zero fibers keep the undivided identity.
It forbids a single centered line in that source functional at every depth.
An identical-line factor is inserted at most once before polarization.

This does not identify a Wilsonian quadratic action with a centered
source derivative. In particular the [Legendre and Wilsonian distinction](../overlap_adjoint_20261205/gauge_averaged_overlap_legendre.md)
prevents setting $e_j=0$ in (5) for an arbitrary coarse local action.
The half-overlap tree symbol has slope $1/2$, hence a tree mass in lattice
units $aM/2$ at spacing $a$ in that chart. The $x_b=2/(b+1)$
of the terminal dictionary is held fixed in its own convention.
No physical matching of that dictionary to $M$ is assumed.
