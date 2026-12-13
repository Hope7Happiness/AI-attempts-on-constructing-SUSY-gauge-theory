# Signed Wilson propagation through an inverse cube root with logarithmic factors

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12–13 December 2026, Los Angeles.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.

## 1. Statements in the original normalization

Use $I^\eta$ with the negative Majorana exponent and
division by $\operatorname{Pf}(C)$, periodic gauge links
and each of the sixteen real spin seams $\eta$.
Write $Z_\eta=I^\eta[1]$, $Z_4$ for the all-antiperiodic
partition and $Z_1$ for temporal antiperiodicity alone.
Use every sufficiently large integer period $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. For fixed $a>0$ take

$$
 0<\alpha<1/3,\qquad a\beta^{-\alpha}\le u=|m|\le1/2592,\qquad
 E_*=|\log(1+m)|,\qquad
 0<4\theta<1-3\alpha,\qquad L=\lfloor \beta^\theta/u\rfloor .
$$

In addition we prove the same result with $\alpha=1/3$
in the local construction. In this case use the following
mass and length conditions.

$$
 \ell=1+\log\beta,\qquad
       a\beta^{-1/3}\ell^{25/3}\le u\le1/2592,\qquad
 L=\left\lfloor\frac{\ell^6}{u\sqrt{\log\ell}}\right\rfloor .
$$

Take any fixed $0<\xi<1/2$, $\delta>0$. Use the
external product $P$ of
[the selected-step bound §1](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**
with $k$ ordinary scalar factors and $p$ unitary
transport entries of total length $\Lambda$. Keep
its range $R$ set by the actual $u$ in §3 below.
For $2h$ ordered rows $r_i$, let $D$ be the least
sum of distances between paired supports over the
matchings of all labels. Use minimum distance of
sets and maximum cyclic coordinate distance of sites.
Set $D=0$ for no rows and omit zero rows.
For fixed $h$ and deterministic rows of arbitrary
support, with full lattice Euclidean norms,

$$
 \boxed{\begin{aligned}
 0\le 1-Z_\eta/Z_4&\le e^{-(1-\xi)E_*N},\\
 \frac1{Z_\eta}
  \left|I^\eta\!\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 &\le C_{h,\xi}u^{-h}
 e^{\delta k+C(p+\Lambda/L)-(1-\xi)E_*D}
                         \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                       \tag{1}
$$

This includes the fixed-cube polynomial row extension
and the arbitrary-degree site estimate with constants
and powers as in
[the restoration proof (8) and §4](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**.
All bounds are for the unshifted integrated coefficients.

## 2. Joint tails in the positive-mass law

Use [the opposite-mass comparison (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/51a7570ac633917022f47c6db32f93ea30908246/n1/research/november_majorana_transfer_20261201/wilson_opposite_masses_dec13.md)
**9d4d97b85562a49846040a8cabb13fce82035a99**.
At $+u$ and four antiperiodic signs let $\mathbb P_{+u}^{(4)}$
be the positive probability on links obtained using
the full vacuum $P_{+u}^{(4)}$. Here $u\ge\beta^{-1/3}$
eventually. For any list of $j$ distinct faces and any
$\lambda>0$, the fundamental deficits
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ obey

$$
 \boxed{\displaystyle
 \mathbb P_{+u}^{(4)}(E_f\ge\lambda\text{ on the list})
 \le \exp[Cj(1+\log\beta)-\beta\lambda j/4].}                        \tag{2}
$$

The pure-law argument of
[the local filter (6)](wilson_local_spectral_filter_dec13.md)
**25e55c61e8d90a18dfc293a1231bfcf28c83585e**
requires two changes. First use
[the full coherent gluing §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
At each step discard every test whose face touches
either mirror. This increases the integral weakly since
the positive real part of $D_W(+u)$ gives a strictly
positive Pfaffian on every field. The remaining
indicators lie in the two interiors. Cauchy–Schwarz
on the unprojected slabs reflects each list into
the opposite half, retaining the complete gauge and
Fock transfer, with the same four spin signs. Thus the
parent log probability is bounded by the mean child log
probability, for a fair half. In case the parent is
nonzero both children are nonzero. Distinctness persists
on both parities.

Take $\lceil N/L_0\rceil$ independent translated
steps per direction with a sufficiently large fixed
$L_0$. At each step a given face is touched with
probability at most $C/N$. When untouched it has
mean one descendant over the fair halves. Thus the
final count $j'$ satisfies
$\mathbb E j'\ge (1-C/L_0)j\ge j/2$.
Each surviving vertex projects under the folds into
an initial face. The mean arc length $8+32L_0$ as
an upper bound in each direction, translation
invariance and independence between axes give
$\Pr(j'>0)\le C_{L_0}j/V$.

Second, at a nonempty terminal list use the bounds
$u^{6V}\le P_{+u}^{(4)}\le (8+u)^{6V}$ by the
gap and the four unitary projected hops. With $Z_{\rm g}$
the pure partition function, its terminal probability
is at most

$$
  \left(\frac{8+u}{u}\right)^{6V}
     \frac{Z_{\rm g}(\beta/2)}{Z_{\rm g}(\beta)}
                e^{-\beta\lambda j'/2}
 \le \left(\frac{8+u}{u}\right)^{6V}2^{9V}
                e^{-\beta\lambda j'/2}
$$

by [the pure bound after (4)](../wilson_signed_electric_flux/README.md)
**a05dd65782d515e86dafe15a0d18e70575f8b251**.
An empty list costs exactly one. Averaging the
logs proves (2), including when the right side
exceeds one.

## 3. The cost of a cut

Take the site potential and truncated inverse of
[the local decay estimate (1)–(3)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**.
Its range of $\alpha$ is $(0,1/2)$. Keep
$\sigma=\xi/16$, $A\ge\max(10^8,1000/\sigma)$,
$\nu=1/2-\alpha$. The scalar potential $q_x$ is
bounded by $\beta^{-40A}$ on a good radius-four
cube, where good means $E_f\le\beta^{-1+\nu}$
on every face. Its link degree is at most $C\beta^{2\alpha}$.
The inverse construction gives

$$
 w=\lceil1/u\rceil,\qquad
 S=\lceil A\log\beta/E_*\rceil,\qquad
 w\le S<R\le C u^{-1}\log\beta,\qquad R/S\le C.
$$

Put $\ell=1+\log\beta$ and $s=u\ell/\beta$. We use
the following bounds on both parameter ranges,

$$
 \begin{aligned}
  L\le\beta^{1/3},\qquad uL&\longrightarrow\infty,\qquad
       sL^4\longrightarrow0,\qquad
             \frac{R\ell^5}{L\log\ell}\longrightarrow0 .
 \end{aligned}                                                       \tag{3}
$$

For $0<\alpha<1/3$ we have $\alpha+\theta<1/3$,
$sL^4\le a^{-3}\beta^{3\alpha+4\theta-1}\ell$ and the
last quotient is at most $C\beta^{-\theta}\ell^6/\log\ell$.
In the additional range of §1 we have
$L\le a^{-1}\beta^{1/3}\ell^{-7/3}/\sqrt{\log\ell}$,
$sL^4\le a^{-3}/(\log\ell)^2$ and the last quotient
is at most $C/\sqrt{\log\ell}$.
In both cases $3R\le L$ eventually.

### 3.1. Splitting in randomly placed subintervals

The earlier [nested cuts (1)–(5)](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**
give a theorem with $L\le\beta^{221/880}$.
Here we prove a separate splitting bound for
$1\le R\le L\le\beta^{1/3}$, with $3R\le L$ for the
selected steps. We use the algebra of §2 there,
with a growing branching number. For one translated
reflection in one axis the expected log cost of
expanding any ordinary degree-$d$ factor is at most

$$
                  \frac{C d\ell^5}{N\log\ell} .                     \tag{3a}
$$

For an intact inverse or residual element use $R$
in place of $d$. These are conditional bounds given
the initial list before that reflection. Constants
are independent of the degree and list length.

Take $M$ the least power of two at least $\ell$.
Record the support of each ordinary matrix polynomial
of degree $d$ by a cube of radius $rd+r_0$ where
$r,r_0$ are fixed bounds on the hop and link radii.
For $d>1$, a split gives at most $M$ factors per
term, each of degree at most $\lceil d/M\rceil$,
total degree at most $d$, and costs no more than
$CM\log(2+d)$ in log absolute coefficient sum.
Indeed expand in the Chebyshev polynomials $T_j$
of the first kind at total price $2(d+1)$ and use

$$
       T_{2i}=2T_i^2-1,\qquad
       T_{2i+1}=2T_i T_{i+1}-T_1\quad (i\ge1)
$$

down to degree one or through $\log_2 M$ generations.
At a multiplication sum over the intermediate site
and fiber, at most $C(1+d)^4$ choices by range.
Every node increases the absolute sum by a factor
at most $C'(1+d)^4$ and there are at most $M-1$
internal nodes. Scalar constant entries cost at
most one. Each new cube lies inside its parent by
the bound $rj$ on the displacement through an entry
of degree $j$. For degree one keep the entry until
the final test.

Choose the initial band of possible first mirrors
to be a uniform translate of $W_0$ consecutive
midpoints, with $W_0$ the least power of $M$ at
least $MR$. It has size at most $M^2 R=o(N)$.
The opposite mirror is always $N/2$ farther on the
continuous circle. Given a band of size $W>M$,
the next band has size $W/M$ and its start is
uniform over **all** $W-W/M+1$ starts contained
in the parent. At $W=M$ choose a uniform singleton
inside. These proposals are independent of the
integrand. Each level is translation invariant in
law, in particular the final plane is uniform.

A degree-$d$ occurrence initially enters at the
first size $W$ with $Md\le W<M^2d$. Its first test
succeeds if a possible pair of mirrors in this band
meets its footprint. At a miss set the entry aside
for the actual gluing. A hit at $W>M$ expands as
above, retaining just one child at degree one.
All children have degree at most $W/M^2$, an integer.
Choose a term maximizing the uncut integral modulus
after charging absolute coefficient sums and **before**
drawing the next band. Then test its children there.
Other initial factors may enter at that next level.
At $W=M$ all tested elements have degree one and
we expand only those hit by the final singleton.
Keeping a missed occurrence intact is valid since
all later bands are contained in their parents.

**Entry before gluing.** There is exactly one gluing
in this reflection, at the singleton. More explicitly,
fix the list at the beginning of this reflection and
give each occurrence its own label, also at repeated
sites. Before a band refinement the uncut integral
contains the product of three lists, namely waiting
initial occurrences, tested occurrences set aside
after a miss, and the current occurrences due for a
test. For an expansion of the last list write the
result as a sum with coefficients $a_j$ and products
$B_j$. If $A$ is the unchanged product of the first
two lists and the other unexpanded insertions, use

$$
 \left|I^\eta\!\left[A\sum_{j\ \mathrm{terms}} a_j B_j\right]\right|
 \le \left(\sum_{j\ \mathrm{terms}}|a_j|\right)
                           \max_j |I^\eta[A B_j]| .
$$

This is linearity on the original torus. There is
no support condition on $A$ at this stage, even if
it uses the same links as every $B_j$. A maximizer
leaves every waiting label intact. Enter all newly
due initial labels at the next band, along with
the children from this expansion. This proves the
three-list assertion by induction, with a set-aside
list that misses every still possible final mirror.
Waiting labels have deterministic entry sizes fixed
before the first draw. Hence the entry band for
each such label has its original uniform marginal,
without conditioning on any earlier maximizer.
At size $M$ no waiting labels remain, since all
initial degrees are at least one. A final miss
is one-sided and a hit is resolved by the elementary
expansion at the chosen singleton. Only now apply
the two-half inequality, maximizing the product
of the two norms before choosing the fair side.
After gluing each surviving copy belongs to the
next reflection's initial list with a fresh schedule.

The first-hit probability is at most $C M^2d/N$,
by the two cyclic intervals of band starts and the
uniform marginal at its entry level. At a success
with $W>M$ and given the chosen expansion, a specified
child can meet the next mirrors for at most

$$
                  W/M+C_*(1+W/M^2)
$$

starts. Indeed its projected diameter is at most
$2rW/M^2+2r_0$. The two mirror families are separated
by $N/2$, so the current band can encounter at most
one of the two intervals of possible hits for that
child. Lift the band to an ordinary interval and
extend the hit interval by $W/M-1$ to the left.
Integer rounding uses a fixed additive constant.
Therefore the mean successful child count per
success, conditional on the expansion, is at most

$$
    M\,\frac{W/M+C_*(1+W/M^2)}{W-W/M+1}
                                   \le 1+C'/M
$$

since $W\ge M^2$. No independence among the children
is needed. The number of levels is at most
$C\ell/\log\ell$ because $R\le\beta^{1/3}$.
Thus $(1+C'/M)^{C\ell/\log\ell}$ is bounded uniformly.
Each hit costs at most $C M\ell$ in the logarithm,
including the final degree-one expansion. Multiplying
by the first-hit bound and the number of levels
proves (3a).

For the last expansion, a scalar on a fixed cube
with a fixed power of $\beta$ as its link degree has
a product Haar expansion into elementary unitary
link entries of log cost $C\ell$. Indeed the
single-link polynomial space of degree $D$ has
dimension at most $(1+D)^4$, is invariant under
right translation, and its evaluation norm is the
square root of the dimension by Haar invariance.
Use its orthonormal basis on each of the bounded
number of links and Cauchy–Schwarz on the coefficients.
Inserting the intermediate coordinate of the same
representation on a bisected link adds at most
another dimension factor per link. This is independent
of $M$. A divided potential adds $30A\log\beta$
only on its first actual hit. The subsequent
elementary-entry gluing rule of §2 of nested cuts
keeps one occurrence per bisected entry after taking
a supremum in the auxiliary half link. Otherwise
there are two or zero copies with mean one.

For a still intact divided matrix step of the
selected-step table use its radius-$3R$ cube and
enter at $W_0$. Its first-hit probability is bounded
by $CM^2 R/N$. On a hit expand as in §5 of the local
decay proof with coefficient sum at most $\beta^{C_A}$
including division. At most two constituents per
term result, or four with the fixed-cube external
columns of §4 of the restoration proof. Their degrees
are at most $R$ and all cubes lie inside the original
one. Indeed use the actual range two, the $2w$ shift
of starts in a block and the fixed cubes at distance
at most $S+1$ with $w/R\to0$. Split these constituents
immediately at this same band before the first draw
of a subinterval. This introduces at most a factor
four at the **first** generation in the conditional
count. All further hits are ordinary. This establishes
(3a) with $R$ for the intact step. At $t>\beta^2$
the normalized fixed-range entries are ordinary
degree-one scalars.

### 3.2. Iteration and terminal estimate

During the later independent reflections count ordinary
factors by degree, divided intact steps by $4R$,
and elementary entries by the reciprocal of the
fixed maximum number of links from one degree-one
expansion. The sum does not increase in conditional
mean. Splitting never increases it before gluing
and the fair half gives mean multiplicity one for
each surviving factor. An elementary entry is bisected
with probability at most $2/N$, with log cost $C\ell$.
Hence for $k'$ additional steps and potentials besides
the external $k$ factors, using $\lceil N/L\rceil$
steps in each of four directions, the total expected
log cost of scalar expansions is at most

$$
                       \frac{C(k+k')R\ell^5}{L\log\ell} .
$$

Each reflected child projects into its original
footprint under the fold, including elementary entries
at crossing midpoints. For $h'$ initial site rows, the
terminal list is nonempty with probability at most
$C(k+k'+h'+p+\Lambda/L)L^4/V$. Indeed the final
mirrors and sides are independent between reflections,
the mean arc length is at most $8+32L$ per axis and
the initial footprints have radii $O(L)$. A path is
covered by $O(1+\text{length}/L)$ such cubes.
The path expansion log cost $C\Lambda/L$ uses only
the uniform final mirror and the fair side as in
§4 of nested cuts. The four basis changes for the
site rows have total mean log price $C h'$.

For the terminal estimate use the new law of §2.
At the terminal four-antiperiodic seam, pay
$\beta^{h''/2}$ for $h''$ surviving site rows by
[the complementary Pfaffian bound (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**.
The remaining vacuum majorant in $Z_4(m)$ units
has density, relative to $\mathbb P_{+u}^{(4)}$,

$$
    \frac{Z_4(+u)\,C_m^{(4)}(\beta^{-1})}
         {Z_4(m)\,P_{+u}^{(4)}} ,
$$

where $C_m^{(4)}$ floors each singular value once
per skew pair. Its second moment is at most $e^{CVs}$
by the opposite-mass comparison. In particular
the $s$ cost for a nonempty terminal word can be
averaged using the nonemptiness probability above.

For any $j$ intact selected radius-$3R$ cubes the
fixed overlap bound gives at least $c j$ vertex-disjoint
cubes by greedy selection. A cube intersects only a
bounded number by comparing their total volume to
that of its concentric triple with the overlap bound.
Select one witness face in each disjoint cube. By
(2), the probability all $j$ cubes are bad is bounded
by

$$
          (C R^4)^j \exp[Cj(1+\log\beta)-c j\beta^\nu]
                          \le e^{-c' j\beta^\nu}.
$$

The same holds independently as an estimate for
every sublist of surviving potential centers by fixed
multiplicity. Overlap and multiplicity persist for
intact copies, which miss the mirrors. Apply Hölder
with exponents $2,4,4$ under the positive mass law
to the vacuum, the intact selected factors and the
intact divided potentials. The last two fourth
moments for counts $j,j_0$ are bounded respectively by

$$
    (1+\beta^{4C_A}e^{-c'\beta^\nu})^j,\qquad
    (\beta^{-40A}+\beta^{120A}e^{-c'\beta^\nu})^{j_0}
       \le 1 ,
$$

by expanding in bad-cube indicators. All other
normalized factors have modulus at most one.
The mean intact count is at most $k'$ and the
mean final row count is $h'$. An empty terminal
word has value one. Taking mean logs and using (3)
gives the total bound in $Z_4(m)$ units

$$
           e^{\delta k+C(p+\Lambda/L)}
                 (C\sqrt\beta)^{h'} 2^{k'}
$$

for every such product of divided factors, uniformly
in all list lengths. This proves the needed extension
of (1) of the selected-step estimate.

## 4. Summation and unshifted rows

We give the parameter checks for the rest of the proof.
Use §§3–4 of the selected-step estimate with the bound
just obtained. Every displacement is at most $S+1$.
In a lifted path assigned a directed distance $d_*\le N$,
select the residuals among the first passages of the
levels spaced by $S+1$, up to two extra residuals and
the final truncated inverse step. The level starts
give overlap at most $C(1+R/(S+1))$ after projection.
If some residual is still unselected and there are $b$
inverse sequences, at least
$\lfloor d_* /(S+1)\rfloor-b+2+b-1$
steps are charged $S+1$, including the earlier $b-1$
truncated inverse steps. If all residuals are selected
the triangle inequality suffices, counting the final
step at its actual distance in both cases.

For $\tau=1-8\sigma$ a selected residual with the
weight $e^{\tau E_*(S+1)}$ costs $C\beta^{-5\sigma A}$
per end. An ordinary residual at rate $E_*/200000$
costs $C\beta^{-3A/200000}$ per end. There are at most
$C(S+1)^4\le\beta^3$ ends. Their combined row cost
is at most $\beta^{-100}$. The weighted nonfinal
inverse step can still cost $\beta^{2A}$, since
$e^{E_*(S+1)}\le C\beta^A$ and $1/u\le C\beta^\alpha$.
Each internal shift pair, including reinsertion, costs
at most $4\beta^{-30A}$. Block endpoint expansions
cost at most $Cw^4\le C\beta^2$, used only in the
presence of an internal pair or at least one residual.
The direct two-block term retains its $C_\sigma/u$
matrix bound after weighting. This proves the same
open-path sum (5) of that estimate. The $t>\beta^2$
tail of the auxiliary inverse still costs $C/t^2$
with at least one residual.

Apply now the fixed-field identities (3), (4), (6)
of the restoration proof. They hold with the actual
site potential, the oriented skew charge basis and the
same negative exponent. In particular the original
integral includes the factors
$1-\mathrm i q_x\lambda_1\lambda_2$ on the pairs
visited by the open paths or the marked cycles.
The restoration summation allows every pair incident
on an external row before contracting. Each pair
contributes at most two potentials and hence there
are at most twelve per site. All disjointness conditions
are retained through the signed bound before summing
numerical majorants.

For a seam difference, one selected winding path
and the ordinary exponential series of the others
give the bound

$$
 C V\beta^{3A} e^{-\tau E_*N}
          \exp(C V\beta^{3A}e^{-E_* N/200000})
                       \le e^{-(1-\xi)E_*N}
$$

in $Z_4$ units. Here $\tau=1-\xi/2$ and
$E_*N/\log N\to\infty$. Reality and the empty
reflection bound $|Z_\eta|\le Z_4$ give the first
line of (1). For the second line use the open sum
on $h$ simultaneous paths and partition the rows
into boxes of side $w$ or $w+1$. The remaining box
kernel after removing the desired decay has uniformly
bounded sums because $E_* w\ge1/2$ and the loss
in rate is $\xi E_*/2$. Cauchy–Schwarz and the finite
matching count give the second line, using
$Z_4/Z_\eta\le2$. The same reasoning with four
initial constituents covers the polynomial rows.
For arbitrary site degree use only ordinary steps
and sum to distinct terminal coordinates as in
(8) there. The row sum $C u^{-5}$ follows from
the four-dimensional exponential at rate
$(1/40000-1/200000)E_*$.

## 5. Necessary mass and clock scales

Suppose on this cap a dense graded word span has
odd reflected norms given up to vanishing errors by
the separated sums of §5 of the restoration proof.
This uses two odd groups at distance at least $\rho N$
for fixed $\rho>0$, fixed degrees and factor counts,
$\Lambda=O(N)$ and polynomial budgets in $N$ including
all multipliers, row norms and term counts. Suppose
the four odd charges realize the mixed algebra on a
common dense graded invariant domain with a nonzero
self-adjoint translation generator. Then

$$
 \boxed{\displaystyle
 \frac{\beta^{1/3}|m_N|}{(1+\log\beta)^{25/3}}\longrightarrow0,
 \qquad \beta^\alpha |m_N|\longrightarrow0
                 \quad(0<\alpha<1/3).}     \tag{4}
$$

On a violating subsequence (1) applies with fixed
$a>0$ and $D\ge\rho N$. Its exponent absorbs every
stated budget since $uL\to\infty$ and $uN/\log N\to\infty$.
The odd norms vanish. Density and bounded parity
projection then give zero odd subspace, hence zero
odd charges on the domain. The mixed algebra forces
zero translations there by linear independence of the
identity and Pauli matrices, and everywhere by closedness.

Consequently for any sequence of
[the signed integer-clock zeros (1)](wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90**
with $t_N^4|m_N|\to21/2$, those hypotheses require
$t_N(1+\log\beta)^{25/12}/\beta^{1/12}\to\infty$.
The logarithmic loss at $1/3$, the physical sign
at $N/3$ and a nontrivial tuned limit remain open.

[Finite checks](check_wilson_deeper_propagation_dec13.py)
test count retention, sliding subintervals, change of
measure, mixed moments, scales and selected path costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
