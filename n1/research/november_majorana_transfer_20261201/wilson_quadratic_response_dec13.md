# A quadratic mass response in the full signed Wilson exterior

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. Factorization before the gauge integral

Take [growing singlets (1)–(3)](wilson_growing_singlets_dec13.md)
**b8c2cbc05b11903ab7269a2a1c563fd91a9b234d**. Keep the original Wilson–Majorana
integral, negative exponent, charge divisor, product
Haar probability and all thermal signs. In particular
$V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a compact
positive interval, $q=(\log\beta)/\sqrt\beta$,
$-cg^2<m\le1/2592$ and $0<c<c'<2G_0+4I_W$ fixed.
Use its notation $Z_B(T\eta;U)$ for the undivided
left-tag polynomial with $B=B_0+B_1$, $P_m(B;U)$
for the vacuum, $Z_m(B)$ for its integral against
$d\mu_\beta=e^{-S_W/g^2}dU$ and $Z_m=Z_m(0)$.
Both insertions are complex site spin matrices times
the color identity with each $CB_i$ skew for charge
matrix $C$.

Keep $b_x=\|B_1(x)\|_{\rm op}$,
$L=\sum_{x\ {\rm sites}} b_x$,
$J_2=\sum_{x\ {\rm sites}} b_x^2$ and
$V q^2\|B_0\|_{\rm op}\le R$.
Use the same deterministic squared envelope
$W_{\rm ext}^2$ with $M=\operatorname{Tr}W_{\rm ext}^2$
and site maxima $e_x$. Take either range in (1)
there, so $J_2+\sum_{x\ {\rm sites}} e_x^2\le R+1$
with its $\epsilon\le1$. Allow every measurable
$T$ with $TT^\dagger\le W_{\rm ext}^2$, every
scaled-face spectator $S$ there and all external
degrees with the coefficient norm $\|\cdot\|_1$.
No color projection is made.

Write $b_*=\max_x b_x$ and use the thermal free
matrix $D_{\rm f}$ in both traces

$$
       \ell(B)=\tfrac12\operatorname{Tr}(D_{\rm f}^{-1}B),\qquad
       p_2(B_1)=\exp[-\tfrac14\operatorname{Tr}
                                      ((D_{\rm f}^{-1} B_1)^2)] .
$$

The second trace has no complex conjugation.
Uniformly for all sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 &\frac1{Z_m}\int |S|\left\|e^{-\ell(B)} Z_B(T\eta;U)
        -p_2(B_1)e^{-\ell(B_0)} Z_{B_0}(T\eta;U)\right\|_1d\mu_\beta\\
 &\hspace{40mm}\le C_{R,S}\big(q\sqrt{L+M}+b_*^{1/4}\big),\\
 &\frac1{Z_m}\left|e^{-\ell(B)} Z_m(B)
        -p_2(B_1)e^{-\ell(B_0)} Z_m(B_0)\right|
                   \le C_R\big(q\sqrt L+b_*^{1/2}\big).
 \end{aligned}}                                                       \tag{1}
$$

On either range $q\sqrt L\to0$. Also
$e^{-C J_2}\le |p_2(B_1)|\le e^{C J_2}$.
Thus when $b_*\to0$ any fixed centered bulk
margin $\delta>0$ gives a centered full margin
$\delta e^{-C(R+1)}/2$ eventually, even if $J_2$
does not tend to zero. The first line then gives
comparison after dividing each polynomial by its
own partition, as detailed in §4.

## 2. Eliminating the internal tags

Use the ordered adjoint transports $U(x,y)$ and
$F(x,y)=U(x,y)D_{\rm f}^{-1}(x,y)$ of
[block exponential §1](wilson_block_exponential_dec13.md)
**1ddc914dcef8b7f5bf3539853895dfb0b58d6347**. With $V_1 J V_1^T=CB_1$
and $Q=[V_1,T]$ as in
[growing sources §§1–2](wilson_growing_sources_dec13.md)
**7011019b62bf853c49965894522b4186cbbb1238**, write

$$
   K=\tfrac12[F C^{-1}-(F C^{-1})^T],\qquad H=Q^T K Q .
$$

This is $H_{\rm tr}$ there. Write $I$ for
the internal slots, $E$ for external slots. The
matrix $K(x,y)$ is the free spin block with color
matrix $[U(x,y)+U(y,x)^T]/2$, by the skewness of
$D_{\rm f}^{-1} C^{-1}$. For $r=1+\operatorname{dist}(x,y)$
in periodic graph distance its norm is bounded
by $C r^{-3}$.

We have $\|H\|_{\rm HS}\le C_R$ and
$\|H_{II}\|_{\rm HS}\le C\sqrt{J_2}$ by growing
sources (3). For $0<b_*\le1$ we also have

$$
       \|H_{II}\|_{\rm op}\le C_R b_*^{1/2},\qquad
       \|H_{IE}\|_{\rm op}\le C_R b_*^{1/4}.                         \tag{2}
$$

Indeed the two maps $V_1,T$ factor through the
site weights $\sqrt{b_x},\sqrt{e_x}$ respectively
by contractions. For distances $r\le d$ the
unweighted kernel has row and column sums of
block norms at most $C d$ by counting shells,
hence operator norm at most $C d$. The two
near parts therefore cost $C b_* d$ and
$C_R\sqrt{b_*}\,d$ since $\max_x e_x\le\sqrt{R+1}$.
For larger distances the squared Hilbert–Schmidt
norms are bounded by $C_R/d^2$. At each displacement
the sum of $b_x b_y$ or $b_x e_y$ is bounded by
$R+1$ by Cauchy, and the sum of $r^{-6}$ over
the remaining displacements is at most $C/d^2$.
Take $d=b_*^{-1/2}$ and $d=b_*^{-1/4}$ respectively.
These bounds remain valid when a radius exceeds
the diameter.

Use first $b_*$ small enough depending on $R$
so that $\|H_{II}\|_{\rm op}\le1/2$. Define
$A=J-H_{II}$. The internal integration in
[centered minors (2)–(5)](wilson_centered_minors_dec13.md)
**16d1d9ce0d89d7eeba86d892b923a13f3e83f508**
becomes

$$
 \begin{aligned}
 s(H)&=e^{-\operatorname{Tr}(J H_{II})/2}\operatorname{Pf}(A),\\
 \Phi(H)&=s(H)\exp\left[
      \tfrac12\eta^T(-H_{EE}+H_{IE}^T A^{-1} H_{IE})\eta\right].
 \end{aligned}                                                       \tag{3}
$$

Indeed the internal and external blocks of the
skew exponent are $A$ and $-H_{EE}$ with upper
right block $-H_{IE}$. Triangular congruence
eliminates that block, adding its transpose times
$A^{-1}$ times itself to the external block.
The internal top coefficient is unchanged by
translating internal tags by linear combinations
of the external ones.

By (2) the correction in (3) has Hilbert–Schmidt
norm at most $2\|H_{IE}\|_{\rm op}\|H_{IE}\|_{\rm HS}
\le C_R b_*^{1/4}$. Also $|s(H)|\le C_R$ by
centered minors (4) with no external columns.
Apply (5) there with no internal columns to obtain

$$
       \|\Phi(H)-s(H)\exp(-\eta^T H_{EE}\eta/2)\|_1
                              \le C_R b_*^{1/4}.                    \tag{4}
$$

For the scalar, continue $\operatorname{Pf}(J-z H_{II})$
from one at $z=0$. Its square is $\det(1+z J H_{II})$.
The series for the logarithm at $z=1$ after centering
therefore gives

$$
 \left|\log s(H)+\tfrac14\operatorname{Tr}((K C B_1)^2)\right|
       \le C\|H_{II}\|_{\rm HS}^2\|H_{II}\|_{\rm op}
                         \le C_R b_*^{1/2} .                          \tag{5}
$$

The quadratic trace follows by cyclicity. For orders
$j\ge3$ use $|\operatorname{Tr}((J H_{II})^j)|
\le\|H_{II}\|_{\rm HS}^2\|H_{II}\|_{\rm op}^{j-2}$
and sum the geometric bound. At $b_*=0$ the conclusions
follow directly with $s(H)=1$.

## 3. The loop in the second trace

The traces in (5) and $p_2$ have modulus bounded by
$C J_2$ using the internal squared Hilbert–Schmidt
estimate, also at identity links. This proves the
stated bounds on $|p_2|$. Let

$$
     \Delta=\left|\operatorname{Tr}((K C B_1)^2)
              -\operatorname{Tr}((D_{\rm f}^{-1}B_1)^2)\right|.
$$

For the round trip between $x,y$ the color trace
in the first term instead of three is

$$
 \tfrac14\|U(x,y)+U(y,x)^T\|_{\rm HS}^2
               =3-\tfrac14\|U(x,y)-U(y,x)^T\|_{\rm HS}^2 .
$$

This uses both ordered paths and keeps the thermal
signs in the spin part. On the full space with
$d\nu=|P_m(0;U)|d\mu_\beta/Z_m$, the fourth
moment norm of the last chord is bounded by
$C\min(1,r^2/\sqrt\beta)$. For $r\le\beta^{1/4}$
sort the reversed path through at most $r^2$ unit
interchanges in the same lift. Use block exponential
(3) with exponent four and domination by its $\nu_*$.
Beyond that radius use boundedness. Thus

$$
 \begin{aligned}
  \left(\int \Delta^2 d\nu\right)^{1/2}
    &\le C \sum_{x,y\ {\rm sites}}
        b_x b_y r^{-6}\min(1,r^4/\beta)\\
    &\le C J_2\left(
          \sum_{\substack{1\le r\le\beta^{1/4}\\{\rm shells}}}
                  r/\beta
         +\sum_{\substack{r>\beta^{1/4}\\{\rm shells}}}r^{-3}
                          \right)
     \le C' J_2/\sqrt\beta .
 \end{aligned}                                                       \tag{6}
$$

Use Minkowski and bound the free spin trace at
each pair by $C b_x b_y r^{-6}$. The second
line uses the displacement bound at (2).

Equations (4),(5) now give on **all** fields

$$
 \begin{aligned}
   |s(H)-p_2(B_1)|&\le C_R(b_*^{1/2}+\Delta),\\
   \|\Phi(H)-p_2(B_1)\exp(-\eta^T H_{EE}\eta/2)\|_1
                          &\le C_R(b_*^{1/4}+\Delta).
 \end{aligned}                                                       \tag{7}
$$

The exponential is Lipschitz on the bounded disk
used in (5). For $b_*$ above the small fixed
threshold use the definition of $s(H)$ in (3)
without dividing by $A$. All individual quantities
on the left are bounded by centered minors (4)
and the bound on $p_2$, hence the right sides
suffice after enlarging $C_R$. In particular
zeros of the internal Pfaffian are retained.

## 4. Returning to both physical source polynomials

Use growing singlets (2) twice with the same bulk
source and external weights, first at $B_1$ and
then at zero. Both use the same exact bulk vacuum
$e^{-\ell(B_0)}P_m(B_0;U)$. The transported polynomial
at zero is exactly $\exp(-\eta^T H_{EE}\eta/2)$.
The sum of the two errors after multiplication
of the second by $p_2(B_1)$ costs at most
$C_{R,S} q\sqrt{L+M}$.

Multiply (7) by the modulus of that bulk vacuum.
In the original integral against $|S|d\mu_\beta/Z_m$
the pure powers of $b_*$ cost at most a fixed
multiple of themselves by growing sources (2)
at zero local and external sources. For $\Delta$
on $G\cap\mathcal A$ use the bounded centered
bulk ratio of growing singlets §3, (6), and
Cauchy with [scaled spectators (2)](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**.
On the complement use $\Delta\le C J_2$ with
the full coefficient expansion of growing sources
§4 at the bulk insertion alone, including order
zero. Its cost apart from $C J_2$ is at most
$C_{R,S}\beta^{C_S} V e^{-\kappa/g^4+C V\|B_0\|_{\rm op}}$,
bounded by $C'_{R,S}/\sqrt\beta$ since
$\log V\le C\beta$, $g^4=16/\beta^2$ and
$V\|B_0\|_{\rm op}\le R/q^2$. Thus the integrated
$\Delta$ cost is bounded by $C_{R,S} J_2/\sqrt\beta
\le C'_{R,S} q\sqrt L$ using $J_2\le\min(L^2,R+1)$.
This proves (1), using the first line of (7)
for the scalar assertion at $S=1$ without external
tags.

If $|e^{-\ell(B_0)}Z_m(B_0)|\ge\delta Z_m$
and $b_*\to0$, the margin after (1) follows by
triangle inequality. In this case

$$
 \int |S|\left\|\frac{Z_B(T\eta;U)}{Z_m(B)}
              -\frac{Z_{B_0}(T\eta;U)}{Z_m(B_0)}\right\|_1d\mu_\beta
              \le C_{R,S,\delta}(q\sqrt{L+M}+b_*^{1/4}) .             \tag{8}
$$

Subtract and add the comparison polynomial of
(1) divided by $e^{-\ell(B)}Z_m(B)$. For the first
difference use its first bound and the full margin.
For the remaining scalar difference use the second
bound and the two margins with the individual bulk
polynomial bound of growing singlets (2). This proves
(8). In particular the difference vanishes also
for growing tag families if $q^2(L+M)\to0$.
These are absolute estimates with the original
thermal normalization. They do not bound the
physical Ward quotient.

[Exact checks](check_wilson_quadratic_response_dec13.py)
test the internal elimination, the centered
trace coefficient and the real adjoint round trip.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
