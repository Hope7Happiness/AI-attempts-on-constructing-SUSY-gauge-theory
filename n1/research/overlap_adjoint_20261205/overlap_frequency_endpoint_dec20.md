# The complete terminal integral below surface order and convergence at power four thirds

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.
Use the [frequency conventions](overlap_frequency_gauge_dec20.md)
and [thermal bounds](overlap_frequency_pressure_dec20.md) at
**27f9e88f2236f5fc7bf08937c7319d79e1fe7f54**.

Use [mixture (1)](overlap_frequency_mixture_dec20.md) at
**0d2c5b89adaf78a1555d00d82bd4487c86ea3dd4** and
[frequency sources §§1–3](overlap_frequency_sources_dec20.md).
Keep $N=32b$, $b=3^i$, $V=N^4$, $A=N^3$, one antiperiodic
temporal spin, periodic space and the original unshifted
gauge integral. For $1\le\beta\le N$ write
$$
                    a=A\beta^{-1/15}(1+\log\beta).
$$
The estimate uses the original single-Majorana law. It is
uniform for every $0\le m\le1$, including zero.

## 1. All ranks and the full physical top coefficient

Use $Z_m=\int p_m\,d\mu_\beta$ and delete the first $r$
increasing complex singular slots in $p_m=|\det D_m|^{1/2}$
to form $p_m^{[r]}$. We obtain
$$
 \boxed{\begin{aligned}
     0\le\log(Z_{e^{-t}}/Z_0)
               &\le C[a+V(1+\log t)/t] &&(t\ge1),\\
     0\le\log\frac{\int p_m^{[r]}\,d\mu_\beta}{Z_m}
               &\le C\left[a+
                    \sqrt{Vr(1+\log(2+V/r))}\right] &&(1\le r\le12V).
 \end{aligned}}                                                       \tag{1}
$$
For $\beta$ above the absolute threshold, the physical period
satisfies $N/2\ge 2\lceil\beta^{2/15}\rceil+2$ for all
sufficiently large $N$. For $t\ge C_1 N(1+\log N)$ apply
mixture (1). Up to that threshold use
[frequency mass (1)](overlap_frequency_mass_dec20.md), since
$(1+\log t)/t$ is nonincreasing and at least $c/N$ there.
For bounded $\beta$ use the latter comparison everywhere
since $A\le C a$. Constants absorb the finite initial sizes.
Apply the rank lifting in frequency sources §1 with
$t=\max(1,\sqrt{V(1+\log(2+V/r))/r})$ to get the second line.
This includes the full determinant strata of zero mass. For
$r=0$ the deletion log is zero.

For $r=12\cdot32^4$ fixed and $b\ge3$ let
$T_b=c_b^{r/2}\operatorname{Pf}(C[D+(bc_b)^{-1}Q_b^TQ_b])$,
with $c_b=(1-b^{-1})/2$, the unaltered transports and
the positive charge orientation. Use the same complete
ordered unit-row readings $I$ and gauge spectators as
in frequency sources (2), with the empty reading included.
The same noise and minor calculation now gives
$$
 \boxed{\begin{aligned}
      0&\le\log\frac{\int\sup|I|\,d\mu_\beta}{Z_0}\le C_r a,\\
     -\tfrac r2\log2&\le\log\frac{\int T_b\,d\mu_\beta}{Z_0}
                                                      \le C_r a.
 \end{aligned}}                                                       \tag{2}
$$
Indeed the extra term at fixed rank is at most
$C_r N^2\sqrt{1+\log N}\le C_r a$ since $a\ge N^{3-1/15}$.
For $\beta\to\infty$ these log ratios divided by $A$ tend
to zero. The right sides still grow with $N$ and do not
settle the [constant ratio criterion](terminal_normalization_equivalence.md).

## 2. A uniform exceptional integral at the endpoint

Take any sequence $\beta\to\infty$ in the indicated range.
For all matrices $D'=D_m+E$ with $\operatorname{rank}E\le r$,
$\|E\|\le B$ at fixed $r,B$, write
$$
 H_{4/3}(D')=\frac1V
             \sum_{j\ {\rm slots}} |\log\sigma_j(D')|^{4/3},
 \qquad
 h_{4/3}(m)=12\int_{[-\pi,\pi]^4}
                         |\log q_m(k)|^{4/3}\frac{d^4k}{(2\pi)^4}.
$$
Here $q_m^2=m^2+(1-m^2)q_0^2$ with $q_0$ the singular
value in [free anchor §1](free_anchor.md). Ignore one point
of zero momentum in the integral. Set a weighted test to
zero when $D'$ is singular. For every $\epsilon>0$ there
is $c_\epsilon>0$ such that for all sufficiently large $N$,
uniformly in the original mass,
$$
 \boxed{\displaystyle
 \frac1{Z_m}\int\sup_E\left[
       |\det D'|^{1/2}
       \mathbf1_{\{|H_{4/3}(D')-h_{4/3}(m)|>\epsilon\}}
                                \right]d\mu_\beta
                        \le e^{-c_\epsilon A}.}                     \tag{3}
$$
Constants can depend on $r,B$. The supremum is before
integration and includes fields with a kernel lifted by $E$.

To prove (3), set $x_j=\log^+(1/\sigma_j(D'))$.
Repeat the dyadic estimate in frequency sources §3 with
(1) in place of frequency mass. The last dyadic $s$ may
now be taken as the first one at least $N^2$. At every test
the rank term $r s\le2r N^2$ and the logarithm of the number
of tests are bounded by $C_r a$.
At the last test $V(1+\log s)/s\le C a$ as well.
Consequently, except on readings of supremum weight at most
$e^{-z}Z_m$ with $z\ge0$,
$$
 \sum_{j\ {\rm slots}}(x_j-s)_+
      \le C_{r,B}\,[a+z+V(1+\log s)/s]\quad(s\ge1),\qquad
                 \max_j x_j\le C_{r,B}(a+z).
$$
The maximum bound uses $N^2\le a$. The count above $v\ge2$
is at most $C_{r,B}[(a+z)/v+V(1+\log v)/v^2]$.
For $u\ge2$ multiply this count at $u$ by $u^{4/3}$ and
integrate the count with $(4/3)v^{1/3}\,dv$ from $u$ to
the maximum, taking zero if $u$ is larger. Thus
$$
 \frac1V\sum_{\substack{j\ {\rm slots}\\x_j>u}}x_j^{4/3}
       \le C_{r,B}\left[
             \left(\frac{a+z}{A}\right)^{4/3}
                 +\frac{1+\log u}{u^{2/3}}\right].                  \tag{4}
$$
Here $A^{4/3}=V$ exactly.

Choose fixed $u$ larger than $\log(1+B)$ and large enough
to make the second term and the free tail small compared
with $\epsilon$. This is possible uniformly in $m$ since
$q_m(k)\ge q_0(k)\ge c|k|$. Choose $z=c A$ with $c>0$
sufficiently small, then increase $N$ so $a/A$ is small.
This makes the first term in (4) small as well. For the
truncated statistic use [logarithm tail (6)](overlap_logarithm_tail_dec20.md).
Its polynomial approximation and closed-word proof at fixed
$u$ require only the closed Wilson gap, $\|D_m\|\le1$ and
sufficiently large periods. Changing $D_m$ to $D'$ changes
the truncated mean by at most $C_u r/V$ by singular-value
interlacing. Thus an error larger than the remaining tolerance
forces $\sum_{f\ {\rm faces}}E_f\ge c_{u,\epsilon}V$.
By [offsets (2)](overlap_frequency_offsets_dec20.md) and
the shifted vacuum bound there, this event costs at most
$(1+B)^{r/2}e^{C V-c_{u,\epsilon}\beta V/2} Z_m$ even
for the supremum, since at most $r$ singular slots can
exceed one. For sufficiently large $N$ the latter cost
and $e^{-z}Z_m$ give (3).

## 3. The physical probabilities

For the vacuum and fixed-rank deletion probabilities use
$E=0$ and replacement of the deleted slots by one in singular
frames, respectively. For the true terminal probability take
$m=0$ and $E=(bc_b)^{-1}Q_b^TQ_b$. The normalization lower
bounds in (1)–(2) convert (3) into an exponentially decreasing
exceptional probability in each case. The uniform bounds at
all positive moment orders of frequency sources (4) then
give convergence of $H_{4/3}(D')-h_{4/3}(m)$ to zero in
every fixed positive absolute moment, by truncation or
Cauchy–Schwarz. Along the ternary sequence the probabilities
in (3) are summable at each positive rational tolerance,
giving almost sure convergence under any common coupling.
The terminal statement concerns the shifted fine matrix.
It gives no estimate on the least singular value of
the finite terminal Schur operator.

The [finite checks](check_overlap_frequency_endpoint_dec20.py)
test the tail transfer, rank range, the shifted kernel and
the exact endpoint powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
