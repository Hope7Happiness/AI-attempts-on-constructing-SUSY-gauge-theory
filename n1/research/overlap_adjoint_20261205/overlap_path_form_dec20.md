# A relative form bound down to inverse length

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. Multiplication by a bond field

Use the thermal grid and frame of [segment averages (1)–(3)](overlap_path_frames_dec20.md)
at **1fd1a9bc8d348282715b0fa977f5d6e4cfb12765**.
Thus $r$ is the largest power of three through
$\delta\beta/\ell^2$, $0<\delta\le1$, $\ell=1+\log\beta$.
Let $1\le R\le r$. The free massless adjoint half overlap
is denoted by $D_{\rm f}$, with periodic space and antiperiodic
time. Use the positive matrix
$$
                     \Lambda=|D_{\rm f}|+R^{-1}1 .
$$
Its symbol is a scalar times the spin-color identity. It lies
between fixed positive multiples of $|p|+R^{-1}$ by
[the free symbol](free_anchor.md) on the centered momentum
cube. Here $|p|$ is Euclidean length.

In one axis let $Y$ multiply by any fixed linear matrix function
of the framed logarithm $X_e$ on the outgoing bond, with linear
map of norm at most one. Use (3) of segment averages on lengths
through $R$. This also permits the logarithms of one local frame
on a cube of side $R$, extended by zero off its internal bonds.
Indeed a segment of length $h\le R$ meets those bonds in one
segment of length $k\le h$ or none. The bound for the sum
$C(\sqrt{k\ell/\beta}+k\ell^2/\beta)$ is increasing in $k$.

Write $Y_h$ for the multiplication by the forward mean of $h$
successive values along the given axis. Let $S$ be the free unit
shift in that direction, with the original spin sign. Then
$$
 \begin{aligned}
 \|Y_h\|&\le C(\sqrt{\ell/(\beta h)}+\ell^2/\beta),\\
 Y_h-Y_{2h}&=\tfrac12(Y_h-S^hY_h S^{-h}) \qquad (2h\le R).
 \end{aligned}                                                       \tag{1}
$$
Spin signs cancel in conjugation. Let $E_u$ be the Fourier
projection on the dyadic band $u\le |p|+R^{-1}<2u$,
$u=2^j/R$, $j=0,1,\ldots$ until the cube is exhausted. For
$u\ge v$, $\|(S^h-1)E_u\|\le C\min(1,hu)$ and the same bound
holds at $v$. Expand the difference in (1) once on each side.
Telescoping from one to the last dyadic $d\le R$ gives
$$
 \begin{aligned}
 \|E_u Y E_v\|
 &\le \|Y_d\|+
 C\sum_{\substack{h<d\\{\rm dyadic\ lengths}}}
          \min(1,hu)(\sqrt{\ell/(\beta h)}+\ell^2/\beta).
 \end{aligned}
$$
For the constant part of the bound avoid summing at $hu>1$.
Stop the telescope instead at the first dyadic $h\ge1/u$,
or at $d$ if earlier. Below this stop both sums are geometric,
and the last mean is bounded by $C(\sqrt{u\ell/\beta}+\ell^2/\beta)$.
Hence
$$
 \|E_u\Lambda^{-1/2}Y\Lambda^{-1/2}E_v\|
 \le C\left(\sqrt{\frac{\ell}{\beta v}}
                         +\frac{\ell^2}{\beta\sqrt{uv}}\right).
$$
For the other triangle exchange $u,v$ by taking adjoints.
The operator norm is bounded by the Euclidean norm of the
list of block norms by Cauchy–Schwarz. There are at most
$C\ell$ nonempty bands and the sum of their reciprocal scales
is at most $2R$. Thus
$$
 \boxed{\displaystyle
 \|\Lambda^{-1/2}Y\Lambda^{-1/2}\|
           \le C(\ell\sqrt{R/\beta}+\ell^2 R/\beta).}               \tag{2}
$$
The same estimate holds with a free shift on either side.

## 2. The sign contour and the small spectrum

Use the [November sign and half convention, lines 14–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).
Set the fundamental links to $\exp(zX_e)$ with inverse reverse
hops, $|z|\le4$, and let $A(z)=\mathrm{chir}\,D(\exp(zX))$ for
the massless half overlap. At $z=1$ this is the original operator
in the periodic frame on $\mathcal G$ when $R=r$ and the full
frame is used. With zero extension in §1 this is instead a local
comparison operator on the same torus.

The Hermitian Wilson kernel at $z=0$ has absolute spectrum
in $[1,13]$ by [corner frames §4](overlap_corner_frames_dec19.md).
Its perturbation has norm $C\sqrt{\ell/\beta}$ or less by the
one-bond estimate. Linearizing its eight hops gives a sum of
fixed multiples of the multiplications in §1 with free shifts.
Indeed on color the linear variation of adjoint transport is
$z[X_e,\cdot]$ and the reverse has the opposite sign with the
shifted link. The total remainder in operator norm is at most
$C\ell/\beta$ by the exponential series. On the fixed positive
contour of corner frames §4 the free resolvent commutes with
$\Lambda$, and both resolvents are uniformly bounded, by the
Neumann series for the perturbed one. In the resolvent identity
retain only the term with one linear variation between two
free inverses. The remainder has norm at most $C\ell/\beta$
before either weight. Integrating and using
$\|\Lambda^{-1/2}\|^2\le R$ proves on the entire disk
$$
 \boxed{\begin{aligned}
 B(z)&=\Lambda^{-1/2}A(z)\Lambda^{-1/2},\\
 \|B(z)-B(0)\|&\le C(\ell\sqrt{R/\beta}+\ell^2 R/\beta).
 \end{aligned}}                                                      \tag{3}
$$
This is a holomorphic family on an open neighborhood of the disk.
Use henceforth a fixed $\delta$ sufficiently small that the
right side is at most $1/32$. This choice is independent of $N$.

Let $P$ project onto $|D_{\rm f}|\le R^{-1}$ and put $n=\operatorname{rank}P$.
The [thermal count §2](../joint65_20261211/thermal_mass_response_dec12.md)
gives $n\le CV/R^4$. The compression $B_{22}$ to $1-P$ has
least singular value at least $15/32$ since the free value
is at least $1/2$. In particular for every spinor $w$,
$$
 \|\Lambda^{1/2}w\|\le
 C\left(\sqrt R\,\|A(z)w\|+R^{-1/2}\|w\|\right).                    \tag{4}
$$
Indeed apply the high inverse to the high component of
$B(z)\Lambda^{1/2}w=\Lambda^{-1/2}A(z)w$. The low part of
$\Lambda^{1/2}w$ costs at most $\sqrt{2/R}\|w\|$.
The identical proof with $P$ enlarged through height
$\max(1/R,4t)$ gives, for $t\ge0$,
$$
       \#\{j:\sigma_j(A(z))\le t\}\le CV(t+1/R)^4.                 \tag{5}
$$
In fact on the enlarged high subspace, both exterior factors
of $\Lambda^{1/2}B_{22}\Lambda^{1/2}$ have least singular value
at least $\sqrt{\max(1/R,4t)}$. The compression has least
singular value strictly greater than $t$ whenever nonempty,
which suffices by min–max.

## 3. Wilson comparison

On the thermal grid at $z=1$ the same linear and quadratic
hop estimates apply directly to $D_W(m)$ at every real
$|m|\le1/2592$, using $\Lambda_W=|D_W(m;1)|+R^{-1}1$ where
the argument $1$ denotes identity links. The symbol (2) in
thermal count bounds this weight below by a fixed multiple of
$|p|+R^{-1}$. In (1)–(3) only that lower bound and commutation
with shifts are needed for the perturbation. Reduce $\delta$
once to give $1/32$ also here. If $|m|\ge1/R$, the weighted
free operator has least singular value at least $1/2$ on the
entire space. Thus on the full periodic-frame event at $R=r$
$$
             \sigma_{\min}(D_W(m;U))\ge(15/32)|m| .
$$
This bound holds throughout the real interpolation $0\le z\le1$.
The thermal free sign is positive on the mass interval by thermal
count, so the original Wilson Pfaffian divided by
$\operatorname{Pf}(C)$ stays positive **on this event**.
Equation (1) of segment averages is a pure probability lower
bound. The complement and the complete signed Wilson integral
still require separate control.

[Exact checks](check_overlap_path_form_dec20.py) cover sliding means
with spin seams, both adjoint hop orders, dyadic bounds, block
weights and low compression.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
