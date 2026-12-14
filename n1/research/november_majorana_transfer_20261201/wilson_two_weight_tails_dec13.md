# Mean and exponential Wilson inverse errors with two weight constraints

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. Estimates on the positive part of the original law

Keep [growing sources §1](wilson_growing_sources_dec13.md)
**7011019b62bf853c49965894522b4186cbbb1238** with the negative Wilson action exponent,
charge divisor, Haar probability and all thermal signs.
Thus $V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a
compact positive interval, $q=(\log\beta)/\sqrt\beta$,
$-cg^2<m\le1/2592$, $0<c<c'<2G_0+4I_W$ fixed.
Use the original $D=D_W(m)$, its signed vacuum $P_m$,
the full partition $Z_m$ and
$d\nu=|P_m|d\mu_\beta/Z_m$. Use the empty bad event
$G$ and geometric event $\mathcal A$ of
[scaled spectators §§2–4](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**.
All estimates below are integrals on the intersection,
without conditioning.

For a deterministic nonnegative site weight $w_x$,
let $W(x)=w_x 1$ on spin and color and write

$$
          L=\sum_{x\ {\rm sites}}w_x^2,\qquad
       L_4=\left(\sum_{x\ {\rm sites}}w_x^4\right)^{1/2} .
$$

Use $F$ of [block exponential (1)](wilson_block_exponential_dec13.md)
**1ddc914dcef8b7f5bf3539853895dfb0b58d6347**, the ordered adjoint transport of
$D_{\rm f}^{-1}$ with the actual spin seam.
For $Y=\|W(D^{-1}-F)W\|_{\rm HS}$ we obtain

$$
 \boxed{\begin{aligned}
    \int_{G\cap\mathcal A}Y^2 d\nu
                    &\le C q^2 L_4 L ,\\
    \nu(G\cap\mathcal A\cap
          \{Y^2>C_0[q^4 L^2+L_4^2(1+u)]\})
                    &\le C_1 e^{-u}\qquad(u\ge0).
 \end{aligned}}                                                       \tag{1}
$$

In particular for any fixed $b>0$, $R<\infty$,
when $q^2 L\le R$ and $L_4$ is sufficiently small
depending only on $b$ and fixed model parameters,

$$
                  \int_{G\cap\mathcal A} e^{bY^2}d\nu\le C_{R,b}.     \tag{2}
$$

For $L_4=0$ this is immediate. Otherwise integrate
the second line of (1) with $b C_0 L_4^2\le 1/2$
and use $\nu(1)\le2$. The threshold $L$ can reach
$\beta/(\log\beta)^2$ with a fixed small fourth-power
budget, independent of its spatial distribution.

## 2. Energy of the geometric error

Let $\mathrm{chir}$ be spin chirality, $A=\mathrm{chir}\,D$,
$B=\operatorname{Re}D_W(0)+g^2 1$. Write $K$ for
the smoothed thermal kernel of
[geometric transport §§2–3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497** and let
$X=A^{-1}-K$ on the intersection. We first prove

$$
                  \|B^{1/2} X\|_{\rm HS}^2\le C V q^2 .               \tag{3}
$$

For $E_v$ the projection of $|A|$ on $v<|A|\le2v$,
use dyadic bands as in [source sheets (9)–(10)](wilson_source_sheets_dec13.md)
**4f54bd96ef6f37a739c350ed0a904193f0ba70ca**.
The form of $B$ on each such band is bounded by
$C v$ on $G$, by the residual gap and the Wilson
real part. No commutation of $B$ and $A$ is required.
In the triangle inequality for
$\|B^{1/2}X\|_{\rm HS}/\sqrt V$ each band costs at most

$$
 C\sqrt v
 \begin{cases}
    1+q & 2v\le q^2,\\
    q^2/v+q & q^2\le v<q,\\
    \beta^{-1/2}\log(2+1/v) & v\ge q .
 \end{cases}
$$

Take intervals down from $q^2$, up from $q^2$ with
the last interval cut at $q$, then up from $q$.
The first part sums to at most $C q$. The second
costs at most $C q^2/q$ since $q\le q^2/v$ there.
The last costs at most $C/\sqrt\beta$ since the
norm of $A$ is bounded and
$\sum_{j\ge0,\ {\rm dyadic\ levels}}(1+j)2^{-j/2}$
converges. This proves (3).

## 3. A squared displacement sum

Use $D(z)=\sum_{x\ {\rm sites}} w_x^2 w_{x+z}^2$
for the scalar autocorrelation in this section.
Its argument distinguishes it from the Wilson
matrix. Cauchy gives $D(z)\le L_4^2$ and
$\sum_{z\ {\rm displacements}}D(z)=L^2$, so
$\|D(\cdot)\|_{\ell^2}\le L_4 L$ on the counting
measure. With $W_s$ the common translate by $s$
of the two weights,

$$
 \begin{aligned}
  \frac1V\sum_{s\ {\rm sites}}\|W_s X W_s\|_{\rm HS}^2
    &=\frac1V\sum_{x,y\ {\rm sites}}D(x-y)\|X(x,y)\|_{\rm HS}^2\\
    &\le \frac{C L_4 L}V\|B^{1/2}X\|_{\rm HS}^2 .
 \end{aligned}                                                       \tag{4}
$$

Indeed for each column $\psi$ at $y$ apply Cauchy
to $D(x-y)$ and $|\psi(x)|^2$, then use the
[discrete Sobolev inequality (2)](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**,
$\|\psi\|_{\ell^4}^2\le C\langle\psi,B\psi\rangle$.
Sum over all columns. Extend $X$ by zero wherever
$A$ is singular or (3) itself fails. This is
covariant under signed translations since $K$
and $B$ translate with the thermal spin signs.
It agrees with $X$ on the intersection. By
translation invariance of $\nu$ the integral of
the left side for this extension equals the
integral with $s=0$. Thus (3)–(4) give the first
bound in (1) with $K\,\mathrm{chir}$ in place of
$F$ since chirality commutes with $W$.

We now change the transport. Put $r=1+\operatorname{dist}(x,y)$
for the periodic graph distance. For $r\le\sqrt\beta$
the cutoff in $K$ is one. Every path in its average
has length at most $C r$. Indeed the width-one
intermediate points coincide with the endpoint, the
greater widths double up to at most $r$, and the
last segment has length at most $C r$. All steps
lift to the same displacement as the ordered path
for sufficiently large $N$. Sorting by axes and
cancelling inverse steps uses at most $C r^2$
elementary interchanges. By block exponential (3)
each costs at most $C/\sqrt\beta$ in the root mean
square on $G$ against $\nu$, which agrees there with
its measure $\nu_*$. Both transports have norm at
most one, and the thermal free kernel decays as
$r^{-3}$. For $r>\sqrt\beta$ use this last bound
alone. Hence

$$
   \int_{G}\|(K\,\mathrm{chir}-F)(x,y)\|_{\rm HS}^2d\nu
           \le C r^{-6}\min(1,r^4/\beta) .
$$

In displacement shells $R\le r<2R$ the contribution
to the weighted square is bounded by
$C\min(L_4^2 R^4,L^2)/(\beta R^2)$ because a shell
has at most $C R^4$ sites. For $L>0$ split the
dyadic sum at $R=(L/L_4)^{1/2}\ge1$. Both geometric
sums cost at most $C L_4 L/\beta$. Together with
(4) this proves the mean estimate in (1).

## 4. Splitting the kinetic projection

For $P_h=\mathbf1_{\{B\le h\}}$, use
[fourth-power sources §§2–4](wilson_fourth_sources_dec13.md)
**070e77da99cfc1004e06080a046130ac43c7dfac**.
For $q^2\le h\le q$ its (4) and translation argument
give

$$
 \int_{G\cap\mathcal A}
    \|W(X-P_h A^{-1}P_h)W\|_{\rm HS}^2d\nu
                              \le C L_4^2 q^2/h .                    \tag{5}
$$

The factors $\mathrm{chir}\,C^{-1}$ there commute
with $W$ and are unitary. The coordinate fourth-power
sum is $12 L_4^2$ here. Its §2 gives
$\|B^{1/2}A^{-1}B^{1/2}\|_{\rm op}\le C$ on $G$
and for any coordinate $i$ the diagonal bound
$(P_v)_{ii}\le C v^2$ from $g^2$ to $10$.

Split the projection first at $q^2$, which exceeds
$g^2$ eventually. On the lower part sum the diagonal
bound on dyadic intervals downwards to obtain
$(P_{q^2}B^{-1})_{ii}\le C q^2$. On the upper part
sum the intervals from $q^2$ to $h$ with inverse
square weights. Thus

$$
 \begin{aligned}
 \|B^{-1/2}P_{q^2}W\|_{\rm HS}^2&\le C L q^2,\\
 [ (P_h-P_{q^2}) B^{-2}]_{ii}&\le C(1+\log(h/q^2)).
 \end{aligned}
$$

Use the fourth Schatten norm $\|\cdot\|_4$, the
fourth-power sum of singular values to power $1/4$.
On the lower part bound it by the Hilbert–Schmidt
norm. On the upper part the squared entries of
$(P_h-P_{q^2})B^{-1}$ are weighted by a product of
two squared weights in the fourth-power formula of
the cited §2. Bound that product by the average of
the fourth powers. This gives

$$
 \begin{aligned}
 \|B^{-1/2}P_h W\|_4^4
     &\le C[q^4 L^2+L_4^2(1+\log(h/q^2))],\\
 \|W P_h A^{-1}P_h W\|_{\rm HS}^2
     &\le C[q^4 L^2+L_4^2(1+\log(h/q^2))] .
 \end{aligned}                                                       \tag{6}
$$

The last step is Schatten Hölder using the bounded
middle factor. This treatment of the lower part avoids
a logarithm of $q^2/g^2$.

Assume $L_4>0$. At $0\le u\le\log(1/q)$ take
$h=q^2 e^u$ in (5)–(6). The mass where the squared
norm in (5) exceeds $L_4^2$ is at most $C e^{-u}$.
For $u>\log(1/q)$ use (6) at $h=10$ instead,
where $P_h=1$, $\log(10/q^2)\le C(1+u)$ and
no error (5) is needed. Formula (6) itself used
only $q^2\le h\le10$. Both $W K W$ and $W F W$
always have squared Hilbert–Schmidt norm at most
$C L_4^2$ by their sixth-power squared kernel
decay and the same two-weight inequality. Triangle
inequality proves the second bound of (1).

The result concerns the inverse on the indicated
intersection. Original undivided coefficients are
still required on its complement.

[Exact checks](check_wilson_two_weight_tails_dec13.py)
test common translations, autocorrelations, the
displacement split, kinetic bands and tail costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
