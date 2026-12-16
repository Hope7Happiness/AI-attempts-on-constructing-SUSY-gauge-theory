# Signed Wilson products with gauge dependence on growing rectangles

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Hypotheses and conclusion

Keep [the products of full cells §1](wilson_full_cells_dec15.md)
**fb43f6125c0b54d4362ebb291d9676814ad0f26f**
and the [enlarged link supports of logarithmic boxes §1](wilson_logarithmic_boxes_dec15.md)
**7da12840a9d2898e0dc158ce63a32a69d49073c3**.
Thus $I^\eta$ is the signed Wilson–Majorana integral
with negative exponent, original charge divisor,
periodic gauge links and any of the sixteen real
spin signs. Use $Z_4$ with all antiperiodic signs.
Take any large integer $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval and $\ell=1+\log\beta$.
Use $H$ the largest power of two at most $\beta^{1/12}$.
For $u=|m|>0$ keep

$$
 \beta u^2\le C_*,\qquad \beta u^2 H/\ell\to\infty,\qquad
                         r=\lceil u^{-1/2}\rceil .
$$

Let $s$ be a power of two, $R$ the integer degree cap
and $L$ an integer cell length in bonds, satisfying

$$
 \begin{gathered}
 1\le s\le\beta^{1/32},\qquad R\ge s,\qquad H\mid L,\\
 \max(8r,R s^4\ell^5)\le L,\qquad L^4=o(\beta^{441/220}) .
 \end{gathered}                                                       \tag{1}
$$

The following are the precise changes to the two
product hypotheses above.

* The ordinary single-cube polynomials and the entries
  of the Hermitian contractions may use link radius
  $C_0 s$. Keep fixed hopping range $r_1$, fixed
  fiber dimension, degree per entry bounded by a
  fixed power of $\beta$, and the unit bounds in
  full cells. Record a degree $d$ on a cube of
  radius $r_1 d+r_0$ with $r_0=\lceil C_0s\rceil+2$.
  Count a single-cube polynomial with degree one for
  support purposes. End columns for matrix entries
  are deterministic unit or smaller single-site
  columns.
* A factor left intact until first hit uses a cube
  of radius at most $C_1 R$. Keep the first expansion
  into products of a bounded number of ordinary
  factors inside that cube, with sum of absolute
  coefficients bounded by a fixed power of $\beta$.
  Its modulus is at most a product of $1+\beta^a Q_i$
  with fixed $a\ge1$. Each listed $Q_i$ lies in
  $[0,1]$, has link degree bounded by a fixed power
  of $\beta$ and uses a listed cube of radius at
  most $r_0$ in the parent. The listed cubes have
  bounded total overlap over the word. The list
  can be empty.
* Use $D=100(a+100)$ and require $Q_i\le\beta^{-D}$
  off a corresponding exceptional event. On **regular**
  comparison tori of side $nL$ for even $n$ with
  $\beta/\log(nL)$ in the compact range, enlarged
  slightly, require the following. Any $j$ translated
  or reflected listed occurrences with site overlap
  at most sixteen times the prescribed bound have

$$
  \mathbb P_{\rm g}(\text{all }j\text{ exceptions})
                                        \le \beta^{-4Dj}.           \tag{2}
$$

Here translations and reflections transport both
test and event, inverting reversed links. Occurrences
can be repeated within the overlap bound. No
probability estimate on an irregular comparison
array is required.

For $P$ a product of $k$ ordinary or initially
intact factors, also allow $p$ fixed-endpoint
transport entries of total length $\Lambda$ as in
full cells. For every fixed $\epsilon>0$ and $h$
ordered deterministic unit or smaller site rows,

$$
 \boxed{\displaystyle
 \frac1{Z_4}|I^\eta[P\prod_{i=1}^h\lambda(v_i)]|
       \le (C\sqrt\beta)^h\exp\{\epsilon k+C(p+\Lambda/L)\}.}        \tag{3}
$$

The length cost in (1) uses $s^4$. Running the
binary construction down to degree one with a band
coefficient of order $s$ and paying the full cube
expansion at the last step would use $s^5$.

## 2. Closed cells at regular periods

In [the signed cell argument §§2–4](wilson_cell_seminorm_dec15.md)
**88274f3741579bf313441e193abba53de222231a**
take $N'=nL$ as in (2), $V'=(N')^4$, $M=n^4$,
and write $\|\cdot\|_\square$ for its signed cell
seminorm. Its $M$th power is the modulus of the
normalized integral with one cell repeated by
alternating reflections in all four directions.
Use $\mathcal R$ for this repetition. The scalar
triangle inequality and the ordered-row argument
in that §2 are unchanged. For a single cell, let
$U_B$ be the product of the majorants $1+\beta^a Q_i$
on its list. The repeated list obeys (2) as at
most sixteen closed cells meet at one site. As in
that §3, expanding in exceptional indicators gives

$$
 \begin{aligned}
 \mathbb E_{\rm g}(\mathcal R U_B)^4
       &\le \exp(C M L^4\beta^{4a-D}),\\
 \mathbb E_{\rm g}\prod_{i\ {\rm in\ sublist}} Q_i^2
       &\le(\beta^{-2D}+\beta^{-4D})^j
 \end{aligned}
$$

for a sublist of length $j$, also for intact
occurrences after short folds in the second line.

For the signed seminorm of any product of a sublist
$S$ within a cell use [the short folds of logarithmic boxes §2](wilson_logarithmic_boxes_dec15.md).
Start with $j=M|S|$ occurrences and take
$L_0=\lfloor\beta^{1/5}\rfloor$, $\lceil N'/L_0\rceil$
translated half-space reflections per axis.
A listed cube is hit with probability at most
$Cs/N'$ per step. Its product Haar expansion as in
[nested cuts §2](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**
has log cost $C s^4\ell$ and gives at most
$B_0=\lceil C_2 s^4\rceil$ single-link entries.
Indeed the dimension per link is at most a fixed
power of $\beta$, the coefficient vector has
Euclidean norm at most one and the evaluation norm
is bounded by the square root of the dimension.
This argument also covers polynomial degree bounded
by a fixed power on cubes of radius $r_1s+r_0$.
Increase $C_2$ to cover those cubes.

On a later hit of an elementary link the log cost is
$C\ell$ with probability at most $2/N'$. The count
with weight one on intact cubes and $1/B_0$ on
entries has nonincreasing conditional mean. This
uses the auxiliary Haar variable at bisected links,
and all copies of intact cubes stay in disjoint
half interiors. The expected intact count at the
end is at least $j(1-Cs/L_0)$, the mean log price
at most $C j s^5\ell/L_0$. The nonempty probability
is at most $Cj L_0^4/V'$ by
[coherent gluing (6)–(7)](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**
since $s=o(L_0)$.

Use [clipped second moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**
at floor $1/\beta$ and write $\omega=\beta^{-221/220}$.
With the pure second line above, Cauchy–Schwarz
at nonempty leaves gives in normalized units the
mean log upper bound

$$
  Cj(s^5\ell/L_0+\omega L_0^4)
  -(D-1)j(1-Cs/L_0)\log\beta\le-(D/2)j\log\beta
$$

since $5/32<1/5$ and $4/5<221/220$. Empty words
cost zero. Take the $M$th root and expand $U_B$
using the scalar triangle inequality. This gives

$$
       \|U_B\|_\square
          \le (1+\beta^{a-D/2})^{C L^4}\le1+\beta^{-40}.
$$

For the large cell failure in signed cell §4 use
[the reflected test (1)–(2)](wilson_curvature_sign_dec16.md)
**b9f9684dd23ea435779f8152d675fe1320702ab3**
at **518587c57377030ff62ad3b16b6d63e2a5d9fe90**.
Its hypotheses hold by (1) and $2H\mid N'$.
The repeated failure has probability at most
$e^{-c\beta M}$. For any cell function of modulus
at most $U_B$, with $h'$ unit site rows after
reflection, Hölder with exponents $2,4,4$ on the
repeated failure gives the upper bound

$$
 \beta^{h'/2}
  \exp\left(CV'\omega+C M L^4\beta^{4a-D}-c\beta M/4\right)
                   \le\beta^{h'/2}e^{-c'\beta M}.
$$

Indeed $\omega L^4=o(\beta)$. This uses the clipped
complementary minors even on singular fields.
On repeated passage the true Pfaffian is positive
and the inverse costs at most $2/u$. For positive
mass this follows everywhere from the real part
and continuation from large mass. The same volume
bound for compressed inverse minors as in signed
cell (7) costs $(2/u)^{h'/2}\le(C\sqrt\beta)^{h'}$
since $\beta u\to\infty$. The seminorm of $U_B$
times the pass indicator is at most
$1+\beta^{-40}+e^{-c'\beta}$ by subtraction.
Thus signed cell (1) holds with log cost
$\beta^{-20}$ per active cell. Empty cells use
the row-only bound there. No positivity assumption
on the original signed law has entered.

## 3. A last level at degree $s$

We give the counting details for both the preliminary
folds and the final grid, including the possibility
that a child of degree less than $s$ survives to a
later cut. Use a count $D'$ charging

* $\max(d,s)$ per ordinary factor,
* $C_3 R$ per initially intact factor,
* $s/B_0$ per elementary entry.

Take $C_3$ greater than twice the maximum number of
ordinary factors in a first expansion, plus two.
The initial count is at most $C kR$.

As in full cells §3, consider grid translations
modulo $N$, with spacing at least $L$ between grid
planes. For a preliminary fold the spacing is $N/2$
instead, with the first plane at a bond midpoint
and the other possibly on sites. Write $T=L$ for
a grid and $T=N$ for a fold. Take $j_s$ such that
$2^{j_s}=s$, $j_0$ least with $2^{j_0}\ge R$ and

$$
       W_j=B_1(j-j_s+1)2^j,\qquad j_s\le j\le j_0 ,
$$

where $B_1$ is a sufficiently large **fixed** integer
depending on the fixed radii coefficients. The top
width is $O(R\ell)=o(T)$. Start with a uniformly
translated band of that width. At every step choose
the leftmost or rightmost child band of the stated
width by one fair bit, and at $j_s$ draw a uniform
singleton. Enter an ordinary factor at the least
allowed $j$ with $2^j\ge d$ and an intact factor at
$j_0$. At $j>j_s$ test for a possible hit anywhere
in the band. On a miss the factor is finished for
this cut. On a hit use the first expansion if
needed and the ordinary binary split of full cells
§3 for degrees greater than $s$. Carry any smaller
degree through to the next level. At $j_s$ test
the **actual singleton**. On a hit make any needed
first expansion and use the Haar expansion on the
entire ordinary cube, even for degrees up to $s$.

To justify this last step, the entry of a degree
$d\le s$ polynomial of the contraction depends on
links inside radius $r_1 d+r_0$, with total link
degree at most $d$ times the stencil degree. It is
bounded by one on every field. The Haar argument
of §2 thus costs log at most $C s^4\ell$ and gives
at most $B_0$ elementary entries per ordinary factor
before gluing. Its output count is at most $s$.
If a crossing link is split, perform the gluing
described in §4 below. The count assertion here
uses one entry per original link before splitting.

At higher levels retain the uncut integral while
charging the sum of absolute coefficients and
choosing a maximizing term **before** drawing the
next bit. The ordinary split gives at most two
children with degrees at most $2^{j-1}$ and sum at
most the old degree. It costs $C\ell$ in the log
by the Chebyshev identity and fixed hopping range.
Child cubes lie in the parent, since moving the
second start by at most $r_1 d_1$ leaves room for
radius $r_1 d_2+r_0$ when $d_1+d_2\le d$. For
the child hit interval one has, with $B_1$ as
above,

$$
    2r_1 2^{j-1}+2r_0+2 < B_1 2^j=W_j-2W_{j-1}.
$$

Only one plane family can reach this child in the
band. It can meet at most one of the next two
bands. This applies also if the next test is the
singleton within a band. Thus after an ordinary
success the expected number of successes one level
later is at most one. First expansions use at most
a constant times this bound. A first test has
probability at most $C\max(d,s)\ell/T$ or $CR\ell/T$
by the uniform marginal of its entry band. This
does not condition on the results of any other tests.

In particular, conditional on the input word at
this cut, the expected total number of successes
is at most $C D'\ell^2/T$, using $O(\ell)$ levels.
Each ordinary binary split increases the count
by **at most $2s$**, since $d_i$ is replaced by
$\max(d_i,s)$ for each child. The first expansion
by itself never increases it. With the endpoint
expansion estimate above the expected new count
and the mean log cost therefore satisfy

$$
 \mathbb E D'_{\rm new}\le(1+C s\ell^2/T)D',
 \qquad
 \mathbb E\text{ log cost}\le C D's^4\ell^3/T .                     \tag{4}
$$

It is enough to use this small growth bound. Dropping
the $s$ charge on smaller children while keeping their
larger link radius would invalidate the first-test
estimate on a later cut.

## 4. Preliminary folds and the irregular grid

Take $\lceil N/L\rceil$ random folds per axis
before the grid, in the order of full cells §4.
An elementary entry already present is bisected
with probability at most $2/N$, with log cost
$C\ell$ on a hit. Their number is at most
$B_0 D'/s$. New elementary entries can be split
in their first expansion at the cost already paid.
For an entry on a bisected bond insert a representation
basis on the two half links. After taking the
reflected norm, change the variables on that bond
to the rejoined Haar link and one auxiliary Haar
variable. One copy is constant at fixed auxiliary
variable. The other is one unitary entry of the
rejoined link with unitary endpoint changes. Retain
the supremum after the triangle inequality, jointly
on all occurrences at that bond.

Every surviving uncut scalar is copied twice or
discarded with equal probabilities after the
maximization. The fair side preserves count in
mean or decreases it, so (4) holds also after gluing
including the prior elementary costs. The intact
lists still have their overlap bound because their
parent cubes miss both mirrors. Thus through all
folds the mean count is at most

$$
 C k R\exp(C s\ell^2/L)\le C' kR
$$

and the mean scalar log price at most
$C k R s^4\ell^3/L=o(k)$ for $k>0$. The spin basis
and ordered rows have mean cost $Ch$ and preserve
mean count $h$. The same path subdivision at crossings
as in full cells §4 costs $C\Lambda/L$ in the mean
log, with mean count at most $p+C\Lambda/L$ and
nonincreasing mean length.

Now partition each axis into $L$-bond intervals
with at most one longer interval of length less
than $2L$. Apply the four independent grid cuts
of §3. Existing elementary entries are assigned
whole, and earlier assignments are preserved by
support containment. By (4) the mean count remains
bounded by $CkR$, with another log price at most
$C kR s^4\ell^3/L$. The number of active cells
has mean at most $C(B_0 k R+p+\Lambda/L)$, using
the path subdivision of full cells §3.

In the unnormalized slab inequality of full cells
§2 the regular repeated torus has side
$N'=2L\lfloor N/(2L)\rfloor$, so §2 above applies.
Long slabs use the unchanged crude log cost
$C V\ell$ since all repeated lists have $O(V)$
slots and the undivided minors are bounded by
$9^{6V}$. The rounded slab powers and surface
comparison there therefore give total log error
$C N^3 L\ell$. Apply this only to nonempty words
after the preliminary folds. Every initial footprint
is within radius $O(L)$, or for a path of length
$l$ within $1+l/L$ such cubes. As in full cells
(4), the terminal nonempty probability is bounded by

$$
             C(k+h+p+\Lambda/L)L^4/N^4 .
$$

Indeed the new band choices have independent
uniform final translations between folds and axes,
and the fair half is drawn after maximization.
All descendants project into the original footprints.
The nonempty estimate does not use the final count.
The averaged surface price per initial occurrence
is thus at most $C L^5\ell/N=o(1)$. Finally
$B_0 R\beta^{-20}\to0$ and $R s^4\ell^3/L\le\ell^{-2}$.
This proves (3) on every sufficiently large integer
period.

[Exact checks](check_wilson_curvature_products_dec16.py)
test the stopped bands, count growth, irregular
powers and the length constraints.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
