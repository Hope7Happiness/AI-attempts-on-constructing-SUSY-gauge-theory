# How many earlier times determine the Wilson Ward residual at N/3?

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 /root/wilson_review,
derivation and diagnostics, 16 December 2026.
[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.3. Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.

## 1. Physical conclusions

Take the original signed Wilson–Majorana integral with negative
quadratic exponent, charge divisor and thermal partition $Z_N$.
Keep periodic links and spatial spin, antiperiodic temporal spin,
$3\mid N$, $N\ge36$, $\beta=4/g^2=4\log N$, $|m|\le1/2592$,
both temporal placements and every leaf of the clovers, point probe,
full spatial sink and centered unit difference $\partial_0^c$.
At $t=N/3$, use the [signed window (1)–(6)](../november_majorana_transfer_20261201/wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a** and
[Ward secants (1)–(4)](../november_majorana_transfer_20261201/wilson_ward_secants_dec13.md)
**4d4076ae3516b42ea1f5d877a5e11deb2d3a573e**. Keep the
two independent integrations in each product of the full and
electric readouts $c_i,e_i$,

$$
 \begin{aligned}
 W&=c_1\partial_0^c c_1-c_2\partial_0^c c_2>0,\\
 \widehat\delta/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                  -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}                                                       \tag{1}
$$

In the November QCD [Apollo, Arbit, backs and destiny](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L19-L62)
**4249771c8b2369ed69cfdbdb041cf0beffdb3243**, the last two
divisions use positive distinct masses. For the single adjoint
the mixed determinant itself needs a lower bound.

Superscript $^\sharp$ means applying the same weighted sum of
earlier times in §2 to **each factor** of (1) separately, including
the centered differences, then forming the products. Cross terms
between distinct times are essential. $N,m,Z_N$ never change.
All estimates below hold uniformly for sufficiently large $N$.

* Earlier times through $C\sqrt{N\log N}$ suffice for
  $|P^\sharp-P|+|\widehat\delta^\sharp-\widehat\delta|
     \le C Z_N^2 g^4 N^{-24}$. For any fixed $0<\rho\le1/4$
  one can instead use $O_\rho(\log N)$ times up to $\rho N$
  with polynomial coefficient sum and inverse polynomial input
  precision. In either case, if
  $\max(|\widehat\delta|,|\widehat\delta^\sharp|)\ge
      \kappa Z_N^2g^4N^{-9}$ for fixed $\kappa>0$, then

$$
 \boxed{\displaystyle
 \left|\frac{NP}{\widehat\delta}
       -\frac{NP^\sharp}{\widehat\delta^\sharp}\right|
       \le C_\kappa N^{-5}.}                                         \tag{2}
$$

* There is a separate construction through $C N\beta^{-1/400}$
  allowing subexponential precision cost even at a **fixed**
  nonzero mass. With $h=\beta^{-1/200}$,

$$
 \boxed{\displaystyle
 \frac{|P^\sharp-P|+|\widehat\delta^\sharp-\widehat\delta|}{Z_N^2W}
      +\frac{|W^\sharp-W|}{W}\le e^{-2Nh}.}                           \tag{3}
$$

Thus a negative earlier-time combination $P^\sharp$ of magnitude
at least $2Z_N^2 W^\sharp e^{-2Nh}$ certifies a strictly negative
physical numerator. The sign of the combination at $m=-1/2592$
remains to be proved. In §4 a converse for general positive
reflected Gram measures shows why even exact sign information
at the presently controlled short times is insufficient by itself.

## 2. One polynomial for all the entries

Write $E_*=|\log(1+m)|$. Use either
$(\lambda,L)=(0,6\log N)$ or $(\lambda,L)=(E_*,Nh)$.
For a unit list of the eight outputs take its positive adjoint
two-weight measure $\mu$ in signed transfer energy $E$ with
the original spatial profile $N^{-3/2}$ and fields divided by $g$.
As in signed window §2 each reading divided by $g^2$ is a bounded
linear combination of integrals of $f_s(E)=e^{-sE}/(1+e^{-NE})$
by polarization, including the mixed reading. Write
$T=\lfloor N/2\rfloor$. We use

$$
 \int d\mu\le C,\qquad
 \int f_T\,d\mu\le C e^{-T(\lambda-L/N)},\qquad
 \int f_s\,d\mu\le C e^{-s(\lambda-L/N)}\quad(0\le s\le T).           \tag{4}
$$

The first is the two-weight bound. For $\lambda=0$ use $f_s\le1$.
At $\lambda=E_*$ use [restored law (3)](../november_majorana_transfer_20261201/wilson_power_propagation_dec13.md)
**0a4574d3e67749cd1001a4acce7f64757e2f7bab** at $T$ since
$4\beta^{-1/64}\le h$ eventually. The last bound follows by Hölder
from $f_s=f_0^{1-s/T} f_T^{s/T}$. This uses only the spectral
extension to time zero.

Choose an integer stride $q\ge1$ with $qL/N\le1/1024$. Set

$$
 \begin{aligned}
 b&=5+((t-5)\bmod q),\qquad n=(t-b)/q,\qquad
 d=\lceil4\sqrt{nL}\rceil,\\
 s_j&=b+qj,\qquad r=\lambda-32L/N .
 \end{aligned}
$$

Here $b\le q+4$, $n\ge N/(4q)\ge256L$ eventually, so $d<n$.
Take $T_k$ to be the first-kind Chebyshev polynomial, with
$T_k(\cos v)=\cos(kv)$. Use the ordinary power coefficients
$a_j$ given by

$$
 \sum_{j=0}^d a_j y^j =
 4^{-n}\left[\binom{2n}{n}
      +2\sum_{k=1}^d\binom{2n}{n-k}T_k(2y-1)\right].
                                                                        \tag{5}
$$

For any entry $A=c_i,e_i$ and $\ell=-1,0,1$, the prescription is

$$
 A^\sharp(t+\ell)=
 \sum_{j=0}^d a_j e^{-r(t-s_j)} A(s_j+\ell).
                                                                        \tag{6}
$$

Use the same two unit shifts for each difference. All clocks used
are at least four. No inversion of a moment matrix is needed.

At $d=n$ the right side of (5) is $y^n$, by expanding
$4^{-n}(e^{iv/2}+e^{-iv/2})^{2n}$ for $2y-1=\cos v$.
For $0\le y\le1$ the absolute tail is bounded by
$2e^{-d^2/n}\le2e^{-16L}$. Indeed the omitted mass is the
probability that $2n$ independent fair signs have sum of modulus
greater than $2d$. Each exponential moment costs
$\cosh u\le e^{u^2/2}$ by the power series. The two tails at
$u=d/n$ cost $2e^{-2du+nu^2}$. For $y>1$ every Chebyshev term
is nonnegative by $T_k(\cosh v)=\cosh(kv)$. The discarded
polynomial then belongs to $[0,y^n]$.

Take $y=e^{-q(E-r)}$. Then

$$
 \begin{aligned}
 f_{t+\ell}(E)&=e^{-r(t-b)} f_{b+\ell}(E)y^n,\\
 \sum_{j=0}^d a_j e^{-r(t-s_j)}f_{s_j+\ell}(E)
     &=e^{-r(t-b)}f_{b+\ell}(E)\sum_{j=0}^d a_j y^j .
 \end{aligned}
$$

On $E\ge r$ the integrated error by (4) is at most

$$
 2C e^{-16L-r(t-b)-(b+\ell)(\lambda-L/N)}
 \le C' e^{-t\lambda-5L},
$$

since $32(t-b)+b+\ell\le32t$. On $E<r$ the error is bounded by
the integral of the actual kernel. Using
$f_{t+\ell}=f_T e^{(T-t-\ell)E}$ gives

$$
 C e^{(T-t-\ell)r-T(\lambda-L/N)}
 \le C'e^{-t\lambda-4L},
 \qquad 32(T-t-\ell)-T\ge4N
$$

for large $N$. This includes all negative signed energies and
the region between zero and $r$ when $r>0$.

The same error bound permits imperfect inputs. The sum of absolute
power coefficients of $T_k(2y-1)$ is at most $7^k$ by the recurrence,
starting with $1,3$ and using $6\cdot7^{k-1}+7^{k-2}\le7^k$.
The weights multiplying these polynomials in (5) sum to at most one.
Hence errors at each $s_j+\ell$ of size at most
$7^{-d}e^{-s_j\lambda-16L}$ in units of $A/g^2$ contribute at most
$e^{-t\lambda-16L+32tL/N}\le e^{-t\lambda-5L}$ in (6).

For $q=1$ the largest time is at most $6+d=O(\sqrt{NL})$.
For fixed $0<\rho\le1/4$ take
$q=\lfloor\rho^2 N/(64L)\rfloor$. Eventually $q\ge\rho^2N/(128L)$,
$d\le1+4\sqrt{128/3}\,L/\rho$ and

$$
 s_d+1\le5+2q+4\sqrt{NLq/3}
        \le5+\rho^2 N/(32L)+\rho N/(2\sqrt3)\le\rho N .
$$

For $\lambda=0,L=6\log N$ this latter sum of absolute coefficients
in (6) is at most $7^d e^{32L/3}=N^{O_\rho(1)}$.
Each true entry in units of $g^2$ is bounded, and its approximation
error is at most $C e^{-4L}=C N^{-24}$ in these units.
Multiplying as in (1) proves the first product estimate.
Under either floor of §1 both determinants have magnitude at least
$(\kappa/2)Z_N^2g^4N^{-9}$ eventually. The two quotient error terms
are bounded by
$C_\kappa N(N^{-24}N^9+N^{-24}N^{18})$, proving (2).

## 3. Relative control at and below the free threshold

Now $\lambda=E_*$ and $L=Nh$. We first quantify the lower half of
[Wronskian rate (5)–(6)](../november_majorana_transfer_20261201/wilson_wronskian_rate_dec13.md)
**7de8f102acd04694f54dcfcd679f7b35ea09eb36**. For each of the
two full spin halves the positive reference density in spatial
momentum in signed window (6) is

$$
 \frac{3}{2b s_g s_f}
 \big[(\mathrm E+\mathrm B)s_f+2\mathrm B s_g
                      \ \pm A_f(\mathrm B-\mathrm E)\big].
$$

Here $b=1+m+H/2$ is the momentum expression of that formula,
independent of the time offset in §2. By its (8), for $v=|k|$
small the bracket is bounded below by
$2\min(\mathrm E,\mathrm B)s_f\ge c v^2 s_f$
because $|A_f|\le s_f$. Since $s_g\le Cv$, the density is
at least $cv$. Also $cv\le E_g+E_f-E_*\le Cv$. A shell
$\alpha h\le v\le 2\alpha h$ with fixed small $\alpha>0$
therefore gives mass at least $c h^4$ in a common interval
$[E_*+c_1 h,E_*+h]$ with fixed $c_1>0$.
The interval error from [spectral rate (1)](../november_majorana_transfer_20261201/wilson_spectral_rate_dec15.md)
is bounded by a constant times
$((1+\log\beta)/\lfloor\beta^{1/12}\rfloor)^{1/4}=o(h^4)$
since $1/48>4/200$. This applies separately to both halves
by summing their fixed diagonal lists. Both actual measures
retain mass at least $c' h^4$ there.

In the nonnegative Wronskian integral of the cited (6) restrict
both energies to this interval. The sum of the two hyperbolic
sines is at least $2c_1 h$, the image factor
$1-e^{-(N-2t)(E+E')}$ is at least $1/2$ eventually, and each
$f_t\ge e^{-t(E_*+h)}/2$. Thus

$$
                 W/g^4\ge c h^9 e^{-2t(E_*+h)} .                     \tag{7}
$$

By (4), each exact factor of (1) divided by $g^2$ is bounded
by $C e^{-tE_*+L/3}$. The factor error in §2 is at most
$C e^{-tE_*-4L}$. The sum of the three product errors in their
respective units $Z_N^2g^4,Z_N^2g^4,g^4$ is therefore bounded by
$C e^{-2tE_*-11L/3}$. Division by (7) gives
$C h^{-9}e^{-3L}\le e^{-2L}$ as claimed. At stride one the
input tolerance in §2 is at least $e^{-C N\sqrt h}$, since
$d,s_j\le C N\sqrt h$ and $E_*\le1/2591$.
This also quantifies the precision needed for (3).

## 4. How little short-time Gram data alone can decide

Here only consider the abstract class of finite positive
electric and magnetic Gram measures with spin reflection and
the two thermal weights of Ward secants §2. The full row is
their sum. We do **not** assert a realization by the Wilson
gauge integral. The following bound on that information class
includes a polynomial determinant floor.

Let $L$ now obey $L_0\le L\le N/4$ for a sufficiently large
absolute $L_0$. Even knowing the entire Gram matrices at every
integer time $0\le s\le D$ with $D\le\sqrt{NL}/256$ permits
three examples with **identical** data, common
$\widehat\delta/(Z_N^2g^4)\ge c N^{-9}$ at $t=N/3$,
and respectively zero, positive and negative $NP/\widehat\delta$,
the nonzero values having magnitude at least $c e^{-L/8}$.
Time zero here is the spectral extension. Unit differences
at interior times are then identical too. Thus $L$ fixed
gives a barrier even for deciding convergence to zero.
Taking $L$ a fixed multiple of $\log N$ gives the
$\sqrt{N\log N}$ order for inverse polynomial accuracy in
the largest earlier time, allowing exact input data.

For $1/2\le y\le1$ take the functions

$$
 H_s(y)=\frac{y^s-y^{N-s}}{1+y^N},\qquad
 G(y)=\frac N2(y^{-1}-y)\frac{y^t+y^{N-t}}{1+y^N}.
$$

We show $G$ has uniform distance greater than $e^{-L/8}$ from
the real span of the $H_s$, $0\le s\le D$.
Otherwise by finite dimensionality choose a polynomial $p$
of degree at most $D$ approximating in the form
$(p(y)-y^Np(1/y))/(1+y^N)$ to error at most $e^{-L/8}$.
Set $a=e^{-L/N}\ge3/4$, $M=\max_{[1/2,a]} |p|$.
The Chebyshev extremal bound gives for $x\ge a$

$$
 |p(x)|\le M T_D\left(1+\frac{2(x-a)}{a-1/2}\right)
         \le M e^{4D\sqrt{x-a}} .
$$

Indeed an excess at $x>a$ would allow a signed multiple of
$p$ of smaller supremum than one on the interval to match
the displayed Chebyshev polynomial at $x$. The difference
has a root between each pair of consecutive alternating
extrema and at $x$, exceeding its degree. Constants are immediate.
The exponential bound uses $\cosh u\ge1+u^2/2$.

For $y=e^{-v}$ in $[1/2,a]$ one has $1/y-a\le3v$.
It follows that

$$
 y^N|p(1/y)|\le M e^{-Nv+7D\sqrt v}\le M e^{-Nv/2}.
$$

Also $0\le G(y)\le4Nv e^{-Nv/3}\le e^{-L/8}$ for large $L_0$.
The assumed approximation gives
$M\le4e^{-L/8}+M e^{-L/2}$ and hence $M\le8e^{-L/8}$.
At $y=e^{-1/N}$ both arguments $y,1/y$ exceed or equal $a$
and lie within $3L/N$ of it. The approximant has magnitude
at most $16e^{-L/8+7L/256}$, whereas
$G(e^{-1/N})\ge(e^{-1/3}+e^{-2/3})/(1+e^{-1})>1/2$.
This proves the distance claim.

Consequently a real signed finite atomic measure $\nu$ on
$[1/2,1]$ of total variation at most one satisfies

$$
 \int H_s\,d\nu=0\quad(0\le s\le D),\qquad
 \int G\,d\nu\ge e^{-L/8}.                                           \tag{8}
$$

Indeed take the compact convex hull of the signed vectors
$\pm(H_0(y),\ldots,H_D(y),G(y))$. If the vector with last
coordinate $e^{-L/8}$ and all others zero were outside, a
strict separating linear functional would have positive last
coefficient since the hull contains zero. Dividing by this
coefficient gives an approximation contradicting the distance.
A finite convex combination yields (8).

Push $\nu$ to energies $E=-\log y$ and $E=\log y$ respectively
to give $\nu_+,\nu_-$. Do the same for $|\nu|$.
For the positive spin half take the full norm measure $\mu$,
electric norm measure $\mu_{\rm E}$ and real full–electric
inner product $\omega$ to be

$$
 \begin{aligned}
 d\mu&=N^{-4}(d\delta_{1/N}+d\delta_{-1/N}
                             +d|\nu|_++d|\nu|_-),\\
 d\mu_{\rm E}&=d\mu,\qquad
 d\omega=\tfrac12 d\mu+\xi N^{-4}(d\nu_+-d\nu_-),
                   \qquad \xi=0,\ \pm1/4 .
 \end{aligned}
$$

Here $\delta_{\pm1/N}$ denote unit point masses.
The density $d\omega/d\mu$ lies in $[1/4,3/4]$.
Thus the full and electric Gram matrix is positive and the
magnetic vector is the full vector minus the electric one,
with squared norm measure $2(d\mu-d\omega)$.
Reflect for the opposite spin half. One may place copies on
the two outputs with half the weight each and zero cross terms.
All Gram entries integrated against $f_s$ coincide for the
three choices through $D$, by (8), since
$f_s(-\log y)-f_s(\log y)=H_s(y)$.

Use $F_\pm,R_\pm,W_\pm$ of Ward secants (2). Symmetry gives
$F_+=F_-=F$, $R_+=R_-=R$ with
$cN^{-4}\le F\le4N^{-4}$ and $cN^{-5}\le R\le C N^{-5}$.
For the lower bounds use the pair $\pm1/N$, since
$\sinh E[f_t(E)-f_t(-E)]\ge0$ on the rest.
For the upper bound on $R$ use
$|\sinh E| f_t(E)\le |E|e^{-(t-1)|E|}\le C/N$.
The mixed differences are exactly

$$
 W_\pm=\frac R2\ \pm\xi N^{-5}\int G\,d\nu ,
$$

because the antisymmetric pair contributes
$\sinh E[f_t(E)+f_t(-E)]$ at $E=-\log y$ to the positive
difference and its negative to the opposite one.
Therefore

$$
 \begin{aligned}
 \widehat\delta/(Z_N^2g^4)&=2F(W_++W_-)=2FR,\\
 P/(Z_N^2g^4)&=2R(W_--W_+)=-4\xi R N^{-5}\int G\,d\nu,\\
 NP/\widehat\delta&=-2\xi N^{-4} F^{-1}\int G\,d\nu .
 \end{aligned}
$$

This proves the stated lower bound on the necessary maximum
time for this class. It leaves open the extra restrictions of the
actual integral. The [short-time signs (6)](../november_majorana_transfer_20261201/wilson_spectral_rate_dec15.md)
currently control only a power of $\beta$. The next required
input for (2) is a bound on the **weighted** products (6) at
the same mass and thermal period, including their determinant
floor. Neither (2) nor (3) supplies that input or proves a
regular physical zero.

[Exact finite diagnostics](check_wilson_add.py) test (5)–(6),
the signed thermal images and the Gram construction. The
approximation estimates and the separation argument are analytical.

Signed by OpenAI Codex GPT-6 /root/wilson_review, under Li Botao.
