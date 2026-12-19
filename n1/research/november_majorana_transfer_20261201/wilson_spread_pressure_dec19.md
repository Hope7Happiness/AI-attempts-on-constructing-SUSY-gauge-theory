# Spatially weighted electric and magnetic estimates on one Wilson half step

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
All linked proofs in this packet are used at that input unless specified.

## 1. Weighted estimate in the original spin prescription

Use [the physical integral and transfer (1)–(5)](wilson_signed_pressure_dec12.md)
on the periodic gauge torus of side $N\ge36$, periodic spatial and
antiperiodic temporal spin, real $m\in J\Subset(-1,\infty)$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval.
Take $\beta\ge4$. Keep the negative Majorana exponent, charge divisor,
all temporal Haar integrations and the complete Fock space.
The spatial multiplication $B=vF$ includes the magnetic weight and
Fock density. With the original kinetic convolution $K$ put
$G_R=B^{1/2}K^{1/2}$ on Gauss invariants with $p$ static pairs $R$.
A pair consists of the fundamental and its dual at the ends of one
spatial bond. Allow repetitions with at most $D$ ends per site,
$D$ fixed. Use subscript $1$ for the empty list. The Schatten norm
$\|G_1\|_{2N}$ is $Z_1^{1/(2N)}$ for the signed physical partition.

On a spatial face $f$ take $E_f=1-\operatorname{tr}_{\mathbf2}(U_f)/2$.
On a bond $e$ with doubled spin $l_e$ use
$d(l_e)=l_e\log(1+l_e/\beta)$ as in
[all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md).
Let $a_f,b_e$ be deterministic nonnegative weights and put
$$
 H=\sum_{f\ {\rm spatial\ faces}}a_f\beta E_f,\qquad
 Q=\sum_{e\ {\rm spatial\ bonds}} b_e d(l_e).
$$
Use counting norms on each list. For some $c,C>0$ and
$\max(\|a\|_\infty,\|b\|_\infty)\le c$ we prove
$$
 \boxed{\displaystyle
 \log\frac{\|e^H G_R e^Q\|_{2N}}{\|G_1\|_{2N}}
 \le C\left[p+\|a\|_1+\|b\|_1+
                 N^2(\|a\|_\infty+\|b\|_\infty)\right].}           \tag{1}
$$
The two weights are on opposite cuts. The $N^2$ term multiplies
the **largest weight**, even in a charged sector. In particular
weights bounded by $C_0/N^2$ of bounded sum cost a constant in
log norm besides the static price. A single point of weight one
does not have this property.

## 2. A set of marks and a set of static lines

Put $n=2\lfloor N/8\rfloor$ and use the three spatial slab
partitions of [all periods §2](../joint65_20261211/wilson_all_periods_dec12.md).
Each axis has $n$ intervals between slices, of lengths four and five.
First choose one orientation and a subset $S$ of origins in the
Cartesian product of the three offset-one lists. Use the same
subset on every slice or every transition. Put
$$
 H_S=\sum_{f\in S\ {\rm faces}}\beta E_f,\qquad
 Q_S=\sum_{e\in S\ {\rm bonds}}d(l_e)
$$
for the respective choices. For a fixed small $\gamma>0$,
$$
 \log\frac{\|e^{\gamma H_S}G_R\|_{2N}}{\|G_1\|_{2N}},\
 \log\frac{\|G_R e^{\gamma Q_S}\|_{2N}}{\|G_1\|_{2N}}
             \ \le\ C(N^2+|S|+p).                                 \tag{2}
$$

Indeed raising the norms to $2N$ inserts $e^{2\gamma\beta E_f}$
at the selected spatial faces or replaces each selected kinetic
kernel by
$$
   \sum_{l\ge0\ {\rm spins}}(l+1)\lambda_l(\beta)
         e^{2\gamma d(l)}\chi_{l/2},\qquad
      \lambda_l(\beta)=2e^{-\beta}I_{l+1}(\beta)/\beta .
$$
Here $\chi_{l/2}$ is the character and $I_{l+1}$ the modified Bessel
function. The reference probabilities $(l+1)^2\lambda_l(\beta)$
have tail above or at $l$ bounded by $4e^{-d(l)/16}$ by
[thermal tails §4](../joint65_20261211/wilson_thermal_tails_dec12.md).
Thus the absolute kernel is bounded by a constant, uniformly also
when $d$ is truncated, for $2\gamma<1/16$.
The original temporal Gauss projection gives one character of a
temporal winding at each static end. Indeed the extra indices transmit
by the identity between projections, multiplying their fundamental
site matrices in order until the trace closes. The central kinetic
modification commutes with the site actions. This is the same Haar
identity as [static pairs §1](wilson_static_pairs_dec19.md), now with
both ends closed separately. Each character is real and bounded by two.

Use the three spatial Hölder inequalities
[thermal tails (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
with these marks. In each new transfer direction a static winding
is a scalar multiplication on a single slice. Assign a winding
on a cut to the slab **starting** there. It commutes with the
unmodified half density and is gauge invariant. In the alternating
copies of that slab it may occur twice at a shared slice, with both
multiplicities kept. Reversal gives its adjoint since it is real.
The other two coordinates of the winding are unchanged under this
reflection. Thus the same assignment works at every subsequent cut.
The tilted plaquettes are interior in all three spatial directions,
including both endpoints of a crossing. Their kernel ratios are real,
central, invariant under inversion and bounded at fixed cutoff.
The rotated coherent transfer and the parity seam are exactly those
of [signed pressure §3](wilson_signed_pressure_dec12.md).
For slab operators $A_j$ this gives in each direction
$$
 \left|\operatorname{Tr}\Pi A_1\cdots A_n\right|
 \le\prod_{j\ {\rm slabs}}
       \left[\operatorname{Tr}(A_j^\dagger A_j)^{n/2}\right]^{1/n}
$$
with fermion parity $\Pi$. Each new period is $n$ times the
selected slab length. We leave original time unchanged.

After three cuts a cell with lengths $d_1,d_2,d_3$ contributes
one factor to the power $1/n^3$ on volume
$V_b=Nn^3d_1d_2d_3$. An empty cell gives the all-antiperiodic
$Z_{4,b}$. At most $|S|+2p$ cells carry any insertion.
An occupied cell has at most one tilted column per replica and
at most $5^3D$ assigned windings per replica. Their product of
absolute character bounds costs at most $2^{5^3D n^3}$.
The spatial tilt leaves half the action for $\gamma\le1/4$.
For a kinetic tilt drop the selected plaquette weights after
paying the constant kernel bound. In a transverse spatial direction
the next parallel plaquette is unmarked, since reflected offsets
alternate between $1$ and $d_i-1$ in successive slabs. The other
four plaquettes of that cube are transverse. The chord inequality
for the five present faces, with each used at most twice, retains
at least $1/11$ of the action as in all periods §2.
Using the pure partition comparison there and
[the canonical bounds (3)–(5)](wilson_signed_pressure_dec12.md)
therefore bounds the occupied factor by $e^{C V_b} Z_{4,b}$
before its root. This use of an absolute integrand occurs only
in factors containing marks or windings.

By [signed surface (1) and §§2–3](../joint65_20261211/signed_surface_dec12.md)
and the physical seam comparison, with the same $m,\beta$,
$$
 \frac1{n^3}\sum_{b\ {\rm cells}}\log Z_{4,b}-\log Z_1\le C N^3 .
$$
Indeed all four periods are comparable to $N$, and
$n^{-3}\sum_{b\ {\rm cells}}V_b=N^4$ cancels the common bulk term.
Each occupied cell costs at most $C N$ after the root.
Division by $2N$ proves (2).

## 3. Interpolation

The norm with no marks satisfies
$\log(\|G_R\|_{2N}/\|G_1\|_{2N})\le C p$ by
[static pairs (6)](wilson_static_pairs_dec19.md) for large $N$.
On a bounded prefix use [static multiplicity (1)](wilson_static_multiplicity_dec14.md).
All constants are uniform on the stated domain.

One can partition the origin list into a bounded number of
subsets of translated offset-one grids. In one axis take all
translates by $0,1,2,3,4$ of the offset-one list. They cover
the axis since successive gaps are four or five. Assign every
origin to its first covering list and use Cartesian products
in the three directions, also separating orientations.
Translations do not change (2), including for displaced static
lines. On one such class of weights $a$ use
$$
       a_f=\int_0^{\|a\|_\infty}{\bf1}_{\{a_f\ge t\}}\,dt.
$$
This is a finite combination of the sets of (2). Log norm
is jointly convex in the two lists by three-lines on the affine
segment of the exponents. Imaginary parts act by unitaries on
the left and right since each list separately commutes. First
truncate $d$. Choose $c$ so that the total of the coefficients
of the marked endpoints, summed over all classes of both types
and divided by $\gamma$, is at most one. Assign the remaining
coefficient to the unmarked norm. Since the integral of the
set size is the corresponding counting norm, (1) follows.
Removing truncation is valid in Schatten norm at fixed cutoff
by the factorial decay of the kinetic eigenvalues, decreasing
$c$ if needed. The Fock dimension and $B$ are bounded at that
cutoff. No commutation of $H$ through $K$ or of $Q$ through $B$
was made.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
