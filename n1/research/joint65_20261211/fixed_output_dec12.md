# The full fixed-depth output and the next shifted integral on both hard routes

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C15 with C14 and C18 interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **de23034a2fc588a3162b9f4f00da24f0eed106bc**.

## 1. Domain

Use [the compact gauge result, (1)–(3)](gauge_first_dec12.md)
at any fixed $b=3^j$, $j\ge1$. All original fine variables,
frames, nested averages, the periodic spatial and antiperiodic
temporal spin structure, and the sign $s=-1$ on Wilson and
$s=1$ on overlap remain. In particular $c_b=(1-b^{-1})/2$,
the mean is $Q_b\lambda/\sqrt b$, and the fine lifting coefficient
is $s_b=1/(bc_b)=2/(b-1)$. Use the source and finite real jet
domain of that result. For the next step require the terminal
periods at width $3b$ to meet the same conditions.

For a width $l=b$ or $3b$ put $A_l=8(l-1)l^4$, the constant
from the maximum path length in the cell variance estimate below.
Take

$$
 \begin{array}{ll}
 -1/(2A_{3b})\le m\le1/2592 &\text{Wilson},\\
 0\le m\le1 &\text{overlap}.
 \end{array}                                                        \tag{1}
$$

For the width-$b$ output alone $A_b$ suffices in (1). Choose the
terminal plaquette cap small enough in the
[hard-fiber theorem](hard_fiber_dec12.md) to put the maximum
**stationary fine** adjoint chord below $1/(84A_{3b})$ for overlap.
The chord is at most twice the fundamental chord by differencing
the two multiplications in conjugation. This imposes no extra
fine condition on the gauge integral. Take $g$ sufficiently small
at fixed $b$, with $m$ held fixed when comparing to zero coupling.
The bounds are uniform on (1), so $m$ may subsequently be evaluated
as a function of $g$ within this interval.

The results are the full conditional output (5) with a
$Cg^2$ remainder in a norm of **functions of finite link sets**,
the local event estimate (7) and the actual shifted-interaction
estimate (11) at the next step. They include all exterior degrees.
The constants can depend on $b$. The comparison is with the
original source normalization in the conditional density. No
terminal Berezin scalar is used in place of the physical partition.

## 2. Stationary lift, no inverse on the rough complement

For any fine spinor $f$ use the actual nested paths, of length
at most $4(l-1)$, entirely inside the disjoint $l$-cells.
In each cell transport to its root. The sum of squared deviations
from the mean is bounded by the sum of squared deviations from
the root value. Telescoping a path and counting at most $l^4$
occurrences of each internal edge gives

$$
 \|f\|^2\le\|Q_l f\|^2+A_l\langle f,W f\rangle,\qquad
 W=\tfrac12\sum_{\substack{\mu=0,\ldots,3\\\mathrm{axes}}}
                        (T_\mu-1)^\dagger(T_\mu-1),                 \tag{2}
$$

where $T_\mu$ are the covariant thermal shifts. $Q_{3b}$ here is
the next coisometry at the actual width-$b$ field times $Q_b$.

At the stationary fine field $U_*$ the following bound holds even
at half the lifting coefficient:

$$
 \operatorname{Re}\left(D_m+\tfrac{s_l}{2}Q_l^\dagger Q_l\right)
 \ge\alpha_l1,\qquad
 \alpha_l=\begin{cases}
  1/(2A_l)&\text{Wilson},\\
  1/(28A_l)&\text{overlap}.
 \end{cases}                                                       \tag{3}
$$

Indeed $\operatorname{Re}D_W(m)=W+m$ and $s_l/2\ge1/A_l$.
This Wilson argument holds at **every** fine field. On overlap use
[the polar estimate, §3.2](second_inherited_lift.md) before its
cell specialization. With adjoint chord bound $e$ it gives
$W\le14\operatorname{Re}D+(1-\sqrt{1-42e})1$ by expanding the
full Wilson kernel square and its polar identity. Since
$A_l(1-\sqrt{1-42e})\le1/2$, (2) implies
$\|f\|^2\le2\|Q_lf\|^2+28 A_l\operatorname{Re}\langle f,D f\rangle$.
This proves (3) at $m=0$ and hence on $[0,1]$ by convexity.
No such argument is used on the other overlap histories.

For the stationary width-$b$ calculation write
$L=D_m+s_bQ_b^\dagger Q_b$, $G=L^{-1}$ at $U_*$, and use

$$
 D'_b=c_b^{-1}(1-s_b Q_bGQ_b^\dagger),\qquad
 T=(\sqrt b\,c_b)^{-1}GQ_b^\dagger\chi_b,\qquad
 {\cal C}=-s G C^{-1}.                                             \tag{4}
$$

All have the compact row, column and rooted estimates at prescribed
finite jet order by [product Wick, §4](product_wick_dec12.md).
Indeed the stationary half-overlap has them by the guarded sign
expansion of the gauge proof with no Gaussian arguments. The
Wilson hops and $Q_b$ use fixed words at the actual stationary
center. The upper bounds on $L$ follow also from
$\|D_W(m)\|\le8+|m|$, $\|D_m\|\le1$ on overlap and coisometry.
The original real orientation gives a positive lifted Pfaffian
at the stationary field by accretivity and continuation to the
identity. Here the charge-compatible reality follows from the
same real color and spin symmetries as for the original lift:
the projection is real, spin independent and symmetric.
On the overlap complement it is enough that $D_m+s_bQ_b^\dagger Q_b$
is accretive. Adding a positive scalar and then letting it decrease
to zero proves nonnegative Pfaffian there, allowing zeros.

## 3. Every fine Berezin variable and the exact stationary contact

Let $\rho_b$ be the actual terminal density after integrating
the full fine field in (3) of the gauge proof. With its scalar
$\mathcal N_*$ and $F_\omega=F_\omega(U_*)$ the result is

$$
\begin{aligned}
 \rho_b={}&\mathcal N_*
   \frac{\operatorname{Pf}(CL)}{\operatorname{Pf}(C)}
   e^{s\chi_b^T C D'_b\chi_b/2}\\
 &{}\times\left(\int dH(\omega)
        \exp\left[\eta^TF_\omega T
          +\tfrac{s}{2}\eta^TF_\omega G C^{-1}F_\omega^T\eta
             \right]\right)\exp\Delta_b ,\\
 &\hspace{20mm} \|\Delta_b\|\le C g^2 .
\end{aligned}                                                       \tag{5}
$$

$\operatorname{Pf}(C)=1$ on the stated overlap lattices. The
Wilson hopping factors of the gauge proof are unchanged.
All exact identities use the original positive or negative
exponent. The minus sign on the Wilson exponent gives no extra
Pfaffian sign on $12V$ coordinates since $6V$ is even.

To verify (5), let $I_*$ be the log of the stationary frame
integral **before** fine Berezin integration. The full exponent
besides the stationary Gaussian is $I_*+\mathcal R$ with
$\|\mathcal R\|\le Cg^2$. Completing (1) of the gauge proof in
$\lambda$ gives (4) by the charge identity
$C_f Q_b^\dagger=Q_b^\dagger C_b$. Indeed $LT=
(\sqrt b\,c_b)^{-1}Q_b^\dagger\chi_b$ and the induced term
$-sT^T C_f LT/2$ gives $D'_b$. After translation, the normalized
remaining integral is

$$
  \mathbb E_{\cal C}\exp\{ I_*(\xi+T,\eta)+z\mathcal R(\xi+T,\chi_b,\eta)\}.
                                                                         \tag{6}
$$

Here $z$ counts the correction and will be set to one. At $z=0$
interchange the frame and Wick integrals. At each frame the left
source gives $\exp(\eta^TF_\omega T-
\eta^TF_\omega{\cal C}F_\omega^T\eta/2)$, exactly the second
line of (5) before $\exp\Delta_b$. This proves the contact sign.
All terms with positive original-source degree from the frame
integral are kept, even at $g=0$.

For the estimates first fix any finite retained radius. Choose
the integrated radius using (2)–(3) of the product Wick proof
for (4), increasing also the radius in the gauge proof **before**
selecting its small coupling. Shrinking the shared spatial exponent
or mark radii never increases the required integrated radius.
At a common exponent $a>0$ choose $0<2\delta<a$ as in that proof.
Obtain a finite bound for the endpoint at positive source radii,
then reduce them so $\|I_*\|\le\delta/32$, taking $\delta\le1$.
For $\|\mathcal R\|\le C_0g^2$ take $z$ radius
$\delta/(32(1+C_0)g^2)\ge1$. Equation (4) of product Wick bounds
the whole connected log of (6) by $\delta/4$ at $a-2\delta$.
Subtracting its constant coefficient in $z$ and evaluating at one
costs at most $8(1+C_0)g^2$. This proves (5), including the
generated scalar. Only stationary $G$ was needed in this argument.
The identity holds for general original spectators by direct
transport. For extra non-linear source insertions the endpoint is
their actual shifted Wick integral in (6), with the same estimate
under the gauge proof's radius assumptions.

## 4. Sharp sets of rough events in the actual lifted scalar

Use the local tags in §5 of the gauge proof for the actual
intermediate and fine plaquettes. The constants here can depend
on their fixed threshold $\epsilon>0$. At tag radii
$\exp(c/(2g^2))$, the pre-Berezin log difference has cost at most
$C\exp(-c/(2g^2))$ because every term has at least one tag and
the estimate holds at twice this **logarithmic** radius. Add this
difference to the exponent of (6) at $z=1$. It fits the remaining
$\delta/16$ by choosing $g$ small. The same product proof now
controls the log of the actual tagged output divided by the
untagged one, in the rooted norm at these large radii. Its cost
at unit radii is at most $C'\exp(-c/(2g^2))$, with all original
source degrees. This includes the operation of setting a collection
of $t_p$ equal to $-1$ to form a smooth exclusion.

The scalar $\rho_b(B,0,0)$ is strictly positive by (5) and the
real sign on each history in §2. Its law on the original fiber
uses precisely the original gauge factors times
$c_b^{6V_b}\operatorname{Pf}(C[D_m+s_bQ_b^\dagger Q_b])/
\operatorname{Pf}(C)$, normalized by that scalar. This identity
follows by taking $\chi_b=\eta=0$ in the original integral,
without using any inverse. For a set $K$ of distinct test faces,
set the corresponding $t_p$ to $\exp(c/(2g^2))$ and all others
to zero. The logarithm of the scalar ratio is at most $C'|K|$:
every nonconstant term includes at least one tag anchored at a
face in $K$. The pointwise product of tag factors on the event
that all those chords are at least $\epsilon$ is at least
$\exp(c|K|/(2g^2))$. Thus

$$
 \boxed{\displaystyle
 \Pr_{\rho_b(B,0,0)}
   \big(\|P_p-1\|\ge\epsilon\ \text{for every }p\in K\big)
 \le e^{(C'-c/(2g^2))|K|}.}                                        \tag{7}
$$

This is local, with no volume prefactor and no factor depending
on the diameter of $K$. Nonnegativity is used only for this sharp
scalar event inference. The all-source assertion preceding (7)
is for the smooth factors. Neither one restricts the defining
physical integral to small intermediate fields.

## 5. The next lifted quadratic of the integrated action

Read the actual logarithm of (5), separating its scalar and writing
the rest as in [the second lift, §5](second_inherited_lift.md),

$$
 \tfrac{s}{2}\chi_b^TC_b D_1\chi_b+\eta^TM_1\chi_b
                 +\tfrac{s}{2}\eta^T H_1\eta+I .                    \tag{8}
$$

The subscript 1 here indicates the input to the next step after
the given block. $D_1,M_1,H_1$ are its complete degree-two
coefficients and $I$ the entire remainder. At positive fixed
radii removing two coordinates costs their reciprocal radii.
Rows and columns are bounded by rooting at the corresponding site,
and the sum over both endpoints with any support site fixed is
bounded by the original rooted norm times the fixed charge and
coefficient multiplicities. In particular the actual
$D_1-D'_b$ has row, column and rooted bounds $C g^2$, since the
stationary frame log has positive original-source degree. The
mixed and contact terms have finite bounds, including all their
real jets. Reality and charge symmetry for the source-free quadratic
can also be seen directly by taking its coefficient in the original
Berezin integral. Where the lift is nonsingular the identity is
Gaussian with those symmetries. Replacing $D_m$ by $D_m+t1$ and
letting $t\downarrow0$ gives the same linear coefficient identities
by polynomial continuity also at a singular history. One takes
the logarithm only after integration and division by its strictly
positive scalar.

Let $Q$ denote the actual next ternary row at $B$. For an arbitrary
retained vector $v$ take
$f=(\sqrt b\,c_b)^{-1}GQ_b^\dagger v$,
$r=Q_b f/\sqrt b-v$ and $q=Qv$.
From $Lf=(\sqrt b\,c_b)^{-1}Q_b^\dagger v$,

$$
\begin{aligned}
 \operatorname{Re}\langle v,(D'_b+Q^\dagger Q)v\rangle
 &=\operatorname{Re}\langle f,D_m f\rangle
                  +\|r\|^2/c_b+\|q\|^2,\\
 s_{3b}\|Q_{3b}f\|^2
 &=\frac{\|q+Qr\|^2}{1+c_b}
 \le\|q\|^2+\|r\|^2/c_b ,\\
 \|v\|^2&\le2\|f\|^2/b+2\|r\|^2 .
\end{aligned}                                                       \tag{9}
$$

In the second line $b s_{3b}=1/(1+c_b)$ and $Q$ is a coisometry.
Use (3) at width $3b$, leaving half the two residual squares.
Since $b\alpha_{3b}\le1/(2c_b)$, the first line of (9) is at
least $(b\alpha_{3b}/2)\|v\|^2$. Choose $g$ so the operator error
in $D_1$ is at most $b\alpha_{3b}/4$. This proves

$$
         \operatorname{Re} L_2\ge(b\alpha_{3b}/4)1,\qquad
         L_2=D_1+Q^\dagger Q.                                       \tag{10}
$$

In particular at $b=3$ it uses the **actual first integrated**
hard-law quadratic. The actual compact extensions in (8) now
give the inverse, log Pfaffian, translation, mixed and contact
blocks by §4 of product Wick on the same domain. The accretive
homotopy chooses the log branch. These bounds can be taken
uniform for $g$ small because the upper and lower bounds and
the input array bounds are uniform there.

## 6. Full nonquadratic integration after the next lift

Keep the scalar of (8), the factor $3^{-6V_{3b}}$, and the oriented
lifted Pfaffian of $C_bL_2$. The outside Gaussian exponent in
$\chi_{3b},\eta$ is exactly

$$
\begin{aligned}
 &\tfrac{3s}{2}\chi_{3b}^T C_{3b}(1-QL_2^{-1}Q^\dagger)\chi_{3b}\\
 &+\sqrt3\,\eta^T M_1 L_2^{-1} Q^\dagger\chi_{3b}
   +\tfrac{s}{2}\eta^T(H_1+M_1L_2^{-1}C_b^{-1}M_1^T)\eta .
\end{aligned}
$$

To this add the logarithm $W$ in (1) of product Wick, using
$Q_2=Q$, $C_1=C_b$, the new retained field $\chi_{3b}$ and the
**whole** $I$ from (8). The input choice for (4) there is now
available on both hard routes.

First obtain (5) at retained radius one and some positive
original-source radii, to determine the uniform bounds of
$D_1,M_1,H_1,L_2^{-1}$, independent of any later choice of large
radius. Fix the desired next retained radius. Use these bounds
to select the integrated radius $h$ for the substitution (2) of
product Wick including the translation in (1) there. Repeat (5)
at retained radius at least $h$. This estimates the **same**
coefficients on the physical domain, possibly with other extensions.
Use the old arrays for the matrices and the new arrays for the
remainder after deleting its scalar and degree-two part. Restrict
to the common positive exponents, mark radii, caps and coupling
intervals. Decreasing these radii only reduces the substitution
costs.

The higher endpoint terms include a source. Reducing the last
common original-source radii by a factor $0<\xi_0\le1$ thus gives
$\|I\|\le C_h g^2+\xi_0 C_{h,*}$. The second constant can be taken
zero for linear rows with a frame-independent stationary Gaussian.
For arbitrary rows keep that endpoint cost. Choose $\xi_0$, then
$g$, so the bound meets §3 of product Wick at the common exponent.
Consequently

$$
 \boxed{\displaystyle
        \|W\|\le4(C_hg^2+\xi_0 C_{h,*}).}                            \tag{11}
$$

This is an all-degree rooted sum of compact suprema, including the
scalar, with positive exponential weight on the cardinality of
the **actual link supports** and all prescribed finite real jets.
In particular grouping atoms with the same support $X$ gives
$\|e^{W_X}-1\|\le e\|W_X\|$ for individual unweighted costs at
most one. The weighted sum of these deviations can meet any
prescribed smaller budget by the same radius and coupling choice.
This does not move the scalar action $S_B(v^*)/g^2$ into a
small-interaction norm.

## 7. The next gauge integration and the limits of the estimate

At a small terminal field of width $3b$, apply (5) directly at
$3b$ with the corresponding constants, reducing the cap to meet
all required bounds. The $3b$ domain in (1) for this output alone
is sufficient. This is the integral of the exact previous output
over **all** intermediate gauge fields, by the original ordered
Haar and Berezin composition. The conditional estimate (7) at
width $3b$ includes any specified plaquettes of the width-$b$
field. The proof of this total integral uses no continuation of
(11) as the physical answer outside its cap. Symmetry, axial or
breaking identities transported by the original normalized kernels
are unaltered because the operations are coefficientwise equalities
of those kernels, with arbitrary insertions retained.

In particular this gives a two-step estimate at small final
curvature while keeping the whole first complement, and a separate
shifted estimate at small intermediate curvature. Both are in
conditional units. For a partition or physical correlator one must
still integrate the terminal density and every retained coordinate,
divide by the original $Z_m$, and pay every physical row factor.
A conditional scalar at fixed $B$ is different from $Z_m$.
The estimates leave the rough **terminal** part in those units
open. They do not give uniform constants as $j$ varies,
a calibrated Wilson trajectory or C14–C18 closure. In particular
there is no conflict with the
[loss of kernel detection](iterate_1212/overlap_blind.md) on
individual overlap histories at growing widths.

Inputs at the stated main include the second lift
`b199fbe45a9bffa833a9e6792d5f55a25a75681c`,
[Wilson composition, §5](wilson/inputs/04_exact_blocking.md)
`e002bf79664cbee709479407f7ae9a9728935fc1` and
[overlap composition, §3](../overlap_adjoint_20261205/uv20_exact_blocking.md)
`f1c9be16f985bef85869c7c86f04981537aa3ca4`.
The gauge estimate used is `6025870395922eaacd5964da241685c81f2d3447`,
blob `bb2a55ee8bba819a51c84b72efc9c6e51e30897c`, with the
product Wick and hard-fiber revisions pinned there.
[Exact checks](check_fixed_output_dec12.py) test the source and
normalization formulas including singular histories, the recursive
energy split and finite event weights.
