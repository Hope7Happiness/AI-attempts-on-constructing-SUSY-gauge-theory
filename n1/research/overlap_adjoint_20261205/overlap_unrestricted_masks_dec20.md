# A sparse face bound without a spectral count

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **83483ea3ca07b499f83b1ec59b0d5e41b7857a74**.

Use [normalized descent (1)–(3)](overlap_mask_descent_dec20.md)
at **c3851b08634a31efcbf7a563fddd265ceae1799a**. On the
physical torus $N=32\cdot3^i$, $V=N^4$, take $0\le\beta\le N$,
$0\le m\le1$, $p_m=|\det(m+(1-m)D)|^{1/2}$ for the thermal
adjoint half overlap, and $Z_m=\int p_m\,d\mu_\beta$ for the
original unshifted gauge measure. All estimates retain the
periodic spatial spin and the antiperiodic temporal spin.

## 1. Masks

Let $F$ be any set of $M$ distinct positive faces,
$1\le M\le6V$. Keep the deficit $E_f$, cosine margin $s_f$
and fixed tilt $c>0$ of [thermal masks §1](overlap_thermal_masks_dec20.md).
Use the open gauge support and zero off it. Write
$$
 S(F)=\sum_{\substack{f\in F\\\mathrm{faces}}}
          (\beta E_f+s_f^{-1}),\qquad
 D_*=\max(1,(V/M)^{1/7}),\qquad T_u=1+\log(2+\beta+u).
$$
Here $D_*$ is a length for this estimate. There are absolute
constants such that for all sufficiently large $N$,
$$
 \boxed{\displaystyle
  \mathcal L_m(F)=
   \log\frac{\int p_m e^{cS(F)}d\mu_\beta}{Z_m}
        \le C\frac{V}{D_*} T_{D_*}^2 .}                              \tag{1}
$$
Unlike [the earlier sparse inequality (1)](overlap_sparse_collar_dec20.md),
there is no term involving a count of small singular values.
The logarithm on the right uses just the coupling and the
length attached to the number of faces. This will matter when
summing over the ranks of the inverse margins.

## 2. Counting repeated masks

Use the normalized inequality at each step. The new mass on
each torus is whatever that inequality supplies. The estimates
below are uniform in all these masses. In each term choose
an offset maximizing the sum. This is a choice among finitely
many **integrated** numbers. The estimate does not depend on
which offset attains it. The next period in the chosen axis
is $2/q$ times the previous period. Each of the $q$ tori
has coefficient $1/2$ times the parent coefficient. Start
with coefficient one. If all the tori at the current level
have identical volume $v$, their coefficients $w$ satisfy
$$
 \sum_{\substack{\mathrm{tori\ at\ this\ level}}} w v\le V,\qquad
 \sum_{\substack{\mathrm{tori\ at\ this\ level}}} w |F_{\rm current}|
       \le M,\qquad
 \sum_{\substack{\mathrm{tori\ with}\\F_{\rm current}\ne\varnothing}} w
       \le\min(M,V/v).                                               \tag{2}
$$
These follow by induction from descent (2), dropping empty
masks at no cost. Counting the number of nonempty children
without their coefficients would lose a factor at every step.

## 3. Time before the spatial cuts

First decrease only the time length $n$ from $N$ by factors
of three, using $q=6$, until
$$
 L_0=32\cdot3^{\lfloor i/2\rfloor},\qquad
            32/3\le L_0^2/N\le32 .
$$
All steps have $n\ge C_1 T_N$ at sufficiently large $N$.
At time length $n$ the spatial volume is $N^3$ and the
price for each active torus is at most $C N^3 T_N^2$.
Thus the total price in the logarithm is at most
$$
 C N^3 T_N^2
        \sum_{\substack{n=N,N/3,\ldots\\n>L_0}}\min(M,N/n)
    \le C T_N^2\min\{V^{6/7}M^{1/7},V/\sqrt N\}.                    \tag{3}
$$
For the first bound use
$\min(M,N/n)\le M^{1/7}(N/n)^{6/7}$ and sum the geometric
series down to $L_0$. For the second use $N/n$ directly.
If $D_*\ge\sqrt N$, then $T_N\le2T_{D_*}$. Otherwise put
$y=\sqrt N/D_*\ge1$. Then $T_N\le2T_{D_*}+2\log y$ and
$T_N^2/y\le C T_{D_*}^2$. In either case (3) is bounded
by the right side of (1).

## 4. Rectangles at successively smaller sizes

At the next stages take $L=L_0,L_0/3,\ldots,32$. At the
start of each stage the time period is $L$ and the three
spatial periods are $d=N(L/L_0)^2$. Thus
$$
          L^2/32\le d\le3L^2/32 .
$$
All periods are $32$ times powers of three. If $L>32$ and
$L\ge C_8 T_L$ use $q=18$ once on each spatial direction,
then $q=6$ in time. The periods become $d/9$ and $L/3$.
The spatial powers before division are at least two, so
all the slab lengths have the required divisibility.
The largest logarithmic parameter in descent (1) is at most
$2T_L$ and its time threshold holds by choosing $C_8$ large.

At a spatial step the transverse volume is at most $Ld^2$.
The auxiliary mass satisfies $\log(1/v_{\rm mass})\le C L T_L$
by descent (1), where $v_{\rm mass}$ denotes its $v$.
The unmarked mass comparison costs $C d^3 T_L^2$ or less.
The time cut also costs at most $C d^3 T_L^2$. In particular
each of these four steps on one active torus costs at most
$$
                         C(L^2 d^2 T_L+d^3 T_L^2)
                                  \le C L^6 T_L^2 .
$$
The volumes within the stage are bounded above and below
by constant multiples of $L^7$. On stopping, either $L=32$
or $L<C_8 T_L$. Even without the temporal threshold, use
the first two estimates of thermal masks (1) and $p_m\le1$.
The terminal logarithm is at most
$C(L^7+L^6\log(1+\beta))\le C L^6 T_L^2$.
Consequently the full price from these stages is bounded by
$$
 C\sum_{\substack{L=L_0,L_0/3,\ldots\\ L\ge32}}
               \min(M L^6,V/L)\,T_L^2
     \le C'\frac V{D_*} T_{D_*}^2 .                                 \tag{4}
$$
For $L\le D_*$ sum $M L^6$ geometrically, using
$M D_*^7=V$ when $M\le V$. Above $D_*$ use
$T_L\le T_{D_*}+\log(L/D_*)$ and the convergent sum
$\sum_{j\ge0\ {\rm scales}}3^{-j}(1+j)^2$.
This also treats $M>V$ since then $D_*=1$. Equations
(2)–(4) prove (1).

## 5. All deletion ranks in the original vacuum units

For $p_m^{[r]}$ delete the least $r$ complex singular slots
from the weight, $0\le r\le12V$, keeping a square root on
each remaining value. Take $T_N$ as above. We have
$$
 \boxed{\displaystyle
 \log\frac{\int p_m^{[r]}e^{cS(F)}d\mu_\beta}{Z_m}
  \le C\left[\frac V{D_*}T_{D_*}^2
                      +N^3 T_N^2+\sqrt{Vr}\,T_N^{3/2}\right].}      \tag{5}
$$
For an empty mask omit the first term. For $r=0$ the last
two terms can be omitted by (1). For positive $r$ take
$t=\sqrt{V/r}\,T_N^{3/2}$ and $m'=\max(m,e^{-t})$.
The circle gives $p_m^{[r]}\le e^{rt/2}p_{m'}$.
Use (1) at the new mass. If $m'>m$ and
$t\ge4\log(12V)$, [surface pressure (5)](overlap_surface_pressure_dec20.md)
gives
$$
        \log(Z_{m'}/Z_m)\le\log(Z_{e^{-t}}/Z_0)
             \le C(N^3T_N^2+VT_N^3/t) .
$$
If $t<4\log(12V)\le C T_N$, the crude bound $C V$ from
thermal masks (1) is absorbed by $C'V T_N^3/t$. Finally
$rt=VT_N^3/t=\sqrt{V r}\,T_N^{3/2}$. This proves (5),
also on the part of the integral with zero vacuum density.
The only additional pressure input for (5) concerns the
unmarked normalization. In (1) no global mass comparison
across the original spatial volume was applied to the tilt.

[Finite checks](check_overlap_unrestricted_masks_dec20.py) cover
the partitions, successive coefficients, area costs, geometric
sums and the powers in the mass comparison.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
