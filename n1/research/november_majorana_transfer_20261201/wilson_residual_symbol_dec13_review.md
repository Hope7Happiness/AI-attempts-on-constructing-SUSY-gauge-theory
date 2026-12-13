# Technical review of the Wilson residual symbol on a periodic cell

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) and the stated uniform lower bound for the auxiliary cell Gaussian. No blocking, major or minor error found.** The two subspace restrictions must be fixed before sampling. The minimization over the constant spin and color vector can follow sampling.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` | `ec67403df117d096e0056082352993438bd7087d` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/20b7a5532f6cb75a3385500875ca92f4181aba1e) | `20b7a5532f6cb75a3385500875ca92f4181aba1e` | `446ddbdbda3fcfc7d7d32cf6723a0b870fda40d3` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_residual_symbol_dec13.md` | `9651b85ba674f31e42fba0a50e92872f6205a1c5` |
| `check_wilson_residual_symbol_dec13.py` | `cbac4d3e1dea63f0544c3b0291da4a16614bddf7` |
| `../stage45_20261128/thermal_schur_mass.md` | `214b365f1b1466a1a9c3ba459c7307dc2b97a20a` |
| `../wilson_one_loop_mass/README.md` | `8a954411ce6965136d7b3a86de3bac30eded3cf9` |
| `wilson_covariant_edge_dec13.md` | `be16e92015dd5c80f91023adca936f9ce0fb6647` |

All three supplier pins match both trees. I checked the thermal Schur vertex and its covariance, the one-loop mass sign and scalar comparison, and the covariant-edge shift identity. The direct diff contains only the proof and its checker.

## Operator, Gaussian and projection in (1)

For each axis $\mu$, $T_\mu$ is the unitary adjoint forward shift and the Hermitian spin matrix $\gamma_\mu$ commutes with it. The Wilson increment is

$$
 1-\tfrac12(1-\gamma_\mu)T_\mu-\tfrac12(1+\gamma_\mu)T_\mu^\dagger
 =\tfrac12(T_\mu-1)^\dagger(T_\mu-1)
   +\tfrac12\gamma_\mu(T_\mu-T_\mu^\dagger).
$$

The last term is skew-Hermitian. Hence the paired output in the proof has squared norm $\langle v,Kv\rangle+\rho\|D_W(0)v\|^2$ for $K=\operatorname{Re}D_W(0)$ and $\rho>0$. This identity also holds with the unitary spin seam.

On the auxiliary periodic cell of $n=L^4$ sites, $B$ denotes this output map at identity links. Its kernel consists of the twelve complex constants by the edge component, and the zero-mass free Wilson operator kills them. The output has dimension $60n$ over $\mathbb C$, so the projection $P$ off the range has rank $48n+12$. For a real infinitesimal adjoint link angle $A$, write $\dot B(A)w$ for the variation on a constant $w\in\mathbb C^{12}$. Orthogonal decomposition gives (1). If $A_\mu(x)=\xi(x+e_\mu)-\xi(x)$ for a site rotation $\xi$ and unit step $e_\mu$, the outputs equal $B(\xi\times w)$ by the two hops, up to the common orientation sign. Hence $P\dot B(A)w=0$.

The generators $\sigma_j/2$ with Pauli matrices $\sigma_j$ give the adjoint generator $\pm L_j$, where $L_j$ is cross product by the $j$th unit color vector. For the one-loop supplier's plaquette action with bare coupling $g$, the fundamental trace has quadratic coefficient $-|\mathrm d A|^2/4$ in $g$ on a positive face. Multiplication by $-2/g^2$ gives $|\mathrm d A|^2/2$ in the Gaussian exponent of the action. Thus the real standard Gaussian uses the face metric in the proof.

At a nonzero periodic momentum $q$ write $\hat q_\mu=2\sin(q_\mu/2)$, $\hat q^2=|\hat q|^2$ and $\Pi=1-\hat q\hat q^T/\hat q^2$. In the unitary midpoint transform the face norm per color is

$$
 \sum_{\substack{\mu<\nu\\{\rm positive\ faces}}}
 |\hat q_\mu A_\nu(q)-\hat q_\nu A_\mu(q)|^2
 =\hat q^2\|A(q)\|^2-|\hat q\cdot A(q)|^2 .
$$

The real transverse mean-zero space has dimension $9(n-1)$. Its same-mode covariance for $A(q)$ against its conjugate is $\Pi/\hat q^2$ for each independent color. At a conjugate pair of modes the real Gaussian coordinates supply two quadratures with the unitary normalization. At a self-conjugate nonzero mode a link component with $q_\mu=\pi$ has a purely imaginary midpoint coefficient and the other components are real. The projector acts within these groups, so the same covariance holds. No second copy of a self-conjugate mode enters.

## Minimization and the twelve-component mean

Since $w$ has the same value at each site, its free constant Fourier coefficient is $\sqrt n\,w$. This cancels the vertex factor $n^{-1/2}$ in thermal Schur (4). The forward and backward contributions on one axis have sum

$$
 -\tfrac12(1-\gamma_\mu)e^{iq_\mu/2}
 +\tfrac12(1+\gamma_\mu)e^{-iq_\mu/2}
 =\gamma_\mu\cos(q_\mu/2)-i\sin(q_\mu/2).
$$

Multiplying by each $A_\mu^j(q)L_j$ and summing over axes and colors gives the Dirac variation $U(q)w$ before the $\sqrt\rho$ factor. Transversality removes the sine term and the cross term of the edge variation with the gradient. The edge contribution at $q$ is $\tfrac12\|(A(q)\times)w\|^2+W(q)\|\phi(q)\|^2$ for trial field $\phi$, with $W=\hat q^2/2$.

The free symbol $D_0=W+i\sum_{\mu\ {\rm axes}}\gamma_\mu\sin q_\mu$ satisfies $D_0^\dagger D_0=D_0D_0^\dagger=F1$ for $F=W^2+\sum_{\mu\ {\rm axes}}\sin^2 q_\mu$ by the Clifford relations. At $q\ne0$, suppressing the argument,

$$
 \begin{aligned}
 W\|\phi\|^2+\rho\|D_0\phi+Uw\|^2
 &=(W+\rho F)\left\|\phi+\frac{\rho D_0^\dagger Uw}{W+\rho F}\right\|^2
       +\frac{\rho W}{W+\rho F}\|Uw\|^2 .
 \end{aligned}
$$

This proves (3). The zero mode is free in $\phi$ and has zero forcing. The field $\phi$ is complex, so there is no relation imposed between its opposite momenta.

For unit $w$ the color sum $\sum_{j\ {\rm colors}}L_j^\dagger L_j=2\,1_3$ and $\operatorname{tr}\Pi=3$ give the mean edge term $3/\hat q^2$. In $\mathbb E(U^\dagger U)$ the axis covariance is symmetric, so $\gamma_\mu\gamma_\nu$ contracts through its symmetric part $\delta_{\mu\nu}1_4$. Therefore

$$
 \mathbb E(U^\dagger U)
 =\frac{2}{\hat q^2}\left(\sum_{\mu\ {\rm axes}}
        \cos^2(q_\mu/2)\Pi_{\mu\mu}\right)1_{12}.
$$

This acts as a scalar even on complex vectors mixing spin and color. There is no further spin trace or Majorana factor. Inserting it into (3), adding the edge term, summing over all nonzero momenta and dividing by $n$ gives precisely (4).

For an independent finite-volume check take $\rho=1$ and let $k$ count nonzero momentum components. At $L=2$ every nonzero component is a Nyquist frequency. On the $4-k$ zero axes the half-angle cosine has square one and the projector has diagonal one. On the other axes the cosine vanishes. At $L=3$ a nonzero component has cosine square $1/4$ and projector diagonal $1-1/k$. The resulting normalized means are

$$
 \begin{aligned}
 L=2\qquad&
 \frac1{16}\sum_{\substack{1\le k\le4\\{\rm active\ axes}}}
 \binom4k\left(\frac3{4k}+\frac{4-k}{2k(1+2k)}\right)
 =\frac{15343}{26880},\\
 L=3\qquad&
 \frac1{81}\sum_{\substack{1\le k\le4\\{\rm active\ axes}}}
 2^k\binom4k\left(\frac1k+\frac{5-k}{3k(k+1)}\right)
 =\frac{2072}{3645}.
 \end{aligned}
$$

## Limiting constant and order of limits

Write $x_\mu=\sin^2(q_\mu/2)$, $X=\sum_{\mu\ {\rm axes}}x_\mu$ and $z=(X^2-\sum_{\mu\ {\rm axes}}x_\mu^2)/X$. At $q\ne0$,

$$
 \hat q^2=4X,\quad W=2X,\quad F=4X(1+z)\ge2W,\qquad
 \sum_{\mu\ {\rm axes}}(1-x_\mu)(1-x_\mu/X)=3-z.
$$

The second summand in (4) equals

$$
 \frac{\rho F}{W+\rho F}
 \left(\frac4F-\frac1{\hat q^2}\right),\qquad
 \frac4F-\frac1{\hat q^2}=\frac{3-z}{4X(1+z)}\ge0 .
$$

Thus the whole summand is bounded by $6/\hat q^2$. For a centered integer momentum label $\ell$ with $q=2\pi\ell/L$, $\hat q^2\ge16|\ell|^2/L^2$. Each shell of maximum coordinate magnitude $j$ contains at most $(2j+1)^4-(2j-1)^4=64j^3+16j$ points. For $0<|q|\le d$ the normalized sum is bounded by

$$
 \frac{6}{16L^2}
 \sum_{\substack{1\le j\le Ld/(2\pi)\\{\rm integer\ shells}}}
 \frac{64j^3+16j}{j^2}\le C d^2 .
$$

This includes the empty range. Away from the origin the Riemann sums converge at fixed $\rho$. Let $G_0,I_W$ be the integrals of $1/\hat q^2,1/F$ with measure $d^4q/(2\pi)^4$ on the Brillouin torus. The factor $\rho F/(W+\rho F)$ lies between $2\rho/(1+2\rho)$ and one. Hence the limiting mean lies between

$$
 3G_0+\frac{2\rho}{1+2\rho}(4I_W-G_0)
 \quad\text{and}\quad
 \alpha_*=3G_0+(4I_W-G_0)=2G_0+4I_W .
$$

This is the positive shift of the inverse propagator and the negative of $[g^2]m_{\rm crit}$ in the one-loop convention. Given $0<c<\alpha_*$ choose a fixed finite $\rho>0$ with $(4I_W-G_0)/(1+2\rho)<\alpha_*-c$. This choice gives a strict gap before the volume limit and is independent of the deletions.

## Deterministic restrictions and uniformity in (2)

Fix a unit $w$. Let $H$ map standard real face-metric coordinates to $P\dot B(A)w$ in the realification of the output. The linearized local shifts give a bound $C_\rho\|A\|$ in the ordinary link norm. Since the minimum nonzero $|\hat q|$ is $2\sin(\pi/L)\ge4/L$ for $L\ge2$, $\|H\|\le C_\rho L$. By (4), $\|H\|_{\rm HS}^2=\mathbb E\|P\dot B(A)w\|^2\le C_\rho n$, where the Hilbert–Schmidt norm is taken over real coordinates.

For input projection $Q$ and output projection $P'$ as in the proof, the two orthogonal decompositions give

$$
 \|H\|_{\rm HS}^2-\|P'HQ\|_{\rm HS}^2
 =\|H(1-Q)\|_{\rm HS}^2+\|(1-P')HQ\|_{\rm HS}^2 .
$$

Split $H$ on its input modes before multiplication by $Q$. The cutoff $|q|\le d$ respects the real structure. The low part has squared Hilbert–Schmidt norm at most $C_\rho nd^2$ by the shell bound. The high part has norm at most $C_\rho/d$. The discarded high input has real rank at most $C_0L^3$. For the discarded high output the image before $1-P'$ lies in the range of $P$, so its real rank after deletion is at most $2C_0L^3$. The factor two converts complex codimension to real codimension. No commutation with the frequency cutoff is needed. The squared norm of the sum of the two parts is at most twice the sum of their squared norms. The normalized loss is bounded by

$$
 C_{\rho,C_0}\big(d^2+L^{-1}d^{-2}\big)
 =2 C_{\rho,C_0}L^{-1/2}\qquad(d=L^{-1/4}).
$$

Deleting rows before minimization is also covered. For the complex space of deleted coordinates and deterministic drifts, minimization over its vectors allows arbitrary corrections in that space. The residual projects onto its orthogonal complement intersected with the range of $P$. The codimension lost inside that range is at most the dimension of the deleted space. At most $4L^3$ edge rows and $8L^3$ site rows touch wraps before multiplying by twelve components, so one may choose a fixed $C_0$ large enough.

If $\zeta$ is a real standard Gaussian in the full input, $Q\zeta$ has the prescribed restricted law. Real orthogonal diagonalization gives

$$
 \operatorname{Var}\!\left(n^{-1}\|P'HQ\zeta\|^2\right)
 =\frac{2}{n^2}\operatorname{tr}
    \left(\big[(P'HQ)^T(P'HQ)\big]^2\right)
 \le\frac{2\|H\|^2\|H\|_{\rm HS}^2}{n^2}
 \le C_\rho L^{-2}.
$$

Let $\eta>0$ be the limiting unrestricted mean minus $c$. The bias from this mean tends to zero uniformly, so it is at most $\eta/96$ eventually. The output is complex linear in $w$ for each draw. Test the Hermitian form on the twelve unit coordinate vectors and the normalized sums of two distinct vectors with relative phase $1$ or $i$. There are $12+2\binom{12}2=144$ tests. By Chebyshev and a union bound, the probability that any test deviates from the limiting mean by more than $\eta/48$ is at most $144\cdot96^2 C_\rho/(\eta^2L^2)$. On the remaining event each diagonal error is at most $\eta/48$ and each real or imaginary part of an off-diagonal error at most $\eta/24$. Therefore the operator norm error is at most $12\sqrt2\,\eta/24<\eta$. The minimum is strictly greater than $c$. This proves (2) uniformly over the preselected subspaces.

## Replay and scope

The pinned checker used 183 Clifford and color checks, 14,352 mode and minimization checks and 128 projection checks. The complex entries of the first routine are small Gaussian integers with exactly representable components. The remaining routines use rational arithmetic. I verified the three reference blobs against both commits and replayed the checker from the proof tree.

```sh
set -eo pipefail
base=e5ee1838c405d909faaca2b7bbe1d19eccd61a8a
rev=20b7a5532f6cb75a3385500875ca92f4181aba1e
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git show "$rev:$sub/check_wilson_residual_symbol_dec13.py" | python3 -I -B -
```

```text
Wilson residual symbol: 14663 exact checks
```

The periodic constant is a trial on the auxiliary cell. The physical antiperiodic seam remains unchanged. The result gives a supremum of failure probabilities over deterministic restrictions. It gives no simultaneous event against restrictions chosen from the draw, no transfer to the compact interacting measure, and no nonperturbative critical-mass determination.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
