# The scalar mass coefficients seen by each ordinary overlap degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

## 1. Coefficients in the physical contact units

Keep [contact norm (1)–(4)](overlap_contact_norm_dec13.md)
**f9921d0b30d1b33cee589d0f434ef490b15dbc20** with the full massless adjoint
half overlap, positive Majorana exponent, original gauge
collar $d\mu_\beta$, periodic links and spatial spin,
antiperiodic time and the original auxiliary division.
Take $N=32\cdot3^i$ and any ternary width
$1\le b\le N/32$. Test any nonempty set of terminal
sites with all their spin and color rows. The
remaining source arguments are zero and all fields
stay integrated. Let $2R$ be the number of tested
coordinates and $Q$ the corresponding rows of the
prescribed transport $Q_b$. Thus $R$ is six times
the number of tested sites. Set

$$
               s_b=(1+b^{-1})/2,\qquad x_b=1/(b s_b).
$$

Use unit weights on these tags in the undivided
ordinary source $F$ of $\chi_b$ and its exact
contact Gaussian $G$. Denote the Hilbert coefficient
norm by $\|\cdot\|_1$. The degree $2a$ contact has
norm $s_b^a\sqrt{\binom R a}$ for $0\le a\le R$.
At fixed links define the nonnegative scalars
$u_j$ by the original doubled mass insertion

$$
        p(t x_b Q^T Q)
          =\sum_{\substack{0\le j\le R/2\\{\rm mass\ orders}}}
                   u_j t^{2j},\qquad u_0=p_0 .
$$

Set $u_j=0$ outside the displayed range.
Let $D_j(a)$ be the probability that a uniformly
chosen size-$a$ subset of $R$ pairs contains $j$
specified pairs. Thus

$$
 D_j(a)=\frac{\binom{R-j}{a-j}}{\binom R a}
       =\prod_{i=0}^{j-1}\frac{a-i}{R-i}
                     \quad(0\le j\le a),\qquad
 D_j(a)=0\quad(a<j\le R).
$$

Use $\langle\ ,\ \rangle$ for the coefficient inner
product, conjugate linear in the first entry, and
$[\ ]_{2a}$ for projection to that tag degree. Then

$$
 \boxed{\begin{aligned}
 \frac{\|[F]_{2a}\|_1^2}{s_b^{2a}\binom R a}
   &=\sum_{\substack{0\le j,k\le R/2\\{\rm mass\ orders}}}
                D_{j+k}(a)u_j u_k ,\\
 \frac{\langle [G]_{2a},[F]_{2a}\rangle}{s_b^{2a}\binom R a}
   &=\sum_{\substack{0\le j\le R/2\\{\rm mass\ orders}}}
                       D_{2j}(a) u_j .
 \end{aligned}}                                                      \tag{1}
$$

In particular the first ratio increases weakly with
$a$ at every field, from $p_0^2$ to $p(x_b Q^T Q)^2$.

For the proof, apply contact norm (1) at common weight
$w$ and put $z=s_b^2w^4$. In that formula $H=\sqrt z$
on these slots. The mass in the norm is
$x_b\sqrt{z/(1+z)}$ and that in the inner product
is $x_b z/(1+z)$. The two generating polynomials are

$$
 \begin{aligned}
 \sum_{a\ {\rm tag\ pair\ counts}} w^{4a}\|[F]_{2a}\|_1^2
    &=\sum_{j,k\ {\rm mass\ orders}}
                   u_j u_k z^{j+k}(1+z)^{R-j-k},\\
 \sum_{a\ {\rm tag\ pair\ counts}} w^{4a}
                  \langle [G]_{2a},[F]_{2a}\rangle
    &=\sum_{j\ {\rm mass\ orders}}
                   u_j z^{2j}(1+z)^{R-2j}.
 \end{aligned}
$$

Take the coefficient of $z^a$. The powers of
$s_b$ in (1) follow from $w^{4a}=z^a/s_b^{2a}$.
In particular this argument does not invert a
massless vacuum, even at the lowest nonzero degree.

## 2. Which orders enter an error

Subtract the exact contact by setting
$E_a=\|[F-p_0G]_{2a}\|_1/(s_b^a\sqrt{\binom R a})$.
Then

$$
 \boxed{\begin{aligned}
 E_a^2={}&
   2p_0\sum_{\substack{1\le j\le R/2\\{\rm mass\ orders}}}
                     (D_j(a)-D_{2j}(a))u_j\\
    &+\sum_{\substack{1\le j,k\le R/2\\{\rm mass\ orders}}}
                     D_{j+k}(a)u_j u_k .
 \end{aligned}}                                                      \tag{2}
$$

Every displayed summand is nonnegative. For fixed
$a\ge1$ let $d=\lfloor a/2\rfloor$. Define

$$
 \begin{aligned}
 T_a={}&\sqrt{\frac{a(R-a)}{R(R-1)}p_0u_1}
     +\sum_{\substack{1\le j\le d\\{\rm mass\ orders}}}
                     (a/R)^j u_j\\
     &+\mathbf1_{\{a\ {\rm odd},\ a\ge3\}}
                     (a/R)^{a/2}\sqrt{u_d u_{d+1}} .
 \end{aligned}
$$

There are positive constants depending only on $a$
such that, independently of the rank, fields and
blocking width,

$$
                     c_a T_a\le E_a\le C_a T_a .                     \tag{3}
$$

Indeed for $0\le j\le a$ one has
$(a!/a^a)(a/R)^j\le D_j(a)\le(a/R)^j$.
Use $D_1(a)-D_2(a)=a(R-a)/[R(R-1)]$.
Each square of a remaining term occurs up to these
bounds in the second line of (2), using $j=k$
or $j=d,k=d+1$. The sum contains a bounded number
of terms at fixed $a$. This proves the lower bound.

For the upper bound use the consecutive support and
log concavity of the sequence $u_j$ by
[exterior marks §3](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**,
also allowing the identically zero polynomial.
At fixed total $j+k=l$,
$u_j u_k\le u_{\lfloor l/2\rfloor}u_{\lceil l/2\rceil}$.
For the first line of (2) at $j\ge2$ use this with
the two indices $0,j$. Thus after the $l=1$
term, every contribution is bounded by a constant
times a square from $T_a$ or a product of adjacent
summands there. For odd $l<a$ take the two adjacent
integer orders. For odd $l=a$ take the last term.
This proves (3) also on fields where $p_0=0$.

For example, the order $a=1$ tests only the mixed
quantity $\sqrt{p_0u_1}$. The order $a=2$ also
tests $u_1$ itself. At $a=3$ the new requirement
is the mixed quantity $\sqrt{u_1u_2}$. This distinction
persists after integration. The integral of a mixed
quantity is taken on the **same** gauge field.

## 3. High modes with a cost proportional to the observed degree

For any $0<h\le1$ write $\Pi_h$ for the spectral
projection of $|D|=(D^\dagger D)^{1/2}$ through $h$.
Use the undivided splitting of
[massless visibility (4)–(5)](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**. Thus
$F_h$ keeps the original contact and uses the doubled
source for $D\Pi_h+(1-\Pi_h)$, including the high
vacuum product of one squared singular value per high
quartet. All low modes and the original gauge law
are retained. The omitted quadratic is restored by

$$
 \begin{aligned}
      F&=\exp(\eta^T B\eta/2) F_h,\\
      B&=b^{-1}Q(D^{-1}-1)(1-\Pi_h)Q^T C^{-1},\qquad
                    \|B\|_{\rm op}\le1/(bh),
 \end{aligned}
$$

where $C$ is the charge and the inverse acts only
on the high subspace. Equations (1)–(3) apply also
to $F_h$, using the correspondingly restricted
$u_{j,h}$ with the high scalar included. In particular
$u_{0,h}=p_0$.

Put $N_a(F)=\|[F]_{2a}\|_1/(s_b^a\sqrt{\binom R a})$.
For **all** $a\le R$ simultaneously,

$$
 \boxed{\begin{aligned}
 N_a(F-F_h)&\le [(1+x_b/h)^a-1]\min(N_a(F),N_a(F_h)),\\
 (1+x_b/h)^{-a}N_a(F_h)&\le N_a(F)
                         \le(1+x_b/h)^a N_a(F_h).
 \end{aligned}}                                                      \tag{4}
$$

To prove this, split the skew $B$ into orthogonal pairs
by unitary congruence as in exterior marks §2.
Each pair amplitude has modulus at most $1/(bh)$.
Multiplication by $\eta^T B\eta/2$ from degree
$2j-2$ to $2j$ has norm at most

$$
                     \frac{\sqrt{j(R-j+1)}}{bh}.                     \tag{5}
$$

Indeed a given output can have at most $j$ complete
pairs removed, so Cauchy–Schwarz costs $j$ in the
squared norm. After summing outputs a given input has
at most $R-j+1$ unused pairs since $2j-2$ distinct
tags occupy at least $j-1$ pairs. The unitary change
on every degree leaves these Hilbert norms unchanged.

The ratio of the two contact divisors from input to
output is $s_b^{-1}\sqrt{j/(R-j+1)}$.
Thus each multiplication costs $j x_b/h$ in these
units. Iterate and divide by the factorial from the
exponential series to obtain

$$
    N_a(F-F_h)\le
    \sum_{\substack{1\le l\le a\\{\rm high\ pair\ insertions}}}
             \binom a l (x_b/h)^l N_{a-l}(F_h).
$$

Use monotonicity in (1). Inverting the exponential
uses just $-B$, so the same argument with $F$ in
place of $F_h$ applies. This proves both lines of (4).

## 4. Integrated reading

Let $\mathcal N_a(F)=Z_0^{-1}\int N_a(F)\,d\mu_\beta$
with the massless partition $Z_0$. By (1)
$\mathcal N_a(F)\ge1$. If $a x_b/h\to0$,
the ratio of $\mathcal N_a(F)$ and $\mathcal N_a(F_h)$
tends to one by (4), even for growing $a,R$.
At bounded $\mathcal N_a(F_h)$ the integrated
error of deleting the high quadratic tends to zero
in the displayed contact units, including against
measurable unit dual tests. Conversely bounded
integrated error from $p_0G$ implies bounded
$\mathcal N_a$ by triangle inequality. For fixed
$a$ the necessary and sufficient condition for
bounded error or for vanishing error is therefore
boundedness or vanishing, respectively, of

$$
            \frac1{Z_0}\int T_a\,d\mu_\beta ,
$$

using either set of scalar coefficients when
$a x_b/h\to0$. Indeed the two contact terms agree
and the absolute difference is controlled by (4).
This uses the exact size of the physical contact,
which can itself grow with the rank. At fixed
resolution the divisors at every fixed order are
bounded above and away from zero. No bound on the
remaining low integrals has been assumed or proved.

[Exact checks](check_overlap_ordinary_degrees_dec13.py)
test both generating polynomials, contact subtraction,
mixed adjacent orders, zero-vacuum terms, high-pair
multiplication and the reverse estimate.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
