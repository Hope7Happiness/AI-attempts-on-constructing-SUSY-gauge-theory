# All local action minima in the original massless normalization

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at
B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6
/root, 20 December 2026 UTC. Keep [real fillings (1)](overlap_real_fillings_dec20.md)
at **a199646cba5f84b744437ed8f5e8f5ad5f4f6ab8** and its
$N=32\cdot3^i$, $V=N^4$, all spin and boundary conventions,
$0\le m\le1$ and original $Z_m=\int p_m\,d\mu_\beta$.
Use $1\le\beta\le N$ and
$a=N^3\beta^{-1/15}(1+\log\beta)$ from
[frequency endpoint (1)](overlap_frequency_endpoint_dec20.md)
at **36ed81ddb4c2d2025df7300f728992dde6a0dcda**.
For $0\le\beta<1$ take $a=N^3$ by
[frequency mass (1)](overlap_frequency_mass_dec20.md).

## 1. Adapting the comparison to the minimizing field

Write $L_M^*$ for the minimum incident action inside the
closed $1/58$ chart at the input $U$. Its existence and
measurability on the positive support are proved in
[local fillings §1](overlap_local_fillings_dec20.md).
Keep the continuation $H_{M,r}$ there, zero off the
gauge support. For an integer $j>0$ put
$$
 \ell_j=1+\log(2+V/j),\qquad
 L_j=1+\log(2+\beta+V/j).
$$
A term multiplied by $j$ is zero at $j=0$. Uniformly for
$1\le k\le4V$ and $0\le r\le12V$ we have
$$
 \boxed{\displaystyle
 \log\frac{\int\max_{|M|=k}
         [H_{M,r}\exp(S_M-L_M^*)]\,d\mu_\beta}{Z_m}
    \le C\left[a+\sqrt{V k\ell_k L_k}+k L_k+\sqrt{V r\ell_r}\right].}     \tag{1}
$$
The least slots can be exact zeros. Both the mask and the
complex displacement can be chosen at the input. This gives
a subextensive log price for $kL_k\ell_k=o(V)$ and $r=o(V)$.
For $k=1$ and fixed rank the right side is at most $C_r a$,
including all fixed-order complex ray derivatives as in
local fillings §6, after allowing the Cauchy factor there.

Temporarily divide every gauge factor by its maximum. This
same constant to the power $6V$ cancels from each ratio.
By [thermal masks (1)](overlap_thermal_masks_dec20.md)
the resulting $Z_m$ is at least
$\exp[-C_1 V(1+\log(2+\beta))]$. The shift by $w(1)$ is
fixed. On $L_M^*> C_2 V(1+\log(2+\beta))$, the integrand
relative to Haar after cancellation of incident factors
is bounded by
$$
          \exp[C_3 V-C_2 V(1+\log(2+\beta))] .
$$
Indeed the norm of the complex matrix is uniformly bounded
by the resolvent contours of real fillings §2, and every
unchanged gauge factor is at most one. Take $C_2$ large
enough to pay the reciprocal vacuum, even after summing
over $2^{4V}$ masks, with $e^{-V}$ left over.

On the remaining inputs take a minimizing $Y$. The lower
bound $-\log(w(U_f)/w(1))\ge c/s_f-C$ from
[junctions (3)](overlap_collar_junctions_dec19.md) and the
four incidences per face give
$$
 \sum_{\substack{e\in M\\\mathrm{moved\ links}}}d_e^{-1}
 \le C(k+L_M^*),\qquad
 \sum_{\substack{e\in M\\\mathrm{moved\ links}}}\log(1/d_e)
 \le k\log[C(1+L_M^*/k)]\le C' k L_k .
$$
This is Jensen on the **individual** inverse margins.
Use real fillings (1) and cancel the incident gauge product
pointwise. The remaining integral in the input links of $M$
has Haar mass at most one, because the right side $J_v$
there depends only on the unchanged exterior. Integrating
the exterior gives $Z_v$, with $v=\max(m,e^{-t})$, $t\ge1$.
The number of masks is at most $(4eV/k)^k$. If $v>m$, use
$Z_m\ge Z_0$ and frequency endpoint (1). Including the
previous discarded integral, the log ratio in (1) costs at most
$$
             C[a+V(1+\log t)/t+k L_k t +rt].                       \tag{2}
$$
One can replace the first two terms by zero when $v=m$,
since then the comparison leaves the partition unchanged.

To obtain (1), take the smaller of the available numbers
$\sqrt{V\ell_k/(k L_k)}$ and $\sqrt{V\ell_r/r}$, omitting
the second at zero rank, then take the maximum with one.
If the result is greater than one, the term $V(1+\log t)/t$
is bounded by a constant times the square root for the
minimizing index, since $1+\log t$ is bounded by a constant
times its $\ell_j$. Each direct term costs at most its own
square root. If the result is one, $V$ is bounded by the
sum of the two square roots, $r\le\sqrt{12Vr\ell_r}$ and
$k L_k$ remains as shown.

## 2. A count and a sum over arbitrary local changes

Fix the integer radius $R\ge0$ of
[local action §1](overlap_local_action_dec20.md) at
**dc5a3704e3cc8401ca61d5be59405aa42814af00**. For a face
$f$ let $M_f$ comprise all links of faces within distance
$R$ by shared links. Put $\Delta_f=S_{M_f}-L_{M_f}^*$.
Use the product $p_m^{[r]}$ with the least $r$ complex
singular slots deleted, so $p_m^{[r]}\le H_{M,r}$ for
every mask. For $z\ge0$ put
$$
        Y=a+\sqrt{Vr\ell_r}+z,\quad T_u=1+\log(2+\beta+u).
$$
Except on a set of $p_m^{[r]}d\mu_\beta$ integral at most
$e^{-z} Z_m$, every list $F$ of $n$ distinct faces satisfies
$$
 \boxed{\displaystyle
        \sum_{\substack{f\in F\\\mathrm{faces}}}\Delta_f
                   \le C_R\left[\sqrt{V n}\,L_n+Y\right].}           \tag{3}
$$
For the empty list use zero. Indeed (1), exponential Markov
and the union over $k$ give simultaneously on the positive
density set
$$
   S_M-L_M^*\le C\left[\sqrt{V k}\,L_k+Y\right]
                        \quad\text{for every nonempty }M .
$$
The price $\log(4V)$ is absorbed into $\sqrt{Vk}$ and
$k\le2\sqrt{Vk}$. Zero deleted density costs no exceptional
integral. Color $F$ by conflicts of the incident face sets
of $M_f$. The degree of the conflict graph is bounded by a
constant depending only on $R$, so a bounded number of colors
suffice. Within one color insert all minimizing fillings at
once. They change disjoint sets of faces and no link twice,
so the sum of the individual decreases is at most the decrease
for their union. Its size $k$ is at most $C_R n$, and
$\sqrt{k}\,L_k\le C'_R\sqrt n\,L_n$ by
$L_k\le L_n+\log^+(n/k)$ and boundedness of
$\sqrt x\log(1/x)$ on $(0,1]$. Summing over the colors
gives (3).

Simultaneously for every $u\ge1$,
$$
 \boxed{\displaystyle
 \#\{f:\Delta_f>u\}\le C_R\left[
       V T_u^2/u^2+(Y/u)\mathbf1_{\{u\le C_R Y\}}\right].}           \tag{4}
$$
Use the indicated set in (3). At nonzero count $n$, either
$nu\le2C_R Y$ or $u\le2C_R\sqrt{V/n}\,L_n$. In the latter
case take $n<V/u^2$ directly, and otherwise use
$L_n\le 2T_u$. For $1<p<2$ and any $U\ge1$, integration gives
$$
 \boxed{\begin{aligned}
   \sum_{f\ {\rm faces}}\Delta_f^p
       &\le C_{R,p}\left[V T_0^p+Y^p\right],\\
   \sum_{f\ {\rm faces}}\min(\Delta_f,U)^2
       &\le C_R\left[V T_U^2(1+\log U)+Y U\right].
 \end{aligned}}                                                     \tag{5}
$$
For the first line use the trivial $6V$ up to $T_0$.
With $u=T_0 x$, $x\ge1$, we have $T_u\le C T_0(1+\log x)$.
The integral of $x^{p-3}(1+\log x)^2$ converges. The second
term in (4) gives $C_{R,p}Y^p$ by the cutoff and $p>1$.
The second line uses $T_u\le T_U$ up to $U$.

## 3. Endpoint moment and the positive-mass range

Use either the original probability $\mathbb E_m$ or the
massless terminal probability $\mathbb E_{\rm top}$ of
[local action §3](overlap_local_action_dec20.md).
The top retains all ordered $r=12\cdot32^4$ spin and color
coordinates, their transported means and noise. Its density
obeys $2^{-r/2}p_0\le T_b\le C_r p_0^{[r]}$ for $b=N/32\ge3$.
Use $r=0$ for the vacuum. At fixed rank
$\sqrt{Vr\ell_r}\le C_r a$ for large $N$, and
$a^{4/3}/V\le C$ since $\beta^{-1/15}(1+\log\beta)$ is
bounded on $[1,\infty)$. Equations (4)–(5) imply
$$
 \boxed{\begin{aligned}
  \mathbb E\frac1V\sum_{f\ {\rm faces}}\Delta_f^{4/3}
       &\le C_R T_0^{4/3},\\
  \mathbb E\frac1V\sum_{f\ {\rm faces}}\min(\Delta_f,U)^2
       &\le C_R[T_U^2(1+\log U)+aU/V].
 \end{aligned}}                                                     \tag{6}
$$
Indeed use the first integer $z\ge0$ at which (3) holds
for all lists. Its upper tail at each integer is bounded
by $C_r e^{-z}$ in each probability, and every fixed
positive moment is bounded. This argument for the top
does not assume mutual absolute continuity with the vacuum.

At $m>0$ take $t=1+\log(1/m)$, so $v=m$. For a fixed
face let $J_f$ be the maximum inverse margin at the input on
the faces incident on $M_f$. By [collar force (2)](overlap_collar_force_dec20.md)
at **63b3b045b3248a53ca1dfe60646dd2ca7062c6cd**,
$\mathbb E_m J_f\le C_R$ by translation and bounded incidence.
The minimizing action is at most the incoming action
$C_R(1+\beta+J_f)$ by the two-sided bound of junctions (3).
The lower side gives each minimizing margin at least
$c_R/(1+\beta+J_f)$. Real fillings (1) at rank zero,
with incoming $p_m$ bounded by the complex supremum,
thus gives after the same incident cancellation
$$
 \mathbb E_m\exp\{\Delta_f-
       C_R t[T_0+\log(1+J_f)]\}\le1 .
$$
No maximum over distant links is taken here. For $u\ge
4 C_R t T_0$, either $\log(1+J_f)>u/(4 C_R t)$ or
$\Delta_f>u$ requires the exponent to exceed $u/2$. Hence
$$
   \mathbb P_m\{\Delta_f>u\}
         \le e^{-u/2}+C'_R e^{-u/(4C_R t)} .                       \tag{7}
$$
Take $U=C''_R t T_t$ in (6) with $C''_R$ sufficiently large.
The integral of $2u$ times (7) above $U$ costs at most
$C_R[1+t^2(1+T_t)e^{-4 T_t}]\le C'_R$. Since
$1+\log U\le C_R T_t$ and $T_U\le C'_R T_t$ we have
$$
 \boxed{\displaystyle
          \sup_f\mathbb E_m\Delta_f^2
                    \le C_R [T_t^3+(a/V)t T_t] .}                   \tag{8}
$$
Here the spatial mean with divisor $V$ bounds a fixed face
by translation in its orientation, moving the temporal seam
by spin signs. At every $m\ge N^{-A}$ for fixed $A>0$
and $\beta/\log N$ in a compact positive interval, (8)
costs at most $C_{R,A} T_0^3$ for large $N$ with constants
also depending on that interval. At $m=0$ equation (6)
retains the truncation at power two.

The [finite checks](check_overlap_real_masks_dec20.py) test
rank costs, simultaneous fillings, the endpoint and the
large-mask term in (1). No bound by a constant for the
integral of the deleted density in vacuum units follows.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
