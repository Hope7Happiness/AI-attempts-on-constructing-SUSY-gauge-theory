# Fourth moments on every reflected interval and the singular values seen at its ends

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Use the thermal adjoint overlap of [the two ends](overlap_terminal_ends_dec20.md)
at **2a3551dab8fedf7b498fdadf14bc790f44def3c8**. Thus
$D=(1+\Gamma\,\mathrm{sign}(H))/2$, $\Gamma$ is chirality,
$H$ the Hermitian Wilson matrix and $D_m=m+(1-m)D$.
Take $N=32\cdot3^i$, $A=N^3$, $V=N^4$, $\beta/\log N$
in a fixed compact positive interval. Use the original
smooth gauge product, periodic gauge links and spatial
spin, antiperiodic time, one positive Majorana weight
$|\det D_m|^{1/2}$ and the normalized full expectation
$\mathbb E_{N,m}$. The estimates below hold uniformly in
$0\le m\le1$ for all sufficiently large $N$.

## 1. A restricted color resolution

Use the [color rows](overlap_color_resolution_dec13.md)
at **bc75f5ff6f69ff7c1dfb01831c4994148741be84**,
[rectangle event (1)](overlap_rectangle_moments_dec13.md)
at **4ae2ffbfb68773161bde2ef23ecf7c3062090826** and
[fourth moment (1)](overlap_resolution_fourth_dec13.md)
at **aaf9072e95881a14d4fcecc373c4a749a0cd5b24**.
Put $u_0=\sqrt{\log\beta/\beta}$ as there. The matrix $F(x)$
at site $x$ has three real rows on copies of color with
$F(x)F(x)^\dagger=1_3$. With $O(x,x')$ the adjoint
transport from a neighbor $x'$ to $x$, we may take
$$
 \mathbb E_{N,m}\|O(x,x')F(x')-F(x)\|_{\rm HS}^4\le C u_0^4
                                  \qquad\text{on each bond}.        \tag{1}
$$
Indeed on the rectangle event the site mean is bounded
by the fourth moment. Off it every row still has norm one
and the failure probability is at most
$\exp(-V\beta^{-1-1/440})$. To get (1) translate the
construction by an independent uniform site, including this
choice in the expectation. Explicitly translate all four
link arrays by the same site, apply the row construction
and translate its site labels back. This permutation
preserves product Haar and the product of face factors.
On spinors the unit translation on the covering lattice,
with the sign $(-1)^l$ for $l$ time wraps on descent, is
unitary. It conjugates each gauge shift to the corresponding
shift of the translated field and commutes with spin.
It therefore conjugates $H$, its sign and $D_m$. Thus
the normalized density is preserved. At a fixed bond the
expectation averaged over translations is the expectation
of the site mean for its direction.
After any gauge change multiply the rows on the left by
the corresponding adjoint rotation. The errors on their
respective bonds keep exactly the same norms.

For a fixed time interval $I$ of length $2\le k\le N$
keep its links and restrict the same rows to it. Reflect
both to the double $II$ using the same rows at mirror sites.
Across identity crossings the error of these rows is zero.
Across reflected internal bonds it is a rotation of the
original error, with reversed bonds allowed. In the
reflected spin frame of [link (1)–(3)](overlap_cut_observation_dec19.md)
the spin rotation and both seam signs commute with the
color maps. Thus (1) holds on the whole double, including
when $I$ meets the original seam. No marginal of the
thermal law has been replaced by the law of a double.

## 2. Singular count on an arbitrary interval

Use the matrices of [singular bands §§1–2](overlap_terminal_bands_dec20.md)
at **f4c187c5f0b53e98f926975ac0f354e361addddb**. Here
$K_I,F_I$ are the diagonal and off-diagonal blocks of the
doubled Wilson sign, $T=\sqrt{1-m}\,T_I$ is its scaled
resolvent row, and
$$
 b=(1+m)\Gamma+(1-m)(K_I+\mathrm i F_I),\qquad
 \mathcal B=\begin{pmatrix}0&b\\ b^\dagger&0\end{pmatrix},
 \qquad \mathcal T=\operatorname{diag}(T,T).
$$
The matrix $F_I=T_I T_I^\dagger$ is distinct from the
color row $F(x)$. We have
$$
 \boxed{\displaystyle
 \mathbb E_{N,m}\#\{|\lambda(\mathcal B)|\le v\}
                 \le C A k(v^4+u_0^4)\qquad(v\ge0).}               \tag{2}
$$
The eigenvalues carry complex multiplicity. This estimate
applies also to the free comparison, with $u_0^4$ omitted.

For the proof use $G=\Gamma_{\rm full} D_{II,m}$ on the
double with full chirality, $G_{\rm f}$ its free version
on every copy. The absolute spectrum of $\mathcal B$
is that of $2G$ by the constant spin change of link §3
and [surface trace §1](overlap_surface_trace_dec20.md).
Extend $F$ diagonally on sites with spin identity. Let
$w^4$ be the sum of fourth powers of the hopping errors
in (1) over all directed bonds of the double divided by
$2Ak$. For any orthogonal projection $P$ of rank $q$
on its physical space,
$$
 \begin{aligned}
 \|P F G_{\rm f}^{-1}\|_{\rm HS}
         &\le C(q A k)^{1/4},\\
 \|P(G F-F G_{\rm f})G_{\rm f}^{-1}\|_{\rm HS}
         &\le C w(q A k)^{1/4}.
 \end{aligned}                                                       \tag{3}
$$
We give the changes to [all ranks §§2–3](overlap_all_rank_inverse_dec13.md)
at **c720f617939ffea9ca4d7cd21dee574395b60ed8**.
On the $N,N,N,2k$ grid the massless free singular value
is at least $c|p|$ for centered four-momentum $p$ by
[free anchor §1](free_anchor.md). The time component
has modulus at least $\pi/(2k)$. Below $t$ the count
of momenta is zero if $t<c'/k$, otherwise it is at most
$C(1+Nt)^3(1+kt)\le C A k t^4$ since $k\le N$.
Each massive singular value dominates the corresponding
massless one. These are precisely the count and contraction
bounds used for a row multiplication in all ranks (2),
with volume $2Ak$. In particular each dyadic band
$t/2<|D_{\rm f}|\le t$ has diagonal of
$G_{\rm f}^{-2}$ on the band bounded by $C t^2$
on every copy, without summing a copy count.

The residual $G F-F G_{\rm f}$ has block from $y$ to $x$
bounded in Hilbert–Schmidt norm by
$$
 C e^{-c\,\mathrm{dist}(x,y)}
 \left(\sum_{z\ {\rm sites}}e^{-c\,\mathrm{dist}(x,z)}
       \sum_{z'\ {\rm neighbors\ of}\ z}
                   \|O(z,z')F(z')-F(z)\|_{\rm HS}^2\right)^{1/2}.
$$
This is the contour and hop proof of
[momentum trace §§2,4](overlap_momentum_trace_dec13.md)
at **9647cc9e9750dce12032b70c09b54101a56be60c** in the
original unreflected spin coordinates of the double.
The contour constants are uniform by the closed Wilson
gap and the nearest-neighbor stencil. More explicitly
the spectrum is in $[-7,-1/\sqrt2]\cup[1/\sqrt2,7]$
by the [Wilson gap (2)–(3)](plaquette_low_mode_count.md).
The boundary of $[1/4,8]+\mathrm i[-1,1]$ stays at
distance at least $1/4$ from the spectrum. Conjugating
the stencil by $e^{a\,\mathrm{dist}(x,\cdot)}$ changes
it by norm at most $8(e^a-1)$ since phases on wrap
bonds have modulus one. Choose $a$ with this change
below $1/8$ and apply the inverse identity to get
resolvent block bounds $8e^{-a\,\mathrm{dist}(x,y)}$
using either sign of $a$. Integrating the resolvent
difference on this contour gives the indicated convolution
with two exponentially decreasing factors and one hopping
error, uniformly on both doubled and shorter rectangles.
The distance is the periodic graph distance, whose
exponential row and column sums are uniformly bounded.
By Cauchy–Schwarz the fourth mean of the parenthesized
square root is at most $Cw^4$. Use the centered displacements
on this grid, each followed by its free signed shift
commuting with $G_{\rm f}^{-1}$. The row multiplication
estimate of all ranks (2) summed over the displacements
gives (3). This also explains why no factor involving
the number of free copies occurs.

With $P$ the spectral projection for $|G|\le v/2$,
$FF^\dagger=1$ gives
$$
 \sqrt q=\|P F\|_{\rm HS}
       \le (v/2)\|P F G_{\rm f}^{-1}\|_{\rm HS}
          +\|P(G F-F G_{\rm f})G_{\rm f}^{-1}\|_{\rm HS}.
$$
Hence $q\le C A k(v^4+w^4)$. Take expectations by (1).
For the free field take the identity map. This proves (2).

## 3. Localizing at the two ends

For $1/k\le v\le1$ we get
$$
 \boxed{\displaystyle
 \mathbb E_{N,m}\|\mathbf1_{[-v,v]}(\mathcal B)\mathcal T\|_{\rm HS}^2
                              \le C A(v^4+u_0^4).}                 \tag{4}
$$
Indeed use the polynomial and the two end intervals of
length $l=\min(k,\lceil C_0/v\rceil)$ in singular bands (3).
If $l=k$ use (2) with
$\|\mathcal T^\dagger z\|^2\le\|z\|\|\mathcal B z\|$
from singular bands (2), and $kv\le C_0+1$.
Otherwise the squared localization error on each end
is at most $C A e^{-2cl}$. To check uniformity,
the depth weight used in that proof changes only two
time shifts, by at most $2(e^a-1)$ in total. Their
reflected crossings join equal depths. The closed gap
then bounds both weighted Wilson inverses at $\mathrm i t$
by $2(1/2+t^2)^{-1/2}$, for small fixed $a$.
The stencil difference across the inner end of the
inclusion acts on its last slice, costing $e^{-a(l-1)}$
after inserting the inverse depth weight. The two
resolvent factors integrate against $dt/\pi$ for the
sign, and the end input has squared row norm $C A$
after integration. Telescoping the polynomial powers
as in singular bands (3) costs at most
$C_2^{n+1}\sqrt A e^{-a l}$ in norm, where the odd
degree parameter $n\le1/v$ and $l=\lceil C_0/v\rceil$.
Taking $a C_0>4\log C_2$ suffices after increasing $C_2$.
The expected cost on the
short interval below $v$ is at most
$C v A l(v^4+u_0^4)$, by (2) on that interval.
On $2^{h-1}v<|\lambda|\le2^h v$ it is at most
$$
        C 2^{-8h} 2^h v A l[(2^h v)^4+u_0^4] .
$$
Summing over the bands and the two end inputs proves
(4), since $l v\le C_0+1$ and $e^{-2cl}\le C v^4$.
The restriction to the shorter interval uses (1) on
its own bonds. Independence of these restrictions is
unnecessary.

## 4. The scales of the thermal slit

Take
$$
   \tau=\sqrt{u_0},\quad d=\lceil\tau^{-5}\rceil,\quad k=d,\qquad
   f_\tau(x)=\frac{x}{x^2+\tau^2}
                  +\frac{\tau^2 x}{(x^2+\tau^2)^2}.
$$
In particular $\tau^4=\log\beta/\beta$ and $1/d\le u_0$.
The [slice argument §§3–4](overlap_cut_observation_dec19.md)
at **10cbb0a4d5c80efa2aa88251fac3fe802d8468e7** applies.
Indeed each spatial slice has positive least adjoint
Laplacian eigenvalue almost surely by its Haar bound,
and the full thermal law is absolutely continuous with
respect to product Haar at every fixed cutoff. The slice
recursion (4)–(5) there uses at most $2d$ powers on
$d$ slices. At positive least eigenvalues it gives
$F_I>0$ by the same propagation of a zero end row,
with no uniform lower bound needed here. Hence $b$
has positive imaginary part for $m<1$ and equals
$2\Gamma$ for $m=1$. On this full-measure set,
$$
 \boxed{\begin{aligned}
 \mathcal T^\dagger[\mathcal B^{-1}-f_\tau(\mathcal B)]\mathcal T
       &=R+S,\\
 \mathbb E_{N,m}[\operatorname{rank}R+\|S\|_1]
       &\le C A\tau^3 .
 \end{aligned}}                                                      \tag{5}
$$
Take the spectral part $|\lambda|\le u_0$ for $R$.
Its rank costs at most $C A d u_0^4\le C A\tau^3$
in expectation. On the remaining slots the exact error is
$\tau^4/[x(x^2+\tau^2)^2]$. For each band $v<|x|\le2v$
starting at $u_0$ and doubling through $2v\le1$, take
(4) at $2v$ and use the trace norm of a product of
two Hilbert–Schmidt factors. The expected trace cost
is at most
$$
             C A v^{-1}\min(1,(\tau/v)^4)(v^4+u_0^4)
                  \le C A\min(v^3,\tau^4/v).
$$
Both geometric sums are bounded by $C A\tau^3$.
Above the last band use $\|\mathcal T\|_{\rm HS}^2\le C A$
and the error $C\tau^4$ there. The free case holds as
well, since the thermal time gap makes $b_{\rm f}$
invertible even at zero mass. No inverse of a mixed
massless pair is taken.

The [exact checks](check_overlap_sewing_bands_dec20.py)
test the reflected rows, rectangular momentum counts,
band estimates and the three scales in (5).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
