# Independent review of the conditional compact Wilson-cell proof

## Verdict

Conditional acceptance of the finite-volume conditional-cell statement. The
tree gauge, local conditional Gaussian, periodic transverse projection,
drift removal, and normalization calculations are consistent with the
stated residual-symbol theorem. I found no P0 or P1 algebraic contradiction
inside this reduction.

This is not an unconditional proof for the Wilson--Majorana measure. The
conditional-cell §§2--3 supply the compact Gaussian comparison required by
the residual minimum theorem (2) for an eligible positive weight W. The
proof permits such a $W$ with the free-link Lipschitz bound; it does not
provide that bound for the full signed Majorana integral and does not
remove the auxiliary weight. No signed partition-function lower bound,
physical critical-mass result, or continuum limit follows.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | f020cd24858a87c4ac65e5b074a88dfc17a95e7d |
| Proof parent | 20b7a5532f6cb75a3385500875ca92f4181aba1e |
| Proof tree | b0c48d754d626b9df40ff8ae6aaec45fd3bc877c |
| Input main commit | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a |
| Input main parents | 9f54d94d48165dce1e401854e8ceed08beee650b, 9d48d528802752a40b3964f9fa716515e799d184 |
| Input main tree | ec67403df117d096e0056082352993438bd7087d |
| Conditional-cell proof blob | ae12745cb80c2d26aa15180f94f03dff62f90fa7 |
| Conditional-cell checker blob | 00f0d6f10c77973fc69331e35dc422b53fa4ef8d |

The supplier pins are:

| Supplier | Blob |
|---|---|
| Residual-symbol theorem | 9651b85ba674f31e42fba0a50e92872f6205a1c5 |
| Residual-symbol checker | cbac4d3e1dea63f0544c3b0291da4a16614bddf7 |
| Angular Wilson supplier | 8c61d191f92e930d7d02bc487107a062a5aeb294 |
| Angular Wilson checker | 55d37ae032a155ee881165f2b88b2dcca1ab5dd5 |

Reviewed by OpenAI Codex /root/scope, under Li Botao,
13 December 2026, Los Angeles.

## Exact replay

The pinned checkers were extracted from the proof tree and run without
modification:

    git --git-dir=work/susy.git show f020cd24858a87c4ac65e5b074a88dfc17a95e7d:n1/research/november_majorana_transfer_20261201/check_wilson_conditional_cell_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show f020cd24858a87c4ac65e5b074a88dfc17a95e7d:n1/research/november_majorana_transfer_20261201/check_wilson_residual_symbol_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show f020cd24858a87c4ac65e5b074a88dfc17a95e7d:n1/research/november_majorana_transfer_20261201/check_wilson_angular_moment_dec13.py | python3 -I -B -

Outputs:

    Wilson conditional cell: 10581 exact checks
    Wilson residual symbol: 14663 exact checks
    Wilson angular moment: 15820 exact assertions passed

The conditional checker covers the specified cube incidence, tree count,
free-edge incidence, curl injectivity for $L\le5$, periodic extension, and
quaternion normalization. The residual checker covers the Clifford and
color contractions, completed square, mode identities, and projection-loss
identity. The angular checker is a supplier replay; none of these finite
tests proves the analytic uniform limits, although the conditional-cell
argument itself supplies the Gaussian comparison used in (2).

## 1. Tree gauge and the conditional action

The free edges are non-tree internal edges for which every incident
plaquette is internal. Therefore no plaquette containing a free edge is an
exterior plaquette. Conditioning all other links leaves a Wilson action
whose variable plaquettes are the internal plaquettes containing free
edges; internal plaquettes with no free edge contribute fixed terms.

The spanning-tree gauge is legitimate. The endpoint gauge rotations set
tree transports to the identity, act on each free quaternion by fixed left
and right rotations, preserve product Haar, and preserve the chord distance
in the stated Lipschitz condition on $W$.

If every internal fundamental face chord is at most $g^{1/4}$, a non-tree
internal link together with its two tree paths gives a loop in the
contractible cube. Interchanging adjacent steps in distinct axes uses one
internal face at a time; all intermediate sites stay in the cube. For fixed
 $L$, the number of exchanges is bounded, so every transformed internal link
is $O_L(g^{1/4})$. The bound also covers fixed internal links; tree links are
exactly the identity.

With real link coordinates $x_e$, the variable quadratic action at identity
fixed coordinates is

$$
S_W^{(2)}(Jx)=\frac12\|\mathrm dJx\|^2.
$$

The factor follows from the fundamental generator
$-\mathrm i\sigma_j/2$: a face chord is one half of the oriented Lie-algebra
curl to first order, while the Wilson face cost is twice the chord squared.
If $\mathrm dJx=0$, path exchange and cancellation make all path transports
equal; the tree increments are zero, hence every free increment is zero.
Thus the real Hessian is strictly positive.

For fixed $L$, the stationary point of the conditional Wilson action
satisfies $|x_*|=O_L(g^{1/4})$. The implicit-function argument is applied to
this action, not to $W$, so differentiability of $W$ is not being assumed. On
a fixed coordinate ball the Hessian has a uniform positive lower bound for
small $g$. With $x=x_*+g\xi$,

$$
\frac{S_W(x_*+g\xi)-S_W(x_*)}{g^2}
\longrightarrow \frac12\|\mathrm dJ\xi\|^2
$$

on bounded $\xi$-sets, and the quadratic lower bound supplies a common
Gaussian tail. The log-Lipschitz condition gives

$$
\left|\log\frac{W(x_*+g\xi)}{W(x_*)}\right|
\le C\,|x_*+g\xi-x_*|
\longrightarrow0
$$

on bounded sets. Haar Jacobians behave identically. Since every smooth
configuration lies in the fixed ball for sufficiently small $g$, restricting
the denominator to that ball gives an upper bound on the smooth low-energy
conditional probability. The resulting rescaled law converges in total
variation for fixed L,C, uniformly in the fixed exterior data.

## 2. Periodic transverse comparison

The free array $J\xi$ is extended by zero across periodic wraps. A wrap face
contains no free edge, so its curl is zero. The periodic face norm is
therefore exactly the conditional norm. Removing gradients and constant
link arrays does not change the curl norm. For nonzero momentum the curl
kernel is the gradient line, so the map from the real free space with
$\|\mathrm dJ\xi\|^2$ to the periodic transverse mean-zero space is an
isometry.

The internal edge count is

$$
4(L-1)L^3.
$$

The tree removes $L^4-1$ edges. For each direction, the non-free non-tree
internal edges have at most

$$
(L-1)\bigl(L^3-(L-2)^3\bigr)\le 6L^3
$$

possibilities, hence at most $24L^3$ over four directions. Including the
three colors, the image dimension is $9L^4+O(L^3)$, while the periodic
transverse mean-zero ambient dimension is $9(L^4-1)$. Thus the input
subspace has codimension $O(L^3)$, exactly the form permitted by the
residual theorem.

Let $R$ retain the periodic rows appearing in the conditional form and zero
the omitted boundary rows. The omitted edge and site rows are $O(L^3)$. Let
$B_*$ be the pair of outputs at the stationary configuration $x_*$, with the
fixed data, on a constant input. For a normalized low-energy field, the
tree edges imply

$$
v=w+g\phi,\qquad \|w\|=1,\qquad \|\phi\|\le C_L.
$$

Uniformly on bounded $\xi$-sets, the output divided by $g$ is

$$
g^{-1}B_*w+RB\phi+R\dot B(J\xi)w+o_L(1).
$$

The deterministic first term must be retained before projection; expanding
it in fixed angles and dividing by g would not be uniform. The projection
P' removes the range of B, omitted-coordinate rows, the at-most-twelve
dimensional image of constant inputs under B_*, and the finite-dimensional
constant output arrays. Consequently P'R=P', and P' kills the first two
displayed terms.

Gradient directions in $\dot B$ lie in the range of $B$, while constant link
directions on constant inputs lie in the removed constant-output span. The
transverse projection therefore leaves the residual operator $P'\dot B(A)$.
The low-energy event implies, for any fixed $c<c_1<\alpha_*$,

$$
\min_{\|w\|=1}\|P'\dot B(A)w\|^2\le c_1L^4
$$

for sufficiently small g at fixed L. The strict intermediate constant
absorbs the o_L(1) term.

The removal count is $O(L^3)$, and the restrictions are selected from the
fixed exterior and stationary data before the free Gaussian is drawn.
Therefore they satisfy the residual theorem's ordering requirement.

## 3. Residual-symbol arithmetic

For a periodic nonzero mode write

$$
x_\mu=\sin^2(q_\mu/2),\qquad X=\sum_\mu x_\mu,\qquad
z=\frac{X^2-\sum_\mu x_\mu^2}{X}.
$$

Then $W(q)=2X$, and

$$
F(q)=W(q)^2+\sum_\mu\sin^2q_\mu
=4X(1+z),\qquad F(q)\ge2W(q).
$$

The exact minimization

$$
\min_{\phi(q)}
\left\{W(q)\|\phi(q)\|^2+
\rho\|D_0(q)\phi(q)+U(q)w\|^2\right\}
=\frac{\rho W(q)}{W(q)+\rho F(q)}\|U(q)w\|^2
$$

uses $D_0^\dagger D_0=F(q)1$ and is reproduced by the residual checker. The
edge contribution is $3/\hat q^2$. Color contraction gives
$\sum_jL_j^\dagger L_j=2\,1$, and transverse Clifford symmetry removes the
off-diagonal spin terms. Hence the expectation is exactly

$$
\frac1{L^4}\sum_{\substack{q\in\mathcal Q_L\\q\ne0\ {\rm momenta}}}
\left[
\frac3{\hat q^2}
+\frac{2\rho W(q)}
{\hat q^2\bigl(W(q)+\rho F(q)\bigr)}
\sum_{\substack{\mu\in\{1,\ldots,4\}\\{\rm axes}}}
\cos^2(q_\mu/2)\Pi_{\mu\mu}(q)
\right].
$$

The integrand is bounded by $C/\hat q^2$. In a shell of lattice radius $j$,
there are $O(j^3)$ modes and $\hat q^2\ge4|q|^2/\pi^2$, so the contribution
of $0<|q|\le d$ is $O(d^2)$, uniformly in $L$. Riemann convergence away from
zero then gives the Brillouin-zone integral. The integrand increases with
$\rho$. Since

$$
\sum_\mu\cos^2(q_\mu/2)\Pi_{\mu\mu}(q)=3-z,
$$

the $\rho\to\infty$ second term is

$$
\frac{3-z}{4X(1+z)}
=\frac4{F(q)}-\frac1{\hat q^2}.
$$

This reproduces the cited $\alpha_*$ normalization under the supplier's
definitions.

## 4. Uniform restrictions and exact scope

For the unrestricted residual map $H$, the smallest nonzero $|\hat q|$ is
$\ge4/L$, giving $\|H\|=O_\rho(L)$, while (4) gives
$\|H\|_{\mathrm{HS}}^2=O_\rho(L^4)$. If the input projection removes at most
$C_0L^3$ directions and the output projection removes at most $C_0L^3$
directions, the low-momentum loss is $O_\rho(L^4d^2)$ and the high-momentum
loss is $O_{\rho,C_0}(L^3/d^2)$. Dividing by $L^4$ gives

$$
O_{\rho,C_0}\left(d^2+\frac1{Ld^2}\right).
$$

Taking $d=L^{-1/4}$ makes this tend to zero. For a real standard Gaussian,
the squared-norm variance obeys

$$
\operatorname{Var}\|H\xi\|^2
\le2\|H\|^2\|H\|_{\mathrm{HS}}^2
=O_\rho(L^6),
$$

so after division by $L^8$ it is $O_\rho(L^{-2})$. The twelve basis vectors and
the normalized two-coordinate sums with relative phases 1 and i determine
the 12 by 12 Hermitian form by polarization. This gives the asserted
uniform finite-dimensional minimum. This is the Gaussian comparison used
by the conditional-cell proof and is available for eligible $W$.

The exact checkers establish finite rational identities only. They do not
prove the shell estimate, Riemann limit, total-variation comparison, or
the uniform full-measure Majorana conditioning. Those are analytic
assumptions or arguments stated in the proof.

## Limitations

1. The result is conditional on the residual-symbol statement (2), including
   its exact input/output codimension hypotheses and its finite-$\rho$ choice.
2. The allowed $W$ is positive and free-link log-Lipschitz. The proof does not
   derive this property for the full signed Majorana determinant/Pfaffian
   weight, nor does it remove $W$.
3. No claim is made about a signed partition function, a physical
   critical-mass zero, a cutoff-independent gap, or a continuum trajectory.

Signed by OpenAI Codex /root/scope, under Li Botao.
