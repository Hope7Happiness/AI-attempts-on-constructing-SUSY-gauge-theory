# From the weighted mixed overlap pair to one spectral mark

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. A bound on the full collar

Use [the ordered measure and chord differences (1)–(4)](overlap_chord_differences_dec16.md)
**4b880b08dc092981c91a07ef54db2cf03cd2b74a** at
**cfb8126f38f9b5de255e59db5be34639f26ec690**. Keep the original adjoint
half overlap $D$, thermal seam, periodic space and
gauge links, smooth collar $d\mu_\beta$, positive
Majorana exponent with charge $C$, $N=32b$ with
$b=3^j\ge3$, $V=N^4$, $\beta/\log N$ in a compact
positive interval and $x_b=2/(b+1)$. Let $v_l$
denote the squared singular values of $D$ once
per quartet, $0\le v_l\le1$, $3V$ labels. Use
the original physical mass polynomial
$\operatorname{Pf}(C D_m)$ at $D_m=D+m(1-D)$
with coefficients $p_0,p_2$ at degrees zero
and two, $P_i=\int p_i\,d\mu_\beta$, $P_0=Z_0$.
In [the mark law §1](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**,
$d\pi_1(U,l)=(1-v_l)\prod_{i\ne l}v_i\,d\mu_\beta/P_2$
with counting on the labels. In particular, a
single zero quartet must itself be marked. The
free field gives $P_0,P_2>0$ by continuity on
a neighborhood in the collar.

At dimensionless spectral argument $z=N\sqrt{v_l}$
use the decreasing weight

$$
 \chi(z)=
 \begin{cases}
    1,&0\le z\le1,\\
    z^{-4}(1+\log z)^2,&z>1.
 \end{cases}
$$

Then for the two-label measure $\mu_N$ of opposite
chiralities and
$w(t_{12})=t_{12}^4(1+\log(1/t_{12}))^2$
of chord differences §2,

$$
 \boxed{\displaystyle
     \mu_N(w(t_{12}))
       \le C_1\left[
         \frac{(1+\log N)^2}{N^2}
          + x_b^2\frac{P_2}{P_0}\mathbb E_{\pi_1}
                                 \chi(N\sqrt{v_l})\right].}          \tag{1}
$$

This is an upper bound, with no restriction on
the gauge field beyond the collar. The remaining
mark is a positive spectral observable in the
original law. The derivative order in chord
differences and the two masses used below retain
the logarithm squared without a further logarithm.

## 2. A smooth part and a remainder

Use $K=D^+-(1-EE^*)$ of chord differences,
with $E$ including the whole kernel. For
$0<m\le1/2$ write, as in [rational pair §1](overlap_rational_pair_dec15.md)
**9c47f59c74bd0fbf456c1c3537d2c95c35ef9bb4**,

$$
  A_m=\frac{D_m^{-1}-(D_m^{-1})^*}{2(1-m)},\qquad
  e_m(v)=\frac{m^2(1-v)}{v+m^2(1-v)},\qquad
  A_{\rm aux}(m)=\frac{4A_{m/2}-A_m}3 .
$$

Here the argument specifies the larger probe mass.
By [November polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
and the collar gap, $D$ is normal and
$D+D^*=2D^*D$. Thus
$D_m^*D_m=D^*D+m^2(1-D^*D)$ and, on a positive
squared singular space of value $v$,

$$
   |K|^2=(1-v)/v,\qquad
   A_m=K(1-e_m(v)),\qquad
   K-A_{\rm aux}(m)=K e_{m/2}(v)e_m(v).                            \tag{2}
$$

The last identity follows by a common denominator.
All three matrices vanish on the kernel by definition
or the real action of $D_m^{-1}$ there. They preserve
the paired real structure and reverse chirality by
$D^*=\mathrm{chir}\,D\,\mathrm{chir}$ and skew
adjointness. Use $A_{\rm aux}(1/N)$ for the smooth
part. For every $v>0$,

$$
       (e_{1/(2N)}(v)e_{1/N}(v))^2
       \le\min(1,(N\sqrt v)^{-8})\le\chi(N\sqrt v).
$$

In particular on **every** field, including one with
kernel,

$$
 \frac{x_b^2}{4}\|K-A_{\rm aux}(1/N)\|_{\rm HS}^2
 \le x_b^2\sum_{\substack{l:\ v_l>0\\{\rm quartets}}}
                             \frac{1-v_l}{v_l}\chi(N\sqrt{v_l}).     \tag{3}
$$

We need a different estimate on the smooth part
because its unweighted squared norm can be extensive.

## 3. Three commutators

For an axis $\ell$ and dyadic level $0\le j\le J$
of chord differences take the site phase $U_{j,\ell}$
there and write $\partial T=U_{j,\ell}T-TU_{j,\ell}$.
Let $m_j=2^j/N\le1/2$. By [the full closed collar §1](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**,
the Hermitian Wilson kernel $H$ of
$D=(1+\mathrm{chir}\operatorname{sign}H)/2$
has $H^2\ge1/2$, $\|H\|\le13$. Each hop has a
phase difference at most $2\pi m_j$, including
wrapping hops. The stencil has bounded absolute
row and column sums. Therefore

$$
         \|\partial^a H\|\le C_a m_j^a,\qquad
         \|\partial^a D\|\le C'_a m_j^a,\qquad a=1,2,3.              \tag{4}
$$

For the second bound use the positive spectral
projection of $H$ on a fixed rectangular contour
with real parts $1/4,14$ and imaginary parts
$-1,1$. The resolvents on the contour have bounded
norm. Commuting an inverse $T^{-1}$ uses
$\partial T^{-1}=-T^{-1}(\partial T)T^{-1}$.
The product rule gives boundedly many products
with total differentiated order $a$, proving (4)
after contour integration. The same bounds hold
for $D^*$ by the opposite phase or chirality.

For $m=m_j,m_j/2$ a third commutator of $D_m^{-1}$
is a sum of terms with $r$ inverse factors and
$r-1$ differentiated factors of total order three,
$2\le r\le4$. Their norm bound follows
from finite Schatten Hölder. Explicitly for
$\|B\|_p=(\operatorname{Tr}|B|^p)^{1/p}$ use
exponent $2r$ on every inverse and operator norm
on every differentiated factor. The squared
Hilbert–Schmidt bound per term is

$$
 C m_j^6\|D_m^{-1}\|_{2r}^{2r}
 \le C' m_j^6
       \sum_{l\ {\rm quartets}}(v_l+m_j^2)^{-4}.
$$

Indeed $v+m^2(1-v)\ge(v+m_j^2)/4$ for the stated
masses and $v+m_j^2\le5/4$. The complex multiplicity
is four. The same argument for the adjoint inverse
therefore gives

$$
      \|\partial^3 A_{\rm aux}(m_j)\|_{\rm HS}^2
                 \le C m_j^6
                      \sum_{l\ {\rm quartets}}(v_l+m_j^2)^{-4}.     \tag{5}
$$

The phase acts by complex multiplication only
in the estimate. Neither a seam change nor a
change of the sea mass occurs.

## 4. Returning to a single probe

In (3) of chord differences the multiplier is
applied to the **same** matrix at every frequency.
For each axis first split

$$
 \partial^3 A_{\rm aux}(1/N)=
       \partial^3 A_{\rm aux}(m_j)
       +\partial^3(A_{\rm aux}(1/N)-A_{\rm aux}(m_j)).
$$

The second norm costs at most eight times the
Hilbert–Schmidt norm of the undifferentiated
difference. On $0<v\le1$ its undifferentiated
operator norm is at most

$$
 C\min(N,v^{-1/2},m_j^4 v^{-5/2}).
$$

Indeed each probe has norm at most $C/m\le C N$
at its larger mass $m\ge1/N$. The next bound uses
$0\le e_{m/2}e_m\le1$ in (2) and the last follows
from $e_m(v)\le m^2/v$ at both larger masses.
The difference vanishes at zero.
Writing $z=N\sqrt v$, multiply the squared costs
by $x_b^2\le64^2/N^2$. For either term, including
the corresponding summand in (5), the cost
per quartet is at most

$$
 C\begin{cases}
       1,&0\le z\le1,\\
       \min(z^{-2},2^{6j}z^{-8}),&z>1.
   \end{cases}                                                       \tag{6}
$$

In fact the contribution in (5) is bounded by
$C2^{6j}(z^2+2^{2j})^{-4}$. For the difference
use $2^{8j}z^{-10}\le2^{6j}z^{-8}$ if $2^j\le z$.

Sum (6) with the weights $2^{-4j}(1+j)^2$.
At $z\le1$ this costs a constant. At $z>1$
sum the first range using
$\sum_{0\le j\le\lfloor\log_2 z\rfloor,\ {\rm levels}}
  2^{2j}(1+j)^2\le C z^2(1+\log z)^2$.
The upper range of the weights has sum at most
$C z^{-4}(1+\log z)^2$. Thus the result is at
most $C z^{-6}(1+\log z)^2$. The mesh term
after multiplying by $x_b^2$ costs at most
$C N^{-4}(1+\log N)^2\min(1,z^{-2})$ per quartet,
using one at zero. This fits the same bounds
because $1\le z\le N$ on the upper range and
$z^{-4}(1+\log z)^2$ decreases there.

Apply the positive comparison of chord differences
(2)–(3) to the squared site blocks. We have proved
on every field

$$
 \boxed{\begin{aligned}
 &x_b^2\sum_{X,Y\ {\rm sites}} w(t_{12})
                  \|A_{\rm aux}(1/N)(X,Y)\|_{\rm HS}^2\\
 &\quad\le C\left[
       \#\{l:N\sqrt{v_l}\le1\}+
       \sum_{\substack{l:\ N\sqrt{v_l}>1\\{\rm quartets}}}
              \frac{(1+\log(N\sqrt{v_l}))^2}{(N\sqrt{v_l})^6}
                         \right].
 \end{aligned}}                                                      \tag{7}
$$

Each summand of the majorant before the common
constant is bounded by one. The part with $v_l>1/4$
is at most $C N^{-2}(1+\log N)^2$ in total by
$3V=3N^4$. For $0<v_l\le1/4$ the corresponding
summand is at most $C x_b^2(1-v_l)\chi(N\sqrt{v_l})/v_l$
since $N x_b\ge48$. At $v_l=0$ the cost one is
retained. These separate facts will also be useful
for products.

## 5. The gauge integral

On the invertible locus use $K=A_{\rm aux}(1/N)
+(K-A_{\rm aux}(1/N))$ in chord differences (1).
Apply twice the sum of squared norms, then (7)
and (3), using $w\le1$ for the remainder. In
vacuum units the first term of (1) in that note
is thus bounded after integration by

$$
 C\left[
       N^{-2}(1+\log N)^2+
       x_b^2\frac{P_2}{P_0}
             \mathbb E_{\pi_1}\!
             \left[\mathbf1_{\{v_l>0\}}\chi(N\sqrt{v_l})\right]
   \right].
$$

For the second summand we used
$p_0(1-v_l)/v_l=(1-v_l)\prod_{i\ne l}v_i$
on invertible fields. For a positive selected
value any unselected zero annihilates the latter
product. In the kernel case $h_+=h_-=1$ use
$w\le1$ and the two unit total traces in chord
differences (1). Its contribution is at most

$$
   \frac{x_b^2}{P_0}
      \int_{h_+=h_-=1}p_{\rm red}\,d\mu_\beta
       \le x_b^2\frac{P_2}{P_0}\Pr_{\pi_1}(v_l=0).
$$

At a single zero quartet the other values multiply
to $p_{\rm red}$. This completes (1) with
$\chi(0)=1$. A pair of equal chirality is bounded
by twice the last right side, by the ordered
sum of the rank-two kernel determinant in the
centered minor (3). It requires two kernel lines
of the chosen chirality and none of the other.
The positive mark estimate on the interacting
measure remains to be supplied.

[Exact diagnostics](check_overlap_screened_pair_dec16.py)
test the polar identities and both probe masses,
the three commutators, the dyadic sums, forced zero
marks and positive-value cancellation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
