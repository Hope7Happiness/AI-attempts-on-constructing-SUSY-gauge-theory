# Local spectral comparison down to the square root of the logarithmic loss

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Statement on the whole torus

Use the [kinetic estimate (1),(7)](overlap_kinetic_comparison_dec13.md)
**417f44a575b99d9b7207110224651a93f045e8c1**
and [axis averages (1)–(2)](overlap_axis_averages_dec13.md)
**8710a43e0ea27d8b589bc6c55be3971415e18e8c** on their common event.
The law is the original thermal adjoint half overlap with
the smooth gauge collar, positive Majorana exponent,
periodic gauge and space spin, antiperiodic time spin.
Let $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a
fixed compact positive interval, $u_0=\sqrt{\log\beta/\beta}$.
Use $A=\mathrm{chir}\,D$ and the full spectral projection
$\Pi_t$ through $t$ of $|A|=|D|$. Subscript $\mathrm f$
means free links with the same seam.

For every centered displacement $z$ on the torus let
$P(x+z,x)$ be adjoint transport on the ordered coordinate
path, times spin identity. Let $\eta(x,z)$ be the seam
sign on the path. For $G_t(z)$ use the scalar free
projection kernel before this sign:

$$
          G_t(z)=\frac1V
          \sum_{\substack{p\ {\rm thermal\ grid}\\|D_{\rm f}(p)|\le t}}
                     e^{\mathrm i p\cdot z}.
$$

For a sufficiently small fixed $t_0$ and all
$u_0\le t\le t_0$, on the common event,

$$
 \boxed{\begin{aligned}
 &\sup_z\frac1V\sum_{x\ {\rm sites}}
 \|\Pi_t(x+z,x)-\eta(x,z)P(x+z,x)G_t(z)\|_1
                          \le C t^4(u_0/t)^{1/3},\\
 &\left|\frac{\operatorname{rank}\Pi_t}{Vt^4}-\frac6{\pi^2}\right|
                \le C\left[(u_0/t)^{1/3}+t^2+\frac1{Nt}\right].
 \end{aligned}}                                                     \tag{1}
$$

The trace norm sums singular values. Both bounds hold
also in expectation, with the supremum and absolute
values inside, for all original sea masses in $[0,1]$,
all homogeneous coefficient laws through $j_{\rm f}(1/2)$
and the original massless terminal top in its own units.
In [the previous local law (1)](overlap_local_spectral_law_dec13.md)
**e027e94043b32e7aaa3c0246715e8f3a5df6ae71**
the lower scale was $q=(\log\beta)/\sqrt\beta$ and the
displacements had length at most $D_*/t$. The free-grid
comparison in (1) is quantitative even for distances of
order $N$.

## 2. Free frequency estimates

By [the exact free symbol §1](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**
the nonnegative scalar $s(p)=|D_{\rm f}(p)|$ is Lipschitz,
positive away from zero and has square $|p|^2/4+O(|p|^4)$
there near zero. Here $|p|$ is Euclidean length. The
analytic expansion of its square gives radial derivative
$1/2+O(|p|^2)$ for $s$ along each ray. In particular
$s(p)\le C|p|$ on the fundamental cube.
By polar integration and enclosing each grid point by
its cube of side $2\pi/N$, the number of momenta with

$$
              |s(p)-t|\le a t,\qquad 0\le a\le1
$$

is at most $C V t^4(a+1/(Nt))$ for $u_0\le t\le t_0$.
The same estimate holds up to $a=2$ on choosing $t_0$
smaller. We also have the count $C V s^4$ through
any $s\ge u_0$, using the total dimension for large $s$.
The previous local law (2) at zero displacement gives

$$
      G_t(0)=t^4/(2\pi^2)+O(t^4[t^2+(Nt)^{-1}]).
$$

For the graph length $|z|_1$ of a centered displacement,

$$
                 |G_t(z)|\le C t^4/(1+t|z|_1).                       \tag{2}
$$

Indeed for $z\ne0$ translate the grid by one step in
an axis with maximal $|z_i|$. The difference of indicators
is supported in a shell of width $C/N$ about $t$ by
the Lipschitz bound. The change of the exponential gives
the factor $|1-e^{2\pi\mathrm i z_i/N}|\ge4|z_i|/N$.
Periodic relabeling preserves the temporal half step.
Combine this estimate with the total count.

## 3. Comparing a free band with its image

Take
$\alpha=u_0/t$, $u=t\sqrt\alpha$ and the contraction $F$
of axis averages with this $u$, $E=1-FF^\dagger$.
Use the same free operator on each copy and put
$B_s=F\Pi_{s,\rm f}F^\dagger$. All traces of $B_s$
are on the original space. Then $0\le B_s\le1$ and

$$
 \operatorname{Tr}B_s=G_s(0)(12V-\operatorname{Tr}E),\qquad
                \operatorname{Tr}E\le C V\alpha .
$$

We prove

$$
                    \|\Pi_t-B_t\|_1\le C V t^4\alpha^{1/3}.          \tag{3}
$$

For $\alpha\ge1/8$ this follows from both counts and
positivity. Otherwise let $\delta=\alpha^{1/3}<1/2$.
For a free unit eigenvector $v$ of $A_{\rm f}$ at a
single momentum with eigenvalue $\lambda$,

$$
           \sum_{y\ {\rm copies}}\|(A-\lambda)F_y v\|^2\le C u^2 .  \tag{4}
$$

This is [localized columns §3](overlap_localized_columns_dec13.md)
**5a98241b16507c1db99ee7a0ab65eb970a013eee**
using the second line of axis averages (1) as its hop
input. Explicitly $A$ is half the sum of chirality and
the sign of the Hermitian Wilson kernel. The fixed
contour for the two bands of that kernel, from the
[resolvent comparison §3](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**,
is independent of $u$. Inserting $F_y$ into the
resolvent identity gives the hop defect between the
two resolvents. The free resolvent maps $v$ to a
same-momentum vector with site norm at most $C/\sqrt V$,
and the left resolvent has bounded operator norm.
The hop sum is $C V u^2$ and the local spin terms
commute with $F_y$. This proves (4).

Sum (4) over free eigenvectors with $|\lambda|\le(1-\delta)t$,
dividing by $(t-|\lambda|)^2$ for their components outside
$\Pi_t$. Grouping by dyadic relative distances $a$ from
$\delta$ to one, the shell bound is $C V t^4 a$ since
$1/(Nt)\le\delta$ eventually. Hence

$$
  \operatorname{Tr}(1-\Pi_t)B_{(1-\delta)t}
       \le C V t^4\alpha/\delta .                                   \tag{5}
$$

For the reverse contribution consider first free frequencies
$(1+\delta)t<|\lambda|\le M t$ with $M=\alpha^{-1/4}$.
Apply (4) to their components in $\Pi_t$ dividing
by $(|\lambda|-t)^2$. Up to $2t$ use the same shell
sum, and on dyadic bands from $2t$ through $Mt$ use
the full free count at the upper endpoint. A band
starting at $s\ge2t$ costs $C V u^2 s^2$.
Consequently

$$
    \operatorname{Tr}\Pi_t(B_{Mt}-B_{(1+\delta)t})
          \le C Vt^4(\alpha/\delta+\alpha M^2).                     \tag{6}
$$

If $M<2$ only the first estimate is needed. In this range
$M\ge 1+\delta$ since $\alpha<1/8$.

## 4. Testing the remaining free frequencies

Let $P$ here be the kinetic subprojection of $\Pi_t$
in kinetic comparison (7). For any site-diagonal positive
$Y$ bounded by a fixed constant with
$\operatorname{Tr}Y\le C V\alpha$, we have

$$
                \operatorname{Tr}\Pi_t Y\le C V t^4\alpha^{1/3}.    \tag{7}
$$

In fact the part on $\Pi_t-P$ costs $C V u_0^4$ by its
rank. Let $Q$ project onto $L$ through $b_1^2 t^2$,
where $b_1=\alpha^{-1/6}$. The diagonal trace of $Q$
at each site is at most $C(b_1t)^4$ by the heat bound in
[the plaquette comparison (1)–(3)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**,
at time $(b_1 t)^{-2}$ with $N^{-2}\le b_1^2t^2$.
Thus $\|Y^{1/2} Q P\|_{\rm HS}^2\le C V(b_1 t)^4\alpha$.
The other part satisfies

$$
 \|Y^{1/2}(1-Q)P\|_{\rm HS}^2\le
       \frac{C\operatorname{Tr}P L P}{b_1^2 t^2}
                   \le C V t^4 b_1^{-2}.
$$

Both estimates have the order in (7). In particular
(7) applies to $E$. It only uses a form estimate on
the retained subspace, without treating its basis as
eigenvectors of $A$.

We claim

$$
      \|(1-\Pi_{Mt,\rm f})F^\dagger\Pi_t\|_{\rm HS}^2
                                  \le C V t^4\alpha^{1/3}.          \tag{8}
$$

If $Mt\ge1$ the left side vanishes. Otherwise take
$R=\lceil C_1/(Mt)\rceil$ for a sufficiently large
fixed $C_1$. Every free momentum with $s(p)>Mt$
has $|p_i|\ge c Mt$ on some axis. The geometric sum
of the first $R$ phases divided by $R$ has modulus
at most $2/(R|1-e^{\mathrm i p_i}|)\le1/2$ there.
Hence the sum over axes of the means of
$|1-e^{\mathrm i j p_i}|^2$ for $1\le j\le R$ is
at least one. By the free Fourier expansion the
left side of (8) is bounded by the corresponding
sum of means of the squared Hilbert–Schmidt norms of

$$
 (T_{i,\rm f}^j-1)F^\dagger\Pi_t
  = F^\dagger(T_i^j-1)\Pi_t+
           (T_{i,\rm f}^jF^\dagger-F^\dagger T_i^j)\Pi_t ,
$$

where both translations include the spin seam.
The first term on $P$ has squared norm at most
$C j^2 t^2 Vt^4$ by (2),(7) of kinetic comparison.
On $\Pi_t-P$ use the norm two and rank $C V u_0^4$.
Since $j t\le C/M$, this suffices.

The parenthesis in the second term has norm at most
two. It is a single translation followed by a block
map into the copies, so its adjoint times itself is
site diagonal. Its trace is at most $C j^2 V u^2$
by telescoping $j$ one-step differences with unitary
left and right translations, using axis averages (1).
Thus this trace costs at most $C V\alpha$ and (7)
applies. This proves (8) without using a supremum bound
on the energy of a single interacting eigenvector.

## 5. Trace norm, spatial kernels and normalization

Write $s_\pm=(1\pm\delta)t$. By (6)–(8) and $1=E+FF^\dagger$,

$$
 \operatorname{rank}\Pi_t\le\operatorname{Tr} B_{s_+}
                             +C V t^4\alpha^{1/3}.
$$

The trace of $B_{s_+}-B_{s_-}$ is at most $C Vt^4\delta$
by the shell bound. For $B=B_{s_-}$ and $\Pi=\Pi_t$,
the diagonal block on $\Pi$ of $\Pi-B$ is nonnegative
and has trace $\operatorname{rank}\Pi-\operatorname{Tr} B+
\operatorname{Tr}(1-\Pi)B$. The other diagonal block
has trace norm $\operatorname{Tr}(1-\Pi)B$.
Either off-diagonal block has trace norm at most
$\sqrt{\operatorname{Tr}B}\sqrt{\operatorname{Tr}(1-\Pi)B}$
by splitting $B$ into two square roots. By (5) this
costs $C Vt^4\sqrt{\alpha/\delta}=C Vt^4\alpha^{1/3}$.
Finally $0\le B_t-B\le B_{s_+}-B$. This proves (3).

At displacement $z$ the sum over $x$ of the block trace
norms of any matrix is at most its trace norm by pairing
with a norming contraction on each block followed by
translation back. Use this on (3) and write

$$
 B_t(x+z,x)=\eta(x,z)G_t(z)
              \sum_{y\ {\rm copies}} F_y(x+z) F_y(x)^\dagger .
$$

The sum differs from $P(x+z,x)$ in site-mean trace norm
by at most $C(u|z|_1+\alpha)$. Indeed the summed squared
error in replacing $F_y(x+z)$ by $P(x+z,x)F_y(x)$,
averaged over $x$, costs $C u^2 |z|_1^2$ by telescoping
along that path as in (8). Apply Cauchy–Schwarz with
the bounded row square sum of the second stack.
The remaining difference is $-P(x+z,x)E(x,x)$.
Multiplication by (2) makes the cost at most
$C t^4(u/t+\alpha)$ uniformly in $z$. The path estimate
compares the same ordered lift even for a tie in the
periodic distance. This proves the first line of (1).
At $z=0$ take the trace and multiply the scalar value
by twelve to obtain the second.

Outside the common rectangle event, both rank and
trace norm of a spectral projection are at most $12V$.
The comparison block has norm at most one. The failure
probabilities in rectangle moments §1 absorb the resulting
errors since $u_0$ is an inverse power of $\beta$ times
a logarithmic factor. This proves the asserted expectations.

In particular the band $t/2<|D|\le t$ contains at least
$c V t^4$ slots on the event for $C_2 u_0\le t\le t_0$
by subtraction, with $C_2$ sufficiently large and
$t_0$ sufficiently small. The hypothesis still excludes
fixed $Nt$ as $N$ increases.

[Exact checks](check_overlap_kinetic_spectrum_dec13.py)
test the thermal Fourier summation, localization and
subspace inequalities and the powers in the error bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
