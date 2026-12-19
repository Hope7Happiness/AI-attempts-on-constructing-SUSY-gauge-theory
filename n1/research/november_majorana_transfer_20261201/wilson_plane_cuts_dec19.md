# Signed Wilson products on all integer periods using large cells

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use [plane cells (1)–(6)](wilson_plane_cells_dec19.md)
on regular tori only. On the **original** torus take every
sufficiently large integer side $N$, the same $\beta,u$,
$\ell^{80}/\beta\le u\le1/\sqrt\beta$ and either sign $m=\pm u$.
Use [plane form (5)–(6)](wilson_plane_form_dec19.md) for the
original site polynomial $q_x$, supported on its lists of
rectangles, independently of every spin choice.

## 1. Product bound with inverse entries

Take $0<\sigma<1/20$, $A\ge\max(10^8,1000/\sigma)$.
Use $J=C\,\mathrm{chir}$ for the original charge $C$,
$H_m=\mathrm{chir}\,D_W^\eta(m)$,
$E_*=|\log(1+m)|$ and the exact mesh of
[line penalty (5)](wilson_line_penalty_dec19.md),
$$
 \begin{gathered}
 B^\eta(t)=J[H_m+\mathrm i(q+t1)],\quad
 b=u/512,\quad M=16,\quad n=\lceil16AM b^{-1}\log\beta\rceil,
 \quad R=2n+8,\quad S=\lceil A\log\beta/E_*\rceil,\quad
 w=\lceil1/u\rceil,\\
                 L=L_a\lceil\beta^{20}/L_a\rceil,\qquad
                 L_0=\lceil\beta^{40}\rceil .
 \end{gathered}                                                       \tag{1}
$$
Here the $A$ in the mesh is the fixed inverse parameter,
distinct from the curvature threshold in plane form.

Allow $P$ a product of $k$ ordinary factors of degree through $R$
and $p$ transport entries of total length $\Lambda$ in the precise
sense of [full cells §1](wilson_full_cells_dec15.md). Keep fixed
columns, link radii, fiber dimensions and endpoints as there.
For $0\le t\le\beta^2$, use the Hermitian dilation polynomial
$Q$ for $(B^\eta(t))^{-1}$ as in line penalty §3, cut it to
$Q_S$ at maximum cyclic distance $S$, and let $D=1-Q_SB^\eta(t)$.
Use these scalar factors $F_i$ and corresponding bounds $b_i$
in the integrated estimate below.

| Factor | Ordinary | Selected |
|---|---|---|
| Entry of $D$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Matrix element of $1_X Q_S1_Y$ | $C u^{-1}e^{-E_*d/40000}$ | $C_\sigma u^{-1}e^{-(1-2\sigma)E_*d}$ |
| Explicit $q_x$ | $\beta^{-30A}$ | |

For the second line use unit or smaller columns on sets of radii
at most $w$, distance $d\le S$, with the endpoint multipliers of
[signed mesh §1](wilson_signed_mesh_dec15.md). For $t>\beta^2$
use $Q_S=(\mathrm i t)^{-1}J^{-1}$,
$D=-(H_m+\mathrm i q)/(\mathrm i t)$ with bounds $1/t,16/t$
and no selection. Each factor may have its own $t,\eta$.
Require a fixed bound on the overlap of selected radius-$4R$
starting cubes and on the multiplicity of explicit $q_x$ per
site. These bounds do not restrict the ordinary inverse entries.
For any fixed $\epsilon>0$ and $h$ ordered deterministic unit
or smaller site rows,
$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\left[P\prod_{i\ \mathrm{additional}} F_i
               \prod_{j=1}^h\lambda(v_j)\right]\right|
   \le e^{\epsilon k+C(p+\Lambda/L)}
                    (C\sqrt\beta)^h\prod_{i\ \mathrm{additional}}(2b_i).}
                                                                    \tag{2}
$$

## 2. Verification of the inverse bounds

For the site shift in (1), plane form (6) is exactly the
inequality used in line penalty (3). The same pairing gives,
at $m=-u$ and $v=\|B^\eta(t)z\|\le1$ for a unit column,
$$
  1-\frac{\sigma}{100}(2u+v)-121v\le\|H_{-1}z\|^2\le1-u+7v .
$$
For $m=u$ use $v\ge u$, and always $v\ge t$ by the imaginary
pairing. Thus the least singular value after division by
$1+t$ is at least $b$, and the norm is at most $M$.
The dilation remainder is at most $2\beta^{-32A}$.

On selection at $x_0$, require $X_I\le2\ell^6$ for every list
attached within radius $3R$ and for **all descendants including
the root** of each top meeting that region. Count each occurrence
once. Take $x_0$ at the start or a fixed point in $X$.
Since $s/R\le C\ell^2/\sqrt\beta$ and $w/R\to0$, all these
tests fit within radius $4R$. In radius $3R$,
$q_x\le C\ell\beta^{-D_0}$ with any fixed $D_0>50A$ by
plane form (5). In radius $R$ the local version of its (6)
omits $121q$. At $m=-u$ use
$$
 H_{-u}^2=uH_{-1}^2+(1-u)H_0^2-u(1-u)1,\qquad
 H_m^2=H_{-1}^2-1+u^2 1+2(1+m)K
$$
in weights $1-u,u$, respectively. Here $K=\operatorname{Re}D_W^\eta(0)$.
At $+u$ replace the first lower bound by $u^2 1$.
This gives $H_m^2\ge(1-\sigma/50)u^2 1+uK$ on that support.

All nearby represented plaquette chords are bounded by
$e=C\ell^3/\sqrt\beta$. For the tilt $(1-\sigma)E_*$
in [local inverse (4)–(8)](wilson_local_decay_dec13.md)
the remaining coefficient on $K$ is at least
$(1-\sigma/2)u-2u^2$ and the scalar in units of $u^2$ is at least
$$
   (1-\sigma/2)(1-\sigma/50)-(1-\sigma)^2-15e\ge\sigma/2
$$
eventually. Also $u(R-2w)/10000\ge
(32\cdot16\cdot512/10000)A\log\beta-C$. Thus the local and global
inverse estimates of line penalty §3 apply here. To verify their
truncation losses use
$$
 C(w^4+(S+1)^4)\le C'\ell^4 u^{-4}\le\beta^5,\qquad R\le\beta^2 .
                                                                    \tag{3}
$$
In fact $R\le C_A\beta\ell$. For an element with set distance
at most $S$, the removed blocks are at distances between $S$
and $S+4w\le2S$, with at most $Cw^4$ terms per row or column.
The spare factors $\exp(E_*S/40000)$ and $\exp(\sigma E_*S)$
absorb (3), using $E_*w\le4$. At distances $S,S+1$ a residual
entry has at most nine stencil blocks of norm at most $16(1+t)$.
Since $A(1/40000-1/50000)>5$ and $\sigma A>5$, the same spare
powers absorb $C(1+\beta^2)/u$ there, and inside use the
untruncated remainder. This gives the first two ordinary bounds
everywhere and the selected ones on the tests above. At
$t>\beta^2$ the bounds follow immediately from (1).

Divide each $F_i$ by $b_i$. For a selected factor its modulus
on the whole torus of link variables is at most $\beta^{2A}$.
Upon a failed selection some $Q_{Y_I}(1)$ in its list is at
least $1/2$. For explicit potentials use
$q_x\le\sum_{I\in\mathcal L_x}Q_{Y_I}(2)$. Consequently every
divided scalar is majorized by
$$
             \prod_{\substack{I\\\mathrm{assigned\ tests}}}
                         (1+\beta^{40A} Q_{Y_I}(h_I)),              \tag{4}
$$
using $h_I=1$ for selection and $2$ for explicit potentials,
and no tests otherwise. Each face is used at most $C\ell$ times
by plane form §2 and the overlap conditions. This includes every
occurrence from complete trees attached to selected regions.

Each divided scalar is a polynomial on at most $C R^4$ actual
links, of degree and supremum bounded by fixed powers of $\beta$.
For the degree, $q_x$ has degree at most $C\beta s\ell$, and
each term of the inverse polynomial uses at most $2n+1$ stencil
entries, each of polynomial degree. The residual adds one.
Set restriction and the finite endpoint sums do not increase
that degree beyond a fixed power. The supremum follows from
the ordinary bounds even after division by selected prices,
and $q_x\le1$. For $t>\beta^2$ cancel $1/t$ first. Ordinary
external factors have the same polynomial bounds by their
fixed local hypotheses. The recorded cubes have radius at
most $C R$ including all tests in (4). These properties suffice
for the whole calculation on cuts.

## 3. Final grid with at most one longer interval per axis

Let $k'$ count the ordinary and divided additional scalars,
and allow $e_0$ extra matrix entries on single links of dimensions
at most a fixed power of $\beta$. Use a uniform translation of a
partition in each direction into $L$-bond intervals with at most
one longer interval of length less than $2L$. All cells are closed
on their boundary sites. For an intact scalar hit by a grid
plane, meaning that its recorded cube touches such a plane,
expand on **all** its links. On one $SU(2)$ link the degree-$d$
polynomials belong to the span of unitary matrix entries of
representations in tensor powers through $d$ of the defining
representation and its conjugate. The dimensions are at most
$d+1$, and the sum of squared dimensions through these spins
is at most $(d+1)^3$. Orthogonality normalizes an entry by
the square root of its dimension. Cauchy–Schwarz for the
coefficients on the product Haar space therefore costs at most
$\exp(C R^4\ell)$ in absolute coefficient sum including the
global supremum. Every term consists of at most $C R^4$
unit-bounded entries on single links. At a hit discard the
majorant slots of that scalar. An unhit scalar with its entire
list lies inside one cell.

Assign the elementary entries to any containing cell. Split
each transport by inserting a basis at successive changes of
cell along the path, choosing a containing cell per bond, using
a common half-open convention for tangential bonds on walls.
One change costs a bounded log factor. A change requires a path
vertex on a wall. The expected number is at most $C\Lambda/L$
by translation, counting repeated steps. The total expected
scalar expansion cost in log is at most $C k'R^5\ell/L$, since
each recorded cube has hit probability at most $C R/L$.
The expected number of active cells is at most
$$
          C(k'+e_0+p+\Lambda/L+k' R^5/L).
$$
The bounds apply after taking a largest term at the cost of
each absolute coefficient sum, independently of the term.

For assigned factors and rows use the slab calculation of
[full cells §2](wilson_full_cells_dec15.md).
In an axis the trace exponent for length $d$ is $N/d$.
Round down to $n_d=2\lfloor N/(2d)\rfloor$ in the Schatten
bound. The terminal torus of all ordinary lengths has side
$N'=L n_L$ and outer power $1/n_L^4$. This is a regular torus
for plane cells, with the same $\beta,u$ in a slightly enlarged
coupling range. Apply (2) there to the repeated word with
$a=40A,D=100$. The scalar on a closed cell may contain all
assigned factors and their reflected orientations. A long
interval has total weight at most $C L/N$ in any axis.
For terminal arrays involving one, use the absolute unnormalized
bound $\exp(C V\ell^2)$ by the at most $C V\ell$ slots, the
unit upper bound on the gauge weight and the minor bound
$9^{6V}$. Each row repeated $n_d$ times is counted with weight
$1/n_d$ so its total contribution remains one, and the spin
basis factors cost at most $12^{2h}$. The signed log partition
cost for the ordinary arrays and original denominator is
$C N^3L\ell$ by the same surface comparison as in full cells §2.
Thus the grid costs in log, besides $h\log(C\sqrt\beta)$,
are at most
$$
 C(k'+e_0)\beta^{-100}+C k'R^5\ell/L+
                  C(p+\Lambda/L)+C N^3 L\ell^2 .                    \tag{5}
$$
One may average the log bound over translations because every
translation bounds the very same integral.

## 4. Removing the last surface cost

Before §3 take $\lceil N/L_0\rceil$ independent preliminary
folds per axis with uniformly translated opposite mirrors,
as in [line cuts §7](wilson_line_cuts_dec19.md).
Here we record all scale changes. The first plane is at a
bond midpoint, the other at a site for odd $N$. On a hit
use the full expansion of §3. At a bisected link use the
unitary basis on its two halves. Integrate with the common
auxiliary Haar variable of [nested cuts §2](wilson_nested_cuts_dec13.md)
and bound by the supremum after rejoining. Each old elementary
entry gives at most one entry for fixed auxiliary value per
retained copy. Its log cost on a hit is $C\ell$. All stages use
the true links and weights. For an uncut scalar its assigned
rectangles remain strictly inside its retained half. Under a
reflection copy the entire scalar and its list or discard them.
The interiors are disjoint, so the face multiplicity in (4)
remains bounded by the very same $C\ell$. No list is needed for
new elementary entries.

Take the fair choice of retained side after the coherent
reflection inequality with maximum over expanded terms. A hit
on an intact scalar has conditional probability at most $CR/N$,
one on an elementary entry at most $2/N$. Conditional on no hit
the mean count of copies is one. Iterating gives mean elementary
count at most $C k' R^5/L_0$ and mean log cost at most
$C k'R^5\ell/L_0$, including later hits on elementary entries.
For transports the extra mean fragment count and mean log
cost are at most $C\Lambda/L_0$, with nonincreasing mean length.
Rows have unchanged mean count and total basis cost at most
$C h$ in mean log by the coherent gluing in line cuts §7.

An empty word in the reflected estimate costs one in $Z_4$
units. Apply (5) only to nonempty words. By the
[image-arc bound (6)–(7)](wilson_random_reflections_dec12.md)
the probability of a nonempty word is at most
$$
           C(k'+h+p+\Lambda/L_0)L_0^4/N^4 .
$$
All elementary entries over a scalar belong to its original
recorded footprint, of diameter less than $L_0$. Cover paths by
successive portions of length $L_0$. Each coordinate image has
mean length at most $8+32 L_0$ and uniform translation, with
independent choices of reflections across coordinates. Hence
the averaged last cost in (5) is at most
$$
        C(k'+h+p+\Lambda/L)L L_0^4\ell^2/N .
$$
It tends to zero per indicated occurrence since $\log N$ is
bounded below by a positive multiple of $\beta$. Also
$R^5\ell/L\le C_A\beta^{-15}\ell^6\to0$ and $L\le L_0$.
This proves a log cost of at most $\min(\epsilon,\log 2)$
per ordinary or divided additional scalar, besides the row and
transport costs of (2). Restore the prices $b_i$. A zero factor
of a geometric mean gives the bound directly, so no logarithm
of a vanishing integral is needed.

[Exact checks](check_wilson_plane_cells_dec19.py) cover the ordered
four-piece split, signed counterexample, sector sum, translated
walls, row counts, mirror multiplicities and inverse powers.
Run `python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_cells_dec19.py`.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
