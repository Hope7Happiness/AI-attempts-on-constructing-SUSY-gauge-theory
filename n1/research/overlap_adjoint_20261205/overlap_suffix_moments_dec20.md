# Joint suffix counts and higher physical overlap coefficients

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **8021e23f148bcda161c884ba27c7fa203cfabd69**.
Use the [sparse estimate (1)–(2)](overlap_sparse_collar_dec20.md)
at **84c531b096db7996e3c7922736d823ccb7d8171c** and the
[cubic metric (3)–(4)](overlap_collar_rotations_dec20.md)
at **2e36d0760e17253db78b3e45d2556e96522a0d2a**.

## 1. Two source estimates

Keep [contact §1](overlap_collective_contact_dec19.md)
with $N=32b$, $b$ a power of three, $V=N^4$, $G=2N\,\mathrm{chir}\,D$,
$J=(1+G^2)^{-1/2}$, $\beta/\log N$ in a compact positive
interval, and the true thermal transport $Q_b$. Use the
positive Majorana vacuum $p_0\,d\mu_\beta/Z_0$, its expectation
$\mathbb E_0$, and the same ordered coefficient $I$ for
at most $2l$ bounded terminal rows with bounded gauge spectator.
Here $l\ge1$ is fixed. Let $I_{\rm contact}$ retain just the
noise contractions of covariance $-(1-b^{-1})C_{\rm terminal}^{-1}/2$.
The spectator remains. In the neutral separated cluster
$\mathcal A$ of [weighted words §1](overlap_collective_words_dec19.md),
$I_h$ keeps every mean row in the hard complement, including
the vacuum factor on the low subspace. Then
$$
 \boxed{\displaystyle
       \frac1{Z_0}\int_{\mathcal A}|I_h-p_0 I_{\rm contact}|
               \,d\mu_\beta\le C_\gamma N^{-\gamma},
                        \qquad 0<\gamma<14/79 .}                    \tag{1}
$$
There is no restriction on individual tree links or face
margins. All low zeros are retained in the vacuum factor.

For the **full** word on invertible fields let $\mathcal S$
be the two tests
$$
    \operatorname{Tr}G^{-2}\le C_0 N^2,\qquad
    \|G^{-1}\|\le C_0 N^\kappa,\qquad \kappa\ge0 .
$$
There is no assumed spectral separation, upper count of
order one, spatial test, index selection beyond invertibility
or profile condition. Define, for $1\le j\le l$,
$$
 \gamma_1=\frac{14-65\kappa}{79},\qquad
 \gamma_2=\frac{56-390\kappa}{223},\qquad
 \gamma_j=\frac7{27}-\left(j-\frac7{27}\right)\kappa\quad(j\ge3).
$$
For $0<\gamma<\min_{1\le j\le l}\gamma_j$,
$$
 \boxed{\displaystyle
       \frac1{Z_0}\int_{\mathcal S}|I-p_0 I_{\rm contact}|
                       \,d\mu_\beta\le C_\gamma N^{-\gamma}.}        \tag{2}
$$
Thus $\kappa<14/65$ suffices for $l=1$, $\kappa<28/195$
for $l=2$, and $\kappa<7/(27l-7)$ for $l\ge3$. The earlier
sufficient condition was $l\kappa<1/8$. These absolute
estimates include a supremum over bounded rows and spectators,
and apply on measurable subsets. Neither statement estimates
the full contribution of the excluded fields.

## 2. A single estimate for the links

Write $\mathcal E=\mathcal S$ for (2), $\mathcal E=\mathcal A$
for (1). In the latter case use $\kappa=0$ and the bound on
$\operatorname{Tr}J^2$ in $\mathcal A$. Let $T=G^{-2}$
for (2), $T=J^2$ for (1), with the corresponding cubic metric
$d_e$ from the rotation calculation. Put $p=7/18$. On
$\mathcal E$ both choices give
$$
  n_D(1/N)\le 5\operatorname{Tr}J^2\le C N^2,\qquad
  \sum_{\substack{e\\\mathrm{positive\ links}}}
             (1+N^2\|B_e T^{1/2}\|_{\rm HS}^2)\le C V .
$$
Here $B_e$ are the original endpoint multipliers of
[the site calculation §1](overlap_collective_sites_dec19.md)
and $\sum_e B_e^2\le C1$ in positive-link counting measure.
For invertible $G$, $J^2\le G^{-2}$. Apply sparse (2) at
the endpoint $3p=7/6$, with $r=0$ and $z=(1+\log N)^2$.
By bounded face incidence and concavity, on $\mathcal E$
outside vacuum probability at most $e^{-z}$,
$$
           \sum_{\substack{e\\\mathrm{positive\ links}}} d_e^p
                    \le C V(1+\log N)^{9/2}.                         \tag{3}
$$
We may take the exceptional set here to be failure of the
displayed inequality, which is translation invariant.
Use (3) only for counting on the original event. It need
not be imposed on the displaced fields in word rotations.

## 3. Counting the final links together

Fix a large integer $k$ for moments, to be chosen below,
and $R=N^\epsilon$ for small fixed $\epsilon>0$.
At length $L$ use the diagonal mask $M_L$ of contact §4
with $k$ in place of its moment order. Concretely it is
one on paths of length less than $L$. On each other path
apply a fixed smooth nondecreasing function to the sum
of $d_e^{-1}$ over its last $L$ links divided by $R$,
zero up to $16k$ and one from $32k$ onwards. Put
$$
     F_L=\frac1V\sum_{\substack{x\\\mathrm{sites}}}
                                  (1-M_L(x))^2 .
$$
The masks are nondecreasing in $L$. For every fixed
$\rho>0$ and sufficiently small $\epsilon>0$, uniformly
over ternary powers $1\le L\le b$,
$$
 \boxed{\displaystyle
  \mathbb E_0[\mathbf1_{\mathcal E} F_L^w]\le C_{w,\rho}N^\rho
    \begin{cases}
       L^{-p w} & 0<w\le1,\\
       L^{-4p/3} & w\ge3/2 .
    \end{cases}}                                                     \tag{4}
$$
In the second line the gain over the first moment uses
all four coordinates of the actual tree origin.

For $w=1$, a site counted by $1-M_L(x)>0$ has at least
$L/2$ links of $d_e\ge L/(64kR)$ on its last $L$ steps.
At each fixed link the probability of this event for the
link weight, on $\mathcal E$ and (3), is at most
$C(1+\log N)^{9/2}(R/L)^p$, by translation applied to
(3) within the direction of that link. Sum on the fixed
path and divide by $L/2$. Average over the site and include
the exception using $F_L\le1$. Concavity gives the other
exponents up to one.

For $w\ge3/2$, we first work at one field satisfying (3).
Translate the entire root partition by an origin $s$ uniform
on $\{0,\ldots,b-1\}^4$ and denote its mean by $\mathbb E_s$.
Take $L\ge9$, $q=L/9$. The terminal paths follow the coarse
digits first and then the finer ones by
[the exact block §1](uv20_exact_blocking.md) and
[the thermal tree proof §2](overlap_quartet_tree_dec19.md).
All digits within the final side-$q$ subcell account for
at most $4(q-1)<L$ steps. At each site $x$ with $M_L(x)<1$,
these steps therefore have total metric length at most
$32kR$.

For each axis $i$ take $r_i$ to be the highest power of
three of a nonzero digit in that coordinate of $x-s$
modulo $q$. Use one also for a zero coordinate.
Thus the coordinate lies in $[0,3r_i)$ modulo $q$.
For a fixed tuple of these four powers let $f(s)$ be the
fraction of **all** sites having this tuple and $M_L(x)<1$.
With $i$ ranging over the four coordinate axes,
$$
       f(s)\le 3^4\prod_{\substack{i\\\mathrm{axes}}}
                                      \frac{r_i}{q}.                \tag{5}
$$
For $r=r_i>1$ there is a whole straight run of $r$ links
in this digit, beginning at a point congruent to $s$
modulo $r$ in **all** directions. At least $r/2$ of its
links satisfy $d_e\ge r/(64kR)$. Let $h_i(s)$ equal
$r^3/V$ times the number of positive links in direction
$i$ satisfying this weight bound and having transverse
coordinates congruent to $s$ modulo $r$. For $r_i=1$
use $h_i=1$. Then
$$
   0\le h_i\le1,\qquad
   \mathbb E_s h_i\le C (1+\log N)^{9/2}(R/r_i)^p,\qquad
                           f(s)\le C h_i(s).                         \tag{6}
$$
The expectation follows by uniform independent residues
in the three transverse coordinates and (3). For the
last assertion choose the first length-$r$ run of the
digit at each counted site. At fixed origin a link in
that run determines its side-$3r$ parent by its base
site, since all steps lie inside that parent. It can
occur for at most $(3r)^4$ sites. Count incidences and
divide by $Vr/2$. This also applies through a periodic
cut by using parent-relative coordinates.

Each $h_i$ is independent of coordinate $s_i$ under the
product counting probability. By the three-factor Hölder
argument of [origin (7)](overlap_collective_origins_dec19.md),
$$
 \begin{aligned}
   \mathbb E_s f(s)^w
   &\le C_w\left(\prod_{\substack{i\\\mathrm{axes}}}
              \frac{r_i}{q}\right)^{w-4/3}
            \mathbb E_s\prod_{\substack{i\\\mathrm{axes}}}h_i(s)^{1/3}\\
   &\le C_w(1+\log N)^6 (R/q)^{4p/3}
          \prod_{\substack{i\\\mathrm{axes}}}
                       (r_i/q)^{w-4/3-p/3}.
 \end{aligned}
$$
For $w\ge3/2$ the last exponent is at least $1/27$.
Take the counting probability $L^w$ norm, sum over the
four independent powers by geometric series, and raise
back to $w$. Since $F_L$ is bounded by the sum of the
fractions, this gives the second line of (4) for the
origin average. The cases $L<9$ are absorbed in the
constant. Translation invariance on $\mathcal E$ and
(3), moving the flat seam by site signs, identifies the
integral at fixed origin with that average. The exception
has $F_L\le1$. This proves (4).

## 4. Resolving each physical contraction in both arguments

For $L=1$ set $A_1=M_1$, and for larger powers set
$A_L=M_L-M_{L/3}$. At an upper length $L_*$ add the
remaining piece $1-M_{L_*}$ to obtain the identity.
These masks are real scalars on each spin-color space.
On $\mathcal E$ put
$$
     X_L=\operatorname{Tr}(Q_b A_L T A_L Q_b^*).
$$
For any fixed integer $k\ge1$ chosen in §3 one has
$$
         \mathbb E_0[\mathbf1_{\mathcal E}X_L^k]
                         \le C_k(L^4/N^2)^k .                        \tag{7}
$$
In fact $A_L>0$ requires $M_L>0$. Two such sites at tree
distance at most $12kR$ in the cubic metric have fine
graph distance at most $2L$. Otherwise some descending
branch after their last common vertex has length at
least $L$ and hence metric length above $16kR$.
The smooth masks and their difference have uniform
fixed-order derivatives by cubic rotations §2.
Apply [weighted words (5)](overlap_collective_words_dec19.md)
with $B_0$, or its invertible form of contact §2,
and this mask on both sides. The count on the smooth
support uses
$\sum_{x\ {\rm sites}}\|P_x T^{1/2}\|_{\rm HS}^2
=\operatorname{Tr}T\le C N^2$ for the site projections
$P_x$ and at most $CL^4$ partners per site. The resulting
bound is $C_k(L^4N^2/V)^k$ plus an arbitrarily small
inverse power. In the invertible case only the trace
cutoff is used to prove (7), enlarging $\mathcal E$
before the word estimate. In particular no derivative
of the least singular value occurs. The proof uses
arbitrary fixed $k$ independent of $l$.

Given any $\nu>0$ and $m>0$, choose $k$ so $2k\nu>m+2$.
Except for vacuum probability at most $C_m N^{-m}$ on
$\mathcal E$, simultaneously for all ternary $L\le b$,
$$
                    \sqrt{X_L}\le N^{-1+\nu} L^2 .                  \tag{8}
$$
This is Markov applied to (7). The choice of $k$ precedes
the small choice of $\epsilon$ in (4).

Let $Y$ be the operator norm of the transported mean
contraction after extracting the vacuum. In (2) this uses
$b^{-1}D^{-1}$ between the two $Q_b$ rows, with the
original unitary charge matrix. In (1) use the hard inverse
extended by zero on the low subspace, without inverting
the low form. The two absolute operators of the inverse,
on its domain and range, are bounded by $C N T^{1/2}$
by normality and the hard separation for (1), with
equality at $2N T^{1/2}$ for the full inverse in (2).
Here and below changing the charge position by the real
transports and scalar masks preserves the norm.

In detail each of the two mean rows is $Q_b/\sqrt b$
by [the physical block §1](uv20_exact_blocking.md).
In (1) keep both factors also on the hard part. Write
$D_h^{-1}$ for this hard inverse, extended by zero,
and $g>0$ for the lower bound of $2N\sigma$ on the hard
complement from [the separated event §1](overlap_collective_gradients_dec19.md).
By spectral calculus on that complement,
$$
 \frac{\sigma^{-1}}{(1+4N^2\sigma^2)^{-1/2}}
      =2N\sqrt{1+(2N\sigma)^{-2}}\le2N\sqrt{1+g^{-2}}.
$$
Thus $|D_h^{-1}|\le2N\sqrt{1+g^{-2}}\,J$ also on the
whole space. Independently the unweighted bound follows
directly from the hard spectral edge,
$$
     \|D_h^{-1}\|=\max_{\sigma\ {\rm hard}}\frac1\sigma
          \le\frac{2N}{g},
$$
using zero norm on an empty complement. This uses
$\sigma\ge g/(2N)$, without estimating $J$ by one in the
weighted inequality. The norm bounds after the actual two
mean rows, using $Q_b Q_b^*=1$, are
$$
 \begin{aligned}
 (1):\quad Y&\le b^{-1}\|D_h^{-1}\|
                           \le 2N/(bg)=64/g,\\
 (2):\quad Y&\le b^{-1}\|D^{-1}\|
                           =64\|G^{-1}\|\le64 C_0 N^\kappa .
 \end{aligned}
$$
This gives $\kappa=0$ in (1). The same $b^{-1}$ multiplies
every masked contraction below. There is no extra division
by a vacuum factor.

Expand both arguments in the masks through $L_*$.
Group the terms by the **smaller** of their two lengths,
treating the remainder as longer than $L_*$. At length
$L$ the two possibilities are $A_L$ on the left with
$1-M_{L/3}$ on the right, and $1-M_L$ on the left with
$A_L$ on the right. At $L=1$ use $M_{1/3}=0$, $F_{1/3}=1$.
The other-end norm obeys
$$
       \|Q_b(1-M_{L/3})\|^2\le32^4 F_{L/3}
$$
by the exact site weights, and $F_L\le F_{L/3}$.
The $A_L$ end times the physical inverse has norm at most
$C\sqrt{X_L}$ since $N/b=32$. The remainder on both
ends has product of row norms at most $32^4 F_{L_*}$.
Consequently on (8),
$$
   Y\le C\left[
        N^{-1+\nu}\sum_{\substack{L\le L_*\\\mathrm{ternary\ lengths}}}
                  L^2\sqrt{F_{L/3}}+N^\kappa F_{L_*}\right].          \tag{9}
$$
This is a decomposition of a bound on the original matrix.
The chosen upper scale can be different for different
moments of that one matrix.

## 5. Exponents and all contacts

In the $j$-th moment of (9) the powers furnished by (4)
on $F^{j/2}$ and $F^j$ respectively are
$$
 (a_j,b_j)=
 \begin{cases}
 (p/2,p)&j=1,\\
 (p,4p/3)&j=2,\\
 (4p/3,4p/3)&j\ge3.
 \end{cases}
$$
For $L_*$ the greatest ternary power at most $N^\theta$,
$0<\theta<1$, this gives, with arbitrarily small $\tau>0$,
$$
 \mathbb E_0[\mathbf1_{\mathcal E}Y^j]\le C_{j,\tau}
    N^\tau\left[N^{-j+(2j-a_j)\theta}
                           +N^{j\kappa-b_j\theta}\right].            \tag{10}
$$
Indeed bound the power of the sum by the sum of powers
times its length to power $j-1$. The scale sum is geometric
since $2j-a_j>0$. First choose $\nu,\rho$ small compared
with $\tau/l$, then $m>l(1+\kappa)+2$ in (8), then $k$,
then $\epsilon$ sufficiently small in (4). The excluded
integral costs $C N^{j\kappa-m}$ using the norm bound.
No restriction on the spacings of nonzero levels has
entered (10).

The two exponents agree at
$$
        \theta=\frac{j(1+\kappa)}{2j+b_j-a_j},\qquad
        \gamma_j=\frac{j[b_j-(2j-a_j)\kappa]}{2j+b_j-a_j}.
$$
At $\gamma_j>0$ this length exponent is less than
$j/(2j-a_j)<1$, so the scale is available. Substitution
gives the three values in §1. At $\kappa=0$ the smallest
is $14/79$.

The original Pfaffian expansion minus the noise word is
a sum of pairings with $1\le j\le l$ mean contractions
and the remaining bounded contacts. After multiplication
by $p_0$ each such term has modulus bounded by $C_l p_0 Y^j$.
For (1) this identity with the hard inverse extends through
zeros because the untouched low vacuum is a factor.
The supremum over the stated rows and spectators obeys
the same inequality. Choose $\tau$ within the desired
strict margin in (10). This proves (1)–(2).

## 6. Low projections without an added collar test

For the fixed-rank event of
[collective terminal §4](overlap_collective_terminal_dec19.md)
use its notation $P,X_P,B,d\lambda,H$, including the
charged tests there for $H=N^{(10-\delta)k} Z_0$.
Here $H$ is the normalization in that result, **not**
the small-slot count of sparse (1). Then for each fixed
integer $j\ge1$ and $\rho>0$,
$$
 \boxed{\displaystyle
 \int_{\mathcal A} X_P^j B\,d\lambda
        \le C_{j,\rho}H
     \begin{cases}
       N^{-28/79+\rho}&j=1,\\
       N^{-14/27+\rho}&j\ge2 .
     \end{cases}}                                                    \tag{11}
$$
Indeed the original trace test implies the count restriction,
and the lifted product in $B\,d\lambda$ on this event is at
most $p^{[4q+2h]}$ against $d\mu_\beta$, since the lifted
quartet factors use **only the low** paired singular values.
Explicitly, for upper height $s_0$ of the separated event,
$$
   B\,d\lambda=p_{\rm hard}
         \prod_{\substack{i=1,\ldots,q\\\mathrm{low\ quartets}}}
                     (\sigma_i^2+V^{-1})\,d\mu_\beta,\qquad
   \sigma_i^2+V^{-1}\le s_0^2/(4N^2)+N^{-4}\le1
$$
for $N\ge\max(2,s_0)$. The $2h$ forced zeros are omitted
in this lifted product. The hard spectrum, including any
values equal to one, is **unshifted** in $p_{\rm hard}
=p^{[4q+2h]}$. Here $4q+2h$ is the original fixed low rank.
Thus sparse (2) gives (3) with exceptional integral at most
$e^{-(1+\log N)^2} Z_0$ in these units. Use $X_P\le4q+2h$
on that exception. Apply [origin (2)–(3)](overlap_collective_origins_dec19.md)
elsewhere with $p=7/18$ and any small fixed $\eta>0$ to
absorb the log in (3). At $\eta=0$ its exponents are
$4p/(4+p)=28/79$ and $4p/3=14/27$ for $j\ge2$. Continuity
costs less than the remaining slack $\rho$. This improves
the previous $4/17$ and $1/3$. It does not absorb the
full neutral factor $N^j$ of collective terminal (2).
The unrestricted low contribution and the charged vacuum
comparison outside the stated tests remain open.

[Exact checks](check_overlap_suffix_moments_dec20.py) cover
the suffix digits and transverse incidences, mask splitting,
moment arithmetic and critical exponents. The integral
estimates above use the cited analytic inputs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
