# The complete overlap Fisher information grows on every link

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at B08.5.
Operator Li Botao. OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Input main **ba1835beb7e767f1e442527bc7bf276133d2f0f4**.

## 1. The original law and the conclusion

Take $N=32b$, $b=3^j$, $V=N^4$ and $\beta/\log N$ in a compact
positive interval. Keep the [smooth gauge product](gauge_weight.md),
positive Majorana exponent, periodic links and spatial spin, antiperiodic
time spin, all twelve coordinates per site and the complete terminal
coisometry $Q_b$ with all transported paths. The
[November involution and half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
give $D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$ with
$\operatorname{Re}D=D^*D$ on the admitted support $H^2\ge1/2$.

Use [the translated origins (1)–(7)](overlap_mark_origin_average_dec17.md)
with uniform counting probability in $s$ and product Haar in $U$.
At relative **polynomial** strength $0\le u\le1$ take the complete
density $p$ of [the Haar calculation (1)–(2)](overlap_mark_zero_cutoff_dec18.md).
In [the terminal polynomial (1)–(2)](terminal_quadratic_response.md)
this means $x=2\sqrt u/(b+1)$, $P=Q_b^*Q_b$ at $s$, $l=3\cdot32^4$ and
$$
 p=\left(\prod_{\substack{f\\\mathrm{faces}}} W_\beta(U_f)\right)
    (1-x)^{2l}\operatorname{Pf}\!\left(C[D+xP/(1-x)]\right).
$$
Denote its normalized expectation by $E_u$ and its integral by $Z_u$.
For any constant combination $X$ of gauge link derivatives let
$I_X=E_u[(X\log p)^2]$ on $p>0$, with density-weighted zero
extension. The result below holds also for the gauge marginal with
the origins summed **before** taking the logarithm.

Use the [unit three-sphere metric](original_collar_one_link_connected.md)
on $SU(2)$. At each positive link $e=(y,\mu)$, let $X_e^i$ act by
left multiplication by $\exp(t\,\mathrm i\sigma_i)$, where $\sigma_i$
are the three Pauli matrices. For a single link one has, uniformly in $u$,
$$
 \boxed{\displaystyle
     \liminf_{j\to\infty}\ \inf_{u,e,i}\ \frac{I_{X_e^i}}{\beta}
               \ \ge\ 6 .}                                         \tag{1}
$$
A generator of fundamental norm $1/2$ therefore gives $3/2$ in (1).
More generally, write $X$ for the sum of the left derivatives with
fixed real Lie algebra velocities $B_\mu(y)$ in that metric. There are
numbers $\epsilon_N\downarrow0$ independent of the velocities and $u$ with
$$
 \boxed{\displaystyle
 \frac{I_X}{\beta}\ \ge\
 \sum_{\substack{y\\\mathrm{sites}}}
 \left[(7-\epsilon_N)\sum_{\substack{\mu\\\mathrm{axes}}}|B_\mu(y)|^2
       -\left|\sum_{\substack{\mu\\\mathrm{axes}}}B_\mu(y)\right|^2
 \right]\ \ge\
 (3-\epsilon_N)\sum_{\substack{e\\\mathrm{positive\ links}}}|B_e|^2 .} \tag{2}
$$
Thus the complete $I_X+H_X\le C\beta^{-3/50}$ proposed in
[§5 of #627](overlap_strength_mark_dirichlet_dec17.md) and
[(15) of #628](overlap_mark_zero_cutoff_dec18.md) is impossible for
even one unscaled physical link in the translated law. For a fixed
origin the same obstruction applies to a **uniform** bound over all
links, by averaging over translations. The calculation concerns the
complete Haar density. It imposes no such lower bound on a **relative**
score, or on the mark derivative.

## 2. Transfer of the local loop law through the strength interval

At each $s$ the fermionic polynomial has nonnegative coefficients in $u$
by the untwisted quartet calculation, including the detected kernel
residues. In particular $Z_u\ge Z_0$ and $p(u)\le p(1)$. In the scalar
convention above $0\le\log(Z_1/Z_0)=o(V)$ at both $\beta$ and
$(1-t)\beta$ for fixed $t<1$, by
[the real-contour bound in §1 of #640](overlap_thermal_chart_dec19.md)
and Cauchy–Schwarz in pure gauge probability. The comparison there
uses the same $x=2/(b+1)$ and gives the upper bound $CV\beta^{-53/50}$
in the logarithm. All $s$ give the same integral by moving the seam
by site signs. Equivalently one may use the common leading free pressure
in [the energy calculation](running_energy_law.md).

Let $E$ be the sum of the $6V$ fundamental deficits
$1-\operatorname{Tr}(U_f)/2$. The pressure squeeze at the two couplings
gives, for each $t<1$,
$$
  V^{-1}\log E_u e^{t\beta E}\longrightarrow -\tfrac92\log(1-t),
  \qquad \beta E_u[E]/V\longrightarrow9/2 .
$$
Indeed the removed scalar is $e^{6\beta V}w(1)^{6V}$, and the second
limit follows by taking the two secants at zero. These limits hold for
every sequence of strengths. Every exceptional event for a bounded
Lipschitz conjugation-invariant local loop **site average** of probability
at most $e^{-cV}$ in the full endpoint law has probability at most
$e^{-cV} Z_1/Z_0$ at $u$. Thus the Gaussian limit of
[the local loop theorem (1)–(3)](running_local_wilson_law.md)
holds for each such average. Translation invariance of the enlarged
law transfers its expectation to a single site. Global conjugation
averages any bounded Lipschitz test at the site to an allowed one.

For each of the six orientations the lower limit of the mean scaled
deficit is at least $3/4$ by truncation. Their sum tends to $9/2$,
so each mean tends to $3/4$ and the scaled deficits are uniformly
integrable. The square norm of every fixed finite sum of scaled
plaquette chords at the site is bounded by a fixed multiple of their
summed scaled deficits, including translates and inverses. This proves
convergence of all the second moments used below. No estimate on the
normalized terminal ratio at order one entered this transfer.

## 3. Six incident faces and the score

Put $G_e^i=X_e^i E$. Choose each incident plaquette orientation and
base so that its product starts with the positive link $e$.
Its contribution to $G_e^i$ is
$-\operatorname{Tr}(\mathrm i\sigma_i U_f)/2$. This is precisely
component $i$ of the imaginary quaternion part in the unit metric.
In particular
$$
 (X_e^i)^2 E=\sum_{\substack{f\ni e\\\mathrm{faces}}}
                     \operatorname{Tr}(U_f)/2 .
$$
To evaluate all covariances, take one tail $y$ and one color $i$.
Use the local loop theorem's $B$ here for the real edge-to-face curl and $\delta_e$ for the unit edge current. The filling for
the six signed faces is $B\delta_e$. Its combined edge current is
$B^*B\delta_e$. In Fourier variables, writing $d_\mu=e^{ik_\mu}-1$,
the symbol of $B^*B$ is $|d|^2 1-dd^*$, so
$(B^*B)^2=|d|^2 B^*B$. The zero momentum has measure zero.
The covariance formula of that theorem therefore gives
$$
 \lim_{N\to\infty}\beta E_u[G_e^i G_{e'}^i]
  =\langle B\delta_e,B\delta_{e'}\rangle
  =
 \begin{cases}
  6 & e=e',\\
 -1 & e\ne e'\ \text{with the same tail}.
 \end{cases}                                                        \tag{3}
$$
Distinct outgoing axes meet on one face with opposite boundary
signs. In the local limit all six face products are based at the
same site, as required for their joint color coordinates.

For the mixed derivative $X_e^i G_{e'}^i$ the same limit without
the factor $\beta$ follows by direct differentiation at flat links.
In detail, on their one common face for distinct outgoing axes the
product based at $y$ is $U_e R U_{e'}^{-1}$ up to inversion. If both
links vary, cyclicity puts the two generators together with opposite
signs. Hence the mixed derivative of its deficit is exactly
$-\operatorname{Tr}(U_f)/2$. For the diagonal use the preceding
six-face identity. The limits of these traces follow from §2.

Set $S_e^i=X_e^i\log p$ where $p>0$. On the closed support the gap
and the smooth flat extension of the gauge weight give a smooth
nonnegative density on the whole product group. The zero extension
outside a gap neighborhood is smooth since the closed support lies
inside that neighborhood. At density zeros $Xp=0$, and the
[one-dimensional Taylor bound (12)](overlap_mark_zero_cutoff_dec18.md)
ensures finite Fisher information at each cutoff. Haar integration by
parts consequently gives
$$
 E_u[S_e^i G_{e'}^i]=-E_u[X_e^i G_{e'}^i].                           \tag{4}
$$
For $S$ and $G$ alike the three components transform by the adjoint at
the tail. Invariance under independent gauge rotations at different
sites kills every cross-tail covariance exactly. At one site invariance
under the common rotation gives a scalar color matrix on each pair of
axes. These statements hold for both choices of density in §1.

For any fixed velocities use the nonnegative square
$E_u[(X\log p+\beta XE)^2]$. Expanding it with (3)–(4) gives (2)
because the limiting four-axis matrix at every site has diagonal six
and all off-diagonal entries minus one. Its eigenvalues are three on
the constant vector and seven on its orthogonal complement. The
error is the operator norm error of a **single** four-axis matrix,
uniform in $u$ by §2. The second inequality of (2) uses
Cauchy–Schwarz in the four axes. Taking a single nonzero coefficient
gives (1). Field-dependent gauge rotations of the velocities do not
fall under (2).
