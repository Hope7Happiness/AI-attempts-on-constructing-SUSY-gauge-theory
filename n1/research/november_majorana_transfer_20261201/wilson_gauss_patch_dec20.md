# A growing spatial test in the Wilson thermal probability

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8f76a235da8bde4c8f3b8ff063ad57cd7026c0c**.

Use $L,I,h,R$ and the modified spatial probability of
[kinetic comparison (1)–(3)](wilson_gauss_window_dec20.md)
at **a1a57c17f398947e0f678f2ee6e55f1e2437c997**.
In particular $h\le L^{-24000}$, and (1) there is a
hypothesis on the original state. Choose a cube of
$M=2\lceil L^{90}/2\rceil$ consecutive sites per dimension
at any location. Write $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$
for the spatial deficit at face $f$.

## 1. A volume and surface estimate

We have
$$
 \boxed{\displaystyle
 \sum_{f\ {\rm internal\ faces}}\langle E_f\rangle_{R,s,1}
                        \le C(M^2+h M^3\log\beta).}                 \tag{1}
$$
Here $s,1$ is the spatial cut with the changed convolution,
including the full static, magnetic and Fock operators.
We give the dependence on the cube size in
[static limit §1](wilson_static_limit_dec19.md) at
**bc61922c6dc4d10b50f916a3a6abb32bd3e88500**.

Let $I_0$ be the internal bonds of this cube, independently
of $I$, and $E$ the sum of the deficits of all spatial faces
meeting $I_0$ in a bond. Apply convexity to
$2\log\|\exp(t\beta E/2)G_{R,1}\|_{2N}$, $0\le t\le1$.
The initial derivative is $\beta\langle E\rangle_{R,s,1}$.
At $t=1$ drop the right kinetic damping by norm contraction.
Remove all spatial Fock hops on $I_0$ at cost $C_J M^3$
by [static iteration (3)](../joint65_20261211/wilson_static_iteration_dec12.md)
using the compact interval $J\Subset(-1,\infty)$ as in
[local pressure (4)](wilson_local_pressure_dec20.md).
With $\tau_{\rm det}$ the resulting static transfer norm,
kinetic convolution now original, this gives
$$
 \beta\langle E\rangle_{R,s,1}
    \le \log(\tau_{\rm det}/\tau_R)+C_J M^3+C h^{8/15}L^{1200} .       \tag{2}
$$
The last term is the return estimate. No tilted spectral
projection is used to detach the cube.

To estimate the first term, in the detached trace cut all
internal doubled spins to at most $A\beta$ with $A$ a
sufficiently large fixed constant. The half-step tail in
kinetic comparison §1 applies with these deleted hops
and with the magnetic couplings set to zero on the deleted
faces. Indeed in [static multiplicity §2](wilson_static_multiplicity_dec14.md)
the magnetic cost of any further detachment is bounded
by the original $8\beta$ per bond. The kinetic multipliers
and the fixed interior spin bound are unchanged. The
probability loss is at most $C M^3 e^{-c\beta}$
by the union bound. Here all the label projections commute
with the detached transfer, so this costs at most a factor
two in its norm for large $L$.

For each contributing exterior spin block take the replacement
assignment of static limit §1. Explicitly put all Fock and
static factors with the exterior. Choose one allowed internal
parity pattern in that block. Between tiles of two sites per
axis keep only parity. Within each tile use parity plus the
least even integer at least two above the maximum exterior
spin on that tile. Each vertex has three such large incident
spins so the polygon and parity conditions give a singlet,
also with half-integral exterior spins. Outside the tiles
meeting the boundary the required exterior spins are at most
two plus the fixed spectator spin cap. At the boundary they
are at most $C\beta$ by the cutoff on incident bonds of
the old assignment. Consequently at most $C M^2$ new labels
can exceed a fixed constant, and all of those are at most
$C\beta$. The replacement log kinetic cost from the trivial
multipliers is at most $C(\beta M^2+M^3)$ by the adjacent
ratios. In each exterior block the old assignments including
multiplicity count at most $(C\beta)^{3|I_0|}$ by
[screening (25)](../wilson_physical_flux_current/screening.md).
Indeed an old assignment has multiplicity at most
$\prod_{e\in I_0\ {\rm bonds}}(1+l_e)^2$, independently
of the multiplicity of the fixed exterior spins.

## 2. The product restriction

Keep one replacement with its singlets per block, and let
$P_*$ project to their orthogonal sum. Write
$G_{\rm det}=B_{\rm det}^{1/2}K^{1/2}$ for the detached half.
On links both of whose ends are outside the boundary tiles,
the range of $G_{\rm det}P_*$ belongs to a tensor product of
one-link harmonics of degree at most a fixed integer $j_*$.
Denote this set of links by $I_{\rm in}$. This follows since
$B_{\rm det}$ is independent of $I_0$. There is no harmonic
restriction on the other variables in the following argument.

For the finite one-link space there are $k<\infty$ and $c>0$
such that for $0<r<1/2$ the restriction of its Haar Gram
form to the chord ball of radius $r$ at identity satisfies
$$
                       \int_{\rm ball}|f|^2\ge c r^k\int|f|^2 .
$$
Indeed in exponential coordinates the kernels of all jets
through order $j$ decrease to zero by real analyticity and
connectedness. Finite dimension gives injectivity for one
fixed $j$. The Euclidean norm of the Taylor coefficients is
then at least $c_1\|f\|_2$. On a coordinate ball of radius
$c_2 r$ inside the chord ball rescale to the unit ball.
The scaled coefficients have norm at least
$c_3 r^j\|f\|_2$, and the polynomial $L^2$ norm controls
this norm by finite dimensionality. The remainder in the
rescaled variables costs at most $C r^{j+1}\|f\|_2$.
The Haar Jacobian is bounded below on this chart. This proves
the bound with $k=2j+3$ at small $r$, then on the whole range
by monotonicity with a smaller constant.

Set $r=\beta^{-1/2}$ and take the product of these balls on
$I_{\rm in}$. The tensor Gram form has lower bound
$\exp[-C M^3\log\beta]$ times the identity there, tensored
with the identity on the remaining variables. Thus it also
bounds superpositions from different exterior blocks. On this
product region each face entirely in $I_{\rm in}$ has
$E_f\le8/\beta$ by telescoping four unitary factors. At most
$C M^2$ other faces meet $I_0$ in a bond, and each has
$E_f\le2$. Restore the original Fock hops by the other
direction of the same relative form bound in §1. The result
on each vector $\xi$ is
$$
   \|G_R P_*\xi\|^2\ge
    e^{-C(\beta M^2+M^3\log\beta)}\|G_{\rm det}P_*\xi\|^2 .
$$
The product indicator is inserted in the unrestricted Haar
norm only. The image need not remain a singlet after
multiplication by the indicator.

By min–max the same factor bounds the comparison of
corresponding decreasing eigenvalues of the two compressed
positive squares from below. Apply the $N$th power to the
scalar eigenvalues, sum, and use that the original full
eigenvalues dominate their compression. For the detached
compression the selected labels and singlets give at least
the trivial kinetic multipliers times
$\exp[-CN(\beta M^2+M^3)]$ in each retained exterior
partition. For the old cutoff trace the same exterior
partitions have at most the trivial multipliers times the
count in §1. Taking roots and including the cutoff factor
proves
$$
           \log(\tau_{\rm det}/\tau_R)
                    \le C(\beta M^2+M^3\log\beta).
$$
Substitute in (2). This proves (1) with the unchanged spatial
boundary spin structure.

## 3. Selecting a cube before measuring the links

Pack disjoint cubes of $L^6$ sites per side in the $M$-cube.
The sum of their internal deficits is at most that of
the large cube. Consequently one **deterministic** cube
satisfies, for its internal deficit sum $E_*$,
$$
 \begin{aligned}
 \langle E_*\rangle_{R,s,1}
      &\le C L^{18}(M^{-1}+h\log\beta)\le C L^{-72},\\
 \boxed{\Pr_{R,s,1}\{E_*>L^{-64}\}}&\le C L^{-8}.                    \tag{3}
 \end{aligned}
$$
The choice can depend on the sector and parameters.
On the complementary event, after a coordinate tree rotation
inside this small cube, **every** internal link is within
$C L^{-20}$ in fundamental chord of identity. Each tree
loop sorts by at most $C L^{12}$ elementary face swaps in
the cube. Each face chord is at most $\sqrt{2}\,L^{-32}$.
The tree is used only to evaluate gauge-covariant functions
at a configuration. Derivatives below will be taken before
any configuration-dependent change of frame.

The [finite calculations](check_wilson_gauss_patch_dec20.py)
test tile constraints, the restriction with entangled
exterior components, the jet powers and the cube exponents.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
