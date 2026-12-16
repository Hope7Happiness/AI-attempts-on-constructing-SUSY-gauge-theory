# Wilson inverse steps with a logarithmic plaquette threshold

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. Result at the smaller mass

Use [full cells (1)](wilson_full_cells_dec15.md)
**fb43f6125c0b54d4362ebb291d9676814ad0f26f**
at **cf48772f298e0c4227896b15fbbacc322b0e086c**.
Use fixed columns at ordinary matrix entries
and fixed endpoints of unitary paths throughout,
as in nested cuts §1 and the path proof there.
Keep the complete signed Wilson–Majorana integral
$I^\eta$ in any real spin signs, the negative
exponent, divisor $\operatorname{Pf}(C)$ of the
charge $C$, periodic gauge links and $Z_4$ the
all-antiperiodic integral. Take every sufficiently
large integer $N$, $V=N^4$, $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval.

Use [the local inverse (1)–(8)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**
and [the step table §1](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**.
We replace their power-law separation of plaquette
thresholds. Fix $0<\sigma<1/20$,
$A\ge\max(10^8,1000/\sigma)$, a bound on selected
overlap and a bound on potential multiplicity as
below. For a sufficiently large constant $K_*$ use

$$
 \begin{aligned}
 &\ell=1+\log\beta,\qquad K_*\sqrt{\ell/\beta}
               \le u=|m|\le1/2592,\qquad E_*=|\log(1+m)|,\\
 &b=u/512,\quad M=16,\quad n=\lceil16 A M b^{-1}\log\beta\rceil,
                 \quad R=2n+8,\\
 &S=\lceil A\log\beta/E_*\rceil,\quad w=\lceil1/u\rceil,\qquad
                  L=8\lceil R\ell^5/8\rceil .
 \end{aligned}
$$

Here $M$ is the spectral upper bound. Keep
$H_m=\mathrm{chir}\,D_W^\eta(m)$, $J=C\,\mathrm{chir}$,
and the [site shift and dilation §§1–3](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**
with the potential $q$ in §3 below. For $t\ge0$ put

$$
  W=H_m+\mathrm i(q+t1),\qquad B^\eta(t)=JW,\qquad
  Q_S(x,y)=\mathbf1_{\{d(x,y)\le S\}}Q(x,y),\qquad
  D=1-Q_SB^\eta(t).
$$

The inverse approximation $Q$ uses the stated $n$.
Distance $d$ is the maximum of the four shortest
cyclic coordinate distances and the minimum on
two sets. Use the following prices for $0\le t\le\beta^2$.
Each element of $Q_S$ is between unit or smaller
columns on sets $X,Y$ of maximum radius at most $w$,
$d=d(X,Y)\le S$.

| Scalar | Ordinary price | Selected price |
|---|---|---|
| Entry of $D$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Element of $1_X Q_S 1_Y$ | $C u^{-1}e^{-E_*d/40000}$ | $C_\sigma u^{-1}e^{-(1-2\sigma)E_*d}$ |
| $q_x$ | $\beta^{-30A}$ | |

Take the starting cubes of radius $3R$ of selected
matrix factors with bounded fixed overlap. Their
centers are the start site of the residual or any
fixed $x_0\in X$ for the inverse. The potential
list must have bounded fixed multiplicity per
site. Ordinary matrix factors need no overlap bound.
For $t>\beta^2$ take the ordinary prices $1/t$
for the inverse and $16/t$ for the residual with
no selection. Each additional scalar $F_i$ may use
its own seam and $t$. Denote its price by $b_i$.

Let $P$ consist of $k$ ordinary external scalars
and $p$ transport entries of total length $\Lambda$
as in full cells §1. For $h$ ordered deterministic
unit or smaller site rows, every fixed $\epsilon>0$
and all lists, eventually

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left| I^\eta\!\left[
    P\prod_{i\ {\rm additional\ scalars}} F_i
             \prod_{j=1}^h\lambda(v_j)\right]\right|
   \le e^{\epsilon k+C(p+\Lambda/L)}
        (C\sqrt\beta)^h
                \prod_{i\ {\rm additional\ scalars}}(2 b_i).}        \tag{1}
$$

For the inverse elements the fixed columns may
also have individual coordinates multiplied by
fixed-radius link polynomials of supremum at most
one and degree bounded by a fixed power of $\beta$.
No arbitrary dependence on a whole history is allowed.

## 2. The two different plaquette estimates

Here are details of the local and averaged form
inputs in [energy boxes (1)–(6)](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**.
They matter because the signed cell bound uses the
large exponent for the sum of energies whereas the
inverse needs an individual face threshold.

Write $T_i$ for the forward shift including the
thermal or other scalar unitary seam,
$L_i=1-(T_i+T_i^*)/2$, $D_i=(T_i-T_i^*)/2$,
$X_i=L_i+\gamma_i D_i$ with Euclidean spin matrices
and $A_i=1-T_i$. The direction $i$ is an axis label.
The [November Wilson identity, lines 37–48 and 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L216)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
takes the following form, using
$X_i^*X_i=X_i+X_i^*=2L_i$,

$$
 \begin{aligned}
 H_{-1}^2&=1+\sum_{i<j\ {\rm axis\ pairs}}
                         (X_i^*X_j+X_j^*X_i),\\
 X_i^*X_j+X_j^*X_i
 &=A_i^*L_jA_i+
       \tfrac12(A_i^*[A_i,L_j]+[A_i,L_j]^*A_i)\\
 &\hspace{5mm}+\gamma_j[L_i,D_j]+\gamma_i[L_j,D_i]
                                -\gamma_i\gamma_j[D_i,D_j].
 \end{aligned}
$$

In a form applied to a field $z$, the half sum
of commutators costs at most twice the maximum
single commutator bound, since $A_i$ has two
unit terms and $L_j$ has nonconstant absolute
coefficient sum one. The next three each cost
one such bound. A commutator of two oriented
shifts is a difference of paths around one face.
All terms have absolute form bounded by

$$
 \sum_{x\ {\rm sites}}
       \max_{f:\,\operatorname{dist}(f,x)\le4}
                 \|1-\operatorname{Ad}U_f\|\ |z(x)|^2
$$

per unit of coefficient, using graph distance.
Indeed the two endpoint norms have product at
most the average of their squares, the two
endpoint maps are translations, and even with
$A_i$ each endpoint stays within that distance.
This supplies $6(2+1+1+1)=30$ for the local
multiplication in energy boxes (3), as also in
[the independent local form (2)](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**.
The identities use no sign or measure transfer
from the overlap route. Along a phase interpolation
$e^{\mathrm i\theta}$ use the inverse phase on
reverse hops. Only Hermitian inertia continues
along this path. The skew congruence is evaluated
at the real endpoints separately.

For energy boxes (6) at a side divisible by eight,
one class of marks $M_B=\exp(\beta E_f/2)$ or $1$
at each four-bond cell $B$ has the explicit bound,
with $a_0=N/4$ and $\mathcal R_i$ alternating
reflection along axis $i$,

$$
 \begin{aligned}
 \mathbb E_{\rm g}\prod_{B\ {\rm cells}} M_B
 &\le
 \prod_{j_1\ {\rm slabs}}\left(\mathbb E_{\rm g}
     \mathcal R_1\prod_{B\subset j_1} M_B\right)^{1/a_0}\\
 &\le\prod_{j_1,j_2\ {\rm slabs}}\left(\mathbb E_{\rm g}
     \mathcal R_2\mathcal R_1\prod_{B\subset j_1\cap j_2}
                                      M_B\right)^{1/a_0^2}\\
 &\le\prod_{j_1,j_2,j_3\ {\rm slabs}}\left(\mathbb E_{\rm g}
     \mathcal R_3\mathcal R_2\mathcal R_1
       \prod_{B\subset j_1\cap j_2\cap j_3}M_B\right)^{1/a_0^3}\\
 &\le\prod_{B\ {\rm cells}}\left(\mathbb E_{\rm g}
          \mathcal R_4\mathcal R_3\mathcal R_2\mathcal R_1
                                      M_B\right)^{1/a_0^4}.
 \end{aligned}
$$

Each step uses trace Hölder with even $a_0$
on all slabs of that axis and recombines each
adjoint pair. The last expectation is one for
an empty cell and at most $11^{9V}$ otherwise
by the pure partition comparison in energy boxes
§3. Taking Hölder over the $6\cdot4^4$ classes
gives the claimed cost at coupling fraction
$1/(12\cdot4^4)$ per marked face. In applying
full cells (1), this operation takes place on
the equal-sided comparison torus of its §2.

## 3. Two binomial polynomials

Use [the exceptional polynomial conditions §1](wilson_cell_seminorm_dec15.md)
**88274f3741579bf313441e193abba53de222231a**
with $a=40A$, degree power two and
$D_{\rm cut}=100(a+100)$ in place of its $D$.
The allowed multiplicity is determined by the
selected overlaps and potential centers in §1,
not by the values of the thresholds.
Let $T$ be at least its required constant and
at least $100(D_{\rm cut}+1)$.
For $\lambda=T,2T$ and a fundamental face
$f$ set $p_f=E_f/2\in[0,1]$, $n_0=\lceil\beta\rceil$.
Use

$$
 Q_f(\lambda)=
    \sum_{\substack{0\le j\le n_0,\ j\ge 3\lambda\ell/4\\
                    {\rm binomial\ successes}}}
          \binom{n_0}{j}p_f^j(1-p_f)^{n_0-j} .
$$

The fixed-radius polynomials have degree at most
$4 n_0$ on real quaternions and lie in $[0,1]$.
For sufficiently large $\beta$,

$$
 \begin{aligned}
 E_f\le\lambda\ell/\beta
   &\ \Longrightarrow\quad Q_f(\lambda)\le\beta^{-D_{\rm cut}},\\
 E_f\ge 2\lambda\ell/\beta
   &\ \Longrightarrow\quad Q_f(\lambda)\ge1-\beta^{-D_{\rm cut}}.
 \end{aligned}                                                       \tag{2}
$$

For a binomial count $X$ of mean $\mu$ its
exponential moment at $z$ is at most
$\exp(\mu(e^z-1))$. At the lower threshold
$\mu\le(11/20)\lambda\ell$ and with $z=\log(4/3)$
the log upper tail costs at most
$\lambda\ell(11/60-3\log(4/3)/4)\le-\lambda\ell/100$.
At the upper threshold $\mu\ge\lambda\ell$ use
$z=-\log(4/3)$ to obtain the log lower tail bound
$\lambda\ell(-1/4+3\log(4/3)/4)\le-\lambda\ell/100$.
Both follow for example from
$5/18\le\log(4/3)\le 5/18+1/81$ by the alternating
series. This proves (2) without rounding a
threshold against the tail being tested.

For $\mathcal F_x$ the faces in the radius-four
cube at $x$ take

$$
           q_x=1-\prod_{f\in\mathcal F_x\ {\rm faces}}(1-Q_f(2T)).
$$

Choose $K_*$ sufficiently large that

$$
    K_*^2\ge 8\cdot240^2 T,\qquad
        4\sqrt T/K_*\le\sigma/240 .
$$

It can also exceed the fixed constant in the
energy boxes. This order of choices is independent
of the cutoff. If any face in the cube has chord
greater than $u/240$, its deficit exceeds
$u^2/(2\cdot240^2)\ge4T\ell/\beta$, so $q_x\ge1/2$.
When all deficits are at most $2T\ell/\beta$ we have
$q_x\le|\mathcal F_x|\beta^{-D_{\rm cut}}\le\beta^{-40A}$.
Thus (3) of the site shift proof and its singular
gap algebra give on **all** fields

$$
                 u(1+t)/512\le \sigma_{\min}(B^\eta(t)),
                 \qquad\|B^\eta(t)\|\le16(1+t).
$$

The shift is real site diagonal before multiplication
by $\mathrm i J$. It preserves the skew form because
$J$ acts within the site. The fixed-range entries
are polynomials of degree bounded by a fixed power
of $\beta$.

## 4. Price on a good starting cube

Call a cube good here if every contained face
has $E_f\le2T\ell/\beta$. For $0\le t\le\beta^2$
the doubled Hermitian contraction construction of
the site shift proof at degree $n$ has Chebyshev
denominator at least
$\tfrac12\exp(2nb/M)\ge\tfrac12\beta^{32A}$.
For the untruncated $Q$ this gives

$$
 \|1-Q B^\eta(t)\|\le2\beta^{-32A},\qquad
       \|Q-(B^\eta(t))^{-1}\|\le\beta^{-30A}.
$$

The global exponential bound of local inverse (4)
uses only the gap and the eight hops and therefore
still holds. On a good cube the represented chord
has upper bound $e=4\sqrt{T\ell/\beta}$. The estimate
$e/u\le\sigma/240$ here replaces the vanishing ratio
in local inverse §3. In detail, its form (5) on
zero-extended columns gives
$H_m^2\ge(u^2-60ue)1+u\sum_{i\ {\rm axes}} L_i$.
For either sign of $\theta=(1-\sigma)E_*$
in one direction the identity
$2(1+m)(\cosh E_*-1)=m^2$ gives the same weighted
form (6) there. The two margins needed are

$$
 \begin{aligned}
 (1-\sigma/2)u-2u^2&>0,\\
 (3\sigma/2-\sigma^2)u^2-60ue-15eu^2
                                &\ge(\sigma/2)u^2 .
 \end{aligned}
$$

These follow from $u\le1/2592$ and the chosen ratio.
The terms in local inverse (7) from $q$ and from
the exterior of the radius-$R$ cube are still
bounded by $\beta^{-20A}$ in norm by $q\le\beta^{-40A}$
on radius $R+1$ and
$uR/10000\ge(32\cdot16\cdot512/10000)A\log\beta$.
Consequently (8) there holds on the same pair
of supports for $d\le2S$. It uses only the
maximum distances within the supports and their
norms, also for the indicated polynomial endpoints
at fixed links.

For clarity the counting estimates used when
passing to the truncated $Q_S$ are now

$$
  w^4\le C\beta^2,\qquad
  C(S+1)^4\le C'\beta^2\ell^2\le\beta^3,\qquad
  E_*w\le4,\quad w/R\longrightarrow0 .
$$

Removing entries at distance above $S$ from
a tested block costs at most $C w^4$ times the
largest removed site block. For the ordinary
bound the spare exponential is at least
$e^{E_*S/40000}$ and for the selected bound at
least $e^{\sigma E_*S}$. Both absorb $Cw^4$.
At distance at most $S-1$ use the untruncated
residual. At $S,S+1$ sum over at most nine sites
with $B^\eta(t)$ bounded by $16(1+\beta^2)$.
The required slack in powers of $\beta$ is
less than four since $u^{-1}\le\sqrt\beta$
eventually. Both $A(1/40000-1/50000)$ and
$\sigma A$ exceed four. Thus the ordinary prices
in §1 bound all fields for the matrices, and the
selected prices bound them on their good cubes.
For $t>\beta^2$ use $Q_S=(\mathrm i t)^{-1}J^{-1}$,
$D=-(H_m+\mathrm i q)/(\mathrm i t)$, as in the
site proof, directly.

## 5. The common majorant and the signed estimate

The divided matrix elements have global modulus
at most $\beta^{2A}$ also with the selected
prices, since $E_*d\le E_*S\le A\log\beta+2u$.
Off the good event at least one face in that
starting cube has $Q_f(T)\ge1/2$. Hence a selected
divided factor is bounded by

$$
     \prod_{f\ {\rm faces\ of\ its\ cube}}(1+\beta^{40A}Q_f(T)).
$$

For a divided potential use $q_x\le
\sum_{f\in\mathcal F_x\ {\rm faces}}Q_f(2T)$.
Its bound is the product with $Q_f(2T)$ and
faces of that small cube. Each face may be
recorded in a fixed-radius unit cube within
the recorded support. For faces on the boundary
take the unit box toward the inside with the
face on its boundary. Their multiplicity per
center is bounded by the fixed overlap and
fixed potential multiplicity, times a fixed
geometric constant. For the potentials a
fixed enlargement of their recorded parent is
also harmless. Both polynomials meet the smaller
threshold $T\ell/\beta$ in the closed cell
hypothesis.

The expansion upon first meeting a possible
cut is exactly the one in local inverse §5.
A block uses at most $Cw^8$ terms of the normalized
dilation polynomial, with at most two extra
fixed-cube factors for the endpoints. A residual
uses at most a fixed number of such site terms
and stencil entries. Their coefficient sums after
division are bounded by a fixed power of $\beta$,
using the polynomial bound $2/b+n/M$ of site
shift (4) and $e^{E_*S}\le C\beta^A$. A potential
itself is a fixed-cube polynomial before division.
Use the actual degree support radius $2j+r_0$
for a degree $j$ and fixed $r_0$ as in the step
table §2. The first expansions all fit in radius
$3R$ because $S/R$ is bounded strictly below one
and $w/R\to0$. No new exceptional factors have to
be assigned after expansion. In particular the
threshold choices in §3 did not presuppose a
bound on the coefficients of a monomial expansion
of the high-degree binomial.

The present $L$ is at least $4r$ and at most
$\sqrt\beta\,\ell^6$ eventually. Apply full
cells (1) to all the divided factors with
parameter $\min(\epsilon,\log 2)$. Multiplying
back the prices gives (1). The auxiliary potential
still needs to be removed from the open and closed
path identities.

[Exact checks](check_wilson_signed_mesh_dec15.py)
test the binomial tails, threshold order, tilted
form, singular and truncation margins, and polynomial
product majorants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
