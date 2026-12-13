# Nested choices of the reflecting planes for long matrix polynomials

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles. Input main
**46949282b1886f485cb50bfdb0db12561ae2159f**.

## 1. Statement

Use the original Wilson integral $I^\eta$ with periodic
gauge links, real spin seams $\eta$, negative Majorana
exponent, charge division by $\operatorname{Pf}(C)$, and
$Z_4$ with four antiperiodic signs. Keep every sufficiently
large integer side $N$, $V=N^4$, $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval, and the
whole cap $|m|\le1/2592$. Fix

$$
        s=\beta^{-221/220},\qquad 2\le L\le N,\qquad
                 1\le R\le L,\qquad sL^4\le1 ,
$$

where $L,R$ are integers. The following scalar factors
have supremum at most one on all links.

* For integer degree $1\le d\le R$, take one matrix
  element of $p(A)$, with $A$ a Hermitian contraction,
  $\deg p\le d$ and $\max_{[-1,1]}|p|\le1$. The two
  matrix vectors are fixed unit or smaller columns,
  each supported at one site. The matrix acts on a
  fixed number of coordinates per site. Its entries
  vanish beyond fixed distance $r$ and are polynomials
  in the real quaternion link coordinates of degree
  at most $\beta^{C_0}$ in a fixed cube at the starting
  site. Distance for cubes is the maximum cyclic
  coordinate distance. Different factors may use
  different contractions with the same fixed bounds.
* Allow any scalar link polynomial of the stated link
  degree on a fixed cube, counting it as $d=1$.
  Some of these, with bounded fixed multiplicity at
  each center, may be distinguished. For fixed
  $0<\nu<1$ require their modulus to be at most
  $\beta^{-100}$ whenever each fundamental face
  deficit $E_f=1-\operatorname{tr}_{\mathbf2} U_f/2$
  in their cube satisfies $E_f\le\beta^{-1+\nu}$.

For a product $P$ of $k$ factors, with $l$ distinguished,
let $d_i$ be the stated degrees. Hereafter all fixed
radii, fiber dimensions, powers $C_0$, the exponent
$\nu$ and the multiplicity bound may enter constants.
For $h$ ordered unit or smaller deterministic Majorana
rows $\lambda(r_j)$ each at one site and any fixed
$\epsilon>0$, we claim

$$
 \boxed{\begin{aligned}
 &\frac1{Z_4}\left|I^\eta\!\left[
                    P\prod_{j=1}^h\lambda(r_j)\right]\right|\\
 &\quad\le (C\sqrt\beta)^h\beta^{-60l}
  \exp\left[
        C k sL^4+
        \frac{C_\epsilon\log\beta}{L}
                  \sum_{i\ \mathrm{factors}}d_i^{1+\epsilon}
      \right].
 \end{aligned}}                                                       \tag{1}
$$

Here we require $L$ sufficiently large, independently of
list sizes. Zero and arbitrary repeated factors are allowed,
subject to the stated distinction rule. One can include
$p$ parallel transport entries of total path length
$\Lambda$ at extra cost $\exp(C(p+\Lambda/L))$ as in
[the path calculation, §2](wilson_shrinking_mass_dec13.md)
**7d138650ae1835598e391ad8628442637ecbe4b9**.
These entries use fixed unitary $SU(2)$ representations
of bounded dimension, unit or smaller endpoints, arbitrary
turns and repetitions counted in $\Lambda$.

The new point is the power $1+\epsilon$. A one-time
expansion at the first plane meeting a degree-$d$ cube
can cost order $d$ in the logarithm with probability of
order $d/N$. Instead we reveal the position of a cut
in stages, choosing terms before each further refinement.

## 2. Splitting the factors

Use [the coherent gluing and translated folds, §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
The finite gluing uses $m>-1$ as detailed in
[the open-color calculation, §2](wilson_straight_reflections_dec12.md)
**d4f62c93c370f7f14c65bad77694bb991abe225d**.
The November [raw_reflection and schwarz](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Squares.lean#L57-L106),
blob **54c559d296f3d93181a2b035994c0d4967a9f8da**, use
half-space support and invariance. To allow individual
colored factors here the gluing is before Gauss projection.
On a crossing link it splits $K G(g_-g_+)$ into
$G(g_-)K^{1/2}$ and $K^{1/2}G(g_+)$, with $K$ the
central gauge convolution and $G$ the joint unitary gauge
representation. A shared slice uses the positive square
root of its full spatial and Fock density between the
ordered annihilation and creation lists. The two-half
trace inequality gives two original reflected integrals
to powers $1/2$ in modulus. The spin is now antiperiodic
in this axis. Site rows, in the coherent basis of that
axis, have mean multiplicity one over the two outcomes.

Choose $r\ge1$ and $r_0\ge2$ large enough to bound
the hopping range and entry support respectively, also
covering the fixed cubes. Give a degree-$d$ factor
the cube of radius $rd+r_0$ about its start, recording
sites and link midpoints. A one-sided surviving factor
can be duplicated after a geometric reflection and
complex conjugation. This gives the allowed class
again. For a matrix use the same relabeling and link
substitution on the whole torus, including inversions of
reoriented links, and conjugate the polynomial, endpoints
and entries. The matrix stays a Hermitian contraction on
all link assignments. Its dependence within the recorded
cube is exactly the required reflected one.

Fix a power $M$ of two. For $d>1$ an entry of $p(A)$
can be expanded into sums of products of at most $M$
entries with individual degrees at most
$\lceil d/M\rceil$, total degree at most $d$, and
sum of absolute coefficients bounded by

$$
                           (2+d)^{C_M}.                              \tag{2}
$$

Indeed $p$ has at most $d+1$ Chebyshev coefficients of
modulus at most two by the cosine integral. For the
first-kind polynomials $T_j(\cos\theta)=\cos(j\theta)$
use

$$
     T_{2j}=2T_j^2-1,\qquad
     T_{2j+1}=2T_jT_{j+1}-T_1\quad(j\ge1)
$$

and stop at degree one or after $\log_2 M$ generations.
A constant term has only a scalar endpoint pairing of
modulus at most one. For matrix multiplication insert site
and fiber coordinates. There are at most $C(1+d)^4$
choices at each split by range, hence (2). A term with
first degree $j$ can put the second start no farther
than $rj$ from the first start. The sum of the degrees
does not increase. Consequently every new cube lies
inside its parent, including when the control is used
recursively on a chosen entry.

At degree one the entire scalar, including any affine
matrix entry, is a bounded polynomial on a fixed list
of at most $B_0$ links. To expand this scalar at the
actual plane let $\mathcal H$ be the restrictions to
$SU(2)$ of complex quaternion-coordinate polynomials
of degree at most $\lceil\beta^{C_0}\rceil$ with Haar
inner product. Its dimension $D$ is at most
$(1+\lceil\beta^{C_0}\rceil)^4$. Right translation
on it is a unitary representation since quaternion
multiplication is real linear. Evaluation at the identity
has norm $\sqrt D$. In fact the squared sum of an
orthonormal basis at any group point is invariant by
translation and integrates to $D$.

Expand in the product orthonormal basis on the links.
The coefficient vector has Euclidean norm at most one.
Each basis function divided by $\sqrt D$ is a matrix
entry between unit vectors by the evaluation formula.
Thus a scalar uses at most $B_0$ such entries in each
term and costs at most $D^{B_0}$ in absolute coefficient
sum. On a crossing link insert a basis between its two
half matrices, paying at most another $D$ per occurrence.
Both charges cost $C\log\beta$ in the logarithm per
degree-one factor. All equalities of polynomial functions
in Haar norm hold pointwise by continuity and full support.

Call the resulting single-link entries elementary.
At later cuts an elementary entry needs expansion only
on a bisected link. The cost is at most $\log D$ then.
After gluing use the product of the two retained copies
with one inverted as new Haar link, and one auxiliary
Haar variable on that bond. At fixed auxiliary variable
one copy is constant of modulus at most one. The other
is an entry of the new link or inverse with a unitary
absorbed in an endpoint. The same change is used for
the whole bond. Take the supremum over auxiliary variables
after the triangle inequality. Thus one occurrence remains
per crossing occurrence in each outcome. A noncrossing
entry occurs twice or zero times, including the choice of
one side for tangential links on a shared slice.

## 3. Revealing one translated cut

Consider one step along one axis. The first mirror lies
at a link midpoint in this direction. Label the $N$ possible
translations by integers modulo $N$. The second mirror
is $N/2$ farther on the continuous circle. This includes
a shared slice on every odd torus. A band of size $W$
means $W$ consecutive choices of the first translation,
including their corresponding opposite mirrors.

Let $W_0$ be the least power of $M$ at least $R$.
Take a uniformly translated band of size $W_0$.
At each following refinement choose one of its $M$
equal consecutive subbands uniformly and independently
given the band. Stop at size one. The final translation
is uniform. A band at every fixed earlier level is
uniformly translated as well. We have $W_0\le MR<N/4$
eventually, since $M$ is fixed and $R\le L$.

Start a degree-$d$ occurrence at the first level of
size $W$ with $d\le W<Md$. This depends only on its
degree before the step. Its first test succeeds if
some mirror of some choice in the band meets its
recorded cube. A failed test sets this occurrence
aside intact for the final gluing. If successful at
$W>1$, split as in (2), with a single unchanged
child for degree one. Test the children at the
next chosen band in the same manner. Their degrees
are at most $W/M$. A successful test at size one
expands the degree-one scalar into elementary entries
as in §2. Thus every remaining unexpanded cube lies
on one side and misses both final planes. The original
distinguished occurrences have $d=1$ and lose the
distinction only on an actual hit. Previously elementary
entries use only the final plane.

Here is the order of maximization. At a band with
$W>1$ expand the indicated factors in the **uncut**
integral, with its present list of other insertions.
Charge the product of their absolute coefficient sums
and choose one term maximizing the modulus of the
resulting uncut integral. Only then choose the next
subband. In particular, for each current band this
bounds the old log modulus by the paid logarithm and
the log modulus of this one term. It holds irrespective
of the next subband, so averaging the subsequent
inequalities is legitimate. At the singleton use
the degree-one, elementary and path expansions followed
by the two-half inequality, maximizing the product of
norms before a fair choice of half. The variables in a
reglued bond can be maximized in that outcome before
the next independent step. All log inequalities can
be taken in $Z_4$ units. A vanishing input needs no
bound. For a nonvanishing input a maximizing term
has positive modulus, and a maximizing product of
the two norms has both norms positive.

For one original degree $d$, the probability of
a successful first test is at most $C M d/N$. Indeed
the set of band starts for a hit is contained in two
cyclic intervals of at most $W+2(rd+r_0)+4$ integers
each. At every successful node of size $W>1$, each
chosen child can hit at most $C_*$ of the next $M$
subbands, where $C_*$ is **independent of $M$**.
In fact the two intervals of translations hitting
that child have length at most $2(rW/M+r_0)+4$
each and subband size is $W/M\ge1$. Cutting the two
cyclic intervals at the band ends only adds a bounded
number of end pieces. One can take
$C_*=32(1+r+r_0)$. There are at most $M$ children.
By conditional expectation the mean successful count
at the next level per successful node is at most
$C_*$. Children use the same random choice. No
independence between their hits is required.

The depth from this first test is $\log_M W$.
Choose the fixed power $M$ so that
$\log_M C_*<\epsilon$. Summing the geometric bound
and using (2) and $d\le L\le \beta^{221/880}$ gives

$$
 \begin{aligned}
 \mathbb E(\text{number of successes from this occurrence})
     &\le \frac{C M d}{N}
           \sum_{0\le j\le\log_M W\ \mathrm{levels}} C_*^j
       \le \frac{C_\epsilon d^{1+\epsilon}}N,\\
 \mathbb E(\text{log cost from this occurrence})
     &\le \frac{C_\epsilon\log\beta}{N}d^{1+\epsilon}.
 \end{aligned}                                                       \tag{3}
$$

This bound is conditional on the list before the step.
In particular a smaller starting degree waits for its
own level. Its first test still has the uniform marginal
law, since no earlier maximization splits that occurrence
and all later band draws follow their prescribed laws.

## 4. Iteration in four axes

At the beginning of a step use the sum

$$
      \sum_{i\ \mathrm{current\ nonelementary\ factors}}
                      d_i^{1+\epsilon}
           +\frac{\#\{\mathrm{elementary\ occurrences}\}}{B_0}.
$$

Through a split the first sum cannot increase since
$\sum_{j\ \mathrm{children}}d_j\le d$ and
$1+\epsilon\ge1$. At a final expansion at most $B_0$
elementary occurrences replace one unit before splitting
crossing bonds. A crossing uses the one-occurrence rule
after gluing. Every other piece has mean multiplicity
one over the fair reflection. Thus the conditional mean
of the next sum is at most the initial one. An elementary
entry is cut with probability at most $2/N$. Apply (3)
and sum over $\lceil N/L\rceil$ independent steps per
axis to bound the total mean log price of scalar
expansions by

$$
                \frac{C_\epsilon\log\beta}{L}
                   \sum_{i\ \mathrm{initial\ factors}}d_i^{1+\epsilon}.
                                                                         \tag{4}
$$

All potential exceptions have fixed radii. An intact
distinguished factor is lost to expansion with conditional
probability at most $C/N$ at each cut and otherwise has
mean multiplicity one. The distinct retained centers
in an interior and their reflected copies are disjoint.
Consequently the final count $l'$ has the same fixed
multiplicity bound and $\mathbb E l'\ge(1-C/L)l$.
The mean final row count is $h$. The basis changes
once per axis at at most $\sqrt{12}$ per row therefore
cost $C h$ in the mean logarithm.

The probability of any terminal insertion from these
initial factors and rows is at most

$$
                     C(k+h)L^4/V .                                   \tag{5}
$$

Indeed every split stays in its parent footprint.
Duplicating a surviving piece by reflection places
the two copies inside the inverse image of this
footprint under the fold to the retained half.
A crossing bond is recorded by its fixed midpoint.
Consequently any final insertion projects into an
initial footprint under the composed folds. By
[the arc estimate (6)](wilson_random_reflections_dec12.md)
in each axis the image has mean length at most
$8+32L$ and is invariant in law under integer
translations. Its probability of meeting an initial
projected interval of length at most $2(rR+r_0)$
is at most $C L/N$. The four sequences of final
planes and fair sides are independent across axes,
irrespective of the polynomial choices. This proves
(5) on both parities.

For the optional transports §2 of the path calculation
applies unchanged. Split only at the final mirrors.
The total length has nonincreasing mean, the expected
log price over all steps is at most $C\Lambda/L$, and
covering the initial paths by at most $p+\Lambda/L$
cubes of radius $2L+2$ adds at most
$C(p+\Lambda/L)L^4/V$ to (5).

## 5. Returning to the signed normalization

All terminal integrals have four antiperiodic signs.
Use [the clipped second moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**
with floor $1/\beta$. In units of $Z_4$ the pure second
moment of the clipped vacuum including the pure partition
is at most $e^{CVs}$. At every field it dominates the
absolute row coefficient after paying $\beta^{h'/2}$
for $h'$ terminal rows, by the complementary Pfaffian
estimate including singular histories.

Under the pure law the squared product of distinguished
factors has mean at most
$(\beta^{-200}+e^{-c\beta^\nu})^{l'}$. Indeed the proof
of [the joint tail (6)–(7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c586bac8966f82d21b9365d599356f3cf5d40e4a/n1/research/november_majorana_transfer_20261201/wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**
uses only the fixed cube, bounded multiplicity and the
threshold $\beta^{-1+\nu}$. All other scalar and transport
entries are bounded by one. Cauchy–Schwarz bounds the
terminal modulus in $Z_4$ units by

$$
           e^{CVs}\beta^{h'/2}\beta^{-99l'}
$$

eventually for a nonempty list. An empty list costs
exactly one. Apply (5) including the path term to the
log pressure. Its mean cost is at most
$C(k+h+p+\Lambda/L)sL^4$. Combine (4) with the row,
transport and distinction estimates. Choose $L$ large
enough for $99(1-C/L)\ge60$. This gives (1).

In particular take any fixed $0<\alpha<221/880$,
$R\le C\beta^\alpha\log\beta$,
$\alpha(1+\epsilon)<\ell<221/880$, $L=\lfloor\beta^\ell\rfloor$.
Then both $sL^4$ and $R^{1+\epsilon}\log\beta/L$ tend to
zero. The exponential price in (1) is at most $e^{\delta k}$
eventually for every fixed $\delta>0$. This applies to
all normalized steps in (5) of the site-potential proof.

[Exact checks](check_wilson_nested_cuts_dec13.py) test
the splitting identities, translated bands, conditional
counts and gluing on even and odd periods.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
