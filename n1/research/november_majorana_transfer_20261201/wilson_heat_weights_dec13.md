# Smoothed fourth powers in the complete Wilson exterior

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Sources that fill all four coordinates

Use the full family of
[scaled spectators (1)–(2)](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf** and
[source sheets §1](wilson_source_sheets_dec13.md)
**4f54bd96ef6f37a739c350ed0a904193f0ba70ca**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in
a compact positive interval, $-cg^2<m\le1/2592$
at fixed $0<c<c'<2G_0+4I_W$, periodic links and
spatial spin and antiperiodic time spin. The signed
Wilson polynomial $Z$ keeps all $12V$ rows with
negative exponent and division by $\operatorname{Pf}(C)$.
Keep the transported comparison $\mathcal F_T$
including its original vacuum as in scaled spectators,
the Hilbert coefficient norm $\|\cdot\|_1$ at
squared radius one and the deterministic real
diagonal envelope $W$ on measurable rectangular
substitutions $TT^\dagger\le W^2$. The scalar
spectator $S$ allows a fixed number of scaled faces
at arbitrary predetermined positions.

Let $u(x)$ be the sum of squared weights at site $x$.
In the scalar periodic heat kernel $p_s$ of source
sheets §2, set

$$
 \begin{aligned}
 D(z)&=\sum_{x\ {\rm sites}}u(x)u(x+z),\\
 \gamma(s)&=\sum_{z\ {\rm displacements}}p_s(z)D(z)
           =\sum_{x\ {\rm sites}}|(p_{s/2}*u)(x)|^2 .
 \end{aligned}
$$

Here the convolution uses counting measure. The
second identity uses symmetry and the heat semigroup,
so $\gamma$ is decreasing in the weak sense by
contraction. Take $q=(\log\beta)/\sqrt\beta$,
$J=1+\log(1+\beta q^2)$.

Fix any $M>0$. There are $\delta\in(0,1/2)$
and $\epsilon>0$ such that if

$$
        \gamma(0)\le M,\qquad
        \gamma(\beta^\delta)\le\epsilon,\qquad
        \eta_*=\gamma(\sqrt\beta),
$$

then for $q^2\le h\le\beta^{-1/2}$ and all large $N$,

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\int |S|\|Z(T\eta;U)-{\cal F}_T\|_1\,d\mu_\beta
   &\le C_M e^{C_M\eta_* J}
   \left[\sqrt{\eta_*(1+\log(\beta h))+M q^2/h}
                   +Ve^{-\kappa/g^4}\right],\\
 \frac1{Z_m}\int |S|\|Z(T\eta;U)\|_1\,d\mu_\beta
   &\le C_M e^{C_M\eta_* J}(1+Ve^{-\kappa/g^4}).
 \end{aligned}}                                                       \tag{1}
$$

In particular for bounded $\gamma(0)$, convergence
holds if $\gamma(\beta^\delta)\to0$ for every fixed
$\delta>0$ and $\eta_* J\to0$. Take
$h=q^2\log\beta$. The latter condition alone with
the stated fixed-$\delta$ smallness also suffices.
This permits a fixed fourth-power sum of arbitrary
size on sets without a uniform dimension bound
below four. Section 4 gives an example.

## 2. Retaining the profile in a kinetic compression

With $B=\operatorname{Re}D_W(0)+g^2$ and
$P_h=\mathbf1_{\{B\le h\}}$ we have for
$g^2\le h\le10$, in fourth Schatten norm,

$$
 \boxed{\displaystyle
 \|B^{-1/2}P_h W\|_4^4
 \le C\int_{1/h}^\infty e^{-g^2s}\gamma(s)\frac{ds}{1+s}
                        +C M/(Vg^4).}                               \tag{2}
$$

Indeed by functional calculus
$0\le W P_h B^{-1} W\le e W B^{-1} e^{-B/h} W$.
Taking traces of squares preserves the inequality
by eigenvalue ordering. Use the integral from $1/h$
to infinity of $e^{-sB}$ for $B^{-1}e^{-B/h}$.
Expand the squared Hilbert–Schmidt norm of the
weighted integral in entries and two times $s,t$.
Domination by the scalar walk as in source sheets
§2 bounds the sum over all entries at these times
by

$$
      e^{-g^2(s+t)}
       \sum_{z\ {\rm displacements}}D(z)p_s(z)p_t(z).
$$

For $s\le t$ replace $p_t$ by its uniform upper
bound $C[(1+t)^{-2}+V^{-1}]$ and integrate it with
$e^{-g^2t}$ from $s$ to infinity. This costs at
most $C[(1+s)^{-1}+1/(Vg^2)]$. Use symmetry and
$\gamma(s)\le M$ for the second summand to get (2).

Write $A=\mathrm{chir}\,D_W(m)$,
$X=A^{-1}-K$, $Y=X\,\mathrm{chir}\,C^{-1}$ on
the good set $G\cap\mathcal A$ of scaled spectators.
By [fourth-power sources §§2–4](wilson_fourth_sources_dec13.md)
**070e77da99cfc1004e06080a046130ac43c7dfac** the
bounded middle operator and the spin factors give

$$
     \|W P_h A^{-1}P_h\,\mathrm{chir}\,C^{-1} W\|_{\rm HS}^2
                           \le C\|B^{-1/2}P_h W\|_4^4 .
$$

At $h=10$ the same right side with $P_h=1$ bounds
the full weighted charged inverse on **every**
shifted sector. In particular by (2), splitting
the integral at $\beta^\delta$ and $\beta$,

$$
 \begin{aligned}
  \|B^{-1/2}W\|_4^4 &\le C[M+(M\delta+\epsilon)\log\beta],\\
  \|B^{-1/2}P_hW\|_4^4
       &\le C[\eta_*(1+\log(\beta h))+M/(Vg^4)]
                            \quad(q^2\le h\le\beta^{-1/2}).
 \end{aligned}                                                        \tag{3}
$$

The second line uses $1/h\ge\sqrt\beta$.
The weighted comparison has squared Hilbert–Schmidt
norm at most $CM$ by its row and column bounds and
$\sum_{i\ {\rm coordinates}} w_i^4\le\gamma(0)$.

## 3. The exponential moment needed for the actual source

Put $R=\|W Y W\|_{\rm HS}$, and in this section
write $\int_*$ for integration over $G\cap\mathcal A$
with $d\nu=|P_m|\,d\mu_\beta/Z_m$. From the translated
error in fourth-power sources (4) and its §4,

$$
 \int_*\|W(X-P_h A^{-1}P_h)\,\mathrm{chir}\,C^{-1} W\|_{\rm HS}^2
                  \,d\nu \le C M q^2/h .
$$

Here $h\le\beta^{-1/2}\le q$ lies in that proof's
range. Thus (3) gives

$$
     \int_* R^2\,d\nu
            \le C[\eta_*(1+\log(\beta h))+M q^2/h] .                 \tag{4}
$$

The finite-volume term is absorbed using
$(Vg^4)^{-1}\le q^2/h$. For any required fixed
$a>0$, by choosing $\delta,\epsilon$ sufficiently
small in terms of $M,a$ we have

$$
                   \int_* e^{aR^2}\,d\nu\le C_{M,a}e^{C a\eta_* J}.
                                                                         \tag{5}
$$

Indeed for $h=q^2 e^t$ with $0\le t\le t_0$,
$t_0=\log(\beta^{-1/2}/q^2)$, the compressed
term costs at most $C[\eta_*(J+t)+M]$ in squared
norm by (3). The complement costs at most $CM e^{-t}$
in integrated squared norm. Markov gives

$$
       \nu(G\cap\mathcal A\cap
       \{ R^2>C_0[M+\eta_*(J+t)]\})\le C_1 e^{-t}.
$$

Below the final threshold integrate the exponential
against this tail, taking $a C_0\epsilon\le1/2$.
Explicitly the initial exponential is multiplied
by at most $2+C_1\int_0^{t_0}a C_0\eta_*
e^{(a C_0\eta_*-1)t}dt$. Beyond this threshold use
$R^2\le C_2[M+(M\delta+\epsilon)\log\beta]$ by
(3). Since $t_0\ge(\log\beta)/3$ eventually, taking
$a C_2(M\delta+\epsilon)\le1/4$ absorbs this
remaining contribution. This proves (5).

By [localized sources (2)](wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472**
the difference of exterior exponentials on this
set is bounded by $C R e^{C(M+R^2)}$. Apply Hölder
with exponents $2,4,4$ to $R$, the scalar spectator
and the exponential, using scaled spectators (2),
(4) and (5). The individual norm needs only the
last two factors. On every other sector (3)
bounds the exponential by a fixed power of $\beta$
and the multiplier costs at most $e^{CM}$ times
its fixed-radius norm. The full signed restoration
in scaled spectators §4 absorbs those powers and
the scalar spectator. This proves (1), including
at zeros of the unshifted physical Pfaffian.

## 4. A periodic sparse array in all directions

For an example take one coordinate at each site
of a grid of spacing $L=\lceil\log\beta\rceil$,
using the first $\lfloor N/L\rfloor$ multiples of
$L$ in each direction. Write $n$ for the number
of retained sites. Give each the weight
$(M/n)^{1/4}$. Then $\gamma(0)=M$.
The number of retained sites in any translated
radius-$r$ ball is at most $C(1+r/L)^4$ by
coordinate spacing, including across the seam.
Using source sheets (4) and summing doubled balls
starting at $\sqrt{1+s}$ thus gives

$$
         \gamma(s)\le C M[(1+s)^{-2}+L^{-4}]
                                       \qquad(0\le s\le N^2).
$$

Here each selected starting site carries factor
$M/n$ before the sum over endpoints.
This meets both limiting conditions in §1. On the
other hand the sum of $D$ over all displacements
is $Mn$, and $n\ge c V/L^4$, so source sheets
(1) fails for every fixed exponent below four
and fixed constant, at radius $2N$.
No extension to the critical mass is used.

[Exact checks](check_wilson_heat_weights_dec13.py)
test the smoothed weights, the two-time kernel
bound, spectral order and the periodic support.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
