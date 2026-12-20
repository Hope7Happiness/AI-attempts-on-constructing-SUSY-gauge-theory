# Uniform local flatness at and away from static Wilson charges

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

Use [cube filling (1)](wilson_cube_filling_dec20.md) at
**21e4962187a618c223a640178a1730befb85d57a** and
[replacement (1)–(3)](wilson_cube_replacement_dec20.md) at
**ee30d686022cb4f02d100529e4d7e5a1cf066cb5**.
Keep the original signed Wilson–Majorana law, spin structures,
$\beta/\log N$ and mass bounds, $N$ steps and the nonzero static
tensor $S$ of replacement §1, with the same local cap.
Use $\epsilon_N$ of that proof, enlarged if necessary by the
adjoint log comparison at the cap $D_0+4$, and write
$$
                 \delta=\frac{1+\log\beta}{\beta}+\epsilon_N^2 .
$$
For lists maximizing the trace at prescribed parities set
$\epsilon_N=0$ throughout. For a spatial lattice cube $Q$ let
$E(Q)$ sum $1-\operatorname{tr}_{\mathbf2}U_f/2$ over all
elementary squares in the cube, including its surface.

## 1. Uniform spatial tails

For every cube of side $1\le r\le N/16$ in bonds, at **any**
location, and for $z\ge0$, on the spatial cut we have
$$
 \boxed{\displaystyle
 \Pr_{S,s}\left\{E(Q)>C\left[r^3\delta+
                      \delta^{1/4}+z/\beta\right]\right\}
                        \le e^{-z}.}                                 \tag{1}
$$
The constants are independent of the number and placement
of spectators. In particular they apply to a cube containing
a selected nonzero charge even if there is no spatial translation
symmetry in that sector.

Fix the center of a cube of even dyadic side $n\ge4$ in bonds
at a lattice site, and let $Q_n,Q_{4n}$ be the concentric cubes
with those sides. Assume $4n\le N/2$. Between them choose the
cubes of side $2n$ centered at $(j,j,j)$ relative to that center,
$-n/4\le j\le n/4$, $j$ integral. They contain $Q_n$ strictly,
lie in $Q_{4n}$ and their boundary square sets are disjoint.
Indeed each orientation uses distinct pairs of parallel planes.

In one intermediate cube $Q'$ let $I$ consist of all bonds of
the cube except those in its boundary. Any face meeting $I$
in a bond is in $Q'$. At least one endpoint of every such
bond is an interior vertex, and every square in $Q_n$ meets
$I$. Consequently
$$
 E(Q_n)\le E_I,\qquad
 E_I^{\min}\le C n^{1/2} E_{\partial Q'}^{3/4} .
$$
Here $E_{\partial Q'}$ is the actual boundary sum. The second
inequality fills with the boundary unchanged, and the number of
bonds used is at most $C n^3$. By replacement (2), on an event
common to these cubes,
$$
 \begin{aligned}
 E(Q_n)&\le C n^3\delta+(z+5\log(2n))/\beta
                 +C n^{1/2}\min_{Q'} E_{\partial Q'}^{3/4}\\
 &\le C_1(n^3\delta+z/\beta)
                 +C_2 n^{-1/4} E(Q_{4n})^{3/4}.                       \tag{2}
 \end{aligned}
$$
The failure probability is at most $(n/2+1)(2n)^{-5}e^{-z}$.
We used the minimum **after** taking this finite union.
No rotational change depending on the input links is needed.

Apply (2) at sides $n,4n,\ldots,4^{j-1}n$ stopping at the
first $4^j n>N/8$. The total exceptional probability is at
most $e^{-z}$. For $x\ge0$ Young's inequality gives
$C_2 n^{-1/4}x^{3/4}\le 4^{-5}x+C_3/n$, by maximizing in $nx$.
Iteration therefore gives
$$
              E(Q_n)\le C(n^3\delta+z/\beta+1/n) .                 \tag{3}
$$
Indeed at the last cube, of side $m'=4^j n\in(N/8,N/2]$,
use replacement (2) in that cube itself. Set all bonds except
its boundary bonds to identity for the trial. All squares except
at most $C(m')^2$ in the boundary layer meet only replaced
bonds and have zero trial deficit. Squares missing $I$ also
number at most $C(m')^2$. Thus except on a set of probability
$e^{-z}/2$ using $z+\log 2$, its total deficit is at most
$$
 C[(m')^2+(m')^3\delta+z/\beta]
 \le C'[(m')^3\delta+z/\beta] ,
$$
since $N\delta\ge1$ eventually. In the earlier union the sum
of probabilities is below $e^{-z}/2$. Iterating from this
last bound gives the volume terms with geometric ratio
$4^{-2}$, the tail terms with ratio $4^{-5}$ and the inverse
length terms with ratio $4^{-6}$, proving (3).

Choose $n$ the first dyadic side at least
$\max(4,2r,\delta^{-1/4})$ covering the given cube with
lattice center closest to its center. Then $n\le N/4$
eventually. When the side already exceeds $N/8$ use the
final-scale bound alone. Otherwise (3) applies.
Thus $n^3\delta+1/n\le C(r^3\delta+\delta^{1/4})$ and
(1) follows.

## 2. The kinetic cut

Write $\langle\ \rangle_{S,k}$ for the trace against
$P_S T^N/Z_S$, and let $l_e$ be the doubled electric spin
on a bond. With $h=1/\beta$,
$$
 \boxed{\begin{aligned}
 \tfrac14 h^2\langle l_e(l_e+2)\rangle_{S,k}
      &\le C(h+\epsilon_N),\\
 \max_f\{\langle E_f\rangle_{S,k}+\langle E_f\rangle_{S,s}\}
      &\le C\delta^{1/4}.
 \end{aligned}}                                                       \tag{4}
$$
Use [static pairs (4)](wilson_static_pairs_dec19.md) for
the first line. The log change on adjoining the two spin-one
factors is at most $2\epsilon_N$ for general spectators. In the
maximizing case it is at most $(\log 9)/N$ by the direct
sum with at most nine terms, all of the same parity pattern.
This proves the stated bound in both cases. For the second,
(1) integrated at $r=1$ suffices on the spatial cut. On the
kinetic cut use [static transport (3)](wilson_static_transport_dec19.md)
for the fixed polynomial $E_f$. The eigenvector identity gives
$$
 \begin{aligned}
 \langle E_f\rangle_{S,s}
    &=\langle K^{1/2}E_f K^{-1/2}\rangle_{S,k},\\
 |\langle E_f\rangle_{S,s}-\langle E_f\rangle_{S,k}|
    &\le C(h+\epsilon_N)^{1/2}\le C'\delta^{1/4}.
 \end{aligned}
$$
The first equality uses that $E_f$ commutes with $B$.
This proves (4).

In any fixed contractible box use a tree to transport to one
root. In that frame each link differs from the identity in
squared mean by at most $C_{\rm box}\delta^{1/4}$ on either
cut. Indeed its loop with the two tree paths is the product
of a bounded number of conjugated plaquettes and inverse
plaquettes. One may sort the coordinate steps of the lifted
loop by adjacent swaps inside the box, cancelling reverse
steps. Equivalently use the radial coordinate tree and its
rectangular strips. Apply chord subadditivity and (4).
This uses the ensemble with its given charges at the specified
locations, without translating the tree or averaging the test
over sites.

The [exact checks](check_wilson_cube_flatness_dec20.py) cover
the shifted boundary incidence, nested cube geometry,
terminal scale, absorption and the two-cut powers.
The limit concerns a fixed number of lattice spacings.
It does not give flatness of a physical-size box.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
