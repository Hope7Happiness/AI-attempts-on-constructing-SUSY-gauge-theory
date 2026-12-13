# The Wilson mass coefficient as a lower bound stable under deleted directions

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. The residual and the constant

Use the adjoint Wilson shifts, gamma matrices and unitary
midpoint Fourier transform of [the thermal Schur calculation,
(2)–(7)](../stage45_20261128/thermal_schur_mass.md)
**214b365f1b1466a1a9c3ba459c7307dc2b97a20a**.
Use its $\alpha_*=2G_0+4I_W$, the negative of the
[one-loop mass coefficient](../wilson_one_loop_mass/README.md)
**8a954411ce6965136d7b3a86de3bac30eded3cf9**.
The scalar kinetic form supplies only $3G_0$ in the
transverse Gaussian calculation there. We need a local
test incorporating the other $4I_W-G_0$ **from below**.

For $D_W(0)$ at zero bare mass put $K=\operatorname{Re}D_W(0)$.
Consider the squared norm of the following pair of outputs
on a spin and color field $v$, with $\rho>0$ fixed,

$$
 \left(\big((T_\mu-1)v/\sqrt2\big)_{\mu\ {\rm axes}},
                      \sqrt{\rho}\,D_W(0)v\right).
$$

It is $\langle v,Kv\rangle+\rho\|D_W(0)v\|^2$ by
[the shift identity §1](wilson_covariant_edge_dec13.md)
**be16e92015dd5c80f91023adca936f9ce0fb6647**.
This is an estimate on the original operator. No change
is made to the fermion action.

Take an auxiliary periodic cell of side $L$, $n=L^4$ sites.
At identity links let $B$ be this output map. Let $\dot B(A)w$
be the derivative of the outputs at a **constant** complex
spin and adjoint color vector $w\in\mathbb C^{12}$, in the
direction of real link angles $A$ with infinitesimal
adjoint rotation $A_\mu(x)\times$. An overall minus sign
on all angles is immaterial. Write $P$ for the orthogonal
projection off the range of $B$. In particular

$$
 \min_\phi\|B\phi+\dot B(A)w\|^2=\|P \dot B(A)w\|^2 .                          \tag{1}
$$

Here $\phi$ is an unrestricted periodic spin and color
field. If $A$ is a gradient, $P \dot B(A)=0$. Indeed a vertex
rotation gives the difference of its two endpoint angles
on a link. Acting on the constant field its linearized
outputs are those of $B$ on the corresponding site
rotation up to sign, since both unperturbed outputs vanish.

Give the real transverse mean-zero links the inner product
with squared norm $\|\mathrm d A\|^2$, where $\mathrm d$
takes the oriented four-edge sum on each positive face.
For periodic momentum $q\ne0$, put
$\hat q_\mu=2\sin(q_\mu/2)$ and
$\Pi(q)=1-\hat q\hat q^T/\hat q^2$.
The difference on a midpoint mode is $\mathrm i\hat q_\mu$,
so the face norm per mode is
$\hat q^2\|A(q)\|^2-|\hat q\cdot A(q)|^2$ per color.
The unit Gaussian in this real space therefore has
covariance $\Pi(q)/\hat q^2$ per color, including the
reality constraints in Fourier space. Its angle here
corresponds to a fundamental generator $\sigma_j/2$,
with $\sigma_j$ the three Pauli matrices.

Fix any number $C_0<\infty$. Allow **both** of the
following deterministic restrictions, chosen before
drawing the Gaussian.

* Take the unit Gaussian on any real subspace of
  codimension at most $C_0L^3$ in this face metric.
* In place of $P$ use any orthogonal projection $P'$
  onto a complex subspace of its range with at most
  $C_0L^3$ additional directions removed.

For every $0<c<\alpha_*$ there is a fixed finite $\rho$
such that uniformly over those restrictions

$$
 \lim_{L\to\infty}\Pr\left\{
       \min_{\|w\|=1} n^{-1}\|P'\dot B(A)w\|^2\le c\right\}=0 .           \tag{2}
$$

In particular discarding all wrap rows and a bounded
number of deterministic drift vectors is allowed.
This lemma is about the limiting cell Gaussian only.

## 2. Exact minimization

First use the unrestricted Gaussian and $P$. Write
$W(q)=\hat q^2/2$, and
$F(q)=W(q)^2+\sum_{\mu\ {\rm axes}}\sin^2 q_\mu$
for the free scalar denominator.
At a nonzero mode the free Dirac symbol is
$D_0(q)=W(q)+\mathrm i\sum_{\mu\ {\rm axes}}\gamma_\mu\sin q_\mu$.
It has $D_0^\dagger D_0=D_0D_0^\dagger=F(q)1$.
Write $L_j$ for cross product by the $j$th color basis
vector. The first derivative of the Dirac output before
multiplication by $\sqrt{\rho}$ is

$$
 U(q)w=\sum_{\mu,j\ {\rm axes,\ colors}}
       A_\mu^j(q)L_j
       \big(\gamma_\mu\cos(q_\mu/2)-\mathrm i\sin(q_\mu/2)\big)w.
$$

This follows by differentiating the forward and backward
projections $-(1-\gamma_\mu)/2$ and $-(1+\gamma_\mu)/2$,
with opposite changes in rotation, as in the cited (4).
Here $w$ has the same value at every site, without any
volume factor. The sine contribution vanishes by
transversality. The edge output of $A$ is orthogonal
to every gradient for the same reason. Thus (1) at $q$
has the constant term $\tfrac12\|(A(q)\times)w\|^2$ from
the edges plus

$$
 \begin{aligned}
 &\min_{\phi(q)}
      \{W(q)\|\phi(q)\|^2+
             \rho\|D_0(q)\phi(q)+U(q)w\|^2\}\\
 &\qquad=\frac{\rho W(q)}{W(q)+\rho F(q)}\|U(q)w\|^2,\qquad
 \phi(q)=-\frac{\rho D_0(q)^\dagger U(q)w}{W(q)+\rho F(q)} .
 \end{aligned}                                                       \tag{3}
$$

The zero mode costs zero. For a unit $w$ use
$\sum_{j\ {\rm colors}}L_j^\dagger L_j=2\,1$.
In the spin product the off-diagonal terms cancel by
the Clifford relation and symmetry of the axis covariance.
The expectation of (1) divided by $n$ is consequently

$$
 \frac1n\sum_{\substack{q\ne0\\{\rm periodic\ momenta}}}
 \left(\frac3{\hat q^2}
  +\frac{2\rho W(q)}{\hat q^2(W(q)+\rho F(q))}
      \sum_{\mu\ {\rm axes}}\cos^2(q_\mu/2)\Pi_{\mu\mu}(q)\right).    \tag{4}
$$

All multipliers are bounded by $C/\hat q^2$ since
$F(q)\ge2W(q)$. On centered representatives
$\hat q^2\ge4|q|^2/\pi^2$. There are at most $C j^3$
integer modes in each shell of maximum integer radius
$j\ge1$, so the contribution of $0<|q|\le d$ is at
most $C d^2$ uniformly in $L$. Ordinary Riemann convergence
elsewhere gives the normalized integral on the Brillouin
torus. The integral increases with $\rho$. Indeed for
$x_\mu=\sin^2(q_\mu/2)$, $X=\sum_{\mu\ {\rm axes}}x_\mu$
and $z=(X^2-\sum_{\mu\ {\rm axes}}x_\mu^2)/X$,
the last sum in (4) is $3-z$ and $F(q)=4X(1+z)$.
The second term in the limit $\rho\to\infty$ becomes

$$
       \frac{3-z}{4X(1+z)}=\frac4{F(q)}-\frac1{\hat q^2}.
$$

This proves that the iterated limit of (4) is $\alpha_*$.
The zero momentum here is the constant trial value on
an auxiliary cell. No physical thermal mode was changed.

## 3. Stability under both restrictions

Fix $\rho$ with limiting mean strictly greater than $c$.
For fixed unit $w$ let $H$ map the real standard normal
coordinates in the face metric to $P\dot B(A)w$. Give the
complex output its real Euclidean norm. Its operator
norm is at most $C_\rho L$, since $\dot B(A)w$ is bounded
by $C_\rho\|A\|$ in the ordinary link norm and the
smallest nonzero $|\hat q|$ is at least $4/L$ for
$L\ge2$. Its squared Hilbert–Schmidt norm is the
unnormalized expectation in (4), at most $C_\rho n$.

Let $Q$ be the input projection in standard coordinates.
The restricted expectation is $\|P'HQ\|_{\rm HS}^2$.
For either discarded component $H(1-Q)$ or $(1-P')HQ$,
split $H$ before composing into its inputs at $|q|\le d$
and at $|q|>d$. The first part has squared Hilbert–Schmidt
norm at most $C_\rho nd^2$ by (4), also after multiplying
by projections. The other part has operator norm at
most $C_\rho/d$. After composition its rank in each
discarded component is at most $2 C_0 L^3$, using that
the image of $H$ already lies in the range of $P$.
The loss in expectation divided by $n$ is thus at most

$$
            C_{\rho,C_0}(d^2+1/(L d^2)).
$$

Take $d=L^{-1/4}$. For the restricted Gaussian the
variance of the squared norm divided by $n$ is bounded
by $2\|H\|^2\|H\|_{\rm HS}^2/n^2\le C_\rho/L^2$.
Indeed diagonalize the real squared form and use
variance two for the square of a standard normal.
For uniformity in $w$ apply these estimates to the
twelve coordinate vectors and normalized two-coordinate
sums with relative phase $1$ or $\mathrm i$.
Polarization gives convergence in probability of every
entry of the Hermitian form to the limiting mean times
the identity, uniformly in the indicated restrictions.
Its operator norm error is at most twelve times the
largest entry error. This proves (2).

[Exact checks](check_wilson_residual_symbol_dec13.py)
test the completed square, Clifford and color contractions,
integrand identity and projection loss. The analytic
limit in (2) still requires a compact-measure comparison.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
