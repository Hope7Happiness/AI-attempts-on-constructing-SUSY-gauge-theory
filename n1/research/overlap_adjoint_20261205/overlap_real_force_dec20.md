# Absolute convolution force with the original Ward coefficient

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Use [real masks (3)–(8)](overlap_real_masks_dec20.md)
at **f455878e0463a95a56d82e0f359368668b8316cd**, with $N=32b$,
$b=3^i\ge3$, $V=N^4$, $1\le\beta\le N$ and $0\le m\le1$.
Keep $a=N^3\beta^{-1/15}(1+\log\beta)$,
$B=1+\beta$, $T_u=1+\log(2+\beta+u)$ and $g^2=4/\beta$.

Use [collar force §§1–5](overlap_collar_force_dec20.md)
at **63b3b045b3248a53ca1dfe60646dd2ca7062c6cd**. Thus $A_e$
is the Euclidean magnitude of the sum of the six convolution
derivatives of the log density on the positive link $e$,
$J_e$ is the largest incident inverse cosine margin and
$f$ realizes it with the prescribed tie rule. On $\mathcal R_e$
that face is removed by the fixed rule of
[simultaneous pieces §1](overlap_collar_pieces_dec20.md).
Fix a radius $R$ large enough for this rule. Let $\Delta_f$
be the decrease to the local minimum of the incident action
on the corresponding mask in real masks §2. Angle, generator,
Haar, spin and thermal seam conventions are unchanged.

## 1. Selected links at positive mass and at the massless endpoint

Write $\langle\cdot\rangle$ for the mean over the $4V$ links
and either the original vacuum probability $\mathbb E_m$
or the complete massless terminal probability $\mathbb E_{\rm top}$
of real masks §3. For every $U\ge1$ in both laws,
$$
 \boxed{\displaystyle
 g^2\left\langle\mathbf1_{\mathcal R_e}
                 \mathbf1_{\{\Delta_f\le U\}}A_e\right\rangle
 \le C\left[B^{-1/6}T_0^{7/3}
          +B^{-1}\{T_U^2(1+\log U)+aU/V\}\right].}                 \tag{1}
$$
In the vacuum at every $m>0$ put $t=1+\log(1/m)$. Then
$$
 \boxed{\displaystyle
 g^2\left\langle\mathbf1_{\mathcal R_e}A_e\right\rangle
 \le C\left[B^{-1/6}T_0^{7/3}
           +B^{-1}\{T_t^3+(a/V)tT_t\}\right].}                     \tag{2}
$$
There is no inverse-margin or inverse-matrix factor in
these integrals. In particular (2) vanishes for $m\ge N^{-A}$
at any fixed $A>0$ on $\beta/\log N$ in a compact positive
interval. The first term bounds the right side up to a
constant in this regime. The average in (2) also bounds
each link expectation up to a fixed factor when the rule
is translation equivariant. One can instead sum over all
six choices of a maximizing face for a bound independent
of how ties are resolved.

Indeed, on $J_e\le 2/s_*$, where $s_*$ is the identity
margin, $A_e$ is bounded. On the remaining collar, by
collar force (1), (2) and (5),
$$
   \left\langle\mathbf1_{\{J_e>2/s_*\}}\right\rangle
           \le C B^{-7/6}T_0^{7/3},\qquad
   \mathbf1_{\mathcal R_e} A_e
           \le C\mathbf1_{\mathcal R_e}(B^2+\Delta_f^2).
$$
Each face is used at most four times. Multiply by
$g^2\le8/B$ and use real masks (6) for (1), (8) for (2).
The bounded central contribution costs $C/B$.

For both laws, on the positive density set take the
inverse $M$ of $D_m$ or, respectively, of
$D+(bc_b)^{-1}Q_b^T Q_b$ with $c_b=(1-b^{-1})/2$.
Keep $W=1+\|M\|_{\rm HS}^2/V$ and the local $L_f'$ of
[trace fillings §§1–3](overlap_trace_fillings_dec20.md)
at **259342a953e29f98c8fa2ade79084ae69a7facef**.
For $D_*\ge1$ and $U=T_0^2 D_*^4$, (1) continues to hold
when its second indicator is replaced by **either**
$$
        \mathbf1_{\{1+\log W\le D_*\}},\qquad
        \mathbf1_{\{1+\log L_f'\le D_*\}} .                        \tag{3}
$$
In fact trace fillings (1) with power four gives
$$
 \mathbb E\frac1V\sum_{f\ {\rm faces}}
       \mathbf1_{\{1+\log W\le D_*\}}
       \mathbf1_{\{\Delta_f>U\}}\Delta_f^2
        \le C T_0^4 D_*^8/U^2=C.
$$
The same calculation for the local condition follows
from trace fillings (5) and the subsequent bound
$\mathbb E e^{Z_f}\le2$. On that condition
$\Delta_f\le Z_f+C_R D_*^2[1+\log(B+J_f)]$, with $J_f$
the largest inverse margin incident on the mask.
The spatial and probability mean of $J_f$ is bounded,
so the fourth moment of the bracket costs $C_R T_0^4$.
This proves (3), including terminal fields on which $D$
has a kernel.

On the logarithmic coupling interval above choose
$D_*=\exp(B^\delta)$ with fixed $0<\delta<1/3$.
Then $T_U^2(1+\log U)\le C_\delta B^{3\delta}$ and
$aU/V\to0$ since $\log U/\log N\to0$. This proves decay
on (3) without a claim about the probability of (3).

## 2. All links up to an inverse margin threshold

Take $B\le H\le N^2$ and use the same two probability laws.
Without any selection, including at $m=0$,
$$
 \boxed{\displaystyle
  g^2\left\langle\mathbf1_{\{J_e\le H\}} A_e\right\rangle
   \le C\left[B^{-1}
        +B^{-1}H^{5/8}T_H^{7/4}
                          (T_H^3+aH/V)^{1/4}\right].}              \tag{4}
$$
Indeed [unrestricted collar (5)](overlap_unrestricted_collar_dec20.md)
at **824a2a9b7b92c0524ac8191635166e04f9d9e1b3**, with
at most four link incidences per face and the terminal
comparison of real masks §3, gives
$$
 \begin{aligned}
 \left\langle\mathbf1_{\{J_e>2/s_*\}}\min(J_e,H)^2\right\rangle
 &\le C\int_0^H
      u\left[\frac{T_H^{7/3}}{(B+u)^{7/6}}
        +\frac{N^3(1+\log N)^2}{V(B+u)}\right]du\\
 &\le C H^{5/6}T_H^{7/3}.
 \end{aligned}                                                      \tag{5}
$$
The fixed terminal rank term is absorbed in the second
summand. Integrate the exceptional tail in its parameter
$z$ as in real masks §3. The second integral is bounded
by $C H^{5/6}$ since $H^{1/6}(1+\log N)^2/N$ is bounded.

Use the central bound as before. For $A_e\le C_1 B$ on
the collar use the collar probability, at cost
$C B^{-7/6} T_0^{7/3}$ after multiplication by $g^2$.
Otherwise collar force (1) gives
$$
          A_e\le C J_e^{3/2}\min(\Delta_f,J_e)^{1/2}.
$$
Here one uses both $A_e\le C J_e^2$ and the one-link
descent, admissible in the larger mask by freezing
all other links. Apply Hölder with powers $4/3$ and $4$
using (5) and real masks (6) at $U=H$. This proves (4).
In particular on the logarithmic coupling interval
$H=B^{8/5}T_0^{-5}$ gives decay at least as fast as
$C T_0^{-5/8}$, since $T_H\le C T_0$ and $aH/V\to0$.
The part with larger $J_e$ still needs control.

## 3. Ordered sources in the original vacuum units

Use the logarithmic coupling interval. Let $I$ be any
bounded-row terminal coefficient including bounded gauge
spectators, at zero mass. Allow a measurable restriction
$\mathcal A$ of the gauge integral. Retain its actual size
$$
                \frac{1}{Z_0}\int_{\mathcal A}|I|\,d\mu_\beta .
$$
For any fixed $K>0$ we have
$$
 \boxed{\begin{aligned}
 &\frac{1}{Z_0}\int_{\mathcal A}|I|
       \frac{g^2}{4V}\sum_{e\ {\rm positive\ links}}
                 \mathbf1_{\mathcal R_e}
                 \mathbf1_{\{\Delta_f\le(1+\log N)^3\}}
                     A_e\,d\mu_\beta\\
 &\hspace{12mm}\le C_K B^{-1/6}T_0^{7/3}
             \frac{1}{Z_0}\int_{\mathcal A}|I|\,d\mu_\beta
                       +C_K N^{-K}.
 \end{aligned}}                                                     \tag{6}
$$
One can **drop the action cutoff** if $\mathcal A$ lies
in the neutral or charged two-plane event of
[local action (6)](overlap_local_action_dec20.md)
at **dc5a3704e3cc8401ca61d5be59405aa42814af00**.
All the fixed spectral, spatial and coupling conditions
there are retained. On *arbitrary* $\mathcal A$ one can
replace the two link indicators by
$\mathbf1_{\{J_e\le B^{3/2}\}}$ if the decay factor
on the right is replaced by $B^{-1/16}T_0^{5/2}$.
This latter rate also holds for the union of that link
set with $\mathcal R_e$ on the indicated spectral events.

To prove these assertions, use the pointwise comparison
$|I|\le C_r T_b\le C'_r p_0^{[r]}$ of
[the terminal criterion](terminal_normalization_equivalence.md)
and real masks §3 at $r=12\cdot32^4$. Use unrestricted
collar (5) and real masks (3)–(5) at $z=N$.
Outside a common exception of $|I|$ integral at most
$C_r e^{-N}Z_0$ the collar count and the truncated squares
used in (1), (4) and (5) hold for the **spatial mean on
each field**, with the same bounds. Indeed $N\le a$
for large $N$, and the additional collar term at threshold
zero divided by $V$ is at most
$C(1+\log N)^2/(NB)$. It is absorbed in
$C B^{-7/6}T_0^{7/3}$. Use the central bound by a constant.
For $U=C_K(1+\log N)^3$ we have $T_U\le C_K' T_0$,
$aU/V\to0$. At $H=B^{3/2}$ the second term of (4)
costs $C B^{-1/16}T_0^{5/2}$, which absorbs the
selected rate $B^{-1/6}T_0^{7/3}$ as well.
On the common exception the respective restricted
integrands after removing $|I|$ are at most
$C(B+U^2/B)$ or $C H^2/B$. This proves (6) for these
thresholds with error at most $C_K N^{-K}$.

For the untruncated selected case put $T=1+\log N$ and
take $U=C_R[T^3+(K+6)\log N]$ with the constant of local
action (6). On the prescribed event $|I|\le C_r p_{\rm hard}$
by [saturated comparison §1](overlap_collar_saturation_dec19.md)
at **82d068e424fefd9d3a06ece20c8bb4970ccc9c08**. For
$u\ge U$, the integral over $\max_f\Delta_f>u$ in the
original vacuum units is bounded by
$C_r\exp(T^3-u/C_R)$, also in the presence of fully
saturated exact zeros. Integrating this tail against
$2u\,du$ and adding $C_r(U^2+B^2) N^{-K-6}$ bounds
the removed part by $C_K N^{-K}$ using the selected
link bound in §1. This gives the stated extension.

For example, on the neutral test of
[complete low minors (3)](overlap_collective_terminal_dec19.md)
at **c93c85d42f90cccdab5f4d0940d2873be81b5609**, intersected
with the spectral event above, the size multiplying the
decay factor in (6) is bounded by a constant. This follows
by the contact estimate and the bounded contact coefficient.
On its protected test (5) with the required two-plane
and coupling hypotheses the size is at most
$C_\rho N^{-(\delta-8c)k+\rho}$ with the same
$\delta,c,k$ and any fixed $0<\rho<(\delta-8c)k$ there.
No bound on the mass of the complement follows.

## 4. The two terms at a site

In [the physical force (3)](ward20_current_and_defect.md)
at **e15e7ad13ed0742d07ce68b7cd1c07cabbcfda36**
apply the indicated restriction to each link derivative
in the convolution term. Its absolute pairing with a
unit color row costs at most $g^2/2$ times the sum of
the two restricted $A_e$, by orthogonality of the backward
adjoint transport. Each link occurs twice in the site and
direction mean. Thus (1)–(4) and (6) apply to that mean,
using a common coefficient $I$ in (6) or any common positive
majorant satisfying its two density comparisons where used.
All zero-weight derivatives use the original smooth
weighted definition. This calculation leaves the extreme
unselected links, unrestricted terminal normalization,
physical support sums with growing weights and the other
Ward terms open.

[Exact finite checks](check_overlap_real_force_dec20.py)
test the exponents, link counts, tail integration and both
transported terms.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
