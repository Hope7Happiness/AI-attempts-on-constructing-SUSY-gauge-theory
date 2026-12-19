# Transport of one adjoint and the local Wilson force

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, derivation and checks,
19 December 2026 UTC. Repository inputs below are on main
**d67c9d61d225e4e3da6c3a14dd72f6ab0e855c2a**.

## 1. The two thermal readings

Use [signed pressure §2](wilson_signed_pressure_dec12.md) on a periodic
spatial torus of side $N\ge8$, integer time period $M\ge3$,
$\beta=4/g^2\ge4$ and $m\in J\Subset(-1,\infty)$ real. Keep the
negative Majorana exponent, charge divisor, periodic gauge and spatial
spin variables and antiperiodic time spin, including the temporal
Haar integrals. On a spatial slice $B=vF$ is the Wilson magnetic
weight times the complete canonical Fock density and $K$ the positive
temporal convolution, acting trivially on any static indices. In
[the Gauss projection](../wilson_physical_flux_current/ward_compression.md)
with static list $S$ use
$$
 G_S=B^{1/2}K^{1/2},\qquad T_S=G_S^\dagger G_S,\qquad
 \tau_S=\|T_S\|_M=(\operatorname{Tr} T_S^M)^{1/M}.
$$
Here and below the subscript $M$ on a norm denotes the Schatten
exponent. Assume the sector is nonzero and the sum of doubled static
spins at each site is at most a fixed integer $D_0$. The number of
sites carrying them is arbitrary. For a direct sum use the maximal
bound on its summands. Write $S+x$ for adding an adjoint at $x$.
It is nonzero by [Clifford static (1)](../joint65_20261211/wilson_clifford_static_dec12.md).
All constants can depend on $J,D_0$.

Let $\psi_j$ be a complete orthonormal kinetic eigenbasis with
$T_S\psi_j=\lambda_j\psi_j$. The spatial basis and probabilities are
$$
 Y_j=K^{1/2}\psi_j,\qquad \phi_j=B^{1/2}Y_j/\sqrt{\lambda_j},\qquad
 w_j=\lambda_j^M/\tau_S^M .
$$
Both multiplications and convolutions are injective with dense
range at fixed cutoff. Thus the $\phi_j$ are a complete orthonormal
basis for $G_SG_S^\dagger$. For a map $A$ let
$$
 \|A\|_{S,k}^2=\sum_{j\ {\rm states}}w_j\|A\psi_j\|^2,\qquad
 \|A\|_{S,s}^2=\sum_{j\ {\rm states}}w_j\|A\phi_j\|^2 .
$$
These are thermal quadratic readings. Use $\langle\cdot\rangle_{S,k}$
and $\langle\cdot\rangle_{S,s}$ for the corresponding expectations.
Maps with open colors use the full output norm.

We use the following two changes of centering for an equivariant
operator $A$ from sector $S$ to sector $R$,
$$
 W(A)=K^{1/2}A K^{-1/2},\qquad V(A)=K^{-1/2} A K^{1/2}.
$$
Write $H=B^{-1/2}A B^{1/2}$. Then
$$
 \boxed{\begin{aligned}
 \|W(A)\|_{S,k}^2
 &\le {\tau_R\over\tau_S}
   (\|H\|_{S,s}^2)^{1-1/M}(\|H^\dagger\|_{R,s}^2)^{1/M},\\
 \|B^{1/2}A B^{-1/2}\|_{S,s}^2
 &\le {\tau_R\over\tau_S}
   (\|V(A)\|_{S,k}^2)^{1-1/M}(\|V(A)^\dagger\|_{R,k}^2)^{1/M}.
 \end{aligned}}                                                     \tag{1}
$$

Indeed $K^{-1/2}\psi_j=B^{1/2}\phi_j/\sqrt{\lambda_j}$.
For output state $i$ take the corresponding eigenvalue $\lambda_i$
and both bases in $R$. In the first line the kinetic entry of $W(A)$
is $\sqrt{\lambda_i/\lambda_j}$ times the spatial entry of $H$.
In the second line the spatial entry on the left is that same
factor times the kinetic entry of $V(A)$, by $G_R V(A)=
(B^{1/2}A B^{-1/2})G_S$. The weight satisfies
$$
 w_j\lambda_i/\lambda_j=(\tau_R/\tau_S) w_j^{1-1/M}w_i^{1/M}
$$
with $w_i$ the output probability. Apply Hölder on the two state
indices. In particular a unitary multiplication on static indices
alone, possibly depending on all links, costs at most $\tau_R/\tau_S$
in the **squared** first reading. No factor counting links appears.

In the applications of (1), $A$ is a finite polynomial multiplication
or such a multiplication with one invariant link derivative.
On finite harmonic sums $V(A)$ and $W(A)$ are finite-band maps
with polynomial growth in the labels at fixed cutoff, by the
adjacent Bessel ratios below. This describes their extensions
on smooth vectors. The $K^{1/2}$ eigenvalue equation justifies
the inverse on the indicated kinetic eigenvectors. All vectors
in both bases are smooth. At fixed volume $B^{\pm1/2}$ are smooth
finite matrices, and any fixed number of derivatives after
$K^{1/2}$ is trace class by the factorial Bessel tails. Hence
the entry identities and the traces with $M\ge3$ can also be
obtained by finite spectral truncation.

## 2. A local force bound in every sector

On a directed spatial edge $e$ use $D_{e,i}$ for the derivatives
of $\exp(-it\sigma_i/2)U_e$ at zero, with $\sigma_i$ the Pauli
matrices. For the reverse edge use this convention on the inverse
link. Put $h=1/\beta$ and
$$
 E_e(S)=\sum_{i\ {\rm adjoint\ metric}}\|hD_{e,i}\|_{S,k}^2
     ={h^2\over4}\langle l_e(l_e+2)\rangle_{S,k},
$$
where $l_e$ is twice the electric spin. Either orientation has
the same Casimir. Write $\mathcal N(e)$ for $e$ and the bonds
of its incident spatial plaquettes, counted without orientation.
For one $D=D_{e,i}$ set $b=hD\log v$. We prove
$$
 \boxed{\displaystyle
 \|b\|_{S,s}^2+
 \sum_{j\ {\rm states}} {w_j\over\lambda_j}
           \|B^{1/2} h D Y_j\|^2
 \le C\left(h+\sum_{e'\in\mathcal N(e)\ {\rm bonds}} E_{e'}(S)\right).} \tag{2}
$$
In particular a small local electric moment suffices for spatial
variation. No charged spatial plaquette estimate is an input.

By [static multiplicity §2](wilson_static_multiplicity_dec14.md)
and [screening (24),(29)](../wilson_physical_flux_current/screening.md)
the kinetic probability of $l_e\ge u$ is at most $C e^{-cu}$
for $u\ge A_0\beta$, for fixed sufficiently large $A_0$,
uniformly on these sectors. In the cited proof the only static
input to the replacement is the upper bound $2+D_0/2$ for the
exterior spin at an interior vertex. At a boundary vertex every
static factor stays with the exterior spin. This applies also
to a new triplet on increasing $D_0$ by two. In particular
$E_e(S)\le C$. No comparison with a neutral probability is used.

For a multiplication $f$ of bounded norm, fixed polynomial degrees
on a bounded set $I$ of bonds and independent of the other links,
acting on the static indices or as a scalar, we have
$$
 \|(V(f)-f)\|_{S,k}^2+\|(W(f)-f)\|_{S,k}^2
 \le C_I\left(h^2+\sum_{e'\in I\ {\rm bonds}}E_{e'}(S)\right).          \tag{3}
$$
No equivariance is needed for this local estimate. For $l$ on
one bond use $\lambda_l(\beta)=2 e^{-\beta}I_{l+1}(\beta)/\beta$,
where $I_\nu$ is the modified Bessel function. The adjacent
bound $1\le\lambda_l(\beta)/\lambda_{l+1}(\beta)\le1+2h(l+2)$
follows from the recurrence and [the ratio (11)](../joint65_20261211/electric_thermal_law_dec12.md).
For each fixed vector of band changes, the different input
tuples have orthogonal outputs. There are boundedly many changes
by the spin product rule. Up to $\max_{e'\in I}l_{e'}\le A_0\beta$
the square root of either product ratio differs from one by
at most $C_I h(1+\max_{e'\in I}l_{e'})$. Above this threshold it
is bounded by a fixed polynomial in $1+h\max l_{e'}$ and the
thermal tail just proved applies. Summing the finite bands
proves (3), with analogous bounds for adjoints in their own
input sector.

Each partially weakened unitary spatial shift is a contraction.
For full shifts the [November half sum of squares, lines 21–56](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L56)
gives $B_m=(1+m)1+\tfrac12\sum_{i\ {\rm spatial\ axes}}
(1-T_i)^\dagger(1-T_i)$ for the spatial one-body matrix.
Thus $B_m\ge(1+m)1$ with the original normalization.
The [coherent estimate (7)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
gives $\|F^{-1/2}(D^jF)F^{-1/2}\|\le C$ for $j=1,2$.
Indeed each differentiated hop gives a bounded list of row
pairs on this bond, placed together in the coherent integral.
Both $b$ and $Db$ are bounded fixed plaquette polynomials.
Consequently
$$
 \|h B^{-1/2}(DB)B^{-1/2}-b1\|\le Ch,\qquad
 \|h^2 B^{-1/2}(D^2B)B^{-1/2}\|\le C(b^2+h).                         \tag{4}
$$

Haar integration by parts on $bY_j^\dagger B Y_j$ gives
$$
 \begin{aligned}
 {h\over\lambda_j}\langle Y_j,b(DB)Y_j\rangle
 &=-h\langle\phi_j,(Db)\phi_j\rangle
   -2\operatorname{Re}\langle\psi_j,V(b)hD\psi_j\rangle .
 \end{aligned}
$$
Here $B Y_j=\lambda_j K^{-1/2}\psi_j$ and $[K,D]=0$.
No Gauss projection separates the two colored factors. In the
last term replacing $V(b)$ by $b$ costs after thermal averaging
at most $2\|(W(b)-b)\|_{S,k}\|hD\|_{S,k}$, since $b$ is real.
The remaining term is $h\langle\psi_j,(Db)\psi_j\rangle$.
Use (3),(4) and $2xy\le x^2+y^2$ to obtain the first bound
in (2). For the second use the full kinematic double commutator
[static frames (4)](../joint65_20261211/wilson_static_frames_dec12.md),
$$
 {1\over\lambda_j}\|B^{1/2}hD Y_j\|^2
 =\|hD\psi_j\|^2+
 {h^2\over2}\langle\phi_j,B^{-1/2}(D^2B)B^{-1/2}\phi_j\rangle .
$$
Expanding $[D,[D,T]]$ gives this equality on the diagonal
even when $D\psi_j$ is colored. Equation (4) finishes (2).

For later use the scalar density $w$ of the spatial thermal
probability relative to product Haar therefore satisfies
$$
 \int |Dw|\le {C\over h}
 \left(h+\sum_{e'\in\mathcal N(e)\ {\rm bonds}} E_{e'}(S)\right)^{1/2}. \tag{5}
$$
Differentiate $\sum_j(w_j/\lambda_j)Y_j^\dagger B Y_j$.
For the two vector hits apply (2) and Cauchy–Schwarz, and
for the matrix hit use (4) and the first bound in (2).
These estimates on the tails justify the derivative in $L^1$.

## 3. Moving the static triplet

Choose $x$ maximizing $\tau_{S+x}$ over the torus and use
$R=S+x$ as input from now on. The original $S$ is fixed.
For a directed edge $e$ from $y$ to $z$, multiplication by
$P_e=\operatorname{Ad}(U_e^{-1})$ moves the extra triplet
from $y$ to $z$, since $U_e$ transforms as $g_y U_e g_z^{-1}$.
For an ordered path $P$ from $x$ to $y$ we also write $P$ for
the product with the first step on the right. It is unitary
before the change of centering. By (1),
$$
 \|W(P)\|_{R,k}^2\le\tau_{S+y}/\tau_R\le1 .                         \tag{6}
$$

At the start of $e$ let $J_e^i=-iD_{e,i}$ be the Hermitian
generators of the link action on functions, and let $S^i_{\rm A}$
be those of the extra triplet, with entries $-i\epsilon_{ijk}$
in the orthonormal real color frame, $\epsilon_{123}=1$.
Use $J_e^2$ for the Casimir and put
$$
 A_e=\sum_{i\ {\rm adjoint\ metric}} J_e^i S^i_{\rm A},\qquad
 H_e=2+2 A_e .
$$
The derivative of $P_e$ gives
$P_e^\dagger J_e^i P_e=J_e^i+S^i_{\rm A}$, so
$P_e^\dagger J_e^2 P_e=J_e^2+H_e$. This operator commutes
with the input $J_e^2$. At input label $l$ the possible
output labels are $l+2,l,l-2$, omitting forbidden terms
in the tensor product with spin one. The respective changes
$H_e$ are $l+2,0,-l$. On each such block
$$
 W(P_e)=P_e\sqrt{r},\qquad r=\lambda_{l'}(\beta)/\lambda_l(\beta).
$$
This follows by conjugating the one-edge convolution with
$P_e$ before taking the square root. In particular the output
label is that of the coupled Casimir, even for an input
superposition of triplet components.

For all labels,
$$
 r-1+2hH_e\ \ge\
 c\left[(\sqrt r-1)^2+\mathbf1_{\{l\le A_0\beta\}} h^2 H_e^2\right].
                                                                        \tag{7}
$$
For $l'=l+2$ put $t=h(l+2)$ and $a=I_{l+2}/I_{l+1}$
at $\beta$. The recurrence gives $r=1-2ta$ and the left
side is $2t(1-a)$. By the cited adjacent bound (11),
$a\le\exp[-\operatorname{arsinh}(3t/4)]\le(1+3t/4)^{-1}$.
Thus the left side controls $\min(t^2,t)$, and
$(1-\sqrt r)^2\le\min(1,4t^2)$. For $l'=l-2$ put $t=hl$
and $a=I_l/I_{l+1}$. Then $r=1+2ta$ and
$1+t\le a\le1+2h(l+1)\le1+3t$. Hence the left side
$2t(a-1)$ dominates $2t^2$ and $(\sqrt r-1)^2\le C t^2$
by $r-1$ for $t\le1$ after squaring and by $r$ for $t>1$.
For the middle label both sides are zero.

On a state in $S+y$, Gauss invariance implies
$$
 \sum_{e:\,y\to z\ {\rm six\ directions}} H_e
   =8-2\sum_{i\ {\rm adjoint\ metric}}
        (J_{\rm F}^i(y)+J_S^i(y)) S^i_{\rm A}.                        \tag{8}
$$
Indeed the directed link generators, the Fock action, the
spectators and the extra triplet sum to zero on this state.
The triplet Casimir is two and its generators commute with
the link generators. With two Fock triplets the Fock spin
is at most two and the spectator spin is at most $D_0/2$.
The right side of (8) is therefore bounded independently of
the volume and coupling.

Let $d(P)=1-\|W(P)\|_{R,k}^2\ge0$. Write $\Pi_e$ for
$l_e\le A_0\beta$. Apply (7) to the vector family $W(P)\psi_j$
and sum over the six outgoing edges. Since
$W(P_e)W(P)=W(P_e P)$, (6)–(8) give
$$
 \begin{aligned}
 &\sum_{e:\,y\to z\ {\rm six\ directions}}
 \left[d(P_eP)+c\|(W(P_e)-P_e)W(P)\|_{R,k}^2
                 +c\|\Pi_e h H_e W(P)\|_{R,k}^2\right]\\
 &\hspace{40mm}\le 6d(P)+Ch .                                      \tag{9}
 \end{aligned}
$$
This uses the Gauss law at the **new** endpoint, with the
original spectators unchanged. No high-spin part was omitted
from the first two terms. The empty path has deficit zero.
Iterate (9) and telescope the errors with the remaining
ordinary unitary transports on the left. For every path
of length $r_0$ and any edge at its endpoint,
$$
 \boxed{\displaystyle
 d(P)+\|W(P)-P\|_{R,k}^2+
             \|\Pi_e h H_e P\|_{R,k}^2 \le C\,6^{r_0}h .}           \tag{10}
$$
In the telescoping sum the norms are bounded by
$C\sqrt h\sum_{j<r_0}6^{j/2}\le C'\sqrt{6^{r_0}h}$.
For the last term use $\|\Pi_e h H_e\|\le A_0+2h$
and (9). Each calculation is on finite paths at fixed
cutoff. Their length may grow since the constant in (9)
is independent of the history.

In particular for **every** such $P$, (6) implies
$\tau_{S+y}/\tau_{S+x}\ge1-C6^{r_0}/\beta$. This uses no
signed spacetime inequality for an individual Polyakov
character. The zero change $H_e=0$ still leaves the whole
spin-preserving channel. The [second calculation](wilson_static_bound_dec19.md)
controls that channel with the electric contraction and
proves a uniform comparison with $\tau_S$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
