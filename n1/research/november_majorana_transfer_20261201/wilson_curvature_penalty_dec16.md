# A sparse Wilson shift from the compressed curvature

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Scales and target

Keep [the signed products (1)–(4)](wilson_curvature_products_dec16.md)
**be703b1e86630894579f864860e28ca66d066f99**
at **59d34f4f06c4acc6d824b9d87139602e0e1962e4**,
with the original signed Wilson–Majorana integral
$I^\eta$, negative exponent, charge divisor and
periodic gauge links on every sufficiently large
integer side $N$, $V=N^4$. Take all sixteen real
spin seams, $Z_4$ all antiperiodic, $\beta=4/g^2$
with $\beta/\log N$ in a compact positive interval,
$\ell=1+\log\beta$, and $H$ the largest power of
two at most $\beta^{1/12}$. For either mass sign
take $u=|m|>0$ with $\beta u^2\le C_*$,
$0<\sigma<1/20$ and $A\ge\max(10^8,1000/\sigma)$.
Use [the inverse mesh §1](wilson_signed_mesh_dec15.md)
**c6c5ce14092f01d00033f3553f538102f446d31a**
with

$$
 \begin{aligned}
 &E_*=|\log(1+m)|,\quad b=u/512,\quad M=16,\\
 &n=\lceil16 A M b^{-1}\log\beta\rceil,\quad R=2n+8,\quad
       S=\lceil A\log\beta/E_*\rceil,\quad w=\lceil1/u\rceil .
 \end{aligned}
$$

Assume the following for a power $s$ of two and
an integer $L$ in bonds,

$$
 \begin{aligned}
 &s\le\beta^{1/32},\qquad
  \frac{\beta u^2}{\ell}\min(s^4,H)\to\infty,\\
 &H\mid L,\qquad R s^4\ell^5\le L,\qquad
                            L^4=o(\beta^{441/220}).
 \end{aligned}                                                       \tag{1}
$$

Thus $s\to\infty$, $32s\mid H$ eventually, and
$L\ge8\lceil u^{-1/2}\rceil$. We prove the same
signed estimate as [the sparse penalty (7)](wilson_sparse_penalty_dec15.md)
**eed16f661b8650a2cd661968ba8d7b10f1b909d4**
with these parameters. The difficulty is that the
average of the **absolute** represented face chords
need no longer be small relative to $u$. We use
the signed average in the Wilson square on each
typical small box.

## 2. Rectangle tests and individual faces

Partition each periodic axis into $s$ through $2s$
consecutive sites by adding the remainder to the
last interval. For a product box $B$ write $x(B)$
for its initial corner and $Q$ for $B$ enlarged
by six sites on both ends in all four directions.
Use $v_Q$ sites and internal face energy $E_Q$,
with $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$.
Each $Q$ fits inside the listed cube of radius
$3s$ at $x(B)$ eventually. Each site is in at
most $b_0=7^4$ such cubes by the minimum spacing.

Use [the compression of local moments §1](wilson_curvature_moments_dec16.md)
**ec5eb99a596247421947407c622f763b7bdd33bd**.
In the Wilson remainder $\mathcal K$ assign all
path terms with output in $B$ to $Q$, then take
the Hermitian part. Every path and both ends of
each form term are contained in $Q$. This allocation
includes terms crossing a box boundary. Its sum is
exactly $\mathcal K$ since that matrix is Hermitian.
Use the increasing-coordinate tree in $Q$ for the
constant-column compression $\overline{\mathcal K}_Q$,
with the flat spin seam removed there. The squared
Hilbert–Schmidt norm is a real polynomial in the
links, independent of seam. Tree matrices use paths
of length at most $C s$, the adjoint representation
has real degree two, and an inverse fundamental
link uses quaternion conjugation. Thus the degree
is at most $C s$. Each original pair of axes costs
at most five times a chord of size at most two,
by the translation maps of the paths, also on
the selected outputs. Hence the compressed operator
has norm at most $60$, with squared Hilbert–Schmidt
norm at most $12\cdot60^2$.

Let $a=40A$, $D_{\rm cut}=100(a+100)$,
$\lambda=\sigma/(2000 b_0)$. Choose $A_0$ as in
local moments for the fixed list multiplicities,
and $T$ sufficiently large as in §3. For each
statistic $Y$ take a deterministic bound $B_Y$
and threshold parameter $l_Y$ from this table.

| Statistic $Y$ | $B_Y$ | $l_Y$ |
|---|---|---|
| $E_f$ | $2$ | $T\ell$ |
| $E_Q$ | $12v_Q$ | $A_0 v_Q$ |
| $v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2$ | $43200v_Q$ | $\beta v_Q\lambda^2 u^2$ |

For $h=1,2$ use the binomial probability polynomial

$$
   Q_Y(h)=\Pr\left\{\operatorname{Bin}
       \left(\lceil\beta B_Y/2\rceil,Y/B_Y\right)
                                \ge3h l_Y/4\right\}.
$$

We use the statistic together with its label, so
coincident numerical values on a field do not
identify occurrences. The polynomial lies in $[0,1]$.
The mean lies between $\beta Y/2$ and $11\beta Y/20$
eventually. By the exponential moment at
$\pm\log(4/3)$ as in inverse mesh (2), for
$T\ge100(D_{\rm cut}+1)$, (1) ensures

$$
 \begin{aligned}
 \beta Y\le h l_Y &\ \Longrightarrow\
                               Q_Y(h)\le\beta^{-D_{\rm cut}},\\
 \beta Y\ge2h l_Y &\ \Longrightarrow\
                               Q_Y(h)\ge1-\beta^{-D_{\rm cut}} .
 \end{aligned}                                                       \tag{2}
$$

Indeed both tails are bounded by $e^{-h l_Y/100}$
and $l_Y/\ell\to\infty$ in the last two cases.
For each site $x$ let $\mathcal F_x$ consist of
faces entirely in its radius-five cube in maximum
distance. Give $x$ the list $\mathcal L_x$ of their
individual statistics, and **only** at $x=x(B)$
add the two statistics of its corresponding $Q$.
Set

$$
       q_x=1-\prod_{Y\in\mathcal L_x\ {\rm occurrences}}(1-Q_Y(2)).
$$

This is real, between zero and one, scalar on all
twelve coordinates, of link degree at most
$C\beta s^5\le\beta^2$ eventually.

## 3. Simultaneous exceptional costs

For either filter use the exception $\beta Y>l_Y$.
The listed cubes are unit cubes for faces, and
the radius-$3s$ cubes for the two rectangle tests.
Fix any bound on overlap, including copies from
the signed product argument. We verify (2) of
that argument on its regular tori. Given $j$
occurrences take at least $j/3$ of one type.
For $i$ of the first type, use the distinct face
moment (6) of [energy boxes](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**.
The sum of distinct deficits exceeds $i T\ell/(\beta b')$
for an upper bound $b'$ on face multiplicity.
Hence the log probability is at most
$C_2 i-c_2 i T\ell/b'$. Increase $T$ first so
this is at most $-12D_{\rm cut}i\log\beta$.
For $i$ of either of the other two types use
local moments (1) and (4) with the enlarged overlap
bound and $\beta u^2\le C_*$. The same conclusion
follows from (1) here. The shifted and reflected
tests use the reflected path assignment and tree
in that proof. The containing cubes bound the
overlap of the actual rectangles. This proves
the required joint probability bound.

## 4. The form on all fields

Write $K=\operatorname{Re}D_W^\eta(0)$,
$H_m=\mathrm{chir}\,D_W^\eta(m)$ and $q$ for
multiplication by $q_x$. We claim

$$
 \boxed{\displaystyle
       H_{-1}^2\ge 1-\frac{\sigma}{100}(K+u1)-121q .}                \tag{3}
$$

Call the box ordinary if both rectangle statistics
satisfy $\beta Y\le4 l_Y$. On its $Q$ we have
$\beta E_Q\le4 A_0 v_Q$ and the compression has
norm at most $2\lambda$ times $u$. Use
[the rectangle form (3)](wilson_curvature_sign_dec16.md)
**b9f9684dd23ea435779f8152d675fe1320702ab3**
with energy constant $4A_0$ and $\zeta=\lambda$.
The absolute contribution on a column $z$ is
bounded by

$$
       \lambda\mathcal E_Q(z)
                      +(2\lambda u+C_\lambda s^4/\beta)\|z\|_Q^2 ,
$$

where $\mathcal E_Q$ sums squared internal covariant
edge differences. Here $s^4/\beta=o(u)$ by (1).
The total over these boxes costs at most
$2 b_0\lambda\langle z,K z\rangle+
3 b_0\lambda u\|z\|^2$ eventually.

For the other boxes allocate each path to both
ends with half its absolute coefficient times the
represented chord at each end. Since each path
label has a translation at either end, the sum
over all these boxes at one site costs at most
$W(x)$ of energy boxes (3). This is thirty times
the largest represented chord of a face with a
vertex at graph distance at most four. The whole
face belongs to $\mathcal F_x$. Call a site high
if some face in this list has $\beta E_f>4 T\ell$.
On high sites $W(x)\le60\le120 q_x$ by (2).
On the others each box pays at most
$W_*=\sqrt{28800T\ell/\beta}$ per site of its
$Q$, by the fundamental chord comparison.

Use a path inside $Q$ of length at most $32s$
to the initial corner $y=x(B)$. Unitarity and
Cauchy–Schwarz give the price for all non-high
endpoints of this box,

$$
   W_*\sum_{x\in Q\ {\rm sites}}|z(x)|^2
       \le W_* v_Q\left(2|z(y)|^2+64s\mathcal E_Q(z)\right)
       \le q_y |z(y)|^2+\lambda\mathcal E_Q(z).
$$

Indeed $q_y\ge1/2$ by failure of a rectangle
threshold, and $s^5\sqrt{\ell/\beta}\to0$ by (1).
The corners are distinct. Thus the cost of these
boxes, including high ends, is at most
$121\langle z,qz\rangle+2 b_0\lambda\langle z,K z\rangle$.
Adding the ordinary boxes proves (3) by the
positive square at minus one. In particular
for columns supported on a set meeting only
ordinary **enlargements** $Q$, the proof gives

$$
        H_{-1}^2\ge 1-\frac{\sigma}{100}(K+u1)                       \tag{4}
$$

on those columns by zero extension, with no $q$ term.

## 5. Inverse on a selected cube

Use $J=C\,\mathrm{chir}$,
$B^\eta(t)=J[H_m+\mathrm i(q+t1)]$, $t\ge0$.
For a unit column set $v=\|B^\eta(t)z\|$.
The imaginary and real parts as in sparse penalty
§4 give $\langle z,qz\rangle+t\le v$ and
$|\langle z,Kz\rangle+m|\le v$. For $m=-u$,
$v\le1$, (3) yields

$$
      1-\tfrac{\sigma}{100}(2u+v)-121v
                \le\|H_{-1}z\|^2\le1-u+7v .
$$

For the upper bound use the triangle inequality
with $(1-u)\mathrm{chir}+\mathrm i(q+t1)$ on $z$,
whose squared norm is at most $(1-u)^2+2v$.
Thus $3u/4\le129 v$. With the positive mass bound
$v\ge u$ when $m=u$, and $v\ge t$ in both cases,

$$
       u/512\le\sigma_{\min}(B^\eta(t)/(1+t))
                      \le\|B^\eta(t)/(1+t)\|\le16 .                  \tag{5}
$$

At a selected start $x_0$ use both rectangle
statistics for **every** $Q$ meeting radius $3R$
and all individual faces in $\mathcal F_x$ for
$x$ within that radius. Require $\beta Y\le2 l_Y$
for all these tests. The listed cubes are inside
radius $4R$ since $s/R\to0$. Then (4) holds in
the radius-$R$ cube and $q_x\le\beta^{-40A}$ on
radius $3R$. The represented chords entering the
local tilt are at most $e=4\sqrt{T\ell/\beta}$.

For clarity set $H_0=H_m$ at zero mass.
For negative mass the identity
$H_{-u}^2=u H_{-1}^2+(1-u)H_0^2-u(1-u)1$
and (4) give the lower bound
$u^2 1-u(\sigma/100)(K+u1)$. It holds also
for positive mass by the real part. Combine this
with weight $1-u$ and the exact identity
$H_m^2=H_{-1}^2-1+u^2 1+2(1+m)K$
with weight $u$. For the same columns,

$$
      H_m^2\ge(1-\sigma/50)u^2 1+uK .                              \tag{6}
$$

In [local inverse (4)–(8)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**
use (6) here instead of its (5). The remainder
moving along a tilt axis costs at most
$2(1+m)1+2K+15e\,1$ for a lower bound with
negative sign. For the tilt $\pm(1-\sigma)E_*$
leave $(\sigma/2)H_m^2$ unspent. After the change
the coefficient of $K$ is at least
$(1-\sigma/2)u-2u^2>0$. Since
$2(1+m)(\cosh E_*-1)=u^2$, the scalar coefficient
in units $u^2$ is at least

$$
        (1-\sigma/2)(1-\sigma/50)-(1-\sigma)^2-15e
                                                    \ge\sigma/2
$$

eventually. This reproduces the tilted form there
including $t^2$, regardless of the ratio $e/u$.
The boundary argument uses the global weight
$u/10000$ from (5), the small $q$ on radius
$R+1$ and $u(R-2w)/10000\ge
(32\cdot16\cdot512/10000) A\log\beta-C$.
Since $u^{-1}\le\beta$ eventually the errors
are bounded by $\beta^{-20A}$ before inversion
and $\beta^{-18A}$ after it, as in sparse penalty §4.

## 6. Restoring the signed product estimate

For $0\le t\le\beta^2$ use the polynomial inverse
$Q$ of [the doubled Hermitian dilation §3](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**
with the degree $n$ of §1 here. In this section $Q$
denotes the polynomial inverse, with rectangles
specified by their original boxes. Its residual norm
is at most $2\beta^{-32A}$ by (5) and
$2nb/M\ge32A\log\beta$. Use $Q_S$ retaining entries
at distance at most $S$ and $D=1-Q_SB^\eta(t)$.
For two support sets $X,Y$ of radius at most $w$,
$d=d(X,Y)$ is their minimum distance using the
maximum shortest cyclic distance on sites. Use
$d\le S$ for $Q_S$ elements. Keep the endpoints
and the optional fixed-radius polynomial factors
of inverse mesh §1.

| Additional scalar $F_i$ | Ordinary price | Selected price |
|---|---|---|
| Entry of $D$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Element of $1_X Q_S 1_Y$ | $C u^{-1}e^{-E_* d/40000}$ | $C_\sigma u^{-1}e^{-(1-2\sigma)E_*d}$ |
| $q_x$ | $\beta^{-30A}$ | |

The first two ordinary prices bound the matrices
everywhere, the selected ones on the event of §5
at the start site or a fixed $x_0\in X$. Indeed
the global and selected inverse bounds preceding
truncation have rates $E_*/20000$ and $(1-\sigma)E_*$
out to $2S$, the latter with an additive error
$\beta^{-18A}$, by local inverse (4), (8) using §5.
For truncation at most $Cw^4$ site blocks per row
or column are removed on $X,Y$, at distances from
$S$ to $S+4w\le2S$. Now

$$
        E_*w\le4,\qquad w/R\to0,\qquad
                 C(w^4+(S+1)^4)\le\beta^3                           \tag{7}
$$

since $u^{-4}=o(\beta^2 H^2/\ell^2)$.
The spare exponentials $e^{E_* S/40000}$ and
$e^{\sigma E_*S}$ absorb the counts. At distance
$S$ or $S+1$ the residual uses at most nine
site blocks with multiplier bounded by $16(1+t)$.
Here $A(1/40000-1/50000)>4$ and $\sigma A>4$
absorb the loss $C(1+\beta^2)/u$ including fixed
shifts of distance one. Closer than $S$ the
untruncated residual applies. At $t>\beta^2$ use
$Q_S=(\mathrm i t)^{-1}J^{-1}$ and
$D=-(H_m+\mathrm i q)/(\mathrm i t)$ with ordinary
prices $1/t,16/t$ only.

For each selected scalar use the majorant for its
modulus divided by its price,

$$
          \prod_{Y\ {\rm selected\ tests}}(1+\beta^{40A}Q_Y(1)).
$$

Indeed outside the selected event at least one
filter is at least $1/2$ by (2), and the global
bound on the divided scalar is at most $\beta^{2A}$.
For a divided $q_x$ use the product on its list
$\mathcal L_x$ with $Q_Y(2)$, by the sum bound
on $q_x$. Assume fixed overlap of the selected
radius-$4R$ cubes, fixed multiplicity of explicit
potentials per site and no overlap restriction
on ordinary matrix factors. Each rectangle
enters at most once per selected cube per statistic
and only through its own initial corner in potential
lists. The individual face lists have fixed radius
and multiplicity per site. This proves bounded
overlap on the entire product before choosing the
thresholds of §§2–3.

The first expansion uses at most $C w^8$ terms
for an inverse block, each using one normalized
matrix polynomial and up to two endpoint factors.
The residual uses a bounded number of these
single-site terms and stencil entries. The
full-interval bound $2/b+n/M$ of the dilation,
the stencil bound $16(1+t)$, (7) and the price
table give an absolute coefficient sum bounded
by a fixed power of $\beta$. At $t>\beta^2$ use
the normalized entries directly. The link radii
are bounded by $C_0 s$ with hopping range at
most two and fixed fiber dimension. All recorded
child cubes fit the radius-$4R$ parent since
$2R+S+2w+1+C_0s<4R$ eventually. For a potential
use its own ordinary cube as parent.

For ordinary external factors counted by $k$,
transport entries counted by $p$ with length sum
$\Lambda$ and $h$ ordered site rows of signed
products §1, denote the additional prices above
by $b_i$. Apply (3) there at $\min(\epsilon,\log2)$.
This proves for every fixed $\epsilon>0$,

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\!\left[
    P\prod_{i\ {\rm additional\ scalars}} F_i
             \prod_{j=1}^h\lambda(v_j)\right]\right|
  \le e^{\epsilon k+C(p+\Lambda/L)}
        (C\sqrt\beta)^h
                \prod_{i\ {\rm additional\ scalars}}(2 b_i).}        \tag{8}
$$

Here $P$ is the product of the external factors
and transports. The shift enters only through
the scalar functions. The signed density and
every external row are unmodified.

[Exact checks](check_wilson_curvature_penalty_dec16.py)
test the endpoint allocations, both filters, tilted
coercivity and sparse overlap.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
