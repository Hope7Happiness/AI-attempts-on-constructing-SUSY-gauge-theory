# The massless terminal integral from the two squared boundary costs

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **87320ba54574b4c4839029e4572e9a985be551aa**.

Keep the original [thermal overlap](overlap_frequency_gauge_dec20.md)
$D=(1+\Gamma\,\mathrm{sign}(H))/2$ with Hermitian Wilson
matrix $H$ and chirality $\Gamma$, $D_m=m+(1-m)D$,
$p_m=|\det D_m|^{1/2}$, $Z_m=\int p_m\,d\mu_\beta$.
Use the original smooth unshifted gauge measure $d\mu_\beta$,
one positive adjoint Majorana power, antiperiodic time,
periodic space, $N=32b$, $b=3^i$, $A=N^3$ and $V=N^4$.
For $1\le\beta\le N$ put
$$
                     a=A\beta^{-3/8}(1+\log\beta) .
$$
All estimates below at $0\le m\le1$ are uniform in the mass.
Compared with [the earlier endpoint (1)–(2)](overlap_frequency_endpoint_dec20.md)
at **36ed81ddb4c2d2025df7300f728992dde6a0dcda**, the common
term in the log upper estimates is multiplied by
$\beta^{-37/120}$.

## 1. Joining at the original denominator

Form $p_m^{[r]}$ by omitting the first $r$ increasing complex
singular slots in $p_m$. We have
$$
 \boxed{\begin{aligned}
  0\le\log(Z_{e^{-t}}/Z_0)&\le C[a+V(1+\log t)/t] &&(t\ge1),\\
  0\le\log\frac{\int p_m^{[r]}\,d\mu_\beta}{Z_m}
         &\le C[a+\sqrt{Vr(1+\log(2+V/r))}] &&(1\le r\le12V).
 \end{aligned}}                                                       \tag{1}
$$

For $\beta$ above the threshold of [the two ends (1)–(4)](overlap_terminal_ends_dec20.md)
at **2a3551dab8fedf7b498fdadf14bc790f44def3c8** first use
$m=e^{-t}$ with $t\ge C_1 N(1+\log N)$.
Write $\tau=\beta^{-1/8}$. Split the crossing gauge products
exactly by [mixture (2)–(3)](overlap_frequency_mixture_dec20.md).
Write $\widehat Z_{N,m}=e^{-6\beta V}Z_m$ for the shifted
integral. With the same auxiliary coordinates $\xi$,
one-half bump and Gaussian product $F_\xi$, internal
shifted gauge product $\widehat w_X$ and internal Haar $dX$,
use the finite positive measure
$$
       d\nu_\xi(X)=\mathbf1_{\{\mathrm{retained\ in\ two\ ends\ §2}\}}
                F_\xi(X)\widehat w_X\sqrt{p_{XX,m}}\,dX .
$$
All positive pairs at fixed $\xi$ are admitted. At mass $m$
at least half the original joined integral is retained.
For mass zero restrict to the same pairs, each doubled
square-root ratio being at least $e^{-1/2}$ by two ends (2).
Apply [relative determinant (1)](overlap_terminal_relative_dec20.md)
at **fb7bfa29768e9f4945a74abc3f9f39e34085e837**, using its
upper bound at $m$ and its lower bound at zero on the
probability $\nu_\xi/\nu_\xi(1)$ on nonempty fibers. This gives
$$
 \begin{aligned}
 \tfrac12\widehat Z_{N,m}
          &\le e^{C A\tau^3}\int\nu_\xi(1)^2\,d\xi,\\
 \widehat Z_{N,0}
          &\ge e^{-1-C A\tau^3(1+\log(1/\tau))}
                                           \int\nu_\xi(1)^2\,d\xi .
 \end{aligned}
$$
Both use the same unrestricted integration in $\xi$. The
lower inequality gives finiteness of the common integral,
the upper its strict positivity. All original integrands
are nonnegative. The conditional determinant bound is an
inequality for each probability separately, so that no
measurable choice of reference symbols over $\xi$ is needed.
Cancel the common integral and the shift. This gives the
stronger $C a$ alone at the indicated $t$.

For $1\le t\le C_1 N(1+\log N)$,
$(1+\log t)/t\ge c/N$. Use [frequency mass (1)](overlap_frequency_mass_dec20.md)
there. For bounded $\beta$ this also suffices for all $t$
since $A\le C a$. This proves the first line of (1) by the
overlap circle. For the second take
$t=\max(1,\sqrt{V(1+\log(2+V/r))/r})$ and use
$$
    p_m\le p_m^{[r]}\le e^{rt/2}p_{\max(m,e^{-t})}
$$
as in [frequency sources §1](overlap_frequency_sources_dec20.md).
The added log costs $rt/2$ and $C V(1+\log t)/t$ sum to
at most $C\sqrt{Vr(1+\log(2+V/r))}$. At $r=0$ the log
ratio is zero. Vacuum zeros with a surviving deleted
product are included.

## 2. Physical source readings

Now fix $r=12\cdot32^4$ and $b\ge3$. Use the ternary
transported coisometry $Q_b$, mean rows $b^{-1/2}Q_b$,
$c_b=(1-b^{-1})/2$, contact $-c_b C_{\rm terminal}^{-1}$
and the original positive charge orientation. For the full
ordered terminal unit-row readings $I$ with up to $r$ rows,
including the empty reading and gauge spectators bounded by one,
and the actual top density
$$
            T_b=c_b^{r/2}\operatorname{Pf}
                    (C[D+(bc_b)^{-1}Q_b^TQ_b]),
$$
we obtain
$$
 \boxed{\begin{aligned}
 0\le \log\frac{\int\sup|I|\,d\mu_\beta}{Z_0}&\le C_r a,\\
 -\tfrac r2\log 2\le \log\frac{\int T_b\,d\mu_\beta}{Z_0}
                                                    &\le C_r a .
 \end{aligned}}                                                       \tag{2}
$$
Indeed in each contact expansion $s$ noise rows and $2k$
means cost at most $c_b^{s/2}b^{-k}p_0^{[2k]}\le p_0^{[r]}$
by frequency sources §1. Sum at most $2^r$ terms and use
(1) and $N^2\sqrt{1+\log N}\le C N^{21/8}\le C a$.
The lower bounds use the empty reading and
[terminal spectral probability](terminal_spectral_probability.md).
All saturation sectors are retained. The right side is
unbounded with $N$. The [constant upper bound](terminal_normalization_equivalence.md)
on the top ratio is still open.

## 3. Stronger logarithmic integrability at the physical coupling

Take the simultaneous family with $\beta/\log N$ bounded
above and below by fixed positive constants. For any fixed
$0\le q<1/2$ use the scalar function
$$
             \Phi(x)=x^{4/3}(1+\log(1+x))^q\quad (x\ge0).
$$
For arbitrary fixed rank and norm bounds $r,B$ take
$D'=D_m+E$, $\operatorname{rank}E\le r$, $\|E\|\le B$,
and form
$$
 \begin{aligned}
 H_\Phi(D')&=\frac1V\sum_{j\ {\rm complex\ slots}}
                                   \Phi(|\log\sigma_j(D')|),\\
 h_\Phi(m)&=12\int_{[-\pi,\pi]^4}\Phi(|\log q_m(k)|)
                                     \frac{d^4 k}{(2\pi)^4}.
 \end{aligned}
$$
Here $q_m^2=m^2+(1-m^2)q_0^2$ for the free singular value
of [free anchor §1](free_anchor.md). Ignore the one zero
momentum in the integral. Weighted exceptional tests are
zero for singular $D'$. For each $\epsilon>0$ and sufficiently
large $N$ the following bound holds:
$$
 \boxed{\displaystyle
 \frac1{Z_m}\int\sup_E
   \left[|\det D'|^{1/2}
      \mathbf1_{\{|H_\Phi(D')-h_\Phi(m)|>\epsilon\}}\right]d\mu_\beta
 \le\exp\left[-c_\epsilon A(1+\log N)^{-3q/4}\right].}             \tag{3}
$$

In fact for $x_j=\log^+(1/\sigma_j(D'))$ use the pointwise
inequality [logarithm tail (3)](overlap_logarithm_tail_dec20.md)
and the dyadic argument of [frequency endpoint §2](overlap_frequency_endpoint_dec20.md)
with (1). The last test is the first dyadic $s\ge N^2$,
so $rs\le2rN^2$ there and $V(1+\log s)/s\le C a$.
With exceptional supremum weight at most $e^{-z} Z_m$
for $z\ge0$ this gives
$$
     \max_j x_j\le C_{r,B}(a+z),\qquad
     \#\{j:x_j>v\}\le C_{r,B}
             [(a+z)/v+V(1+\log v)/v^2]\qquad(v\ge2).
$$
Indeed the rank and log test-count charges are absorbed
by $a$ at every dyadic test. The count uses the positive
part sum at $s=v/2$ as in that proof.
Multiply the count at $u\ge2$ by $\Phi(u)$ and integrate
the count from $u$ to the maximum against
$\Phi'(v)\le C_q v^{1/3}(1+\log v)^q$. The resulting tail
divided by $V$ is at most
$$
   C_{q,r,B}\left[
       \frac{\Phi(a+z)}{V}
              +u^{-2/3}(1+\log u)^{1+q}\right].                    \tag{4}
$$
In the volume term integrate $v^{-5/3}(1+\log v)^{1+q}$
by $v=u e^s$ over $s\ge0$. The other term uses the
maximum and $\int_0^M v^{-2/3}\,dv=3M^{1/3}$.

At the stated coupling,
$$
 \frac{\Phi(a)}{V}\le C(1+\log N)^{q-1/2}(1+\log\log N)^{4/3}
                              \longrightarrow0 .
$$
Take $z=c A(1+\log N)^{-3q/4}$ with $0<c\le1$, so
$\Phi(z)/V\le C c^{4/3}$ and
$\Phi(a+z)\le C_q(\Phi(a)+\Phi(z))$. Choose $u$ large
and then $c$ small in (4). The free tail is uniformly small
by $q_m(k)\ge c'|k|$. The truncated function of the
singular value is continuous on $[0,1+B]$ at cutoff
$u>\log(1+B)$ and has bounded variation, so rank interlacing
changes its mean by at most $C_{u,q,B}r/V$.
For $D_m$ apply the fixed polynomial approximation and
closed-word bound of logarithm tail (6) to this truncated
function. The only inputs to that argument are continuity
of the truncated function, the closed Wilson gap, the norm
bound and fixed tolerance. A remaining error forces
$\sum_{f\ {\rm faces}} E_f\ge c_{u,\epsilon} V$. By
[offsets §1](overlap_frequency_offsets_dec20.md) this costs
at most $(1+B)^{r/2}e^{C V-c_{u,\epsilon}\beta V/2} Z_m$
even for the supremum, since at most $r$ singular values
can exceed one. This and $e^{-z}Z_m$ prove (3).

The vacuum, fixed-rank deletion and true terminal probabilities
use respectively $E=0$, raising the first $r$ singular slots
to one in singular frames, and $m=0$, $E=(bc_b)^{-1}Q_b^T Q_b$.
In each case (1)–(2) give the required normalization lower
bound. The estimates (3)–(4) imply convergence of the
displayed difference to zero in every fixed positive absolute
moment under each of these laws. Indeed (4) at $u=2$ and
$\Phi(a+z)/V\le C_q[1+(1+z)^2]$ give uniform moments of
all orders by the exponential tail in $z$, and (3) supplies
convergence in probability. The normalized probabilities in
(3) are summable at each rational tolerance along the ternary
sequence, giving almost sure convergence under any common
coupling. These are singular logarithms of the indicated fine
matrices. Inverse moments at the terminal scale require a
different estimate.

The [finite checks](check_overlap_terminal_vacuum_dec20.py)
test the common measure cancellation, deletion and kernel
lifting, the rank charges and the powers in (2)–(4).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
