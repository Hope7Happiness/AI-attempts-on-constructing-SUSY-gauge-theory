# Local action comparisons through every massless singularity

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **b15f5ac0f49251a24e19824042bd3b2dc19fc424**.

Use the original [thermal adjoint half overlap and gauge factors](overlap_thermal_masks_dec20.md)
with $N=32\cdot3^i$, $V=N^4$, $T=1+\log N$,
$0\le\beta\le N$, $0\le m\le1$, $D_m=m+(1-m)D$ and
$p_m=|\det D_m|^{1/2}$. Write $d\mu_\beta$ for the gauge
product times probability Haar, $Z_m=\int p_m\,d\mu_\beta$.
All integrands below are set to zero off the open gauge support.
Keep periodic gauge and spatial spin and antiperiodic temporal spin.

## 1. Simultaneous comparison

For each set $M$ of $k\ge1$ positive links write
$$
 S_M(U)=
 \sum_{\substack{f:\,\partial f\cap M\ne\varnothing\\
                       \mathrm{incident\ faces}}}
 \left[\beta E_f+\log\frac{w(1)}{w(U_f)}\right],\qquad
 E_f=1-\operatorname{Tr}(U_f)/2 .
$$
Here $w$ is the original convolution. Use each face once.
Minimize $S_M(Y)$ over fillings agreeing off $M$, with each
angular displacement at most $1/58$. Write $L_M^*(U)$ for
this minimum. Assign infinite cost at or outside the support
boundary. The extended cost is lower semicontinuous, the input
itself has finite cost, and the chart constraint is closed.
Compact projection gives measurable sublevels. In contrast to
[local comparison §1](overlap_collar_comparison_dec19.md) at
**57cb0b064e57f1f0466cb3630fb14b9e2bea3d81**, no prescribed
margin at the minimizing field is required.

For integer $0\le r\le12V$, let $p_m^{[r]}$ delete the least
$r$ complex singular slots, retaining the square root on each
remaining slot. Allow raw Lie arrays $X$ vanishing off $M$,
$\max_e\|X_e\|\le1/55$, and complex $|z|\le3/2$.
Write $D_m(z)$ for the holomorphic continuation under
$U_e\mapsto\exp(zX_e)U_e$ of local comparison (2)–(3).
Define
$$
 H_{M,r}=\max_{X,z}
               \left\|\bigwedge^{12V-r}D_m(z)\right\|^{1/2}
               \ \ge\ p_m^{[r]} .
$$
The maximum uses the operator norm on the exterior power,
with degree zero norm one. It is measurable by continuity
on the compact parameter set. For large $N$ we have
$$
 \boxed{\displaystyle
 \log\frac{\int\max_{|M|=k}
      [H_{M,r}\exp(S_M-L_M^*)]\,d\mu_\beta}{Z_m}
 \le C\left[N^3 T^2+V^{2/3} k^{1/3} T^{7/3}
                         +\sqrt{Vr}\,T^{3/2}\right].}                \tag{1}
$$
This is an integral in original vacuum units even at $m=0$.
It bounds all chart choices at once, including a mask chosen
after seeing the links. The determinant can vanish identically
on the input sector. No inverse of $D_m$ is used. The price
in (1) is subextensive for $k=o(V/T^7)$, $r=o(V/T^3)$.
It controls the excess over the best local action. For a
pinned exterior that action itself can be large.

## 2. Complex perturbations at a real comparison mass

For $t\ge1$ put $v=\max(m,e^{-t})$. By the overlap circle,
$$
 D_u^*D_u=u^2+(1-u^2)D^*D,\quad 0\le u\le1,\qquad
 \|D_m D_v^{-1}\|\le1,\qquad \|D_v^{-1}\|\le e^t .
$$
All operators without argument in this display are on the
original real field. In decreasing singular order the
exponential rank estimate of local comparison (3) gives
$$
 \sigma_j(D_m(z)D_v^{-1})
       \le 1+C\exp[t-c(j-1)/k] .
$$
Indeed approximate $(D_m(z)-D_m)D_v^{-1}$ by a map of
rank less than $j$ in operator norm, leaving the contraction.
By submultiplicativity on the exterior power,
$$
 \begin{aligned}
 \log\frac{H_{M,r}}{p_v}
 &\le \frac{rt}2+\frac12
    \sum_{\substack{1\le j\le12V\\\mathrm{complex\ singular\ slots}}}
               \log(1+C e^{t-c(j-1)/k})\\
 &\le rt/2+C k t^2 .                                                \tag{2}
 \end{aligned}
$$
In the first factor the missing slots of $D_v$ each cost at
most $e^{t/2}$. Split the sum at $1+\lceil 2kt/c\rceil$.
The initial terms cost $C(1+t)$ each, the tail at most $Ck$.
This proves (2) also if the input has more zeros than $r$,
taking the log of zero as $-\infty$.

We will use two bounds on the comparison integral. Write
$T_u=1+\log(2+\beta+u)$. For $v>m$,
$$
 0\le\log(Z_v/Z_m)
       \le C[N^3 T^2+V\min(T,T_t)^3/t].                            \tag{3}
$$
For $t\ge4\log(12V)$ the version with $T$ follows from
[surface pressure (5)](overlap_surface_pressure_dec20.md)
at **6099ca4f26aa015439beda11cf9c56b57386a55a**. For smaller
$t$ the bound $CV$ in §1 there suffices. To get $T_t$ as
well, if $t\ge\sqrt N$ then $T\le2T_t$. For
$1\le t<\sqrt N$ use (6)–(7) there, first at mass $v$ and
then at zero, at the same $\beta$. The extra price per site
is $C N^{-1/2} T^{3/2}$. For $t\le N^{1/4}$ it is at most
$C/t$ and otherwise at most $C T_t^3/t$ by $T\le4T_t$.
This proves (3). When $v=m$ the left side is zero.

## 3. Pointwise comparison with the true exterior integral

Keep the incident factors in the form $\exp(-S_M)$ by dividing
each gauge factor by its common maximum, a shift canceling from
all ratios. At a fixed exterior let
$$
       J_v=\int p_v(Y)\exp(-S_M(Y))\,dY_M ,
$$
where the changed links use probability Haar. On every input
admitting a trial $Y$ in the chart with incident margins
$s_f(Y)=\operatorname{Tr}(Y_f)/2-\cos(4\arcsin(1/480))\ge d$,
$0<d\le1$, one has
$$
        p_v(U)\exp[-S_M(Y)]
      \le J_v \exp\{C k t^2[1+\log(2+\beta)+\log(1/d)]\}.            \tag{4}
$$
This pointwise form will allow integration with the **whole**
factor $\exp(S_M)$.

In fact choose $a=c d^2/(1+\beta)$ for a small absolute $c>0$.
Take endpoints $Y'$ within angular distance $a$ of $Y$ on
each changed link. Then $\|\log(Y'_e U_e^{-1})\|\le1/55$.
For $1-a\le u\le1$ the real ray from $U$ to $Y'$ lies
within $2a$ per link of $Y$. The incident margins are at
least $d/2$. The gauge derivative estimate in local
comparison §3 gives
$$
   S_M(U(u))\le S_M(Y)+C k a(\beta+d^{-2})\le S_M(Y)+Ck .
$$
On the full complex disk the determinant of
$D_v(z)D_v^{-1}$ has modulus at most $\exp(Ckt^2)$ by the
same singular sum as (2) and equals one at zero. Thus
[the real interval estimate (5)](overlap_collar_comparison_dec19.md)
applied at mass $v$ gives
$$
  \frac1a\int_{1-a}^1 p_v(U(u))\,du
            \ge p_v(U)\exp[-C k t^2(1+\log(1/a))].
$$
At each such $u$ the injective map $Y'\mapsto U(u)$ has
Haar Jacobian at least $u^{3k}$, and the endpoint balls have
measure at least $(c' a^3)^k$. Apply the lower bound to
$J_v$ after averaging over $u$. This proves (4) without a
selection of a minimizing field in the integral.

## 4. Removing the trial margin

From [junctions (3)](overlap_collar_junctions_dec19.md)
each face costs at least $c/s_f-C$. Other incident factors
have nonnegative cost. Thus when $L_M^*\le C_1 V T$ the
minimizer qualifies in (4) with $d=c_1/(VT)$. Apply (2)
and (4) at each input. The incident $\exp(-S_M)$ cancels
and the integral in $U_M$ is at most
$$
                   J_v\exp(rt/2+C k t^2 T) .
$$
Integrate the unchanged factors. On the remaining inputs
$H_{M,r}\le\exp(CV)$ by the uniform complex contour norm.
The incident factors after multiplication by
$\exp(S_M-L_M^*)$ cost at most $\exp(-C_1 VT)$. All unchanged
shifted factors are at most one. The shifted $Z_m$ is at
least $\exp(-C_2 VT)$ by [surface pressure (2)](overlap_surface_pressure_dec20.md),
including the fixed extra division by $w(1)$ on each face.
Choose $C_1>C_2+C+2$. This part costs at most $e^{-VT}Z_m$
in the common units for each mask.

Bound the maximum by the sum and use at most $(4eV/k)^k$
masks. After (3) the log price is at most
$$
            C[N^3 T^2+V T^3/t+k t^2 T+rt].
$$
Put
$$
 t=\max\!\left(1,\min\left\{
      (V/k)^{1/3}T^{2/3},\ (V/r)^{1/2}T^{3/2}\right\}\right) ,
$$
omitting the second entry at $r=0$. Both entries exceed one
for large $N$. The reciprocal term is the larger of
$V^{2/3} k^{1/3} T^{7/3}$ and $\sqrt{Vr}\,T^{3/2}$.
Each direct power is bounded by its own balanced value.
This proves (1).

## 5. With a fixed interior trial

Suppose one asks for the integral on inputs admitting a trial
of incident margins at least a fixed $d>0$. Let $L_M(d)$ be
the minimum on that set of trials, $+\infty$ if empty. Write
$D_*=\max(1,(V/k)^{1/3})$ in this section. Then
$$
 \boxed{\displaystyle
 \log\frac{\int\max_{|M|=k}
       [H_{M,r}\exp(S_M-L_M(d))]\,d\mu_\beta}{Z_m}
 \le C_d\left[N^3 T^2+\frac{V}{D_*}T_{D_*}^{7/3}
                           +\sqrt{Vr}\,T^{3/2}\right].}             \tag{5}
$$
Take $e^{-\infty}=0$. Use (2)–(4), including
$1+\log(2+\beta)+\log(1/d)\le C_d T_{D_*}$, and sum the masks.
Use $t=\min(D_* T_{D_*}^{2/3},(V/r)^{1/2}T^{3/2})$,
again omitting the second entry at zero. Then
$k t^2 T_{D_*}\le4(V/D_*)T_{D_*}^{7/3}$ and
$k\log(4eV/k)\le C(V/D_*)T_{D_*}$. In (3) use
$T_t\le C T_{D_*}$ when the first entry is smaller,
and use $T$ when the second is smaller. This gives (5).
At fixed $d$ one may instead take $a=c d^2$ in (4),
adding $C_d k\beta$ to its log price and replacing the
square bracket there by a constant. With
$t=\min(D_* T_{D_*},(V/r)^{1/2}T^{3/2})$ this gives
$$
 \boxed{\displaystyle
 \log\frac{\int\max_{|M|=k}
       [H_{M,r}\exp(S_M-L_M(d))]\,d\mu_\beta}{Z_m}
 \le C_d\left[N^3 T^2+\frac{V}{D_*}T_{D_*}^{2}
                        +k\beta+\sqrt{Vr}\,T^{3/2}\right].}        \tag{6}
$$
If $m>0$ one can take $t=1+\log(1/m)$ without (3) and use
$v=m$. In (6) the entire right side may then be replaced by
$$
              C_d[k\{t^2+\beta+\log(4eV/k)\}+rt].                  \tag{7}
$$

## 6. Absolute source and derivative tests

For a fixed ordered word of at most $r$ unit terminal rows
with spectator bounded by one, the undivided coefficient at
the original field has modulus at most $C_r p_m^{[r]}$.
Indeed expand the blocking noise with covariance
$-(1-b^{-1})C_{\rm terminal}^{-1}/2$, $b=N/32$. The
remaining $j$ mean rows have Gram volume at most $b^{-j/2}$
by the coisometry. Apply an orthonormal change of coordinates
to extract that volume. The complementary Pfaffian squared
is a determinant of a compression of $CD_m$, bounded by
$\|\bigwedge^{12V-j}D_m\|$. Since $\|D_m\|\le1$,
its square root is at most $p_m^{[r]}$ for $j\le r$.
Linearly dependent mean rows give zero. This includes exact
saturation and no division by a vacuum on that sector.

More generally any Pfaffian minor with $r$ fixed omitted rows
and columns of $CD_m(z)$ has modulus at most $H_{M,r}$.
The continued matrix is skew by the identity theorem from
the real interval at the input. With those rows and the Lie
array held fixed, the order-$j$ ray derivative of this minor
at zero costs at most $j!(2/3)^j H_{M,r}$ by Cauchy.
No analytic continuation of the gauge bump, moving source
rows or spectator is asserted.

[Exact checks](check_overlap_local_fillings_dec20.py) cover
singular compression, multiplicities through zero, the
real radial volume and the two balances. The area cost
$N^3T^2$ in (1), (5) and (6) is still present at zero mass.
These estimates alone do not uniformly bound normalized
terminal coefficients.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
