# The height difference of two translated resolvents

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**fcf3f2d092f3446d3b4547941baa4109aa82f4bf**.

Keep the thermal law of [corner frames §1](overlap_corner_frames_dec19.md),
including all $0\le m\le1$. This trace argument also applies separately
to the pure Wilson action and $D_W(m)$ on its compact real mass intervals
inside $(-1,\infty)$, at either parity of the period, in
[plane spectrum §1](../november_majorana_transfer_20261201/wilson_plane_spectrum_dec19.md).
Use the columns and the single event in that proof, with the
[sharper threshold](../november_majorana_transfer_20261201/wilson_plane_scale_dec19.md)
$$
 q_0=\ell^2/\sqrt\beta,\qquad q=\ell^4/\sqrt\beta,\qquad
 T=1/q,\qquad \ell=1+\log\beta .
$$
Write $A=\mathrm{chir}\,D_m$, $G_t=(A-\mathrm i t)^{-1}$ and
$\mathrm f$ for the free field on the identical thermal grid.
Let $F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$.

## 1. Height estimate

For any fixed $B>0$, outside pure probability at most $e^{-BVq_0^2}$,
simultaneously for the indicated masses and $0<t\le1$,
$$
 \boxed{\displaystyle
 V^{-1}|\partial_t(F_m(t)-F_{m,\mathrm f}(t))|
 \le C_B\left(t\ell q^2+q^4/t\right).}                             \tag{1}
$$
The first term gains a power of $t$ at the cost of a logarithm.
We use the cancellation across **opposite** heights also in the
term linear in the transported error.

For $r=1+\operatorname{dist}(x,y)$ in graph distance use
$K_t(x,y)=Q_y(x)\chi_y(x)G_{t,\mathrm f}(x,y)$ of plane spectrum,
with the averaged adjoint transport $Q_y$, the cutoff one through
$T$ and zero from $2T$ onward. Set $L_t=(A-\mathrm i t)K_t-1$.
In one column the residual is the sum
$$
 (A Q_y-Q_y A_{\mathrm f})\chi_y G_{t,\mathrm f}
             +Q_y[A_{\mathrm f},\chi_y]G_{t,\mathrm f}.
$$
There is no explicit height in either operator to the left of
the free column. By
[free kernels (4)](../joint65_20261211/joint_projected_residual_dec12.md)
the blocks of either free resolvent and of the difference of the
two cost $Cr^{-3}$ and $C t r^{-2}$, respectively.

## 2. One color trace at a fixed displacement

Write $O(x,x')$ for the adjoint link to $x$ from an adjacent $x'$.
For $r\le3T$ we claim
$$
 V^{-1}\sum_{\substack{y\\\mathrm{sites}}}
 |\operatorname{tr}_{\rm color}Q_y(x)^*
        (O(x,x')Q_y(x')-Q_y(x))|
                     \le C_B\ell^5 r/\beta ,                         \tag{2}
$$
where $x-y$ and $x'-x$ are fixed. Use an independent path $R$ for
the factor on the left and the coupled paths $S,S'$ on the right
in plane spectrum §2, including the extra hop in $S'$.
For real orthogonal products,
$$
 |\operatorname{tr} R^*(S'-S)|
 \le \|R-S\|_{\rm HS}\|S'-S\|_{\rm HS}
                 +\tfrac12\|S'-S\|_{\rm HS}^2 .
$$
This follows by subtracting $S$ from $R$ and using
$\operatorname{tr}S^*(S'-S)=-\|S'-S\|_{\rm HS}^2/2$.

Fix the choices of paths at the given displacement, measuring
offsets from $y$. By sorting runs and
[rectangles (3)](../november_majorana_transfer_20261201/wilson_plane_rectangles_dec19.md)
at zero threshold, the root mean square of $\|R-S\|_{\rm HS}$
over translations is at most $C_B\ell^2 r/\sqrt\beta$.
Indeed each of at most $C\ell^2$ interchanges costs at most
$C_B(r+r^2 q_0)/\sqrt\beta$ in this norm, and $r q_0$ is bounded.
At a first common anchor of side $d$ the shared path cancels on
the right. The corresponding bound on $\|S'-S\|_{\rm HS}$ is
$C_B\ell^2 d/\sqrt\beta$. On the remaining event of no meeting
or unequal final scales use $d=r$. Each of these events has
probability at most $C/d$, with $d\le Cr$. Hence Cauchy–Schwarz
over translations **before** averaging these probabilities gives
a cost per level of
$$
           \frac{C_B}{d}\frac{\ell^4}{\beta}(rd+d^2)
                     \le C'_B\ell^4 r/\beta .
$$
There are at most $C\ell$ levels. This proves (2) without replacing
a mean of path products by an orthogonal matrix.

## 3. Two residual estimates

First,
$$
             \|L_t-L_{-t}\|_{\rm HS}\le C_B\sqrt V\, t q .           \tag{3}
$$
Indeed on a shell $R\le r<2R$ the first term of the column has
root mean square block bound $C_B t R^{-2}\ell^3/\sqrt\beta$
by (3) of plane spectrum at threshold one. There are at most
$CR^4$ displacements. The fixed contour identity
[smoothed transport (5)](../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md)
only convolves the hopping error with an exponential of fixed
decay rate. Summing the Hilbert–Schmidt bounds of $C\ell$ shells
costs $C_B\sqrt V\,t\ell^4/\sqrt\beta$. The cutoff commutator
has block cost $CtT^{-3}$ on $T/2\le r\le3T$ and costs
$Ct e^{-c(T+r)}$ outside this annulus, by the Lipschitz cutoff
and the free difference estimate. Its norm is at most
$C\sqrt V\,t/T$. This proves (3).

Second,
$$
    V^{-1}|\operatorname{Tr}(K_{-t}^*L_t-K_t^*L_{-t})|
                                      \le C_B t q^2 .                \tag{4}
$$
Subtract one of the two free endpoint factors at a time.
For the hopping part the two free costs multiply to at most
$Ct R^{-5}$ on the same shell. Apply (2) to the single
color trace. On overlap, moving $Q_y^*$ past the first Wilson
contour resolvent as in smoothed transport §3 leaves a term
with two hopping errors. Its color cost averaged over $y$ is
at most $C_B\ell^6/\beta$ by (3) of plane spectrum at threshold
one and Cauchy–Schwarz. All shifts of the displacement in these
bounds are summed against fixed exponentially decreasing kernels.
Replacing $r$ by $1+\operatorname{dist}(z,y)$ costs at most a
power of $1+\operatorname{dist}(x,z)$ in either direction.
Arguments beyond $3T$ from a point inside $2T$ give exponentially
small errors, still multiplied by $t$. Thus the hopping cost
per volume on the shell is at most
$$
                 C_B t(\ell^5+\ell^6/R)/\beta .
$$
It sums to $C'_B t\ell^6/\beta$. The commutator part on the
annulus costs $C T^4(t T^{-5})/T=C t/T^2$ after division by
volume, proving (4).

For the last term use the two identities
$$
 G_t=K_t-K_{-t}^*L_t+L_{-t}^*G_t L_t,\qquad
                  G_t-G_{-t}=2\mathrm i t(A^2+t^2)^{-1}.
$$
They follow by multiplying the residual identity on the left
by $G_t$, and using its opposite-height adjoint once. On
$|A|\le q$ the trace of either quadratic remainder costs at
most $C_B V q^4/t$, using the count and
$\|P L_{\pm t}\|_{\rm HS}\le C_B\sqrt V q^2$ there. For the band
$v<|A|\le 2v$, $v=2^j q$, $j\ge0$, let $P$ be its projection.
Then $\|P L_{\pm t}\|_{\rm HS}\le C_B\sqrt V\,qv$ by the same
projected estimate at rank parameter a fixed multiple of $v$,
using the whole space at parameter four if needed.
Telescope the three factors of the quadratic remainder,
retaining $P$ next to the resolvent on both sides.
For a changed residual use (3), for a changed resolvent
use $2t/v^2$. Per volume, each band costs at most
$$
       C_B\big((tq)(qv)/v+(qv)^2t/v^2\big)\le C'_B t q^2.
$$
Sum at most $C\ell$ bands. Since $K_t$ has the free diagonal,
the trace difference divided by $4\mathrm i$ gives (1).

## 4. Integrated error

Let $p_{m,\mathrm f}$ be the positive free Pfaffian and $C_m(u)$
the clipped product at $u=\beta^{-1}$. For $u\le t\le1$,
$$
 \boxed{\displaystyle
 \frac1V\left|\log(C_m(u)/p_{m,\mathrm f})
                      -F_m(t)+F_{m,\mathrm f}(t)\right|
       \le C_B(t^2\ell q^2+\ell q^4).}                             \tag{5}
$$
Integrate (1) from $u$ to $t$, using $\log(t/u)\le\ell$.
For singular values at most $u$ the log difference between
the clip and $F_m(u)$ is at most $\log(2)/4$ per slot. Above
$u$ it is at most $u^2/(4\sigma^2)$ per slot. The count
$C_B V(h^4+q^4)$ therefore bounds the total divided cost by
$$
 C_B(u^4+q^4)+C_B
   \sum_{\substack{v=2^j u\le\|A\|,\ j\ge0\\\mathrm{bands}}}
                      u^2(v^4+q^4)/v^2
             \le C'_B(u^2+q^4).
$$
The free cost is at most $C u^2$ by the thermal inverse square
sum. This proves (5) with no individual inverse at zero height.

[Exact checks](check_overlap_vertical_trace_dec19.py) include the
opposite-height identities, coupled color estimate and band sums.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
