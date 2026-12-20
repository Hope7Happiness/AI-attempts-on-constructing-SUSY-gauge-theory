# Pressure and every deletion rank from the unrestricted thermal comparison

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use [thermal circle (1)–(5)](overlap_thermal_circle_dec20.md)
at **6179cb2306427cc3dcaf9f00180b709df2a7e3f9**.
Return to the physical torus $N=32b$, $b=3^i$, $V=N^4$,
$T=1+\log N$, $0\le\beta\le N$, with one thermal seam
and periodic space. Use the original positive one-Majorana
weight $p_m=|\det D_m|^{1/2}$, $D_m=m+(1-m)D$,
$D=(1+\Gamma\,\mathrm{sign}(H))/2$,
$Z_m=\int p_m\,d\mu_\beta$ at $0\le m\le1$.
Write $P_N(m,\beta)=V^{-1}\log Z_m$ with the original
unshifted gauge factors. The fixed-$\beta$ infinite-volume
pressure $P(m,\beta)$ is that of [surface pressure §§1–2](overlap_surface_pressure_dec20.md),
with the infimum prescription at $m=0$.

## 1. Uniform pressure differences at zero

For sufficiently large $N$ and every $t\ge1$,
$$
 \boxed{\displaystyle
   0\le P_N(e^{-t},\beta)-P_N(0,\beta)
           \le C\left(\frac{T}{N}+\frac{T^2}{t}\right).}             \tag{1}
$$
Use [thermal masks (1)](overlap_thermal_masks_dec20.md)
for the absolute constant bound by dropping $p_m\le1$.
This proves (1) for $t\le C_8 T^2$, for any fixed $C_8$
at the price of increasing $C$.

For larger $t$ leave all **three spatial lengths** at $N$.
The parameter $1+\log(2+\beta+N)$ stays fixed throughout
and is at most $2T$ eventually. Take the largest time length
$d$ in $N,N/3,\ldots,32$ no larger than $t/(2C_7T)$,
with $C_7$ of thermal circle (5). For large fixed $C_8$
this is defined and $d\ge2C_1 T$ since the choice is either
$N$ or larger than $t/(6C_7T)$. Compare successive time
lengths by thermal circle (4) with $q=6$ at masses zero and
$e^{-t}$. Every step satisfies the time threshold. Summing
the reciprocals of the lengths costs at most $C/d$.
At the last time length, thermal circle (5) bounds the
remaining per-site difference by $C T/d$. Thus the original
difference is at most $C T/d$, proving (1) in both cases.
Throughout, monotonicity follows from the circle identity
$\sigma_i(D_m)^2=m^2+(1-m^2)\sigma_i(D)^2$ for ordered
complex singular slots.

For any $\beta\ge0$ put $\ell_t=1+\log(2+\beta+t)$.
Then
$$
 \boxed{\begin{aligned}
 0\le P(e^{-t},\beta)-P(0,\beta)&\le C\ell_t^2/t,\\
 \sup_{\substack{0\le m\le1,\,0\le\beta\le N\\
                   \mathrm{physical\ torus}}}
        |P_N(m,\beta)-P(m,\beta)|&\le C T/\sqrt N .
 \end{aligned}}                                                      \tag{2}
$$
For the first line take the least allowed $N$ at least
$C_9(2+\beta+t)^2$ with a large absolute $C_9$. Then
$T\le C\ell_t$ and $\beta\le N$. In the infinite-volume
difference between $e^{-t}$ and $e^{-2t}$ use
[surface pressure (1)](overlap_surface_pressure_dec20.md)
at both masses. The total replacement cost is at most
$C[\log(2+\beta)+2t]/N$, and the finite difference is
bounded by (1) by monotonicity. The result is at most
$C\ell_t^2/t$. Repeat at $2^j t$ with the box chosen anew.
Since $\ell_{2^jt}\le\ell_t+j\log2$, summation and the
infimum at zero prove the line.
For the second use $t=\sqrt N\,T$. At $m\ge e^{-t}$ the
positive-mass replacement just cited costs at most $CT/\sqrt N$.
Below that threshold use (1) and the first line at $t$
on the two volumes, with $\ell_t\le C T$. In particular no
massless spatial gluing bound was assumed.

The same argument gives the local form of (1)
$$
   P_N(e^{-t},\beta)-P_N(0,\beta)
          \le C\left(\frac{T}{N}+\frac{\ell_t^2}{t}\right).           \tag{3}
$$
For $t\ge N^{1/3}$ use (1) directly. For smaller $t$ use
(2) and $T/\sqrt N\le C/t$. At fixed $t,\beta$ this avoids
the fine-box logarithm in the second term.

## 2. Deletions on the original field

For $0\le r\le12V$ delete the least $r$ complex singular
slots, writing $p_m^{[r]}=\prod_{j>r}\sigma_j(D_m)^{1/2}$.
Uniformly for $0\le m\le1$,
$$
 \boxed{\displaystyle
 0\le\log\frac{\int p_m^{[r]}\,d\mu_\beta}{Z_m}
        \le C\left[N^3 T+\sqrt{Vr}
             \big(1+\log(2+\beta+\sqrt{V/r})\big)\right] .}          \tag{4}
$$
At $r=0$ the log ratio is zero and we omit the second
term. The lower bound uses $\sigma_j(D_m)\le1$.
For $r>0$ put $x=\sqrt{V/r}$, $h=1+\log(2+\beta+x)$,
$t=\max(1,xh)$, $m'=\max(m,e^{-t})$. On the full torus,
including exact kernels, the circle gives
$p_m^{[r]}\le e^{rt/2}p_{m'}$.
If $m'>m$ the logarithm of $Z_{m'}/Z_m$ is at most
$CV(T/N+\ell_t^2/t)$ by (3). Otherwise it is zero.
Since $\ell_t\le C h$, $rt\le C\sqrt{Vr}\,h$ using
$x\ge1/\sqrt{12}$, and $V h^2/t\le\sqrt{Vr}\,h$,
(4) follows. In particular a fixed deletion rank costs
at most $C_r N^3 T$ in the logarithm.

## 3. Full physical terminal sources

Use the real tree means $b^{-1/2}Q_b$, the charge and
the contact covariance $-c_b C_{\rm terminal}^{-1}$,
$c_b=(1-b^{-1})/2$, on the fixed terminal grid with
$r=12\cdot32^4$. Let $\sup |I|$ include the empty reading
and the ordered coefficients of up to $r$ unit terminal
rows, with arbitrary tree origin and gauge spectator of
modulus at most one. For $b\ge3$ let
$$
        T_b=c_b^{r/2}\operatorname{Pf}
                  (C[D+(bc_b)^{-1}Q_b^T Q_b])
$$
be the full top reading of [terminal normalization](terminal_normalization_equivalence.md).
Then
$$
 \boxed{\begin{aligned}
    0 &\le \log\frac{\int\sup|I|\,d\mu_\beta}{Z_0}
                                  \le C_r N^3 T,\\
  -\tfrac r2\log 2 &\le
              \log\frac{\int T_b\,d\mu_\beta}{Z_0}
                                  \le C_r N^3 T .
 \end{aligned}}                                                      \tag{5}
$$
Indeed in the [complete expansion](overlap_cut_integral_dec19.md)
each term with $a$ contracted noise rows and $2k$ mean rows
costs at most $c_b^{a/2}b^{-k} p_0^{[2k]}$ by the contact
norm and the complementary skew singular product. No inverse
occurs. There are at most $2^r$ terms and $p_0^{[2k]}\le
p_0^{[r]}$. These bounds hold before the supremum and
integration. Apply (4), using the top reading among the
rows and the lower bound of [terminal spectral probability](terminal_spectral_probability.md).
All zero modes and near-zero saturation terms remain.

Combining (2) and (5), both per-site source logarithms
differ from the same $P(0,\beta)$ by at most $C_r T/\sqrt N$,
summable along the ternary sequence. The unscaled ratio
in the second line of (5) still needs a constant upper
bound for the fixed-resolution C14 test. This estimate
does not establish that bound.

The [exact tests](check_overlap_thermal_descent_dec20.py)
cover the length choice, dyadic sums, small masses,
deletions at exact zeros and the physical rank prices.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
