# Vanishing error for growing Wilson singlet sources with the exact bulk vacuum

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. Two ranges with a common estimate

Use [growing sources §1](wilson_growing_sources_dec13.md)
**7011019b62bf853c49965894522b4186cbbb1238** with both $B_0$ and $B_1$
complex site spin matrices times the color identity,
$CB_i$ skew for the physical charge matrix $C$.
Thus $V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a
compact positive interval, $q=(\log\beta)/\sqrt\beta$,
$-cg^2<m\le1/2592$, $0<c<c'<2G_0+4I_W$ fixed.
Keep the original Wilson–Majorana thermal measure
with periodic links and spatial spin, antiperiodic
time spin, negative exponent, charge divisor and
Haar probability. Retain its full left-tag integral
$Z_B(T\eta;U)$, vacuum $P_m(B;U)$, partition
$Z_m(B)$ and original divisor $Z_m=Z_m(0)$ with
$d\mu_\beta=e^{-S_W/g^2}dU$.

As there, $B=B_0+B_1$, $t=\|B_0\|_{\rm op}$,
$b_x=\|B_1(x)\|_{\rm op}$, $L=\sum_{x\ {\rm sites}}b_x$,
$J_2=\sum_{x\ {\rm sites}} b_x^2$ and
$\ell(B)=\operatorname{Tr}(D_{\rm f}^{-1}B)/2$ at the
thermal free matrix. Take $TT^\dagger\le W_{\rm ext}^2$
with the same deterministic diagonal envelope,
$e_x$ the maximum squared weight at site $x$ and
$M=\operatorname{Tr} W_{\rm ext}^2$. Use the full
exterior coefficient norm $\|\cdot\|_1$,
scaled-face spectators $S$ and the centered
transported polynomial $\Phi(H_{\rm tr})$ of
that source. In particular all odd tags, their
arbitrary measurable substitutions under the
envelope, and every face placement are retained.

Let $R<\infty$ be fixed, $V q^2 t\le R$. There
are fixed $a,\epsilon>0$ for which either of
the following ranges suffices:

$$
 \begin{aligned}
   &L+M\le a\sqrt\beta,\qquad
                J_2+\sum_{x\ {\rm sites}} e_x^2\le R,\\
   &L\le a\sqrt{\beta\log\beta},\qquad
     q^2(L+M)\le R,\qquad J_2+\sum_{x\ {\rm sites}}e_x^2\le\epsilon .
 \end{aligned}                                                       \tag{1}
$$

For all large $N$,

$$
 \boxed{\begin{aligned}
 &\frac1{Z_m}\int |S|\,
     \big\|e^{-\ell(B)} Z_B(T\eta;U)
       -e^{-\ell(B_0)} P_m(B_0;U)\Phi(H_{\rm tr})\big\|_1d\mu_\beta\\
 &\hspace{45mm}\le C_{R,S} q\sqrt{L+M},\\
 &\frac1{Z_m}\int |S|\,\|e^{-\ell(B)} Z_B(T\eta;U)\|_1d\mu_\beta
             \le C_{R,S},\\
 &\frac1{Z_m}\left|e^{-\ell(B)} Z_m(B)
            -e^{-\ell(B_0)} Z_m(B_0)\right|
                \le C_R(q\sqrt L+J_2).
 \end{aligned}}                                                       \tag{2}
$$

The first error tends to zero on the entire first
range and whenever $q^2(L+M)\to0$ on the second.
For example the first range gives the bound
$C_{R,S}(\log\beta)/\beta^{1/4}$. For any fixed
$\delta>0$ such that
$|e^{-\ell(B_0)}Z_m(B_0)|\ge\delta Z_m$,
if $C_R(q\sqrt L+J_2)\le\delta/2$, (2) gives
a centered margin $\delta/2$ and hence the bound
$2C_{R,S}/\delta$ for the original exterior
integral with divisor $|Z_m(B)|$. For small enough
$Vq^2t$ one may take $\delta=1/2$ by growing
sources (2) at $B_1=0$.

## 2. The centered trace versus the matrix error

Write $D=D_W(m)$ and $P_m=P_m(0;U)$. Here
$\mathbb E$ means integration on $G\cap\mathcal A$
of [scaled spectators §§2–4](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**
against $\nu=|P_m|d\mu_\beta/Z_m$ without conditioning.
There $P_m>0$. Keep $Q=[V_1,T]$ from growing sources,
using the sitewise factorization $CB_1=V_1 J V_1^T$.
With $H=Q^T(D+B_0)^{-1}C^{-1} Q$ use

$$
 Y=\|H-H_{\rm tr}\|_{\rm HS},\quad
 \rho=\tfrac12\operatorname{Tr}
             [((D+B_0)^{-1}-D_{\rm f}^{-1})B_1] .
$$

We will use, for any prescribed fixed $b>0$
with $a,\epsilon$ small enough,

$$
 \boxed{\begin{aligned}
 \mathbb E Y^2 &\le C_R q^2(L+M),&
                 \mathbb E e^{bY^2}&\le C_{R,b},\\
 \mathbb E|\rho|&\le C L q^2,&
   \mathbb E \exp(\alpha\beta|\rho|^2/L^2)&\le C .
 \end{aligned}}                                                       \tag{3}
$$

Here $\alpha>0$ is fixed, and at $L=0$ the last
integrand is interpreted as one.

First take $B_0=0$ in $Y$. By growing sources §2
one may bound this error by
$\|W(D^{-1}-F)W\|_{\rm HS}$ for $W(x)=\sqrt{b_x+e_x}\,1$
with ordered adjoint transport $F$. Its total
squared site weight is at most $L+M$, and the
site fourth-power sum is at most
$2(J_2+\sum_{x\ {\rm sites}}e_x^2)$. Apply
[two weight tails (1)](wilson_two_weight_tails_dec13.md)
**0e3ac2a802df7c20b90402c6864ffc774a79fe3e**
for the first estimate. For the exponential on
the second range use (2) there. For the first
range use [block exponential (8)](wilson_block_exponential_dec13.md)
**1ddc914dcef8b7f5bf3539853895dfb0b58d6347**
at sufficiently small $a$. These estimates can
use $2b$ in place of $b$.

By [complex sources (6)–(7)](wilson_complex_sources_dec13.md)
**f5c4f3025c4d417c96b28bc3a0792266db3b4af8**
the change in each block of the inverse costs at
most $C\beta t$. Its contribution to $Y$ is at
most $C(L+M)\beta t$ by the same two weights.
Its square is bounded by $C_R q^2(L+M)$ and is
uniformly bounded since $V=N^4$,
$t\le R/(Vq^2)$ and $q^2(L+M)\le R+1$ eventually.
This proves the first line of (3).

For $\rho$ the same change costs at most
$C L\beta t\le C L q^2$ eventually. At $B_0=0$
use [inverse moments (2)](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**.
Its supremum over site-diagonal spin tests times
the color identity bounds the sum of the local
absolute trace tests of norm one, since both their
phases and the maximizing spin matrices can be
chosen separately at every site. The diagonal of
the transported inverse there is the free one.
The right chirality can be included in the spin
test. By translation of the full **undivided**
coefficient difference, including seam signs on
both slots, the integral at any one site is thus
at most $C q^2$ in units of $Z_m$. Restrict that
nonnegative integral to the intersection and sum
with $b_x$. This proves the mean bound. Lastly,
the diagonal estimate in block exponential (8)
at weights $b_x$ gives the exponential directly
with $B_0$ included, since $t\le(c'-c)g^2/4$
eventually. This finishes (3).

## 3. Separating the scalar exponential

By growing sources §3 and
[centered minors (2), (4)–(5)](wilson_centered_minors_dec13.md)
**16d1d9ce0d89d7eeba86d892b923a13f3e83f508** the exterior difference in (2)
on this intersection, divided by $P_m$, is

$$
 e^{-\ell(B_0)}\frac{P_m(B_0;U)}{P_m}
       \left[(e^\rho-1)\Phi(H)+\Phi(H)-\Phi(H_{\rm tr})\right] .
$$

The prefactor is bounded by $C_R$ by complex
sources (6). As $\|H_{\rm tr}\|_{\rm HS}\le C\sqrt R+C$
by growing sources (3), the norm costs at most

$$
                  C_R (|\rho| e^{|\rho|}+Y)e^{C_0Y^2},
$$

with $C_0$ independent of $R$. Fix $b=16C_0$
in (3). For the $Y$ term use Hölder with powers
$2,4,4$ on $Y$, the exponential and $|S|$, obtaining
$C_{R,S} q\sqrt{L+M}$ by (3) and scaled spectators (2).

For the other term use Hölder with powers
$4/3,8,16,16$ on $|\rho|^{3/4}$,
$|\rho|^{1/4}e^{|\rho|}$, $e^{C_0Y^2}$ and $|S|$.
The result costs at most

$$
 C_{R,S}(L q^2)^{3/4}
       (\mathbb E |\rho|^2 e^{8|\rho|})^{1/8}
                 \le C'_{R,S}(L q^2)^{3/4}e^{C_2 L^2/\beta}
                 \le C''_{R,S}q\sqrt L .
$$

Indeed for $L>0$ use $x^2e^{8x}\le C e^{9x}$
at $x\ge0$ and
$9x\le\alpha\beta x^2/L^2+81L^2/(4\alpha\beta)$
in (3). For the last inequality both ranges give
$L\le a\sqrt{\beta\log\beta}$ eventually, hence

$$
 (L q^2)^{1/4}e^{C_2 L^2/\beta}
       \le a^{1/4}\beta^{-1/8+C_2 a^2}(\log\beta)^{5/8}
$$

which is bounded upon taking $C_2 a^2\le1/16$.
At $L=0$ this trace term vanishes.

## 4. Complement and scalar estimate

For the complement follow growing sources §4
with the **same** bulk vacuum in both terms.
First subtract $e^{-\ell(B_0)}P_m(B_0;U)$ from
each as a constant polynomial. In the physical
term expand the two mass sources and the odd
coefficients. With $j$ bulk factors, $k$ local
factors and external degree $2h$, remove the
terms with $k+h=0$ at **every** $j$, keeping
their centering difference
$|e^{-\ell(B_1)}-1|\le C L e^{C L}$.
In the comparison term use
$\|\Phi(H_{\rm tr})-1\|_1\le C_R(L+M)$ and
expand only the bulk. The same integrated
coordinate supremum, factorial sums and
deterministic spectator bound therefore cost

$$
    C_{R,S}\beta^{d/2} V e^{-\kappa/g^4}
      (L+M) e^{C(Vt+L+M)}\le C'_{R,S}q\sqrt{L+M}
$$

for maximal fixed spectator degree $d$. Here
$Vt+L+M\le (2R+1)/q^2$ eventually,
$\log V\le C\beta$ and $\kappa/g^4=\kappa\beta^2/16$.
This argument uses every undivided coefficient
even where either vacuum vanishes.

We have proved the first line of (2). Growing
sources (2) with $B_1=0$, no external columns,
bounds the integral of
$|S|\,|e^{-\ell(B_0)}P_m(B_0;U)|/Z_m$
against $d\mu_\beta$. This and centered minors
(4) on the comparison prove the second line.
For the last line take $S=1$, omit $T$ and use
$|\Phi(H_{\rm tr})_\varnothing-1|\le C_R J_2$
from growing sources §4. This retains the full
complex bulk vacuum and controls no Wilson Ward
root outside the stated mass interval.

[Exact checks](check_wilson_growing_singlets_dec13.py)
test the four Hölder powers, the growing threshold,
weighted inverse perturbation, site translations
and the subtraction of bulk coefficients through
every external degree.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
