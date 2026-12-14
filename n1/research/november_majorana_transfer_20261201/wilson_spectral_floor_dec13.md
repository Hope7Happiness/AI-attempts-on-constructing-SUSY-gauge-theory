# A lower Wilson spectral count and the fourth-order normalization threshold

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D06 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. Both sides at and above the geometric scale

Use [clipped normalization §§1–4](wilson_clipped_normalization_dec13.md)
**3370f391f933d85249495974441cb82ff0a385e3**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval, $-c g^2<m\le1/2592$
with $0<c<c'<2G_0+4I_W$ fixed and $d=(c'-c)g^2$.
Keep periodic gauge links and any of the sixteen
spin signs $\eta$, the full Wilson matrix
$D=D_W^\eta(m)$, negative exponent, charge divisor,
vacuum $P_m$ and its original signed integral
$Z_m$ against $d\mu_{\rm g}=e^{-S_W/g^2}dU$ with
Haar probability. Put
$q=(\log\beta)/\sqrt\beta$ and $h=|m|+q$.

On the empty bad event $G$ of that source
intersected with the geometric event $\mathcal A$
specified below, the singular values $s_i$ counted
once per Majorana pair obey, for all large $N$,

$$
 \boxed{\displaystyle
    c_1 V t^4\le \#\{i:s_i\le C_1 t\}\le C_2 V t^4
                      \qquad (h\le t\le 1/512) .}                    \tag{1}
$$

The constants $c_1,C_1,C_2$ are positive and fixed.
The signed integral on this intersection divided by
$Z_m$ tends to one uniformly. All other configurations
are retained below.

Keep precisely the rational subtraction
$G^{[K]}_{u,\ell}$ of Renko6626 and native ChatGPT
Astra in [R176 §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4f2905c5e93940df2e8d74f299713e95af7d1d8f/n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md)
**a52295f277b8d37f842e59d9fc41aa47a681889d**,
with $\ell\ge1,K\ge0$ fixed integers and $p=\ell(K+1)$.
For $0<u\le d/4$ set

$$
  L_p(h)=\begin{cases}1 &p=1,\\
               1+\log(1/h)&p=2,\\
               h^{4-2p}&p>2 .
             \end{cases}
$$

We obtain

$$
 \boxed{\begin{aligned}
   \log\frac{\int G^{[K]}_{u,\ell}d\mu_{\rm g}}{Z_m}
         &\ge c_{\ell,K} V u^{2p} L_p(h)
                          &&\text{throughout the mass interval},\\
   \log\frac{\int G^{[K]}_{u,\ell}d\mu_{\rm g}}{Z_m}
         &\le C_{\ell,K} V u^{2p} L_p(h)
                          &&\text{if }m\ge q .
 \end{aligned}}                                                       \tag{2}
$$

In particular, for $p=4$ and
$c_0N^{-1/2}\le u\le C_0N^{-1/2}$ at fixed
$0<c_0\le C_0$, the ratio diverges along **every**
sequence $m\to0$ in the strict interval. If
$\liminf m>0$ it remains bounded and separated
from one. At $|m|\le q$ the lower bound on its
logarithm is $c\beta^2/(\log\beta)^4$. This tests
the threshold left by the first retained Taylor term
at fixed lattice frequency.

## 2. The common event for all signs

Use the event of [geometric transport (1), §§1–2](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**
with a sufficiently large fixed exponent parameter.
Call this event $\mathcal A$. It supplies the
translation bounds on rectangles, the averaged
transports and the count $C V(s^4+q^4)$ through
singular threshold $s$ in the thermal theory.
Any change of spin signs changes the matrix by
rank at most $C N^3$ supported at the seams.
Intersect a small-singular subspace with the
kernel of this difference and apply the variational
principle. The same upper count follows for all
signs since $N^3\le V q^4$ eventually. This proves
the upper bound in (1).

On $G$, for the thermal signs,
$\int_{G\setminus\mathcal A}P_m d\mu_{\rm g}/Z_m
\le C e^{-c_2 V q^2}$ by
[diffuse sources §3](wilson_diffuse_sources_dec13.md)
**3ad8274b4ac47574d13d6dd2ed699f9055a93571**.
To transfer the estimate, interpolate the seam
phases along unit circles between two sign choices.
The operator inverse has norm at most $2/d$
throughout on $G$ by
[residual inverse (1)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
or accretivity above its endpoint. Each angular
derivative has rank at most $C N^3$ and bounded
operator norm. Thus the variation of the logarithm
of the **modulus of the determinant** is at most
$C N^3\beta$ by integrating the real trace derivative.
Only at the two real endpoints take square roots
using $P_m>0$ there. The ratio of either vacuum
on $G$ to the other is at most $e^{C N^3\beta}$.

By [defect cost (1)–(2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**
the difference of $Z_m$ from the integral on
$G$ is at most $V e^{-\kappa/g^4}$ times that
integral at each sign. Since $N^3\beta/(Vq^2)\to0$,
we obtain uniformly in the signs

$$
       \frac1{Z_m}\int_{G\setminus\mathcal A}
                  P_m d\mu_{\rm g}\le C e^{-c_3 V q^2}.              \tag{3}
$$

For $m\ge q$ the same estimate holds for the
whole complement of $\mathcal A$. Indeed all
seam phases then have inverse bounded by $1/m$
on every field, and the thermal positive-sea
bound on the entire complement is
[inverse moments §2](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**.

## 3. Disjoint test fields

Fix a field in $\mathcal A$. For $h\le t\le1/512$
take $R=\lfloor1/(16t)\rfloor\ge32$. Let $Q_y(x)$
be the geometric transport average from $y$ to
$x$, $U(x,y)$ the single ordered transport and
$b_y(x)$ the maximum of the eight norms of
$U(x,x')Q_y(x')-Q_y(x)$ for neighbors $x'$,
with the color hops only. For fixed displacement
$z=x-y$ of graph radius $r=1+\operatorname{dist}(x,y)
\le 4R+3$ the following estimates hold uniformly:

$$
 \begin{aligned}
 \frac1V\sum_{y\ {\rm sites}}
      \|Q_y(y+z)-U(y+z,y)\|_{\rm HS}^2&\le C/(\log\beta)^2,\\
 \frac1V\sum_{y\ {\rm sites}} b_y(y+z)^2&\le C q^2 .
 \end{aligned}                                                       \tag{4}
$$

Indeed $r\le1/q$ eventually. The path removal
estimate immediately before geometric transport
(6), with final width $r$, gives a root mean
square at most $C(r+r^2 q)/\sqrt\beta$. Apply
Jensen to the path average. The second line
uses its (5) at threshold one, adding the
uniform and averaged parts. These are averages
over translates on the same fixed field.

Fix a unit spin-color vector $e$. With $|z|_\infty$
the maximum absolute coordinate of the centered
displacement, put
$\chi_R(z)=(1-|z|_\infty/R)_+$, the positive part.
Take the following lattice test fields:

$$
          \psi_y(x)=R^{-2}\chi_R(x-y)Q_y(x)e .
$$

Here color transports act trivially on spin.
Their ordered counterparts with $U$ have squared
norm at least a fixed $c_4>0$ by the inner cube
$|z|_\infty\le R/2$ and at most a fixed constant.
By the first line of (4) the mean square norm
of the difference over $y$ is at most
$C/(\log\beta)^2$. Thus all but a vanishing
fraction satisfy $\|\psi_y\|^2\ge c_4/4$.

Discard centers within $R+2$ of any seam,
a fraction at most $C R/N$. For the remaining
centers the stencil is the ordinary one everywhere
on the support and its neighbors. A central mass
term acts as $m\psi_y$. For every hop subtract
the local field before applying its spin
projection, using that the sum of the eight
Wilson hopping projections is $4$ times the
identity. The hop difference has length at most
$R^{-2}(1/R+b_y(x))$ on $|x-y|_\infty\le R+1$
and vanishes outside. Thus (4), now summing the
displacements needed by this bound, gives

$$
 \frac1V\sum_{y\ {\rm retained\ centers}}
                 \|D\psi_y\|^2
      \le C(m^2+R^{-2}+q^2)\le C' t^2 .
$$

For the last displacement shell one can take
$|z|_\infty\le R$ since the cutoff vanishes at
$R$ and the stencil moves one step. This keeps
$r\le4R+3$ in (4).

By Markov at a sufficiently large fixed multiple
of $t^2$, at least $V/2$ centers have both norm
bounds for large $N$. Greedily choose centers
and remove after each choice those within
maximum-coordinate distance $2R+3$, costing at
most $C R^4$ centers each. This gives at least
$c V/R^4$ vectors with mutually disjoint supports,
also disjoint after applying $D$. Every vector
in their span thus has image length at most a
fixed $C_1 t$ times its own. The variational
principle and division by two for Majorana pairs
prove (1). All estimates were uniform on the
same geometric event.

## 4. Integrating the two spectral bounds

On $G$ all $s_i\ge d/2$, so $M_u=P_m$ in the
notation of clipped normalization. Its §4 gives

$$
 c_{\ell,K}u^{2p}\sum_{i\ {\rm pairs}}s_i^{-2p}
 \le \log(G^{[K]}_{u,\ell}/M_u)
 \le C_{\ell,K}u^{2p}\sum_{i\ {\rm pairs}}s_i^{-2p}.
$$

On $G\cap\mathcal A$ the sum is bounded below by
$c V L_p(h)$. For $p=1$ use $s_i\le13$, and
for $p>2$ use (1) at $t=h$. For $p=2$ the same
upper stencil bound gives $c V$ and the identity

$$
 \sum_{i\ {\rm pairs}}s_i^{-4}
    =4\int_0^\infty s^{-5}\#\{i:s_i\le s\}\,ds
$$

on $C_1 h\le s\le C_1/512$ gives the additional
lower bound $c V\log[1/(512h)]$. Together these
give the stated logarithmic factor, with fixed
constants. Denote the resulting lower bound
on the log excess by $a=c_{\ell,K} V u^{2p}L_p(h)$.
On the full space $G^{[K]}_{u,\ell}\ge M_u\ge P_m$,
and by (3) the mass of $G\cap\mathcal A$ in original
partition units is at least $1/2$ eventually.
The ratio is at least
$1+(e^a-1)/2\ge e^{a/2}$, proving the first line
of (2) after changing the constant.

For $m\ge q$, $s_i\ge m$ on every field, and
$P_m=M_u>0$ everywhere. On $\mathcal A$ use the
upper count $C V s^4$ for $s\ge m$, proved in
§2 independently of $G$. Summing dyadic bands
from $m$ through $13$ gives
$\sum_{i\ {\rm pairs}}s_i^{-2p}\le C V L_p(h)$
since $m\le h\le2m$. On the remaining fields
the log excess is at most
$X=C V (u/m)^{2p}$. Uniformly at $u\le d/4$,
$X/(V q^2)\to0$ since
$(d/q)^2/q^2\le C/(\log\beta)^4$.
Thus the integrated excess there divided by
$Z_m$ costs at most

$$
        C e^{-c_3 V q^2}(e^X-1)
        \le C e^{-c_3 V q^2/2} V u^{2p}q^{-2p}
        \le C' V u^{2p}.
$$

Add this to the exponential upper bound on the
main event and take the logarithm, using
$L_p(h)\ge1$. This proves (2) even for arbitrarily
small positive $u$.

At $p=4$ substitute the prescribed bounds on $u$
in (2) and use $V=N^4$. The lower log bound is
$c h^{-4}$ and the upper one for $m\ge q$ is
$C h^{-4}$. In particular boundedness along a
sequence in the stated interval is equivalent to
$\liminf m>0$. This statement concerns the
smoother. The sharp ratio still converges to
one by clipped normalization (1).

[Exact checks](check_wilson_spectral_floor_dec13.py)
test the cube cutoff, disjoint stencil images,
packing counts and shell powers. The test fields
are used only for the variational bound.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
