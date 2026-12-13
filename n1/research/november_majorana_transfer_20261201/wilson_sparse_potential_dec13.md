# A sparse site potential for the Wilson inverse at masses of order the coupling

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. The two scales in the potential

Use [signed products (1)–(3)](wilson_cell_products_dec13.md)
**8dfaf79ef9b0e65b99dea3205520067e48aa2237**,
[the site shift §§1–3](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**,
[box sign §§2–3](wilson_box_sign_dec13.md)
**2a9039c1a74803ad85dbca484d41594b2b2089b9**
and [the local inverse (1)–(8)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**.
Keep the original Wilson matrix on every sufficiently
large integer torus of side $N$, any real spin signs
$\eta$ and periodic $SU(2)$ links. Use $\beta=4/g^2$
with $\beta/\log N$ in a compact positive interval.
Fix $0<\sigma<1/20$, $A\ge\max(10^8,1000/\sigma)$
and $D\ge1$. Take

$$
       C_*/\sqrt\beta\le u=|m|\le1/2592,\qquad
                    E_*=|\log(1+m)| .
$$

Choose $C_*$ sufficiently large after $D,\sigma$.
We construct a real diagonal potential $0\le q\le1$
scalar on all twelve coordinates at each site.
A test on a box will contribute to this potential
at **one** site of that box. This keeps bounded overlap
in the normalized products even when every site occurs.

Let $\ell=\lceil(\log\beta)^{1/4}\rceil$. Divide each
circle into $\lfloor N/\ell\rfloor$ intervals of $\ell$
or $\ell+1$ sites, distributing the remainder. This is
possible since $\ell^2<N$ eventually. Use their products
$T$ as boxes with initial corner $a_T$. Use maximum
cyclic distance. Let $F_T$ consist of all faces with
vertices at distance at most four from $T$. Also use
the one-face sets $\{f\}$ for faces with all vertices
within four of a site. For any of these sets put

$$
 \begin{aligned}
    E_f&=|1-U_f|^2/2,\qquad
    x_F=\frac1{2|F|}\sum_{f\in F\ {\rm faces}} E_f,\qquad
    b_F=\frac{D(\log\beta+|F|)}{2\beta |F|},\\
    d_F&=\lfloor(16 b_F)^{-1}\rfloor,\qquad
    p_F=1-(1-x_F)^{d_F}.
 \end{aligned}
$$

Call the set good if $x_F\le b_F$ and heavy if
$x_F>256 b_F$. The failure of goodness is exactly
signed products (2). With $k_0$ the least odd integer
above $200 A\log\beta$, take

$$
 \begin{aligned}
 q_F&=\sum_{\substack{k_0/2<j\le k_0\\{\rm binomial\ terms}}}
          \binom{k_0}j p_F^j(1-p_F)^{k_0-j},\\
 q_x&=1-\prod_{F\in\mathcal F_x\ {\rm tests}}(1-q_F).
 \end{aligned}                                                       \tag{1}
$$

Here $\mathcal F_x$ contains the one-face sets within
four of $x$ and, just when $x=a_T$, also $F_T$.
Since $x_F\in[0,1]$ and eventually
$1/(32 b_F)\le d_F\le1/(16 b_F)$, goodness implies
$p_F\le1/16$ and heaviness implies $1-p_F\le e^{-8}<1/16$.
The minority tail is at most $2^{k_0}16^{-k_0/2}=2^{-k_0}$.
Hence $q_x\le\beta^{-40A}$ if all its tests are good,
and $q_x\ge1/2$ if any is heavy. The number of tests
at a site is bounded, the link degree is at most
$C_A\beta\log\beta$, and a support cube can use radius
four away from corners or $\ell+4$ at a corner.
There are boundedly many such cubes through any site
since corner coordinates are separated by at least
$\ell$ along each grid axis. The same holds with up
to twelve occurrences per site.

## 2. A form bound at all fields

Write $H_m=\mathrm{chir}\,D_W(m)$,
$K=\operatorname{Re}D_W(0)$, and $h(x)=|z(x)|$ for
a column $z$. For each commutator form
$\langle Uz,G[S_i,S_j]z\rangle$ of box sign §3, $S_i,S_j$
are unit shifts or their adjoints in distinct axes,
$U$ is one such shift or the identity and $G$ a spin
unitary. The two endpoints $x',y$ are the input of
$U$ and the common input of the two-hop paths at
each output $x$. Both lie within four of every vertex
of the relevant face $f(x)$. Each endpoint runs once
over the sites and the faces for a fixed term have
distinct bases. On a heavy one-face set use the
difference bound two on the represented unitaries.
Its cost summed over those outputs is at most
$4\langle z,qz\rangle$ by (1). Elsewhere the cost
at that output is at most
$|1-U_{f(x)}|[h(x')^2+h(y)^2]$. Estimate each endpoint
separately, in the box containing that endpoint.

For $F_T$ not heavy, $|F_T|\le6(\ell+9)^4\le96\ell^4$
eventually and
$$
  \left(\sum_{f\in F_T\ {\rm faces}} |1-U_f|^2\right)^{1/2}
       \le \sqrt{512\cdot97}\,\sqrt D\,\ell^2/\sqrt\beta
       \le 256\sqrt D\,\ell^2/\sqrt\beta .
$$
Cauchy–Schwarz on each box therefore multiplies
this last bound by $\|h\|_{4,T}^2$. The line proof
of box sign (3) gives

$$
  \sum_{T\ {\rm boxes}}\|h\|_{4,T}^2
           \le 2\ell^{-2}\|z\|^2+36\langle z,Kz\rangle .
$$

Indeed in each direction the reciprocal line length
is at most $\ell^{-1}$, and internal edges are
disjoint over the boxes.

For a heavy $F_T$ the remaining individual chords are
at most $\rho=\sqrt{512D(\log\beta+1)/\beta}$.
Join each site of $T$ to $a_T$ by an internal path
of length at most $4\ell$. By telescoping and
Cauchy–Schwarz,

$$
 \begin{aligned}
 \sum_{x\in T\ {\rm sites}} h(x)^2
    &\le 16\ell^4\left(2h(a_T)^2+
                  8\ell\sum_{e\ {\rm internal\ edges\ of}\ T}
                                 |\partial_e h|^2\right).
 \end{aligned}
$$

Here $\partial_e h$ is the endpoint difference.
Use $2h(a_T)^2\le4 q_{a_T}h(a_T)^2$ and the sum
of all squared differences at most $2\langle z,Kz\rangle$
by unitary transport. Combining both endpoints on the
two kinds of box now gives the following bound for
each entire commutator form in modulus,

$$
 \begin{aligned}
 &e_0\|z\|^2+\omega\langle z,Kz\rangle
                +(4+128\ell^4\rho)\langle z,qz\rangle,\\
 &e_0=1024\sqrt D/\sqrt\beta,\qquad
   \omega=18432\sqrt D\,\ell^2/\sqrt\beta+512\ell^5\rho .             \tag{2}
 \end{aligned}
$$

In particular $e_0\le\sigma u/1000$ for sufficiently
large fixed $C_*$, and $\omega\le1/1000$,
$128\ell^4\rho\le1$ eventually. When only good tests
in the contributing boxes and at the relevant sites
occur, the last term of (2) can be omitted.

## 3. Uniform invertibility

Let $J=C\,\mathrm{chir}$ be the unitary skew charge
matrix and $t\ge0$. In the original conventions put
$B^\eta(t)=J[H_m+\mathrm i(q+t1)]$. This remains skew.
For a unit column $z$ let $v=\|B^\eta(t)z\|$.
Taking imaginary part after $J^{-1}$ and real part
after $\mathrm{chir}\,J^{-1}$ gives

$$
       \langle z,qz\rangle+t\le v,\qquad
                   |m+\langle z,Kz\rangle|\le v .
$$

The six mixed pairs of site shift §2 cost at most
five commutator bounds each, after dropping the
positive squares. By (2),

$$
 \begin{aligned}
  \|H_{-1}z\|^2
       &\ge 1-30e_0-30\omega(u+v)-150 v\\
       &\ge 1-u/4-151 v .
 \end{aligned}
$$

For $m=-u$ and $v\le1$ use the same upper bound as
site shift §2. The norm squared of
$[(1-u)\mathrm{chir}+\mathrm i(q+t1)]z$ is at most
$(1-u)^2+2v$ since $t\le v$ and $0\le q\le1$.
Thus $\|H_{-1}z\|^2\le1-u+7v$ and $3u/4\le158v$.
For $m=u$ one has $v\ge u$ directly. For $t\ge1$
use $v\ge t$ and otherwise $1+t\le2$. We have proved

$$
      \boxed{\displaystyle
          u/512\le \sigma_{\min}(B^\eta(t)/(1+t))
                     \le\|B^\eta(t)/(1+t)\|\le16 .}                 \tag{3}
$$

Here $\sigma_{\min}$ denotes least singular value.
The upper bound uses the original eight hopping terms
and $0\le q\le1$. No gauge restriction enters (3).

## 4. The tilted inverse

Use $b=u/512$, $M=16$ and

$$
 n=\lceil16 A M b^{-1}\log\beta\rceil,\quad R=2n+8,\quad
 S=\lceil A\log\beta/E_*\rceil,\quad w=\lceil1/u\rceil .
$$

Call the cube of radius $3R$ at $x_0$ good when every
one-face and box test with its face set inside that
cube is good. This includes all tests for the sites
and boxes meeting the cube of radius $R+4$ since
$\ell+8=o(R)$. The witness list has at most $C R^4$
sets. For $z$ supported on the radius-$R$ cube, (2)
therefore holds without its $q$ term. Use zero extension before forming the square.

In the mixed-pair decomposition of local inverse §3,
each pair costs at most $5(e_0 1+\omega K)$. In
particular $H_{-1}^2\ge1-30(e_0 1+\omega K)$ there.
For $m=-u$ the identity
$H_{-u}^2=u H_{-1}^2+(1-u)H_0^2-u(1-u)1$ gives the
lower bound $u^2 1-30u(e_0 1+\omega K)$, also valid
at positive mass by the real part. Combine this
with weight $1-u$ and the full mixed-pair estimate
with weight $u$. This gives

$$
 \begin{aligned}
 H_m^2 &\ge (u^2-60ue_0)1+
      [2u(1+m)-60u\omega]K\\
       &\ge (u^2-60ue_0)1+uK.                                       \tag{4}
 \end{aligned}
$$

Use $\Pi$ for projection onto the radius-$R$ cube and
a subscript $\theta$ for conjugation by $e^{\theta x_i}$
in short coordinates about $x_0$, on any axis $i$ with
$|\theta|=(1-\sigma)E_*$. The moving part of the square
in that axis contains three mixed pairs. Its lower bound
is $-2(1+m)1-2K-15(e_0 1+\omega K)$ by the decomposition
preceding local inverse (6). The real part adds this
moving part times $\cosh\theta-1$. Since
$2(1+m)(\cosh E_*-1)=u^2$ and
$\cosh\theta-1\le(1-\sigma)^2(\cosh E_*-1)\le u^2$,
reserve $\sigma H_m^2/2$ and apply (4) to the rest.
The remaining coefficients of $K$ and $1$ are bounded
below respectively by

$$
 \begin{aligned}
  &(1-\sigma/2)u-(2+15\omega)u^2>0,\\
  &(3\sigma/2-\sigma^2)u^2-60ue_0-15e_0u^2\ge\sigma u^2/2 .
 \end{aligned}
$$

Consequently

$$
 \operatorname{Re}\langle z,(\Pi(H_m^2+t^2 1)\Pi)_\theta z\rangle
   \ge\frac{\sigma}{2}
          \left(\|H_m z\|^2+(u^2+t^2)\|z\|^2\right).                 \tag{5}
$$

In particular (5) uses a form estimate with a gradient
term, even when the largest chord in this good cube
exceeds the mass.

For $0\le t\le\beta^2$ take $Q$ from the Hermitian
dilation and the degree $2n-1$ inverse polynomial
of site shift §3, with the present $n$. Let $Q_S$
keep just distances at most $S$ in $Q$. For sets
$X,Y$ in cubes of radius $w$, $x_0\in X$ and
$d(X,Y)\le S$ using minimum maximum-coordinate
distance between sites, the resulting bounds are

| Factor | Every field | Good cube at the start |
|---|---|---|
| $1_X Q_S 1_Y$ in operator norm | $C u^{-1} e^{-E_* d(X,Y)/40000}$ | $C_\sigma u^{-1} e^{-(1-2\sigma)E_* d(X,Y)}$ |
| Site block of $1-Q_S B^\eta(t)$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |

The second row uses the block's starting site for $x_0$
and covers all displacements, vanishing beyond $S+1$.
To check the transfer of local inverse §§2–5, (3) gives
the all-field exponential inverse bound at slope $u/10000$,
and the Chebyshev denominator is at least $\beta^{32A}/2$.
In the localized equation there the $q$ error uses
$q_x\le\beta^{-40A}$ up to radius $R+1$. The exterior
error has factor $e^{-u(R-2w)/10000}$ with
$uR/10000\ge(32\cdot16\cdot512/10000)A\log\beta$.
The two errors after inversion are at most $\beta^{-18A}$
together by (4). Equation (5) applies to the source term
as in local inverse (7)–(8). The truncation on two sets
costs $C w^4$ times the largest removed site block, absorbed
by the same exponential slack since $w^4\le\beta^2$ eventually.
In a residual at distance $S$ or $S+1$ at most nine products
occur, each with a last block of norm at most $16(1+t)$.
For the residual row sum use $C(S+1)^4\le\beta^3$ eventually.
For $t>\beta^2$ take the onsite inverse and range-one
residual of site shift (5) with bounds $1/t,16/t$.

The coefficient link radius of the contractions can use
$r_0=\ell+8$ since the dilation has unit hopping range
and its square has range two. The halo is needed just
once on a walk, regardless of its length. The recorded
radius $3R$ includes all constituents of the block expansion
of local inverse §5, using $w/R\to0$. All site polynomials
here have degree bounded by a fixed power of $\beta$.
This prepares the signed product estimate. Returning
to the original action requires restoration of every
shift and comparison of the physical denominator.

[Exact checks](check_wilson_sparse_potential_dec13.py)
test the scales, corner multiplicities, endpoint paths,
polynomial tails, form constants and tilted coefficients.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
