# Uniform local tails inside Wilson current columns and narrow spectral intervals

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

## 1. Measures on the two cuts

Keep the full setting of [charged curvature (1)–(6)](wilson_charged_curvature_dec13.md)
**d5e40b9498fc15633fd38715fa6cfcecc1bba5a8**
and [kinetic cut (1)–(6)](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad**.
Here $V_s=N^3$, $\beta=4/g^2$ with $\beta/\log N$ in a
fixed compact positive interval, $|m|\le1/2592$, $Z_N$
is the original signed integral with periodic space and
gauge links, antiperiodic spin time. Use $G=B^{1/2}K^{1/2}
=U T^{1/2}$, $T=G^\dagger G$, $T'=GG^\dagger$ and
$\rho=T^N/Z_N$, $\rho'=(T')^N/Z_N$. The spatial multiplication
$B$ and convolution $K$ include the whole Fock and gauge
spaces, with physical Gauss restriction for the transfers.

Use any of the following potential columns $\Psi$, together
with the kinetic column $\Xi=U^\dagger\Psi$. The right
indices are spectators.

* Take $\Psi=(\rho')^{v/(2N)}R(z)(\rho')^{(N-v)/(2N)}$
  or its adjoint. Here $R(z)$ is the centered sheet for
  any unit polarization of the eight original electric and
  magnetic outputs with spatial profile $N^{-3/2}/g$. The
  real separation lies in $\delta N\le v\le(1/2-\delta)N$
  for fixed $0<\delta<1/6$. The original clocks $N/3$
  and their fixed shifts are included for large $N$.
* Take the two-weight interval columns and their adjoints
  of charged curvature §1, with intervals in a fixed
  compact set of signed energies and squared norm at least
  $e^{-C_0N}$. We also allow a fixed finite direct sum with
  this bound on its total squared norm.
* Take either parity column from the same theorem.

For any fixed bounded real $r$ use the shifted column
$\Psi^{[r]}=(T')^r\Psi(T')^{-r}$, defined by multiplying
the $ij$ entry in transfer coordinates by $e^{-r E_{ij}}$
for $E_{ij}=-\log(\lambda_i/\lambda_j)$,
$\lambda_i$ the eigenvalues of $T'$. The shift on
$\Xi^{[r]}=U^\dagger\Psi^{[r]}$ uses $T$ on the left
and $T'$ on the right. We include such shifts in the
three classes. In the first class they change $v$ by
$2r$ before taking an adjoint, or by $-2r$ for the
adjoint case, with an immaterial decrease of $\delta$.

Use probabilities from squared column norms divided by
the full squared Hilbert–Schmidt norm. On $\Psi$ measure
the deficit $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$
of any spatial plaquette and on $\Xi$ measure the
doubled spin $l_e$ of any spatial link. Then for fixed
constants $C,c>0$,

$$
 \boxed{\displaystyle
    \mathbb E_\Psi e^{c\beta E_f}
       +\mathbb E_\Xi [e^{c l_e}\mathbf1_{\{l_e>A\beta\}}]
       +\mathbb E_\Xi e^{c\min(l_e^2/\beta,l_e)}
       \le C }                                                       \tag{1}
$$

for some sufficiently large fixed $A$, where the indicator
is inside the middle expectation. In particular all fixed
moments of the scaled face chord $\sqrt{2\beta E_f}$ and
$(l_e+1)/\sqrt\beta$ are bounded. For every direction of $e$,

$$
            \mathbb E_\Xi\frac{l_e(l_e+2)}{\beta}
                         =\frac32+O(\sqrt\eta),\qquad
            \eta=\frac{1+\log\beta}{\lfloor\beta^{1/12}\rfloor}.     \tag{2}
$$

## 2. Removing the inverse signal from one transfer step

For the Schatten exponent $q=2N/(N-1)$ the key estimate is

$$
 \boxed{\displaystyle
 \|(\rho')^{-1/(2N)}\Psi\|_q
     =\|\rho^{-1/(2N)}\Xi\|_q\le C\|\Psi\|_2 .}                       \tag{3}
$$

The right side includes the size of the actual signal.
To prove this first choose a small **fixed** $a>0$ and
establish
$\|(\rho')^{-a}\Psi\|_{1/(1/2-a)}\le C e^{CN}$.
In the first class this follows with constant bound by
[the two-sided placement (6)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**,
choosing $a<\delta/4$ and $a\le1/8$. Both exponents
left on the sheet exceed $2/N$ eventually. For intervals
apply §2 of charged curvature with initial two exponents
$1/4-a,1/4$ and the same multiplier (3) there times
$e^{-r E_{ij}}$. Its total variation on the compact
energy range is bounded by $C e^{CN}$, including endpoint
jumps. The required exponent lies in $[2,4]$. The parity
case uses a commuting projection and a density power alone.

For the first class, [the full threshold (2)–(4), §4](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
bounds the squared norm below by $e^{-C N}$. The proof
covers real $v$ by tilting the nearest integer by
$e^{-(v-\lfloor v\rfloor)E_{ij}}$ on the column weights.
Indeed §4 there gives concentration at
$E_*=|\log(1+m)|$ with vanishing tails even after each
fixed exponential weight in the distance from $E_*$.
Thus a bounded shift changes the squared norm by a
factor bounded above and below. For the interval case
the same comparability follows from the bounded energy
range. For parity use charged curvature §4 and the odd
probability bound of the threshold.

Interpolate $(\rho')^{-az}\Psi$ between real parts zero
and one, with exponents $2$ and $1/(1/2-a)$ respectively,
at $\theta=1/(2Na)$. Imaginary powers are unitary on
the physical space. This gives

$$
 \|(\rho')^{-1/(2N)}\Psi\|_q
  \le\|\Psi\|_2^{1-\theta}(Ce^{CN})^\theta
  \le C'\|\Psi\|_2 .
$$

For example apply three-lines on finite transfer compressions
paired with a dual matrix of unit $q'$-norm, $1/q+1/q'=1$,
raising its nonzero singular values to $q'(1/2+az)$
in the bilinear trace pairing. Both boundary dual norms
are one. The uniform bound passes to the matrix-entry
limit by Schatten duality. This constructs the inverse
power on the column with no inverse bound on the whole
space. The polar relation proves the equality in (3).

## 3. Sparse and single-bond estimates

Write $D$ for either $T'$ or $T$, and $X$ for the
corresponding $\Psi$ or $\Xi$. For any bounded positive
measurement multiplier $W$ on that cut, Hölder and (3)
give

$$
 \mathbb E_X W
 \le C\left[\operatorname{Tr}(W^{1/2}D W^{1/2})^N/Z_N\right]^{1/N}.
                                                                         \tag{4}
$$

In the kinetic case take the projection onto $l_e\ge j$
for $j\ge A\beta$. The bracket to power $1/N$ equals
$\|G\mathbf1_{\{l_e\ge j\}}\|_{2N}^2/\|G\|_{2N}^2$.
Use [static iteration (4)](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**
with empty static and deleted sets and period $N$.
This proves the uniform bound $C e^{-c j}$ on the
single-bond probability at every such $j$.

To treat spatial deficits and the remaining spins,
the left marginal of $X$ is spatially translation invariant.
Indeed the constant spatial profile commutes with simultaneous
translations, as do the transfer, parity and the polar
unitary. Each interval mask depends only on the two
eigenvalues, so also preserves this covariance, even
within degenerate spaces. Thus for the event $E_f\ge r$
or $l_e\ge j$ in one orientation, its probability $P_X$
is independent of the origin.

Select the $n^3$ origins of the [unequal slabs (3)–(5)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**
with $n=2\lfloor N/8\rfloor$. Take $W$ to be the product
of one plus the respective projection on all these
origins. They commute on the indicated cut. By scalar
Jensen and (4), then the replicated partition bound of
that proof before taking its tangent,

$$
 n^3P_X\log2\le\log\mathbb E_X W
    \le C+C N^2+n^3\log(1+C p),
$$

where $p=e^{-\beta r/2}$ or
$p=\sum_{\substack{l\ge j\\\mathrm{doubled\ spins}}}
(l+1)^2\lambda_l(\beta)$, respectively. Therefore
$P_X\le C(p+1/N)$. In the second case
$p\le4e^{-j\log(1+j/\beta)/16}$ by that same proof.
Since $\beta\le B_0\log N$ and $r\le2$ or $j\le A\beta$,
the $1/N$ term is at most $e^{-c\beta r}$ or
$e^{-c j^2/\beta}$ respectively for sufficiently small $c$.
Together with the single-bond estimate this proves (1)
after integration and decreasing $c$. The constant loss
in (3) permits the single-bond step where the sparse
surface cost alone would leave a nonintegrable tail.

## 4. The local kinetic constant

For the modified columns all hypotheses used in the
kinetic cut estimates (3)–(5) hold. In (2) there the
$CN$ cost can now be replaced by $C$ by (3) here.
Thus (5) there and translation invariance give
$\mathbb E_\Xi u_{l_e}=3/4+O(\sqrt\eta)$ in each
direction, using both signs at absolute parameter
$\sqrt\eta$. Here $u_l=\log[\lambda_0(\beta)/\lambda_l(\beta)]$.
The adjacent bounds in that proof, using
$0\le x-\operatorname{arsinh} x\le x^3/6$, yield for all $l$

$$
     \left| u_l-\frac{l(l+2)}{2\beta}\right|
          \le C\left(\frac{l+1}{\beta}
                            +\frac{(l+1)^4}{\beta^3}\right).
$$

Equation (1) makes its expectation $O(\beta^{-1/2})$.
This proves (2). Precisely the same factorization in
charged curvature (4)–(5) gives its spatial patch
second moment $3w^TPw+O(\sqrt\eta)$ on all the columns
here by translation. No spectral cutoff is used to
change a physical readout.

[Exact checks](check_wilson_charged_tails_dec13.py)
test the shifted powers, the interpolation cost, repeated
projections and translation count. The local estimates
do not compare opposite spin assignments of a separated
physical current.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
