# All terminal words at zero mass from a single calibrated positive sea

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **2082233b05a2929de465b934b5455ffeccfe7989**.

## 1. One common input for the entire terminal algebra

Use the full thermal half overlap $D$ at $N=32b$, $b=3^j$,
$V=N^4$, $\beta/\log N$ in a compact positive interval.
Keep periodic links, periodic spatial and antiperiodic
temporal spin, the original smooth gauge collar and positive
Majorana exponent. Put $r=12\cdot32^4$, $R=r/2$,
$c_b=(1-b^{-1})/2$, $s_b=(1+b^{-1})/2$, $x_b=2/(b+1)$.
Thus $R$ is fixed and even. Let $F_m(U)$ be the undivided
ordered coefficient on any even list of unit terminal rows
of $\chi_b$ at uniform bare mass $m$, on gauge field $U$.
Include all noise contacts and all transported rows of
[the exact blocking](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Rows may be measurable in the full field and are held fixed
when varying the mass. Use $p_m=\operatorname{Pf}(CD_m)$,
$D_m=D+m(1-D)$ and $Z_m=\int p_m\,d\mu_\beta$. The empty
list gives $p_m$. Odd lists and lengths above $r$ vanish.

Use the [homogeneous count $S=A+B$ in (1)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**.
For large $N$ there is a unique $0<u<1$ such that
$\mathbb E_{u,u} S=1$. It uses the homogeneous physical
gauge law at mass $m_0=x_b u$. The value of $m_0$ can
be determined by just its physical condensate,

$$
   \frac12\mathbb E_{m_0}\operatorname{Tr}
       \frac{m_0^2(1-D^\dagger D)}
            {D^\dagger D+m_0^2(1-D^\dagger D)}=1 .                  \tag{1}
$$

After this calibration take any common $0<\rho\le1$ and
use the single positive bare mass $m=x_b\rho u^R$.
For $\delta=32^4\beta^{-1/220}(\log\beta)^4$ we prove

$$
 \boxed{\displaystyle
  \int\sup_{\rm lists}\left|\frac{F_m(U)}{Z_m}-
                        \frac{F_0(U)}{Z_0}\right|\,d\mu_\beta(U)
                        \le C_r\rho\delta .}                       \tag{2}
$$

The supremum over every ordered list is **inside** the
full gauge integral. This controls arbitrary bounded
gauge spectators in original vacuum units, including
on singular sectors. It requires no alternating sum or
derivative of a terminal coefficient. For fixed $\rho$
the error tends to zero. For any prescribed positive
error factor at most one it can be used as $\rho$.
The mass here decreases in physical units and the
calibration is itself a physical expectation. This
is outside the fixed positive physical mass band in
[the endpoint obstruction](positive_mass_endpoint_indistinguishability.md)
**27aa1350d8e293992378dcbeaf75c1b2e642f548**.

## 2. Calibration and the terminal share of one homogeneous count

The full [quartet law](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**
gives (1) by logarithmic differentiation. All $3V$
quartets occur. The mean count has logarithmic derivative
equal to its variance, strictly positive at positive
mass since $Z_0>0$ and there is positive degree.
The latter follows from [the intermediate band](massive_vacuum_bulk.md)
**4edc8e693b09c4f71a071c1a8e5c1aa959319a42**,
which gives a lower bound $3Vm_0^2/128$ on the mean
at any $m_0\le1$ by the same fieldwise logarithmic
derivative as there. At $m_0=x_b$ this tends to
infinity, and at zero the mean vanishes. Thus

$$
          u\le C/N,\qquad 1\le Z_{m_0}/Z_0\le2.                     \tag{3}
$$

The ratio follows from $\Pr_{u,u}(S>0)\le1/2$
by evenness. For a lower bound on the calibration
scale, $S u^S\le 2u^2$ at positive even degree and $u\le1/2$.
Thus $1\le2u^2 Z_{x_b}/Z_0$ at the solution.
Recall precisely the pressure input for this last
ratio. The [joint theorem (1)](../joint65_20261211/joint_pressure_integral_dec12.md)
**06912f0508a715ed4c2645317eab7a615b5f79be**
for the overlap and the [coefficient estimate (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
give uniformly on $0\le m'\le 2x_b\le1$

$$
  \left|\log\frac{Z_{m'}}{Z_{\rm g}p_{m',{\rm f}}}
                -V a(m')/\beta\right|\le C V\beta^{-221/220},
  \qquad |a(m')-a(0)|\le C m'.
$$

Here $Z_{\rm g}$ is the pure integral and $p_{m',{\rm f}}$
the free Pfaffian. Use the free inverse-square sum
$O(V)$ there to bound the free log difference by $CV(m')^2$.
The free thermal field and a neighborhood give $Z_0>0$.
Hence $u\ge 2^{-1/2}\exp(-CV\beta^{-221/220})$ with
constants depending only on the fixed coupling interval
and original regulator. The accuracy (2) does not require
a polynomial lower bound on $u$.

We spell out the use of translation in the count estimate.
At $S=2j>0$ the expected fraction of terminal marks
conditional on the links is $\operatorname{Tr}(A_j P_{b,0})$,
where $A_j$ is the trace-one matrix of
[exterior (5)–(8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
and $P_{b,x}=Q_{b,x}^T Q_{b,x}$ uses origin $x$.
For a translation of the links by $x$, let $T_x$ be
translation on fine columns with the spin sign on wraps
across the time cut. Then $A_j(U^x)=T_x A_j(U)T_x^\dagger$
by spectral calculus and the invariance of $p_{2j}$.
The translated paths give $P_{b,x}(U^x)=T_x P_{b,0}(U)T_x^\dagger$,
since root signs cancel. Thus the mean pairing in the
$p_{2j}$ law is the same at each origin, and one can
average the projection before bounding its norm.
This is the hypothesis used in the cited count estimate.
Its small and large count cases give directly

$$
   \mathbb E_{u,u} A\le C\delta,\qquad
   \mathbb E_{m_0}\|m_0 Q_b D_{m_0}^{-1}\|_{\rm HS}^2
        =r m_0^2+2(1-m_0^2)\mathbb E_{u,u} A\le C_r\delta .         \tag{4}
$$

Here Hilbert–Schmidt norm squared is $\operatorname{Tr}X^\dagger X$.
For the identity use
$D_{m_0}^\dagger D_{m_0}=D^\dagger D+m_0^2(1-D^\dagger D)$
and the compressed version of (1) in mass-mark (4).
The estimate uses the actual law at the same mass,
including its exact kernel term.

For clarity, at a larger terminal tilt $y\ge1$ one has
$\mathbb E_{yt,t}A=\mathbb E_{t,t}(A y^A)/\mathbb E_{t,t}y^A
\le y^R\mathbb E_{t,t}A$. In the variance argument of
the count estimate one also uses
$H_b(2,2/y)\le Z_{2x_b}$ and $H_b(1,1/y)\ge Z_0$
by coefficient positivity. Here we need just the
homogeneous estimate in (4).

## 3. Complex mass and the complementary singular pairs

Put $q(U)=\|m_0 Q_b D_{m_0}^{-1}\|_{\rm op}\le1$.
For complex $z$ with $|z|\le m_0$ and $2h$ unit **fine**
rows of the form $f_i Q_b$ with unit terminal $f_i$,
write $J_z$ for the undivided ordered fine coefficient
before dilation or noise. We claim the pointwise bound

$$
         |J_z|\le p_{m_0}\big(\sqrt2\, q(U)/m_0\big)^h.              \tag{5}
$$

First use nonsingular $D_z$. By Wick's rule the contraction
is $-Q_b D_z^{-1} C^{-1}Q_b^T$ in the original convention.
The complex conjugate is not inserted in the row pairing.
For a skew matrix the modulus of the Pfaffian on $2h$
unit rows is at most the square root of the product
of its first $2h$ decreasing singular values. Indeed,
Gram–Schmidt costs at most one by alternation. Compression
to orthonormal rows and their transposes does not increase
any ordered singular value by the min–max principle.
Then square the Pfaffian. For dependent rows it is zero.

Factor $Q_b D_z^{-1}=Q_b D_{m_0}^{-1}(D_{m_0}D_z^{-1})$.
The last matrix is normal in the spectral basis of $D$.
On a quartet with squared singular value $v$, the two
eigenvalues of $D$ are $\alpha,\bar\alpha$, each twice,
where $\operatorname{Re}\alpha=v=|\alpha|^2$. This
includes equal values at zero and one. Write
$d^2=v+m_0^2(1-v)$,
$l=|\alpha+z(1-\alpha)|$ and
$l'=|\bar\alpha+z(1-\bar\alpha)|$.
In the square root of the ordered product we can choose
$h$ entries from the list $d/l,d/l'$ over quartets,
since both occur twice before taking the square root.
The vacuum ratio $|p_z|/p_{m_0}$ has factor $ll'/d^2$.
In the quotient for a quartet with zero, one or two
chosen entries, the products are therefore bounded by

$$
       \frac{|v+z^2(1-v)|}{d^2}\le1,\qquad
       \frac{\max(l,l')}{d}\le\sqrt2,\qquad 1,
$$

respectively. The middle inequality uses
$\sqrt v+|z|\sqrt{1-v}\le\sqrt2\,d$.
This proves (5) without a dimension-dependent product
loss. Continuity of the undivided polynomials gives
the same inequality at singular $D_z$.

Now put $w=m/x_b=\rho u^R$.
In the $2h$-row terminal word, expand the noise
contractions on an even subset, leaving $2i$ fine rows.
The noise Pfaffian is bounded by $c_b^{h-i}$, and the
dilation costs $b^{-i}$. Thus uniformly in the lists

$$
 \sup_{|z|\le m_0}|F_z(U)|
       \le C_r p_{m_0}(U)
          \sum_{\substack{0\le i\le h\\{\rm fine\ pairs}}}
                      q(U)^i u^{-i},
$$

since $b x_b\ge1$. The expression also bounds the
supremum over unit rows of the indicated length.
By (3)–(4), after dividing the integral of this bound
by $Z_0$, the result is at most $C_r u^{-h}$ for
$0\le h\le R-2$, and at most $C_r\delta u^{-(R-1)}$
for $h=R-1$. In the latter bound use $q^{R-1}\le q^2$
and $u\le C/N\le C\delta$ for the lower powers.
Cauchy's coefficient bound on the circle and summation
of the nonconstant powers cost at most
$2m/m_0=2\rho u^{R-1}$. Thus (2) with common denominator
$Z_0$ follows for all lists shorter than $r$.

## 4. Retaining the contact at degree $r$

For a full list the extra factor is a row determinant
of modulus at most one. Use the oriented coordinate top.
By the [occupation identity (3)](physical_mass_insertion_reconstruction.md)
**089dfd4bbef5c87201eaccc124a3e62dc98927c6**
and [mass-mark §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**
its complete positive density at $m$ is

$$
      T_b(m;U)=s_b^R H_U(1+(1-x_b)w,w).                              \tag{6}
$$

Indeed the exterior line mass is $m$, while a terminal
line has mass $(m+t_b)/(1+t_b)=x_b+(1-x_b)m$ with
$t_b=(b c_b)^{-1}$. The noise scalar is
$[c_b(1+t_b)]^R=s_b^R$. Each coefficient of the difference
from $T_b(0;U)$ is nonnegative.

At the homogeneous calibration $(u,u)$ the total
probability of $A>0$ is at most $C\delta$ by (4).
Compare the monomials of (6) with this probability,
writing $v=1+(1-x_b)w\le1+w$. For $B=0,A>0$ the
difference factor satisfies
$(v^A-1)u^{-A}\le C_r w u^{-R}=C_r\rho$.
When $B\ge1$ the full factor is

$$
             v^A w^B u^{-A-B}
                =v^A\rho^B u^{(R-1)B-A}.
$$

For $B=1$ parity gives $A\le R-1$. For $B\ge2$ the
exponent is at least $R-2$. Thus for $A>0$ this costs
at most $C_r\rho$, and for $A=0$ at most
$C_r\rho u^{2R-2}$ since $B$ is even. This proves
the missing top estimate in $Z_0$ units by (3)–(4).
There is no comparison of a saturated coefficient with
a vacuum that vanishes at the same field.

Finally the positive vacuum polynomial gives
$0\le(Z_m-Z_0)/Z_0\le2\rho^2u^{2R-2}$
by (3) and evenness. The integrated absolute supremum
of $F_m$ divided by $Z_0$ is at most $C_r u^{-R}$
by §3. The cost of changing its denominator is thus
at most $C_r\rho^2 u^{R-2}\le C_r\rho\delta$.
This finishes (2).

## 5. A positive observable that still needs a uniform bound

With the prescribed mass and $\rho=1$,
[the original criterion](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**
is equivalent to boundedness of the following **one**
positive massive expectation along the sequence,

$$
   c_b^R\,\mathbb E_m
         \det\!\left(1+(b c_b)^{-1}Q_b D_m^{-1}Q_b^T\right)^{1/2}.
                                                                         \tag{7}
$$

Indeed (6) is the top of the physical blocked Gaussian.
Dividing by the positive $p_m$ and squaring gives the
determinant by the rectangular determinant identity.
The positive sign follows from (6). Equation (2) on
the coordinate top gives an absolute error tending to
zero between (7) and its massless counterpart. The full
dependence on $u$ is retained. Neither a uniform bound
on (7) nor a positive physical limiting mass is claimed.

[Exact checks](check_overlap_calibrated_sea_dec13.py)
test quartet products, projected rows, saturation,
the contact and the calibration powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
