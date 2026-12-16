# A sparse site penalty for Wilson inversion at inverse square-root mass

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. The gap to be supplied

Use [logarithmic boxes (1)](wilson_logarithmic_boxes_dec15.md)
**7da12840a9d2898e0dc158ce63a32a69d49073c3**
at **c1d373a1a28d515ed7886390b4d0559965aca17f**
and [signed mesh §§1–5](wilson_signed_mesh_dec15.md)
**c6c5ce14092f01d00033f3553f538102f446d31a**
at **dcebacc4c214a4879bdc5a1496d151adf6a9ef52**.
Keep the original signed Wilson–Majorana integral
$I^\eta$ with negative exponent and charge divisor,
all real seams $\eta$, $Z_4$ for four antiperiodic
directions, periodic gauge links and any large integer
side $N$. Take $\beta=4/g^2$ with $\beta/\log N$ in
a compact positive interval.

We prove the signed mesh product bound (1) with
the **same prices** at

$$
 \begin{aligned}
 &\ell=1+\log\beta,\qquad K_*/\sqrt\beta\le u=|m|\le1/2592,\qquad
   E_*=|\log(1+m)|,\quad 0<\sigma<1/20,\\
 &A\ge\max(10^8,1000/\sigma),\quad b=u/512,\quad M=16,\quad
 n=\lceil16AM b^{-1}\log\beta\rceil,\quad R=2n+8,\\
 &S=\lceil A\log\beta/E_*\rceil,\quad w=\lceil1/u\rceil,\qquad
             L=8\lceil R\ell^7/8\rceil .
 \end{aligned}
$$

Require bounded overlap for the selected starting
cubes now of radius $4R$ and the same bounded site
multiplicity of the listed potentials. Ordinary
steps still have no overlap requirement. Allow the
same ordinary external factors, fixed transport endpoints
and fixed-cube polynomial multipliers on inverse
endpoint columns. The constant $K_*$ can be taken
sufficiently large after all fixed parameters.
Only the definition of the onsite polynomial, the
cubes, $L$ and the mass range change. In particular
the signed weight in the integral is never shifted.
The inverse entries are scalar functions of the
gauge links inserted into that integral.

At this mass, applying the rare-event estimate to
each face with a threshold of order $u^2$ would
give no power of $\beta$ at the endpoint. Applying
a sum threshold on a box at **every site** would
use unbounded overlap. We use one site in each
box, together with a separate penalty on individual
large faces.

## 2. Two tests and a polynomial

Put $s=\lceil\ell^{1/4}\rceil$ here for an integer
length. Partition each periodic axis into intervals
of $s$ to $2s$ sites by including the remainder in
the last. Their product boxes $B$ have between
$s^4$ and $16s^4$ sites. Let $x(B)$ be the product
of the initial sites and $\widetilde B$ the cube
of maximum radius $3s$ at $x(B)$. Each site belongs
to at most $7^4$ such enlarged cubes by the spacing
of the initial sites. For large $\beta$ each includes
all faces needed within graph distance four of $B$
and all faces of the radius-five cubes at its sites.
This applies also to intervals at the periodic seam.

Write $\mathcal F_x$ for the faces contained in the cube
of maximum radius five at $x$. A face with one vertex
at graph distance at most four from $x$ has every
vertex within maximum distance five. Four would miss
an outward face reaching distance five. Write $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$.
Use $a=40A$, $D_{\rm cut}=100(a+100)$ and take
$T$ large enough for logarithmic boxes (1) and at
least $100(D_{\rm cut}+1)$. The radius bound there
is fixed to include the cubes here. The overlap
bound is justified in §5 before use.

For $F$ either one face or the list of all faces of
$\widetilde B$, use the binomial polynomial with
success parameter, trial count and threshold

$$
 p_F=\frac{1}{2|F|}\sum_{f\in F\ {\rm faces}} E_f,\qquad
 n_0=\lceil\beta |F|\rceil,\qquad
 Q_F(\lambda)=\Pr\{\operatorname{Bin}(n_0,p_F)\ge3\lambda\ell/4\},
                         \quad\lambda=T,2T .
$$

Denote these by $Q_f$ and $Q_{\widetilde B}$
respectively. Here the probability denotes evaluation
of a finite polynomial, with no auxiliary sampling.
The degree in the real quaternion entries is at most
$4 n_0\le C\beta\ell$. Since $p_F\in[0,1]$, both
values lie in $[0,1]$. The same two moment bounds
as signed mesh (2) apply because the binomial mean
lies between $\beta/2$ and $11\beta/20$ times the
total deficit. Thus

$$
 \begin{aligned}
 \sum_{f\in F\ {\rm faces}}E_f\le\lambda\ell/\beta
          &\ \Longrightarrow\quad Q_F(\lambda)\le\beta^{-D_{\rm cut}},\\
 \sum_{f\in F\ {\rm faces}}E_f\ge2\lambda\ell/\beta
          &\ \Longrightarrow\quad Q_F(\lambda)\ge1-\beta^{-D_{\rm cut}} .
 \end{aligned}                                                       \tag{1}
$$

For $x$ in its unique $B$ put

$$
 q_x=1-
 \left(1-\mathbf1_{\{x=x(B)\}}Q_{\widetilde B}(2T)\right)
             \prod_{f\in\mathcal F_x\ {\rm faces}}(1-Q_f(2T)).
$$

Thus $0\le q_x\le1$. It is a real scalar on all
twelve coordinates. It is independent of the spin
seam and has link degree at most $\beta^2$ eventually.
It is not required to be translation invariant.

## 3. The all-field estimate

Use the local multiplication $W(x)$ of
[energy boxes (3)](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**,
thirty times the largest represented chord on faces
with a vertex within graph distance four of $x$.
Here $W$ denotes this multiplication, distinct from
the shifted matrix in signed mesh. Write
$K=\operatorname{Re}D_W^\eta(0)$ and
$H_m=\mathrm{chir}\,D_W^\eta(m)$. Then

$$
 H_{-1}^2\ge1-W,\qquad 0\le W(x)\le60,\qquad
 W(x)^2\le7200\max_{f\ {\rm in\ the\ neighborhood}}E_f .
$$

We prove in quadratic form order

$$
 \boxed{\displaystyle W\le\frac{\sigma}{100}(u1+K)+121q .}         \tag{2}
$$

In a box $B$ call a site high if some face of
$\mathcal F_x$ has deficit greater than $4T\ell/\beta$.
Then $q_x\ge1/2$ by (1), and $W(x)\le120q_x$ there.
Let $W_0$ equal $W$ on the other sites and zero on
high sites. Then $W_0\le\sqrt{28800 T\ell/\beta}$.
For a column $z$, write $\mathcal E_B(z)$ for the
sum over all internal unordered nearest-neighbor
edges of the squared covariant difference, using
the actual seam. Summing over the boxes gives at
most $2\langle z,Kz\rangle$. For any $x,y\in B$,
an internal path of at most $8s$ edges, unitarity
and Cauchy–Schwarz give

$$
         |z(x)|^2\le2|z(y)|^2+16s\mathcal E_B(z).
$$

Consequently for every such $y$

$$
 \sum_{x\in B\ {\rm sites}}W_0(x)|z(x)|^2
  \le
  \left(\sum_{x\in B\ {\rm sites}} W_0(x)\right)
                  \left(2|z(y)|^2+16s\mathcal E_B(z)\right).        \tag{3}
$$

Uniformly in $B$ at fixed $T$,

$$
 16s\sum_{x\in B\ {\rm sites}}W_0(x)
       \le 256s^5\sqrt{28800T\ell/\beta}
                    \longrightarrow0 .
$$

Take this coefficient at most $\sigma/200$. For
the first term on the right of (3) distinguish two
cases.

* If the sum of deficits over $\widetilde B$ is
  at most $4T\ell/\beta$, average (3) over $y$.
  Each face enters the local maximum at at most
  $4\cdot9^4$ sites. Thus

$$
 \begin{aligned}
 \frac{2}{|B|}\sum_{x\in B\ {\rm sites}}W_0(x)
  &\le 2\left(\frac{7200\cdot4\cdot9^4}{|B|}
                 \sum_{f\ {\rm faces\ of\ }\widetilde B} E_f\right)^{1/2}\\
  &\le 2\sqrt{7200\cdot4\cdot9^4\cdot4T/\beta}
                                    \le \sigma u/100 .
 \end{aligned}
$$

Here $|B|\ge\ell$ and $K_*$ is chosen to give the
last inequality.

* If that sum exceeds $4T\ell/\beta$, use
  $y=x(B)$ in (3). By (1), $q_y\ge1/2$, while
  $2\sum_{x\in B\ {\rm sites}}W_0(x)\le1/2$ eventually.
  The first term costs at most $q_y|z(y)|^2$.

Add over the disjoint $B$, including the high sites.
This proves (2). On columns supported in boxes
of the first kind with no high sites we have the
stronger estimate

$$
                   W\le\frac{\sigma}{100}(u1+K) .                   \tag{4}
$$

In (4) only boxes meeting the support are tested.
All comparisons use zero extension to the original
torus.

## 4. Uniform inversion and local tilted form

Use $J=C\,\mathrm{chir}$ and
$B^\eta(t)=J[H_m+\mathrm i(q+t1)]$, $t\ge0$, as in
[site gap §§2–3](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**.
The site scalar commutes with $J$ and chirality.
For a unit column $z$ set $v=\|B^\eta(t)z\|$.
The imaginary part gives $\langle z,qz\rangle+t\le v$.
After multiplication of $J^{-1}B^\eta(t)$ by
chirality the real part gives
$|\langle z,Kz\rangle+m|\le v$.
For $m>0$ this proves $v\ge u$. For $m=-u$,
$v\le1$, use (2) and the stated site gap calculation,

$$
 \begin{aligned}
 1-\tfrac{\sigma}{100}(2u+v)-121v
        &\le\|H_{-1}z\|^2\\
        &\le (1-u)^2+2v+2\sqrt3\,v+v^2\le1-u+7v ,\\
        3u/4&\le129v .
 \end{aligned}
$$

Indeed the squared norm of
$[(1-u)\mathrm{chir}+\mathrm i(q+t1)]z$
is at most $(1-u)^2+2v$ by commutation and $t\le v$.
Since $3/(8\cdot129)>1/512$, handling $v>1$ or $t>1$
by $v\ge t$ and the unit threshold gives

$$
       u/512\le\sigma_{\min}(B^\eta(t)/(1+t))
                           \le\|B^\eta(t)/(1+t)\|\le16 .             \tag{5}
$$

For a selected starting site require as good event
that for every $B$ meeting the cube of radius $3R$
at that site, the sum over faces of $\widetilde B$
is at most $2T\ell/\beta$. All these enlarged cubes
are inside radius $4R$ eventually since $s/R\to0$.
On this event every such box has no high site,
(4) applies and $q_x\le C\beta^{-D_{\rm cut}}\le
\beta^{-40A}$ on radius $3R$. The represented face
chords used in the tilted hopping remainder on the
radius-$R$ cube are at most $e=4\sqrt{T\ell/\beta}$.

We replace one step of [local decay (5)–(8)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**.
On zero-extended columns in this cube one has
$H_m^2\ge u^2 1-uW$. For $m=-u$ use
$H_{-u}^2=uH_{-1}^2+(1-u)H_0^2-u(1-u)1$,
and for $m=u$ use the real part. Also
$H_m^2=H_{-1}^2-1+u^2 1+2(1+m)K$.
Combine the first form with weight $1-u$ and the
second with weight $u$, then use (4). This gives

$$
 \begin{aligned}
 H_m^2&\ge u^2 1+2u(1+m)K-(2u-u^2)W\\
      &\ge (1-\sigma/50)u^2 1+uK .
 \end{aligned}                                                       \tag{6}
$$

For the tilt $\theta=\pm(1-\sigma)E_*$ on a single axis,
the sum of the terms moving in that axis in $H_m^2$
is bounded below by $-2(1+m)1-2K-15e\,1$ on these
columns, by the three mixed pairs in local decay §3.
Its coefficient in the real part of the change is
$\cosh\theta-1\le u^2$, with
$2(1+m)(\cosh\theta-1)\le (1-\sigma)^2 u^2$.
Reserve $(\sigma/2)H_m^2$ and use (6) on the rest.
The coefficient of $K$ is at least
$(1-\sigma/2)u-2u^2>0$. In units of $u^2$ the
remaining scalar is bounded below by

$$
 (1-\sigma/2)(1-\sigma/50)-(1-\sigma)^2-15e
       =\tfrac{37}{25}\sigma-\tfrac{99}{100}\sigma^2-15e
       \ge\sigma/2
$$

eventually since $e\to0$ at fixed $\sigma$. This
recovers local decay (6) including $t^2$. It only
requires a small absolute $e$ in the moving terms.
The ratio $e/u$ need not vanish.

For the inverse approximation $Q$ and truncation $Q_S$
of signed mesh, (5) gives the same dilation and
$\|1-QB^\eta(t)\|\le2\beta^{-32A}$ for $0\le t\le\beta^2$.
The global conjugation in local decay (4) still costs
only the eight hops since the new potential is site
diagonal. In (7) there the exterior bound uses
$u(R-2w)/10000\ge(32\cdot16\cdot512/10000)A\log\beta-C$.
The interior shift uses $q_x\le\beta^{-40A}$ out to
radius $R+1$. Both errors together have norm at most
$\beta^{-20A}$ before inversion, and (6) above
gives at most $\beta^{-18A}$ after untilted inversion.
Thus the local bound (8) there holds up to $2S$.
The block and residual truncations of signed mesh §4
use only

$$
 w^4\le C\beta^2,\quad C(S+1)^4\le C'\beta^2\ell^4\le\beta^3,
 \quad E_* w\le4,\quad w/R\to0 ,
$$

which hold by $u\ge K_*/\sqrt\beta$. In particular
$A(1/40000-1/50000)>4$ and $\sigma A>4$ pay the losses
at $S,S+1$. These steps recover the ordinary prices on
all fields and the selected prices on the new good
event. At $t>\beta^2$ the inverse step and residual
are those of signed mesh §4 with this $q$.

## 5. The signed product

Use $D=1-Q_S B^\eta(t)$ for the residual. For
$0\le t\le\beta^2$ take the following prices $b_i$
at set distance $d\le S$ for an inverse element
and at arbitrary ends for a residual.

| Scalar | Ordinary | Selected |
|---|---|---|
| Entry of $D$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Element of $1_X Q_S 1_Y$ | $C u^{-1}e^{-E_*d/40000}$ | $C_\sigma u^{-1}e^{-(1-2\sigma)E_*d}$ |
| $q_x$ | $\beta^{-30A}$ | |

The inverse columns are on sets of radius at most
$w$ as in signed mesh, including its permitted
link polynomials. For $t>\beta^2$ the respective
ordinary matrix prices are $16/t,1/t$. Apply
logarithmic boxes (1) after dividing every additional
scalar $F_i$ by its price.

Indeed a divided selected matrix element has modulus
at most one on its good event and at most $\beta^{2A}$
everywhere by the global bound and $E_*S\le A\log\beta+2u$.
Use the majorant

$$
  \prod_{B\ {\rm meeting\ radius\ }3R}
              (1+\beta^{40A}Q_{\widetilde B}(T)).
$$

If the good event fails, at least one polynomial is
at least $1/2$ by (1). For a divided potential use
the product with $Q_f(2T)$ at the faces of
$\mathcal F_x$ and, **only if $x=x(B)$**, one factor
with $Q_{\widetilde B}(2T)$. This works since the
undivided potential is bounded by the sum of those
polynomials. Record the face tests on unit cubes.
Each assigned test satisfies the small-value condition
at total deficit $T\ell/\beta$ on its listed cube.

For every site the number of enlarged boxes containing
it is at most $7^4$. Each occurs at most once per selected
matrix factor whose radius-$4R$ parent also contains
that site, and at most once per listed potential
at the unique initial corner of that box. The unit
cubes add only a fixed multiple of the potential
multiplicity by fixed distance. Hence the listed
cubes have bounded overlap, uniformly even for a
list visiting **every site**. No threshold in §2
has entered this count.

The link radius for a stencil entry is now $3s+O(1)$
while the hopping range of the dilation and squared
contraction stays at most two. All their local link
degrees are bounded by a fixed power of $\beta$.
Use recorded radii $2j+r_0$ at polynomial degree
$j$, with $r_0=\lceil C_0\ell^{1/4}\rceil+2$ large
enough for these stencils. As in signed mesh §5
the first expansion of an inverse block has at most
$Cw^8$ terms and at most two extra fixed endpoint
factors. The sums of absolute coefficients after
division are at most a fixed power of $\beta$ by
the full-interval bound $2/b+n/M$ of site gap (4),
the price table and the stencil bound $16(1+t)$.
The residual uses a fixed number of such site and
stencil entries, a potential only one local polynomial.
All child cubes lie within radius $4R$ since the
starts move by at most $S+2w+1$, the degrees are at
most $R$, and $r_0/R\to0$. For a potential use a
parent containing its entire ordinary cube. For
$t>\beta^2$ the normalized stencils already have
unit bounds on their local cubes. These expansions
apply before each gluing on the whole torus,
including reflected stencils by substitution and
conjugation. The common support constants and a
fixed upper bound on coefficient **powers** can
be chosen before $T$, since $T$ affects neither
the degrees nor the number of sites or listed cubes.

Finally $R\ge\ell$, $L\ge4r$ for $r=\lceil u^{-1/2}\rceil$
and $L\le\sqrt\beta\,\ell^9$ eventually. With $P$ the
external product of $k$ ordinary factors and $p$ paths
of total length $\Lambda$ and $h$ ordered unit or
smaller site rows, use parameter $\min(\epsilon,\log2)$
in logarithmic boxes (1). This proves for each fixed
$\epsilon>0$,

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\!\left[
  P\prod_{i\ {\rm additional\ scalars}}F_i
                    \prod_{j=1}^h\lambda(v_j)\right]\right|
 \le e^{\epsilon k+C(p+\Lambda/L)}
        (C\sqrt\beta)^h\prod_{i\ {\rm additional\ scalars}}(2b_i).} \tag{7}
$$

This is a product estimate in the unshifted signed
measure. Removal of the potentials from inverse
representations of the actual fermionic observables
uses separate polynomial identities.

[Exact diagnostics](check_wilson_sparse_penalty_dec15.py)
test the corner multiplicities, block filters, form
comparison and inverse margins.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
