# The cost of each spin character in an original Wilson minor

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[All-period comparison (3)–(9)](wilson_subpole_every_period_dec12.md)
**1a46a3cc578d25f6d10469351ebf4d58108e17f5**.
[Length-marked inverse (2)](wilson_pairing_range_dec12.md)
**af4d7105ce10de3bee88dcba481de306d55a5523**.
[Weighted row estimate (3)](../joint65_20261211/physical_1212/wilson_band.md)
**d152e8df3d961f48290fc686910e7206d4c9eae9**.

## 1. Cost with prescribed seam crossings

Take every sufficiently large integer $N$, $\beta=4\log N/K$
for fixed $K>0$, $-b/\beta\le m\le m_1$ for fixed
$0<b<b_{\rm pole}$ and $m_1>0$. Keep $d\mu_\beta$ and
all original spin partitions $Z_\eta$ of the all-period
comparison. Place the four seams at the same fixed cuts
for all choices of signs $\eta_\mu=\pm1$.
At fixed gauge links use the ordered undivided
[minor (4)](wilson_signed_source_moments_dec12.md)
$I_m^\eta(H)$, **before** division by a comparison
Pfaffian. At zero rows this is the oriented vacuum
$p_m^\eta$. Take $2k$ full rows, $0\le k\le6N^4$,
and the cost $\rho(H_i)=\min(\|H_i\|_{4/3},\sqrt\beta\|H_i\|_2)$
with Euclidean norm at each site. Rows and a scalar
spectator $f$ may be arbitrary measurable functions of
the links, common to all spins.

For a subset $S$ of the four directions take the
character $\chi_S(\eta)=\prod_{\mu\in S}\eta_\mu$.
Let $L_S$ be the least total length of paths pairing
the row supports, **together with** any number of
closed walks, such that the directions crossed
oddly at the seams in the whole collection are
exactly $S$. Each row supplies one endpoint in its
support. Count actual hops with multiplicity. Set
$L_S=+\infty$ for a zero row. The minimum over $S$
is the previous unconstrained pairing cost $L_*$.
With no rows, $L_S=N|S|$ by lifting each closed walk.

Uniformly in the degree, for any reference spin $\eta'$,

$$
 \boxed{\displaystyle
 \frac1{Z_{\eta'}}\int |f|\,
 \left|\frac1{16}\sum_{\eta\ \mathrm{spin\ choices}}
            \chi_S(\eta) I_m^\eta(H)\right|\,d\mu_\beta
 \le 4 C_1^k\sup_U\left(
     |f| e^{-\kappa L_S/\beta}\prod_{i=1}^{2k}\rho(H_i)
                      \right).}                                    \tag{1}
$$

Here $\kappa>0$ and $C_1$ depend only on the regime.
The same bound holds for a single minor with $L_*$.
For any two spin choices the vacuum therefore satisfies

$$
 \frac1{Z_{\eta'}}\int |p_m^\eta-p_m^{\eta'}|\,d\mu_\beta
      \le C e^{-\kappa N/\beta},
 \qquad
 0\le \frac{\operatorname{Tr}[(1-\Pi)T^N]}
                    {2\operatorname{Tr}T^N}
        \le C e^{-\kappa N/\beta}.                                  \tag{2}
$$

Indeed inverting the sixteen characters cancels the
empty character. The second bound follows from changing
only the time sign in the physical thermal partition,
using [the original transfer and parity $\Pi$](wilson_signed_pressure_dec12.md).
For rows away from the cuts a nonempty $S$ also has
$L_S\ge\min(N,2d+1)$ if every row support is at
distance at least $d$ from both ends of every seam
bond in $S$. A path crossing such a bond has to reach
it and return to the supports, or a closed walk must
wind. This gives a comparison for sources in a common
interior chart.

## 2. Mark the positive vacuum and its inverse at once

At fixed links use the same random selection $P$ of boxes
for all spin signs, as in the all-period proof. For this
calculation write $D_{\rm lift}^\eta=D_m^\eta+h$, where
$h$ is its scalar increase on $M$ sites,
$0\le h_x\le a_0/\beta$. Write $P_{\rm lift}^\eta>0$
for just the oriented Pfaffian, omitting the scalar in
(4) there. The singular values of the lift belong to
$[d_0,B]$ with $d_0=1/(A_0\beta)$ for fixed $A_0\ge1$
and $B>14+m_1$ fixed. By (4), (7)–(9) of that proof,

$$
 \frac1{Z_{\eta'}}\int\mathbb E_y\left[
      P_{\rm lift}^{\eta'}e^{uM/\beta}\right]d\mu_\beta
 \le 2                                                              \tag{3}
$$

eventually for each fixed $u\ge0$. Here $\mathbb E_y$
is the conditional finite average over selections.

Use $X_\eta=(D_{\rm lift}^\eta)^\dagger D_{\rm lift}^\eta$,
$Y_\eta=(2X_\eta-(B^2+d_0^2)1)/(B^2-d_0^2)$ and
$q=(B-d_0)/(B+d_0)$. The Chebyshev polynomial
$T_j(\cos\theta)=\cos(j\theta)$ has norm at most one
on $Y_\eta$. Write a length variable $z$ into the
logarithm of the ratio to a **fixed** reference spin,

$$
 A_\eta(z)=\frac12
 \sum_{\substack{j\ge1\\\mathrm{logarithm\ series}}}
 \frac{(-1)^{j-1}q^j z^{2j}}{j}
  \operatorname{Tr}\big[T_j(Y_\eta)-T_j(Y_{\eta'})\big].
$$

At one, $\exp A_\eta(1)=P_{\rm lift}^\eta/P_{\rm lift}^{\eta'}$,
since $\log P_{\rm lift}^\eta=\operatorname{Tr}\log X_\eta/4$
and $X_\eta$ at $Y_\eta=\cos\theta$ has scalar value
$(B+d_0)^2|1+q e^{i\theta}|^2/4$.
Each trace is a sum over closed walks of at most $2j$
hops. Terms with $2j<N$ cancel. On $|z|\le e^{\kappa/\beta}$
take $\kappa\le 1/(2A_0 B)$, so $q|z|^2\le e^{-1/(A_0B\beta)}$.
Thus

$$
 |A_\eta(z)|\le C N^4(\beta/N)e^{-N/(2A_0B\beta)},
 \qquad |\exp A_\eta(z)|\le 2                                       \tag{4}
$$

eventually. An $\eta$-dependent walk contributes its seam
character. The reference terms are constants in $\eta$,
so they cost no crossings. On expanding the exponential
each power has a character accounted for by closed walks
of total length at most that power.

For the inverse write $\mathcal H=\gamma_5D_{\rm lift}^\eta$,
Hermitian, and $B_1=W+\beta^{-1}1$ at the same seam.
The zero-tilt argument of the weighted row proof applies
since $\operatorname{Re}D_{\rm lift}^\eta\ge W-b/\beta$.
In detail, for $u=(D_{\rm lift}^\eta)^{-1}v$,

$$
 \|B_1^{1/2}u\|^2\le
  |\langle u,v\rangle|+(1+b)\|u\|^2/\beta .
$$

First bound $\|u\|\le A_0\beta\|v\|$ and use the same
calculation on the adjoint. Then put $v=B_1^{1/2}w$
and use the adjoint bound $\|u\|\le C\sqrt\beta\|w\|$
and $|\langle u,v\rangle|\le\|B_1^{1/2}u\|\|w\|$.
Since $B_1$ commutes with chirality,

$$
 \|B_1^{1/2}\mathcal H^{-1}\|\le C\sqrt\beta,\qquad
 \|B_1^{1/2}\mathcal H^{-1} B_1^{1/2}\|\le C,\qquad
 \|H_i B_1^{-1/2}\|\le C\rho(H_i).
$$

The last estimate uses the [unit-cube Sobolev proof §5](../joint65_20261211/seventy_1212/wilson/README.md)
on the scalar modulus, valid without tiling or parity
restrictions since the interpolation is on every unit
cube, the spin signs are isometries and $\beta\le N^2$.

Take the least odd $n\ge2BA_0\beta$ and reduce $\kappa$
so that $e^{\kappa n/\beta}\le4/3$. As in the length-marked
inverse proof, use

$$
 R(x)=(-1)^{(n-1)/2}\frac{T_n(x/B)}{n x/B},
 \qquad K_\eta(z)=
 \sum_{\substack{j\ge0\\\mathrm{geometric\ series}}}
 z^{n(j+1)}\left[\frac{1-R}{x}R^j\right](\mathcal H)
                              \gamma_5 C^{-1}.
$$

Here $R(0)=1$, and on the spectrum $|R|\le1/2$,
$|xR|\le B/n$. For $j\ge1$,

$$
 \|B_1^{1/2}\mathcal H^{-1}R(\mathcal H)^j B_1^{1/2}\|
 \le C\beta(B/n)2^{1-j}.
$$

This follows by inserting $\mathcal H R(\mathcal H)^j$
between two inverses. Thus the weighted norm of $K_\eta(z)$
is bounded on the same disk, by a convergent series of
ratio $2/3$. At one it is the exact lifted covariance.
Each coefficient is skew by
$\mathcal H^T C\gamma_5=C\gamma_5\mathcal H$.
Its polynomial degree in $\mathcal H$ is at most
$(n-1)(j+1)-1$, so its exponent of $z$ pays for every
hop and every seam crossing of its matrix paths.

## 3. Restore the original mass before taking the character

In the lifted integral insert the product of the six
canonical pair factors $1\pm h_x\lambda_{x,i}\lambda_{x,j}$
per marked site, with the signs of $C$. This restores
the original negative exponent. In the resulting sum
over subsets replace each lifted Wick covariance by
$K_\eta(z)$ and multiply the whole sum by $\exp A_\eta(z)$.
Call the analytic result $Q_\eta(z)$. Thus
$P_{\rm lift}^{\eta'}Q_\eta(1)=I_m^\eta(H)$, with the
same factor for **every** spin. By Gram's determinant
bound and the absolute square root, each Pfaffian with
$l$ extra pairs is bounded by $C_1^{k+l}\prod_i\rho(H_i)$,
since the inserted rows have cost one and $B_1$ is
real symmetric. By (4),

$$
        |Q_\eta(z)|\le
         2 C_1^k\prod_i\rho(H_i)\,\exp(6 C_1 a_0 M/\beta).
$$

In each term of a Taylor coefficient join the slots
of every inserted pair at their common site. The
Wick paths now make closed walks and paths pairing
the original supports, in addition to the closed
walks of (4). Their total hop count is bounded by
the exponent. Orthogonality of the sixteen characters
therefore removes every power strictly below $L_S$
from the character average of $Q_\eta(z)$. Without
averaging the analogous cutoff is $L_*$. This uses
the Wick terms only to prove exact vanishing.

Divide by the corresponding power of $z$, apply the
maximum modulus bound at one and multiply back by
$P_{\rm lift}^{\eta'}$. Average the resulting inequality
over the selections, then integrate using (3) with
$u=6C_1a_0$. This proves (1) without any inverse of
the original matrix or additive exceptional term.

[Finite tests](check_wilson_seam_sectors_dec12.py)
check the character costs, the length series and the
restoration at singular fields. The [physical-word
exclusion, §5](../joint65_20261211/physical_1212/wilson_band.md)
now applies on the strict band on **all** integer
periods by the single-minor estimate. No fixed
margin gives an interacting supersymmetric trajectory
under those hypotheses. The constants do not cover
the pole or determine the critical Ward sign.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
