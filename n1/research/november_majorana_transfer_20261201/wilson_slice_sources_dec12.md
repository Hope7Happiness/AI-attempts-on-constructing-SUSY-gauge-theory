# Equal-time Wilson sources in the joint spatial Haar estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18. Li Botao, human operator. OpenAI Codex GPT-6, /root,
derivation. 12 December 2026. Input main **75505b985dff51c164909d695e35051282bc64b1**.
[Signed line estimate](wilson_many_line_dec12.md)
**1c3c04887a561cae7a6aac684468a886ec187fbb**.
[Slice argument](wilson_slice_haar_dec12.md)
**9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d**.

## 1. A positive state for the complete source polynomial on a slice

Use the real masses $m\in J\Subset(-1,\infty)$,
the original signed Wilson integral and any antiperiodic
normal of the slice argument. For a function of the spatial
gauge links and an ordered source polynomial at one time,
write $\langle\cdot\rangle_\eta$ for the full original
integral divided by $Z_\eta$. Take the original
[coherent coordinates (3)](../continuum_20261124/all_slab_majorana_transfer.md)
of $\lambda=\sqrt{2\kappa}\,\chi$, writing
$\sqrt{2\kappa}\,\psi$ and $\sqrt{2\kappa}\,\bar\psi$
for the resulting column and row. The bar denotes an
independent Grassmann variable.

On $q$ modes let $c_j$ and $c_j^\dagger$ be the
annihilation and creation matrices satisfying the
canonical anticommutation relations. Let $H$ select $q$
orthonormal rows from the one-particle space on the slice,
allowing arbitrary unitary combinations and spatial measurable gauge
dependence. Thus $H H^\dagger=1_q$. Put
$L=(1+m)^{-1/2}$. Define a **linear** reading of a matrix
$X$ on those modes as follows. Expand $X$ first in the
basis

$$
    c_{i_1}\cdots c_{i_u}
                c_{j_1}^\dagger\cdots c_{j_v}^\dagger,\quad
    i_1<\cdots<i_u,\quad j_1<\cdots<j_v ,
$$

including the identity. The two lists can intersect.
Replace each annihilator in this ordered expansion by
$(H\sqrt{2\kappa}\,\psi)_i/L$ and each creator by
$(\sqrt{2\kappa}\,\bar\psi H^\dagger)_j/L$,
giving the Grassmann polynomial $\mathcal O_H(X)$.
In particular the reading of $c_j^\dagger c_j$ is
one minus the reading of $c_j c_j^\dagger$.
The scale $L$ is the [norm bound (7)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
of the original field. A source product of degree $r$
in the original units has its corresponding $L^r$
factor restored after ordering. The measure and the
field in the action are unchanged.

For any bounded measurable matrix function $X$ of the
spatial gauge links define

$$
             \omega_H(X)=\langle\mathcal O_H(X)\rangle_\eta .
$$

We first prove that this is a state, including for
$q=6N^3$ and for arbitrary spatial gauge dependence of $H$.
In particular $\omega_H(1)=1$ and

$$
             0\le\omega_H(X)\le1\qquad (0\le X\le1).                \tag{1}
$$

The construction uses a compression into a larger
finite Fock space. The added coordinates are used
only for this inequality and appear in no physical
partition function.

## 2. Compression and the contact terms

Fix the links. Write $F$ for the full canonical
Fock density of [the transfer (2)](wilson_signed_pressure_dec12.md).
In this section the $c$ on the full physical slice
has all $6N^3$ entries. By the [coherent map (8)–(10)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
and [source metric (4)–(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md),
the centered source matrix of each ordered monomial
is obtained by substituting the column

$$
  A=L^{-1} H F^{-1/2} c F^{1/2}
$$

for the $q$ annihilators and its adjoints for the
creators. In fact the successive half powers cancel
within the two lists and leave the full density
between them before centering. Its scalar normalization
cancels exactly. The anticommutators of the $A_i$ vanish
and

$$
 \{A_i,A_j^\dagger\}=R_{ij}1,\qquad
 R=L^{-2}H B_m^{-1}H^\dagger,\qquad 0\le R\le1 ,
$$

since $B_m\ge(1+m)1$ in the canonical density.
Here $i,j$ label modes. The matrix $B_m$ acts on
one-particle states, while $F$ acts on the full Fock
space.

Introduce $q$ independent fermion modes $d$ anticommuting
with the physical odd operators. Explicitly on the tensor
product use physical operators tensored with $1$, and
the new annihilators multiplied by physical parity on the
first factor. The column

$$
                  A+(1-R)^{1/2}d
$$

has the canonical anticommutators. Substitution of this
column for the $q$ annihilators therefore gives a unital
star representation of the matrix algebra. To see
the finite algebra assertion, the relations reduce
every word to the displayed ordered monomials, at most
$4^q$ of them. On the usual $q$ modes the product of all
$c_j c_j^\dagger$ is the empty-state projection, and
creation and annihilation on its two sides give all
$4^q$ matrix units. This also proves the asserted
basis property.

Compress onto the **fully occupied** vector of the
new modes. In each ordered monomial any added creator
kills that vector at the right, after crossing physical
operators. A nonempty list of added annihilators alone
has zero expectation there. Consequently the compression
is exactly the centered source matrix of
$\mathcal O_H(X)$, written $\widehat{\mathcal O_H(X)}$.
No contraction between different ordered monomials
has been discarded. In particular

$$
 \|\widehat{\mathcal O_H(X)}\|\le\|X\|,\qquad
 \widehat{\mathcal O_H(X)}\ge0\quad (X\ge0).                         \tag{2}
$$

The result acts by multiplication on spatial gauge
and Fock space. The complete temporal Haar integrations
place the projection on each adjacent transition.
Thus, with $T'$ from [the slice trace (5)](wilson_slice_haar_dec12.md),

$$
   \omega_H(X)=
       \operatorname{Tr}\!\left[(T')^N
           \widehat{\mathcal O_H(X)}\right]/Z_\eta .                 \tag{3}
$$

For gauge-dependent matrices this follows by applying
the coherent identity at fixed spatial links before
the temporal gauge integrations, with no move through
a Gauss projection. Odd insertions give zero by parity.
This proves (1). In particular all original singular
histories and the full coincident polynomial are
included.

## 3. Joint estimate with an increasing source space

Take the $a$ distinct spatial edges of [the slice
estimate (1)](wilson_slice_haar_dec12.md) in direction
$\mu$, length $b$, $n=N/b\ge2$, $d=\min(a^2,n^3)$.
Retain all transverse spatial links and also $r_0$
fine $\mu$-links disjoint from the tested segments.
Denote these retained links together by $Y$. Use any
$H=H(Y)$ as above supported on a deterministic set $S$
of spatial sites and let $|S-S|$ count their differences
in the spatial torus. For $0\le X(W,Y)\le1$ a Borel
matrix, $\int X\,dW$ denotes the matrix integral
in the $a$ independent Haar words. For $b\ge C_J\beta$
we prove

$$
 \boxed{\begin{aligned}
 \left|\omega_H\left(X-\int X\,dW\right)\right|
   &\le C_J\sqrt{d+a r_0+|S-S|/b}\,\beta^{-1/440}\\
   &\quad+C_J\sqrt{a(C_J\beta)^q}\ e^{-c_J b/\beta}.
 \end{aligned}}                                                       \tag{4}
$$

The estimate is uniform over the entire matrix unit
interval, including tests depending on the observed
words. For example, for fixed $n$, $r_0$ bounded,
$|S-S|\le C b$ and $q\le c b/(\beta\log\beta)$ with
$c$ sufficiently small, the error tends to zero.
A box of order $b$ **sites** meets that difference
bound if its side lengths have product of order $b$.
One can also take a full length-$b$ line and fixed
normalized smeared rows on it.

If $H$ is independent of the gauge and $r_0=0$, apply
(4) successively to all three spatial directions.
The bound for all $3n^3$ products with the same
source space is the sum of three bounds with $a=n^3$.
For a general complex test of norm at most one,
split the real and imaginary Hermitian parts and
shift each to the unit interval, costing a factor
of at most four. Thus the result also bounds the
difference for every original ordered monomial
on the chosen coherent rows, restoring $L^{u+v}$
and its permutation sign. For example
$2\kappa\bar\psi_i\psi_j$ uses
$-L^2 c_j c_i^\dagger$ on coordinate rows, including
$i=j$.

## 4. Packing and the polynomial with all contacts

Use the packing in the slice proof. Forbid in addition
the origins whose source sets intersect, and either
order of an intersection of a retained $\mu$-link
with a tested segment. The number of forbidden
differences is at most

$$
                   10bd+|S-S|+2ab r_0.
$$

In fact the last term chooses a fine position on a
tested segment and one retained link. Greedy packing
therefore gives at least $N^3/(10bd+|S-S|+2ab r_0)$
origins. Denote their number by $p$. Use the same
$h=\lfloor N/2\rfloor$ times as before and $D=ph$.
Translate the entire test including its rows. A spatial
spin seam crossed by a translation gives its site signs
on those rows, preserving orthonormality and the expectation
by the change of variables.

Write $G=X-\int X\,dW$. We can take its even part by
averaging with its parity conjugate, since (3) annihilates
the odd part. This preserves $-1\le G\le1$.
All translated row systems on the same slice are mutually
orthogonal by disjoint support. Stack them into a single
matrix of rows. In the matrix algebra of these $pq$ modes
form the product of $1+zG_x$ over the chosen origins,
where $G_x$ acts on the modes of that copy. They commute
because they are even and use disjoint modes.
Apply the **one** compression of §2 with the stacked
rows to this product, giving the multiplication $M(z)$.
The polynomial inside this compression reads as exactly
the product of the separate Grassmann polynomials.
Indeed, on reordering between disjoint mode lists
all Kronecker contractions vanish, leaving precisely
the Grassmann signs. This argument is before compression.
Multiplication of separately compressed matrices would
generally fail this identity since $R$ can have
off-diagonal blocks.

Use $Q(z)=\operatorname{Tr}[(T')^{N-2h}(T'M(z)T')^h]/Z_\eta$.
For real $y$, (2) gives $\|M(iy)\|\le(1+y^2)^{p/2}$.
For $|z|\le1/2$ real the commuting product is positive.
In the vector state of any eigenvector of $T'$, the
compression followed by that state is itself a state
on the product algebra, including the gauge functions.
Jensen on its commuting factors gives

$$
 \log\langle\psi_i,M(z)\psi_i\rangle
 \ge z\sum_{x\ \mathrm{origins}}
        \langle\psi_i,\widehat{\mathcal O_{H_x}(G_x)}\psi_i\rangle
                              -p z^2 .
$$

Indeed the representation and filled-vector compression
of a single embedded copy give that copy's ordered
substitution in (2). Thus Schatten Hölder and the
eigenvector argument of [the slice proof (6)–(7)](wilson_slice_haar_dec12.md)
give

$$
    |Q(iy)|\le e^{Dy^2/2},\qquad
    Q(z)\ge\exp\{D(z\,\omega_H(G)-z^2)\}
                     \quad(z\ \mathrm{real},\ |z|\le1/2).            \tag{5}
$$

## 5. Price of the ordered expansion

For any $q$-mode matrix of norm at most one the sum
of the absolute coefficients in the ordered basis is
at most $8^q$. Indeed each of its $4^q$ occupation matrix
entries has modulus at most one. Express a matrix unit
as a product of annihilators, the fully occupied
projection and creators. For occupied subsets $I,J_1$
of its two basis states, the lists next to the projection
remove the complementary sets on the left and fill the
complementary sets on the right. There is only an overall
sign. Expand the middle projection as the product of
$1-c_i c_i^\dagger$ over the $q$ modes. Each of the
$2^q$ terms needs only signs or vanishes when moved into
order, as the picked pairs use distinct modes.

Telescope the Haar subtraction in $G$ one word at
a time. Each difference is a difference of two positive
contractions and has norm at most one. Every coefficient
in its ordered expansion is centered in that word.
For each of the $k$ chosen copies select the $b$ links
in its designated word. All these links meet the
hypotheses of the [signed line estimate (1)](wilson_many_line_dec12.md).
The rows use only unselected links, and every expansion
coefficient depends on the selected links just through
the designated product of its own copy. A term with
$2j$ coherent factors in one copy costs at most
$(\beta/L^2)^j$ by that estimate. In counting coefficients
we use the matrix-unit expansion just given, with
each matrix entry bounded by one separately. All of
these entries remain centered and the expansion signs
are constant. Hence

$$
     |[z^k]Q|\le\binom Dk [a(C_J\beta)^q]^k
                                 e^{C_1 V s-c_1 k b/\beta} ,         \tag{6}
$$

where $s=\beta^{-221/220}$. This bound does not use a
pointwise inverse on a singular history.

Apply [the interpolation in §4](wilson_slice_haar_dec12.md)
with $a$ in the coefficient estimate replaced by
$a(C_J\beta)^q$. For its cutoff $l$ one now has

$$
     l/D\le C\left[(d+a r_0+|S-S|/b)\beta^{-1/220}
                          +a(C_J\beta)^q e^{-c_1 b/(4\beta)}\right].
$$

The two inequalities (5) then prove (4). In the original
thermal law at $0<b_0\le |m|\le1/2592$ one may use a
periodic normal too, adding [the parity error (10)](wilson_slice_haar_dec12.md).
In fact the centered multiplication has norm at most
one by (2) and the two spin choices give the same
one-slice multiplication.

[Finite checks](check_wilson_slice_sources_dec12.py)
test the exact compression, matrix units, contacts and
disjoint-mode products. The result supplies a source
estimate on a spatial slice. The growing number of modes
allowed here does not yield bounds on general four-dimensional
composites on a tuned trajectory.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
