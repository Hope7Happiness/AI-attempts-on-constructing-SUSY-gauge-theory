# Reflected spatial source products in the original Wilson thermal trace

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Inputs on main
**5499556fc6ed37878882ba07fe82be77ec0047fc**.
Continued on main **8c02cde62997d0fd06d35b9dffd71227f2a44377**.
Use [the spatial source state §§1–5](wilson_slice_sources_dec12.md),
blob **616cf54c19b747d806d7e66d6d646e6a0a838599**,
and [the graph density proof §3](wilson_graph_density_dec12.md),
blob **66b8900755fb43a4064e431083dc75be2421767d**.

## 1. The physical statement

Keep the original signed Wilson–Majorana integral on the
$N^4$ torus, periodic gauge and spatial spin, antiperiodic
temporal spin, negative Majorana exponent, charge division and
all temporal Haar variables. Take $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval and any real
$m\in J\Subset(-1,\infty)$. On a spatial slice take **all**
$3n^3$ positive straight products $W$ on the grid of spacing
$b$ at any origin, $N=nb$, $n\ge2$. Write $dW$ for independent
probability Haar.

Let $H$ have $q$ deterministic orthonormal coherent rows
supported on sites belonging to at most $u$ residue classes
modulo $b$ in the three spatial coordinates. Use $u\ge1$,
also for $q=0$. One class includes the entire vertex grid.
For a Borel matrix $0\le X(W)\le1$ on the $q$ modes use
$$
        G=X-\int X\,dW,\qquad
        M=\widehat{\mathcal O_H(G)}
$$
from spatial source (2), restricted on both sides to the Gauss
space. In this note take even matrices, allowing $G$ directly
whenever it is a Hermitian contraction with zero Haar mean.
The hat is the centered coherent insertion, with annihilators
ordered before creators, the original row bound
$L=(1+m)^{-1/2}$ and the filled-vector compression of that
proof. For example the reading of $c_j^\dagger c_j$ is one
minus that of $c_j c_j^\dagger$. Original ordered source
monomials restore their factors of $L$ and permutation signs.
In particular $\|M\|\le1$. Write $T'=B^{1/2} K B^{1/2}$ on
Gauss invariants, with the complete spatial and Fock density
$B$ and temporal convolution $K$, and $\rho'=(T')^N/Z_1$.

There are $A,c,C>0$ independent of $n,N,m,q,u$ such that for
$b\ge A\beta\log N$ and $q\le c b/(\beta\log N)$,
$$
 \boxed{\displaystyle
 \|(\rho')^{1/4}M(\rho')^{1/4}\|_2^2
       \le C\min\left(1,\sqrt{\frac{u^2 n^3\beta\log N}{N}}\right).}   \tag{1}
$$
The norm is Hilbert–Schmidt. For even $N$ its square is
the actual two-insertion expectation at separation $N/2$.
For either parity the result bounds products at arbitrary
separated times by §5. With $q=0$ it applies to any bounded
centered gauge test on this whole grid. No spatial-link
spectators outside the tested grid are required in (1).
The estimate includes $q=6n^3$ on the entire vertex grid
whenever $6n^3\le c b/(\beta\log N)$.

## 2. Translated insertions

Take residues $(i,j,i+j)$ modulo $b$. Projection onto **any**
two coordinates is one-to-one, so the $b^2$ translated grids
have pairwise disjoint bonds. They can have intersecting
vertices. Exclude differences of the $u$ source residues by
greedy selection. This removes at most $u^2$ candidates per
chosen residue including itself (use one when there are no
rows). We obtain $p\ge b^2/u^2$ translations with disjoint
source sites and $p\le b^2$. Choose representatives on the
fine torus. For $x$ in this list let $G_x,M_x$ be the full
translated insertions, including the rows. Spatial translation
commutes with $T'$.

For a subset $S$ of the list let $M_S$ be the single compressed
multiplication of the product of all $G_x$, $x\in S$, followed
by invariant restriction. In particular $M_\emptyset=1$.
The stacked row matrix is isometric on its row space.
Disjoint even mode algebras commute. By spatial source §4 this
**one** compression gives the product of the original ordered
Grassmann insertions, with norm at most one. Compression does
not have to preserve products. In particular we never replace
$M_S$ by a product of the $M_x$. All $M_S$ are Hermitian.

For $k$ selected individual positions on distinct or identical
slices, without repetition of a translation on one slice,
insert $M_S$ on each occupied slice with its indicated subset.
For the normalized integral of this list, the following two
upper bounds hold:
$$
             1,\qquad \exp(C_J N^3-c_1 k b/\beta) .                  \tag{2}
$$
The first follows by Schatten Hölder on the $N$ transfer
factors, keeping the matrices in operator norm. To prove the
second, expand each matrix unit into ordered monomials as in
spatial source §5. The sum uses at most $8^q$ individual
terms per copy, counting the occupation entries and their
signs. Every scalar coefficient function of $W$ is bounded
by one and centered. Expand at most $2q$ rows per copy in
single-site rows. Each has sum of site norms at most
$C_J N^{3/2}$ by Cauchy–Schwarz and the factor $L^{-1}$.
The graph proof gives an additional $C_J\sqrt\beta$ per
single-site row. These costs together are at most
$\exp(C_J q\log N)$ per copy.

In Fourier inversion on the product of the selected grids,
the zero list on **any** copy drops out by centering that
copy's coefficient function. All bonds are disjoint even at
successive times. By graph densities (3), absorbing
$C_J\beta^{-221/220}b$ in the negative exponent for a nonzero
label, each nontrivial doubled spin $l$ costs at most
$(l+1)^3 e^{-c_2 b l/\beta}$ including inversion. Thus the
sum per copy, excluding its zero list, is at most
$$
       (1+C e^{-c_3 b/\beta})^{3n^3}-1\le e^{-c_4 b/\beta}.
$$
This uses $b\ge A\beta\log N$ at sufficiently large $A$.
For clarity, graph densities (3) is used on all the nontrivial
entries of the selected copies at once with total length
$\Lambda=b\sum_{j\ {\rm copies}}a_j$ where $a_j$ counts that
copy's nontrivial labels. There are no short edges and its
constants are independent of the number of segments, repetitions
of row sites, and the number of rows. The numerator has the
physical spin. Its units at this step are $Z_4$. For every
retained site list the resulting Fourier series is absolutely
summable by the displayed product bound. It represents the
density as a measure since matrix polynomials are dense among
continuous functions on this finite compact group. Pairing
with bounded Borel tests costs their sup norms. The row cost
is absorbed by the small constant in the bound on $q$. Finally
$\log(Z_4/Z_1)\le72N^3/(1+m)$ by the
[physical seam estimate (1)](wilson_signed_pressure_dec12.md).
This proves (2) with a single spin charge for the whole array.
No division by a conditional fermion polynomial is involved.

## 3. The two positive structures

Use the Hilbert space of Hilbert–Schmidt operators on the
Gauss space, with scalar product $\operatorname{Tr} U^\dagger V$.
Under vectorization $U\otimes\bar V$ acts by left $U$ and
right $V^\dagger$. For $0<z\le1/2$ let
$$
 \begin{aligned}
  \mathcal Y &=\sum_{\substack{S\\\mathrm{subsets}}}
                          z^{|S|}M_S\otimes\bar M_S,\\
  \mathcal H &=(T')^{1/2}\otimes\overline{(T')^{1/2}},\qquad
  \mathcal L=\mathcal H\mathcal Y\mathcal H .
 \end{aligned}
$$
These maps preserve positive matrices, by the displayed
Kraus sums. In addition $\mathcal Y$ and $\mathcal L$ are
positive **as Hilbert-space operators**. Indeed $\mathcal Y$
is the tensor product compression, on two copies, of
$$
            \prod_{\substack{x\\\mathrm{translations}}}
                       (1+zG_x\otimes\bar G_x).
$$
Here are the two-copy details. Let $\pi$ be the stacked
representation by the enlarged annihilators and their
adjoints of spatial source §2, acting by multiplication
at each spatial link array. Let $J_*$ include the Gauss
space into the whole spatial space and tensor with the
filled auxiliary vector. This is a fixed isometry and
$M_S=J_*^\dagger\pi(\prod_{x\in S}G_x)J_*$. On taking the
conjugate Hilbert space the second copy uses the conjugate
isometry and representation. On Hilbert–Schmidt operators
the resulting isometry sends $U$ to $J_* U J_*^\dagger$.
Thus, by expansion before compression,
$$
 \begin{aligned}
 &(J_*\otimes\bar J_*)^\dagger
     \prod_{\substack{x\\\mathrm{translations}}}
           (1+z\,\pi(G_x)\otimes\overline{\pi(G_x)})
                               (J_*\otimes\bar J_*)\\
 &\hspace{10mm}=
  \sum_{\substack{S\\\mathrm{subsets}}}
        z^{|S|}M_S\otimes\bar M_S=\mathcal Y .
 \end{aligned}
$$
This uses independent link arguments in the two factors.
No commutation of the Gauss projection with an individual
factor is needed. Each represented $G_x$ is a Hermitian
contraction and they commute prior to compression, so the
product is positive. Jensen on their joint spectral measure,
in the isometric image of any Hilbert–Schmidt unit vector $U$,
gives
$$
 \log\langle U,\mathcal Y U\rangle
 \ge z\sum_{\substack{x\\\mathrm{translations}}}
             \langle U,M_x U M_x^\dagger\rangle-p z^2 .              \tag{3}
$$
Here $\log(1+t)\ge t-t^2$ on $[-1/2,1/2]$.

Set $h=\lfloor N/2\rfloor$, $r=N-2h$, $D=ph$ and form
$$
 Q(z)=Z_1^{-1}\operatorname{Tr}\big[(T')^r\mathcal L^h(1)\big].
$$
The expression with the identity at an endpoint is defined
by the finite Kraus sums, each containing outside transfer
halves. For a given sequence $S_1,\ldots,S_h$ its trace before
the factor $z^{\sum_j|S_j|}/Z_1$ is
$$
 \operatorname{Tr}[(T')^r U U^\dagger],\qquad
 U=(T')^{1/2}M_{S_h}T'M_{S_{h-1}}\cdots T'M_{S_1}(T')^{1/2}.
$$
The two outermost marked times at that end have separation
$1+r$, those at the other end separation one. In particular
there are $2h$ distinct times and exactly $N$ transfer steps.
The original normalized integral here contains $2k$ marks
for $k=\sum_j|S_j|$. Hence (2) yields
$$
  0\le[z^k]Q\le\binom Dk\min(1,\exp(C_J N^3-2c_1 k b/\beta)),
                 \qquad Q(0)=1 .
$$
Increase $A$ so that $\log(eD)\le c_1 b/(2\beta)$, since
$D\le N^3$. For $k>l=\lceil C_J N^3\beta/(c_1 b)\rceil$ the
coefficient is at most $e^{-c_1 k b/(2\beta)}$. Sum the
tail and bound the preceding coefficients by $(eD)^k$ to give
$$
             0\le\frac{\log Q(z)}D
                \le C\,\frac{u^2 n^3\beta\log N}{N}.                \tag{4}
$$
Indeed $D\ge Nb^2/(3u^2)$. This also covers $l\ge D$.

## 4. Keep nearby energy pairs in the lower bound

Let $\lambda_i>0$ be the eigenvalues of $T'$ with multiplicity,
and $w_i=\lambda_i^N/Z_1$. Partition $\log\lambda_i$ into
half-open intervals of width $w/N$ with $w=8\log N$.
In each nonempty interval write $a,b'$ for the lower and upper
endpoints after exponentiation, $\Pi$ for the spectral projection,
$Z_\Pi=\operatorname{Tr}\Pi(T')^N$ and
$$
          \Phi=\Pi(T')^{N/2}/\sqrt{Z_\Pi}.
$$
The projection is finite rank and $\Phi$ is a positive unit
Hilbert–Schmidt vector. The two boundary matrices $1,(T')^r$
dominate, respectively, the sums over intervals of
$$
          \sqrt{Z_\Pi}(b')^{-N/2}\Phi,\qquad
          \sqrt{Z_\Pi}(b')^{r-N/2}\Phi .
$$
This follows on each eigenvalue. For a finite collection denote
the two indicated partial sums by $A_0$ and $A_r$. Since
$\mathcal L^h$ maps positive bounded matrices to positive trace
class matrices, one has
$$
 \begin{aligned}
 Z_1Q(z)
 &\ge\operatorname{Tr}[(T')^r\mathcal L^h(A_0)]\\
 &\ge\operatorname{Tr}[A_r\,\mathcal L^h(A_0)]\\
 &\ge\sum_{\substack{\Pi\\\mathrm{chosen\ intervals}}}
     Z_\Pi(b')^{-2h}\operatorname{Tr}[\Phi\,\mathcal L^h(\Phi)] .
 \end{aligned}
$$
The first two differences are traces of products of two
positive operators. Each omitted term in the last inequality
is a nonnegative scalar times
$\operatorname{Tr}[\Phi_i\mathcal L^h(\Phi_j)]\ge0$ for
positive matrices of two different intervals. The trace class
claim follows termwise from the outside transfer halves
and bounded interior multipliers. Increase the finite set,
then use Hilbert-space positivity and scalar Jensen for
the power $h$ to obtain
$$
 Q(z)\ge\sum_{\substack{\Pi\\\mathrm{intervals}}}
       {Z_\Pi\over Z_1}(b')^{-2h}
             \langle\Phi,\mathcal L\Phi\rangle^h .                   \tag{5}
$$
This comparison uses both forms of positivity. In particular
the incoming identity need not be a normalizable eigenvector.

Since $\Phi$ is a spectral function of $T'$, we have
$\mathcal H\Phi=(T')^{1/2}\Phi(T')^{1/2}=T'\Phi$, with
$a\Phi\le T'\Phi\le b'\Phi$ and
$a\le\|\mathcal H\Phi\|_2\le b'$. Consequently
$U=\mathcal H\Phi/\|\mathcal H\Phi\|_2\ge(a/b')\Phi$ as matrices.
For positive $U,V$ the trace $\operatorname{Tr} U M_x V M_x^\dagger$
is nonnegative. Thus (3) implies
$$
 \log\frac{\langle\Phi,\mathcal L\Phi\rangle}{(b')^2}
 \ge -2w/N+z e^{-2w/N}
   \sum_{\substack{x\\\mathrm{translations}}}
        \operatorname{Tr}\Phi M_x\Phi M_x^\dagger-p z^2 .
$$
Each translation gives the same value since $\Pi$ and $\Phi$
are spectral functions of $T'$. Insert in (5) and use Jensen
for the exponential with weights $Z_\Pi/Z_1$. It follows that
$$
 z e^{-2w/N}
 \sum_{\substack{i,j\ \mathrm{in\ the\ same\ interval}\\
                  \mathrm{states}}}\sqrt{w_iw_j}\,|M_{ij}|^2
 \le \frac{\log Q(z)}D+\frac{2w}{Np}+z^2 .                           \tag{6}
$$
Use also a partition shifted by half the interval width.
Every pair with $|\log\lambda_i-\log\lambda_j|<w/(2N)$ occurs
in at least one of the two sums. For the remaining pairs,
$\sqrt{w_i w_j}\le e^{-w/4}\max(w_i,w_j)$. Since the sums of
squared entries in each row and column are at most one, their
contribution is at most $2e^{-w/4}$. Equations (4) and (6)
with $z=\min(1/2,\sqrt{u^2 n^3\beta\log N/N})$ give (1), using
the elementary contraction bound one when the right side is
large. The estimate therefore covers transitions between
different eigenvalues as well as diagonal expectations.

## 5. Several distinct physical times

Write $E$ for the right side of (1), capped by one. For
$0<\alpha\le1/4$,
$$
           \|(\rho')^\alpha M(\rho')^\alpha\|_{1/(2\alpha)}
                  \le E^{2\alpha}.                                 \tag{7}
$$
Indeed $\zeta\mapsto(\rho')^{\zeta/4}M(\rho')^{\zeta/4}$
has operator norm at most one on the left boundary of the
unit strip and Hilbert–Schmidt norm at most $\sqrt E$ on
the right. Apply Schatten interpolation at $4\alpha$,
first on spectral truncations and then by convergence of
the positive powers in their Schatten norms. Imaginary
powers act unitarily.

Consider a cyclic product on distinct time slices of the
original even readings, with bounded centered multiplications
of norm at most one (the hat denotes coherent centering).
Suppose one of them is $M$, with both neighboring time
gaps at least $\delta N$, $0<\delta\le1/2$. Put
$\alpha=\delta/2$. In the normalized trace write each
gap of $t$ lattice units as $(\rho')^{t/N}$ and take
$\alpha$ on either side of $M$. Hölder with (7) on this
pair, the remaining density powers at reciprocal exponents,
and all other matrices in operator norm proves
$$
                 |\langle\cdots\mathcal O_H(G)\cdots\rangle_1|
                              \le E^\delta .                        \tag{8}
$$
A single slice uses $\alpha=1/4$ directly against
$(\rho')^{1/2}$. For a product of $k$ positive contractions
$X(W)$ at mutually separated times, replace each by its
Haar mean. Telescoping costs at most $k E^\delta$ for a
common bound. The averaged source matrices remain inside
the **same original thermal trace**. This argument also
allows arbitrary bounded Gauss-space contractions at the
other times. It requires no joint positivity of the
fine histories.

For $q=0$, fixed $k,n,\delta$ and $N\to\infty$, the joint
readings of products of bounded scalar functions of the
$k$ spatial grids therefore tend to their independent Haar
values. General complex contractions follow by splitting
real and imaginary parts and centering with norm at most
two per part. For a smooth function of all $k$ grids one
may sum the product tests absolutely. In detail, on the
fixed compact product of $SU(2)$ factors use normalized
Peter–Weyl entries. On each factor their sup norms are at
most $\sqrt{l+1}$ and there are $(l+1)^2$ at doubled spin
$l$. Apply $(1+\Delta)^2$ in **each** factor of the test,
where $\Delta$ is the positive round Laplacian on $S^3$.
Its eigenvalue is $l(l+2)$. Integration by parts and
Cauchy–Schwarz bound the sum of sup norms of the expansion
terms by the $L^2$ norm of this differentiated function
times a product of the convergent series
$\sum_{l\ge0\ {\rm spins}}(l+1)^{2+1/2-4}$.
This proves distributional convergence of these grid
readings, including at negative masses that depend on $N$.

Temporal links joining different grids carry static colors
between slices and are outside this proof. The physical
charge factors for time-extended rows and the renormalized
local-field hierarchy remain open. Neither the Haar limit
for these spatial products nor (1) establishes the
interacting witness or critical tuning.

[Exact checks](check_wilson_forest_reflected_dec19.py) test
the packing, the single compression, the folded trace at both
parities, spectral localization and the omitted-pair bound.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
