# A signed Wilson bound for arbitrary functions on large closed cells

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. The integrated estimate

Use [the energy boxes (1)–(6)](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**
at **5454fbdff21cbc6b674a8e3aa45166a152ece294**.
The full Wilson–Majorana integral $I^\eta$ has
periodic fundamental links, real spin seams $\eta$,
negative exponent $-\lambda^T C D_W^\eta(m)\lambda/2$
and divisor $\operatorname{Pf}(C)$ for the original
charge $C$. Keep $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval, $V=N^4$,
$Z_4$ the all-antiperiodic partition. Let $A$ be
as in the energy boxes. Put

$$
 A/\sqrt\beta\le u=|m|\le1/2592,\qquad
 r=\lceil u^{-1/2}\rceil,\qquad
 s=\beta^{-221/220},\qquad \ell=1+\log\beta .
$$

Tile by the closed cells of $L$ bonds per side
there. Take $N=nL$ with $n$ even and $8\mid N$.
For a fixed constant $D_0$ assume

$$
          4r\le L\le\sqrt\beta\,\ell^{D_0}.
$$

In particular $L\le\beta$ and $sL^4=o(\beta)$.
The bound $sL^4=O(1)$ is unnecessary.

Fix a number $a\ge1$, a radius, a bound on
multiplicity per site and a fixed power $d_0$.
In each cell $B$ allow nonnegative real polynomials
$Q_i\le1$ of the real quaternion link coordinates
of degree at most $\beta^{d_0}$ on cubes of the
fixed radius contained in that cell. Their centers
have the stated multiplicity bound **within** a cell.
Use $E_f$ of the energy boxes. Take
$D=100(a+100)$ and sufficiently large fixed $T$
depending on these parameters. Require

$$
 Q_i\le\beta^{-D}
 \quad\text{if all faces of its cube have }
                          E_f\le T\ell/\beta .
$$

For each cell let $F_B$ be any bounded Borel
scalar of the links contained in that closed cell
with

$$
     |F_B|\le U_B,\qquad
        U_B=\prod_{i\ {\rm in\ that\ cell}}(1+\beta^a Q_i).
$$

In particular arbitrary scalars of modulus at most
one are allowed without polynomials. The cell
functions can share boundary links. For any $h$
ordered unit or smaller deterministic site rows
$\lambda(v_j)$ in any locations including the
boundaries, and $k$ cells in which a scalar other
than the constant one is used, we prove

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\left[
   \prod_{B\ {\rm cells}} F_B
   \prod_{j=1}^h \lambda(v_j)\right]\right|
            \le (C_0\sqrt\beta)^h\exp(k\beta^{-20}) .}               \tag{1}
$$

This holds simultaneously at all word lengths for
sufficiently large $N$. No positivity of the full
signed measure is used. A scalar involving an
entire closed cell is permitted even if its dependence
on the individual links has no polynomial bound.
The finite degree bound applies to the exceptional
factors in the majorant only.

## 2. Scalar seminorm and ordered rows on the grid

Use [canonical transfer §§2–4](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**,
[the coherent gluing §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**
and [trace Hölder (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
**bdd92061d8a44a6f38bc55222cb440319b45cd2e**.
Let $M=n^4$. For a scalar $F$ of one cell write
$\mathcal R F$ for the product on all cells obtained
by alternating reflections in each axis, with
complex conjugation at each reflection and inversion
of a reversed link. No two gauge variables at
different locations are identified. Put

$$
      \|F\|_\square=
          \left|\frac{I^{(4)}[\mathcal R F]}{Z_4}\right|^{1/M},
$$

where the superscript means antiperiodicity in
every direction. Without rows the bound is

$$
  \frac1{Z_4}\left|I^\eta\left[\prod_{B\ {\rm cells}} F_B\right]\right|
                    \le\prod_{B\ {\rm cells}}\|F_B\|_\square .       \tag{2}
$$

Here and below a cell and its reflected versions
give the same seminorm by translation of the grid
and, if necessary, conjugation of a real density.

For details, take each axis successively as time.
At each cut slice let $B_{\rm sl}$ be the positive
spatial and Fock density before Gauss projection.
Its two halves enter the two adjacent slabs.
A scalar on shared links is a multiplication on
that slice commuting with the density, so factors
from either adjacent cell can use those links.
In temporal gaps use the kernel $K G(g)$ of coherent
gluing before integration, where $K$ is the positive
spatial link convolution and $G(g)$ the joint gauge
representation for the temporal links $g$. This
allows colored cells. A slab includes all its
internal links. At fixed lattice the kernels are
Hilbert–Schmidt since there is at least one whole
transition, the scalar kernels are bounded and
Fock dimension is finite. Scalar functions coupling
the two endpoints can equivalently be included
directly in the slab kernel before internal integration.
Taking its adjoint reverses the links and conjugates
the functions. Slice integration after gluing uses
the same boundary variables. The seam parity
operator is unitary and drops out of trace Hölder.
For slab operators $A_j$ the factors are

$$
                (\operatorname{Tr}(A_j^*A_j)^{n/2})^{1/n}.
$$

Thus the new spin sign in that direction is
antiperiodic. Repeating this operation on all axes
gives (2). All bounds are for normalized moduli
since the weights sum to one. Expanding
$\mathcal R(F+F')$ and using (2) for every term gives
$\|F+F'\|_\square\le\|F\|_\square+\|F'\|_\square$.
Also $\|1\|_\square=1$. We will use this triangle
inequality even for a discontinuous cell event.

With rows, use the order at a cut slice of (4) in
coherent gluing. After expansion in the spin basis
of that axis, the ordered annihilation list $I$ and
creation list $J$ enter as

$$
         c_I B_{\rm sl}^{1/2},\qquad B_{\rm sl}^{1/2}c_J^\dagger .
$$

Annihilation and creation lists are assigned to the
sides by this formula. The lists in an adjacent
reflected pair recombine to an allowed ordered
insertion and its reversed adjoint. Interior rows
belong to their own slab. Neither a contraction through
the density nor a division by a matrix element
occurs. Permutations give only overall signs.
The expansion costs at most $\sqrt{12}$ per unit
row per axis, by Cauchy–Schwarz. Take the term
maximizing the product of slab norms after paying
the absolute coefficient sum. At each axis one
can read the logarithmic bound by choosing a slab
uniformly and alternating its $n$ copies. The row
count then has conditional mean the initial count,
since the cut lists were partitioned and every
retained row occurs $n$ times. Consequently after
all axes the mean row count is $h$, the basis cost
in mean log at most $2h\log 12$, and the final
scalar is $\mathcal R F_B$ for one initial cell,
each with weight $1/M$. This argument requires no
assignment of a boundary row to a prescribed cell
before expanding in the current basis.

## 3. A short-scale estimate only for the polynomials

For a single cell use its list of $Q_i$. Every
reflected product on the regular grid has a fixed
multiplicity bound $b$ on centers, allowing the
factor $16$ for shared sites. Under the pure gauge
law any specified $j$ of the corresponding small
cubes contain a face of deficit above $T\ell/\beta$
in each with probability at most $\beta^{-4Dj}$.
Indeed there are at most $C^j$ choices of faces
for them. Each chosen face can occur at most a fixed
number $b'$ of times by radius and multiplicity.
Use energy boxes (6) with at least $j/b'$ distinct
faces and at most $j$ to bound the probability by

$$
            C^j\exp(C_2 j-c_2 T\ell j/b') .
$$

First choose $T$ sufficiently large. All subsequent
estimates are uniform in allowed lists and sublists.
In particular the pure expectation of a product
of $j$ different listed occurrences of $Q_i^2$
is at most $(\beta^{-2D}+\beta^{-4D})^j$, by
expanding the bound by its small value plus the
exceptional indicator. For the product majorant,

$$
      \mathbb E_{\rm g}(\mathcal R U_B)^4
                              \le\exp(C M L^4\beta^{4a-D}).          \tag{3}
$$

Indeed each factor obeys

$$
             (1+\beta^a Q_i)^4
          \le 1+C\beta^{4a-D}
                      +C\beta^{4a}\mathbf1_{\{\text{exception}\}}.
$$

Expand the product of these upper bounds, with at
most $C M L^4$ occurrences, to obtain (3).

We also need for every sublist $S$ the **signed**
bound

$$
            \left\|\prod_{i\in S}Q_i\right\|_\square
                                  \le\beta^{-D|S|/2}.               \tag{4}
$$

The role of the short scale in this step is essential.
Apply [the small polynomial reflection argument §§2–5](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**
to the repeated word of $j=M|S|$ occurrences, using
only degree one in its support counting. We detail
the change of threshold. Use
$L_0=\lfloor\beta^{1/8}\rfloor$ and
$\lceil N/L_0\rceil$ translated folds per axis,
choosing a retained half fairly after maximizing
the product of reflected norms. The cube is hit
with conditional probability at most $C/N$ per step.
At a hit expand into elementary unitary matrix
entries on single links, paying $C\ell$ in the log.
Indeed the Haar polynomial space on a single group
has dimension at most $(1+\lceil\beta^{d_0}\rceil)^4$.
The normalized evaluation and crossing-link expansion
in §2 there gives this price on a fixed number of
links. Newly introduced elementary factors have
bounded multiplicity per expanded occurrence in
mean. A subsequent crossing costs $C\ell$ with
probability at most $2/N$ per elementary occurrence,
and preserves mean count by the auxiliary Haar
change of variables on the rejoined link.
The expected total log cost is at most $C j\ell/L_0$.

Intact occurrences are duplicated or discarded in
the fair choice, with conditional mean one when
missed. Their multiplicity bound persists because
their cubes avoid the planes. Their terminal count
$j'$ has mean at least $(1-C/L_0)j$. The probability
of any remaining factor is at most $CjL_0^4/V$ by
(6)–(7) of coherent gluing. This uses only the
footprints in the fixed original cubes. At a
nonempty terminal word use the [clipped second
moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**
with floor $1/\beta$, uniform in the compact coupling
range by [the clipped comparison §§2–3](wilson_many_line_dec12.md)
**0b9c9b70c2525f261b7132c1d999b318567fa96a**.
Thus with $C_m^\eta(1/\beta)$ the product of
floored singular values once per skew pair,

$$
      \mathbb E_{\rm g}
       (Z_{\rm g} C_m^\eta(1/\beta)/Z_4)^2\le e^{C V s} .
$$

The pure product estimate before (3) applies to
the reflected intact factors with the same bound
on multiplicity. Cauchy–Schwarz thus costs at most
$CVs-(D-1)j'\log\beta$ in the log, while an empty
word costs zero. In total the upper bound on the
log modulus in $Z_4$ units is

$$
 Cj(\ell/L_0+sL_0^4)-(D-1)(1-C/L_0)j\log\beta
                                    \le -Dj\log\beta/2 .
$$

Taking the $M$th root gives (4). The scalar
triangle inequality now gives

$$
            \|U_B\|_\square\le(1+\beta^{a-D/2})^{CL^4}
                                        \le 1+\beta^{-40}.          \tag{5}
$$

## 4. The large cells and restoration of all signs

Let $G$ be the indicator of a passing cell in
energy boxes §1, $H=1-G$. These events use only
the closed cell links and reflect into the same
events on the other cells. A fully repeated $H$
has pure probability at most $\exp(-c\beta M)$
by energy boxes (2). Allow $h'$ arbitrary unit
or smaller site rows anywhere after the slab
operations. Denote their ordered product by $Y$.
For any $|F|\le U_B$, Hölder with exponents
$2,4,4$ gives

$$
 \begin{aligned}
 \frac{|I^{(4)}[(\mathcal R(H F))Y]|}{Z_4}
 &\le\beta^{h'/2}
       e^{CVs}\,
       (\mathbb E_{\rm g}(\mathcal R U_B)^4)^{1/4}
                            e^{-c\beta M/4}\\
 &\le\beta^{h'/2} e^{-c'\beta M}.                                   \tag{6}
 \end{aligned}
$$

The first factor uses the complementary skew
minor bound of clipped second moment §2, including
exact kernels. The last step uses (3) and
$Vs=M L^4s=o(M\beta)$. In particular
$\|H U_B\|_\square\le e^{-c'\beta}$.

On a fully repeated $G$ every cell passes. By
energy boxes (1) the actual Pfaffian is positive
with gap at least $u/2$. Wick contraction of the
ordered rows in modulus costs at most $(2/u)^{h'/2}$
times this Pfaffian. Indeed the squared Pfaffian
of the compressed inverse is a determinant bounded
by the product of the row and column volumes and
the corresponding power of its operator norm.
Odd row degree gives zero. Thus we may dominate
the cell functions **inside this integral**,

$$
 \begin{aligned}
 \frac{|I^{(4)}[(\mathcal R(G F))Y]|}{Z_4}
 &\le (2/u)^{h'/2}\frac{I^{(4)}[\mathcal R(G U_B)]}{Z_4}\\
 &=(2/u)^{h'/2}\|G U_B\|_\square^M,\\
 \|G U_B\|_\square
 &\le\|U_B\|_\square+\|H U_B\|_\square
                         \le 1+\beta^{-40}+e^{-c'\beta}.             \tag{7}
 \end{aligned}
$$

The comparison uses no reflection positivity of a
modified action containing the indicators.
For a cell originally left empty we use the
row-only estimate of small polynomial reflection
(1) with no scalars, bounded by
$(C\sqrt\beta)^{h'}$ in $Z_4$ units, exactly one
when there are no rows.

In the original word split only the $k$ active
cells by $F_B=G F_B+H F_B$. Apply §2 to each
summand with the binary choices fixed. Each
choice of $H$ costs $e^{-c'\beta}$ after the
$M$th root by (6). Each choice of $G$ costs at
most the last bound of (7). The row bound is at most
$(C\sqrt\beta)^h$ including all basis changes by
the mean row count. Summing the binary choices gives

$$
            (C\sqrt\beta)^h
                 (1+\beta^{-40}+2e^{-c'\beta})^k .
$$

This proves (1). It bounds the original signed
integral of a product of cell functions. A function
of many cells jointly requires a further estimate.

[Finite diagnostics](check_wilson_cell_seminorm_dec15.py)
check the scalar triangle, the fully repeated signs,
row sharing, the short scale and the large-cell costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
