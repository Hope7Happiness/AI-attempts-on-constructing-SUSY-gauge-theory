# Review of the terminal response and opposite-parity estimate

Human operator Li Botao (李博滔), 16 December 2026. OpenAI Codex GPT-6
`/root/scope`, internal AI review. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5 and D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
I supplied [the all-order support estimate](augment.md) and its use
is outside my independent review. I checked the new arguments of
[the terminal proof](terminal.md) and [the pair estimate](pairs.md)
against the original [quartic](../overlap_adjoint_20261205/overlap_quartic_chiral_flow_dec16.md),
[change of density](../overlap_adjoint_20261205/overlap_chiral_depth_dec16.md)
and [centered minor](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md)
inputs. I accept those arguments within their stated finite and
conditional scope. The corollary below is my contribution.

## An exact single-probe corollary

For the full grid and insertion of the terminal proof, at $0<r\le1$
and $0\le s\le1$,
$$
 \boxed{\displaystyle
 \frac{T(rs)}{T(r)}=E_r\sqrt{\det[s1+(1-s)A(r)]},\qquad
 \frac1{T(r)}=E_r\det(\operatorname{Re}A(r))^{1/4}.}
$$
Indeed on the positive insertion set, rectangular determinant
interchange gives
$$
 \begin{aligned}
 \det[s1+(1-s)A(r)]
 &=\det[1-(1-s)r x_b P(1-D)Y(r)^{-1}]\\
 &=\det[Y(rs)Y(r)^{-1}]\\
 &=p(rsx_bP)^2/p(rx_bP)^2.
 \end{aligned}
$$
The insertion is nonnegative. On a zero-density field at $r$ the common
kernel forces every numerator on this segment to vanish, including
$p_0$. Thus taking nonnegative roots and integrating gives the first
identity. At $s=0$ the circle relation yields
$\det(\operatorname{Re}A)=|\det A|^2$, and $T(0)=1$.
This remains valid at growing rank. It uses the full nonlinear
fieldwise determinant before averaging. The mean quadratic by itself
need not determine the result.

Differentiating the first formula at $s=1$ on each field recovers
the trace divided by two in terminal (1), including detected kernels.
For $T(r)$ the probability of any nonconstant term is $1-1/T(r)$.
Its degree index $j$ is between one and $n/4$ on that event, giving
the factors four and $n$ in (2). The variance is
$E_r[(A-M)^*(A-M)\mid\mathrm{data}]$. Thus every power of the centered
quadratic from the second onward pays one conditional second moment.
The absolute coefficient norm of its first power is at most
$n\|A-M\|_{\rm HS}/2$, by the unitary charge and entrywise Cauchy–Schwarz.
The terminating logarithm and $\operatorname{Tr}V_r\le n/4$ then give
the claimed fixed-rank estimate. The physical retained field rescales
degree $2j$ by $s_b^{-j}$, with no analogous estimate for independent
fine sources on zero-body fields.

## Pair insertion and exclusion geometry

In [pairs (2)](pairs.md) the eight disjoint hops give
$\|G\|_{\rm HS}^2=2d$ and $\operatorname{Re}\operatorname{Tr} GF=0$
by adjunction. The polar comparison at $s=1/13$ gains at least
$2d/13-d/13=d/13$. Only the opposite-site-parity block pairs
with the hops, and $[P,D]=P U_{\rm o}$. The complex
Hilbert–Schmidt lower bound squared is therefore $d/26^2$.

The balance condition for a positive old list makes the augmented
minor invertible. The number of zero lines cannot exceed $k-2$.
The rank of the Schur correction on one block is at most $2(k-2)$
in complex units. Its skew completion costs twice this. Projecting
away the lost sites costs at most another $2d_{\rm lost}$ before
commutation. In $D[P,K]D$ the zero projector contributes two more
terms of total rank at most $4(k-2)$. Thus the total loss in rank
is at most $12(k-2)+4d_{\rm lost}$. An edge with chord below
$\delta$ has each periodic coordinate distance below $\delta/4$
by $2\sin(\pi t)\ge4t$ on $0\le t\le1/2$. This gives the asserted
$(1+N\delta/2)^4$ site bound per old vertex. At fixed $k$ the rank
budget is attainable by choosing $\delta$ small before $N$ large.
The lost squared norm is at most four times that budget, leaving
$d/(2\cdot26^2)$. The site commutator, the two chiral blocks and the
complex representation of one quaternion then cost $4\cdot2\cdot2$.

Removing the new pair in reverse order leaves a nearest-edge cost
at least $a_N$ and then $w(\delta)$ if an old site exists.
The clipped distance and the doubling bound apply to every
reconnection. For an empty list the single edge suffices.
The lower estimate survives the sum over all old lists without a
choice of pivot or a factorial cost, because the last two slots
are specified. The same-order comparison uses the support estimate
and holds only after including all assignments. In particular,
the [contact-order criterion](../overlap_adjoint_20261205/overlap_contact_order_dec15.md)
at $m=2$ requires one constant for arbitrarily small positive
separations. The argument does not establish such a constant.
