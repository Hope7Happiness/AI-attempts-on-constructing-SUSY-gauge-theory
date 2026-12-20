# Normalized face tests on smaller thermal tori

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **83483ea3ca07b499f83b1ec59b0d5e41b7857a74**.

Use [thermal masks (1)–(6)](overlap_thermal_masks_dec20.md)
at **c24b503708da6f1dbda8d17421688c864af40b99**. In particular
$n$ is time length, $A$ is spatial volume, $V=nA$,
$N_*=2+\beta+\max_i n_i$, $T=1+\log N_*$. All periods are
even and at least four. Take the same small positive tilt
on the test faces $F$, keeping the full overlap and its
one-Majorana weight at $0\le m\le1$. The logarithm
$\mathcal L_m(F)$ is that of the tilted integral divided by
the **unmarked** integral on this torus. All such logarithms
are nonnegative, with $\mathcal L_m(\varnothing)=0$.

## 1. The normalized inequality

Choose one axis of period $d$, transverse volume $B=V/d$
and even $q$ between 2 and 18 dividing $d$. Take $n\ge C_1T$
as in thermal masks, $l=d/q\ge2$. At offset $x$ cut the
$d$-circle into $q$ intervals of length $l$. For each slab
$j$ pull back its internal selected faces to the same
reference interval, reversing even slabs. Let $F_j(x)$
be those faces **and their reflected copies** on the torus
with period $2l$ instead of $d$, omitting all new crossing
faces. Denote the normalized logarithm there by
$\mathcal L^{\,\prime}$. For each child use the same physical
spin signs as on the parent, also if cutting through space.
Here the link integrations on the child are unrestricted,
including all joins.

For time put $v=m$, $E=C A T^2$. For a spatial axis put
$v=\max(m,e^{-C_7 nT})$ with the constant of thermal masks (5),
and
$$
 E=C\left[B\{\log(2+\beta)+\log(1/v)\}
               +\mathbf1_{\{v>m\}} A T^2\right].
$$
With a fixed sufficiently large $C$,
$$
 \boxed{\displaystyle
 \mathcal L_m(F)
    \le E+\max_{0\le x<l}\frac12
        \sum_{\substack{1\le j\le q\\\mathrm{slabs}}}
                          \mathcal L_v^{\,\prime}(F_j(x)).}         \tag{1}
$$
If the parent has no selected face, take zero cost directly.
The same proof allows $v=m>0$ on any spatial step at price
$C B\{\log(2+\beta)+\log(1/m)\}$. The period change and
normalization take place together. In particular, for every
offset, with $V'=2V/q$,
$$
 \frac12\sum_{\substack{1\le j\le q\\\mathrm{slabs}}} V'=V,\qquad
 \frac12\sum_{\substack{1\le j\le q\\\mathrm{slabs}}}|F_j(x)|
                                                           \le |F|. \tag{2}
$$
For a face containing the chosen axis, the reference base $h$
maps to $l-2-h$ on reversal in a slab, and the reflected
base on the double is $2l-2-h$. For other faces use $l-1-h$
and $2l-1-h$. This explains the omission at joins in (2).

## 2. Passage from restricted integrals to normalized tori

For time use $J_m(G;L)$ of thermal masks §2. For space use
instead
$$
 J_v(G;L)=
   \int_{\{\|W_{X,v}\|_1\le L B\}}
                  \widehat w_X(G)\sqrt{p_{XX,v}}\,dX ,
$$
with internal support only and the notation of
[trace §1](overlap_surface_trace_dec20.md). Here the
**auxiliary double** has antiperiodic spin in the direction
of the cut. Time remains antiperiodic. There is no slice
restriction for space. In either case let $G^{(a)}$ repeat
the internal face mask with alternating reflections on $a$
slabs, with no test on any join. Write $\widehat Z^{(a)}$
for that torus of period $al$ with the **physical** spin
sign in the direction of the cut. Use $a=q,2$. One constant
$L$ suffices for both values. With $G_j(x)$ the single
pulled-back mask, set
$$
 E_0=
 \begin{cases}
      C A T^2 & \text{time},\\
      C B[\log(2+\beta)+\log(1/v)] & \text{space}.
 \end{cases}
$$
Then
$$
 \begin{aligned}
 \widehat Z_v(F)
    &\le e^{E_0}\max_{0\le x<l}
       \prod_{\substack{1\le j\le q\\\mathrm{slabs}}}J_v(G_j(x);L),\\
 \widehat Z_v^{(a)} &\le e^{E_0}J_v(\varnothing;L)^a,\\
               J_v(G;L)^a&\le e^{E_0}\widehat Z_v^{(a)}(G^{(a)}).
 \end{aligned}                                                       \tag{3}
$$
In time apply thermal masks (3) and (4), including the same
slice and trace thresholds on both periods. Its upper proof
for two copies uses $2l\ge n/9$ in the Haar comparison and
(2) there for the shortened circle. In particular all constants
can use the parent $T$. The factor $2l$ in converting the
sum to a maximum costs at most $C T$ in the log.

For a spatial cut take the set $p_v\ge e^{-C_2 V}$,
carrying at least half the tilted integral by the discarded
integral in thermal masks §2, with $C_2=C_0+2$ there. The same holds on two copies with the volume changed.
Use [trace (4)](overlap_surface_trace_dec20.md) as in
[pressure §1](overlap_surface_pressure_dec20.md), with
period $d$ or $2l$. For a fixed uniform offset average, the
sum of the intrinsic trace norms is bounded in mean by
$C(V+\log(1/p_v))/l\le C' q B$ on the indicated set,
and likewise with $2B$ replacing $qB$ for two copies.
Choose a realizing offset and use trace (2) from above.
Take $L$ larger than both total coefficients of $B$.
All $3a B$ tilted or ordinary crossings cost at most $C$
each before dropping the crossing links. The remaining
Haar variables are disjoint, with the per-slab restrictions
of $J_v$. This proves the first two spatial bounds since
$\log(2l)\le C T\le C B$ by $n\ge C_1 T$.

For the lower spatial bound take a bin of largest contribution
to $J_v(G;L)$ with chord tolerance $\delta=c_0/\sqrt{1+\beta}$
on the $6B$ end tangential bonds. Its integral is at least
$e^{-C B\log(2+\beta)}J_v(G;L)$ by covering the unit
three-sphere. Fill all $a$ slabs independently from the bin
with alternating reflections. Reversal preserves the trace
norm and double weight by trace §1. Use crossing bonds in the
chord ball of radius $\delta$ at identity. The Haar price
is at most $C a B\log(2+\beta)$ in the log and all crossing
faces have chord at most $4\delta$. Their shifted weights
are at least a fixed positive constant for sufficiently small
$c_0$, including at the last join. The lower direction of trace
(2) at mass $v$ costs at most $C(1+\log(1/v))a L B$ in log
units. That inequality inverts the joined massive operator
with its **original periodic spatial spin**. This proves the
last spatial bound of (3).

Indeed replacing the thermal sign by a periodic one in
[circle (1)](overlap_cut_circle_dec19.md) would remove the
exponent $k$ from the seam factor, where $k$ is the common
left occupancy. The resulting exponent is $k$ modulo two.
The proof by the positive trace in that calculation does
not give (3) for the periodic spin. The positive-mass
comparison here allows either sign.

Now divide the first line of (3) by the lower bound for
$\widehat Z_v^{(q)}$ from its last line with $G=\varnothing$.
For each factor use the last line with $a=2$ on the numerator
and the second line with $a=2$ on the denominator. In detail,
$$
 \frac{J_v(G_j(x);L)^2}{J_v(\varnothing;L)^2}
       \le e^{2E_0}\frac{\widehat Z_v^{(2)}(F_j(x))}
                              {\widehat Z_v^{(2)}} .
$$
Thus (1) at mass $v$ costs $(q+2)E_0$. If $v>m$,
$\widehat Z_m(F)\le\widehat Z_v(F)$ by monotonicity, and
thermal masks (5) bounds $\log(\widehat Z_v/\widehat Z_m)$
by $C A T^2$. Absorb the bounded $q$ into the constant.
This proves (1). No condition on an intrinsic boundary
matrix needs to be preserved by the next cut.

## 3. Consequences for the pressure

The last two lines of (3) with the same empty mask give
$$
 \left|\log\widehat Z_v^{(q)}
                 -\tfrac q2\log\widehat Z_v^{(2)}\right|
                                  \le(1+q/2) E_0 .
$$
Thus changing **only the temporal period** from $n$ to $2n/q$
changes the unshifted pressure per site by at most $C T^2/n$
uniformly in $0\le m\le1$. Changing a spatial period $d$ to
$2d/q$ at the same mass $m$ changes this pressure by at most
$$
 C\left[\frac{\log(2+\beta)+\log(1/v)}d
               +\mathbf1_{\{v>m\}}\frac{T^2}{n}\right].             \tag{4}
$$
For the last term apply thermal masks (5) on both tori.
On the smaller spatial torus the upper threshold for mass
removal is at least $e^{-C_7 nT}$ since its logarithmic
parameter cannot increase. If necessary increase the initial
lower threshold on $n/T$ by a fixed factor. These comparisons
give no uniform bound on a single normalized source merely
by multiplying a pressure difference by the volume.

[Finite checks](check_overlap_mask_descent_dec20.py) include
the two directions of the partition comparison, the original
spin signs, the unequal tests and the factors of two.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
