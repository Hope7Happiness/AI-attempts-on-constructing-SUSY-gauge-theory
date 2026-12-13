# A large terminal normalization forces a separated set of physical pair amplitudes

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. Fields and ordered amplitudes

Use the thermal adjoint half overlap $D$ with positive Majorana
exponent, periodic links and spatial spin, antiperiodic time
spin and original gauge collar $d\mu_\beta$. Keep $N=32b$,
$b=3^j\ge3$, $\beta/\log N$ in a compact positive interval,
$r=12\cdot32^4$, $R=r/2$, $x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$.
Use the [original two mass polynomial (1)–(4)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1** at terminal and
complementary masses $x_b s,x_b t$ with transported rows $Q_b$.
At links $U$ let $H_U(s,t)$ have gauge integral $H_b(s,t)$.
Its nonnegative monomials have powers $A,B$ with $A\le R$
and $A+B$ even, also at vacuum-null fields. Write

$$
     L_0=\log\frac{H_b(1,0)}{Z_0},\qquad Z_0=H_b(0,0).
$$

Thus the physical top in vacuum units is $s_b^R e^{L_0}$.
Use the [homogeneous calibration (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**,
$m_0=x_b u$ with $\mathbb E_{u,u}(A+B)=1$.
It has $0<u<1$, $Z_{m_0}=H_b(u,u)\le2Z_0$ at large $N$.

At uniform positive mass $m$ keep $D_m=D+m(1-D)$ and
the physical ordered terminal covariance with charge $C$
and all contacts from [positive parity (3)–(5)](overlap_positive_parity_dec13.md)
**f5797f932f97a270f5c3004fd7a3e1e85243bf88**,

$$
 \begin{aligned}
   B_m&=Q_b(1-D)D_m^{-1}Q_b^T,\\
   \Sigma_m&=-s_b[1+(1-m)x_b B_m]C^{-1}.
 \end{aligned}
$$

The singular values of $\Sigma_m$ occur in pairs by skewness.
List them in nonincreasing order once per pair as
$\ell_1(m),\ldots,\ell_R(m)$ and set $\ell_{R+1}(m)=0$.
For $p_m=\operatorname{Pf}(C D_m)>0$ on the fine space,
the maximum modulus of the undivided physical word on
$2j$ ordered unit terminal rows is
$p_m\prod_{i=1}^j\ell_i(m)$ by the skew pair decomposition
in [the all-width proof §3](overlap_all_width_pair_bounds_dec13.md)
**ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd**.
In detail the leading skew blocks attain the product.
For the upper bound square the word modulus after dividing
by $p_m$. The absolute determinant of the compression is
at most the norm of the $2j$th exterior power of $\Sigma_m$,
since the two exterior row volumes are at most one by
Hadamard. This norm is the square of that product.
Thus the amplitudes refer to successive word degrees.

## 2. The necessary spectral separation

Suppose $L_0$ is sufficiently large depending only on $R$.
Put

$$
                 d=\frac{L_0}{16R(R/2+1)} .
$$

There exist an even $2\le k\le R$ and two numbers satisfying

$$
 e^{-L_0/(2R)}\le s_-<s_+\le e^{-L_0/(4R)},\qquad
                          s_+/s_-=e^{2d}.                            \tag{1}
$$

There is **one event** of probability at least $1-C_r e^{-d}$
in every gauge law with density $H_U(s,t)/H_b(s,t)$ against
$d\mu_\beta$ for $s_-\le s\le s_+$, $0\le t\le u^R$.
On this event simultaneously for every $0<m\le x_b u^R$,

$$
 \boxed{\displaystyle
       \ell_k(m)\ge\frac{1}{12r s_-},\qquad
       \ell_{k+1}(m)\le\frac{1+4r}{s_+}.}                            \tag{2}
$$

In particular the first $k$ amplitudes grow at least as
$e^{L_0/(4R)}/(12r)$ and, when $k<R$, their ratio to the
remaining amplitudes is at least $e^{2d}/[12r(1+4r)]$.
The event has the same probability lower bound in the
normalized pure terminal degree-$k$ gauge coefficient
law constructed below. This is not a probability estimate
in the untilted homogeneous gauge law. The operators
$B_m,\Sigma_m$ themselves use the homogeneous mass.
They require no inverse at zero mass.

## 3. A degree dominating on a logarithmic interval

For even $0\le i\le R$ put $h_{i,U}=[s^i]H_U(s,0)$
and $h_i=\int h_{i,U}\,d\mu_\beta$. Consider the upper
envelope of the affine functions
$\log(h_i/Z_0)+i x$ with $h_i>0$, where $x=\log s$.
There are at most $R/2+1$ pieces since slopes can only
increase. In the interval from $-L_0/(2R)$ to $-L_0/(4R)$
one piece has length at least $4d$. Take a closed central
interval of length $2d$ with both ends at distance at least
$d$ from the ends of that piece inside the given range.
This gives (1). The winning slope $k$ differs by at least
two from any other. The difference of affine functions
is nonnegative on the piece. Thus on the selected interval

$$
 h_i s^i\le e^{-2d} h_k s^k\quad(i\ne k),\qquad
 H_b(s,0)\ge s^R H_b(1,0)\ge e^{L_0/2} Z_0 .                         \tag{3}
$$

This excludes $k=0$ for large $L_0$. It also gives
$h_k s^k\ge e^{L_0/2}Z_0/[1+(R/2)e^{-2d}]$.

For $B>0$ the parity restriction gives $A\le(R-1)B$.
Thus on $0\le t\le u^R$, $0\le s\le1$,

$$
       s^A t^B\le u^{A+B},\qquad
       H_b(s,t)-H_b(s,0)\le H_b(u,u)-Z_0\le Z_0 .                   \tag{4}
$$

Together (3)–(4) show
$0\le H_b(s,t)/(h_k s^k)-1\le C_r e^{-2d}$ throughout
the indicated rectangle of (1) and $0\le t\le u^R$.

Let $\nu_k$ be the gauge probability with density $h_{k,U}/h_k$.
At $h_{k,U}>0$ set
$E_U(s,t)=H_U(s,t)/(h_{k,U}s^k)-1$.
Its expectation under $\nu_k$ is at most $C_r e^{-2d}$
since at the zeros of $h_{k,U}$ all discarded terms
in the upper estimate are nonnegative.
Use the event $h_{k,U}>0$ and
$E_U(s_\pm,u^R)\le e^{-d}$ at both endpoints.
Markov's inequality gives its stated probability
under $\nu_k$. Under each tilted law the probability
of any event differs from $\nu_k$ by at most
$C_r e^{-2d}$, since the term $(A,B)=(k,0)$ gives
exactly the component $\nu_k$ with weight
$h_k s^k/H_b(s,t)$. This includes all contributions
from fields with $h_{k,U}=0$.

At each field of the event, $E_U$ is increasing in $t$
in the weak sense and convex in $\log s$ by nonnegativity.
Hence it is bounded by $e^{-d}$ everywhere in the rectangle.
For every complex $y$ with $s_-\le |y|\le s_+$,

$$
      |H_U(y,t)-h_{k,U} y^k|\le e^{-d} h_{k,U}|y|^k .               \tag{5}
$$

The entire annulus is free of roots. The number of roots
inside the inner circle is exactly $k$ with multiplicities,
since adding the remainder times a parameter from zero to
one leaves the winding number on that circle unchanged.

## 4. From polynomial roots to singular amplitudes

For $w=m/x_b\in(0,u^R]$ use positive parity (4),

$$
       H_U(y,w)=p_m
          \prod_{i=1}^R(1-m\xi_i+x_b y\xi_i).
$$

The $\xi_i$ are eigenvalues of $B_m$, once per algebraic
pair. A nonzero one gives the root $w-1/(x_b\xi_i)$.
Moreover $H_b(1,0)\le u^{-R}H_b(u,u)$ gives
$w\le2e^{-L_0}\le s_-/2$ for large $L_0$.
Thus exactly $k$ paired entries come from the inner
roots and have $x_b|\xi_i|\ge1/(s_-+w)$.
The others satisfy $x_b|\xi_i|\le1/(s_+-w)$.

To pass to singular values retain accretivity,
$\operatorname{Re} B_m\ge m B_m^\dagger B_m\ge0$,
from positive parity (3). The following elementary
bound avoids diagonalizing a nonnormal compression.
For a complex accretive matrix of size $n$ with
eigenvalues bounded in modulus by $K$, the operator
norm is at most $2nK$. In unitary triangular form the
diagonal is bounded by $K$. Positivity of each two by
two principal Hermitian part bounds every strict upper
entry by $2K$. Use the Hilbert–Schmidt norm. On any
invariant subspace the restriction stays accretive.
Its inverse, if it exists, also is, by congruence.
Apply this to both spectral subspaces.

Take the invariant subspace of $x_b B_m$
with the $2k$ large eigenvalues. The inverse on it
has norm at most $2r(s_-+w)$. On the invariant subspace
of the other $r-2k$ eigenvalues the direct norm is at
most $2r/(s_+-w)$. These subspaces are the sums of
the corresponding generalized eigenspaces and need
not be mutually orthogonal. Singular min–max tests
them separately. Since $s_b\ge1/2$, $1-m\ge1/2$ and

$$
 [1+(1-m)x_b B_m]^\dagger[1+(1-m)x_b B_m]
       \ge 1+(1-m)^2 x_b^2 B_m^\dagger B_m ,
$$

one obtains $\ell_k(m)\ge1/(12r s_-)$.
On the small subspace use the triangle inequality to
obtain $\ell_{k+1}(m)\le1+4r/s_+$, also immediate if
$k=R$. This proves (2).

[Exact checks](check_overlap_spectral_interval_dec13.py)
test the affine separation, uniform complementary
bound, root counts, and nonnormal singular estimates.
The result does not exclude the stated event on the
physical law or prove uniform terminal normalization.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
