# Comparing overlap spectral projections by localized free columns

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

## 1. Two directions of comparison

Keep the full thermal adjoint half overlap $D$, smooth collar
and positive Majorana exponent of [ordered inverse §§1–3](overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**.
Let $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed
compact positive interval, $q=(\log\beta)/\sqrt\beta$,
$T=\sqrt\beta$. Gauge and spatial spin fields are periodic,
spin time antiperiodic. Use $A=\mathrm{chir}\,D$ at zero mass,
and $A_{\rm f}$ at free links with the same seam. Thus
$|A|=|D|$ and only the free inverse $G_{\rm f}=A_{\rm f}^{-1}$
is assumed to exist. Write $\Pi_t$ and $\Pi_{t,\rm f}$ for
the spectral projections of $|A|$ and $|A_{\rm f}|$
through $t$, respectively.

Use the common event in [geometric transport §§1–3](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**,
with pure failure probability at most $e^{-B V q^2}$
for fixed $B\ge 1$. Throughout $q\le t\le t_0$ for a small
fixed $t_0>0$. Choose an inverse localization length
$q\le u\le t$. We construct a contraction $F$ from a direct
sum of translated copies of the free space to the original
field space. A free operator after $F$ or before $F^\dagger$
acts identically on each copy. In particular
$\operatorname{Tr}(F\Pi_{t,\rm f} F^\dagger)$ uses the
actual $12V$ output coordinates. The comparison uses no
new fermion integration.

Write $E=1-FF^\dagger$. For $0<\delta\le1/2$ we prove

$$
 \boxed{\begin{aligned}
 \operatorname{Tr}E &\le C V(q/u)^2,\\
 \operatorname{Tr}\Pi_t E&\le C Vt^4(q/u),\\
 \|(1-\Pi_t)F\Pi_{(1-\delta)t,\rm f}\|_{\rm HS}^2
       &\le C Vt^4\delta^{-2}(u/t)^2,\\
 \|\Pi_t F(1-\Pi_{(1+\delta)t,\rm f})\|_{\rm HS}^2
       &\le C Vt^4\delta^{-2}(u/t)^2[1+\log(t/u)] .
 \end{aligned}}                                                     \tag{1}
$$

All constants may depend on $B$. In particular the interacting
projection includes exact zero modes. The last line controls
all high free frequencies without applying any inverse to an
interacting null vector.

## 2. Localization and lost norm

For each site $y$ take the geometric average $Q_y(x)$ of
adjoint paths there, including $Q_y(y)=1$. Let
$\chi$ be a fixed smooth function on Euclidean four-space
equal to one on the unit ball, zero outside the radius-two
ball, between zero and one. Put $\ell=1/(8u)$ and use centered
periodic differences in

$$
 f_y(x)=
 \frac{\chi((x-y)/\ell)}
      {(\sum_{z\ {\rm sites}}\chi((x-z)/\ell)^2)^{1/2}},
 \qquad F_y(x)= f_y(x)Q_y(x),\qquad
 F(v)=\sum_{y\ {\rm copies}} F_y v_y .
$$

Here $v_y$ is the vector on copy $y$, and $F_y$ acts by
multiplication, with identity on spin. The denominator is
independent of $x$ and between positive multiples of $\ell^2$.
We have $\sum_{y\ {\rm sites}} f_y(x)^2=1$,
$\|F_y(x)\|\le C u^2$ and
$|f_y(x)-f_y(x')|\le C u^3 d(x,x')$ for periodic graph
distance $d$. At most $C u^{-4}$ terms are supported at
any site. Thus $0\le FF^\dagger\le1$, diagonal in sites.

At fixed displacement $x-y$ with $r=1+d(x,y)\le 1+4\ell$,
the path comparison **before** the trace in geometric §2
bounds the mean squared distance of a sampled path from
the ordered direct path, averaged also over translations,
by $C(Wr/\beta+W^2 r^2 q^2/\beta)$ with $W=\min(r,1/q)$.
Indeed deleting the active intermediate vertices one at
a time costs a bounded number of rectangles of sides
$Cw_i,Cr$ per vertex. Conditional on their offsets,
geometric (3) bounds the root mean square of each chord
by $C(\sqrt{w_i r/\beta}+ w_i r q/\sqrt\beta)$, and the
sums of $\sqrt{w_i}$ and $w_i$ are at most $C\sqrt W$
and $CW$. This also bounds the mean squared deviation
from the path average, which minimizes squared distance.
For the real orthogonal transport that variance in color
is exactly $3-\operatorname{tr}Q_y(x) Q_y(x)^\dagger$.
As $r\le 1+1/(2u)$, the bound is at most $C(q/u)^2$.
Sum with $f_y(x)^2$ and spin multiplicity four. This
proves the first line of (1).

Use the massless matrices $K(x,z)=Q_z(x)\chi_z^{\rm long}(x)
G_{\rm f}(x,z)$ and $L=AK-1$ from geometric §3 with cutoff
radii $T,2T$. That proof gives

$$
 \operatorname{rank}\Pi_t\le C Vt^4,\qquad
 \|L^\dagger\Pi_t\|_{\rm HS}\le C\sqrt V\, q t,\qquad
                 \|G_{\rm f}(x,z)\|\le C(1+d(x,z))^{-3}.            \tag{2}
$$

In the middle bound use geometric (8) with parameter
$\min(4,C't)$ large enough for this rank.
Now $\Pi_t=K^\dagger A\Pi_t-L^\dagger\Pi_t$.
For $R>0$ split $K$ at $1+d(x,z)=R$ with the short
part below $R$. Its norm is at most $CR$ by both block
sums. Every column of the long part has squared norm
at most $C/R^2$ by (2), valid also at $R<1$.
Since $E$ is site diagonal the squared Hilbert–Schmidt
norm of the long part times $E^{1/2}$ on the right
is at most $C\operatorname{Tr}E/R^2$, by the fixed
block size. Using $\|A\Pi_t\|\le t$ yields

$$
 \|E^{1/2}\Pi_t\|_{\rm HS}
  \le C\sqrt V t^2\left[t R+\frac{q/u}{t R}+\frac qt\right].
$$

Take $tR=\sqrt{q/u}$. Squaring proves the second line of (1).

## 3. Testing low free frequencies

For neighboring $x,x'$ let $O(x,x')$ be the adjoint
rotation transporting from $x'$ to $x$. The spin seam
stays in the free operator. By geometric (5) at threshold
one and the bounds on $f_y$,

$$
 \sum_{\substack{y,x\ {\rm sites}\\ x'\ {\rm neighbor\ of}\ x}}
       \|O(x,x')F_y(x')-F_y(x)\|_{\rm HS}^2
                        \le C V(q^2+u^2)\le C V u^2 .              \tag{3}
$$

Indeed the hop error of $Q_y$ at each supported displacement
has mean square at most $C(q^2+r^2q^2/\beta)\le Cq^2$.
The weight squared is at most $C u^4$. The squared difference
of the scalar weights costs $C u^6$ on each of at most
$C u^{-4}$ displacements per direction.

Take a normalized free eigenvector at a single momentum
in $\Pi_{(1-\delta)t,\rm f}$, with eigenvalue $\lambda$
of $A_{\rm f}$. Its pointwise norm is $1/\sqrt V$.
For such a vector $v$,

$$
 \sum_{y\ {\rm copies}}\|(A-\lambda)F_y v\|^2\le C u^2 .           \tag{4}
$$

To see this, let $H$ be the Hermitian Wilson kernel entering
$A=(\mathrm{chir}+\operatorname{sgn}H)/2$ and use its
[uniform contour estimate §3](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**.
For resolvents $R=(\zeta-H)^{-1}$ and $R_{\rm f}$
on the fixed contour, their difference with $F_y$ inserted
is $R(HF_y-F_yH_{\rm f})R_{\rm f}$. The middle kernel is
the hop defect in (3) times bounded spin factors, the
diagonal terms cancel, $R$ has bounded norm and
$R_{\rm f}v$ is a single momentum of pointwise norm
at most $C/\sqrt V$. Sum (3), using the bounded number
of hops and the fixed contour length. Chirality commutes
with $F_y$. This proves (4) without a pointwise bound
on the interacting eigenvectors.

The distance from $\lambda$ to the spectrum on $1-\Pi_t$
is at least $\delta t$. Sum (4) over a free plane-wave
eigenbasis in the interval, at most $C V t^4$ vectors
by the free symbol and the shifted grid count of
[variational counts §4](overlap_variational_counts_dec13.md)
**1af1e364563d6ac58782112b98aec6d471d609f7**.
This proves the third line of (1).

## 4. Testing low interacting frequencies

For the reverse direction consider $K F-FG_{\rm f}$
with free inverse on each copy. Its block from $z$ on
copy $y$ to $x$ is the spin kernel $G_{\rm f}(x,z)$
times the color matrix

$$
    \chi_z^{\rm long}(x)Q_z(x)F_y(z)-F_y(x).                        \tag{5}
$$

At fixed displacement $x-z$ with $r=1+d(x,z)$ the mean
over $z$ of the sum over $y$ of squared norms in (5) is
at most $C\min(1,u^2 r^2)$. The constant bound holds
pointwise in $z$ by the two normalized sums of squares
and contraction. For $r\le1/u$ the long cutoff is one.
Along a shortest coordinate path from $z$ to $x$,
telescoping (3) bounds the cost of replacing $F_y(x)$
by direct transport of $F_y(z)$ by $C u^2 r^2$ after
squaring and summing in the indicated average. Every
step is a translate as $z$ varies. Also $Q_z(z)=1$,
so telescoping its hop errors along that path with
base $z$ costs $Cq^2 r^2$ in mean square by geometric
(5) at fixed displacements through $1/u$. Multiplication
by $F_y(z)$ and summing in $y$ preserves this bound
since $\sum_{y\ {\rm copies}}\|F_y(z)\|^2\le1$. This
proves the assertion.

Set $R=u/t^2$. On $r<R$ the norm of $KF-FG_{\rm f}$
restricted to these blocks is at most $C R$. Indeed
each block from the **whole stack** at $z$ to $x$ has
operator norm at most $C r^{-3}$ by the pointwise
square sum just proved. Sum the scalar kernel by rows
and columns. On $r\ge R$ the squared Hilbert–Schmidt
norm is at most

$$
 C V\sum_{\substack{h\ge\max(1,R/2)\\{\rm dyadic\ radii}}}
                   h^{-2}\min(1,u^2 h^2)
        \le C V u^2[1+\log(t/u)] .                                 \tag{6}
$$

Use (2) and $C h^4$ displacements per shell. There are
at most $C[1+\log(t/u)]$ shells through $1/u$ since
$1/(Ru)=(t/u)^2$. With (2) this gives

$$
 \|(KF-FG_{\rm f})^\dagger A\Pi_t\|_{\rm HS}
     \le C\sqrt V\left[R t^3+t u\sqrt{1+\log(t/u)}\right].
$$

For a unit eigenvector $v$ of $A$ in $\Pi_t$ with
eigenvalue $\lambda$ the exact identity is

$$
 (1-\lambda G_{\rm f})F^\dagger v
       =(KF-FG_{\rm f})^\dagger A v-F^\dagger L^\dagger v .
$$

On each free frequency with absolute eigenvalue
greater than $(1+\delta)t$, the left multiplier has
modulus at least $\delta/(1+\delta)$, including at
$\lambda=0$. Sum the squared norms over the interacting
eigenbasis through $t$, using (2) and $R t^3=t u$.
This proves the last line of (1). A direct estimate of
the hop defect on a general interacting eigenvector
would have lacked the uniform plane-wave normalization.

[Exact checks](check_overlap_localized_columns_dec13.py)
test the rectangular identities, lost norm, cutoff
balances and shell counts.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
