# Inverse comparison on an arbitrary output subspace

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. An estimate independent of the number of free copies

Use [the full momentum comparison (1)–(4)](overlap_momentum_trace_dec13.md)
**91f4a6c1681606ccdc75c2fa8e0da525261d2b0c** and [the fourth moment (1)](overlap_resolution_fourth_dec13.md)
**d5a7f2ac563c08e315a742af23c68bcad7e8d632**. Keep $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval
and $u_0=\sqrt{\log\beta/\beta}$. The thermal adjoint half
overlap uses the positive Majorana exponent, original
smooth gauge collar, periodic links and spatial spin,
antiperiodic time. Let $A=\mathrm{chir}\,D_m$,
$0\le m\le1$, and $A_{\rm f}$ the free operator on
each copy. Write $F$ for the real color resolution
tensored with spin identity and $R=AF-F A_{\rm f}$.
Define

$$
          K=F A_{\rm f}^{-1},\qquad L=AK-F=R A_{\rm f}^{-1}.
$$

Here $K,L$ are rectangular operators from the copies
to the physical space, as distinct from the square
comparison operators of [ordered inverse §1](overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**.
No interacting inverse is required at zero.

On the same event, for **every** orthogonal projection
$P$ of rank $k$ on the original $12V$ slots, including
ones chosen after observing the field, we have

$$
 \boxed{\displaystyle
       \|P K\|_{\rm HS}^2\le C\sqrt{k V},\qquad
       \|P L\|_{\rm HS}^2\le C u_0^2\sqrt{k V}.}                    \tag{1}
$$

In particular if $s_i$ denotes the $i$th largest
singular value, taking the leading left spaces gives
$s_i(K)\le C(V/i)^{1/4}$ and
$s_i(L)\le C u_0(V/i)^{1/4}$ at **all** ranks.

## 2. Splitting a multiplication times the free inverse

For a row multiplication $Y$ from all the copies to
the spin-color output, suppose $\|Y(x)\|_{\rm HS}\le b(x)$
and $\langle b^4\rangle\le w^4$, where brackets are
site mean. We prove

$$
                  \|P Y A_{\rm f}^{-1}\|_{\rm HS}^2
                              \le C w^2\sqrt{k V}.                  \tag{2}
$$

The claim is immediate for $w=0$ or $k=0$, so assume
both positive. At a single momentum $p$ let
$s(p)=|D_{\rm f}(p)|$ at mass zero. On the centered
cube $s(p)\ge c|p|$ by the expansion and unique zero
in [the free Fourier proof §2](overlap_repeated_continuum_dec13.md)
**55f545fb44eae53dff68655b03c04dc28a06e692**. The time shift gives $s(p)\ge c/N$ on
the grid. Thus the number of momenta with $s(p)\le t$
is at most $C V t^4$ at every $t>0$, by enclosing each
momentum by its grid cube when $t\ge c/N$.
Furthermore $|A_{\rm f}(p)|^2=m^2+(1-m^2)s(p)^2\ge s(p)^2$.

Use dyadic $t=1,1/2,1/4,\ldots$ and the orthogonal free
projections $E_t$ onto momenta with $t/2<s(p)\le t$,
on every copy. Their sum is identity and only finitely
many are nonzero. For $a>0$, split the rows at each
band into $b(x)\le at$ and $b(x)>at$. The first part
of the operator applied to $v$ has row norm at most

$$
 \begin{aligned}
 \sum_{\substack{t\ {\rm dyadic}\\ b(x)\le at}}
   b(x)\|(A_{\rm f}^{-1}E_t v)(x)\|
 &\le C a\left(\sum_{t\ {\rm dyadic}}
                t^2\|(A_{\rm f}^{-1}E_t v)(x)\|^2\right)^{1/2}.
 \end{aligned}
$$

Indeed the squared sum of $b(x)/t$ on the left is
at most $4a^2/3$ by the last included dyadic scale,
or zero at $b(x)=0$. Sum the squares in $x$ and use
$\|A_{\rm f}^{-1} E_t v\|\le(2/t)\|E_t v\|$. This
part has operator norm at most $C a$, hence costs
at most $C k a^2$ in squared Hilbert–Schmidt norm
after $P$.

For the second part the input bands are orthogonal.
The site diagonal of $A_{\rm f}^{-2} E_t$ is scalar
on spin, color and copies, bounded by
$(4/t^2)C V t^4/V=C't^2$. Therefore the squared
Hilbert–Schmidt norm even before $P$ is at most

$$
 \begin{aligned}
 C\sum_{x\ {\rm sites}} b(x)^2
       \sum_{\substack{t\ {\rm dyadic}\\at<b(x)}} t^2
     \le C'\sum_{x\ {\rm sites}} b(x)^4/a^2
     \le C' V w^4/a^2.
 \end{aligned}
$$

The trace over copies was taken inside $\|Y(x)\|_{\rm HS}^2$.
Choosing $a^2=w^2\sqrt{V/k}$ and using the triangle
inequality proves (2).

## 3. The actual residual

Apply (2) to $Y=F$ with $b=\sqrt{12}$ for the first
part of (1). For the second, decompose $R$ by centered
displacements $z$. Its block from $x+z$ to $x$ obeys

$$
              \|R(x,x+z)\|_{\rm HS}\le
                    C e^{-c|z|_1}\sqrt{M(x)},\qquad
                      \langle M^2\rangle\le C u_0^4 .                \tag{3}
$$

This is momentum trace §4 by weighted Cauchy–Schwarz
and the fourth moment. The block has at most twelve
output dimensions, so its Hilbert–Schmidt norm is at
most $\sqrt{12}$ times its operator norm. Absorb the
seam sign in that block and write each displacement
term as a multiplication followed on its right by
the signed free translation on the copies. This unitary
commutes with $A_{\rm f}^{-1}$ by the thermal momentum
basis. Thus (2) applies with $w\le C e^{-c|z|_1}u_0$.
Sum Hilbert–Schmidt norms over the displacements,
using summability of the exponential. This proves (1).

## 4. Counting and the first inverse comparison

Let $\Pi_t=\mathbf1_{\{|A|\le t\}}$ with rank $k$.
By $FF^\dagger=1$ and $AK=F+L$,

$$
 \sqrt k=\|\Pi_t F\|_{\rm HS}
       \le t\|\Pi_t K\|_{\rm HS}+\|\Pi_t L\|_{\rm HS}
       \le C(t+u_0)(k V)^{1/4}.
$$

This independently gives $k\le C V(t^4+u_0^4)$,
including zero at $m=0$. In particular the counting
conclusion of kinetic comparison does not require an
assumption on the location of the singular vectors.

For $0<m\le1$ put $v=\max(m,u_0)$. We obtain

$$
 \boxed{\displaystyle
 \frac1V\|A^{-1}F-K\|_{\rm HS}^2
       \le C\left[u_0^2\log(2/v)+\frac{u_0^4}{m^2}\right].}          \tag{4}
$$

Indeed the difference is $-A^{-1} L$. On the rows
with $|A|\le v$ the cost divided by $V$ is at most
$C u_0^2 v^2/m^2$ by (1) and the count. For each
band $t<|A|\le 2t$ with $t=v,2v,\ldots$ the count
is at most $C V t^4$ and the corresponding cost
is at most $C u_0^2 t^2/t^2$. Sum the bands through
one to get (4).

At $m=0$, set $\Pi_>=1-\Pi_{u_0}$ and take the
inverse on its range only. The same high-band sum
gives

$$
 \frac1V\|\Pi_>(A^{-1}F-K)\|_{\rm HS}^2
                \le C u_0^2\log(2/u_0),\qquad
 \frac1V\|\Pi_{u_0}K\|_{\rm HS}^2\le C u_0^2 .                       \tag{5}
$$

All bounds above hold in expectation in the original
sea at any mass in $[0,1]$, the original coefficient
laws through $j_{\rm f}(1/2)$ and the massless terminal
top in its own normalization. In (1) this applies also
to the supremum over projections at a given rank.
Indeed the failure bound in [rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8** is $\exp(-V\beta^{-1-1/440})$. Off that
event $\|K\|,\|L\|\le C N$ by the thermal gap,
$\|F\|=1$ and $\|A\|\le1$, so the exceptional
contributions in (1) and (5) have at most polynomial
loss. In (4) the additional cost of $C/m^2$ is
absorbed by $C u_0^4/m^2$ after integration at every
positive mass.

Multiplication in (4) or (5) on the right by
$F^\dagger$ gives the corresponding bounds on the
original space with comparison $F A_{\rm f}^{-1}F^\dagger$.
The inverse on the complementary low subspace at
$m=0$ remains to be controlled.

[Exact checks](check_overlap_all_rank_inverse_dec13.py)
test both sides of the band split, copy multiplicities,
rectangular multiplication, counting and dyadic costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
