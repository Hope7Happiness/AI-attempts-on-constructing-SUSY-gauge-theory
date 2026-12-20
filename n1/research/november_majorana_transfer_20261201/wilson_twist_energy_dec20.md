# Flat Wilson vacuum cost at closing spatial gap

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Input main
**d6806aaa503ba15f19d2b88d72c5a8fe678c0e01**.

Use [the rotation (1)–(4)](wilson_twist_frame_dec20.md)
at **a8d7cc2ff86888c889d0a8682e433522ee9b2ab5**. Keep
$A=N^2$, $L=\lfloor\beta^{1/32}\rfloor$, $V_s=N^3$,
and the same real masses $m\in J\Subset(-1,\infty)$.
We calculate the spatial relative logarithm needed in
[the kinetic inequality (1)](wilson_twist_kinetic_dec20.md).
The cost in the flat vacuum will be at most $C_J A/L$.
The momentum estimate uses all three directions even
for a single changed sign.

## 1. The scalar and quadratic parts

For any spatial links write $S_4(U), S_\eta(U)$ for the
one-body conjugations by the corresponding densities,
and $R(U)$ for the inverse of the column rotation in
[frame §4](wilson_twist_frame_dec20.md). Thus the conjugation
by the positive relative operator $X$ of kinetic (1) is
$$
 \begin{aligned}
  S_X&=1+Y(U),\\
  Y(U)&=S_4(U)^{-1/2}\Delta(U)S_4(U)^{-1/2},\\
  \Delta(U)&=R(U)^\dagger S_\eta(U)R(U)-S_4(U).
 \end{aligned}                                                       \tag{1}
$$
The factors multiply in reverse order on a column. Their
norms and inverse norms are bounded uniformly on the **one-body**
space by the [canonical product (1),(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md).
Consequently all eigenvalues of $S_X$ stay in a compact
positive interval depending only on $J$.

Write $\Psi$ for the column of canonical operators $c$ then
$(c^\dagger)^T$. With $\operatorname{tr}$ the ordinary
matrix trace on the displayed one-body slots,
$$
 \begin{aligned}
 \log X&=\tfrac12\operatorname{tr}(\log B_{m,\eta}-\log B_{m,4})1
               -\tfrac12\Psi^\dagger(\log S_X)\Psi,\\
 \left|\operatorname{tr}(\log B_{m,\eta}-\log B_{m,4})\right|
                 &\le C V_s e^{-cN}.
 \end{aligned}                                                       \tag{2}
$$
Here $B_{m,\eta}$ acts on the six annihilation slots at
each site. Indeed taking adjoints pairs each positive
eigenvalue $e^\lambda$ of $S_X$ with $e^{-\lambda}$.
For each eigenrow $a$ with $\lambda>0$ its pair contributes
$\lambda(1-2a^\dagger a)/2$ to the quadratic operator in
(2), with commutators $\lambda a,-\lambda a^\dagger$ on
the two rows. The zero-logarithm rows anticommute with
both by orthogonality. These are the commutators of $\log X$
by taking matrix elements in the positive eigenbasis of
$X$. The difference thus commutes with the full canonical
algebra and is scalar. The quadratic operator has zero
ordinary Fock trace by the flip $a+a^\dagger$ for each pair.

For the scalar use the log determinant divided by Fock
dimension. In [canonical pressure (2)](wilson_signed_pressure_dec12.md)
the two pairing exponentials are triangular with unit
diagonal in occupation order. Each eigenvalue of $B_m$
occurs on precisely half the patterns as an unoccupied
factor. The unitary and its adjoint in $X$ cancel in the
determinant. This gives exactly the scalar in (2).
In $\log B_m$ expand about $(m+4)1$. The shift part
divided by $m+4$ has norm at most $3/(m+4)<1$.
Traces through degree $N-1$ coincide because a closed
walk changing sign must wind and has length at least $N$.
Bound the remaining two series by their geometric tails.
This proves (2) for actual links, including every wrap.

## 2. The linear term at identity links

At identity links abbreviate $\Delta(1),Y(1)$ by
$\Delta_0,Y$, and use $S,S_\eta,Q$ of frame §1.
The empty state $\omega_{\rm vac}$ of the free annihilation
rows of $S$ with eigenvalues exceeding one has covariance
$\omega_{\rm vac}(\Psi_j^\dagger\Psi_i)$ equal in entry
$i,j$ to the projection $(1-Q)/2$ by
[free modes (4)–(6)](../joint65_20261211/wilson_fock_limit_dec12.md).
There are no zero energies on this input grid. Since
$\operatorname{tr}\log S_X=0$, the vacuum contribution
from the quadratic operator in (2) is
$$
 \begin{aligned}
 \tfrac14\operatorname{tr} Q\log(1+Y)
     &=\tfrac14\operatorname{tr} Q S^{-1}\Delta_0+O_J(A/L),\\
 \|\log(1+Y)-Y\|_1
     &\le C_J\|Y\|_{\rm HS}^2\le C_J A/L.                             \tag{3}
 \end{aligned}
$$
The subscript one denotes trace norm. This uses the scalar
Taylor estimate on the common spectral interval, (1) and
frame (4). We prove
$$
                 |\operatorname{tr} Q S^{-1}\Delta_0|
                                    \le C_J A/L .                    \tag{4}
$$
A trace norm estimate on $\Delta_0$ alone would lose a
power of $L$ here.

Let $g(s)=|\log s|$, $f(s)=g'(s)=\operatorname{sign}(\log s)/s$
for $s\ne1$. For input eigenvalue $s\ne1$ and target
eigenvalue $t$ in the common compact interval,
$$
   |g(t)-g(s)-f(s)(t-s)|
                    \le C_J\min\{1,|s-t|^2/|s-1|\}.                \tag{5}
$$
On the same side of one use bounded second derivative.
Across one use Lipschitz continuity and $|s-t|\ge|s-1|$.
The constant bound holds on the entire interval.

Take orthonormal eigenvectors $u,v$ of $S,S_\eta$,
respectively, with the indicated eigenvalues and momenta
$k,q$. Weight the left side of (5) by $|v^\dagger R u|^2$
and sum over both bases. Unitarity gives the bound on
$$
 \left|\operatorname{tr}(g(S_\eta)-g(S))
                -\operatorname{tr} f(S)\Delta_0\right| .             \tag{6}
$$
For the upper bound split the amplitude into $R-R_0$ and
$R_0$, using twice each square. The first part costs
$C_J\|R-R_0\|_{\rm HS}^2\le C_J A/L$ by frame §3 and the
constant bound in (5). The second part has a simple action
on each input plane wave.

## 3. Momentum transfer and the grid error

Write $u(x)=V_s^{-1/2}e^{\mathrm i k\cdot x}u_k$,
$\|u_k\|=1$. Since $Qu=\pm u$,
$R_0u(x)=e^{\pm\mathrm i\theta(x)}u(x)$.
On the difference grid $\nu=q-k$ define the coefficients
$$
 h_\pm(\nu)=\frac1{V_s}\sum_{x\ {\rm sites}}
                  e^{-\mathrm i\nu\cdot x}e^{\pm\mathrm i\theta(x)} .
$$
The same grid works for all $k$. With $|\nu|$ measured
in the principal cube,
$$
 \sum_{\nu\ {\rm differences}}|\nu|^2|h_\pm(\nu)|^2
 \le \frac C{V_s}\sum_{e\ {\rm spatial\ bonds}}
     |e^{\pm\mathrm i\theta(y)}-\eta_e^{\rm rel}
                                  e^{\pm\mathrm i\theta(x)}|^2
 \le \frac{C A}{L V_s}.                                              \tag{7}
$$
Here $e$ goes from $x$ to $y$ and $\eta_e^{\rm rel}$
is the product of the two spin signs on it. Parseval
applies to these differences because their relative
boundary conditions are exactly the shifts of the
difference grid. Use $|\nu_i|\le(\pi/2)|e^{\mathrm i\nu_i}-1|$
and the seam cancellation in frame §2.

All twelve target rows at $q$ diagonalize the **same**
matrix symbol $S(q)$ as the input symbol at that point.
By [free symbol (4)](../joint65_20261211/wilson_fock_limit_dec12.md)
it is smooth and periodic with uniformly bounded derivatives
through order two. Hence
$$
 \begin{aligned}
 \sum_{v\ {\rm at}\ q}|s-t|^2|v^\dagger R_0u|^2
   &=|h_\pm(q-k)|^2\|(S(q)-S(k))u_k\|^2\\
   &\le C_J |q-k|^2 |h_\pm(q-k)|^2 .
 \end{aligned}                                                       \tag{8}
$$
This computation permits $t=1$ on the target. On the
input $|s-1|\ge c_J |k|$ and the shell count in frame §1
gives $\sum_{k\ {\rm momenta}}1/|k|\le C V_s$.
Applying (7)–(8) to the second bound in (5) now bounds
(6) by $C_J A/L$.

Finally $\operatorname{tr}g(S(k))=12 E_m(k)$. Write
$w(k)=2(\cosh E_m(k)-1)$, the smooth nonnegative scalar
of [free symbol (4)–(5)](../joint65_20261211/wilson_fock_limit_dec12.md).
It has bounded second derivatives, $|\nabla w(k)|\le C_J|k|$
and $w(k)\ge c_J|k|^2$. Thus
$E_m(k)=2\operatorname{arsinh}(\sqrt{w(k)}/2)$ is uniformly
Lipschitz with second derivatives bounded by $C_J/|k|$
off zero, by differentiation and continuity at zero.
In a centered cube of width $2\pi/N$ around a momentum
$k$ with $|k|\ge4\pi/N$ the linear part integrates to
zero and the difference of center and average is bounded
by $C_J/(N^2|k|)$. On the bounded number of remaining
cubes use $C_J/N$. The shell count on either grid away
from zero gives total error $C_J N$. Comparison with the
common normalized momentum integral multiplied by $V_s$
therefore yields
$$
         |\operatorname{tr}(g(S_\eta)-g(S))|\le C_J N .
$$
Since $L\le N$ and $f(S)=QS^{-1}$, (6) proves (4).
Equations (2)–(4) give
$$
                |\omega_{\rm vac}(\log X(1))|\le C_J A/L .           \tag{9}
$$
This is an estimate at identity links in the free empty
state. Replacing the links and the state at the same
surface scale requires additional estimates.

[Finite checks](check_wilson_twist_energy_dec20.py) test the
trace factor, quadratic sign, tangent remainder, the
two-grid difference and the weighted eigenvector identity.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
